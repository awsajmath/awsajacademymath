# Tool audit and redesign plan: every tool in "Touch + Context"

Written 27 Nov 2026 (Opus 5.5) on `tool-design` (from `drafts-w09` 2e204c8c). Audits every tool the player registers today against the design system in [TOOL_DESIGN.md](TOOL_DESIGN.md) and plans its redesign. Documents only: no player code changed.

**Sources.** Keys, names, setups: `lessons/_kit/tools_catalog.py` (71 EXISTING, 43 PLANNED) and `lessons/player/*.js` (registrations: `player.js` TOOLS, `tools.js`, `tools2.js`, `tools3d.js`, `toolscol.js`). Controls, fold, sizes: `inventory/inventory.json` and [TOOLS_INVENTORY.md](TOOLS_INVENTORY.md) (every tool opened docked at 1366×768). Usage: every problem of the 935 lessons scanned with `tools_catalog.best_in` / `support_tools_in` (the same parsers as `best_tools_report.py`), counting a problem once per tool when the tool is in its chosen `best` list, in the fallback "first tools" the player shows when there is no `best`, or on its support card (concrete / visual). `best_tools_report.py --all` gives the best + support part alone (it skips the fallback "first tools", which is why 21 keys show as never chosen there).

---

## 1. Headline numbers

- **71 keys** registered = **58 catalogue entries** + 13 catalogue variants (`variant_of`), ≈ **52 distinct implementations** once the slide-piece family (rod, cube/cubes, flat, pv100, pv10, pv1 share `addPiece`) and grid/areatiles are counted once. **60 open a window**, **11 drop pieces on the slide** (no window, no ✕, no 💬; only 🗑 removes them and also clears the ink).
- **Controls today (60 windows):** 361 buttons in total (up to **26** in one tool: objects), **52 tools hide set-up in a collapsed "Change numbers" / "Change shapes" / "Change the problem" section**, 16 tools have buttons below the fold when docked (**all** of them in 12), 21 need an inner scroll, **47 have a smallest control ≤ 22 px** and **49 a ✕ of 14 to 16 px** (the window is transform-scaled to ~0.34 to 0.6), 84 "?" readouts in total (25 in pvchart alone).
- **Usage (21,140 problems; 20,788 name at least one built tool):** the 10 most used tools are named in **69%** of those problems: numberline 3,083 · pvchart 2,071 · barmodel 1,757 · tenframe 1,572 · column 1,306 · fractionbar 1,218 · multchart 1,099 · shapes2d 1,024 · array 930 · equalgroups 912. **21 keys are never a chosen `best`** (they appear only as fallback "first tools"), and 5 keys are used in ≤ 3 problems (pv100 3, money 3, picturegraph 3, flat 2, pv10 0, pv1 0).
- **Effort (52 distinct tools):** **S 18 · M 25 · L 9** (+ the planned `base10` mat, L, which absorbs the 7 retired piece keys). Wave 0 + 1 (13 tools) cover **69%** of problems; waves 0-2 **85%**; waves 0-3 **97%** (section 7).
- **Merge / retire:** 13 aliases become **presets** of their base tool (same key kept); the base-ten slide pieces **rod, cube, cubes, flat, pv100, pv10, pv1** fold into the planned **`base10` mat** + `bundles` + `pvchart` counters; **areatiles** becomes a grid preset; **dots** (dot paper) a grid-paper style; **bar** a barmodel preset; **money** a coins alias. 7 keys retire as separate tools (keys kept as presets, so no lesson def changes).
- **Planned:** 43 tools, all to be built **directly as WY tool defs** (section 6); 32 are already chosen in lessons (matchline 313, countmat 288, partmat 188 ...), 11 are not chosen yet.

**Columns used below.** *Uses* = problems naming the tool (best / fallback first / support card). *Rank* = by uses among the 71 keys. *Today* = window size class, buttons (below the fold), collapsed set-up section (C), smallest control, ✕ size, "?" readouts, inner scroll. *Place* = A+ deck placement (tab / band / split / overlay). *Kit* = the shared template kit the tool reuses (section 3). *Effort*: S ≤ 1 day on the shell (model exists, re-skin to header fields + bubbles), M 2-3 days (new gestures or parts model), L 4+ days (new model or several modes).

---

## 2. Summary table (all 71 keys, by usage)

