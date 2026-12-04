# Tools inventory (Work step 1, report only)

Date: 4 Dec 2026. Source: `handoff/TOOLS_PLAN.md`. Nothing in the repo was changed except this folder.

## How this was measured

- **Use counts** come from the built lesson data of all **935 lessons** (`lessons/index.json`), read in a real browser
  (Playwright, Chromium, 1920 x 1080, site served with `python3 -m http.server 8997`). For every problem in the player's
  Contents (Warm-up, Check, I Do, We Do, You Do, Exit, Extra Practice: **21,683 problems**) the script read the problem's
  note in `LESSON.guideProblems` (or `guideSlides` for the 543 problems with no key) and collected its tool configs:
  the ★ best row (`.gbest data-best`), the old tools row (`.gtools data-tools`) and the support card tools (`.gstool`).
  Aliases are folded into their tool file (`cubes` -> `cube`, `areatiles` -> `grid`, `protractor` -> `angle`, `money` -> `coins`,
  `factfamily` -> `partwhole`, `fractioncircles` -> `mixedfrac`, `coordgrid` -> `gridmap`, `tangram` -> `patternblocks`,
  `bargraph` / `pictogram` / `picturegraph` -> `barchart`, `bar` -> `barmodel`, `balance` -> `scale`, `pv100` / `pv10` / `pv1` -> `pvchart`, `dots` -> `dotcards`).
  - *Problems that plan it*: problems with the tool anywhere in their configs (★ row, tools row or support card).
  - *In ★ row*: problems whose top-of-guide row shows it (★ best, or the first 3 old tools when there is no ★ row).
  - *★1*: problems where it is the first (best) tool.
  - *Lessons*: lessons with at least one problem that plans it.
- **Controls** were measured by opening every kit tool (`AwsajTK.open(key, cfg)`) with a real config taken from the lesson
  data, on `lessons/g3-tenths-as-fractions/`, tips off, at 1920 x 1080. A target is any visible button, `role=button`,
  focusable part (`tabindex=0`), input or select inside the tool window. "Under 60 px" = the shorter side under 60 CSS px.
  Pop-up kinds were read from each tool's `edit` / `settings` definitions (what a tap on a header value opens) and by
  tapping the first part of the picture (the context bubble).
- Full numbers per tool: `inventory.csv` in this folder.

## What is there

- `lessons/player/tk/` holds **67 tool files** (one `AwsajTool.define` each) plus 9 shared files (`tk.js` frame;
  `w1a`, `w2`, `w3`, `w4`, `p1`, `pa`, `pb`, `pc` helpers). With aliases they answer **83 keys**. The player's `TOOLS`
  list has **86 keys**: those 83 plus 3 old non-kit tools (`rod`, `flat`, `dots` paper). That is the "85 tools" of the plan.
- The lesson data also names **29 planned tools that are not built** (shown as gray "coming soon" chips), in 2,629 problems'
  ★ rows; for **764 problems the ★1 tool is one of them** (top: `percentgrid` 204, `estimateline` 185, `ratiotable` 167,
  `flashdots` 167, `storymat` 165, `shapehunt` 145, `perimeter` 139, `thousandgrid` 131, `fractionofset` 129, `venn` 124).

## Findings that apply to every tool (the shared frame, `tk.js`)

1. **Pop-up menus everywhere.** Every one of the 67 tools opens a **context bubble** (a pop-up menu of 2 to 4 actions,
   `role="menu"`) when a part of the picture is tapped; color choice is a second page inside it. This is the main way to
   act on the picture, so decision 2 (no pop-up menus) touches every tool, not only a few.
2. **Header values open pop-ups.** Tapping a header value opens a **number keypad pop-up** or a **0-9 digit picker** (48 tools; the digit picker in
   `bundles`, `mixedfrac`, `patternmaker`) or a **choice list pop-up** (25 tools, the dropdown equivalent: units, layouts,
   modes, months, rules ...).
   28 tools also have small **settings fields** in the header (range, step, parts, bars, units) that open the same pop-ups.
