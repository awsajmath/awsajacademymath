# picture-fixes-g5 (job M7): status (Grade 5, NEXT_JOBS job 4, same route as G3 and G4)

Branch `m7-build` (local, not pushed), made fresh from origin/main 085f8a0dbc.
Audit: `handoff/picture-audit/G5.md` on branch `picture-audit-g5` (wrong 12, misleading 154, cosmetic about 140 rows) and
`SUMMARY.md` on `picture-audit-all`.

## How it was done
- Only SOURCE was taken from the old branch `picture-fixes-g5` (it shares no history with main, so each file was merged
  3-way from its own commits a6beb3a0b0, d609a50e7f..a929417c99): new `defs/_g5_pics.py`, `_g5_algebra.py` (function
  machine undo row), `_cc_b6`, `_yb17`, `_yb51`, `_yb56`, `_yb58`, `_yb59_ang`, `_yb60`, `_yb65` and 60 G5 lesson defs.
  3 conflicts resolved by hand (multiply-fractions-by-integers, proportion-problems, solve-multi-step-problems: main's US
  wording kept). No generated file came from the old branch; its guide3 files were not taken (main's are newer).
- New shared fixes (render_html.py): a stacked fraction inside a slide choice keeps its bar; a box over 1,000 stacks on
  slides like a box over 100.
- Def fixes where an answer box led to a wrong answer: numbers-to-10000000 (also 5,002,000), proportion-problems
  (Shop A / Shop B to circle, price box QR 1.40), read-and-write-numbers-to-10000000, generate-two-sequences,
  2-step function machines (One step: x 24), find-pairs-of-values (open answer: plain boxes).
- All 135 G5 lessons re-rendered (render_site), group views (render_group G5_), `land_papers.py --parts-only`.
  135 guide3 files realigned (old lines follow their problem; same tool as cpv-lesson-fixes): check_guide3 0.
- Page numbers (S10): the renderer puts the blue page number at the top right itself; all 263 re-printed G5 sheet and
  Extra Practice pages have it (checked in every file, pagenum_test passes).
- S18: new `lessons/_kit/wrap_space.py` (+ `wrap_space.js`) gives a wrapped number sentence line-height 2.1 where the
  problem has room, re-prints the PDF and puts the page back if the page count would change. Run on the 263 re-printed
  pages: 230 sentences spaced (g5-numbers-to-1000000 p5 keeps Tim's spacing this way).

## Wrong rows (12)
| Row | Lesson | State |
|---|---|---|
| 70 | 11 lessons: "&lt;" / "&gt;" printed as code | fixed (main's renderer, on re-render) |
| 169 | convert-customary-units slide 17: "<" choice missing | fixed (re-render: <, >, = as choice boxes) |
| 175 | decimal-and-fraction-equivalents: fractions lose their bar | fixed (render_html: choices and box over 1,000) |
| 176, 287 | 1/1,000 split as "1/1 ,000" | fixed (no split left in either lesson) |
| 232 | fractions-as-division: fractions lose their bar | fixed (render_html) |
| 256 | powers-of-10 exponents extra Q4: order boxes | fixed (boxes now 6.5, 65, 650 in order) |
| 260 | multiply-by-10-100-1000 Kim 14.3 x 200 | fixed (box is 2,860) |
| 264 | multiply-up-to-4-digit extra Q1: digit boxes for a sign | fixed (one plain sign box) |
| 267 | numbers-to-10000000: 5,020,000 "two zeros" | fixed (5,002,000; the place boxes are word boxes now) |
| 9 | strand-measurement cut-outs show PK items | left: strand-measurement is not touched by rule |

Fixed: 10 of 11 lesson rows (rows 176 and 287 are one fault). Left: 1 (strand-measurement).

## Misleading rows (154)
- Fixed by the old branch's source (now rendered): function machine undo rows (1-step, 2-step), L-shape notch labels,
  grids, angle labels, arrows, bars, double number lines to scale, answer separators ("·" to ";": 0 left on G5 slides).
- Fixed in this job: the 5 answer-box rows above plus proportion-problems extra Q5 (row 278).
- Many slide rows clear on re-render with main's renderer (choices as boxes, stacked fractions, one You Do per slide).
- Not checked row by row (as G4). Left on purpose:
  - the assessment rows (section 1, about 15): main's G5 assessments kept, items unchanged until a new school year
    (the old branch had re-rendered 6 G5 assessments; not taken);
  - shared patterns 1, 4, 5, 6 of SUMMARY.md (answer pill over the slide bottom, run-on choices on some slides,
    digit boxes on sheets, key notes): other sessions own them. Example: on convert-customary slide 22 the answer pill
    still covers the "=" choice when the answer shows.

## Page counts
Re-render changed 20 G5 PDFs (as G3 and G4 re-renders did): 18 Extra Practice PDFs 1 <-> 2 pages, 2 sheets 5 to 4 pages
(proportion-problems, vertically-opposite-angles). 2 lessons gain an Extra Practice PDF (long-division-with-remainders,
square-and-cube-numbers); index.json is not committed, so the site does not list them yet. wrap_space changed no count.

## Screenshots (before = origin/main, after = this branch; Chromium, deviceScaleFactor 2)
/mnt/project-files/m-jobs/m7-after/
1. 1-g5-convert-customary-units-less-than-choice.png (wrong row 169)
2. 2-g5-numbers-to-10000000-two-zeros.png (wrong row 267)
3. 3-g5-decimal-and-fraction-equivalents-fraction-choices.png (wrong row 175)
4. 4-g5-1-step-function-machines-undo-row.png (misleading, Tim flagged)
5. 5-g5-area-and-perimeter-l-shape-labels.png (misleading row 115)

## Tests
Server on 8771, one test at a time, `timeout 900` each.

| Test | Result | Also on origin/main? |
|---|---|---|
| menus | 110 passed, 0 failed (39 s) |  |
| lessonlist | lessonlist_test: 3057 passed, 0 failed |  |
| paper_player | paper_player_test:189 passed, 0 failed |  |
| papers_land | papers_land_test: 8360 passed, 0 failed |  |
| home | home_test: 167 passed, 0 failed (83 s) |  |
| guide_tabs | guide_tabs: 693 passed, 0 failed |  |
| simplify_guide | simplify_guide: 98 passed, 0 failed |  |
| probsteps | probsteps: 279 passed, 0 failed |  |
| probsteps2 | probsteps2: 74 passed, 0 failed |  |
| probsteps3 | probsteps3_test: 66 passed, 0 failed |  |
| fullscreen_link | fullscreen_link: 77 passed, 0 failed |  |
| station_timer | station_timer: 87 passed, 0 failed |  |
| regen_buttons | regen_buttons: 222 passed, 0 failed |  |
| intervention_look | intervention_look_test: 103 passed, 0 failed |  |
| slide_fit3 | slide_fit3: 110 passed, 3 failed | yes, same 3 (g1-four-operations-with-mass slide 9 at 1366 and 1920, a warm-up row); G1 is not changed here |
| draw_tools | draw_tools_test: 144 passed, 0 failed |  |
| sequence_timeline | sequence_timeline_test: 48 passed, 0 failed |  |
| bigview | bigview: 155 passed, 0 failed |  |
| textsize | textsize: 12 passed, 0 failed |  |
| partdots | partdots: 226 passed, 0 failed |  |
| fb2_feedback | fb2 feedback: 266 passed, 0 failed. Screens: 8771 |  |
| tools_replace | tools_replace_test: 90 passed, 0 failed |  |
| no_tool_tips | no_tool_tips_test: 38 passed, 0 failed |  |
| pagenum | 271 passed, 0 failed |  |
| right_margin_scan (263 G5 sheet / extra PDFs) | 0 pages with ink past the margin | |
| check_guide3 | 935 lessons, 21712 slides, 0 failures | |
| escape_scan_test | 4229 pages, 0 failed | |
| publish.py --check | OK (github pages 0.897 of 1.000 GB) | |

## Questions for Tim
1. G5 assessments: 6 of them have fixed pictures on the old branch (function machine undo row, protractor, split prism,
   line plots). Re-render them now (pictures only) or wait for a new school year as decided?
2. 507 G5 guide slides got a neutral SAY / ASK after the realign (main's renderer now makes 360 more G5 slides, one You Do
   problem per slide). Write lesson-specific lines for them (as was done for G4)?
3. The render_html fraction fix is shared: other grades pick it up at their next re-render. OK?
4. proportion-problems extra Q5 is now "circle Shop A or Shop B, then 1 pen costs QR [ ]". OK?
