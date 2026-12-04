# Tools inventory (27 Nov 2026, drafts-w09)

Every built tool opened with its catalogue example (`tools_catalog.py` EXISTING[k].example) on a plain slide of `g4-multiples`, at **1366×768**, default settings (Auto layout = docked on screens ≥ 1100 px, zoom to the problem on). Measured by `journeys/tools_inventory.js`; data in `inventory/inventory.json`, thumbnails in `inventory/thumbs/`. Re-run: BASELINE/HOW_TO_RUN.md §4.

## What every tool has in common today (the framework, the biggest quirks)

- **Opening any windowed tool at 1366×768 shrinks the slide from 72% to 34%** (`fit()` with the docked column + zoom to the problem), and the tool itself is drawn at about 0.5× (transform scale) in a 464 px column, so its ✕ is **15 px** and most buttons 22 px. At 1920 the tool is 0.6× in a 560 px column. (CONTEXT 23, hlfix.)
- The docked column sits between the slide and the guide (not at the screen edge) when the guide is open, and the top bar (☰ Contents, 🖨 Print) is hidden while zoomed.
- The shared frame (`AwsajTools.frame`): picture, then the readout, then a row of buttons, then "Change numbers" (closed). In a short docked window **the buttons fall below the fold** in 16 tools (all of them in 12), 21 tools need a vertical scroll (Tim's decimal-grid complaint), and the main mode switch often lives in "Change numbers".
- Readouts are "?" (tap to show) by default: good for teaching, but the set-up values are invisible until tapped.
- 11 keys open **pieces on the slide** (counters, ten frame, rods, cubes, flats, place value pieces, grid paper, area tiles): no window, no ✕, no 💬; only 🗑 removes them, and 🗑 also clears the ink.
- No tool remembers its last settings when reopened (only window zoom is kept per window id); none infers its mode from the problem beyond the cfg the lesson passes.
- Sizes are inconsistent: most tools 22 px buttons, sorter / data table / tally 36-43 px, timer its own ✕ 38 px.
- Load time per tool (call → drawn) 0.9-2.1 s in this headless run (partwhole 2.1 s, factorpairs 1.7 s, angle 1.6 s).

## Built tools (71 keys)

| Thumbnail | Key · name | Grades | Opens as | Window at 1366 (docked) | ✕ px | Buttons (below fold) | Quirks noticed |
|---|---|---|---|---|---|---|---|
| <img src="inventory/thumbs/counters.jpg" width="180" alt="counters"> | `counters` Two-color counters | PK-3 | 7 piece(s) on the slide | — | — | — | Opens as PIECES on the slide (no window, no ✕, no 💬); removed only by 🗑, which also clears the ink. |
| <img src="inventory/thumbs/objects.jpg" width="180" alt="objects"> | `objects` Picture counters | PK-1 | window | 464×324 · scroll | 15 | 26 (6) | 26 buttons (6 below the fold); smallest 17 px. |
| <img src="inventory/thumbs/fingers.jpg" width="180" alt="fingers"> | `fingers` Fingers | PK-1 | window | 464×348 · scroll | 16 | 7 (0) |  |
| <img src="inventory/thumbs/dice.jpg" width="180" alt="dice"> | `dice` Dice | PK-2 | window | 464×254 | 16 | 4 (0) | Total hidden ("?") until tapped (by design). |
| <img src="inventory/thumbs/dotcards.jpg" width="180" alt="dotcards"> | `dotcards` Dot cards | PK-1 | window | 464×467 | 22 | 15 (0) |  |
| <img src="inventory/thumbs/dots.jpg" width="180" alt="dots"> | `dots` Dot paper / dot cards (variant of dotcards) | PK-5 | window | 464×467 | 22 | 15 (0) |  |
| <img src="inventory/thumbs/tenframe.jpg" width="180" alt="tenframe"> | `tenframe` Ten frame | PK-2 | 1 piece(s) on the slide | — | — | — | Pieces on the slide (no window); tap a box to add a counter; same removal problem as counters. |
| <img src="inventory/thumbs/rekenrek.jpg" width="180" alt="rekenrek"> | `rekenrek` Rekenrek (bead string) | K-2 | window | 464×207 | 15 | 2 (0) |  |
| <img src="inventory/thumbs/numbertrack.jpg" width="180" alt="numbertrack"> | `numbertrack` Number track | PK-1 | window | 464×172 | 15 | 3 (0) |  |
| <img src="inventory/thumbs/numcards.jpg" width="180" alt="numcards"> | `numcards` Number cards | PK-2 | window | 464×161 | 15 | 4 (0) |  |
| <img src="inventory/thumbs/hundred.jpg" width="180" alt="hundred"> | `hundred` 100 square / 120 chart | K-4 | window | 464×148 | 20 | 8 (0) | Smallest control 14 px; no "Change numbers". |
| <img src="inventory/thumbs/compare.jpg" width="180" alt="compare"> | `compare` Compare (<, >, =) | K-2 | window | 464×346 | 16 | 2 (0) |  |
| <img src="inventory/thumbs/bundles.jpg" width="180" alt="bundles"> | `bundles` Tens and ones bundles | K-2 | window | 464×242 | 15 | 11 (0) | Hundreds bucket works ("Make a hundred"); 11 buttons in rows; readouts are "?" until tapped; at 10+ tens the window needs scrolling (fits badly when docked). |
| <img src="inventory/thumbs/rod.jpg" width="180" alt="rod"> | `rod` Ten rods (base-10) | K-3 | 4 piece(s) on the slide | — | — | — | Pieces, no window. |
| <img src="inventory/thumbs/cube.jpg" width="180" alt="cube"> | `cube` Unit cubes / cube towers | PK-2 | 10 piece(s) on the slide | — | — | — | Pieces, no window. |
| <img src="inventory/thumbs/cubes.jpg" width="180" alt="cubes"> | `cubes` Cube towers (variant of cube) | PK-2 | 8 piece(s) on the slide | — | — | — | Pieces, no window. |
| <img src="inventory/thumbs/flat.jpg" width="180" alt="flat"> | `flat` Hundred flat (base-10) | 2-3 | 1 piece(s) on the slide | — | — | — | One piece per tap, no window. |
| <img src="inventory/thumbs/pv100.jpg" width="180" alt="pv100"> | `pv100` Place value counter 100 | 2-4 | 1 piece(s) on the slide | — | — | — | One piece per tap, no window. |
| <img src="inventory/thumbs/pv10.jpg" width="180" alt="pv10"> | `pv10` Place value counter 10 | 1-4 | 1 piece(s) on the slide | — | — | — | One piece per tap, no window. |
| <img src="inventory/thumbs/pv1.jpg" width="180" alt="pv1"> | `pv1` Place value counter 1 | 1-4 | 1 piece(s) on the slide | — | — | — | One piece per tap, no window. |
| <img src="inventory/thumbs/pvchart.jpg" width="180" alt="pvchart"> | `pvchart` Place value chart (with counters / disks) | 1-5 | window | 464×274 | 15 | 2 (0) | Window version hides all digits (25 "?" readouts) until tapped; the example 3,045.27 is not shown as text at first; the slide-piece version (no cfg) sits on the slide with no window. |
| <img src="inventory/thumbs/partwhole.jpg" width="180" alt="partwhole"> | `partwhole` Part-whole model (number bond) | K-3 | window | 464×346 | 18 | 1 (0) |  |
| <img src="inventory/thumbs/factfamily.jpg" width="180" alt="factfamily"> | `factfamily` Fact family (variant of partwhole) | 1-3 | window | 464×383 · scroll | 18 | 2 (2) | Needs vertical scroll; 2 buttons below the fold. |
| <img src="inventory/thumbs/numberline.jpg" width="180" alt="numberline"> | `numberline` Number line (open, fractions, decimals, jumps) | K-5 | window | 464×127 | 14 | 2 (0) | Fixed-width SVG: ⇲ scales the whole window, it cannot widen the line (0-1,000 cramped) (hlfix); jumps appear one by one, "Show all"; the 4 in the example is not shown as text (jump labels hidden until stepped). |
| <img src="inventory/thumbs/barmodel.jpg" width="180" alt="barmodel"> | `barmodel` Bar model (tape diagram) | 1-5 | window | 464×213 | 15 | 1 (0) |  |
| <img src="inventory/thumbs/bar.jpg" width="180" alt="bar"> | `bar` Bar model (from parts) (variant of barmodel) | 1-5 | window | 464×197 | 15 | 1 (0) |  |
| <img src="inventory/thumbs/column.jpg" width="180" alt="column"> | `column` Column method (+, −, ×, ÷) | 2-5 | window | 464×282 | 15 | 5 (0) | Step-by-step / manual modes; no "Change numbers" frame (own layout). |
| <img src="inventory/thumbs/balance.jpg" width="180" alt="balance"> | `balance` Balance (objects) (variant of scale) | PK-2 | window | 464×325 · scroll | 15 | 10 (2) | 10 buttons, 2 below the fold. |
| <img src="inventory/thumbs/multchart.jpg" width="180" alt="multchart"> | `multchart` Multiplication chart | 2-5 | window | 464×284 | 19 | 0 (0) | No buttons; read down the columns (Tim rule). |
| <img src="inventory/thumbs/array.jpg" width="180" alt="array"> | `array` Array | 2-4 | window | 464×319 | 15 | 2 (0) |  |
| <img src="inventory/thumbs/equalgroups.jpg" width="180" alt="equalgroups"> | `equalgroups` Equal groups | 1-4 | window | 464×192 | 15 | 5 (0) |  |
| <img src="inventory/thumbs/factorpairs.jpg" width="180" alt="factorpairs"> | `factorpairs` Factor pairs | 4-5 | window | 464×180 | 15 | 2 (0) |  |
| <img src="inventory/thumbs/sorter.jpg" width="180" alt="sorter"> | `sorter` Sorter | K-5 | window | 465×395 | 27 | 7 (0) | Bigger controls (40 px) than the other tools: inconsistent sizing. |
| <img src="inventory/thumbs/fractionbar.jpg" width="180" alt="fractionbar"> | `fractionbar` Fraction bars | 1-5 | window | 464×185 | 15 | 3 (0) |  |
| <img src="inventory/thumbs/fractioncircles.jpg" width="180" alt="fractioncircles"> | `fractioncircles` Fraction circles (variant of mixedfrac) | 2-5 | window | 464×278 | 15 | 5 (0) | The example 8 is not shown as text (readout hidden). |
| <img src="inventory/thumbs/mixedfrac.jpg" width="180" alt="mixedfrac"> | `mixedfrac` Mixed numbers | 3-5 | window | 464×278 | 15 | 5 (0) |  |
| <img src="inventory/thumbs/fractionlines.jpg" width="180" alt="fractionlines"> | `fractionlines` Compare fraction lines | 3-5 | window | 464×319 | 15 | 5 (0) |  |
| <img src="inventory/thumbs/decimalgrid.jpg" width="180" alt="decimalgrid"> | `decimalgrid` Decimal grid | 3-5 | window | 464×325 · scroll | 15 | 6 (6) | Tim's example: Tenths / Hundredths switch is a button BELOW the grid (6 of 6 buttons below the fold when docked at 1366); switching grids CLEARS the shading (3 tenths cannot become 30 hundredths on the same grid); does not remember the last grid; mode comes only from cfg.grid (lessons must set grid: 10). |
| <img src="inventory/thumbs/patternblocks.jpg" width="180" alt="patternblocks"> | `patternblocks` Pattern blocks | PK-3 | window | 464×325 · scroll | 15 | 7 (7) | All 7 buttons below the fold when docked. |
| <img src="inventory/thumbs/tangram.jpg" width="180" alt="tangram"> | `tangram` Tangram (variant of patternblocks) | K-3 | window | 464×325 · scroll | 15 | 7 (7) | All 7 buttons below the fold when docked. |
| <img src="inventory/thumbs/ruler.jpg" width="180" alt="ruler"> | `ruler` Ruler | 1-4 | window | 464×278 | 15 | 3 (0) |  |
| <img src="inventory/thumbs/unitmeasure.jpg" width="180" alt="unitmeasure"> | `unitmeasure` Measure with units | PK-1 | window | 464×253 | 15 | 5 (0) |  |
| <img src="inventory/thumbs/scale.jpg" width="180" alt="scale"> | `scale` Weighing scale | PK-5 | window | 464×325 · scroll | 15 | 1 (1) | The example value 750 is not shown as text; its only button is below the fold. |
| <img src="inventory/thumbs/jug.jpg" width="180" alt="jug"> | `jug` Measuring jug | PK-5 | window | 464×325 · scroll | 15 | 4 (4) | All 4 buttons below the fold when docked. |
| <img src="inventory/thumbs/convert.jpg" width="180" alt="convert"> | `convert` Convert units | 4-5 | window | 464×274 | 15 | 2 (0) |  |
| <img src="inventory/thumbs/clock.jpg" width="180" alt="clock"> | `clock` Clock | 1-3 | window | 464×325 · scroll | 15 | 5 (5) | All 5 controls below the fold when docked; dragging hands on touch to be checked (j06). |
| <img src="inventory/thumbs/calendar.jpg" width="180" alt="calendar"> | `calendar` Calendar | K-3 | window | 464×446 · scroll | 21 | 5 (0) | Needs vertical scroll. |
| <img src="inventory/thumbs/timer.jpg" width="180" alt="timer"> | `timer` Timer | PK-5 | window | 374×234 | 38 | 5 (0) | Only tool with a 38 px ✕ (its own placement at the top right). |
| <img src="inventory/thumbs/coins.jpg" width="180" alt="coins"> | `coins` Money (QR notes, dh coins) | K-4 | window | 464×322 | 15 | 13 (0) | The example total 65 dh is hidden ("?") until tapped; 13 buttons. |
| <img src="inventory/thumbs/money.jpg" width="180" alt="money"> | `money` Money (variant of coins) | K-4 | window | 464×322 | 15 | 13 (0) |  |
| <img src="inventory/thumbs/volume.jpg" width="180" alt="volume"> | `volume` Volume explorer | 4-5 | window | 464×324 · scroll | 15 | 12 (12) | 12 of 12 buttons below the fold when docked at 1366; 90° turns only, no perspective. |
| <img src="inventory/thumbs/areatiles.jpg" width="180" alt="areatiles"> | `areatiles` Area tiles | 2-4 | 1 piece(s) on the slide | — | — | — | Slide piece (grid), no window. |
| <img src="inventory/thumbs/shapes2d.jpg" width="180" alt="shapes2d"> | `shapes2d` 2D shapes | PK-5 | window | 464×324 · scroll | 15 | 8 (0) | Own layout, needs vertical scroll docked. |
| <img src="inventory/thumbs/shapes3d.jpg" width="180" alt="shapes3d"> | `shapes3d` 3D shapes | PK-5 | window | 464×307 | 15 | 12 (0) |  |
| <img src="inventory/thumbs/angle.jpg" width="180" alt="angle"> | `angle` Angle maker | 3-5 | window | 464×325 · scroll | 15 | 11 (4) | 4 of 11 buttons below the fold. |
| <img src="inventory/thumbs/protractor.jpg" width="180" alt="protractor"> | `protractor` Protractor (variant of angle) | 4-5 | window | 464×325 · scroll | 15 | 11 (4) | 4 of 11 buttons below the fold. |
| <img src="inventory/thumbs/grid.jpg" width="180" alt="grid"> | `grid` Grid paper | 1-5 | 1 piece(s) on the slide | — | — | — | Grid paper as a slide piece (with cols/rows) or the whole-slide background toggle (no cfg): two different behaviours under one name. |
| <img src="inventory/thumbs/position.jpg" width="180" alt="position"> | `position` Position | PK-K | window | 464×325 · scroll | 15 | 7 (7) | All 7 buttons below the fold. |
| <img src="inventory/thumbs/turns.jpg" width="180" alt="turns"> | `turns` Turns and directions | K-4 | window | 464×325 · scroll | 15 | 12 (12) | 12 of 12 buttons below the fold when docked. |
| <img src="inventory/thumbs/gridmap.jpg" width="180" alt="gridmap"> | `gridmap` Grid map moves | K-5 | window | 464×325 · scroll | 15 | 8 (8) | All 8 buttons below the fold. |
| <img src="inventory/thumbs/coordgrid.jpg" width="180" alt="coordgrid"> | `coordgrid` Coordinate grid (variant of gridmap) | 4-5 | window | 464×325 · scroll | 15 | 3 (3) | All 3 buttons below the fold. |
| <img src="inventory/thumbs/tally.jpg" width="180" alt="tally"> | `tally` Tally chart | K-3 | window | 465×405 | 24 | 9 (0) | Bigger controls (36 px). |
| <img src="inventory/thumbs/pictogram.jpg" width="180" alt="pictogram"> | `pictogram` Picture graph (variant of barchart) | 1-3 | window | 464×232 | 15 | 4 (0) |  |
| <img src="inventory/thumbs/picturegraph.jpg" width="180" alt="picturegraph"> | `picturegraph` Picture graph (variant of barchart) | 1-3 | window | 464×232 | 15 | 4 (0) |  |
| <img src="inventory/thumbs/barchart.jpg" width="180" alt="barchart"> | `barchart` Bar graph | 1-5 | window | 464×325 · scroll | 15 | 4 (0) | Needs vertical scroll docked. |
| <img src="inventory/thumbs/bargraph.jpg" width="180" alt="bargraph"> | `bargraph` Bar graph (variant of barchart) | 1-5 | window | 464×325 · scroll | 15 | 4 (0) | Needs vertical scroll docked. |
| <img src="inventory/thumbs/lineplot.jpg" width="180" alt="lineplot"> | `lineplot` Line plot | 2-5 | window | 464×298 | 15 | 3 (0) |  |
| <img src="inventory/thumbs/datatable.jpg" width="180" alt="datatable"> | `datatable` Table | 1-5 | window | 464×393 | 29 | 3 (0) | Bigger controls (43 px), not the shared frame. |
| <img src="inventory/thumbs/patternmaker.jpg" width="180" alt="patternmaker"> | `patternmaker` Pattern maker | PK-2 | window | 464×285 | 15 | 10 (0) |  |
| <img src="inventory/thumbs/ruletable.jpg" width="180" alt="ruletable"> | `ruletable` Rule table | 2-5 | window | 464×233 | 15 | 4 (0) |  |
| <img src="inventory/thumbs/functionmachine.jpg" width="180" alt="functionmachine"> | `functionmachine` Function machine | 2-5 | window | 464×187 | 15 | 1 (0) |  |

## Planned tools (31, from tools_catalog.py PLANNED, by priority)

| Priority | Key · name | Grades | Est. problems | Purpose | Use today instead |
|---|---|---|---|---|---|
| 1 | `base10` Base-ten blocks mat (regroup) | K-4 | 1200 | Flats, rods and cubes on a place value mat; regroup 10 cubes into a rod (or break a rod) as you add or subtract. | rod, cube, flat, bundles, pvchart, column |
| 2 | `areamodel` Area model (grid method) | 3-5 | 1100 | Split a rectangle by place value to multiply (partial products), divide (missing side) or multiply fractions. | array (split), grid, areatiles, column |
| 3 | `fractionstrips` Fraction wall / strips | 1-5 | 1100 | A fraction wall: 1 whole over halves, thirds ... twelfths, to compare and find equal fractions. | fractionbar, fractionlines |
| 4 | `barbuilder` Bar model builder (students draw it) | 1-5 | 800 | Read a word problem, then build its bar model: drag bars, split them, label parts and the "?". | barmodel, bar |
| 5 | `paperfold` Paper folding (strips and squares) | 1-5 | 700 | Fold a paper strip (or square) into equal parts on screen, unfold, shade: the virtual twin of the paper-strip activity. | fractionbar, numberline (den), grid |
| 6 | `doublenumberline` Double number line | 2-5 | 650 | Two aligned number lines (e.g. wholes and quarters, m and cm, packs and items) to see a multiplicative relation. | numberline, fractionlines, convert |
| 7 | `arrowcards` Place value arrow cards | K-4 | 550 | Stack and pull apart arrow cards (300 + 40 + 7 = 347) to see the value of each digit. | pvchart, partwhole |
| 8 | `zoomline` Zoom number line (decimals, rounding) | 3-5 | 550 | A number line you zoom into: 3 to 4 opens into tenths, 3.4 to 3.5 into hundredths; rounding to the nearest. | numberline (decimals), decimalgrid |
| 9 | `pvslide` Place value slider (× and ÷ by 10, 100, 1,000) | 3-5 | 500 | Digits slide left or right across a place value chart when you multiply or divide by 10, 100 or 1,000. | pvchart |
| 10 | `partmat` Part-whole mat with counters | PK-2 | 500 | A part-whole mat: counters start in the whole and are dragged out into the two parts and back again. | partwhole, counters, tenframe |
| 11 | `geoboard` Geoboard | K-5 | 450 | Stretch bands on a peg grid to make shapes; count sides, vertices, area and perimeter. | shapes2d, grid, dots |
| 12 | `partition` Partition shapes (equal parts) | K-3 | 450 | Cut a shape into equal parts (or see why parts are not equal) and name the parts. | fractionbar, shapes2d, patternblocks |
| 13 | `equationbalance` Number balance (equations) | K-5 | 400 | A balance with numbers (or cubes) on each side: = means "the same as"; find the missing number. | balance, scale, partwhole |
| 14 | `timeline` Time number line (elapsed time) | 1-4 | 400 | Hops along a time number line from a start time to an end time to find the time between. | clock (to), numberline |
| 15 | `countmat` Counting mat (one-to-one + how many) | PK-K | 400 | Tap each object once to count it: it lights up, a number word is spoken and shown, and it cannot be counted twice. | objects, counters, numbertrack |
| 16 | `storymat` Number story mat | PK-1 | 350 | A scene (pond, bus, tree, beach) where objects join, leave or are compared; the teacher acts out the story and the number sentence builds below. | objects, partwhole, balance |
| 17 | `perimeter` Area and perimeter explorer (rectilinear shapes) | 2-5 | 320 | Rectilinear shapes on squares: count area inside and perimeter around, split into rectangles, missing sides. | areatiles, grid |
| 18 | `fractionofset` Fraction of an amount | 2-5 | 320 | Share counters into equal groups to find a fraction of a number (3/4 of 12), with the bar model under it. | equalgroups, barmodel (share), counters |
| 19 | `thousandgrid` Thousandths grid (decimal 1,000) | 4-5 | 260 | A whole split into 1,000: tenths columns, hundredths squares, thousandths slivers, to read and compare decimals. | decimalgrid, pvchart |
| 20 | `ratiotable` Ratio table | 4-5 | 250 | A two-row table you grow by × and + (1 pack = 6, 2 packs = 12, 10 packs = 60), with the moves shown. | convert, ruletable, datatable |
| 21 | `flashdots` Subitising flash (quick looks) | PK-1 | 250 | Flash a dot pattern, a ten frame, fingers or a domino for 1-3 seconds, then hide it: "How many did you see? How did you see it?" | dotcards, dice, tenframe, fingers |
| 22 | `countingstick` Counting stick | K-4 | 220 | A stick of 10 sections for counting in steps; hide, jump to the middle, and derive facts (5 × 7 from 10 × 7). | numberline, multchart, hundred |
| 23 | `matchline` Match and compare (one-to-one lines) | PK-K | 200 | Two rows of objects; drag lines (or tap pairs) to match one to one and see which group has more, fewer or the same. | compare, cubes, unitmeasure |
| 24 | `venn` Venn and Carroll diagrams | 1-5 | 150 | Sort numbers or shapes into overlapping circles (Venn) or a 2 × 2 grid (Carroll) by two rules. | sorter |
| 25 | `numeralwrite` Write the number (formation) | PK-K | 150 | Animated stroke order for 0-20 with a start dot and arrows; students trace with finger or pen, then write it free. | numcards, tenframe |
| 26 | `nets` Nets (fold and unfold) | 1-5 | 130 | Fold a net into a 3D shape and unfold it again; test which nets make a cube. | shapes3d (show net) |
| 27 | `expression` Order of operations stepper | 4-5 | 110 | Step through an expression with parentheses one operation at a time, underlining what is done next. | barmodel, array |
| 28 | `symmetry` Mirror and symmetry | 1-5 | 90 | Draw or complete a shape across a mirror line; find lines of symmetry by folding. | shapes2d (show symmetry) |
| 29 | `linegraph` Line graph | 4-5 | 60 | Plot points of change over time and join them; read between points. | barchart, coordgrid |
| 30 | `thermometer` Thermometer | 1-5 | 50 | A vertical number line thermometer (°C) with intervals, negatives, and temperature change. | numberline, scale (dial) |
| 31 | `percentgrid` Percent grid | 5 | 50 | A 100 grid read as percent, fraction and decimal at once. | decimalgrid |

PLAN.md stage 1b writes teaching specs for these (base10, areamodel, fractionstrips, barbuilder, countmat, storymat first); stage 5 rebuilds 3 model tools on the new framework.
