"""Push converted markdown files (from html_to_md.py) to Notion as child pages, in numeric order.

Usage: push_pages.py <parent_page_id> <md_dir> [slug ...]   (files named N-slug.md, pushed in numeric order)
"""
import json, re, subprocess, sys, glob, os

DN = subprocess.DEVNULL


def ntn(*args, timeout=180):
    r = subprocess.run(["ntn", *args], stdin=DN, capture_output=True, text=True, timeout=timeout)
    if r.returncode:
        raise RuntimeError(f"ntn {args[:2]} failed: {r.stderr.strip()[:500]}")
    return r.stdout


def api(path, method=None, body=None):
    a = ["api", path]
    if method:
        a += ["-X", method]
    if body is not None:
        a += ["-d", json.dumps(body)]
    out = ntn(*a)
    return json.loads(out) if out.strip() else {}


def children(block_id):
    res, cursor = [], None
    while True:
        q = f"v1/blocks/{block_id}/children?page_size=100" + (f"&start_cursor={cursor}" if cursor else "")
        r = api(q)
        res += r["results"]
        if not r.get("has_more"):
            return res
        cursor = r["next_cursor"]


def push(parent, md_path):
    meta = json.load(open(md_path + ".meta.json"))
    title = meta["title"].replace("JVM Anatomy Quark ", "")
    page = ntn("pages", "create", "--parent", f"page:{parent}", f"--content={open(md_path).read()}", "--plain").strip()
    api(f"v1/pages/{page}", "PATCH", {"properties": {"title": {"title": [{"text": {"content": title}}]}}})
    placed = 0
    for b in children(page):
        if b["type"] != "paragraph":
            continue
        txt = "".join(t["plain_text"] for t in b["paragraph"]["rich_text"]).strip()
        m = re.fullmatch(r"IMGPLACEHOLDER(\d+)", txt)
        if not m:
            continue
        url = meta["imgs"][int(m.group(1))]
        api(f"v1/blocks/{page}/children", "PATCH",
            {"position": {"type": "after_block", "after_block": {"id": b["id"]}}, "children": [{"type": "image", "image": {"type": "external", "external": {"url": url}}}]})
        api(f"v1/blocks/{b['id']}", "DELETE")
        placed += 1
    print(f"{title}: {page} ({placed}/{len(meta['imgs'])} images)", flush=True)


if __name__ == "__main__":
    parent, d = sys.argv[1], sys.argv[2]
    files = sorted(glob.glob(os.path.join(d, "*.md")), key=lambda f: int(os.path.basename(f).split("-")[0]))
    if sys.argv[3:]:
        files = [f for f in files if os.path.basename(f)[:-3] in sys.argv[3:]]
    for f in files:
        push(parent, f)
