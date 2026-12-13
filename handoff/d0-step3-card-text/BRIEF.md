# Prompt: finish the K-3 Concrete/visual card text pass (D0 step 3)

Repo: awsajmath/awsajacademymath. Read handoff/PLAN.md and the handoff folder first, plus
/mnt/project-files/d0/D0_PLAN_11DEC.md (step 3) and the audit handoff/cpa-audit/REPORT.md on branch duet-reports
(Part 5 and the G3 section).

## Where to push (Tim, 13 Dec)
- Keep working on branch **claude/project-thread-tfhk8y** (head **ec6852b012**, based on main c51ddd17f0). Pull main and
  merge it into that branch before you start and before each push.
- Push only to that branch. Open a **draft PR** from it (none exists yet), assign timjmills and request his review.
- **Never push to main** without Tim's yes. Leave steps-guide-guard unmerged.

## How to work (Tim's standing rules)
- Claude Fable 5.2 designs and reviews every look and checks quality. Opus builds. Subagents start at medium effort;
  if a check fails (pedagogy, ELL/SPED wording, visual quality, math), redo at high, then extra high. Never max.
- **Anything new needs mockups first**: before (left) and after (right), side by side, shown to Tim BEFORE building.
- Ask questions as decision cards with options and a recommendation, ONE at a time; next only after his answer.
- Student-friendly, uncluttered, large visuals, clear teaching for ELL and SPED, mathematically correct. Problems use
  big blue circled numbers. Plain Class echo wording (no rhymes). "groups of" not "lots of", "jump" not "hop".
  US spelling, no em dashes, CCSS (US) grade pacing.

## Where the card text lives
- Each K-3 problem's "Concrete/visual access" card is a `<details class="gsupport">` block inside
  `window.LESSON.guideSlides` (list, one HTML string per slide, `<div class="gq">` per problem) AND
  `window.LESSON.guideProblems` (dict, value.html) in `lessons/<slug>/index.html`. Parts: Concrete (hands-on) list +
  `gstool data-role="concrete"` button, Visual list + `gstool data-role="visual"` button, Teacher words, More ideas.
- `lessons/_kit/defs/*.py` (SP(...) / _gd(support=...)) are OLDER than the live pages: post-render scripts have
  already changed words there. So the pass is applied to index.html by a re-runnable script, not by editing defs.
- `lessons/_kit/card_text_k3.py` (new, on the branch): `apply [slug...]` / `check [slug...]`. Data
  `lessons/_kit/card_text_k3.json`: per slug a list of {slide, part, old{concrete,visual}, new{concrete?, visual?,
  concrete_tool?, visual_tool?}, fix, floor?}. It matches a card by its OLD lists (prefers the entry for that slide), so
  it is safe to re-run; it also changes lots of -> groups of, hop -> jump in text on every K-3 card. It never touches
  How to do it / Introduce / Teaching point / ELL / Tier 2-3, so students_say.py and tier23.py keys are unchanged.
- **After any re-render**, run it with the other post-render scripts (see the GOTCHA list: teacher_wording.py --write,
  student_fourth.py --write, reprint_text.py, students_say.py apply, tier23.py apply, guide_steps_fill.py,
  land_papers.py --parts-only) and then `python3 lessons/_kit/card_text_k3.py apply`.

## Scripts and data (project files)
- /mnt/project-files/d0/step3/scripts/scan.py (all K-3 cards -> cards.jsonl), flags.py (flags -> flags.json),
  mk_q5.py + shot.js (mockup render; Python has no playwright here, Node does).
- /mnt/project-files/d0/step3/RULES.md: the rewrite rules given to the writers (with the post-pilot Clarifications).
  catalog.json: built/planned tools with setup keys (from lessons/_kit/tools_catalog.py).
- data/: cards_before.jsonl / cards_after.jsonl (scan before and after), flags_before.json, all_out.json (the 3,163
  rewrites), batches_in_out.tgz (the 12 input batches and writer outputs).
- Mockup: mockups/q5-floor-line-before-after.png.

