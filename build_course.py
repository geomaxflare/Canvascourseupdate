#!/usr/bin/env python3
"""Build a whole course from Markdown: modules, pages, assignments, and Classic Quizzes, all unpublished.

Usage:
  python3 build_course.py <course_id> <modules_dir> [--groups groups.json]
  python3 build_course.py --preview <modules_dir> <out_dir>    # render HTML locally, no Canvas calls

<modules_dir> holds one folder per module, in order (01-..., 02-...). Each folder has:
  module.md      "# Module N: Title", then Introduction, Objectives, and other "## " sections
  NN-slug.md     teaching pages, in order
  module.json    {"assignments": [{"file", "points", "group", "submission_types"}], "quizzes": ["exam.md"]}
  <assignment and quiz files named in module.json>

Quiz files: "# Quiz title", "## Settings" bullets (points_per_question, time_limit_minutes,
allowed_attempts (-1 = unlimited), shuffle_answers, group, quiz_type), "## Instructions", and "## Questions" with one
"### <type> [points]" block per question: the question text, then "- [x]" / "- [ ]" answers.
Types: multiple_choice, multiple_answers, true_false, essay.

--groups names a JSON object {group name: weight percent}; groups are created if missing and
course weighting is turned on. Re-running updates pages, assignments, and quizzes in place
(matched by title); quiz questions are replaced.
"""
import html
import json
import re
import sys
import urllib.parse
from pathlib import Path

from build_modules import CSS, JS, api, get_all, md_to_html, overview_html, sections, split_title, upsert_page
from update_module import place

QTYPES = {"multiple_choice": "multiple_choice_question", "multiple_answers": "multiple_answers_question",
          "true_false": "true_false_question", "essay": "essay_question"}


def parse_quiz(text):
    title, rest = split_title(text)
    parts = sections(rest)
    settings = dict(re.findall(r"^- (\w+): (.+)$", parts["Settings"], re.M))
    questions = []
    for block in re.split(r"^### ", parts["Questions"], flags=re.M)[1:]:
        head, _, body = block.partition("\n")
        kind, *pts = head.split()
        points = float(pts[0]) if pts else float(settings.get("points_per_question", 1))
        lines = body.strip().splitlines()
        answers = [(l[6:].strip(), l.startswith("- [x]")) for l in lines if re.match(r"- \[[ x]\] ", l)]
        stem = "\n".join(l for l in lines if not re.match(r"- \[[ x]\] ", l)).strip()
        assert kind in QTYPES, f"{title}: unknown question type {kind}"
        assert kind == "essay" or any(ok for _, ok in answers), f"{title}: no correct answer for: {stem[:60]}"
        questions.append({"type": kind, "points": points, "stem": stem, "answers": answers})
    return title, settings, parts.get("Instructions", ""), questions


def quiz_preview_html(title, settings, instructions, questions):
    out = [f"<h2>{html.escape(title)}</h2>", md_to_html(instructions),
           f"<p><em>Settings: {html.escape(json.dumps(settings))}; {len(questions)} questions, "
           f"{sum(q['points'] for q in questions):g} points</em></p><ol>"]
    for q in questions:
        items = "".join(f"<li>{'<strong>[correct]</strong> ' if ok else ''}{html.escape(a)}</li>" for a, ok in q["answers"])
        out.append(f"<li><p>({q['type']}, {q['points']:g} pts)</p>{md_to_html(q['stem'])}<ul>{items}</ul></li>")
    return "\n".join(out) + "</ol>"


def ensure_groups(course, weights):
    groups = {g["name"]: g for g in get_all(f"/courses/{course}/assignment_groups?per_page=100")}
    for name, weight in weights.items():
        data = {"name": name, "group_weight": weight}
        groups[name] = (api("PUT", f"/courses/{course}/assignment_groups/{groups[name]['id']}", data) if name in groups
                        else api("POST", f"/courses/{course}/assignment_groups", data))[0]
    api("PUT", f"/courses/{course}", {"course[apply_assignment_group_weights]": "true"})
    return groups