| Rank | Key | Uses (best/first/sup) | Today | Place | Kit | Effort | Wave | Merge / retire |
|---|---|---|---|---|---|---|---|---|
| 1 | `numberline` | 3083 (379/2696/8) | 2 btn · ✕14 · min 12 px · fixed-width SVG | band | Line | M (prototyped) | 0 | absorbs zoomline / doublenumberline modes later |
| 2 | `pvchart` | 2071 (13/2057/1) | 2 btn · C · 25 "?" | band / tab | Counting | L | 1 | takes pv100/pv10/pv1 counters |
| 3 | `barmodel` | 1757 (43/1714/0) | 1 btn · C | band | Bar | M | 1 | `bar` → preset |
| 4 | `tenframe` | 1572 (936/618/18) | slide piece, no window | tab | Counting | M | 1 | |
| 5 | `column` | 1306 (2/1304/0) | 5 btn · own layout · C "Change the problem" | split | Column | L | 1 | |
| 6 | `fractionbar` | 1218 (36/1181/1) | 3 btn · C | band | Cells | M | 1 | with planned fractionstrips |
| 7 | `multchart` | 1099 (4/1095/0) | 0 btn · ✕19 | tab | Cells | S | 1 | |
| 8 | `shapes2d` | 1024 (340/679/5) | 8 btn · C "Change shapes" · scroll | tab | Shapes | L | 1 | |
| 9 | `array` | 930 (22/907/1) | 2 btn · C · 3 "?" | tab | Cells | M | 1 | with planned areamodel |
| 10 | `equalgroups` | 912 (152/759/1) | 5 btn · C | band | Counting | M | 1 | with planned sharemat / fractionofset |
| 11 | `partwhole` | 880 (393/462/25) | 1 btn · C · ✕18 | tab | Bar | S | 1 | `factfamily` → preset |
| 12 | `bundles` | 813 (164/647/2) | 11 btn · C · 3 "?" | tab | Counting | S (prototyped) | 0 | |
| 13 | `counters` | 769 (260/363/146) | 7 slide pieces | split / overlay | Counting | M | 2 | with planned partmat / countmat |
| 14 | `numbertrack` | 738 (405/313/20) | 3 btn · C | band | Line | S | 2 | |
| 15 | `grid` | 685 (30/652/3) | slide piece or background toggle | overlay | Cells | M | 2 | `areatiles` → preset; dot paper style |
| 16 | `coins` | 582 (44/538/0) | 13 btn · C · 1 "?" | split | Counting | L | 2 | `money` → alias |
| 17 | `clock` | 577 (61/516/0) | 5 btn (**5 below**) · C · scroll · 4 "?" | tab | Dial | M | 2 | |
| 18 | `cube` | 535 (443/35/57) | 10 slide pieces | split | Counting | M | 2 | `cubes` → preset; merge into base10 / numrods |
| 19 | `objects` | 508 (396/109/3) | **26 btn (6 below)** · C · min 17 px · scroll | split | Counting | L | 2 | with planned countmat / storymat |
| 20 | `dotcards` | 485 (319/31/135) | 15 btn · C · ✕22 | tab | Counting | M | 2 | `dots` (cards) → preset |
| 21 | `convert` | 464 (0/464/0) | 2 btn · C · 4 "?" | tab | Table | S | 3 | with planned ratiotable |
| 22 | `hundred` | 456 (106/350/0) | 8 btn · min 14 px · no C | tab | Cells | M | 2 | |
| 23 | `decimalgrid` | 453 (0/453/0) | 6 btn (**6 below**) · C · scroll | tab | Cells | S (prototyped) | 0 | with planned thousandgrid / percentgrid |
| 24 | `fractionlines` | 447 (2/445/0) | 5 btn · C | band | Line | M | 3 | |
| 25 | `compare` | 407 (95/311/1) | 2 btn · C | tab | Counting | S | 2 | with planned matchline |
| 26 | `shapes3d` | 335 (152/182/1) | 12 btn · C "Change shapes" | tab | Shapes | L | 3 | |
| 27 | `fingers` | 331 (298/25/8) | 7 btn · C · scroll | tab | Counting | S | 2 | |
| 28 | `ruler` | 296 (19/277/0) | 3 btn · C | overlay | Line | M | 3 | |
| 29 | `mixedfrac` | 284 (3/281/0) | 5 btn · C | tab | Cells | M | 3 | `fractioncircles` → preset |
| 30 | `angle` | 265 (0/265/0) | 11 btn (4 below) · C · scroll | tab / overlay | Dial | M | 3 | `protractor` → preset |
| 31 | `jug` | 255 (57/197/1) | 4 btn (**4 below**) · C · scroll | tab | Dial | S | 3 | with planned pour / pourfill |
| 32 | `numcards` | 250 (215/27/8) | 4 btn · C | band | Cards | M | 3 | |
| 33 | `unitmeasure` | 249 (182/64/3) | 5 btn · C | band | Line | M | 3 | with planned numrods |
| 34 | `datatable` | 243 (14/229/0) | 3 btn (43 px) · C · own frame | tab | Table | M | 3 | |
| 35 | `scale` | 235 (88/147/0) | 1 btn (**1 below**) · C · scroll | tab | Dial | M | 3 | `balance` → preset; with planned equationbalance |
| 36 | `gridmap` | 213 (60/152/1) | 8 btn (**8 below**) · C · scroll | split | Shapes | L | 3 | `coordgrid` → preset |
| 37 | `patternblocks` | 194 (156/13/25) | 7 btn (**7 below**) · C · scroll | split | Shapes | L | 3 | `tangram` → preset |
| 38 | `rekenrek` | 184 (155/29/0) | 2 btn · C | band | Counting | S | 3 | |
| 39 | `patternmaker` | 175 (153/22/0) | 10 btn · C · 3 "?" | band | Cards | M | 3 | with planned actionpattern |
| 40 | `coordgrid` | 174 (0/174/0) | 3 btn (**3 below**) · C · scroll | tab | Shapes | (gridmap) | 3 | preset of gridmap |
| 41 | `sorter` | 167 (166/1/0) | 7 btn (40 px) · C | split | Cards | M | 4 | with planned venn |
| 42 | `ruletable` | 154 (0/154/0) | 4 btn · C · 5 "?" | tab | Table | S | 4 | |
| 43 | `turns` | 126 (19/107/0) | **12 btn (12 below)** · C · scroll | tab | Dial | M | 4 | |
| 44 | `volume` | 119 (0/119/0) | **12 btn (12 below)** · scroll | split | Shapes | L | 4 | |
| 45 | `position` | 107 (83/24/0) | 7 btn (**7 below**) · C · scroll | tab | Shapes | S | 4 | with planned placescene |
| 46 | `barchart` | 99 (0/99/0) | 4 btn · C · scroll | tab | Table | M | 4 | `bargraph`, `pictogram`, `picturegraph` → presets |
| 47 | `dice` | 78 (71/7/0) | 4 btn · C | tab | Counting | S | 4 | |
| 48 | `protractor` | 67 (0/67/0) | as angle | overlay | Dial | (angle) | 3 | preset of angle |
| 49 | `calendar` | 62 (24/38/0) | 5 btn · C · scroll | tab | Table | M | 4 | |
| 50 | `fractioncircles` | 53 (30/22/1) | as mixedfrac | tab | Cells | (mixedfrac) | 3 | preset of mixedfrac |
| 51 | `tally` | 49 (12/37/0) | 9 btn (36 px) · C | tab | Table | S | 4 | |
| 52 | `lineplot` | 43 (0/43/0) | 3 btn · C | band | Line | S | 4 | |
| 53 | `rod` | 37 (23/1/13) | 4 slide pieces | split | Counting | retire → base10 | 2 | **retire** (key = base10 preset) |
| 54 | `factorpairs` | 32 (2/30/0) | 2 btn · C · 5 "?" | tab | Table | S | 4 | |
| 55 | `timer` | 32 (11/21/0) | 5 btn (39 px) · own ✕ 38 px | tab (floating) | Dial | S | 4 | |
| 56 | `functionmachine` | 28 (0/28/0) | 1 btn · C | band | Table | S | 4 | |
| 57 | `dots` | 26 (1/25/0) | as dotcards / background toggle | tab / overlay | Counting | (dotcards / grid) | 2 | split: dot cards → dotcards preset, dot paper → grid style |
| 58 | `cubes` | 25 (0/25/0) | 8 slide pieces | split | Counting | (cube) | 2 | preset of cube |
| 59 | `pictogram` | 24 (0/24/0) | as barchart | tab | Table | (barchart) | 4 | preset of barchart |
| 60 | `factfamily` | 22 (12/9/1) | 2 btn (**2 below**) · C · scroll · 4 "?" | tab | Bar | (partwhole) | 1 | preset of partwhole |
| 61 | `tangram` | 16 (16/0/0) | as patternblocks | split | Shapes | (patternblocks) | 3 | preset |
| 62 | `balance` | 15 (14/1/0) | 10 btn (2 below) · C · scroll | tab | Dial | (scale) | 3 | preset of scale |
| 63 | `bargraph` | 11 (0/11/0) | as barchart | tab | Table | (barchart) | 4 | alias of barchart |
| 64 | `bar` | 6 (0/6/0) | as barmodel | band | Bar | (barmodel) | 1 | preset of barmodel |
| 65 | `areatiles` | 6 (0/6/0) | slide piece | overlay | Cells | (grid) | 2 | preset of grid (with planned perimeter) |
| 66 | `pv100` | 3 | 1 slide piece per tap | split | Counting | retire | 2 | **retire** → pvchart counters / base10 |
| 67 | `money` | 3 | as coins | split | Counting | (coins) | 2 | alias of coins |
| 68 | `picturegraph` | 3 | as barchart | tab | Table | (barchart) | 4 | alias of pictogram |
| 69 | `flat` | 2 | 1 slide piece per tap | split | Counting | retire | 2 | **retire** → base10 |
| 70 | `pv10` | 0 | 1 slide piece per tap | split | Counting | retire | 2 | **retire** → pvchart counters |
| 71 | `pv1` | 0 | 1 slide piece per tap | split | Counting | retire | 2 | **retire** → pvchart counters |

