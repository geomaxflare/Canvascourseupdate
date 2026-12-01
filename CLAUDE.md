# Canvas course update tools (LCCC)

Tools and content for updating Lorain County Community College Canvas courses through the
Canvas REST API. The instructor is George Taylor. Canvas lives at https://canvas.lorainccc.edu
(the same instance as lorainccc.instructure.com URLs). The API token is in the `canvasapikey`
environment variable; never print it or commit it.

## Courses worked on so far

| Course | ID | Notes |
| --- | --- | --- |
| DATA 110 Intro to Data Analytics, Fa26 (main section) | 96040 | Pages fixed for links and alt text; Module 9 Data Governance rewritten; Module 11 More Statistics and Module 12 AI Fluency built (unpublished) |
| DATA 110 Fa26 W101 (online section) | 96498 | Graded Case Studies in Ethics and Data Governance Scorecard |
| DATA 205 Managing Data for Analytics, Fa26 W600 (unpublished shell) | 96045 | Six modules built from Markdown in `data205/`; Module 1 rewritten at college level as a pilot, Modules 2-6 still at the earlier level |
| DATA 205 Fa26 W100 (live) | 96042 | Reference for the DesignPLUS module overview design |
| DATA 130 Ethical and Legal Framework of Big Data, Common Course (unpublished shell) | 100197 | Start Here module (built unpublished from `data130/start-here/`, pages copied from 96042) plus eight content modules. New textbook: Kirsten Martin, *Ethics of Data and Analytics: Concepts and Cases* (Routledge/Auerbach, 2022). Eight modules built unpublished from `data130/modules/` (case analysis per module, four-part research project, Canvas midterm and final quizzes); grade weights 25/25/25/25 in `data130/groups.json` |

## Tools

- `canvas_pages.py`: `pull` all pages to `pages/`, `push <slug>...` with an automatic backup to `backups/`; `upload_file(course, path, folder)` helper. Set `CANVAS_COURSE_ID` to target a course (default 96040).
- `set_alts.py alts.json`: set image alt text on pages (JSON maps page slug to {file_id: alt}).
- `canvas_assignments.py`: `list`, `show <id>`, `pull <id>` (downloads submissions to `submissions/<id>/` and extracts text from .docx and .pdf), `grade <id> grades.json` (scores only, never comments), `comment <id> comments.json`.
- `build_modules.py <course> <content_dir>`: build new unpublished modules from Markdown folders (`data205/` layout). Overview pages use the LCCC DesignPLUS template.
- `update_module.py <course> <content_dir>`: fill an existing module from Markdown plus `module.json` (pages, assignments, trailing items); supports `only_visible_to_overrides` assignments. Examples: `data110/module11-more-stats/`, `data110/module12-ai-fluency/`.
- `build_course.py <course> <modules_dir> [--groups groups.json]`: build a whole course (modules, pages, assignments, Classic Quizzes from Markdown question files, weighted assignment groups), all unpublished. `--preview <modules_dir> <out_dir>` renders HTML locally without calling Canvas. Example: `data130/`.
- `build_start_here.py <course> <content_dir>`: build a Start Here module from `start_here.json`: copies LCCC template pages from an earlier course (drops DesignPLUS instructor-note blocks, applies exact-match edits, copies referenced images into the target course's "Start Here" folder), plus new Markdown pages, an ungraded discussion, and a quiz. `--preview <content_dir> <out_dir>` renders locally. Example: `data130/start-here/` (copied from DATA 205 W100, 96042).
- The Markdown converter supports `###` headings, paragraphs, `-` and numbered lists (numbering continues across code blocks), fenced code, pipe tables, `**bold**`, `*italic*`, inline code, links, and `![alt](url)` images on their own line. No nested lists or blockquotes.

## How the instructor likes to work

- Show drafts and suggested grades first; apply to Canvas only after approval ("apply"). Build new content unpublished.
- Before any push, confirm the live page has not changed since it was pulled; verify after pushing by reading it back.
- Student work is FERPA-protected: `pages/`, `proposed/`, `backups/`, and `submissions/` are git-ignored and must never be committed or shared.
- Grading process: pull submissions, read every one, build an answer key, present a per-question table with notes and decisions; then enter scores with `grade` (no comments unless asked). Whole-class feedback goes in a one-page video transcript doc instead of individual comments.
- Course design: TILT (Purpose, Task, Criteria) for modules and assignments; readings tied to specific textbook sections; worked examples from data students already used (census SQL cleaning, mtcars, Titanic, taxi data); verify every quoted statistic independently.
- Writing: plain language, no unverified facts or current-events statistics unless asked; cite sources.

## Environment notes

- Canvas normalizes HTML on save; `push` stores Canvas's saved version so later edits start from live content.
- Alt text saved by Canvas can contain a raw `>`; match `<img>` tags with an attribute-aware regex (see `set_alts.py`).
- File downloads redirect through canvas-user-content.com and inst-fs-iad-prod.inscloudgate.net (allowed).
- oreilly.com is blocked from the cloud session; confirm book chapters via search. sinclair.edu is allowed.
- Rendering images: Node Playwright with the preinstalled Chromium (see the SVG to PNG approach used for `data110/module12-ai-fluency/images/`).
