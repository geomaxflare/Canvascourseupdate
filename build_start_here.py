#!/usr/bin/env python3
"""Build a Start Here module by copying template pages from an earlier course, plus new Markdown items.

Usage:
  python3 build_start_here.py <course_id> <content_dir>             # build in Canvas (unpublished)
  python3 build_start_here.py --preview <content_dir> <out_dir>     # render locally; reads the source course only

<content_dir>/start_here.json lists the module items in order:
  {"copy": "<source page slug>", "title": "...", "edits": [[old, new], ...],
   "insert_before": "<text>", "insert_md": "file.md"}     copied page; DesignPLUS instruction blocks removed
  {"page": "file.md"}                                       new page from Markdown ("# Title" first line)
  {"subheader": "Text"}
  {"discussion": "file.md"}                                 ungraded discussion ("# Title" first line)
  {"quiz": "file.md"}                                       Classic Quiz in build_course.py's quiz format
Top-level keys: "module" (name), "source_course", "replace_text" (pairs applied to every copied page).

Images and files the copied pages show from the source course are copied into the target course
(folder "Start Here") and the links rewritten. Every edit must match, or the build stops.
"""
import html
import json
import re
import sys
import urllib.parse
from pathlib import Path

from build_course import parse_quiz, quiz_preview_html, upsert_quiz
from build_modules import CSS, JS, api, get_all, md_to_html, split_title, upsert_page
from update_module import place

INSTRUCTIONS = re.compile(r'<div class="dp-action-item[^"]*dp-action-item-instructions[^"]*"')


def strip_instruction_blocks(body):
    """Remove DesignPLUS instructor-note blocks, counting nested divs so only the block itself goes."""
    while (m := INSTRUCTIONS.search(body)):
        depth, i = 0, m.start()
        for tag in re.finditer(r"<(/?)div\b[^>]*>", body[m.start():]):
            depth += -1 if tag.group(1) else 1
            if depth == 0:
                i = m.start() + tag.end()
                break
        body = body[:m.start()] + body[i:].lstrip()
    return body


def copied_body(item, cfg, folder):
    body = api("GET", f"/courses/{cfg['source_course']}/pages/{item['copy']}")[0]["body"] or ""
    body = strip_instruction_blocks(body)
    for old, new in cfg.get("replace_text", []):
        body = body.replace(old, new)
    for old, new in item.get("edits", []):
        if old not in body:
            sys.exit(f"{item['copy']}: edit text not found: {old[:70]}")
        body = body.replace(old, new)
    if "insert_before" in item:
        anchor = re.search(r"<p[^>]*>(?:(?!<p).)*?" + re.escape(item["insert_before"]), body, re.S)
        if not anchor:
            sys.exit(f"{item['copy']}: insert point not found")
        body = body[:anchor.start()] + md_to_html((folder / item["insert_md"]).read_text()) + "\n" + body[anchor.start():]
    return body


def copy_files(body, source, course, folder_id, copied):
    """Copy every source-course file the body references into the target course and rewrite the links."""
    for old in sorted(set(re.findall(rf"/courses/{source}/files/(\d+)", body))):
        if old not in copied:
            f = api("POST", f"/folders/{folder_id}/copy_file", {"source_file_id": old, "on_duplicate": "overwrite"})[0]
            copied[old] = str(f["id"])
        body = body.replace(f"/courses/{source}/files/{old}", f"/courses/{course}/files/{copied[old]}")
    body = re.sub(r"\?verifier=[0-9a-f-]+", "", body)
    leftover = re.findall(rf"/courses/{source}\b[^\"']*", body)
    if leftover:
        print("  note: links still pointing at the source course:", leftover)
    return body


def start_here_folder(course):
    root = api("GET", f"/courses/{course}/folders/root")[0]
    for f in get_all(f"/folders/{root['id']}/folders?per_page=100"):
        if f["name"] == "Start Here":
            return f["id"]
    return api("POST", f"/folders/{root['id']}/folders", {"name": "Start Here"})[0]["id"]