**Effort of the 52 distinct tools.** **S (18):** bundles, decimalgrid, multchart, partwhole, numbertrack, compare, fingers, convert, jug, rekenrek, ruletable, position, dice, tally, lineplot, factorpairs, timer, functionmachine. **M (25):** numberline, barmodel, tenframe, fractionbar, array, equalgroups, counters, grid, clock, cube, dotcards, hundred, fractionlines, ruler, mixedfrac, angle, numcards, unitmeasure, datatable, scale, patternmaker, sorter, turns, barchart, calendar. **L (9):** pvchart, column, shapes2d, coins, objects, shapes3d, gridmap, patternblocks, volume. Three of them (numberline, bundles, decimalgrid) are already prototyped in WY. The 13 presets / aliases and 7 retired keys cost an adapter each (cfg → base tool), not a build.

---

## 3. Shared kits (template reuse)

Every tool is an `AwsajTool.define` def (TOOL_DESIGN 10.2). Tools of one kit share their part model, gestures and most bubble actions; a new tool in a kit is mostly its picture and words.

| Kit | Part model | Shared gestures | Shared bubble actions | Tools |
|---|---|---|---|---|
| **Counting** (things in zones) | items in zones (`t3`, `o17`, `c5`), zones (columns, frames, parts, groups) | drag item → zone (move / regroup), **ring** to group (10 → regroup), +/− on zone headings | Add 1 · Take it away · Make / Break · Move to … · Colour ▸ | bundles, pvchart, tenframe, counters, cube, objects, dotcards, fingers, rekenrek, dice, coins, equalgroups, compare, (planned) base10, countmat, partmat, sharemat, matchline, storymat, flashdots, numrods, fractionofset |
| **Cells** (shade a grid) | cells / strips (`c37`, `u2`), rows, columns | **paint**, tap → bubble, drag split lines | Shade up to here · Unshade · Cut / Join · Colour ▸ | decimalgrid, fractionbar, mixedfrac, array, hundred, multchart, grid / areatiles, (planned) fractionstrips, areamodel, thousandgrid, percentgrid, paperfold, partition, perimeter |
| **Line** (values along a line) | ticks (`v300`), marks, jumps (`j0`), objects on the line | **drag from A to B** (jump / measure), tap the faint next step, drag a mark | Jump here · Start here · Hide / Show (?) · Colour ▸ | numberline, numbertrack, fractionlines, ruler, unitmeasure, lineplot, (planned) zoomline, doublenumberline, timeline, countingstick, thermometer |
| **Bar** (bars and parts) | bars, parts (`p0`), whole, labels | drag a part's end (size), drag a part to the other bar (compare), tap a part | Split · Label · Hide (?) · Colour ▸ | barmodel, bar, partwhole, factfamily, (planned) barbuilder, equationbalance |
| **Dial** (handles that turn or fill) | handles (hour, minute, arm, level), marks | **drag a handle**, tap a mark to snap | Set to … · Step ± · Hide (?) · Colour ▸ | clock, angle, protractor, scale, balance, jug, timer, turns, (planned) pour, pourfill |
| **Shapes** (pieces on a canvas) | shapes, sides, vertices, faces, pieces, cells of a map | drag a piece, **drag a handle to turn**, tap a side / vertex / face | Turn · Flip · Copy · Take away · Show sides / corners · Colour ▸ | shapes2d, shapes3d, patternblocks, tangram, position, gridmap, coordgrid, volume, (planned) geoboard, nets, symmetry, topview, placescene, shapepicture |
| **Cards / Table** (cells of text and numbers) | cards, rows, cells | drag a card into order / a box, tap a cell, tap 2 cells to compare | Turn over (?) · Move to … · Compare · Colour ▸ | numcards, sorter, patternmaker, ruletable, functionmachine, factorpairs, convert, datatable, tally, barchart (+ presets), calendar, (planned) venn, seqcards, sequencecards, sequence, ratiotable, arrowcards, pvslide, expression, linegraph |
| **Column** (written method) | digits, carries, rows, steps | tap a digit, drag a carry, Next ▶ step | Carry / exchange · Show this step · Hide (?) | column |

---

## 4. Tool by tool (52 distinct tools; aliases and presets point to their base)

**Recolour and ink apply to every tool (Tim, 27 Nov).** Every tappable part listed in a card's bubbles also gets `Colour ▸` and is a 🪄 target with a stable id (TOOL_DESIGN 5.1); ✎ ink works on every tool window and belongs to the tool (5.2). Where a short card does not list colour, its colourable parts are: compare (cubes), ruler (marks, the measured object), jug (water, marks), ruletable (cells), turns (arrow, turn marks), position (teddy, objects), factorpairs (pair rows), functionmachine (in / out numbers); timer has none.

Each card: **Does** (what it is for) · **Today** (controls; problems quoted from TOOLS_INVENTORY / the player) · **Gestures** · **Bubbles** (per tappable part) · **Header** (fields "?" until shown; range; mode) · **Colour parts** · **Help steps** (outline; coach marks are steps 1, 2 and the ? tip) · **Place / kit / effort**.

### Wave 0 (prototyped in `tool-looks/wy.html`)

#### 1. `numberline` Number line · 3,083 uses (rank 1) · band · Line · M · wave 0
- **Does:** open line, fractions (den), decimals, jumps shown one by one.
- **Today:** 2 buttons; ✕ 14 px, smallest control 12 px; "Fixed-width SVG: ⇲ scales the whole window, it cannot widen the line (0-1,000 cramped)"; "the 4 in the example is not shown as text (jump labels hidden until stepped)"; Show all hidden in a button.
- **Gestures:** drag from a number to a number = jump (ghost arc while dragging); tap the faint next jump = show it; tap a "?" = show it.
- **Bubbles:** *number*: Jump here from N (or drag) · Start here · Hide / Show this number · Colour ▸. *jump*: Hide / Show the size · Colour ▸ · Take this jump away (and after). *background*: Next jump · Show all jumps.
- **Header:** Start · Jumps · = Land on (answer); range "Line 0 to 1,000 by 100" (keypad); fractions: den field; decimals: places field.
- **Colour parts:** jumps (arc + head), numbers (badge + tick), marks.
- **Help:** drag a jump · tap the faint jump · tap a number · tap a jump to hide / colour · change the line in the header. Width: band place gives the line the full stage width (fixes "cramped").

