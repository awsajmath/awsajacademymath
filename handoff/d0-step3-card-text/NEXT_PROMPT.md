# Prompt for Claude Code: finish the K-3 card text pass (D0 step 3)

## START HERE (14 Dec, paused for usage; read STATUS.md "Paused 14 Dec, 09:20" first)
Done: all 38 card text batches merged into the lessons; checks match main (0 would change, escape scan 0 fails,
guide check 37 = main); PR 96 on main and merged in. Fable sample 4: 5 fails of 60, all on question slides (answer
given away by a number in a step or by building the answer; one tool left out a side). All 5 fixed and pushed.
Bar is zero fails, so the job is not finished. Steps 1 to 4 and 6 under "What is left" below are done.

Do next, in order (Opus builds, Fable reviews; start at medium, step up to high or extra high, never max):
1. Fable reviews every question-slide card (about 7,520; `sweep/final/items.json.gz`) against handoff/STYLE_GUIDE.md
   plus the 5 sample-4 patterns (see STATUS.md and `sweep/review_sample4/`): no number in a step that names the
   answer or a missing part, no step or tool setup that builds the answer outright (also for True/False items), no
   "count in 100s" that hands over the total, a tool shows every side or part the problem needs. Fable writes fixes
   as edits_*.json ({"fid", "set", "kinds", "why"}); Opus applies them with `sweep/scripts/merge_final.py`, then
   `rebuild.sh`.
2. Rerun all checks (card_text_k3.py check, verify_final.py, outside.py, escape_scan_test, check_guide3,
   publish.py --check), then Fable sample 5 (new seed, build like `mk_sample4.py`) with zero fails as the bar.
3. Ask Ana the go-live question: one decision card with before/after mockups saved under /mnt/project-files.
4. Browser tests need a headless browser: ask Tim before setting one up.
Later, only when Tim says: re-audit some cards and find why the Opus extra-high pass missed the 5 sample-4 fails
(fids 1885, 4944, 5256 unchanged by it; 6932, 3852 changed for other reasons).
Setup: this session had no page renderer, so agents read each slide's HTML (`sweep/final/FINAL_PROMPT_HTML.md`);
chunks need a `slide_html` field. To rebuild /tmp/s3 and /tmp/w: copy `sweep/scripts/*` to /tmp/w, gunzip the
items.json.gz files into /tmp/s3/final, /tmp/s3/leak and /tmp/s3/multi, copy the edits files beside them, and symlink
the repo to /home/user/awsajacademymath (rebuild.sh uses that path).

Repo awsajmath/awsajacademymath. Branch **claude/project-thread-tfhk8y**. Draft **PR 86** to main. Keep PR 86 a
draft, and post no comment to Tim until Ana says yes.

Read first: this file, `NOTE.md` (what changed, for L6; its counts are out of date, see below), `BRIEF.md` (Ana's
original brief), `handoff/PLAN.md`. Everything below lives in `handoff/d0-step3-card-text/sweep/`.

## Where things stand (14 Dec, work paused by Ana)

