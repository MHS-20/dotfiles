"""Convert an article HTML page (Asciidoctor or plain hand-written HTML) to Markdown for Notion.

Usage: html_to_md.py <in.html> <out.md> <base_url> ["Author Name"]
Images become IMGPLACEHOLDER<n> paragraphs; their absolute URLs are written to <out.md>.imgs.
"""
import sys, re, json
from html.parser import HTMLParser
from urllib.parse import urljoin

VOID = {"img", "br", "hr", "meta", "link", "input", "col"}


class Node:
    def __init__(self, tag, attrs, parent=None):
        self.tag, self.attrs, self.parent, self.kids = tag, dict(attrs), parent, []

    def cls(self):
        return self.attrs.get("class", "").split()

    def find(self, pred):
        if pred(self):
            return self
        for k in self.kids:
            if isinstance(k, Node):
                r = k.find(pred)
                if r:
                    return r
        return None


class Builder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("root", [])
        self.cur = self.root

    BLOCK = {"p", "h1", "h2", "h3", "h4", "h5", "h6", "table", "ul", "ol", "pre", "dl", "div", "blockquote", "hr"}

    def handle_starttag(self, tag, attrs):
        if tag in self.BLOCK and self.cur.tag == "p":
            self.cur = self.cur.parent
        if tag == "li":
            c = self.cur
            while c is not self.root and c.tag not in ("ul", "ol"):
                if c.tag == "li":
                    self.cur = c.parent
                    break
                c = c.parent
        if tag in ("dt", "dd") and self.cur.tag in ("dt", "dd"):
            self.cur = self.cur.parent
        n = Node(tag, attrs, self.cur)
        self.cur.kids.append(n)
        if tag not in VOID:
            self.cur = n

    def handle_endtag(self, tag):
        c = self.cur
        while c is not self.root and c.tag != tag:
            c = c.parent
        if c is not self.root:
            self.cur = c.parent

    def handle_data(self, d):
        self.cur.kids.append(d)


def text(n):
    return "".join(k if isinstance(k, str) else text(k) for k in n.kids)


def inline(n):
    out = []
    for k in n.kids:
        if isinstance(k, str):
            out.append(re.sub(r"\s+", " ", k))
            continue
        t = k.tag
        if t == "code":
            s = text(k)
            out.append(f"`{s}`" if s.strip() else s)
        elif t in ("em", "i"):
            s = inline(k).strip()
            out.append(f"*{s}*" if s else "")
        elif t in ("strong", "b"):
            s = inline(k).strip()
            out.append(f"**{s}**" if s else "")
        elif t == "a":
            s = inline(k).strip()
            href = k.attrs.get("href", "")
            if href.startswith("#") or not href:
                out.append(s)
            else:
                out.append(f"[{s}]({urljoin(BASE, href)})")
        elif t == "br":
            out.append("\n")
        elif t == "sup":
            out.append(inline(k))
        else:
            out.append(inline(k))
    return "".join(out)


imgs = []


INLINE = {"a", "b", "strong", "i", "em", "code", "tt", "font", "span", "sup", "sub", "br", "small", "big", "u", "cite", "var", "kbd", "q"}


def is_inline(k):
    return isinstance(k, str) or (k.tag in INLINE and not any(isinstance(x, Node) and x.tag in Builder.BLOCK for x in iter_nodes(k)))


def blocks(n, depth=0):
    """Yield markdown chunks for block-level children of n; runs of inline content become one paragraph."""
    run = []
    for k in n.kids + [None]:
        if k is not None and is_inline(k):
            run.append(k)
            continue
        if run:
            tmp = Node("span", [])
            tmp.kids = run
            s_ = re.sub(r"[ \t]+", " ", inline(tmp)).strip()
            if s_:
                yield s_
            run = []
        if k is None:
            return
        yield from block_one(k, depth)