#### 2. `bundles` Hundreds, tens and ones · 813 (rank 12) · tab · Counting · S · wave 0
- **Does:** sticks in bundles of 10 and a bucket of 100; break and make.
- **Today:** **11 pill buttons in two rows** + collapsed "Change numbers" (Tim: "busy and messy", "Change numbers folded away at the bottom"); readouts "?" in a separate row; "at 10+ tens the window needs scrolling".
- **Gestures:** drag a ten to the Ones = break; drag a ten into the bucket = make 100; ring 10 ones = make 10 (ring fewer = group bubble); drag a hundred to the Tens = break; +/− on the column headings.
- **Bubbles:** *ten*: Break into 10 ones · Make 1 hundred · Colour ▸ · Take it away. *one*: Make 1 ten · Colour ▸ · Take it away. *hundred*: Break into 10 tens · Colour ▸ · Take it away. *column*: Add 1 · Take 1 · Make / Break · Colour them all. *ring group*: Colour them · Make (needs 10) · Take them away.
- **Header:** Hundreds · Tens · Ones · = Number (digit picker for hundreds, keypad for the rest).
- **Colour parts:** each stick of a one, each ten, each hundred; colour follows break / make.
- **Help (7 steps):** tap · drag to Ones · ring 10 · drag to bucket · +/− · colour 3 tens red = 30 · header ?.

