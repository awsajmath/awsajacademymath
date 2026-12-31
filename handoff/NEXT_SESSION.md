# Next session: coordinator handoff (written 7 Dec 2026)

> **31 Dec: read `handoff/WHERE_WE_ARE.md` first.**

**Job order: follow handoff/PLAN.md (smallest to largest, all jobs in one list). This file keeps the details, rules, tests and merge steps.**

Read this first. It replaces the "what's next" parts of `handoff/NEXT_JOBS.md`. All teaching decisions are in `handoff/SPED_ELL_DECISIONS.md`. The repo guide is `lessons/HANDOFF.md`. The pedagogy source is `handoff/pedagogy/Atomisation_Lesson_Planner_V20.md`: follow its pedagogy, not its lesson make-up.

## Who and how
- **Tim** (teacher, decision maker) directs. He tests on the live site: https://awsajmath.github.io/awsajacademymath/
- **Repo:** awsajmath/awsajacademymath. `main` is the source of truth.
- **Coordinator style:** run agent teams of 3-5 jobs. Each job:
  - works in its own worktree and branch;
  - merges origin/main;
  - runs the full test list;
  - pushes its branch.

  The coordinator merges to main as soon as tests pass, then sends Tim before/after screenshots (deviceScaleFactor 2).
- **Ask Tim** questions one at a time, with suggested answers (an AskUserQuestion-style panel). For any visual change he wants **3 mockups** first, and he picks one.
- **Usage caps:** Tim gives numbers as "5-hour% / weekly%" and sets the limits each time. Stop unfinished agents a few points before a cap, and make them push their work in progress first.
- **Standing rule:** every fix is **spot-checked across the curriculum** before it is done:
  - every grade PK4-G5 plus intervention;
  - every form: slides, sheet/PDF view, papers, homework, assessments and keys, big view, Guide, Steps.

  Report counts before and after, and keep each scan tool in `lessons/_kit/handoff/team/tests/`.

## Test list (run on a merge with main before pushing)
Start a static server on a free port (`python3 -m http.server PORT`), then run `node lessons/_kit/handoff/team/tests/<t>_test.js PORT` for:

menus, lessonlist, paper_player, papers_land, home, guide_tabs, simplify_guide, probsteps, probsteps2, probsteps3, fullscreen_link, station_timer, regen_buttons, intervention_look, slide_fit3, draw_tools, sequence_timeline, bigview, textsize, partdots, fb2_feedback, tools_replace, no_tool_tips

Also run:
- `python3 lessons/guide3/check_guide3.py`
- `escape_scan_test.py`
- `publish.py --check` (find them with `git ls-files | grep`)
- `node lessons/_kit/tool_check.js` when a lesson's problems, answers or tools changed (Tim, 25 Dec). It plays the Best tools of every problem that changed and takes off the ones that do not end on the answer. Commit `lessons/_kit/tool_check.json`, `lessons/player/toolsoff.js` and `handoff/tool-check/to-fix.csv`. Read what it took off: fix the tool, or use `--fine` when the tool is right. The publish workflows run the same check for lessons nobody checked. After a change in a tool's own code, name the lessons to check, because their problems did not change.

Known failures already on main: simplify_bar and nopencil.

Then run `git clean -fdq lessons/_kit/handoff/team/qa`, and delete any stray port-number folder in the repo root.

Useful scans: `slide_overlap_scan.js`, `options_scan.js`, `guide_focus_scan.js`, `picfill_audit.js`, `tests/key_plan_scan.py`, `wordprob_scan`.

## Practical notes
- **Disk is small.** Remove merged worktrees with `git worktree remove --force <path>`, and delete scratch copies.
- **Use `timeout 90`** (or 120) on git push and fetch: they sometimes hang.
- **Merge without a checkout** when main has moved:
  ```bash
  T=$(git merge-tree --write-tree origin/main origin/<b>)
  C=$(git commit-tree $T -p origin/main -p origin/<b> -m "Merge <b>")
  git push origin $C:main
  ```
- **Run long tests in the foreground with timeouts.** Agents that end their turn "waiting for a background job" stall.
- **Another Claude session also pushes to main** (for example "Full screen on the lower left; sign up"). Always merge, never force-push.

## Done recently (on main)
- **Steps batch 3:** house style, number lines, larger addend.
- **Layout C:** a 48 px left pen rail; Pen and Magic pen flyouts with the same Size and Transparency sliders; instant clear, eraser, undo/redo, zoom, two-finger pan; no bottom bar (its buttons are an icon row at the foot of the right panel).
- **Aa text size** (site-wide).
- **Top part bar:**
  - its circles follow the PDF;
  - clicking a part or a circle goes there.
- **Bug fixes:**
  - no empty Supports box;
  - the focus frame matches the problem;
  - slide overlap: the I CAN line and the header keep their room when a lesson opens from the PDF view (3694 slides with a hit before, 0 after).
- **Tools:**
  - an auto-opened tool replaces the previous problem's auto tool; a click adds;
  - no automatic tool tips.
- **Kid page numbers:** a blue circle with the number only.
- **Assessments:**
  - space round 2;
  - 4 keys fixed.
