# g2-sheet-pictures: STATUS

Branch `g2-sheet-pictures` (from origin/main d56774b0c; origin/main merged again before the tests, nothing new).
Head: see the last commit on the branch (`git log -1 origin/g2-sheet-pictures`).

## What was wrong
The 26 G2 pairs left by picture-fixes (handoff/picture-fixes/STATUS.md "G2: left"): jugs, rulers, dials, line plots,
the meter stick, sort tables and clocks drawn 2 to 4 cm on paper in a big card, and 2 board items. The cause: the sheet
planner sizes every picture at the grade cap (`--pic`, 36 mm in G2), and a def's min-height is cut back to a half
cell's width (80 mm) even in a full-width cell (`render_sheet2._cap_minh`). So a wide picture (ruler, line plot,
scale, sort table) or a tall one (jug, dial, clock) never got the room to grow.

The eye-check report that listed the 26 was not saved anywhere (only its categories). I rebuilt the list from the
`handoff/picture-fixes/g2/pairs` sheet and Extra Practice pairs in those categories, checked each one on main's
current sheets, and measured every one in Chromium (sizes below are the printed picture, mm wide x tall).

## The fix (source only)
- `lessons/_kit/defs/_pic_size.py` (new functions, old ones unchanged):
  `focus_on_paper(L, mm, maxw, which=[(part, i)], wide=True)` gives chosen problem pictures a minimum printed height;
  `wide=True` gives a wide picture a full-width cell. `clock_faces_on_paper(L, 45)` sizes a clock picture so each
  FACE is at least 4.5 cm (also a picture of 4 clocks; Roman numeral clocks too).
  The min-height travels as `data-paper-minh`, so only the student sheet uses it: slides, cards and group views keep
  their own sizes (the group views only gain the two data attributes).
- `lessons/_kit/render_sheet2.py`: `_paper_minh` turns it into the min-height on the sheet; `_cap_minh_cells` lets a
  marked picture (`data-fullw`) in a full-width cell keep its size up to 170 mm wide. Every other picture keeps the
  80 mm cap, so no other lesson changes: 140 sheets (20 per grade, PK4 to G5, G2 lessons not in this job) built
  before/after are byte-identical.
- 15 G2 defs call them (one line each, at the end of the def). Sizes were tuned so every sheet stays at 5 pages and
  Extra Practice at 2 pages, and no You Do or target picture is pushed off paper.
- Re-rendered those 15 lessons (sheet, extra, slides, group view); `land_papers.py --parts-only` run (no change).

## The 26
Fixed (17):
| # | lesson / place | before | after |
|---|---|---|---|
| 1 | measure-capacity-litres-ml, Extra 6 (2 jugs) | 72 x 29 | 115 x 46 |
| 2 | measure-capacity-litres-ml, I Do 1 jug | 36 x 34 | 56 x 53 |
| 3 | measure-capacity-millilitres, Extra 1 jug (We Do 4) | 35 x 31 | 49 x 43 |
| 4 | equivalent-capacities, We Do 1 jug | 29 x 45 | 39 x 61 |
| 5 | measure-in-cm-and-mm, I Do 1 ruler | 86 x 33 | 178 x 68 |
| 6 | measure-in-cm-and-mm, I Do 2 ruler | 82 x 33 | 115 x 47 |
| 7 | measure-mass-in-grams, I Do 3 dial and box | 38 x 27 | 71 x 50 |
| 8 | use-scales, I Do 1 scale | 82 x 28 | 178 x 60 |
| 9 | line plot, I Do 1 | 73 x 43 | 127 x 74 |
| 10 | line plot, Extra 2 | 55 x 32 | 94 x 56 |
| 11 | subtract-across-a-100, We Do 2 sort table | 82 x 43 | 177 x 92 |
| 12 | read-time-digital, You Do 5 (4 clocks, 6:35) | faces about 17 mm | faces 45 mm (112 x 121) |
| 13 | roman-numerals-to-12, clocks (I Do 3 and the others) | 35 | 82 |
| 14 | tell-the-time-to-the-minute, I Do 3 clock | 40 | 48 (face 45) |
| 15 | tell-the-time-to-the-minute, Extra 4 clock | 23 | 50 (face 47) |
| 16 | hundreds, We Do 2 A/B rods | 31 x 36 | 60 x 70 |
| 17 | measure-in-m-and-cm, I Do 3 bookcase and meter stick | 43 x 50 | 68 x 78 |