#### 3. `decimalgrid` Decimal grid · 453 (rank 23) · tab · Cells · S · wave 0
- **Does:** a whole as 10 tenths or 100 hundredths; shade, read as decimal, fraction, words.
- **Today:** 6 buttons, **6 of 6 below the fold** docked at 1366 (Tim's example); "Tenths / Hundredths switch is a button BELOW the grid"; "**switching grids CLEARS the shading** (3 tenths cannot become 30 hundredths on the same grid)"; does not remember the last grid; never a chosen `best` (453 uses are all fallback).
- **Gestures:** paint across; tap → bubble.
- **Bubbles:** *tenth / hundredth*: Shade up to here (or drag) · Unshade from here · Colour ▸ (two colours = 0.3 + 0.4) · Cut into hundredths / Join into tenths.
- **Header:** Decimal (answer, keypad with ".") · Fraction (stacked) · In words; mode Tenths | Hundredths (keeps the shading: 0.7 = 0.70).
- **Colour parts:** strips and squares; colours kept across the switch.
- **Help (5):** paint · tap · colour 0.3 + 0.4 · switch to hundredths · header ?.

### Wave 1 (most used)

#### 4. `pvchart` Place value chart · 2,071 (rank 2) · band (wide charts) / tab · Counting · L · wave 1
- **Does:** columns M … O . t h, digits or counters, exchange 10 for 1.
- **Today:** 2 buttons + C; "Window version hides all digits (**25 "?" readouts**) until tapped; the example 3,045.27 is not shown as text at first; the slide-piece version (no cfg) sits on the slide with no window". Chosen as `best` only 13 times (2,057 fallback): teachers do not reach for it.
- **Gestures:** tap a column heading +/− (counters); drag a counter to the next column left = exchange (10 → 1, ghost "Make 1 hundred"), right = break (1 → 10); ring 10 counters = exchange; drag a digit card in.
- **Bubbles:** *counter*: Exchange 10 for 1 (needs 10) · Break into 10 · Colour ▸ · Take away. *column*: Add 1 · Take 1 · Show / hide this digit · Colour them all. *digit*: Hide (?) · Change (digit picker).
- **Header:** the number (answer) · per-column digit fields only when the problem asks for them (not 25 "?"); range field: columns "from Th to h"; mode Digits | Counters.
- **Colour parts:** counters, digit cards, whole columns.
- **Help (5):** + / − · drag to exchange · ring 10 · tap a digit · show the number. **Absorbs pv100 / pv10 / pv1** (they become counters in this tool).

#### 5. `barmodel` Bar model (tape diagram) · 1,757 (rank 3) · band · Bar · M · wave 1
- **Does:** part-whole, compare, equal / share bars; "?" on any part.
- **Today:** 1 button + C (mode, whole, parts all hidden in "Change numbers"); only 43 chosen `best`.
- **Gestures:** drag a part's right end = resize (snaps to whole numbers or units); drag a part onto the other bar = compare bars line up; tap a "?" = show.
- **Bubbles:** *part*: Split into equal parts (digit picker) · Hide value (?) · Label (keypad / word list) · Colour ▸. *whole bracket*: Hide (?) · Change. *gap (compare)*: Show the difference · Hide (?).
- **Header:** whole · parts · difference (answer marked); mode Part-whole | Compare | Equal parts.
- **Colour parts:** each part, each equal unit, the difference.
- **Help (5):** tap a part · drag its end · split it · compare 2 bars · header ?. **`bar` → preset** (parts + whole).

#### 6. `tenframe` Ten frame · 1,572 (rank 4) · tab · Counting · M · wave 1
- **Does:** 5 / 10 frames, 1-3 frames, two colours.
- **Today:** **a slide piece**: "no window; tap a box to add a counter; same removal problem as counters" (🗑 also clears the ink); most chosen `best` of all (936).
- **Gestures:** tap an empty box = fill (the one tool where a tap acts at once: an empty box has nothing to break; documented exception, bubble on filled counters); drag a counter between frames / out; ring counters = group bubble; +/− on the frame heading.
- **Bubbles:** *counter*: Flip colour · Colour ▸ · Take away. *frame*: Fill it · Empty it · Add a frame · Five frame / Ten frame.
- **Header:** How many (answer) · How many more to 10 · second colour count; frames field.
- **Colour parts:** counters (2 colours by default, any of 6).
- **Help (4):** tap a box · flip / colour · ring a group · how many more to 10. Overlay place keeps the "on the slide" feel for PK.

#### 7. `column` Column method (+ − × ÷) · 1,306 (rank 5) · split · Column · L · wave 1
- **Does:** written methods, step-by-step or manual, carries / exchanges, long and short division.
- **Today:** own layout, 5 buttons, "Step-by-step / manual modes; no Change numbers frame (own layout)" but a collapsed "Change the problem"; 2 chosen `best` of 1,306 uses.
- **Gestures:** Next ▶ / ◀ Back on the step bar (the model); tap a digit; drag a carry / exchange digit to its column.
- **Bubbles:** *digit*: Exchange 1 ten for 10 ones · Hide (?) · Colour ▸. *step*: Show this step · Say it (caption). *answer digit*: Type (digit picker).
- **Header:** a op b = answer fields; mode Steps | Manual; layout Long | Short (÷).
- **Colour parts:** digits, carries, a whole place column (link to bundles colours).
- **Help (5):** Next step · exchange · type a digit · manual mode · header.

#### 8. `fractionbar` Fraction bars · 1,218 (rank 6) · band · Cells · M · wave 1
- **Does:** 1 to n bars cut into equal parts; shade.
- **Today:** 3 buttons + C (den, shaded, bars hidden); "?" readout.
- **Gestures:** paint parts; tap → bubble; drag a bar's cut line count ± (or bubble).
- **Bubbles:** *part*: Shade up to here · Unshade · Colour ▸ · Cut each part in 2. *bar*: Add a bar · Take this bar away · Cut into … (digit picker).
- **Header:** shaded / den (stacked fraction, answer) · in words; bars field.
- **Colour parts:** every part (two colours for 2/5 + 1/5).
- **Help (4):** paint · tap a part · cut again (equivalence) · header. Grows into the planned `fractionstrips` wall (same kit).

#### 9. `multchart` Multiplication chart · 1,099 (rank 7) · tab · Cells · S · wave 1
- **Does:** times table grid; read down the columns (Tim rule).
- **Today:** **no buttons at all**, ✕ 19 px, `hit [row, col]` only from the setup.
- **Gestures:** tap a cell = bubble; drag along a row / column = highlight it; paint a rectangle from the corner = row × column.
- **Bubbles:** *cell*: Show the fact (row × col) · Hide (?) · Colour ▸ · Show its column. *heading*: Highlight this column · Hide the column (?).
- **Header:** row × col = product (answer); up-to field (10 / 12).
- **Colour parts:** cells, whole rows / columns (multiples pattern).
- **Help (3):** tap a cell · drag down a column · colour the multiples.

#### 10. `shapes2d` 2D shapes · 1,024 (rank 8) · tab · Shapes · L · wave 1
- **Does:** shapes with sides, vertices, symmetry, angles; drag to move.
- **Today:** 8 buttons + collapsed "Change shapes"; "Own layout, needs vertical scroll docked".
- **Gestures:** drag a shape = move; drag the turn handle = rotate; tap a side / vertex = bubble; ring shapes = group.
- **Bubbles:** *shape*: Count sides · Count corners · Show lines of symmetry · Turn · Colour ▸. *side*: Show its length · Mark equal sides · Colour ▸. *vertex*: Show the angle · Right angle? .
- **Header:** sides · vertices · name (answer); shape field (choice list of names); regular on / off.
- **Colour parts:** whole shape, each side, each vertex dot.
- **Help (5):** tap a shape · tap a side · turn · symmetry · change the shape.

#### 11. `array` Array · 930 (rank 9) · tab · Cells · M · wave 1
- **Does:** rows × columns of dots, split a column (distributive).
- **Today:** 2 buttons + C; 3 "?".
- **Gestures:** drag the split line between columns (5 × 7 = 5 × 5 + 5 × 2); paint rows; +/− on the row and column headings (counts are the move).
- **Bubbles:** *dot / row*: Split here · Colour this row ▸ · Hide total (?). *split part*: Show its fact · Colour ▸.
- **Header:** rows × cols = total (answer); split field.
- **Colour parts:** dots, rows, the two parts of a split.
- **Help (4):** +/− rows · drag the split · colour a part · header. Planned `areamodel` extends it (same kit).

#### 12. `equalgroups` Equal groups · 912 (rank 10) · band · Counting · M · wave 1
- **Does:** groups × each = total, remainder.
- **Today:** 5 buttons + C; 1 "?".
- **Gestures:** drag items from a pile into groups (share); +/− on a group; ring = make a group.
- **Bubbles:** *group*: Add 1 to every group · Take 1 from every group · Colour ▸ · Take this group away. *item*: Move to … · Colour ▸. *remainder*: Show it · Hide (?).
- **Header:** groups · each · = total (answer) · remainder.
- **Colour parts:** items, whole groups.
- **Help (4):** share by dragging · +/− · ring a group · header. With planned `sharemat`, `fractionofset`.

#### 13. `partwhole` Part-whole model · 880 (rank 11) · tab · Bar · S · wave 1
- **Does:** cherry / number bond; fact family option.
- **Today:** 1 button + C; ✕ 18 px; `factfamily`: "Needs vertical scroll; 2 buttons below the fold".
- **Gestures:** tap a circle = bubble; drag a counter from the whole into a part (with counters on).
- **Bubbles:** *whole / part*: Hide (?) · Change (keypad) · Colour ▸ · Show counters. *fact (fact family)*: Show this fact · Hide.
- **Header:** whole · part · part (answer marked); facts field (on / 4 / 8). **`factfamily` → preset** (facts on).
- **Colour parts:** circles, counters inside.
- **Help (3):** tap a part · move counters · show the facts.

### Wave 2

#### 14. `counters` Two-color counters · 769 (rank 13) · split / overlay · Counting · M
- **Today:** "Opens as PIECES on the slide (no window, no ✕, no 💬); removed only by 🗑, which also clears the ink."
- **Plan:** a counters mat window (overlay place keeps them "on the slide"); tap → Flip · Colour ▸ · Take away; ring = group bubble (Flip them, Colour them); drag to arrange; +/− heading. Header: red · yellow · = total. Help (4): add · flip · ring · total. Becomes the base of planned `partmat` / `countmat`.

#### 15. `numbertrack` Number track · 738 (rank 14) · band · Line · S
- **Today:** 3 buttons + C; "from > to counts back".
- **Plan:** drag the marker along (hops counted); tap a square → Hide (?) · Mark · Colour ▸ · Hop here. Header: from · to · marker (answer). Help (3).

#### 16. `grid` Grid paper (+ `areatiles` preset, dot-paper style) · 685 (rank 15) · overlay · Cells · M
- **Today:** "Grid paper as a slide piece (with cols/rows) or the whole-slide background toggle (no cfg): **two different behaviours under one name**"; `areatiles` slide piece.
- **Plan:** one overlay tool: paint squares (area), drag a rectangle from a corner (cols × rows), tap a square → Colour ▸ · Count · Clear. Header: cols × rows = area · perimeter; style Squares | Dots. The background toggle moves to the pen bar (not a tool). Help (3).

#### 17. `coins` Money (QR notes, dh coins) · 582 (rank 16) · split · Counting · L
- **Today:** 13 buttons + C; "The example total 65 dh is hidden ("?") until tapped". `money` = alias.
- **Plan:** a bank tray of coins / notes on the left, a mat on the right: drag from the tray to the mat (copies); drag back = remove; ring coins = group total; tap a coin → Exchange (5 × 1 dh → 5 dh) · Colour ▸ · Take away. Header: total (answer) · price · change; Qatari rules by grade (TOOL_SPECS 1.5). Help (4).

#### 18. `clock` Clock · 577 (rank 17) · tab · Dial · M
- **Today:** 5 controls, "**All 5 controls below the fold** when docked; dragging hands on touch to be checked".
- **Plan:** drag the minute hand (hour follows), drag the hour hand; tap a number → Set the minute hand here; tap a hand → Hide (?) · Colour ▸. Header: time (answer, digital field) · to-time (elapsed) · mode Analog | Both. Help (3).

#### 19. `cube` Unit cubes / cube towers (+ `cubes` preset) · 535 (rank 18) · split · Counting · M
- **Today:** "Pieces, no window"; 443 chosen `best` (early years).
- **Plan:** a cubes mat window: drag cubes to snap into towers, tap a cube → Break the tower here · Colour ▸ · Take away; ring towers = compare. Header: each tower's count · total · difference. Merges with planned `base10` (ones) and `numrods`. Help (3).

#### 20. `objects` Picture counters · 508 (rank 19) · split · Counting · L
- **Today:** **26 buttons (6 below the fold)**, smallest **17 px**, inner scroll: the worst control wall in the player.
- **Plan:** a picture tray (the problem's kinds only) + the mat with hoops; drag to add / move / sort; tap a picture → Copy · Colour ▸ · Take away · Move to hoop …; ring = group count. Header: how many (answer) per kind, total. The 26 buttons become the tray (pictures) + the bubble. Help (4). Base for planned `countmat`, `storymat`.

#### 21. `dotcards` Dot cards (+ `dots` cards preset) · 485 (rank 20) · tab · Counting · M
- **Today:** 15 buttons + C; ✕ 22.
- **Plan:** tap the card → Flash (1-3 s) · Show parts in 2 colours · Next card · Colour ▸; header: how many (answer) · parts a + b · layout field (dice / domino / frame / line / scatter). Flash timing lives in the bubble, not a pill row. Help (3). With planned `flashdots`.

#### 22. `hundred` 100 square / 120 chart · 456 (rank 22) · tab · Cells · M
- **Today:** 8 buttons, smallest **14 px**, no set-up section.
- **Plan:** paint to shade; tap a number → Hide (?) · Colour ▸ · +10 / −10 jump (arrow drawn) · Show multiples of n. Header: start/end field (1-100 / 0-99 / 1-120); multiples field. Help (4).

#### 23. `compare` Compare (<, >, =) · 407 (rank 25) · tab · Counting · S
- **Plan:** two towers; tap the middle box → < · > · = (3 big choices = the bubble); drag cubes between towers; header: a · sign (answer) · b. Help (2). With planned `matchline`.

#### 24. `fingers` Fingers · 331 (rank 27) · tab · Counting · S
- **Today:** 7 buttons + C, scroll.
- **Plan:** tap a finger = up / down (acts: a finger has no destructive move; documented exception); bubble on the hand: Flash · Show "5 and 2" · Colour ▸; header: how many (answer). Help (2).

### Wave 3

#### 25. `convert` Convert units · 464 (rank 21) · tab · Table · S
- **Today:** 2 buttons + C; 4 "?"; never a chosen `best`.
- **Plan:** a two-row table; tap a cell → Show (?) · Hide · Colour ▸; drag a ×factor arrow between rows (shown); header: pair (choice list: m-cm, kg-g …) · factor. Help (3). With planned `ratiotable`, `doublenumberline`.

#### 26. `fractionlines` Compare fraction lines · 447 (rank 24) · band · Line · M
- **Plan:** stacked lines per den; drag a mark along a line (snaps to ticks); tap a tick → Line up the others here · Hide (?) · Colour ▸. Header: the marks' fractions (stacked); dens field. Help (3).

#### 27. `shapes3d` 3D shapes · 335 (rank 26) · tab · Shapes · L
- **Today:** 12 buttons + collapsed "Change shapes".
- **Plan:** drag to turn; tap a face / edge / vertex → Count them · Show the 2D face · Show net · Colour ▸. Header: faces · edges · vertices · name. Help (4). With planned `nets`.

#### 28. `ruler` Ruler · 296 (rank 28) · overlay · Line · M
- **Plan:** see-through ruler on the problem: drag to move, drag the dashed end (length), drag the turn handle; tap a mark → Read here · Mark. Header: length (answer) · unit (in / cm) · marks (1, 1/2, 1/4, 1/8). Help (3).

#### 29. `mixedfrac` Mixed numbers (+ `fractioncircles` preset) · 284 (rank 29) · tab · Cells · M
- **Plan:** paint parts across wholes; tap a whole → Fill it · Empty it · Colour ▸; header: mixed · improper (stacked) · shape (square / circle). Help (3).

#### 30. `angle` Angle maker (+ `protractor` preset) · 265 (rank 30) · tab / overlay · Dial · M
- **Today:** 11 buttons (4 below the fold) + C, scroll.
- **Plan:** drag the arm (white circle) to turn; drag the split arm; tap the angle → Show degrees · Hide (?) · Colour ▸ · Right angle check. Header: degrees (answer) · parts a + b; protractor on / off (overlay place for the protractor). Help (3).

#### 31. `jug` Measuring jug · 255 (rank 31) · tab · Dial · S
- **Today:** "All 4 buttons below the fold when docked".
- **Plan:** drag the water level; tap a mark → Fill to here · Hide (?); header: amount (answer) · max · step · unit. Help (2). With planned `pour`, `pourfill`.

#### 32. `numcards` Number cards · 250 (rank 32) · band · Cards · M
- **Plan:** drag cards into order; tap a card → Turn over (?) · Colour ▸ · Swap with …; header: from · to · order (shuffle). Help (3).

#### 33. `unitmeasure` Measure with units · 249 (rank 33) · band · Line · M
- **Plan:** drag objects; drag the end circle (length); drag units (cubes / clips) along; tap an object → Measure with cubes · Compare · Colour ▸. Header: each length · unit · mode Length | Height. Help (3).

#### 34. `datatable` Table · 243 (rank 34) · tab · Table · M
- **Today:** "Bigger controls (43 px), not the shared frame".
- **Plan:** tap a cell → Hide (?) · Compare with … · Colour ▸ (row / column); header: title · totals on / off. Help (2).

#### 35. `scale` Weighing scale (+ `balance` preset) · 235 (rank 35) · tab · Dial · M
- **Today:** "The example value 750 is not shown as text; its only button is below the fold"; `balance`: 10 buttons.
- **Plan:** dial: drag the pointer / items on; balance: drag objects onto the pans (tilts live); tap a pan → Add one · Take one · Colour ▸. Header: value (answer) · max · step · unit; mode Dial | Balance. Help (3). With planned `equationbalance`.

#### 36. `gridmap` Grid map moves (+ `coordgrid` preset) · 213 (rank 36) · split · Shapes · L
- **Today:** "All 8 buttons below the fold"; coordgrid "All 3 buttons below the fold".
- **Plan:** drag the character square by square (path drawn); tap a square → Go here (route) · Put an item · Colour ▸; tap a point (coordinates) → Plot · Label. Header: start · moves (answer) · goal; mode Moves | Turns | Coordinates. Help (4).

#### 37. `patternblocks` Pattern blocks (+ `tangram` preset) · 194 (rank 37) · split · Shapes · L
- **Today:** "All 7 buttons below the fold when docked" (both).
- **Plan:** tray of blocks; drag to place (snaps to the outline); drag the turn handle; tap a block → Turn · Flip · Copy · Colour ▸ · Take away. Header: outline field · blocks used. Help (4). With planned `shapepicture`.

#### 38. `rekenrek` Rekenrek · 184 (rank 38) · band · Counting · S
- **Plan:** tap a bead = slide it and all beads before it (the real rekenrek move, an exception like fingers); drag several; bubble on a row: Slide 5 · Clear row · Colour ▸. Header: how many (answer). Help (2).

#### 39. `patternmaker` Pattern maker · 175 (rank 39) · band · Cards · M
- **Today:** 10 buttons + C; 3 "?".
- **Plan:** drag items from a tray into the blanks; tap a blank → Show (?) · What comes next?; tap an item → Colour ▸ · Swap. Header: pattern rule (AB, AAB …) · repeats · blanks. Help (3). With planned `actionpattern`.

### Wave 4

#### 40. `sorter` Sorter · 167 (rank 41) · split · Cards · M
- **Today:** "Bigger controls (40 px) than the other tools: inconsistent sizing".
- **Plan:** drag a card into a box (the gesture that "tap a card, then tap a box" was imitating); tap a card → Move to … · Colour ▸; header: rule · groups. Help (2). With planned `venn`.

#### 41. `ruletable` Rule table · 154 (rank 42) · tab · Table · S
- **Plan:** tap a cell → Show (?) · Hide; tap the rule → Hide (?) · Change; header: rule · inputs. Help (2).

#### 42. `turns` Turns and directions · 126 (rank 43) · tab · Dial · M
- **Today:** "**12 of 12 buttons below the fold** when docked".
- **Plan:** drag the arrow round; tap a turn mark (¼, ½, ¾, full) → Turn here · Clockwise / anticlockwise; header: start · turn (answer) · direction. Help (2).

#### 43. `volume` Volume explorer · 119 (rank 44) · split · Shapes · L
- **Today:** "**12 of 12 buttons below the fold** when docked at 1366; 90° turns only, no perspective".
- **Plan:** drag to turn (any angle); +/− on the l, w, h edges (steppers on the picture's own edge labels); tap a layer → Show this layer · Hide layers above · Colour ▸. Header: l × w × h = volume (answer) · unit. Help (3).

#### 44. `position` Position · 107 (rank 45) · tab · Shapes · S
- **Today:** "All 7 buttons below the fold".
- **Plan:** drag the teddy; tap a place (on, under, next to …) → Put it here · Say it (caption). Header: position word (answer). Help (2). With planned `placescene`.

#### 45. `barchart` Bar graph (+ `bargraph`, `pictogram`, `picturegraph` presets) · 99 (rank 46) · tab · Table · M
- **Plan:** drag a bar's top to its value; tap 2 bars → Compare (difference shown); tap a bar → Hide (?) · Colour ▸. Header: title · scale step · key (pictogram). Help (3).

#### 46. `dice` Dice · 78 (rank 47) · tab · Counting · S
- **Plan:** tap a die → Roll it · Set (digit picker) · Colour ▸; tap the background → Roll all; header: dice values · total (answer) · sides. Help (2).

#### 47. `calendar` Calendar · 62 (rank 49) · tab · Table · M
- **Plan:** tap 2 dates = days between (the existing gesture); tap a date → Mark · Count from here · Colour ▸; header: month · year · days between (answer). Help (2).

#### 48. `tally` Tally chart · 49 (rank 51) · tab · Table · S
- **Plan:** tap a row = add a mark (an exception: adding a tally is the move); bubble on a row: Take 1 · Hide count (?) · Colour ▸; header: total. Help (2).

#### 49. `lineplot` Line plot · 43 (rank 52) · band · Line · S
- **Plan:** tap above a mark = add an X (exception as tally); bubble on an X column: Take 1 · Hide (?) · Colour ▸; header: from · to · den. Help (2).

#### 50. `factorpairs` Factor pairs · 32 (rank 54) · tab · Table · S
- **Plan:** tap a pair row → Show (?) · Build as an array (opens array preset); header: n · number of pairs (answer). Help (2).

#### 51. `timer` Timer · 32 (rank 55) · tab (floating) · Dial · S
- **Today:** "Only tool with a 38 px ✕ (its own placement at the top right)".
- **Plan:** the shared window; drag the dial to set; tap the dial → Start · Pause · Reset; header: minutes · seconds. Help (1).

#### 52. `functionmachine` Function machine · 28 (rank 56) · band · Table · S
- **Plan:** drag a number into the machine (in → out animates); tap the rule → Hide (?) · Change; header: input · rules · output (answer). Help (2).

### Retired as separate tools (keys kept as presets so every lesson keeps working)

| Key | Uses | Today | Becomes |
|---|---|---|---|
| `rod` | 37 | 4 slide pieces, "Pieces, no window" | `base10` preset (rods only); until base10 exists: `bundles` tens |
| `flat` | 2 | "One piece per tap, no window" | `base10` preset (flats) |
| `pv100`, `pv10`, `pv1` | 3 / 0 / 0 | "One piece per tap, no window" | `pvchart` in Counters mode |
| `cubes` | 25 | 8 slide pieces | `cube` preset (towers) |
| `areatiles` | 6 | slide piece | `grid` preset (area) |

---

## 5. Merge and retire candidates (near-duplicates)

1. **Base-ten family: rod / cube / cubes / flat / pv100 / pv10 / pv1 vs bundles vs pvchart counters vs planned `base10`.** Five ways to show the same place value today, three of them slide pieces with no window. Plan: **`base10`** (planned #1 by estimate, ~1,200 problems) is the one blocks mat (flats, rods, cubes on a H T O mat, regroup by ring / drag, same gestures and bubbles as bundles); `bundles` stays for the K-2 stick story; `pvchart` takes the counters (pv*). `cube` stays as loose unit cubes / towers (counting, measuring) and merges with planned `numrods`.
2. **Grid paper / area tiles / dot paper.** One `grid` overlay tool with Squares | Dots style and an area mode; the whole-slide background toggle leaves the tool list (pen bar setting).
3. **Bar graph family:** `barchart` = base; `bargraph` alias; `pictogram`, `picturegraph` = mode "picture" presets.
4. **Part-whole family:** `partwhole` base; `factfamily` preset; `bar` → barmodel preset; planned `partmat` reuses partwhole's model with counters.
5. **Fractions:** `fractionbar` (+ planned `fractionstrips` wall), `mixedfrac` (+ `fractioncircles`), `fractionlines`, `decimalgrid` (+ planned `thousandgrid`, `percentgrid`) share the Cells kit; consider one "Fraction pieces" tool with Bars | Circles | Wall modes after wave 3 if usage stays low for circles (53).
6. **Money:** `money` alias of `coins`.
7. **Angles:** `protractor` preset of `angle`; **scale / balance:** `balance` preset of `scale`; **maps:** `coordgrid` preset of `gridmap`; **blocks:** `tangram` preset of `patternblocks`.
8. **Counting mats:** `counters`, `objects`, planned `countmat`, `partmat`, `storymat`, `sharemat` all sit on one Counting-kit mat (tray + zones); build the mat once in wave 2, then each is a preset with its own picture and words.
9. **Sequence cards:** planned `seqcards`, `sequencecards`, `sequence` are three keys for one tool (days / months / events / line-ups); build one `seqcards`, keep the other two keys as presets.
10. **Pour:** planned `pour` and `pourfill` = one capacity tool with Compare | Fill modes, built on `jug`.

---

## 6. Planned tools (43): built directly in the new design

None of these exists yet; each is written as a WY tool def from the start (no "Change numbers", no pill rows, help + colour + ink from the shell). *Uses* = problems already naming it (best / support); *est* = the catalogue estimate. Order = by real uses, then estimate.

| Key | Name | Uses | Est | Kit | Place | Note |
|---|---|---|---|---|---|---|
| `matchline` | Match and compare (one-to-one lines) | 313 | 200 | Counting | tab | drag lines between two rows = the gesture; compare bubble |
| `countmat` | Counting mat | 288 | 400 | Counting | split | tap to count once (the one-to-one move), bubble: undo count · colour; TOOL_SPECS model tool |
| `partmat` | Part-whole mat with counters | 188 | 500 | Counting | split | partwhole model + counters mat |
| `flashdots` | Subitising flash | 137 | 250 | Counting | tab | dotcards + flash bubble |
| `storymat` | Number story mat | 97 | 350 | Counting | split | objects mat + scene |
| `sharemat` | Share and group | 91 | 530 | Counting | split | deal one by one = drag; equalgroups model |
| `venn` | Venn and Carroll diagrams | 84 | 150 | Cards | split | sorter + overlap zones |
| `geoboard` | Geoboard | 80 | 450 | Shapes | tab | drag bands peg to peg |
| `paperfold` | Paper folding | 79 | 700 | Cells | band | fold = drag the edge over; unfold; shade |
| `placescene` | Position scene | 71 | 120 | Shapes | split | position + scenes |
| `topview` | Scene and map builder | 68 | 150 | Shapes | split | tilt handle = side → top view |
| `actionpattern` | Action and sound patterns | 62 | 150 | Cards | band | patternmaker with action cards |
| `partition` | Partition shapes | 52 | 450 | Cells | tab | draw a cut line = the gesture; "equal?" bubble |
| `pour` | Pour and compare | 42 | 120 | Dial | tab | jug kit, Compare mode |
| `seqcards` | Sequence cards | 41 | 200 | Cards | band | numcards kit; one tool for the 3 sequence keys |
| `numeralwrite` | Write the number | 39 | 150 | (ink) | tab | built on the shell's ink layer: trace = pen |
| `sequencecards` | Sequence cards (first, then) | 39 | 120 | Cards | band | preset of seqcards |
| `equationbalance` | Number balance | 33 | 400 | Dial | tab | scale kit (balance) with numbers |
| `shapehunt` | Shape hunt | 24 | 110 | Shapes | split | sort photos into shape hoops |
| `shapepicture` | Shape pictures | 24 | 120 | Shapes | split | patternblocks kit, copy mode |
| `fractionstrips` | Fraction wall | 21 | 1100 | Cells | band | fractionbar kit; TOOL_SPECS model tool |
| `pourfill` | Fill and count | 19 | 120 | Dial | tab | preset of pour |
| `areamodel` | Area model | 16 | 1100 | Cells | split | array kit + split lines |
| `nets` | Nets | 16 | 130 | Shapes | tab | shapes3d kit, fold handle |
| `arrowcards` | Place value arrow cards | 14 | 550 | Cards | band | drag cards to stack / pull apart |
| `numrods` | Number rods | 13 | 200 | Counting | split | cube kit, lengths 1-10 |
| `fractionofset` | Fraction of an amount | 10 | 320 | Counting | band | equalgroups + bar model |
| `countingstick` | Counting stick | 9 | 220 | Line | band | numberline kit, hide sections |
| `sequence` | Sequence cards (day and night) | 9 | 100 | Cards | band | preset of seqcards |
| `base10` | Base-ten blocks mat | 8 | 1200 | Counting | split | **replaces the piece family**; bundles gestures; TOOL_SPECS model tool |
| `symmetry` | Mirror and symmetry | 4 | 90 | Shapes | tab | ink + mirror line |
| `timeline` | Time number line | 2 | 400 | Line | band | numberline kit with times |
| `expression` | Order of operations stepper | 2 | 110 | Cards | band | step bar like column |
| `barbuilder` | Bar model builder | 0 | 800 | Bar | band | barmodel kit, students draw bars (ink → bar) |
| `doublenumberline` | Double number line | 0 | 650 | Line | band | two numberline instances aligned |
| `zoomline` | Zoom number line | 0 | 550 | Line | band | numberline + zoom bubble ("Zoom into 3 to 4") |
| `pvslide` | Place value slider | 0 | 500 | Cards | band | pvchart digits that slide |
| `perimeter` | Area and perimeter explorer | 0 | 320 | Cells | tab | grid kit, area mode |
| `thousandgrid` | Thousandths grid | 0 | 260 | Cells | tab | decimalgrid kit, 3rd level |
| `ratiotable` | Ratio table | 0 | 250 | Table | tab | convert kit |
| `linegraph` | Line graph | 0 | 60 | Table | tab | barchart kit, points |
| `thermometer` | Thermometer | 0 | 50 | Line | tab | numberline kit, vertical |
| `percentgrid` | Percent grid | 0 | 50 | Cells | tab | decimalgrid preset |

---

## 7. Phased rollout

Coverage = share of the 20,788 problems that name at least one built tool, reached when the wave is done (computed from the same scan).

| Wave | Tools | New / changed | Coverage (cumulative) |
|---|---|---|---|
| **0 · shell + pilots** (week 1) | the shell (`tool.js` / `tool.css`: chrome, header, bubble, swatches, ink, help, coach, undo, save), token fixes, magic.js bridge, **numberline, bundles, decimalgrid** (from the prototype) | 3 tools | **20%** |
| **1 · most used** (weeks 2-3) | **pvchart, barmodel (+bar), tenframe, column, fractionbar, multchart, shapes2d, array, equalgroups, partwhole (+factfamily)** | 10 tools (+2 presets) | **69%** |
| **2 · early years + money / time** (weeks 4-5) | counters, numbertrack, grid (+areatiles, dot paper), coins (+money), clock, cube (+cubes), objects, dotcards (+dots), hundred, compare, fingers; **retire** rod / flat / pv100 / pv10 / pv1 into presets; **planned:** Counting mat kit → `countmat`, `partmat`, `matchline` | 11 tools + 3 planned | **85%** |
| **3 · measures, shapes, fractions** (weeks 6-8) | convert, fractionlines, shapes3d, ruler, mixedfrac (+fractioncircles), angle (+protractor), jug, numcards, unitmeasure, datatable, scale (+balance), gridmap (+coordgrid), patternblocks (+tangram), rekenrek, patternmaker; **planned:** `base10`, `fractionstrips`, `flashdots`, `sharemat`, `storymat` | 15 tools + 5 planned | **97%** |
| **4 · the rest** (weeks 9-10) | sorter, ruletable, turns, volume, position, barchart (+3 presets), dice, calendar, tally, lineplot, factorpairs, timer, functionmachine; remaining planned tools by real uses | 13 tools + planned | **100%** |

**The proposed wave 1 list (the ~10 most used, after the 3 prototyped pilots):** `pvchart`, `barmodel`, `tenframe`, `column`, `fractionbar`, `multchart`, `shapes2d`, `array`, `equalgroups`, `partwhole`. With wave 0 (`numberline`, `bundles`, `decimalgrid`) this is the full top 12 by usage plus Tim's decimal-grid example, covering 69% of the problems that name a built tool.

**Per wave, done means:** the tool passes the shared acceptance tests (TOOL_DESIGN 10.3) at 1920 and 1366, light and dark; its help has 3-7 steps with working Show me targets; its parts are recolourable by bubble and by 🪄; its key, setup keys and every lesson that names it still open it with the problem's numbers; and `tools_catalog.py` + TOOLS_CATALOG.md are re-run (presets keep their keys).