3. **No `<select>` in any kit tool.** The old tools behind "New tools (beta)" off still use `<select>`
   (`tools.js` line 128, `tools2.js` lines 243, 643, 1209, `tools3d.js` line 67, `toolscol.js` line 578).
4. **Keyboard input.** The keypad pop-up accepts physical keys; every tappable part is keyboard focusable (Enter / Space
   opens its bubble, arrows move in a bubble). Number entry is by typing digits on a keypad, not by - / + steppers. 5 tools
   add their own key handlers (`numberline`, `column`, `barchart`, `pvchart`, `arrowcards`).
5. **Targets under 60 px in every tool.** The title bar has 8 chrome buttons at **56 x 56** (help, pen, 2 dock buttons,
   feedback, A-, A+, close); header buttons (Undo, Start again, settings fields) are **56 px** high, value fields 60 px.
   1,224 of 1,981 measured targets (62%) are under 60 px. 18 tools have targets under 44 px (smallest: `fractionlines`
   18 px, `bundles` and `partmat` 23 px, `areamodel` 26 px, `equalgroups` 27 px, `base10` 30 px).
6. **All controls are at the top.** In every tool the order is title bar, then the header (values, then Undo, Start again,
   Show answer at the right), then the picture. The header starts 74 to 210 px below the window top; nothing sits along
   the bottom. Decision 6 (bar along the bottom) is a frame change in `tk.js` `header()` / `mount()`.
7. **There is no "Load this problem" button.** A problem loads only when the tool is opened with a config (★ row, support
   card, Tools menu via `setupFor`). And by default it does **not** load: Settings > Tools > "Open tools with this
   problem's numbers" is **off unless changed** (`tk.js` `loadProblem()` returns `navigator.webdriver` when unset), so a
   teacher tapping a ★ best tool gets a **blank** tool; only test browsers get the problem. Start again goes back to how
   the tool opened. Show answer exists (the eye button) and is hidden when nothing is hidden.
8. **Two models in one tool**: see the last column. The tools most used for comparisons that cannot show two models are
   `fractionbar` (all bars share one denominator: the ½ vs 5/10 bug), `pvchart`, `array`, `partwhole`, `mixedfrac`,
   `hundred`, `numbertrack`, `grid` and `coins`. `numberline` can mark two numbers on one line but cannot stack two lines.

## Top 15 by use (problems that plan the tool)

| # | Tool | Problems | ★1 | Biggest touch problems found |
|---|---|---|---|---|
| 1 | Number line (`numberline`) | 6,662 | 2,279 | 5 settings fields + 4 keypads + 1 choice list in the header; 21 targets < 60 px; jump marks 47 px; one line only |
| 2 | Place value chart (`pvchart`) | 3,961 | 1,464 | 2 choice lists (first / last column) + keypad; 10 +/- buttons at 56 px; one number only |
| 3 | Bar model (`barmodel`) | 2,861 | 1,366 | mode choice list; part bubble; header at top |
| 4 | Ten frame (`tenframe`) | 2,161 | 977 | 4 keypads (count, red, yellow, frames); 19 targets < 60 px |
| 5 | Base-ten blocks (`base10`) | 2,072 | 552 | 3 keypads; 16 picture targets < 60 px, smallest 30 px |
| 6 | Array (`array`) | 1,889 | 813 | 4 keypads (rows, cols, total, split); one array only |
| 7 | Fraction bars (`fractionbar`) | 1,826 | 905 | 3 keypads incl. 2 settings fields; one denominator for all bars (cannot show ½ above 5/10) |
| 8 | Column method (`column`) | 1,651 | 747 | 2 text keypads + 2 choice lists; 3 key handlers |
| 9 | Part-whole model (`partwhole`) | 1,566 | 592 | values change only through bubbles; one model |
| 10 | Equal groups (`equalgroups`) | 1,508 | 692 | 3 keypads; 36 picture targets < 60 px, smallest 27 px |
| 11 | Multiplication chart (`multchart`) | 1,456 | 511 | 169 cells under 60 px (53 px at 1920 x 1080); 3 keypads |
| 12 | Hundreds, tens and ones (`bundles`) | 1,359 | 437 | 3 keypads + digit picker; smallest target 23 px |
| 13 | Counters (`counters`) | 1,336 | 191 | 4 keypads (n, red, yellow, per row); in the lesson toolbar of 409 lessons, the most of any tool |
| 14 | Cubes (`cube`) | 1,247 | 161 | keypad per tower |
| 15 | 2D shapes (`shapes2d`) | 1,160 | 695 | 6 bubble kinds; smallest target 34 px |