Better but not yet right (4):
- measure-mass-kg-g dials (I Do 1 41 x 45, You Do 1 44 x 46, Extra 5 two dials 72 x 41; were 37 to 38 mm): any more
  pushes problems off the 2-page Extra Practice.
- how-many-ways I Do 1: 16 x 34 to 35 x 75, but the hat/scarf table text is still small (the drawing itself is tall
  and narrow: a def drawing change, not size).

Not fixed (3 sheet + 2 board):
- measure-in-millimetres Exit 2 ruler (83 x 18): any size that fits moves Exit problem 2 off the exit ticket. Needs a
  shorter ruler drawing or Tim's OK to let the exit ticket grow.
- use-scales Extra 4 scale (70 x 24) and subtract-across-a-100 Extra 3 sort table (98 x 51): Extra Practice is full
  (2 pages); growing them drops that very problem to slides only.
- measure-capacity-millilitres sheet jugs (You Do 1 and 2, 26 mm; the I Do jug is already 62 x 56 on main): growing
  them drops the Extra We Do jug (item 3 above).
- 2 board items (no scale or chart on the board): player change, not in this job (player files are owned elsewhere).

## What moved (sheet page caps always win)
Sheets 5 pages, Extra Practice 2 pages in all 15. Moves to Extra Practice (still on paper): hundreds You Do 3;
capacity-litres-ml We Do 3; cm-mm We Do 3; mass-in-grams You Do 5; read-time-digital You Do 2, 3 and We Do 3, 4;
roman-numerals We Do 4; line plot We Do 3. Extra We Do now slides only (Extra Practice full; lowest priority by the
existing rule): capacity-litres-ml, cm-mm, subtract-across-a-100 and tell-the-time-to-the-minute We Do 4.
measure-in-m-and-cm got its We Do 4 back on paper. guide3 files of the 10 lessons whose slides moved were realigned
(each slide keeps its own problem's lines; 3 "You Do answers" lines rewritten for the new problem numbers).

## Tests (after merging origin/main, port 8812)
menus 110/0, lessonlist 3057/0, paper_player 134/0, papers_land 7880/0, home 167/0, guide_tabs 660/0,
probsteps 206/0, fullscreen_link 77/0, station_timer 87/0, regen_buttons 110/0; check_guide3 935 lessons,
20874 slides, 0 failures; escape_scan 4228 pages, 0 failed; publish --check OK (16053 of 19000 files,
0.873 GB). Other grades: 140 sheets byte-identical before/after the renderer change.

## Screenshots (deviceScaleFactor 2, in this folder)
`02-capacity-l-ml-sheet-ido1`, `06-cm-mm-sheet-ido1`, `14-line-plot-sheet-ido1`, `16-sort-sheet`,
`18-read-time-sheet-q5`, `24-m-cm-sheet-bookcase`, each `-before.png` and `-after.png`.

## Questions for Tim (recommendation first)
1. Extra We Do going to slides only when a bigger picture fills Extra Practice (4 lessons): OK? Recommend yes (the
   rule already drops extra We Do first; the slides keep them).
2. measure-in-millimetres exit ticket: recommend a shorter ruler (0 to 8 cm) for Exit 2 so it can be drawn larger in
   its half of the exit ticket.
3. The same min-height cap (80 mm wide in a full-width cell) still limits other grades' sheets. Recommend the same
   per-picture opt-in for G1, G3 to G5 picture jobs (one line per def), not a global change.
4. capacity-litres-ml Extra 6: the bigger answer line now wraps "mL." to its own line. Recommend splitting it into
   two answer lines (A and B) in the def.
