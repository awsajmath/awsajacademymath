# Awsaj Math Curriculum

The Elementary Math site of Awsaj Academy, PK4 to Grade 5: the year's calendar at three paces (Standard, Priority, Essential), the lessons, the Intervention pathway, assessments, Number Fluency, Help and the teacher PD.

- **Live site:** https://awsajmath.cultivatingthedigital.org
- **The same site on GitHub Pages:** https://awsajmath.github.io/awsajacademymath/
- **Carrying on the work?** Start with [handoff/WHERE_WE_ARE.md](handoff/WHERE_WE_ARE.md). The job list is [handoff/PLAN.md](handoff/PLAN.md).

## What is where

| Path | What it is |
|---|---|
| `index.html` | Home, the grade pages, the calendar and the assessment lists, in one page. It loads its other parts from `home/`. |
| `home/` | Home, My Teaching, pacing, search, Help, printing and groups. |
| `lessons/<grade>-<title>/` | One folder for each lesson: slides, student papers, keys, Extra Practice and cards. |
| `lessons/player/` | The shared lesson player, the tools, Steps and Show me. |
| `lessons/intervention/` | The Intervention pathway, by strand and grade step. |
| `lessons/tests/` | Unit, strand and domain assessments and weekly quizzes, with keys. |
| `number-fluency.html` | Number Fluency: practice sheets and drills. |
| `pd/session/`, `pd-mode.html` | The January 3, 2027 PD: slides, the PD book and the switch between them and the site. |
| `lessons/_kit/` | The build tools and checks. Not published. |
| `handoff/` | Notes for whoever carries on. Not published. |
| `tracker/` | The parts of the sign-in and feedback Worker that are kept here. |
| `old/` | The curriculum before the change to CCSS order. Kept here, not published. |

## How a change goes live

1. Work on a branch and open a pull request to `main`.
2. Run `python3 lessons/_kit/before_publish.py --no-player` before the merge. Run it without `--no-player` for the browser parts too (they need Playwright; the PDF part needs PyMuPDF).
3. A merge to `main` starts two runs, "Publish GitHub Pages" and "Deploy Cloudflare site". Both run the same checks first, and publish nothing when a check finds a fault. A change shows on the site about 20 minutes later. A new merge stops a run that is still going and starts it again.

Nothing is deployed by hand. What the site leaves out is one list, `EXCLUDE` in `lessons/_kit/publish.py`; `publish.py --write` makes `_config.yml`, `.assetsignore` and the packed lesson files in `lessons/bundles/` from it.

The Cloudflare Worker of the site is `awsaj-math`. Never deploy to `awsaj-math-tracker-api`: that Worker is sign-in, My Teaching and feedback.

## Sign-in and feedback

The tracker is a separate Cloudflare Worker (`awsaj-math-tracker-api`) with a D1 database. The addresses it accepts are listed in `tracker/feedback.js`; a new site address has to be added there and in the Worker's `ALLOW_ORIGIN` setting, or sign-in fails with "Failed to fetch".

**No student data in this repository, on the site or in the tracker.** The tracker holds teacher feedback and "taught" marks only. Student records (names, school IDs, scores, levels, groups) stay with the school. The Worker refuses any request body with a field named `student`, `name`, `id` or `score` (any letter case, at any depth) with HTTP 400: `tracker/student_guard.js`, tested by `node tracker/test/student_guard_test.mjs`. The site sends a typed teacher name as `teacher` and tool values as JSON text, so its own notes pass. `tracker/DEPLOY.md` says how to paste the guard into the Worker.

For scores, teachers download a blank Excel class tracker from the Assessments page and keep it themselves.

## The calendar

The calendar is in `index.html` and follows the school calendar. It is changed by scripts, not by hand: for example `lessons/_kit/pacing_jan_week.py` (week 15 is January 4 to 7, 2027) and `lessons/_kit/pacing_school_days.py`, whose `--check` looks for lessons on closed days. After a change, `publish.py --write` makes `home/calendar.js`, the search and the packed files again. It does not make `home/sequence.json`, `home/sequence-intervention.json` or the PD book's `first-steps.json` again.
