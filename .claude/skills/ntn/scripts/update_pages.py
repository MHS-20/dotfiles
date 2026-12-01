"""Replace the body of pages created by push_pages.py and re-place images. Usage: update_pages.py <push_pages_log> <slug>..."""
import re, sys, json
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import push_pages as push
ids = {}
for l in open(sys.argv[1]):
    m = re.match(r"#(\d+): .*: ([0-9a-f-]{36}) ", l)
    if m: ids[m.group(1)] = m.group(2)
for slug in sys.argv[2:]:
    page = ids[slug.split("-")[0]]
    md = f"md/{slug}.md"; meta = json.load(open(md + ".meta.json"))
    push.ntn("pages", "edit", page, f"--content={open(md).read()}")
    placed = 0
    for b in push.children(page):
        if b["type"] != "paragraph": continue
        txt = "".join(t["plain_text"] for t in b["paragraph"]["rich_text"]).strip()
        m = re.fullmatch(r"IMGPLACEHOLDER(\d+)", txt)
        if not m: continue
        push.api(f"v1/blocks/{page}/children", "PATCH", {"position": {"type": "after_block", "after_block": {"id": b["id"]}},
                 "children": [{"type": "image", "image": {"type": "external", "external": {"url": meta["imgs"][int(m.group(1))]}}}]})
        push.api(f"v1/blocks/{b['id']}", "DELETE"); placed += 1
    print(f"{slug}: {placed}/{len(meta['imgs'])} images", flush=True)
