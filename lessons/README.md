# Customized lessons

Simplified White Rose lessons for SPED / ELL students: an HTML slide deck and an A4 student sheet per lesson,
played on the site with one shared player.

| Path | What it is |
|---|---|
| `player/` | The shared player: `player.js`, `player.css`, fonts (Andika, Lexend) and pdf.js. Every lesson uses it. |
| `<grade>-<title>/` | One lesson: `index.html` (slides + settings), `img/` (its pictures), `sheet.pdf` (the student sheet). |
| `index.json` | The list of finished lessons. The site reads it (through `_kit/patch_site_lessons.py`) to show ▶ READY and the paperclip links. |
| `_kit/` | The build kit: `lessons.py` (all lesson content as data, including Guide D notes for each problem), `render_site.py`, the sheet renderer, drawings, WRM picture crops. |

## Player
Slides: arrow keys, pen (P), highlighter (H), eraser (E), pencil size (thin, medium, thick; [ and ] keys, remembered in that browser), undo, the 🧰 Tools menu (this lesson's tools first, then the whole library), 👁 Answer, 📝 teacher notes (N).
Opening a lesson (Tim, 24 Nov): every ▶ READY badge and ▶ chip on the site opens a popup with 3 big choices: Presentation (the slides), Student sheet (PDF), Extra Practice (PDF, when the lesson has one), plus a small link to write on the sheet in the player. A tap outside or Esc closes it. In a paperclip, the ▶ READY box with the same buttons comes first, above the other resources (support lessons too). Built by `_kit/patch_site_lessons.py`.
Top bar (`player/nav.js` + `nav.css`, loaded after player.js; `_kit/render_site.py` adds both tags, `_kit/patch_player_nav.py` adds them to lessons already rendered): ☰ Contents (C) on the left, 🖨 Print (Shift+P; P alone is the pen) on the right, and where you are (part, problem, slide or page).
- ☰ Contents: Warm-up, Check, Learn, I Do, We Do, You Do, Exit ticket, Extra Practice, each with its problems. A switch picks Slides (go to the slide and pick the problem) or Student sheet (scroll to that problem on the sheet; Extra Practice opens its PDF).
- 🖨 Print: Student sheet and Extra Practice (the PDFs, printed through a hidden frame, or Open ↗), the sheet with my writing (sheet view), and Teacher wording for the Lesson, Extra Practice or Both, built from the lesson's Guide D notes in one of two layouts (remembered): Cards (2 per row, A4 portrait) or Table (a row per problem: Problem, Do, Say, Watch for, ELL / Tier 2; A4 landscape). Page numbers in the footer; Extra Practice starts a new page.
- Guide panel notes for each problem read as a teacher script (Tim's Option B): the student line first, the Do steps numbered, the Say line biggest, "Students say", then chips (Watch for, ELL, Tier 2, The Essential Point) that open on a tap; ▾ Expand all opens every chip (remembered in that browser).
Arrow keys: all four arrows move through the problems in the same order as the student sheet (→ ↓ next, ← ↑ back), with any tool on, pen included, in the slides, the sheet view and the You Do pop-up alike. On a slide with no problems they move to the next or last slide; on an answer slide, moving onto a problem shows its answer. Space, Page Up and Page Down move a whole slide or page. The slides list problems in the sheet's order (warm-up row by row, ★ then ★★; check A, B, C; You Do 1 to 8; exit 1, 2).
Picking a problem: on slides with several problems, click one (or press an arrow or ▲ ▼, so the teacher never has to leave the pen to move on) and it gets a glowing yellow edge with an almost clear fill (never blue), with its Guide D note and the matching teacher wording glowing the same way. ⛶ full screen (F) is at the far left of the toolbar.
You Do pop-up: on the You Do slide, click a problem (or pick it and press ⤢ or Enter) to show it big for the whole class. The pen draws on it (each problem keeps its own marks). ◀ Back and Next ▶ on the pop-up, the toolbar ◀ ▶ and the arrow keys cycle through the You Do problems without closing it (after the last comes the first). ✕ Close or Esc closes it.
On answer slides (warm-up, check and You Do answers) each answer appears one at a time: press → or ▶, or click a question to show just its answer. Going back shows them all.
Tools: drag the blue dot on a piece (or the corner of a tool panel) to make it bigger or smaller; panels also have A− / A+. The 100 square has colors: pick one, then click or drag over squares (click again to clear, ⌫ erases).
Two tools at once (Tim, 24 Nov): several tools can be open together (e.g. the column method with the 100 square or the multiplication chart), docked side by side at the edge so the writing area stays clear, or floating. Zoom to the problem (Tim): when a tool opens over the presentation or the student page, the view zooms in on just the current problem so the problem, the tool or tools, and the teacher wording for that problem fit together (teacher wording as a strip on the top or bottom, the tool beside the problem or as a popup over it, chosen to fit the screen); clicking outside the tools or closing the last tool with ✕ zooms back out. The pen keeps working on the zoomed problem. A switch in settings turns zoom off (remembered in that browser). ➕ Extra (X): Extra Practice slides, or the Extra Practice sheet in the sheet view.
📄 Sheet (S): the student sheet page by page, to write on with the same pens; printing a marked copy is in the top bar's 🖨 Print menu.
📘 Guide (G): a sidebar with Guide D notes for this problem, this part of the lesson, or the whole guide.
💬 Feedback (K): a note on the exact slide or sheet page, sent to the tracker (see `_kit/TRACKER_FEEDBACK.md`).
Player rules (Tim, 25 to 27 Nov; built on pl1):
- Tool windows: drag the title bar (or the frame) to MOVE; the size never changes while dragging. Resize only with the
  round blue ⇲ handle at the bottom-right corner (or A− / A+). A window is always kept on screen, below the top bar and
  above the toolbar, so its ✕ and the other buttons can always be reached; its body scrolls if it is bigger than the
  screen. Dragging a docked (side by side) tool floats it. Each tool window has 💬: feedback about that tool, with the
  lesson, slide, problem (data-q id and label, e.g. "You Do 3") and the tool's key and loaded values filled in.
- One teacher guide only. It sits at the side, the top or the bottom (◧ ⬒ ⬓ on the guide's title bar, or ⚙ Settings;
  remembered). The slide or sheet shrinks so the guide never covers it. Zoom to the problem uses the same guide
  (it opens it if it was closed, and closes it again on zoom out); there is no second notes strip.
- The whole current problem is always visible: a slide, or a problem box on it, whose content runs past its edge is
  scaled down to fit (player.js fitSlide).
- Visual / concrete support card (lessons._gd(support=...), `<details class="gsupport">`): a green card at the end of
  the problem's note, closed until tapped; its tools open pre-loaded like the others. Printed teacher wording shows it
  (Cards: a green box in the card; Table: a row under the problem).
- Warm-up: L['warm4_guides'] = 4 _gd(...) (or a warm4 box's own 'guide') gives each box its own note and tools
  (guide panel and data-q warm-0..3 on the sheet); boxes without one use L['warm_guide'].
- Feedback (slide 💬 and tool 💬): "Feedback on: <problem>" with its words, a tick to confirm it is about that problem,
  quick tags (Too hard, Too easy, Mistake / error, Tool problem, Wording, Other) and a note. See TRACKER_FEEDBACK.md.
- Print (🖨 in the top bar, or lessons/<slug>/#print, or 🖨 Print… in the site's READY popup): tick Warm-up /
  prerequisites, Lesson (student sheet), Extra Practice, Teacher wording (Lesson / Extra Practice; Cards or Table);
  presets Lesson only and Everything; "Open in new tab" builds ONE document (from sheet.html / extra.html, or the
  PDF pages as pictures) to print or save as PDF. Original sheet page numbers are kept.
- Pen (Promethean board): Pointer Events with coalesced points, no page scroll or zoom while a pen tool is on, palm
  rejection (one drawing pointer; a stylus beats a finger; a big contact or a finger just after the stylus is
  ignored; two fingers scroll the student sheet), canvases drawn at the screen's real resolution and redrawn from the
  strokes on resize. On a touch screen a big pen palette (60 px buttons: pointer, pen, highlighter, eraser, 4 colors,
  size, undo, clear, ⇆ side) stays at the edge; with a mouse it shows while a pen tool is on. Default pen 8 px.
- Tests: lessons/_kit/handoff/team/tests/pl1_player_test.js, pl1_pen_test.js, tools_preload_test.js (serve the repo
  root with python3 -m http.server).
Marks and pieces are saved in that browser only. Link to a slide with `#slide=8`, to the sheet with `#sheet`.

## Tool setup keys
A guide note's `<div class="gtools" data-tools='[{"k": "pvchart", "digits": "3,748,215"}, ...]'>` gives each problem its tool buttons.
Each button opens the tool `k` already set up with that problem's values (`window.AwsajPlayer.TOOLS[k][1](cfg)`); from the 🧰 Tools menu
(no cfg) every tool opens with its own defaults. Any number may be `"?"`: drawn as a "?" box the teacher taps to show (the value comes
from `answers[i]`, then `answer`, then is worked out). `label` (any panel tool) replaces the panel title. Fractions are written "3/4" or
"1 1/4" in a cfg and always drawn stacked. A fully shaded whole in a fraction tool gets a blue ring and a "1 whole" tag.
Test: `node lessons/_kit/handoff/team/tests/tools_preload_test.js` (with `python3 -m http.server 8765` running at the repo root).

- `angle`: deg (the angle), split (a ray at this many degrees, for 2 parts), hideDeg (degrees as "?"), protractor (show the protractor).
- `areatiles`: cols, rows (a grid of square tiles to shade; same as `grid`).
- `array`: rows, cols (dots, either may be "?" with total), split (a dashed line after this column, two colors), showTotal (false hides rows × cols = total), total.
- `balance`: left, right (lists of things on each pan: cube, apple, teddy, ball, cup, star, car, book, fish, leaf); the scale in balance mode.
- `bar`: parts ([41, 19]); a part-whole bar model whose whole is the parts' total (or whole, if given).
- `barchart` / `bargraph` / `picturegraph`: cats, vals (or vals2 / series for double bars), step, max, axis (y-axis words), xlabel, title, mode ("picture"), key (each picture is worth), unit.
- `barmodel`: mode ("partwhole" whole, parts; "compare" bars [{label, value}] or a, b, and diff; "equal" / "share" / "group" total, groups, each), unit, labels (under the parts), answer / answers.
- `bundles`: tens, ones (bundles of 10 sticks and single sticks; tap a bundle to break it).
- `calendar`: month, start (weekday of the 1st), days, highlight (dates), mode ("year": the months of the year).
- `clock`: time ("3:45", "1:07 p.m."), to (an end time: two clocks and the time between), digital (true always, false off, else tap to show), hands (false: hands hidden until tapped).
- `coins` / `money`: coins (dh: 50, 25, 10, 5, 1), bills / notes (QR: 1, 5, 10, 50, 100, 200, 500), price ("45 dh", "QR 4.50"), grade (dirhams up to Grade 2; Grade 3 "QR 4 and 50 dh", no decimal point; riyal decimals from Grade 4), total (true shows the total). No coins or notes given: a starter purse. Money is always Qatari (QR and dh); currency is ignored.
- `column`: op ("+", "−", "×", "÷"), a, b (the numbers, decimals allowed), mode ("steps": one step at a time; "manual": the class fills it in), layout.
- `compare`: a, b (the two numbers), towers (false hides the cube towers); tap the box for <, > or =.
- `convert`: pair ("l-ml", "km-m", "ft-in", ...) or from, to, factor (any two units), rows (the amounts in the first unit), value.
- `coordgrid`: xmax, ymax, points ([[x, y, "A"]]), plot (true hides the points: tap to plot them).
- `counters`: n (how many), color ("red" or "yellow"), rows (counters in each row).
- `cube` / `cubes`: towers ([4, 6]: cube towers side by side) or n / count (one tower); no cfg adds one loose cube.
- `datatable`: cols, rows, data (rows of cells, "?" to tap), corner (top-left words), totals / hideTotals, title.
- `decimalgrid`: shaded (yellow, in hundredths or tenths), shaded2 (then blue), grid (100 or 10), show ("hidden": tap to show the reading).
- `dice`: n (how many dice), values (the faces), doubles (true: both the same), value.
- `dotcards`: n (0 to 10 dots), layout ("dice", "domino", "frame", "line", "scatter"), parts ([3, 4]: two colors), flash (seconds).
- `dots`: n gives dot cards (as `dotcards`, with layout); with no n it turns the dot paper background on or off.
- `equalgroups`: groups, each, total (any may be "?"), remainder, item (the things' name), answer.
- `factfamily`: whole, parts ([a, b]); the part-whole model with its 4 facts (facts 8: the 8 facts), each a "?" to tap.
- `factorpairs`: n (every factor pair as a "?" to tap, and its array).
- `fingers`: n (fingers up on two hands), hide.
- `fractionbar`: den (parts in each bar), shaded (parts shaded across the bars; "?" leaves the bars empty and answer is what Show answer shades), bars (how many bars, each one whole), labelParts (each part labeled as a unit fraction).
- `fractioncircles`: den, shaded (circles cut into den parts, shaded parts filled, one reading "Shaded").
- `fractionlines`: dens ([2, 4, 8]: one line for each), to (wholes, 1 to 3), marks (["3/4", {at: "2/3", show: "?"}]), labels (false hides them).
- `functionmachine`: input, rules (["× 6"] or ["+ 2", "× 3"]), output; any may be "?", with answer or answers (more than one right rule).
- `grid`: cols, rows (grid paper on the slide, tap squares to shade), split (the first columns shaded); with no size it turns the grid paper background on or off.
- `gridmap`: cols, rows (or size), items ([[x, y, "tree"]]), start ([x, y]), face, char ("none" for no character), mode ("arrows" or "turns"), route ("6 right"), showRoute, goal, coords (axes), toPlot.
- `hundred`: end (100 or 120), start (0 for a 0 to 99 chart), window ([51, 60]: only those rows), shade, hide (numbers as blanks), multiples (shade the multiples of n).
- `jug`: value, max, step, minor (the scale), unit; scale false with jugs ([1, 0.4]: how full each container is) to compare.
- `lineplot`: from, to, den (marks between whole numbers), data (the values with an X each), title.
- `mixedfrac`: whole, num, den (a mixed number, or num over den as an improper fraction), shape ("circle" or squares), show ("mixed" or "improper": which reading is the "?").
- `multchart`: col (go down this column), row, hit ([row, col]: the product), upTo (chart size).
- `numberline`: from, to, step (a unit fraction step "1/4" draws fraction ticks), den (fraction ticks), decimals (places), labels ("all", "ends", "none" or [values]), marks ([6, {at: 96, show: "?", label, answer}]) or mark, answer / answers (for the "?" marks), jumps ([[from, to, "+10"]], "?" to tap; shown one at a time), open (an open number line).
- `numbertrack`: from, to (from more than to counts back), hide (numbers as blanks), marker (or marks [n]): the marker on that number.
- `numcards`: from, to (up to 21 cards), hide (cards turned over), order ("shuffle").
- `objects`: kind ("apple", "star", ...), n, or items ([{kind, n, color}]); hoops.
- `partwhole`: whole, parts (2 to 4), answer / answers; facts (true: the fact family under it).
- `patternblocks`: set ("tangram"), outline (a shape to fill), pieces (the blocks offered), big.
- `patternmaker`: pattern ("AB", "ABB", "ABC"), items ("shapes", colors, ...), repeats, blanks (what comes next), mistake (the place of a wrong item).
- `position`: obj (the thing to place: "teddy", "ball", "car"), color, hide.
- `protractor`: deg; the angle maker with the protractor on.
- `pvchart`: digits (or n / value: the number, "3,748,215" or "3045.27"), cols (["M", "HTh", "TTh", "Th", "H", "T", "O", "t", "h", "th"]; columns are added so no digit is lost), show ("number": always shown, "hidden": no reading; else tap to show).
- `rekenrek`: beads (20 or 100), show (beads pushed to the left).
- `rod`: n (ten rods side by side); `flat`, `pv100`, `pv10`, `pv1`: one piece, no setup.
- `ruler`: unit ("cm" or "in"), length, start, end (the object's ends), object ("pencil", "ribbon"), mm (millimeter marks).
- `ruletable`: rule ("× 2 + 1", or "?" to find), inputs, outputs (given ones; blank or "?" to find), hideRule.
- `scale`: mode ("balance" with left, right; "dial"), value, max, step (may be "1/4"), minor, unit.
- `shapes2d`: shape or shapes (names, or {name, rotate}), show (["sides", "vertices", "angles", "symmetry"]), rotate, hideNames.
- `shapes3d`: shape or shapes (cube, cuboid, cylinder, cone, sphere, square pyramid, ...), show (["faces2d"] for the flat faces, ["net"]), hideNames.
- `sorter`: items (cards), groups (box names), sort ("ones": ones digit 0, 5, other; "even"), answers (the box for each card); default: numbers by the ones digit.
- `tally`: cats, counts (or n for one count), hide (the count is a "?"), table.
- `tenframe`: count (or n), count2 (a second number in the other color), frames (2: a double ten frame; 3 or more, or count over 20: one frame for each 10), five (a five frame).
- `timer`: no setup.
- `turns`: start ("up"), turn (1 to 4 quarter turns, or "half"), dir ("clockwise" / "counterclockwise"), end (show the end), hide (the turn's name is a "?"), char.
- `unitmeasure`: mode ("length" or "height"), items ([{name, len, color}]), unit ("cubes" or "clips").
- `volume`: l, w, h (a cuboid of cubes), unit, layers (build it layer by layer), capacity ({ml: 600}).

## Teacher notes and tools (every problem)
Teacher's rules: "for each problem ... have suggested tools that should be used like multiplication table, number lines,
counters, 10 and 1 bundles etc. And then have them available digitally as well. This would go into the teacher notes",
"the teacher notes need to introduce each problem and take the problems step by step, using consistent accurate math language
YET for ELL SPED students so not too much language, just what is needed", "brainstorm all the types of visual supports that
could be needed, interactive clocks etc. ... They don't just need to be what we have now", number bars "showing subtraction,
division, multiplication, addition", and "you pull it up and it automatically has the problem in it, you don't need to set the
interactive tool because it already has it".
- Every problem's Guide D note starts with **Introduce** (one short sentence), **How to do it** (2 to 5 numbered steps, one
  action each, about 12 words or fewer) and a **Tools** row. Steps use only the lesson's own words (vocab chips, rule, "Say it"
  stem) and the fixed math words below, the same term every time.
- **Tools** buttons open each tool already set up with the problem's own numbers (`_gd(tools=[{"k": key, ...}])`; the fields
  for each tool are in `_kit/TOOLS_SPEC.md`). The teacher sets nothing; a tool's own controls are there only for free use.
  1 to 3 tools per problem, the one that models the lesson's method first. A key that is not built yet shows as "Coming soon".
- **Best tools** (Tim, 27 Nov): `_gd(best=[...])` (or `lessons.set_best(L, ...)`) ranks each problem's 2-3 best tools
  (planned tools allowed); they show first in the guide as "★ Best tools". The Visual / concrete support card gets a
  matching tool for each way: `support=dict(concrete_tool=..., visual_tool=...)` (or `lessons.set_support_tools`).
  Keys are checked against `_kit/tools_catalog.py` (all built and planned tools; `_kit/handoff/team/TOOLS_CATALOG.md`).
  Brief and rules: `_kit/handoff/team/BESTTOOLS.md`; coverage and build priority: `_kit/best_tools_report.py`.
- New tools live in `player/tools.js` and `player/tools.css`; the existing ones in `player/player.js`. Build order: most lessons
  served first (the catalogue with counts is in `_kit/TOOLS_CATALOGUE.md`).

### Teacher wording layout (Tim, 24 Nov)
Tim: "using background shading and color headings to differentiate parts of teacher wording as it's difficult to read all unbroken" and "Have it begin with student facing wording ('In this lesson we will') but teacher facing notes underneath student wording for lessons, explanations, problems etc."
- Split the teacher wording into parts (lesson intro, each explanation, each problem, exit). Each part has a colored heading and its own background shading, so no long unbroken block.
- Each part opens with the student-facing words the teacher says aloud (for the lesson: "In this lesson we will ..."), set apart, then the teacher-facing notes underneath (steps, point, watch, ELL, tier 2, tools).
- Same order and colors in every lesson and grade, on the slides' teacher panel and the guide.
- Not built yet (24 Nov): player.js guide panel and render_html.py teacher notes need the layout; the 7 samples still show the old unbroken notes.

### Fixed tool list (use these names and keys only)
- Number and counting: `counters` Two-color counters, `objects` Picture counters, `dotcards` Dot and dice cards, `fingers` Finger patterns, `dice` Dice and spinner, `tenframe` Ten frame, `rekenrek` Bead string / rekenrek, `numbertrack` Number track, `hundred` 100 square, `countingstick` Counting stick, `numcards` Number cards, `compare` Compare mat (<, >, =).
- Place value: `bundles` 10 and 1 bundles (straws), `rod` Ten rod, `cube` One cube, `flat` Hundred flat, `pv100` Place value counter 100, `pv10` Place value counter 10, `pv1` Place value counter 1, `pvchart` Place value chart, `partwhole` Part-whole model, `arrowcards` Place value arrow cards, `gattegno` Gattegno chart, `pvslider` Place value slider, `roman` Roman numeral builder.
- Addition and subtraction: `barmodel` Bar model (number bars), `numberline` Number line, `columnmethod` Column method mat, `factfamily` Fact family house, `balance` Equals balance.
- Multiplication and division: `multchart` Multiplication chart, `equalgroups` Equal groups (plates and bags), `array` Array builder, `areamodel` Area model (grid method), `factorpairs` Factor pairs (rainbow), `divisionframe` Division frame (short and long), `ratiotable` Ratio table / double number line, `sorter` Venn and Carroll sorter.
- Fractions, decimals and percentages: `fractionbar` Fraction bar, `fractionstrips` Fraction wall / strips, `fractioncircles` Fraction circles, `partition` Partition shapes, `patternblocks` Pattern blocks, `decimalgrid` Decimal grid, `percentgrid` Percent grid.
- Measurement: `ruler` Ruler, `unitmeasure` Non-standard units, `scale` Weighing scale, `jug` Measuring jug, `thermometer` Thermometer, `areatiles` Area and perimeter tiles, `volumecubes` Volume cubes (3D), `convert` Conversion ladder.
- Time: `clock` Interactive clock, `timeline` Time number line, `calendar` Calendar, `timer` Timer.
- Money (Qatari, generic): `coins` Money: dh coin circles and QR notes, amounts only, no real designs.
- Geometry: `shapes2d` 2D shapes, `shapes3d` 3D shapes, `nets` Nets, `geoboard` Geoboard, `grid` Grid paper, `dots` Dot paper, `symmetry` Mirror and symmetry, `angle` Angle maker, `protractor` Protractor.
- Statistics: `tally` Tally chart, `pictogram` Pictogram (picture graph), `barchart` Bar chart (bar graph), `linegraph` Line graph, `lineplot` Line plot (dot plot), `datatable` Data table.
- Position and direction: `position` Position scene, `turns` Turns and directions, `gridmap` Grid map moves, `coordgrid` Coordinate grid.
- Algebra and patterns: `patternmaker` Pattern maker, `functionmachine` Function machine, `ruletable` Rule / input-output table, `expression` Order of operations stepper.

### Fixed math words (every lesson and grade)
One word for one idea, every lesson, every grade. Students are ELL and SPED (Arabic L1), so say the same word every time and teach it with a picture or gesture. US English and generic money (¢ coins, $ or QR notes). A lesson's own vocab chips, rule and "Say it" stem come first; this list fixes everything else.
Format: **word**: short meaning. Avoid: words we do not use for it.

#### Counting (PK4 to G1)
- **count**: say one number for each object. Avoid: "say the numbers" for counting objects.
- **how many**: the last number we say. Avoid: "the amount".
- **count on**: start at a number and keep going. In PK4 to K say "count forwards". Avoid: starting again from 1.
- **count back**: say the numbers going down. In PK4 to K say "count backwards". Avoid: "count down" in steps.
- **1 more / 1 less**: the next number / the number before. Avoid: "plus one", "add one more" in PK4 to K.
- **before / after / between**: the number just under / just over / in the middle. Avoid: "behind", "in front of" for numbers.
- **number track**: boxes with one number in each. **number line**: numbers at points on a line. Avoid: using the two words for one model.
- **hundred square** (1 to 100) and **120 chart** (1 to 120). Avoid: "hundred chart", "number grid".
- **skip count / count in 3s**: count on by the same number each time. Avoid: "jump count".

#### Place value
- **digit**: 0 to 9, one symbol in a number. Avoid: "number" for one digit.
- **ones, tens, hundreds, thousands**: the places. Avoid: "units".
- **place / value**: where a digit is / what it is worth. Avoid: "column" for place (column is for the column method).
- **ten**: 10 ones bundled together (rod, bundle, full ten frame). Avoid: "a stick".
- **partition**: split a number into parts (42 = 40 + 2). Avoid: "break apart" and "decompose" in steps.
- **exchange**: swap 10 ones for 1 ten (or back). Avoid: "carry", "borrow", "regroup" (say "regroup" only when a test item uses it).
- **round to the nearest ten**: the closer ten; halfway (5) rounds up. Avoid: "round off".
- **compare**: greater than (>), less than (<), equal to (=). Avoid: "bigger number" in G2 and up, "the crocodile eats".

#### Addition and subtraction
- **add / plus (+)**: put together. **total / sum**: the answer. **altogether**: add, the total. Avoid: "and" as an operation word.
- **subtract / minus (−) / take away**: take a part off. **left**: what is still there. Avoid: "less" for the operation.
- **difference**: how many more or fewer (compare two amounts). Avoid: "take the small number from the big one".
- **fewer** (things you count) / **less** (amounts). Avoid: mixing them.
- **part / whole**: the parts make the whole. **number bond**: a whole and its two parts. Avoid: "number pair".
- **fact family**: 3 numbers, 2 add facts, 2 subtract facts. Avoid: "turnaround facts".
- **column method**: line up ones under ones; start with the ones; exchange when needed. Avoid: "carry", "borrow", "stack it".
- **inverse**: the operation that undoes it (add and subtract; multiply and divide). Avoid: "opposite".
- **estimate**: a close answer, usually from rounding. Avoid: "guess".

#### Multiplication and division
- **equal groups / groups of**: the same number in each group (4 groups of 3). Avoid: "lots of", "sets of".
- **multiply / times (×)**: 4 × 3 is 4 groups of 3. **product**: the answer. Avoid: "times-ing".
- **array**: rows go across, columns go down. Avoid: "lines".
- **times table / multiple**: count in equal steps from the number itself (3, 6, 9). Avoid: starting a list of multiples at 0.
- **multiplication chart**: read down the columns (3 × 4: column 3, down to row 4). Avoid: "times grid", reading along rows.
- **factor**: a number that multiplies to make another. **factor pair**: two factors with that product.
- **divide (÷) / share equally**: split into equal groups. **group**: how many groups of 3 in 12. Avoid: "goes into", "bus stop".
- **remainder (r)**: what is left over that cannot make another group. Avoid: "leftovers" on the page.
- **long division**: DMSB every time: Divide, Multiply, Subtract, Bring down. Avoid: other step names.
- **multiply by 10, 100**: the digits move to the left. Avoid: "add a zero".

#### Fractions
- **whole**: one shape, bar or amount. **equal parts**: same-size parts of a whole. Avoid: "pieces", "bits".
- **numerator**: the top number: how many parts. **denominator**: the bottom number: parts in 1 whole. Avoid: "top" and "bottom" alone after Grade 3.
- **half, third, quarter (fourth), fifth ...**: 2, 3, 4, 5 equal parts. Avoid: "half" for parts that are not equal.
- **unit fraction**: numerator 1 (1/4). **non-unit fraction**: numerator more than 1 (3/4).
- **improper fraction**: numerator the same as or greater than the denominator (7/4, 5/5). Avoid: "top-heavy".
- **mixed number**: wholes and a fraction (1 3/4).
- **equivalent fractions**: same amount, different names (1/2 = 2/4). Avoid: "the same fraction", "cancel".
- **simplify**: divide the numerator and denominator by the same number. Avoid: "reduce", "cancel".
- **of**: multiply (1/4 of 12). Avoid: "out of" for this.

#### Decimals and percentages
- **decimal point**: separates the ones from the tenths. Avoid: "dot".
- **tenths, hundredths, thousandths**: the places after the point. Avoid: "point one" for 0.1 in steps; say "1 tenth".
- **multiply or divide by 10, 100**: the digits move, the point stays. Avoid: "move the decimal point", "add a zero".
- **percent (%)**: out of 100. Avoid: "per cent".

#### Measurement
- **length / height / width / distance**: how long / tall / wide / far. Avoid: "size".
- **measure**: start at 0 on the ruler. Avoid: starting at the end of the ruler.
- **mass**: how heavy (g, kg; ounce, pound). Avoid: "weight" in steps.
- **capacity**: how much a container can hold. **liquid volume**: how much liquid is in it (mL, L; cup, quart, gallon). Avoid: using the two words for one idea.
- **perimeter**: the distance all the way around. **area**: the space inside, in squares. Avoid: "the outside" / "the inside".
- **volume**: the space a solid takes up, in cubes.
- **convert**: change units (1 m = 100 cm). Avoid: "change it".
- US spelling: meter, centimeter, kilometer, liter, milliliter, gram, kilogram; inch, foot, yard, mile.

#### Time
- **hour hand / minute hand**: short hand / long hand. Avoid: "big hand", "little hand".
- **o'clock, half past, quarter past, quarter to, minutes past, minutes to**; digital: 8:45. Avoid: mixing analog and digital words in one step.
- **a.m. / p.m.**: before / after 12 noon. Avoid: "morning time".
- **elapsed time / how long**: the time from start to end, shown on a time number line. Avoid: "time taken".
- **hour, minute, second**: 1 hour = 60 minutes, 1 minute = 60 seconds.

#### Money (generic, Qatar)
- **coin, note, cents (¢), dollars ($), riyals (QR), dirhams (dh), total, change**. Coins are plain circles marked with an amount (1¢, 5¢, 10¢, 25¢); notes are plain rectangles ($1, $5, QR 5, QR 10). Avoid: US coin names (penny, nickel, dime, quarter), real coin or note designs, "pence", "coin" for a note.
- **cents (¢), dollars ($)**: write $3.45, or 45¢. Avoid: "$0.45¢".
- **cost / price / total / change**: what you pay / what it costs / all together / money back. Avoid: "how much money left over" for change.

#### Geometry
- **2D shape / 3D shape**: flat / solid. Avoid: "flat shape", "solid shape" mixed in.
- **side, vertex (vertices)**: straight edge of a 2D shape, corner point. In PK4 to G1 say "corner". Avoid: "point" for vertex.
- **face, edge, vertex**: for 3D shapes. Avoid: "side" for a face.
- **circle, triangle, square, rectangle, pentagon, hexagon, quadrilateral, polygon**. Avoid: "diamond" (say rhombus).
- **cube, cuboid (rectangular prism), sphere, cone, cylinder, pyramid**. Say "rectangular prism" from Grade 2. Avoid: "ball", "box".
- **angle**: the turn between two lines. **right angle** (90°), **acute** (less than 90°), **obtuse** (between 90° and 180°). Avoid: "corner" for angle after G2.
- **parallel / perpendicular**: never meet / meet at a right angle.
- **line of symmetry**: folds a shape into matching halves. Avoid: "mirror line" after G2.

#### Statistics (data)
- **data**: the numbers or facts we collect. Avoid: "information" in steps.
- **tally chart, picture graph, bar graph, line plot, table**. Avoid: "pictogram", "bar chart", "dot plot".
- **key / scale**: what one picture is worth / the numbers on the axis.
- **most, least, how many more, how many fewer**: compare the bars. Avoid: "the biggest bar" without the label.

#### Position and direction
- **above, below, next to, between, in front of, behind, on top of, under**. Avoid: "near".
- **left, right**: show with hands. Avoid: "this way".
- **turn, quarter turn, half turn, three-quarter turn, full turn; clockwise, counterclockwise**. Avoid: "anticlockwise".
- **coordinates (x, y)**: across first, then up. Avoid: reading y first.

#### Every lesson
- Steps are imperative, one action, about 12 words or fewer: "Count the groups." Not "Now we are going to count...".
- Name a character by name. There is no "Tiny": each find-the-mistake problem has a local first name (one name all
  through the problem; lessons/_kit/tiny_names.py and tiny_names.json, K.mistakeName in the regenerate engine). No em dashes. No pig-related words (pig, hog, ham, pork, lard, sow, bacon).

## Add or rebuild a lesson
    cd lessons/_kit
    pip install weasyprint            # once: draws the pictures and prints the student sheets (render_sheet_weasy.py, no Chrome)
    python3 render_site.py            # all lessons, or: python3 render_site.py G4_Multiples
    python3 patch_site_lessons.py ../../index.html ../index.json
Then check every slide, sheet page and answer before publishing.

## Student sheet layout (render_sheet2.py)
Page 1 is always I can + Warm-up + Check. Everything after is packed onto as few A4 pages as possible without any
problem going below its minimum size, then every page is stretched so it is full: the extra room goes to the problems
(bigger pictures and work space), never to empty margins. Target 4 pages; 5 only when the work needs the room.
A section bar stays with its first problem and the exit ticket stays whole.

Grid paper: every problem that needs ordered working out, where digits must line up in columns, gets written working space
on square grid paper (squares sized by grade and stretched to the box: see Writing space by grade and Fill the box). The grid is sized to the method:
- Addition and subtraction (both numbers 2 digits or more, including money and decimals such as $2.50 + $1.25): 5 squares
  high (a row for carried or exchanged digits, the first number, the second number with its sign, the answer, and a spare row
  for crossing out and rewriting) and the digits + 2 squares wide (the + or − sign, and an answer that grows a digit: a 5-digit
  problem gets 7 by 5; the $ sign and decimal point take no column of their own).
- Column multiplication by a 1-digit number: 5 high (carries, the number, × the number, the answer, a spare row), digits + 2 wide.
  By a 2-digit number or more: carries, both numbers, one row for each partial product, and the answer (6 high for 2 digits),
  as wide as both numbers' digits + 1.
- Short division (1-digit divisor): 4 high (the answer, the number, exchanges, a spare row), the divisor and dividend digits + 1 wide.
- Long division (2-digit divisor, DMSB: Divide, Multiply, Subtract, Bring down): the answer row, the number row and 2 rows for
  each step (up to 10 high), the divisor and dividend digits + 1 wide.
- Grades 3 to 5 only for × and ÷. No grid for facts (times tables, a division with a 1-digit answer, no-exchange cases such as 13 × 2
  or 84 ÷ 4), for × or ÷ by 10, 100, 1,000 or their multiples (digits move, the point stays), for guided strategy frames
  (3 or more blanks, "use it", partition, double and halve, efficient methods, estimate) or comparisons, or where the answer is given.
On page 1 (warm-up and check, which must stay one page) and when a sheet will not fit its pages, a grid is one row lower, never
under 4; on page 1 it sits beside the calculation when there is room. Problems with a picture, bar model, drawing box or their own
drawn place-value frame keep their own work space. `gridify()` and `muldiv_grid()` in `render_sheet2.py` add the grids; a check must
confirm every such problem has one, and the page counts still fit.

### Writing space by grade
Younger children write bigger and need more room, so every writing area scales with the grade (Teacher's rules: "for lower
grades its larger areas to write ... grade appropriate/proportionate", "for all make bigger", then for PK to G2 "1/2 inch to
3/4 inch big for numbers", "the problems themselves should be bigger", "even make grade 3 big too"). Grade 3 steps up to the
young-grade sizes; Grades 4 and 5 stay smaller. These are each grade's starting sizes; "Fill the box" below grows them into
the space a problem has.

| Grade | Answer box (w × h) | Writing line / frame line | Grid square (smallest to biggest) | Drawing box | Number space (smallest write-in cell in a picture) | Text size |
|---|---|---|---|---|---|---|
| G4, G5 | 16 × 12.5 mm | 12.5 / 13.5 mm | 6.5 to 10 mm | 42 mm | 9 mm | × 1 |
| G3 | 26 × 12.5 mm | 15 / 16 mm | 9 to 11 mm | 50 mm | 12.5 mm (1/2 inch) | × 1.12 |
| G2 | 26 × 13.5 mm | 16 / 17 mm | 9.5 to 11.5 mm | 55 mm | 13.5 mm | × 1.2 |
| G1 | 26 × 15 mm | 18 / 19 mm | 10 to 12 mm | 60 mm | 15 mm | × 1.3 |
| K | 24 × 17 mm | 20 / 21 mm | 10.5 to 12 mm | 68 mm | 17 mm | × 1.4 |
| PK4 | 24 × 19 mm | 22 / 23 mm | 11 to 12 mm | 75 mm | 19 mm (3/4 inch) | × 1.5 |

`GRADE_SCALE`, `GRADE_CSS`, `NUM_SPACE` and `SQ_GRID` in `render_sheet2.py` set these through a class on the sheet's body
(g5, g4, g3, g2, g1, gk, gpk, and fillg). The built-in PDF builder (`render_sheet_weasy.py`) must carry that body class into the
pages it lays out, or every grade prints at the Grade 4 and 5 sizes. When a sheet must tighten to fit its pages (levels 1 and 2),
Grades 4 and 5 shrink lines and drawing boxes a little; younger grades keep their sizes. If the bigger spaces push a sheet past
its page target, keep the spaces and let the sheet take the extra page; report which sheets did.

### Fill the box (every grade)
Teacher's rule: problems "could be bigger because they have a lot of white space OR are not using the space well", "counting to
100 they should take over both columns", and for Grades 4 and 5 too "these types can be spaced better", "some of these which
need calculation need working space", "take the graph paper out to the sides more". So every problem uses the box it sits in:
- Number tracks and number charts (4 or more write-in boxes the same size: counting tracks, 100 and 120 charts) always take the
  full page width, never half a row. In the page 1 check row, a track takes two shares of the row.
- A picture with write-in cells grows to the width of its box, up to 1.6 times the grade's number space per cell and about
  64 mm tall (60 mm in a half-width box), never below the number space.
- Number sentences in the warm-up and check ("8 + 2 = [ ]") use big numbers (26 pt × the grade's text size), and their answer
  box grows with the numbers (1.8 × 1.3 of the text height).
- Sentence frames ("one hundred twelve: [ ]") are 1.2 times bigger with 1.3-times answer boxes, and spread down the box
  instead of bunching at the top.
- Word chips, the rule and the "Say it" stem fill the width of the Learn box; the hundred square on the You Do support strip is
  82 mm tall, with its label beside it in bigger text.
- Working space for every problem that needs a calculation, suited to the method: grid paper for column methods (stretched
  toward the sides of the box, about 4/5 of its width, with bigger squares, still 5 high and digits + 2 wide), an open number
  line for elapsed time ("How long is it from 8:10 to 8:45?"), and open space under any other worded calculation.
`_num_space()`, `_is_track()`, `_needs_full()`, `workspace()` and `gridify()` in `render_sheet2.py` do this; a check must look at
every page for problems that still sit small in a big box.

## Design rules (make and check)

Tim's rules for every student sheet (24 Nov). Build to them, and check every sheet against them before anyone sees it (a layout check script is planned: see lessons/_kit/handoff/briefs/B_check.md).

1. **Center:** answer lines, boxes and pictures are centered in their problem box.
2. **Columns:** a problem goes in half the width when it fits there, otherwise it takes the full width (two columns only if one won't fit).
3. **Numbers about box size:** printed numbers beside a box are about as tall as the box.
4. **Warm-up boxes:** no small boxes when there is room; make them bigger.
5. **Money:** generic only, as in Fixed math words (¢ circles, $ or QR notes). We are in Qatar: no US coins.
6. **Box shape:** answer boxes are tall (Tim: "twice as tall as wide"; for now taller than before with width fitted to the answer; see Open questions in handoff).
7. **No splitting:** a problem's words, numbers and answer boxes stay on one line or together; never split a problem across lines or pages.
8. **Grades 4 and 5:** bigger graphics and much larger answer boxes (big numbers need room).
9. **Grid paper:** runs to the sides of its box; G4 and G5 squares are 8 mm.
10. **Exit ticket:** self-check reads "I can do this." and "I need more practice." The exit ticket takes at most half a page; the other half of that page is practice.
11. **Page caps:** PK4 2 pages, K 4, G1 to G5 5. Problems that don't fit go on a second PDF called "Extra Practice", and at the end of the presentation as an "Extra Practice" section.
12. **Spaced warm-ups (Corbett 5-a-day model):** warm-ups mix strands and come from last week, last month and last term (tagged by standard); most carry a clear picture, number line, bar model, shape, clock or model, drawn as our own, never copied; short command-verb questions, lots of blank space, one problem per box.
13. **Language:** one standard math word bank and sentence frames across grades (simple, ELL and SPED friendly, accurate), US spelling everywhere (PK4 too), Arabic key words under key terms on sheets and slides, and in teacher wording where it helps. Arabic is for key words only, never sentences; each Arabic word has an English-letter version (transliteration) beside it, e.g. كسر (kasr), for students who cannot read Arabic script.
14. **Questions:** when a design point is unclear, ask Tim, and record the question and his answer here.

Answers so far: "twice as tall" read as taller boxes, not yet confirmed.

**Still failing (Tim, 24 Nov, last look; screenshots in lessons/_kit/handoff/tim-feedback-2026-11-24/):** calculation cells such as 57 + 26 and 506 − 248 still look too small: the printed problem, the answer box and the grid sit small in a mostly empty cell. Tim: "not sure what rule we need or what design we need. Maybe no boxes? Maybe the whole area is graph paper within the box." Size rule to add to check_layout.py: the problem text, the answer space and any grid scale to the cell, and no more than a set share of the cell (suggest 35%) is left empty; FAIL above it. Layout options for Tim to pick are in HANDOFF "Fix next".
**Answer boxes sized from the answer (Tim, 25 Nov, request 10; built in R7):** the renderer reads each box's answer
from the problem's `a` (numbers only; one box: the last new number in the answer; several boxes: one new number per
box, in order) and makes the box at least characters x 9 mm (G3 to G5; 11 mm K to G2) + 4 mm wide, landscape. An
answer of 5 or more characters, or with a decimal point, prints as a **digit strip**: one square per digit (at least
9 / 11 mm, 0.8 x the grade box height), with the comma or decimal point printed between the squares. Short answers keep
a box; work areas stay graph paper. Boxes drawn inside an SVG picture are not resized (draw them wide enough in the def).
Do not size boxes by hand in defs (`style="min-width:..."`): the renderer drops that style and sizes the box itself.
**A whole (Tim, 25 Nov, request 8):** a fraction picture with every part shaded (10/10, 4/4) shows a blue ring around
all the parts (svg.whole_ring / ring_rect / ring_circle; built into the common bar, rectangle and circle helpers).
**Def flags for page caps (R7):** `sheet=False` on an I Do: taught on the slides only (not on the sheet);
`extra=True` on a We Do or You Do: always on the Extra Practice sheet. Use these before squeezing anything; pictures
never shrink.
**Wording must match the picture:** if the words say "double number line" (or two bars, three groups), the picture shows exactly that. Check every item where the stem names a model.

## Lesson content rules (every grade)
- Fidelity: each lesson follows its White Rose small step (Teaching Guide, slides, worksheet, answers) or, for a custom lesson,
  its CCSS standard and Essential Element. Simplify for SPED and ELL students (2 to 3 years below grade level, Arabic L1), keep the objective.
- Parts: warm-up (4 rows), check (3), Learn (3 words, rule, stem), I Do (2 or 3), We Do (4), You Do (8: ★ ★ ★ ★★ ★★ ★★ ★★★ ★★★), exit (2).
  No item repeats between I Do, We Do, You Do and exit, and the guide's show-call examples repeat none of them.
- Guide D: every problem has a note with its point, ELL access, Tier 2 access and Watch for (the error and the teacher's response line);
  You Do notes also have How to do it and Tell students. Key wording in curly quotes, short, specific to that problem.
- Language: short plain sentences and sentence stems; contexts that fit a school in Qatar; generic money (¢ coins, $ or QR notes); no em dashes;
  no pig-related words (pig, hog, ham, pork, lard, sow, bacon) anywhere in classroom materials; named characters get no guessed
  pronouns (use the name).
- Teacher conventions: DMSB long division (Divide, Multiply, Subtract, Bring down); the multiplication chart is read down the
  columns; never "add a zero" or "move the decimal point" (the digits move, the point stays).
- Pictures: drawn, uncluttered, big enough for SPED students, numbers matching the prompt; a picture never gives the answer away;
  a picture students write into has `data-write="1"`.

## Warm-ups
The warm-up reviews EARLIER skills, never today's lesson:
1. Four rows from four different strands (number and place value, addition and subtraction, multiplication and division, fractions,
   measurement, time, money, data, geometry). Two names for one strand count as one ("times" and "multiples").
2. No row practises the lesson's own skill, its CCSS cluster or what the lesson builds on (that is the Check's job); avoid the
   lesson's CCSS domain when the grade has 4 other strands (Grade 1: split measurement into length, time and data).
3. Only skills taught in an earlier week this year or an earlier grade.
4. High quality: ★ accessible but not babyish, ★★ the same strand and clearly harder; under a minute each, one clear answer.
5. No repeated items across lessons; neighbouring lessons vary numbers and contexts.
6. The slide says the same as the sheet; the guide's "Rotate:" line lists the four strands in order; page 1 still fits on one page.

## Build and check (how lessons are made)
- Draft on a branch; build and check with a team of agents, one grade per agent, then an independent reviewer per batch who did not build it.
- Check every lesson against this spec and the plan from the earlier build chat: no errors, bugs, omissions or gaps
  (every answer recomputed, every picture looked at, every guide note present, the sheet's page count and fit).
- Test the slides and sheets in a browser (the cloud browser) before publishing.
- Push checked lessons to `main` as soon as they pass, and confirm them on the live site.

## PK4 lessons (White Rose Reception)
PK4 lessons follow the same file format and player, scaled down for 4-year-olds. The lesson is led on the slides as an
interactive, picture-based whole-class activity; the sheet is a short picture page to support it.
- One lesson for every topic (small step) in the PK4 pacing, titled exactly as the pacing names it. `grade="PK4"` (site id PK, folder `pk-<title>`).
- Sources: the step's Reception Teaching slides, the WRM step page (notes and guidance, key questions, sentence stems, adult-led activities)
  and the step's Guide D (Teaching Guide). Reception has no worksheet: You Do items are drawn from the slides and activities.
- Warm-up: 2 rows (★ and ★★), from 2 different areas taught in EARLIER PK4 weeks (sorting and matching, comparing size, mass and capacity,
  patterns, earlier numbers, shapes, position, time of day), never today's area. All picture items: point, circle, colour, match, count.
- Check: 2 picture items from Guide D's prerequisite check.
- Learn: 3 words with pictures, one rule, one sentence stem the class says together.
- I Do (1 or 2) and We Do (3 or 4): the class activities from the slides and the adult-led ideas (count and sort into hoops, find it,
  feely bag, matching game, move and say). Each has a big clear picture on the slide and the teacher's steps in its note.
  These stay on the slides only (`sheet_skip={"learn","ido","wedo"}`).
- You Do: 4 picture items, ★ ★ ★★ ★★★: circle, colour, draw, match with a line, trace. No reading needed: one short prompt the teacher reads out.
  Numerals only where the step itself teaches them.
- Exit: 1 item, the Guide D exit ticket (point and say or count out), with a picture the teacher marks.
- Student sheet: every PK4 lesson has one, like the other grades: 2 pages (page 1 warm-up and check; page 2 You Do and exit), 3 only
  if a picture needs the room. Activities and pictures suit 4-year-olds: circle, trace, draw, colour, match with a line, count and
  stick or draw; big pictures, few objects, very little text (the teacher reads each prompt), lots of space.
- Resources: use the step's White Rose Reception resources (slides, activities and printable resources) and the site's linked
  worksheets for the class activity; where nothing fits, make the resource (cards, mats, pictures) and draw it in the lesson.
  The guide's Learn or I Do note lists the resources to get ready ("Resources: ...").
- Same rules as every lesson: every problem has its Guide D note (point, ELL, Tier 2, watch for; You Do also steps and tell),
  no em dashes, no pig-related words, contexts that fit a school in Qatar, no repeats between parts.
