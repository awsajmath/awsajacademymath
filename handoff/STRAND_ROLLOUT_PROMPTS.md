# Prompts for the other 6 strands (one new Claude Code session per strand)

Start each session at claude.ai/code on repo `timjmills/awsajacademymath` (branch `main`), in a normal or auto mode (not plan). Paste the prompt below, changing STRAND and SLUG on the first line.

| Strand | SLUG |
|---|---|
| Addition and Subtraction | addition-subtraction |
| Multiplication, Division and Operations | multiplication-division-operations |
| Fractions, Decimals and Percentages | fractions-decimals-percentages |
| Measurement | measurement |
| Geometry | geometry |
| Statistics and Data | statistics-data |

---

```
STRAND = Addition and Subtraction, SLUG = addition-subtraction

You are rolling out the SPED/ELL improvements to one strand of the Awsaj Math site (math PK4 to G5 for SPED and ELL students, almost all at the very beginning level of English). Counting and Place Value was the pilot; do the same for STRAND.

GitHub only. Work on a new branch `strand-SLUG` from main and push it often. Never push to main. Never run wrangler or deploy to Cloudflare; Tim deploys later.

Read first, on main: handoff/DESIGN_RULES.md (every rule, and look at the example pictures it links), handoff/SPED_ELL_DECISIONS.md, handoff/PRESKILLS_PLAN.md, handoff/WHO_IS_DOING_WHAT.md, handoff/README.md. Then study the Counting and Place Value pilot on these branches (git fetch them; they may be newer than when this prompt was written): preskills-pilot (handoff/PRESKILLS_PILOT_REPORT.md, lessons/_kit/preskills/, lessons/_kit/tests/preskills_cpv.json), weekly-quiz-pilot (the weekly quiz renderer and handoff/WEEKLY_QUIZ_PILOT_REPORT.md), cpv-lesson-fixes (handoff/cpv-lesson-fixes/REPORT.md) and the audits on audit-reports-4dec (handoff/audits/). Reuse the pilot's code and formats; do not invent new ones. If a pilot piece is not finished yet, do the parts that are settled first and come back to it.

Do, for STRAND only, in this order:
1. Preskills: for every STRAND grade level unit AND Intervention rung, pick 2 to 4 preskills from the critical path (earliest skill first), 2 questions each, and the review lesson for each preskill. Then build the short pre-assessment: Preskills + 3 core unit questions, about 10 minutes. The key gives teacher-decides guidance: 1 wrong = "Weak. Best to do the review lesson."; 2 wrong = "Do the review lesson before the unit." Write new files like lessons/_kit/tests/preskills_SLUG.json, as the pilot did.
2. Review lessons: one short lesson per preskill (15 to 20 min; objects, then pictures, then numbers; a picture option from the start; Group view for the instructional assistant).
3. Weekly quizzes for both pathways: 6 to 8 questions, about 10 minutes; most on this week's lessons, 2 or 3 spaced review; each pacing (Standard, Priority, Essential); paper, key and items.json, using the pilot's renderer.
4. Lesson fixes from the audits for STRAND lessons: plain-English word problems (same math), a partly worked "We do" step, at least 3 problems of one type in a row before switching, and pictures where a problem says to use objects.
5. Run paper_cutouts.py on every new or changed assessment or quiz folder, and look at the cut-outs.

Rules: DESIGN_RULES.md always. One box per digit for every number answer; choices as option 5 (lettered list at the bottom, one per line); no big empty space; no speaker icons; "assessment" never "test"; "instructional assistant" never TA; US spelling; no em dashes; no student data or real Qatar IDs. Stage files by explicit path (never git add -A); never commit lessons/index.json. Don't edit lessons/player/, lessons/_kit/tk (the tool frame branch) or existing lessons/tests/*/items.json lines that branches audit-assessments or fix-answer-choices change; if you must, list them in your report.

Check before each push: run the "Checks before you push" list in DESIGN_RULES.md. Serve the repo (python3 -m http.server <port>) and run node lessons/_kit/handoff/team/tests/menus_test.js <port> (0 failed; then git checkout -- lessons/_kit/handoff/team/qa). Take screenshots of samples into handoff/strand-SLUG/.

Write handoff/strand-SLUG/REPORT.md covering: what was built, counts, sample screenshots, every check's result, and anything Tim must decide. Update handoff/WHO_IS_DOING_WHAT.md on your branch to show STRAND taken. If you run low on usage, commit and push a WIP commit saying what's done and what's left.

If something won't work after a fair try, write it down and move on. If a fix is hard to get right at medium effort, say so in the report so Tim can rerun it at high effort.
```
