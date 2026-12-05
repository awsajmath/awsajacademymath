# picture-fixes-g3-2: status (Grade 3, NEXT_JOBS job 4)

Branch `picture-fixes-g3-2`, made fresh from origin/main. Head: see the end of this file.
Audit: `handoff/picture-audit/G3.md` on branch `picture-audit-g3` (522 rows: wrong 12, misleading 243, cosmetic 267).

## How it was done
- Only SOURCE was taken from the old branch `picture-fixes-g3` (defs `lessons/_kit/defs/g3_*.py`, `_yb*.py`, `_w07_g3.py`,
  the new `defs/_pic_size.py`, `svg.clock()`, `render_unit_test.py`, `tests/strand_items.json`). Where main had moved on
  (joined answer boxes, warm-up fixes, grids, the shared clock in `_w07_g3.py`, `_yb46/47/54.py`, the `&lt; &gt;` money prompts)
  main's version was kept. No generated file was merged or edited by hand.
- All 144 G3 lessons were re-rendered with `render_site.render()`, group views with `render_group.py G3_`, then
  `land_papers.py --parts-only`. G3 guide3 files (144) were realigned to the new slides (one entry per slide); check_guide3 0.

## Wrong rows (12)
| Row | Lesson | State |
|---|---|---|
| 120 | convert-mixed-numbers (bars) | fixed (old branch) |
| 478 | H T O chart | fixed (old branch) |
| 395 | tenths digit (prompt asked "how many tenths") | fixed (old branch) |
| 440 | isosceles key | fixed (old branch) |
| 444 | warm-up fraction printed as raw HTML | fixed: renders 1/2 |
| 197 | divide by 100, dirhams | the math was right (100 dh = QR 1); prompt now says "(100 dh = QR 1)" and has two steps with boxes |
| 246 | hundredths as decimals key | fixed: key 40 (0.4 = 40 hundredths) |
| 286 | km and m compare key | fixed: "<, =" |
| 420 | tenths as decimals, extra box | fixed |
| 240, 248 | box fractions printed flat on slides | fixed in `render_html.py` (shared): a box over a number now draws as a stacked fraction |
| 29 | assessment key | already right on main (A, C, D with 3 boxes) |

## Misleading rows
Fixed or checked fixed: True/False pairs (56, 62, 63, 65, 348, 431), 68, 100, 164, 193, 229, 271, 272, 302, 305, 316, 319, 347,
357, 364, 366, 418, 447, 498, 508 (L-shapes drawn to scale), 514, the clock rows (every G3 clock is now clock.py) and the
"picture too small on paper" rows (`_pic_size.enlarge`, `clocks_on_paper`). 317, 323, 391 and 490 were already fixed on main.

Left:
- Shared patterns 1 to 6 of SUMMARY.md (answer pill over slides about 46 rows, lost < > about 10, plain-text choices about 26,
  answer-box shapes about 41, key labels): other sessions own them, as for G2.
- About 20 assessment rows: main's G3 assessments were kept (not re-rendered from the fixed defs).
- Warm-up clocks are still small on slides (slide-fit session).
- Polygons: shape D (rhombus) has no equal-side ticks.
- Row 508: the two inner "4 cm" labels sit close together.
- Exit "calc" items have no answer box (main's design).

## Screenshots (before / after, Chromium, deviceScaleFactor 2)
- `1-mixed-number-bars-slide-before.png` / `-after.png` (row 120)
- `2-hto-chart-slide-before.png` / `-after.png` (row 478)
- `3-isosceles-extra-before.png` / `-after.png` (row 440)
- `4-fraction-answer-slide-before.png` / `-after.png` (row 444)
- `5-tenths-digit-slide-before.png` / `-after.png` (row 395)

## Tests (after merging origin/main)
All 0 failed: menus 110, lessonlist 3057, paper_player 134, papers_land 4455 (main 3939 on 5 Dec; more papers now),
home 167 (main 144; main added station-timer and full-screen checks), guide_tabs 660, probsteps 172.
check_guide3: 935 lessons, 20867 slides, 0 failures. escape_scan_test: 4228 pages, 0 failed. publish.py --check: OK
(13662 files, 833 MB).

## Questions for Tim
1. In a lesson with decimals, whole-number answer boxes also get the decimal circles (for example "0.4 = [ o ] hundredths",
   "3 [ o ] 0" when rounding). Keep that, or only in boxes whose answer has a decimal point?
2. Row 197: the audit said the dirham math was wrong; it was right (100 dh = QR 1). The prompt now says so. OK?
3. L-shapes (find missing lengths) are now drawn to scale. OK?
4. `render_html.py` change (box fractions stacked on slides) is shared: other grades pick it up when next re-rendered.
5. Re-render the G3 assessments from the fixed defs (about 20 misleading rows)?
6. Seven defs use "test" as a verb in their Introduce text; guide3 says "check", the defs still say "test". Change the defs?