- **Bigger pictures:** picfill-2 (Learn and Check).
- **G2 word problems:** Read, Circle, Draw, Write, Solve.
- **Feedback/Options** on every problem, slide and assessment.
- **About page** (dark design).

## Jobs to run next (in this order)

### 1. Regeneration engine coverage, number strands (job 5b): 4 agents, one per strand
- **Coverage today** is 3,468 / 7,960 lesson problems (44%):

  | Strand | Covered |
  |---|---|
  | Counting and place value (CPV) | 42% |
  | Addition and subtraction | 43% |
  | Fractions, decimals, percentages | 52% |
  | Multiplication and division | 35% (PK 0%) |

  Measure it with `lessons/regen/coverage.py` and `coverage_strands.py`.
- **Target:** 80%+ per strand. Each new generator must be made-and-checked:
  - the same model as the lesson;
  - the right grade range;
  - one step Easier or Harder;
  - a full-size picture;
  - a matching printed Practice page (8 problems + key, never repeating).
- **Ladder rule:** "Easier / Harder: a full ladder for every problem" in SPED_ELL_DECISIONS. Harder order is bigger numbers, then reasoning, then Grade 6.
- **Fix the known gap.** Strand types only get `{grade}` as params, so Easier/Same/Harder use the grade default instead of the lesson problem's own numbers and direction (e.g. "1 less than 17" regenerates as "10 more than 82"). Give strand types the lesson's tier and wording like the CPV types.
- **Open questions from regen-practice-3:**
  - True/False should follow the lesson's own Yes/No wording (recommended);
  - make "Circle True or False for each one" as 3 sentences on one card (recommended).
- **Code:**
  - `lessons/regen/` (regen.js, ladder.js, strands/*.js and *_rules.json, types/);
  - the player's corner menu (lessons/player/probmenu.js, regenbtns.js).

### 2. Word-problem bank: 1 agent, alongside job 1
- **Today** only 4 small story banks exist in `lessons/regen/banks/` (compare, moreless, round, tensones). One G2 bank is too small for an 8-problem Practice page.
- **Build banks for G1-G5:**
  - by schema: **Put together / Take away / Compare / Equal groups / Times as many**;
  - with numbers fitted to each lesson's level, and names and settings that suit Qatari SPED/ELL students;
  - in the Read, Circle, Draw, Write, Solve routine used in the G2 rewrite.
- **Vocabulary lines** such as "Difference: take away." and "135 fewer: subtract." are GOOD (Tim, 6 Dec): keep them.
- **Connect the bank** to Regenerate and Practice, so word problems get Easier/Same/Harder.

### 3. Regeneration coverage, other strands (job 5c): measurement, geometry, time, money, statistics
These start from near zero. Add them to coverage.py, build generators by the same rules, and run two rounds.

### 4. Steps full pass, G1-G3 first (Tim said it waits for his go: ask first)
- Put the house style on every problem:
  - a "We find" goal line;
  - one short step per Next, earlier steps greyed;
  - a picture that matches the problem, large and centred;
  - a Why? pill at the end;
  - stacked fractions;
  - number lines in context with jumps to scale;
  - count on from the larger addend.
- Also build the new Steps models:
  - the bar model for word problems;
  - skip counting for multiplication and division facts 0-12;
  - division with DMSB (letters with a word and icon);
  - fraction of an amount (1/4 of 16 as a double bar, or a circle cut into 4 with one part highlighted).
- Audit tools are in `handoff/steps-audit/`.

### 5. Word problems for G1 and G3: the same rewrite as G2 (branch rewrite-wordprob was the G2 model)

### 6. Answer keys re-render (mostly machine time)
- `tests/key_plan_scan.py`: of 642 assessment keys, 303 still have the taller title and 172 have blocks off the student plan.
- Fix: run `assessment_space.py --pdf` on each (about 20 s each). This adds the red "Answer key" pill and match_student.

### 7. Smaller follow-ups
- **Warm-up boxes** with small pictures (7 in the picfill sample).
- **The Feedback corner button on Learn slides** takes about 60 px of the slide. On PDF-only sheet pages it sits over the header. Ask Tim if this is OK.
- **Branch `pen-rail-44`** (untested): 44 px touch targets on the rail and panel row. Test, then show Tim.
- **The fact routine "A1-class"** (approved):
  - whole class;
  - an optional 1-2 min timer;
  - the teacher marks each fact;
  - a 90% threshold, changeable in Settings;
  - class charts.
- **The warm-up gear after the timer:** Easier / Same / Harder / Print ("Only these problems" or "Fill the page", each with a key) / Lesson, plus tap-to-magnify. Check what the new Options button already covers.

### 8. Older queue
- the 1d-2 Learn slides job;
- Guide section pins;
- interactive strips;
- G5 pictures;
- shared picture patterns;
- K/PK recheck;
- 35 G4 Guide lines.

Help pages come last, once the pages are final.

### Needs Tim
- Ops-algebra review (`handoff/ops-algebra-strand/review/review.pdf`).
- Printed steps key.
- Drive upload.
- The Cloudflare token.
- Unite the Steps and Guide wording: Tim said "unite", the how is to be discussed.