def group_id(course, groups, name):
    if name not in groups:
        groups[name] = api("POST", f"/courses/{course}/assignment_groups", {"name": name})[0]
    return groups[name]["id"]


def upsert_assignment(course, name, body, settings, gid):
    found = [a for a in get_all(f"/courses/{course}/assignments?per_page=100&search_term={urllib.parse.quote(name)}")
             if a["name"] == name]
    data = [("assignment[name]", name), ("assignment[description]", body),
            ("assignment[points_possible]", settings["points"]), ("assignment[assignment_group_id]", gid),
            ("assignment[published]", "false")]
    data += [("assignment[submission_types][]", t) for t in settings["submission_types"]]
    if found:
        return api("PUT", f"/courses/{course}/assignments/{found[0]['id']}", data)[0]
    return api("POST", f"/courses/{course}/assignments", data)[0]


def upsert_quiz(course, text, gid):
    title, settings, instructions, questions = parse_quiz(text)
    found = [q for q in get_all(f"/courses/{course}/quizzes?per_page=100&search_term={urllib.parse.quote(title)}")
             if q["title"] == title]
    data = {"quiz[title]": title, "quiz[description]": md_to_html(instructions),
            "quiz[quiz_type]": settings.get("quiz_type", "assignment"), "quiz[time_limit]": settings.get("time_limit_minutes", ""),
            "quiz[allowed_attempts]": settings.get("allowed_attempts", 1),
            "quiz[shuffle_answers]": settings.get("shuffle_answers", "true"), "quiz[published]": "false"}
    if gid is not None:  # practice quizzes are ungraded and have no assignment group
        data["quiz[assignment_group_id]"] = gid
    if found:
        quiz = api("PUT", f"/courses/{course}/quizzes/{found[0]['id']}", data)[0]
        for old in get_all(f"/courses/{course}/quizzes/{quiz['id']}/questions?per_page=100"):
            api("DELETE", f"/courses/{course}/quizzes/{quiz['id']}/questions/{old['id']}")
    else:
        quiz = api("POST", f"/courses/{course}/quizzes", data)[0]
    for n, q in enumerate(questions, start=1):
        qd = [("question[question_name]", f"Question {n}"), ("question[question_text]", md_to_html(q["stem"])),
              ("question[question_type]", QTYPES[q["type"]]), ("question[points_possible]", q["points"]),
              ("question[position]", n)]
        for i, (a, ok) in enumerate(q["answers"]):
            qd += [(f"question[answers][{i}][answer_text]", a), (f"question[answers][{i}][answer_weight]", 100 if ok else 0)]
        api("POST", f"/courses/{course}/quizzes/{quiz['id']}/questions", qd)
    # saving again recalculates points_possible from the questions; it stays unpublished
    api("PUT", f"/courses/{course}/quizzes/{quiz['id']}", {"quiz[notify_of_update]": "false", "quiz[published]": "false"})
    return quiz


def module_parts(folder):
    title, rest = split_title((folder / "module.md").read_text())
    parts = sections(rest)
    extras = [(k, v) for k, v in parts.items() if k not in ("Introduction", "Objectives")]
    cfg = json.loads((folder / "module.json").read_text())
    return title, parts, extras, cfg