## Counts (12,579 unique K-3 cards; K 2,734, G1 2,965, G2 3,470, G3 3,410)
| Flag | Before | After |
|---|---|---|
| 4-digit numbers in G2/G3 concrete | 439 | 445 (now place value counters; expected to stay) |
| More than ~30 loose pieces | 155 | 58 (check by hand) |
| Folds into 5/7/9/10/11/12 parts | 219 | 23 (mostly halves/fourths false hits) |
| Floor line | 513 (K 159, G1 43, G2 55, G3 256) | 94 (the "Once, whole class" lines + real meter-stick measuring) |
| K visual starting "Draw" | 2,030 | 367 (kept on purpose: no picture, or drawing is the slide's task) |
| Toy objects | 140 | 68 (toy clocks and objects weighed, kept) |
| Rough tool/text mismatch (concrete + visual) | 697 | 343 (rough keyword check) |
4,634 entries matched 3,163 distinct cards; 7,854 card copies changed (cards appear on 2 slides and in guideProblems).

## Decisions (Tim)
- K visual step: point to the slide picture; drawing is a choice on You Do (11 Dec).
- Story objects: counters plus the story ("Put 5 counters. They are the birds."); keep real objects where they are the
  math: balance, scale, ruler, jug, solids, play coins, clocks (11 Dec).
- K-3 ALWAYS has a Make it (hands-on) step, big numbers with place value counters (11 Dec, L6 Q6).
- Floor number line (13 Dec): "floor then desk then picture, but they can move to picture whenever they want".
  The first number-line card in a lesson starts "Once, whole class: tape a floor line from A to B. A student walks
  to N.", then desk number line steps, then "Move to the picture when you are ready." Every other floor card uses a
  counter on a printed desk number line.
- Folds past sixths/eighths use printed fraction strips; loose piles over ~30 use ten rods, place value counters,
  cube sticks or printed arrays. Tool buttons change to match the text.
- G1 O'clock and half past slide 7: real slip. Clock shows 2:30, box held 6. Fixed to 2 in index.html; def answer
  text now "half past 2" so a re-render keeps it (lessons/_kit/defs/g1_oclock_and_half_past.py).

## Done (commit ec6852b012)
- Scan, flags, pilot, 12 writer batches (medium effort), automatic checks (built tools only, no em dash, no hop/lots
  of, every floor card handled, numbers cross-checked; 1 misaligned rewrite dropped: g3-equivalent-lengths slide 12).
- Applied to all 540 K-3 lessons; check shows 0 cards left to change.
- Tests run on the branch: menus 110/0, lessonlist 3057/0, papers_land 8466/0, home 167/0, guide_tabs 677/0 pass;
  paper_player printed only a Node line (re-run and read it); simplify_guide FAILED on
  g3-add-and-subtract-1s-10s-100s-and-1000s slide 11 (lines from lessons/guide3/*.json, not card text: check whether
  it also fails on main). The rest of the list was not run.

## Left to do
1. Run the full test list (handoff/NEXT_SESSION.md "Test list") on the branch merged with main; check paper_player and
   simplify_guide against main. Also tools_catalog.py audit (support tools) and publish.py --check.
2. Quality review with Fable 5.2 on a seeded random sample by grade and flag (about 60 cards), against the real slide
   in the player (?layout=aplus&bar=simple). Writers guessed some K pictures from slide text; spot-check "Point to ..."
   lines. Step up to high effort for any group that fails.
3. Hand-check guessed tool setups (gridmap face, coins price "QR 2.60", ruler mm, barmodel parts > 2, hundred shade,
   datatable answers, fractionstrips fields) by opening the buttons in the player.
4. Leftovers the writers saw but did not change: planned tools still on unflagged cards (estimateline, numeralwrite,
   seqcards, pour/pourfill, fractionofset, storymat), tenframe count 1 / fingers n 2 setups, 43-thousands exchanges,
   "sweets" (US: candy), hoops/play dough/marbles (stock list).
5. Show Tim before/after pictures of a sample (side by side) and the PR, then ask (one card) whether to go live.
6. Write handoff/d0-step3-card-text/NOTE.md in the repo for L6 (other account) saying what changed and that
   card_text_k3.py must run after re-renders.
7. lessons/_kit/materials/<slug>.json (M9 materials) copies card text; it was not regenerated. Tell its owner.

## Do NOT touch
- lessons/player/probsteps.js and Steps CSS (PR 31 go-live).
- PR 66 / branch claude/project-thread-3buu2p (pacing lock, intervention pathways, short lesson, lessons/player/short.js),
  pacing/calendar data and patch_site scripts.
- All assessments (unit pre/post, weekly quizzes, domain exams, strand and rung tests, their render scripts,
  tests/lesson_items.py).
- Short lesson homework, print stamps, folded teacher pages (branch claude/project-thread-9pa2rt).
- Class Progress page, teacher sign-in, tracker API. Fast facts (M2) and the fluency curriculum.
- Tool code and redesigns (lessons/player/tk/*.js, tk.js, tk.css, aplus.js), popup tips, left bar buttons, Board.
- Guide "How to do it" text and the students_say / tier23 data. steps-guide-guard: never merge.