def block_one(k, depth):
    if True:
        c, t = k.cls(), k.tag
        if t in ("h2", "h3", "h4", "h5"):
            lvl = min(int(t[1]), 4)
            yield "#" * lvl + " " + inline(k).strip()
        elif t == "p":
            for img in [x for x in iter_nodes(k) if x.tag == "img"]:
                if "logo" not in img.attrs.get("src", ""):
                    imgs.append(urljoin(BASE, img.attrs["src"]))
                    yield f"IMGPLACEHOLDER{len(imgs)-1}"
            s = inline(k).strip()
            if s:
                yield s
        elif "listingblock" in c or "literalblock" in c:
            title = k.find(lambda x: "title" in x.cls())
            if title:
                yield "*" + inline(title).strip() + "*"
            pre = k.find(lambda x: x.tag == "pre")
            code = pre.find(lambda x: x.tag == "code") if pre else None
            lang = (code.attrs.get("data-lang") if code else "") or ""
            body = text(pre).strip("\n") if pre else text(k)
            yield f"```{lang}\n{body}\n```"
        elif t == "pre":
            yield f"```\n{text(k).strip(chr(10))}\n```"
        elif t == "h1":
            return
        elif t == "dl":
            for d in [x for x in k.kids if isinstance(x, Node)]:
                s_ = " ".join(blocks(d)) if d.tag == "dd" else inline(d).strip()
                if s_.strip():
                    yield (f"**{s_}**" if d.tag == "dt" else s_)
        elif t == "hr":
            return
        elif "imageblock" in c:
            img = k.find(lambda x: x.tag == "img")
            if not img or "logo" in img.attrs.get("src", ""):
                return
            imgs.append(urljoin(BASE, img.attrs["src"]))
            title = k.find(lambda x: "title" in x.cls())
            cap = inline(title).strip() if title else img.attrs.get("alt", "")
            yield f"IMGPLACEHOLDER{len(imgs)-1}" + (f"\n\n*{cap}*" if title else "")
        elif t in ("ul", "ol"):
            for i, li in enumerate([x for x in k.kids if isinstance(x, Node) and x.tag == "li"], 1):
                mark = f"{i}." if t == "ol" else "-"
                parts = list(blocks(li, depth + 1))
                first = parts[0] if parts else ""
                lines = ["  " * depth + f"{mark} {first}"]
                for p in parts[1:]:
                    lines.append("\n".join("  " * (depth + 1) + l for l in p.split("\n")))
                yield "\n".join(lines)
        elif "quoteblock" in c:
            bq = k.find(lambda x: x.tag == "blockquote")
            parts = list(blocks(bq)) if bq else [inline(k)]
            attr = k.find(lambda x: "attribution" in x.cls())
            a = re.sub(r"\s+", " ", text(attr)).strip() if attr else ""
            if a:
                parts.append(a)
            for p in parts:  # code listings inside a quote stay real code blocks
                yield p if p.startswith("```") else "> " + p.replace("\n", " ")
        elif "admonitionblock" in c:
            label = k.find(lambda x: "title" in x.cls())
            content = k.find(lambda x: "content" in x.cls())
            body = " ".join(blocks(content)) if content else ""
            yield f"> **{text(label).strip() if label else 'Note'}:** {body}"
        elif t == "table" and re.sub(r"\s+", " ", text(k)).strip().startswith("Java Instructions"):
            # side-by-side code table: keep line alignment as a two-column code block
            rows = [r for r in iter_nodes(k) if r.tag == "tr"]
            cols = [x for x in rows[1].kids if isinstance(x, Node) and x.tag == "td"]
            L = [brlines(c_) for c_ in cols]
            n = max(len(x) for x in L)
            L = [x + [""] * (n - len(x)) for x in L]
            wd = max(len(x) for x in L[0]) + 4
            body = "\n".join((a.ljust(wd) + b).rstrip() for a, b in zip(*L))
            yield f"```java\n// Java{' ' * (wd - 7)}Instructions\n{body}\n```"
        elif t == "table":
            rows = [r for r in iter_nodes(k) if r.tag == "tr"]
            md = []
            for i, r in enumerate(rows):
                cells = []
                for c_ in r.kids:
                    if isinstance(c_, Node) and c_.tag in ("td", "th"):
                        v = re.sub(r"\s+", " ", inline(c_)).strip().replace("|", "\\|")
                        cells += [v] + [""] * (int(c_.attrs.get("colspan", "1") or 1) - 1)
                md.append("| " + " | ".join(cells) + " |")
                if i == 0:
                    md.append("|" + "---|" * len(cells))
            if md:
                lens = [l.count(" | ") + 1 for l in md if not l.startswith("|---")]
                w = max(set(lens), key=lens.count)  # most common row width; source colspans can overshoot
                fixed = []
                for l in md:
                    if l.startswith("|---"):
                        fixed.append("|" + "---|" * w)
                    else:
                        cs = l[2:-2].split(" | ")
                        while len(cs) > w and cs[-1].strip() == "":
                            cs.pop()
                        fixed.append("| " + " | ".join(cs + [""] * (w - len(cs))) + " |")
                yield "\n".join(fixed)
        elif t in ("div", "section", "blockquote", "li", "td", "center", "font", "span", "dd") and any(isinstance(x, Node) and x.tag in Builder.BLOCK for x in iter_nodes(k)):
            yield from blocks(k, depth)
        elif t in ("div", "section", "blockquote", "li", "td"):
            if "title" in c and t == "div":
                s = inline(k).strip()
                if s:
                    yield f"*{s}*"
                return
            yield from blocks(k, depth)
        else:
            s = inline(k).strip()
            if s:
                yield s


def brlines(n):
    out = []
    def walk(x):
        for k in x.kids:
            if isinstance(k, str):
                out.append(k.replace("\n", "").replace("\xa0", " "))
            elif k.tag == "br":
                out.append("\n")
            else:
                walk(k)
    walk(n)
    lines = "".join(out).split("\n")
    while lines and not lines[-1].strip():
        lines.pop()
    return [l.rstrip() for l in lines]


def iter_nodes(n):
    for k in n.kids:
        if isinstance(k, Node):
            yield k
            yield from iter_nodes(k)


if __name__ == "__main__":
    src, dst, BASE = sys.argv[1], sys.argv[2], sys.argv[3]
    b = Builder()
    b.feed(open(src, encoding="utf-8").read())
    title = text(b.root.find(lambda x: x.tag == "title")).strip()
    header = b.root.find(lambda x: x.attrs.get("id") == "header")
    content = b.root.find(lambda x: x.attrs.get("id") == "content")
    author = sys.argv[4] if len(sys.argv) > 4 else "Aleksey Shipilëv"
    md = [f"Source: [{BASE}]({BASE}) ({author})"]
    if content is None:
        content = b.root.find(lambda x: x.tag == "body")
    # header holds the author/date line and sometimes a preamble; content holds the body
    pre = None if header is None else header.find(lambda x: x.attrs.get("id") == "preamble") if header else None
    if pre:
        md += list(blocks(pre))
    md += list(blocks(content))
    fn = b.root.find(lambda x: x.attrs.get("id") == "footnotes")
    if fn:
        md.append("## Footnotes")
        for d in [x for x in fn.kids if isinstance(x, Node) and "footnote" in x.cls()]:
            md.append(re.sub(r"^(\d+)\.\s*", r"[\1] ", inline(d).strip()))
    open(dst, "w", encoding="utf-8").write("\n\n".join(md) + "\n")
    json.dump({"title": title, "imgs": imgs}, open(dst + ".meta.json", "w"))
    print(title, len(imgs))