Done, committed and pushed (last code commit 41446d069; a later commit only adds handoff files):
1. Full sweep, batches 00 to 85 (Opus, medium), merged into `lessons/_kit/card_text_k3.json`: 10,461 of 12,507
   unique K-3 cards changed (tool 5,614, wording 3,903, picture 3,780, math 3,649, steps 2,826, K picture 384,
   floor 104). Edits: `sweep/edits/`. Merge script: `sweep/scripts/merge_sweep.py`, then `fixcoll.py` (cards with the
   same main text on several slides get slide-specific entries at the front of the slug's list) and `wordfix.py`.
2. Fable 5.2 sample 1 (seed 20261214, 60 cards; `sweep/review2/`): 18 fails, 17 of them answers given away on
   question slides.
3. Answer pass (Opus, high, 37 batches; `sweep/leak/`): 7,491 question-slide cards checked, 4,764 fixed (math 3,552,
   tool 1,434, steps 978, wording 552, picture 23). Merge: `sweep/scripts/merge_leak.py`.
4. Fable sample 2 (`sweep/review3/`, 9 question + 6 teaching cards per grade): 3 fails.
5. Reused-card pass (Opus, high, 8 batches; `sweep/multi/`): 722 cards that show on 2 or more slides got a version per
   slide where needed: 454 slide versions in 266 card groups. Merge: `sweep/scripts/merge_multi.py`.
6. Checks after step 5: card_text_k3.py check 0 would change; outside.py: only g1-o-clock-and-half-past changes
   outside cards (the hand fix); escape_scan_test 4,268 pages 0 failed; check_guide3 37 failures (= main);
   publish.py --check OK. verify3.py: 462 positions, 4 mismatches (cards with no Visual part, known).
7. Fable sample 3 (seed 20261216, 15 per grade: 6 question-slide, 5 teaching, 4 reused; `sweep/review_sample3/`):
   K 7 pass/6 minor/2 fail, G1 10/5/0, G2 10/4/1, G3 6/7/2. All 5 fails are on question slides (teaching 0 of 20):
   3 answers given away by the shape of the steps (tally 5+5+3, "4 ones ... write 1 for the ten", "It is the missing
   part"), 1 tool that opens a clock for a "time line" step, 1 gridmap setup upside down (rows count from the bottom).
   The reviewer's fixes for these 5 are in the result files ("suggested").

In progress, NOT merged (saved in `sweep/final/`):
8. Extra-high pass (Opus, xhigh, prompt `sweep/final/FINAL_PROMPT.md`) over all 7,520 question-slide cards in 38
   batches of 200 (`sweep/final/items.json.gz`; chunk NN = items with fid 200*NN to 200*NN+199, built by
   `sweep/scripts/mk_final.py`). Done: batches 00 to 14, 18, 19 (17 of 38; edits_NN.json, about 1,300 cards
   changed). Not done: 15, 16, 17, 20 to 37 (stopped by a usage limit, then Ana paused work).
   Edit format: {"fid", "set": {...}, "kinds": answer/tool/math/picture/steps/wording, "why"}.

## What is left

1. `git fetch origin && git checkout claude/project-thread-tfhk8y && git merge origin/main` (page conflicts: take
   main's page, then rebuild, see step 4).
2. Scripts in `sweep/scripts/` use /tmp/s3 and /tmp/w paths and expect the repo at /home/claude/awsajacademymath (a
   symlink worked). Put the saved files back there (gunzip items.json.gz) or change the paths. Slide pictures:
   `render_all.py` / `slide_png.py` (weasyprint + pdftoppm) write `/tmp/s3/allpng/<slug>_s<n>.png`.
3. Rebuild the chunks from items.json (200 per chunk) and run the 21 missing batches with FINAL_PROMPT.md, Opus,
   effort extra high (never max). About 10 agents at a time stayed under the usage limit for about 1 hour.
4. Merge all 38 final edit files: write merge_final.py by copying merge_multi.py (items keyed by fid; each edit
   applies to ALL of that item's positions, like merge_leak.py). Also apply the 5 sample-3 fixes. Then
   `bash sweep/scripts/rebuild.sh` (restores every card_text slug from origin/main, re-applies the o'clock hand fix,
   runs apply and check), verify, outside.py, escape_scan_test, check_guide3, publish.py --check.
5. Browser tests (`sweep/scripts/runtests.sh REPO PORT OUTDIR`, list in handoff/NEXT_SESSION.md). Before the answer
   pass these passed: menus, lessonlist, guide_tabs, probsteps 1 to 3, fullscreen_link, regen_buttons,
   sequence_timeline, bigview, textsize, partdots, fb2_feedback. These failed and still need a run on a main checkout
   to compare: paper_player and station_timer (Node crash), papers_land (12, g5 papers), home (1 of 166),
   simplify_guide (known on main), intervention_look, slide_fit3 (pk-compare-length), draw_tools (pen rail).
   Not run: tools_replace, no_tool_tips.
6. Fable 5.2 sample 4 (new seed, medium, 15 per grade with at least 6 question-slide cards; build with
   `sweep/scripts/mk_sample3.py`, prompt `sweep/review_sample3/REVIEW_PROMPT.md`). Bar: no fails. Extra high is the
   last redo level; if it still fails, ask Ana.
7. Commit, merge main, push. Update NOTE.md counts and the PR 86 body (keep the attribution lines; keep draft).
   Tell the L6 thread (PR 87 reads only the Concrete/Visual h5 headings and one li per step in cpa.js: keep them).
8. Report to Ana (counts per kind found and fixed for each pass, sample results 18, 3, 5, then sample 4), then ask
   ONE decision card: mark PR 86 ready and comment to Tim about go-live. Project rule: every question for Ana or Tim
   comes with before/after mockups side by side saved under /mnt/project-files.

Known leftovers to report: 5 cards in g1-estimate-numbers-on-a-number-line have no Visual part; same-slide clashes in
g1-write-numbers-to-100-in-expanded-form slides 4 and 5 and g2-record-the-measurement-data-in-a-table slide 18;
Teacher words can still give answers away (card_text_k3.py does not touch them); "hundred square" is used on 221
slides (US: hundred chart), left as is so cards match slides; k-understand-10 slide 24: `scatter(10, r=16, w=200,
h=120, seed=7)` in `lessons/_kit/defs/_yb38.py` can place only 9 counters, a lesson def bug in
`lessons/_kit/defs/k_understand_10.py` (smaller r or bigger box), not card text; other scatter calls may drop
counters too. L5 thread notes: /mnt/project-files/large/L5/write-it/CARD-NOTES.txt (59 card issues, not used yet).

## Also open
- `k-understand-10` slide 24: set B shows 9 blue counters but the answer says "A and B". Fix it if it is card or
  answer text you may change (not an assessment); otherwise report it.
- Materials lists (M9): `lessons/_kit/materials/<slug>.json` copies the Concrete steps. A trial
  `python3 -I lessons/_kit/materials_build.py` changes 256 files (173 lessons get different items). Leave it to the
  materials owner after go-live; tell Ana.
- Decisions for Ana or Tim: planned tools still on 463 tool rows (pour, seqcards, estimateline, perimeter, shapehunt,
  storymat...); stock items hoops (137 cards), play dough (7), marbles (7); Teacher words with "tick" / "sweets"
  (card_text_k3.py does not touch Teacher words); coin setups with no currency not checked on screen.
- Agent notes from batches 00 to 10 worth a look: card 1102 (balance tool has no melon), 1154 (paper fold 2 by 2
  setup), cards 999 and 1020 (floor walk removed on a strict reading), geoboard shapes set by hand in batch 06.
  Several agents treated Extra Practice / Exit slides with their own answer reveal as answer slides.

## Tim's standing rules
- Push only to claude/project-thread-tfhk8y; merge main in before starting and before each push. Never push to main
  without Tim's yes. Leave steps-guide-guard unmerged.
- Fable 5.2 designs and reviews every look and checks quality; Opus builds. Subagents start at medium; if a check fails
  redo at high, then extra high. Never max.
- Anything new needs mockups first: before (left) and after (right), shown to Tim before building.
- Questions as decision cards with options and a recommendation, one at a time.
- Student-friendly, uncluttered, ELL and SPED clear, mathematically correct; big blue circled problem numbers; plain
  Class echo wording, no rhymes; "groups of" not "lots of"; "jump" not "hop"; US spelling; no em dashes; CCSS pacing.
- Plan rules: never commit lessons/index.json; never touch lessons/tests/strand-measurement; say "assessment" not
  "test" and "instructional assistant" not "TA".
- Stop and ask before anything live or that cannot be undone, or that reaches someone outside the project.

## Do NOT touch
- lessons/player/probsteps.js and Steps CSS.
- PR 66 / branch claude/project-thread-3buu2p (pacing lock, intervention pathways, short lesson, short.js), pacing and
  calendar data, patch_site scripts.
- All assessments (unit pre/post, weekly quizzes, domain exams, strand and rung tests, their render scripts,
  tests/lesson_items.py).
- Short lesson homework, print stamps, folded teacher pages (branch claude/project-thread-9pa2rt).
- Class Progress page, teacher sign-in, tracker API. Fast facts (M2) and the fluency curriculum.
- Tool code and redesigns (lessons/player/tk/*.js, tk.js, tk.css, aplus.js), popup tips, left bar buttons, Board.
- Guide "How to do it" text and the students_say / tier23 data. steps-guide-guard: never merge.
