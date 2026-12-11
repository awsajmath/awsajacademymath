# M13 missing slot: status and the full re-render (11 Dec 2026, branch m13-build)

## Done in this pass (source, CSS and generators only; no mass output committed, no PDF printed)
- Slides: lessons/player/player.js seqGlue (box kept in the sequence on one line; no space before a comma after a box).
- Papers: lessons/paper/paper.js (seqSplit, seqFact, seqWrapDom, work-line join) and .pp-seq in PRINT_CSS and paper.css.
- K quick facts: lessons/_kit/warmup/render.py (form seq: display "seq", answer_line "a, b, c, ___").
- Fit model: lessons/_kit/warmup/fit.py (the sequence run is one unbreakable piece, so the scheduler sees the wider card).
- Slide source: lessons/_kit/render_html.py plain() (no space between a box and the comma after it).
- 4 defs: the box moved into the sequence's own line (k_make_equal_groups_grouping, k_understand_20,
  g2_subtract_2digit_from_3digit, g3_measure_estimate_mass_liquid_volume).
- Scan tools: lessons/_kit/handoff/team/tests/missing_slot_scan.py, missing_slot_browser.js. List: LIST.md, items.tsv.
- Verified on a scratch re-render (not committed; kept at /tmp/m13-scratch on the build machine): all 119 K lessons' warm-up and homework papers, fluency/K.json,
  g1-10-more-10-less and g3-multiply-three-numbers papers.

## IMPORTANT before or with the merge
paper.js draws the OLD K data the new way at once. With the old landed K data, 70 K papers (53 warm-ups, 17 homework)
need 2 pages (text shrunk to 85%) because the sequence facts now take 2 of the 3 fact columns. paper_player_test fails 3
checks for this reason (k-part-whole-model homework-core, its extra page); it passes with that paper re-rendered. So land
the K re-render (step 1 below, K at least) in the same merge, or right after it. Re-rendered, 1 of 238 K warm-ups is still 2
pages: k-part-whole-model warmup-support (fit.py says 23 mm over; the scheduler found no swap). Check it after the render.

## Commands for the full re-render (run from the repo root in a worktree on main after the merge)
Start a server for checks: `python3 -m http.server PORT` (a free port).

1. Warm-up and homework papers (JSON; the paper player makes slides, keys and prints from them). The scheduler re-plans every
   paper, so expect many other changes too (the landed papers predate later builds, e.g. Support fact pictures):
   ```bash
   cd lessons/_kit
   for G in K G1 G2 G3; do python3 -m warmup.render --out /tmp/m13render --grade $G; done   # K about 5 min; PK, G4, G5 have no sequence items
   cd ../.. && python3 lessons/_kit/land_papers.py --dir /tmp/m13render --check && python3 lessons/_kit/land_papers.py --dir /tmp/m13render
   python3 lessons/_kit/land_papers.py --parts-only
   ```
2. Fluency ladders (the Easier / Harder facts): `cd lessons/_kit && python3 -m warmup.ladder K` (or no grade: every grade).
3. Slides and sheets of the 4 changed defs (render_site.py also writes sheet.pdf and updates lessons/index.json: do not
   commit index.json): `cd lessons/_kit && python3 render_site.py K_Make_equal_groups_grouping K_Understand_20 G2_Subtract_2digit_from_3digit G3_Measure_and_estimate_mass_and_liquid_volume`.
   This re-prints those 4 lessons' sheet.pdf (and extra.pdf).
4. Slides with "[box] ," (131 places, LIST.md items.tsv kind "stray space before comma"): the player already drops the space;
   the HTML is clean after the next render_site.py of those lessons (optional).
5. Re-print any PDFs the S10 pipeline prints for these papers after step 1 (paper PDFs are not in the repo).
6. Check:
   ```bash
   python3 lessons/_kit/handoff/team/tests/missing_slot_scan.py . --md            # "seq fact, old data" should be 0
   ls lessons/papers/k-*/warmup-*.json lessons/papers/k-*/homework-*.json > /tmp/k.txt
   node lessons/_kit/handoff/team/tests/missing_slot_browser.js PORT --slides=K --papers=@/tmp/k.txt --jobs=8   # offLine 0, overflow 0, paper pages
   ```
   then the merge test list (paper_player, papers_land, slide_fit3, sequence_timeline, probsteps, menus ...).

## Not done
- 3 exit-ticket prompts with "___" written in the words (LIST.md, "blank in the question words"): need a look at their
  lessons' exit data.
- warmup/render.py fact_html (the old pilot check page) still prints "20, 30, 40," without a box; it is not a student page.