Next: 16 Number track (1,025), 17 Grid paper (884), 18 Fraction wall (877), 19 Dot cards (870), 20 Hundred square (819).
Ranked by the ★ row only, Number track is #15 and Counters drops to #23 (632): counters is planned mostly in support cards
and the lesson toolbar.

## All 67 tools, ranked by use

Column notes: *Tap pop-up menu* = the context bubble (actions in the first bubble opened). *Choice lists* and *Keypad /
digit pop-ups* = header fields (values and settings) by what a tap opens. *Settings fields* = small range / step / parts
fields in the header (a subset of the pop-up fields). *Controls sit* = where Undo / Start again / Show answer are
(distance of the header row from the window top). Every tool also has the 8 title-bar buttons at 56 px.

| # | Tool (file) | Problems that plan it | In ★ row | ★1 | Lessons | Tap pop-up menu (actions) | Choice lists (dropdown-like) | Keypad / digit pop-ups | Settings fields | Targets < 60 px (title / header / picture) | Smallest | Controls sit | Two models in one load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **Number line** (`numberline`, numberline.js) | 6,662 | 6,256 | 2,279 | 749 | Yes (4) | 1 | 4 | 5 | 21 (8 / 7 / 6) | 47 px | Top (header 142 px down) | Partial: several marks and jumps on one line; no second line |
| 2 | **Place value chart** (`pvchart`, pvchart.js) | 3,961 | 3,572 | 1,464 | 520 | Yes (4) | 2 | 1 | 2 | 24 (8 / 6 / 10) | 56 px | Top (header 74 px down) | No: one number |
| 3 | **Bar model** (`barmodel`, barmodel.js) | 2,861 | 2,519 | 1,366 | 468 | Yes (3) | 1 | 0 | 1 | 11 (8 / 3 / 0) | 56 px | Top (header 74 px down) | Yes: compare mode, bars list |
| 4 | **Ten frame** (`tenframe`, tenframe.js) | 2,161 | 2,042 | 977 | 394 | Yes (3) | 0 | 4 | 1 | 19 (8 / 7 / 4) | 54 px | Top (header 142 px down) | Partial: count + count2 (two colors) |
| 5 | **Base-ten blocks** (`base10`, base10.js) | 2,072 | 1,852 | 552 | 420 | Yes (4) | 0 | 3 | 0 | 27 (8 / 3 / 16) | 30 px | Top (header 142 px down) | Yes: a and b rows |
| 6 | **Array** (`array`, array.js) | 1,889 | 1,806 | 813 | 472 | Yes (4) | 0 | 4 | 1 | 16 (8 / 4 / 4) | 56 px | Top (header 142 px down) | No: one array (split only) |
| 7 | **Fraction bars** (`fractionbar`, fractionbar.js) | 1,826 | 1,745 | 905 | 272 | Yes (4) | 0 | 3 | 2 | 13 (8 / 5 / 0) | 56 px | Top (header 74 px down) | No: every bar has the same denominator |
| 8 | **Column method** (`column`, column.js) | 1,651 | 1,540 | 747 | 442 | Yes (4) | 2 | 2 | 1 | 15 (8 / 7 / 0) | 56 px | Top (header 142 px down) | Yes: a op b (one calculation) |
| 9 | **Part-whole model** (`partwhole`, partwhole.js) | 1,566 | 1,416 | 592 | 278 | Yes (4) | 0 | 0 | 0 | 13 (8 / 5 / 0) | 56 px | Top (header 142 px down) | No: one model |
| 10 | **Equal groups** (`equalgroups`, equalgroups.js) | 1,508 | 1,242 | 692 | 315 | Yes (3) | 0 | 3 | 0 | 46 (8 / 2 / 36) | 27 px | Top (header 74 px down) | No: one model |
| 11 | **Multiplication chart** (`multchart`, multchart.js) | 1,456 | 1,299 | 511 | 442 | Yes (2) | 0 | 3 | 0 | 181 (8 / 4 / 169) | 53 px | Top (header 142 px down) | No: one chart |
| 12 | **Hundreds, tens and ones** (`bundles`, bundles.js) | 1,359 | 1,100 | 437 | 322 | Yes (4) | 0 | 3 + 1 digit | 0 | 16 (8 / 2 / 6) | 23 px | Top (header 142 px down) | No: one number |
| 13 | **Counters** (`counters`, counters.js) | 1,336 | 632 | 191 | 368 | Yes (3) | 0 | 4 | 1 | 15 (8 / 5 / 2) | 56 px | Top (header 142 px down) | Partial: red + yellow |
| 14 | **Cubes** (`cube`, cube.js) | 1,247 | 962 | 161 | 225 | Yes (4) | 0 | 2 | 0 | 11 (8 / 2 / 1) | 56 px | Top (header 142 px down) | Yes: towers list |
| 15 | **2D shapes** (`shapes2d`, shapes2d.js) | 1,160 | 1,069 | 695 | 295 | Yes (4) | 0 | 0 | 0 | 14 (8 / 2 / 4) | 34 px | Top (header 142 px down) | Yes: shapes list |
| 16 | **Number track** (`numbertrack`, numbertrack.js) | 1,025 | 890 | 325 | 215 | Yes (4) | 0 | 3 | 2 | 14 (8 / 4 / 2) | 56 px | Top (header 74 px down) | No: one track |
| 17 | **Grid paper** (`grid`, grid.js) | 884 | 840 | 414 | 216 | Yes (4) | 0 | 2 | 0 | 12 (8 / 4 / 0) | 56 px | Top (header 140 px down) | No: one grid |
| 18 | **Fraction wall** (`fractionstrips`, fractionstrips.js) | 877 | 597 | 176 | 132 | Yes (4) | 0 | 3 | 1 | 12 (8 / 3 / 1) | 56 px | Top (header 74 px down) | Yes: one row per denominator |
| 19 | **Dot cards** (`dotcards`, dotcards.js) | 870 | 494 | 139 | 258 | Yes (3) | 1 | 1 | 1 | 13 (8 / 3 / 2) | 56 px | Top (header 142 px down) | Partial: two-color parts |
| 20 | **100 square** (`hundred`, hundred.js) | 819 | 749 | 242 | 237 | Yes (4) | 1 | 1 | 1 | 11 (8 / 3 / 0) | 56 px | Top (header 142 px down) | No: one chart |
| 21 | **Decimal grid** (`decimalgrid`, decimalgrid.js) | 734 | 694 | 340 | 105 | Yes (4) | 0 | 2 | 0 | 24 (8 / 6 / 10) | 36 px | Top (header 210 px down) | Partial: shaded + shaded2 on one grid |
| 22 | **Counting stick** (`countingstick`, pb_countingstick.js) | 728 | 728 | 50 | 215 | Yes (3) | 0 | 3 | 0 | 31 (8 / 2 / 21) | 44 px | Top (header 74 px down) | No |
| 23 | **Place value arrow cards** (`arrowcards`, pb_arrowcards.js) | 714 | 714 | 20 | 133 | Yes (4) | 0 | 1 | 0 | 10 (8 / 2 / 0) | 56 px | Top (header 74 px down) | No: one number |
| 24 | **Geoboard** (`geoboard`, geoboard.js) | 693 | 613 | 73 | 171 | Yes (4) | 0 | 1 | 1 | 11 (8 / 3 / 0) | 56 px | Top (header 74 px down) | Yes: shapes list |
| 25 | **Clock** (`clock`, clock.js) | 675 | 661 | 527 | 197 | Yes (3) | 0 | 3 | 1 | 25 (8 / 3 / 14) | 42 px | Top (header 142 px down) | Yes: time and to (2 clocks) |
| 26 | **Paper folding** (`paperfold`, paperfold.js) | 669 | 282 | 16 | 126 | Yes (4) | 0 | 4 | 0 | 10 (8 / 2 / 0) | 56 px | Top (header 210 px down) | No |
| 27 | **Money** (`coins`, coins.js) | 660 | 617 | 544 | 242 | Yes (4) | 0 | 1 | 0 | 10 (8 / 2 / 0) | 56 px | Top (header 74 px down) | No: one set (+ price) |
| 28 | **Bar model builder** (`barbuilder`, pa_barbuilder.js) | 638 | 638 | 98 | 137 | Yes (2) | 0 | 0 | 1 | 15 (8 / 4 / 3) | 56 px | Top (header 74 px down) | Yes (bar model target) |
| 29 | **Convert units** (`convert`, convert.js) | 636 | 615 | 386 | 116 | Yes (4) | 1 | 1 | 0 | 14 (8 / 2 / 4) | 56 px | Top (header 142 px down) | Yes: table rows |
| 30 | **Double number line** (`doublenumberline`, pa_doublenumberline.js) | 553 | 551 | 82 | 91 | Yes (4) | 0 | 0 | 1 | 11 (8 / 2 / 1) | 56 px | Top (header 74 px down) | Yes: two lines |
| 31 | **Picture counters** (`objects`, objects.js) | 548 | 497 | 241 | 142 | Yes (4) | 0 | 1 | 0 | 11 (8 / 3 / 0) | 56 px | Top (header 74 px down) | Yes: items list |
| 32 | **Mixed numbers** (`mixedfrac`, mixedfrac.js) | 533 | 490 | 241 | 87 | Yes (4) | 0 | 1 + 1 digit | 2 | 22 (8 / 6 / 8) | 41 px | Top (header 142 px down) | No: one mixed number |
| 33 | **Compare** (`compare`, compare.js) | 513 | 475 | 269 | 187 | Yes (not opened in test) | 0 | 2 | 0 | 10 (8 / 2 / 0) | 56 px | Top (header 142 px down) | Yes: a and b |
| 34 | **Compare fraction lines** (`fractionlines`, fractionlines.js) | 487 | 441 | 198 | 66 | Yes (2) | 1 | 0 | 1 | 15 (8 / 4 / 3) | 18 px | Top (header 74 px down) | Yes: one line per denominator |
| 35 | **Grid map** (`gridmap`, gridmap.js) | 471 | 469 | 368 | 39 | Yes (3) | 0 | 0 | 0 | 47 (8 / 4 / 35) | 42 px | Top (header 142 px down) | No: one grid |
| 36 | **Area model** (`areamodel`, pa_areamodel.js) | 465 | 430 | 84 | 127 | Yes (3) | 1 | 4 | 2 | 12 (8 / 3 / 1) | 26 px | Top (header 74 px down) | No: one model |
| 37 | **Share and group** (`sharemat`, pb_sharemat.js) | 441 | 273 | 55 | 140 | Yes (2) | 0 | 3 | 0 | 18 (8 / 2 / 8) | 51 px | Top (header 74 px down) | No |
| 38 | **Match and compare** (`matchline`, matchline.js) | 437 | 417 | 134 | 122 | Yes (4) | 0 | 2 | 0 | 10 (8 / 2 / 0) | 56 px | Top (header 142 px down) | Yes: a and b rows |
| 39 | **Ruler** (`ruler`, ruler.js) | 434 | 397 | 237 | 79 | Yes (3) | 1 | 2 | 2 | 15 (8 / 6 / 1) | 48 px | Top (header 74 px down) | No: one object |
| 40 | **Counting mat** (`countmat`, countmat.js) | 434 | 374 | 198 | 187 | Yes (3) | 1 | 2 | 1 | 12 (8 / 4 / 0) | 56 px | Top (header 74 px down) | No |
| 41 | **Number cards** (`numcards`, numcards.js) | 415 | 360 | 25 | 123 | Yes (3) | 1 | 2 | 0 | 10 (8 / 2 / 0) | 56 px | Top (header 142 px down) | No |
| 42 | **Rekenrek** (`rekenrek`, rekenrek.js) | 406 | 399 | 29 | 128 | Yes (3) | 0 | 1 | 0 | 14 (8 / 4 / 2) | 47 px | Top (header 74 px down) | No |
| 43 | **Zoom number line** (`zoomline`, pa_zoomline.js) | 406 | 389 | 0 | 85 | Yes (3) | 1 | 1 | 0 | 10 (8 / 2 / 0) | 56 px | Top (header 74 px down) | No |
| 44 | **Angle maker** (`angle`, angle.js) | 387 | 385 | 319 | 67 | Yes (4) | 0 | 2 | 0 | 13 (8 / 3 / 2) | 55 px | Top (header 142 px down) | Partial: split angle |
| 45 | **Fingers** (`fingers`, fingers.js) | 369 | 324 | 56 | 158 | Yes (not opened in test) | 0 | 1 | 0 | 22 (8 / 2 / 12) | 39 px | Top (header 142 px down) | No |
| 46 | **Pattern blocks** (`patternblocks`, patternblocks.js) | 360 | 332 | 65 | 159 | Yes (4) | 1 | 0 | 1 | 13 (8 / 5 / 0) | 56 px | Top (header 142 px down) | n/a |
| 47 | **3D shapes** (`shapes3d`, shapes3d.js) | 351 | 350 | 280 | 41 | Yes (3) | 0 | 0 | 0 | 12 (8 / 4 / 0) | 56 px | Top (header 142 px down) | Yes: shapes list |
| 48 | **Table** (`datatable`, datatable.js) | 338 | 336 | 213 | 42 | Yes (4) | 0 | 0 | 0 | 11 (8 / 3 / 0) | 56 px | Top (header 74 px down) | Yes: table |
| 49 | **Part-whole mat** (`partmat`, pb_partmat.js) | 337 | 244 | 71 | 53 | Yes (3) | 0 | 0 | 0 | 19 (8 / 3 / 8) | 23 px | Top (header 142 px down) | No |
| 50 | **Measure with units** (`unitmeasure`, unitmeasure.js) | 332 | 317 | 223 | 89 | Yes (4) | 0 | 0 | 0 | 16 (8 / 6 / 2) | 55 px | Top (header 74 px down) | Yes: up to 4 items |
| 51 | **Equal parts** (`partition`, partition.js) | 314 | 307 | 147 | 47 | Yes (4) | 0 | 1 | 0 | 13 (8 / 3 / 2) | 38 px | Top (header 142 px down) | Partial: ways (copies) |
| 52 | **Measuring jug** (`jug`, jug.js) | 296 | 268 | 215 | 73 | Yes (4) | 1 | 3 | 3 | 25 (8 / 7 / 10) | 36 px | Top (header 142 px down) | Yes: jugs list (no scale) |
| 53 | **Bar graph** (`barchart`, barchart.js) | 266 | 264 | 178 | 33 | Yes (3) | 2 | 0 | 0 | 12 (8 / 4 / 0) | 56 px | Top (header 142 px down) | Yes: two series |
| 54 | **Scale** (`scale`, scale.js) | 265 | 258 | 239 | 76 | Yes (2) | 1 | 3 | 3 | 26 (8 / 7 / 11) | 43 px | Top (header 142 px down) | Yes: balance left / right |
| 55 | **Sorter** (`sorter`, sorter.js) | 246 | 244 | 72 | 53 | Yes (4) | 0 | 0 | 0 | 16 (8 / 2 / 6) | 42 px | Top (header 142 px down) | n/a |
| 56 | **Rule table** (`ruletable`, ruletable.js) | 238 | 235 | 122 | 39 | Yes (4) | 1 | 0 | 0 | 11 (8 / 3 / 0) | 56 px | Top (header 142 px down) | Yes: inputs list |
| 57 | **Turns** (`turns`, turns.js) | 220 | 198 | 111 | 43 | Yes (4) | 1 | 0 | 0 | 15 (8 / 3 / 4) | 56 px | Top (header 142 px down) | No |
| 58 | **Tally chart** (`tally`, tally.js) | 183 | 183 | 45 | 23 | Yes (4) | 0 | 1 | 0 | 12 (8 / 4 / 0) | 56 px | Top (header 74 px down) | Yes: rows |
| 59 | **Pattern maker** (`patternmaker`, patternmaker.js) | 177 | 177 | 158 | 41 | Yes (2) | 2 | 0 + 2 digit | 4 | 14 (8 / 6 / 0) | 56 px | Top (header 142 px down) | n/a |
| 60 | **Factor pairs** (`factorpairs`, factorpairs.js) | 148 | 148 | 28 | 13 | Yes (4) | 0 | 2 | 0 | 15 (8 / 2 / 5) | 32 px | Top (header 142 px down) | No |
| 61 | **Position** (`position`, position.js) | 131 | 127 | 62 | 39 | Yes (4) | 2 | 0 | 1 | 16 (8 / 3 / 5) | 46 px | Top (header 142 px down) | n/a |
| 62 | **Volume** (`volume`, volume.js) | 124 | 124 | 116 | 19 | Yes (4) | 0 | 3 | 0 | 13 (8 / 2 / 3) | 56 px | Top (header 210 px down) | No |
| 63 | **Dice** (`dice`, dice.js) | 80 | 78 | 49 | 58 | Yes (4) | 3 | 0 | 1 | 13 (8 / 5 / 0) | 56 px | Top (header 142 px down) | Yes: 2 dice |
| 64 | **Function machine** (`functionmachine`, functionmachine.js) | 72 | 72 | 39 | 13 | Yes (3) | 3 | 2 | 0 | 10 (8 / 2 / 0) | 56 px | Top (header 74 px down) | No |
| 65 | **Calendar** (`calendar`, calendar.js) | 72 | 68 | 42 | 15 | Yes (4) | 2 | 0 | 2 | 15 (8 / 6 / 1) | 49 px | Top (header 142 px down) | Partial: from / to |
| 66 | **Line plot** (`lineplot`, lineplot.js) | 67 | 67 | 54 | 5 | Yes (not opened in test) | 1 | 2 | 0 | 10 (8 / 2 / 0) | 56 px | Top (header 142 px down) | No |
| 67 | **Timer** (`timer`, timer.js) | 46 | 40 | 13 | 12 | Yes (4) | 0 | 2 | 0 | 11 (8 / 2 / 1) | 43 px | Top (header 140 px down) | n/a |

## Load this problem support, per tool

- **Every kit tool builds its picture from a config** (`def.init(cfg)`), so every tool can load a problem in principle;
  none has a Load button. What a config can express is the limit: see `LOAD_GAPS.md` for how often the configs in the
  lesson data miss part of the problem, and the "Two models" column above for what each tool can hold at all.
- Tools whose configs can hold two models today: `barmodel` (compare), `base10` (a and b), `column`, `compare`, `clock`
  (time and to), `cube` (towers), `fractionstrips`, `fractionlines`, `doublenumberline`, `matchline`, `jug`, `scale`
  (balance), `unitmeasure`, `shapes2d`, `shapes3d`, `objects`, `barchart`, `datatable`, `convert`, `ruletable`, `dice`.
  Partial (two numbers on one model): `numberline`, `tenframe`, `counters`, `decimalgrid`, `dotcards`, `angle`, `partition`, `calendar`.
- Needs two-model support most (by the gaps found): `fractionbar`, `mixedfrac`, `pvchart`, `array`, `coins`,
  `partwhole`, `grid`, and `numberline` (a second line for comparisons).