def upsert_discussion(course, title, message):
    found = [d for d in get_all(f"/courses/{course}/discussion_topics?per_page=100&search_term={urllib.parse.quote(title)}")
             if d["title"] == title]
    data = {"title": title, "message": message, "published": "false", "discussion_type": "threaded"}
    if found:
        return api("PUT", f"/courses/{course}/discussion_topics/{found[0]['id']}", data)[0]
    return api("POST", f"/courses/{course}/discussion_topics", data)[0]


def preview(content_dir, out_dir):
    folder = Path(content_dir)
    cfg = json.loads((folder / "start_here.json").read_text())
    parts = [f"<!doctype html><meta charset='utf-8'><title>{html.escape(cfg['module'])}</title>"
             "<style>body{font-family:sans-serif;max-width:60em;margin:auto;padding:1em}</style>"
             f"<h1>{html.escape(cfg['module'])} (preview)</h1>"]
    for item in cfg["items"]:
        if "copy" in item:
            body = re.sub(r"<script.*?</script>", "", copied_body(item, cfg, folder), flags=re.S)
            parts.append(f"<hr><h1>{html.escape(item['title'])} <small>(copied from course {cfg['source_course']})</small></h1>{body}")
        elif "page" in item or "discussion" in item:
            title, body = split_title((folder / (item.get("page") or item["discussion"])).read_text())
            kind = "page" if "page" in item else "ungraded discussion"
            parts.append(f"<hr><h1>{html.escape(title)} <small>({kind})</small></h1>{md_to_html(body)}")
        elif "subheader" in item:
            parts.append(f"<hr><h2>[Module heading: {html.escape(item['subheader'])}]</h2>")
        elif "quiz" in item:
            parts.append("<hr>" + quiz_preview_html(*parse_quiz((folder / item["quiz"]).read_text())))
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "start-here.html").write_text("\n".join(parts))
    print(out / "start-here.html")


def build(course, content_dir):
    folder = Path(content_dir)
    cfg = json.loads((folder / "start_here.json").read_text())
    modules = {m["name"]: m for m in get_all(f"/courses/{course}/modules?per_page=100")}
    module = modules.get(cfg["module"]) or api("POST", f"/courses/{course}/modules",
                                               {"module[name]": cfg["module"], "module[published]": "false"})[0]
    api("PUT", f"/courses/{course}/modules/{module['id']}", {"module[position]": 1, "module[published]": "false"})
    existing = get_all(f"/courses/{course}/modules/{module['id']}/items?per_page=100")
    files_folder, copied = start_here_folder(course), {}
    for pos, item in enumerate(cfg["items"], start=1):
        if "copy" in item:
            body = copy_files(copied_body(item, cfg, folder), cfg["source_course"], course, files_folder, copied)
            page = upsert_page(course, item["title"], body)
            place(course, module["id"], existing, pos, type="Page", page_url=page["url"])
        elif "page" in item:
            title, body = split_title((folder / item["page"]).read_text())
            page = upsert_page(course, title, CSS + md_to_html(body) + JS)
            place(course, module["id"], existing, pos, type="Page", page_url=page["url"])
        elif "subheader" in item:
            place(course, module["id"], existing, pos, type="SubHeader", title=item["subheader"])
        elif "discussion" in item:
            title, body = split_title((folder / item["discussion"]).read_text())
            topic = upsert_discussion(course, title, CSS + md_to_html(body) + JS)
            place(course, module["id"], existing, pos, type="Discussion", content_id=topic["id"])
        elif "quiz" in item:
            quiz = upsert_quiz(course, (folder / item["quiz"]).read_text(), None)
            place(course, module["id"], existing, pos, type="Quiz", content_id=quiz["id"])
    print(f"{cfg['module']}: {len(cfg['items'])} items, {len(copied)} files copied (unpublished)")


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) == 3 and args[0] == "--preview":
        preview(args[1], args[2])
    elif len(args) == 2:
        build(args[0], args[1])
    else:
        sys.exit(__doc__)