def preview(modules_dir, out_dir):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    for folder in sorted(p for p in Path(modules_dir).iterdir() if p.is_dir()):
        title, parts, extras, cfg = module_parts(folder)
        html_parts, links = [], []
        for f in sorted(folder.glob("[0-9]*.md")):
            t, body = split_title(f.read_text())
            links.append(f"<li>Read {html.escape(t)}.</li>")
            html_parts.append(f"<hr><h1>{html.escape(t)}</h1>{md_to_html(body)}")
        for a in cfg.get("assignments", []):
            t, body = split_title((folder / a["file"]).read_text())
            links.append(f"<li>Complete {html.escape(t)}.</li>")
            html_parts.append(f"<hr><h1>{html.escape(t)} ({a['points']} pts, {html.escape(a['group'])})</h1>{md_to_html(body)}")
        for qf in cfg.get("quizzes", []):
            q = parse_quiz((folder / qf).read_text())
            links.append(f"<li>Take the {html.escape(q[0])}.</li>")
            html_parts.append("<hr>" + quiz_preview_html(*q))
        overview = overview_html(title, parts["Introduction"], parts["Objectives"], "<ol>" + "".join(links) + "</ol>",
                                 extras, extras_first=True)
        page = (f"<!doctype html><meta charset='utf-8'><title>{html.escape(title)}</title>"
                "<style>body{font-family:sans-serif;max-width:60em;margin:auto;padding:1em}</style>"
                + overview + "".join(html_parts))
        (out / f"{folder.name}.html").write_text(page)
        print(f"{folder.name}.html")


def build(course, modules_dir, weights):
    groups = ensure_groups(course, weights) if weights else {
        g["name"]: g for g in get_all(f"/courses/{course}/assignment_groups?per_page=100")}
    modules = {m["name"]: m for m in get_all(f"/courses/{course}/modules?per_page=100")}
    for folder in sorted(p for p in Path(modules_dir).iterdir() if p.is_dir()):
        title, parts, extras, cfg = module_parts(folder)
        module = modules.get(title) or api("POST", f"/courses/{course}/modules",
                                           {"module[name]": title, "module[published]": "false"})[0]
        existing = get_all(f"/courses/{course}/modules/{module['id']}/items?per_page=100")
        overview_title = f"{title.split(':')[0]} Overview: {title.split(': ', 1)[-1]}"
        render = lambda acts: overview_html(title, parts["Introduction"], parts["Objectives"], acts, extras, extras_first=True)
        overview = upsert_page(course, overview_title, render(""))
        place(course, module["id"], existing, 1, type="Page", page_url=overview["url"])
        pos, links = 2, []
        for f in sorted(folder.glob("[0-9]*.md")):
            t, body = split_title(f.read_text())
            page = upsert_page(course, t, CSS + md_to_html(body) + JS)
            item = place(course, module["id"], existing, pos, type="Page", page_url=page["url"])
            links.append(f'<li>Read <a href="{item["html_url"]}">{html.escape(t)}</a>.</li>')
            pos += 1
        if cfg.get("assignments") or cfg.get("quizzes"):
            place(course, module["id"], existing, pos, type="SubHeader", title="Assignments and Assessments")
            pos += 1
        for a in cfg.get("assignments", []):
            t, body = split_title((folder / a["file"]).read_text())
            assignment = upsert_assignment(course, t, CSS + md_to_html(body) + JS, a, group_id(course, groups, a["group"]))
            item = place(course, module["id"], existing, pos, type="Assignment", content_id=assignment["id"])
            links.append(f'<li>Complete <a href="{item["html_url"]}">{html.escape(t)}</a>.</li>')
            pos += 1
        for qf in cfg.get("quizzes", []):
            text = (folder / qf).read_text()
            _, settings, _, _ = parse_quiz(text)
            quiz = upsert_quiz(course, text, group_id(course, groups, settings.get("group", "Exams")))
            item = place(course, module["id"], existing, pos, type="Quiz", content_id=quiz["id"])
            links.append(f'<li>Take the <a href="{item["html_url"]}">{html.escape(quiz["title"])}</a>.</li>')
            pos += 1
        upsert_page(course, overview_title, render("<ol>" + "".join(links) + "</ol>"))
        api("PUT", f"/courses/{course}/modules/{module['id']}", {"module[published]": "false"})
        print(f"{title}: {pos - 1} items (unpublished)")


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) == 3 and args[0] == "--preview":
        preview(args[1], args[2])
    elif len(args) in (2, 4):
        weights = json.loads(Path(args[3]).read_text()) if len(args) == 4 and args[2] == "--groups" else None
        build(args[0], args[1], weights)
    else:
        sys.exit(__doc__)
