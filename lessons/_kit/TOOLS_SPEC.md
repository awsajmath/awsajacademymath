# Per-problem tools: setup contract (shared by every builder and note writer)

Teacher's rule: "you pull it up and it automatically has the problem in it, you don't need to set the interactive tool because it already has it". So every problem's teacher note lists its tools, each with the problem's own numbers, and the tool opens already set up. Free setting stays as an option inside the tool, never needed.

## Where it lives
- Lesson data: `_gd(..., intro=..., steps=[...], tools=[{...}, ...])` in lessons/_kit/lessons.py. `tools` is a list of setup dicts. Each has `k` (the tool key) and the fields below; an optional `label` overrides the button text (e.g. "Number line: 97 to 103").
- Player: the guide panel shows a "Tools:" row; each button calls `TOOLS[k][1](cfg)` with the whole dict. A tool called with no cfg (from the Tools menu) opens with sensible defaults and its own controls.
- New tools live in lessons/player/tools.js (+ tools.css), registered as `window.LESSON_TOOLS_EXTRA = { key: [label, fn(cfg)] }`, loaded before player.js. They use `window.AwsajPlayer.panel(id, title, bodyFn, x, y)` at call time. Existing tools are upgraded in lessons/player/player.js.
- Opening the same tool again with a different cfg replaces the panel's content (close the old panel and reopen), so the teacher can step through problems.

## Setup fields by tool (all optional unless marked)
Any number field may also be the string "?" (an unknown, drawn as an empty box with "?" that the teacher can tap to reveal the value given in `answer` / `answers`).

- numberline: `from`*, `to`*, `step` (tick spacing, default 1), `labels`: "all" | "ends" | "none" | [values to label], `marks`: [values to mark with a dot; "?" entries shown as blank boxes at `at`: {at, show:"?"}], `jumps`: [[from, to, "label"], ...] drawn as arcs above, `open`: true (an open number line: no ticks, only the jumps' ends), `den`: n (fraction ticks: each whole split into n, labels as fractions; mixed numbers past 1), `decimals`: places. Jumps start hidden; Next jump (or a tap above the line) shows one at a time; Show all; Hide all.
- hundred: `start` 0 or 1 (default 1), `end` 100 or 120 (default 100), `shade`: [numbers], `multiples`: n (shade every multiple of n), `hide`: [numbers shown blank], `window`: [first, last] (show only those rows).
- tenframe: `count`, `frames` (1 or 2, default by count), `count2` (second frame).
- counters: `n`, `color` "red" | "yellow", `rows` (arrange in rows of this many).
- multchart: `col` (highlight down a column: the teacher reads the chart down the columns), `row`, `hit`: [row, col], `upTo` (default 12).
- pvchart: `cols`: which columns, from "M", "HTh", "TTh", "Th", "H", "T", "O", "t" (tenths), "h" (hundredths), "th" (thousandths) (default H, T, O; the chart always runs in order and widens to fit every digit of `digits`), `digits`: the number loaded as place value counters, a string or number ("3,045.27", 0.36), `show`: "number" (always show the written number) | "hidden" (no written number); default: the number is a tap-to-show box. Tap a column (or +) to add a counter, tap a counter (or −) to take it away; "◀ 10" exchanges 10 counters for 1 in the next column left, "1 ▶" breaks 1 into 10 in the next column right (up to 20 counters a column).
- barmodel: `mode`*:
  - "partwhole": `whole`, `parts`: [..] (add and subtract)
  - "compare": `bars`: [{label, value}, {label, value}], `diff` (the difference; usually "?")
  - "equal": `groups`, `each`, `total` (multiply)
  - "share": `total`, `groups`, `each` (divide by sharing) ; "group": `total`, `each`, `groups` (divide by grouping)
  - all: `unit` (word under the bar, e.g. "stickers", "$"), `labels` per part optional, `answer`.
- partwhole: `whole`, `parts`: [2 to 4 values].
- fractionbar: `den`*, `shaded`, `bars` (how many wholes, default enough for `shaded`), `labelParts` true/false.
- array: `rows`*, `cols`*, `split` (column to draw a split line at), `showTotal` true shows "rows × columns = total" (tap). `label` on any tool is only the button text.
- equalgroups: `groups`*, `each`*, `total`, `remainder`, `item` ("cookies").
- clock: `time`* "8:10", `to` "8:45" (shows both and the elapsed minutes on a time line when tapped), `digital` true/false, `hands` true/false.
- coins (button "Money"; Qatari money, plain circles and notes, no real designs): `coins`: dirham coins [50, 25, 10, 5, 1] (a coin of 100 or more becomes a QR note); `bills` (or `notes`): riyal notes [1, 5, 10, 50, 100, 200, 500] drawn "QR 5"; `price`: "45 dh", "QR 4.50", or a plain number (dirhams; riyals when only notes are shown); `total`: true shows the total at once; `grade` overrides LESSON.grade. Amounts up to G2 read "135 dirhams" with coins "25 dh"; from G3 "QR 1.35" and "QR 0.75" with coins showing the riyal decimal "0.25" (a coin may also be given as 0.25). One neutral gray for all coins and notes.
- rekenrek: `beads` 20 or 100, `show` (how many slid across).
- numbertrack: `from`*, `to`* (from may be bigger than to: counting back), `hide`: [values shown blank], `marker` (start).
- bundles: `tens`, `ones`.
- mixedfrac (button "Mixed numbers"): `num`, `den` (an improper fraction, e.g. 11, 4) or `whole`, `num`, `den` (a mixed number, e.g. 2, 3, 4); den up to 12, up to 6 wholes. `shape`: "square" (default) | "circle". `show`: "both" (default) | "mixed" (the improper fraction is the tap-to-show unknown) | "improper" (the mixed number is the unknown). `whole`: "?" makes the mixed number the unknown; `num`: "?" makes the improper fraction the unknown (or the mixed number when `whole` is given), with the amount from `answer` ("2 1/5" or "11/5"). Tap a part to shade it; both readings update.
- fractionlines (button "Compare fraction lines"): `dens`: [2, 4, 8] (2 to 5 lines, each den up to 12), `to`: 1 (default) up to 3, `marks`: fractions to mark, each "3/4", "1 1/4", {den, num} or {at: "3/4", show: "?"} (a "?" box that reveals on tap, and that tick's label stays hidden until then); a mark goes on the line with its own den, else the first line where it falls on a tick. `labels`: false hides the tick labels (a button turns them back on), `align`: false drops the dashed lines through the whole numbers. Tap or drag across the lines: a guide line snaps to ticks, rings the equal points and writes the equal fractions (1/2 = 2/4 = 4/8). The single fraction line stays `numberline` with `den`.
- column (button "Column method", in toolscol.js): `op`: "+", "-", "x" (or "×"), "÷"; `a`, `b`: the numbers (strings allowed, e.g. "3,045.27"; decimals for + and − only, up to 3 places; × whole numbers up to 5 digits by 3 digits, usually 4 by 2; ÷ dividend up to 6 digits, divisor 1 or 2 digits, remainder shown as "r"; for − the first number must be the bigger one). `mode`: "steps" (default; Next step / Back, one action and one caption a step, D/M/S/B labels for long division) or "manual" (students tap a square and write with a digit pad, with small regroup squares; Check marks each square; Show answer reveals). `layout`: "long" (default, DMSB bus stop) or "short" (remainders written small in front of the next digit), for ÷ only. `carry`: "below" (default, small under the answer line) or "above" the top number, for + only. Squared grid, decimal points lined up, place value headers (tap or hover for the full word). Example: {"k": "column", "op": "÷", "a": "9,876", "b": 12}.
- grid: `cols`, `rows` (grid paper sized for the method).
- shapes2d (button "2D shapes", in tools3d.js): `shapes`: list of names "circle", "oval", "semicircle", "triangle", "right triangle", "equilateral triangle", "isosceles triangle", "square", "rectangle", "rhombus", "parallelogram", "trapezium" (or "trapezoid"; the name shows as written), "kite", "pentagon", "hexagon", "octagon", or objects {name, regular: false (an irregular triangle, pentagon, hexagon or octagon), rotate: degrees}; `shape` for just one. `show`: any of "sides", "vertices", "symmetry", "angles" (default none; a button toggles each). Tap a side to number it, tap a vertex to dot and number it; readouts "Sides ? Vertices ?" (plus lines of symmetry, angles and right angles when shown) are tap-to-show with the right counts. Lines of symmetry are worked out from the shape (circle: 4 drawn, reads "many"). Drag a shape to move it; "Turn 45°" turns the tapped shape (or all). `hideNames`: true makes the names tap-to-show.
- shapes3d (button "3D shapes", in tools3d.js): `shapes`: list of "cube", "cuboid" (or "rectangular prism"), "sphere", "cone", "cylinder", "square pyramid" (or "square-based pyramid"), "triangular pyramid", "triangular prism", "hexagonal prism"; `shape` for just one. `show`: any of "faces", "edges", "vertices" (all marked and numbered at the start), "faces2d" (the flat faces drawn as 2D shapes beside it), "net". Drag to turn (hidden edges dashed); tap a face to shade it, an edge to color it, a vertex to dot it, each numbered. Readouts Faces / Edges / Vertices are tap-to-show (sphere: 1 curved surface, 0, 0; cylinder: 3 (2 flat faces, 1 curved surface), 2 curved edges, 0; cone: 2 (1 flat face, 1 curved surface), 1 curved edge, 1 (the apex)). `hideNames`: true.
- volume (button "Volume explorer", in tools3d.js): `l`, `w`, `h` (whole numbers 1 to 10; any may be "?", worked out from `volume` or taken from `answers` / `answer`), `volume` (the total, to work out a "?"), `layers`: true (starts with one layer; "Add a layer" builds it up), `built` (layers built at the start), `unit`: "cm³" (default) | "cubes" | "m³". Cubes drawn in 3D, turned 90° with buttons; readouts (tap to show): cubes, length × width × height = V, cubes in one layer × layers = n, volume with unit. `capacity`: {ml: 250} or {l: 1.5} (optional `max`, `step`) adds a measuring jug with a scale, filled to that amount, with a tap-to-show reading; capacity with no `l`/`w`/`h` shows only the jug. `cm3ml`: true adds the note 1 cm³ = 1 ml.

Two tools at once and zoom: several tools can be open together, docked beside the writing area or floating; when a tool opens over a slide or the student page the view zooms to the current problem with the tool(s) and that problem's teacher wording (strip on top or bottom; tool beside or as a popup), and zooms back out on a click outside or ✕. A settings switch turns zoom off (remembered). Built in lessons/player/dock.js.

Unknown keys still show as a button (disabled, "Coming soon") until the tool exists.

## Teacher note wording (ELL and SPED)
- intro: one short sentence that introduces the problem ("We count on from 97. What comes after 99?").
- steps: 2 to 5 numbered steps, each one action, at most about 12 words, imperative, in the lesson's own math words (the vocab box and the sentence stem), the same term every time.
- Keep the existing notes (point, say, ell, tier2, watch, ...); intro, steps and tools come first.

## tools4.js tools
In lessons/player/tools4.js (+ tools4.css). Every field is optional; with no cfg each tool opens a default with its own controls. Every tool has Reset (back to the cfg it opened with), "Change numbers", and "Show answers" when it has "?" boxes. Values to find are orange dashed "?" boxes: tap to show. `answer` / `answers` (in order of the "?" values) override a worked-out value. Pictures (`item`) are plain generic drawings: apple, ball, car, star, flower, fish, cookie, pencil, cube, heart, bear, duck, leaf, cup, egg, block, balloon, banana, orange, counter, button, shell, butterfly, boat, book, sweet, house, tree, cat, bird, carrot, box, circle, square, triangle, rectangle, hexagon (plurals and a few names such as "teddy", "marble", "candy" map to these; anything else is a counter). `color`: red, blue, green, yellow, orange, purple, pink, brown, black, white, gray, teal or #hex.

Number and counting
- objects (Picture counters): `n` (or `count`, up to 60), `item` (or `object`), `color`, `rows` (in a row), `groups`: [3, 2] (separate groups) or a number (n shared equally), `items`: [kind per group], `colors`: [per group], `cross`: k (the last k in each group start crossed out: take away), `show`: true (counts shown, not "?"). Drag to move; tap to number them in counting order (or, with "Tap to: cross out", to cross out). Readouts: How many, each group, Left.
- dotcards (Dot and dice cards): `n` 0 to 10, `n2` (second card or domino half), `layout`: "dice" | "domino" | "frame" (five / ten frame) | "scatter" | "line", `color`, `flash` (seconds, default 2), `max` (New card range), `show`. Flash, Cover / show, New card, + 1, − 1.
- fingers (Finger patterns): `n` 0 to 10, `hands` 1 | 2, `order`: "index" (default: pointer finger first, thumb fifth) | "thumb". Tap a finger to raise or fold it; + 1 more, − 1 less, Flash.
- dice (Dice and spinner): `dice` 1 to 4 (default 2), `faces` 6 (dots) or 10 (0 to 9), `values`: [start faces], `total`: true (sum shown); spinner: `type`: "spinner", `sections`: [numbers or colors], `value` (index it starts on).
- numcards (Number cards): `from`, `to`, `step` or `cards`: [values, fractions as "3/4"], `shuffle`: false, `hide`: [values face down "?"], `order`: "up" | "down" (for Check). Drag a card to move it.
- compare (Compare mat): `a`, `b` (or `left`, `right`): numbers, "3/4", decimals, or amounts with units ("1 m", "90 cm", "2 kg", "QR 1", "75 dh": same kind compare in one unit); either may be "?". `answer`: "<" | ">" | "=" (else worked out), `item`: draw a and b as pictures (whole numbers to 20). Tap the middle box (or the < > = buttons), Check; Sign and the sentence ("45 is less than 54") are "?".
- countingstick (Counting stick): `start` (0), `step` (1), `parts` (10), `show`: "ends" (default) | "all" | "none" | [values], `hide`: [values always "?"], `hideStep`: true. Count on ▶ shows the next number.

Place value
- arrowcards (Arrow cards): `number` (whole or decimal, "3,045" or 2.56), `apart`: true (start pulled apart). Tap a card to pull it out; the parts (300 + 40 + 5) are "?".
- gattegno (Gattegno chart): `number` (lit up at the start), `top` (power of the top row, 3 = thousands), `decimals`: true (adds tenths and hundredths rows; `low` -3 to 0), `hideNumber`. Tap one cell a row; × 10 / ÷ 10 move every lit cell a row.
- pvslider (Place value slider): `number`, `op`: "×" | "÷", `by`: 10 | 100 | 1000, `exponent`: true (writes 10², 10³). Digits slide; placeholder zeros appear gray; "3.45 × 100 = ?".
- roman (Roman numerals): `number` (target: "Make 14", its numeral "?") or `numeral` ("XLIV": built in the tray, its value "?"), `tiles` ("IVXLC" default, "IVXLCDM" when needed). Tap tiles to build, tap the tray to remove; non-standard forms are flagged.

Addition and subtraction
- columnmethod: alias of `column` (same fields, see column above).
- factfamily (Fact family house): `a`, `b`, `whole` (or `total`); any may be "?" (worked out), `op`: "+" (default) | "×", `eight`: true (adds the four "=" first facts), `hide`: "facts" (default, each fact a "?") | "none".
- balance (Equals balance): `left`, `right`: expressions ("3 + 4", "? + 5", "4 × ?") or lists [2, 3, 5] (added); one "?" is solved so both sides are equal (or `answer`). Tilts when the sides differ; each side's value is a "?".

Multiplication and division
- areamodel (Area model): `a`, `b` (split by place value, decimals too), `aParts`, `bParts` (own splits), `show`: "products". Partial products and the total are "?".
- factorpairs (Factor pairs rainbow): `n`, `show`: true (all pairs), `pairs` (pairs shown at the start). Next pair ▶; readouts: pairs, number of factors, prime or composite.
- divisionframe: alias of `column` with `op` "÷": `dividend` (or `a`), `divisor` (or `b`), `layout` "long" | "short", `mode`.
- ratiotable (Ratio table / double number line): `top`: [1, 2, 3, "?"], `bottom`: [4, 8, "?", 20] (or `rate`), `labels`: ["boxes", "pencils"], `mode`: "table" | "line". "?" cells use the rate.
- sorter (Venn and Carroll): `type`: "venn" | "carroll", `labels`: 1 or 2 rules, `items`: numbers or words. Rules it can check: even, odd, multiple of n, factor of n, prime, composite, square, greater than n, less than n, ends in d, n-digit, and "not ..." of each. Drag items from the tray; Sort for me, Check.

Fractions, decimals and percentages
- fractionstrips (Fraction wall): `dens`: rows [1, 2, 3, 4, 5, 6, 8, 10, 12], `shade`: ["1/2", "2/4"], `labels`: false. Tap to shade; drag across the wall for a line-up guide; "Equal?" is a "?".
- fractioncircles: `den`, `shaded`, `circles` (wholes; default enough for shaded, so 5/3 shows 2 circles); or `dens`: [2, 4, 8] with `shaded`: [1, 2, 4] to compare; `labels`: true; `show`.
- partition (Partition shapes): `shape`: "rectangle" | "square" | "circle" | "triangle", `parts`, `equal`: false (unequal parts), `dir`: "vertical" | "horizontal" | "grid" (with `rows`), `shaded`, `show`.
- patternblocks: `blocks`: ["hexagon", {shape, x, y, rot}] (hexagon, trapezoid, rhombus, triangle, square, thin), `outline`: "hexagon" | "triangle" | "trapezoid" (dashed shape to fill; `big`: true doubles it). Blocks snap corner to corner; Turn ↻ 30°.
- decimalgrid: `value` (0.37; up to 4 grids) or `shaded` (hundredths), `mode`: "hundredths" | "tenths", `grids`, `percent`: true, `color`, `show`. Tap or drag to shade; shaded, fraction, decimal (and percent) are "?".
- percentgrid: `percent` (45; over 100 uses more grids), `grids`, `show`.

Measurement
- ruler: `unit` "cm" (default) | "in", `length` (ruler length: up to 200 cm or 36 in; long rulers label every 5 or 10), `start`, `end` (object ends; or `size` for its length), `object` (pencil, crayon, ribbon, stick, straw, worm, book, spoon, key, paintbrush, nail, feather), `color`, `marks`: "halves" | "quarters" | "eighths" (in) | "mm" (cm), `show`. Drag the object; Line up with 0. Readouts: end, length, nearest whole unit, and "1 m 35 cm" or "1 foot 3 inches".
- unitmeasure (Non-standard units): `object`, `length` (in units; 5.5 reads "about 6"), `unit`: "cube" | "paper clip" | "hand" | "footprint" | "straw" | "counter" | "block", or `objects`: [{object, length, color}] (2 to 4 to compare; "Longest" is a "?"). Add a unit, Fill, Clear.
- scale (Weighing scale): `mass` (or "?" with `answer`), `unit`: "kg" | "g" | "lb" | "oz", `max`, `step` (numbered interval), `minor` (parts between numbers), `object`, `show`. Drag the needle. Pan balance: `type`: "pans" or `left` / `right`: {item, n, mass} (a number = that many cubes), `heavier`: "left" | "right" | "equal" when masses are not given; + cube buttons.
- jug (Measuring jug): `amount`, `unit`: "mL" | "L" | "cups" | "fl oz" | "pints" | "quarts", `max`, `step`, `minor`, `amounts`: [several jugs to compare; Most and Least are "?"], `show`. Drag the water level.
- thermometer: `temp`, `to` (a second temperature: the change is a "?"), `unit` "C" | "F", `min`, `max`, `step`, `minor`, `show`. Drag the red line.
- areatiles (Area and perimeter): `cols`, `rows` (a rectangle; or `length`, `width`) or `cells`: [[x, y], ...] for any shape, `unit` ("cm"), `trace`: true (numbers each unit of the perimeter), `gridCols`, `gridRows`. Tap or drag to add or remove squares.
- volumecubes: alias of `volume` (tools3d.js), `layers` on by default; also takes `length`, `width`, `height`.
- convert (Conversion table): `from`, `to` (ft in yd mi m cm mm km kg g lb oz L mL gal qt pt c h min s day week year months QR dh), `rate` (when not built in), `values`: [1, 2, 3, "?"] (a "?" here is a from-value worked back), `rows`: [[1, 12], [2, "?"]], `value` with `answer` (one row). `ladder`: true (km, m, cm, mm) or [units, biggest first]: steps with × and ÷ "?".

Time
- timeline (Time number line): `start` "9:15", `end` "10:40" (a.m. / p.m. allowed; "?" for the unknown end or start), `minutes` (instead of end), `jumps`: [minutes] (default: to the next o'clock, whole hours, then minutes), `show`: true. Next jump ▶; the time taken is "?".
- calendar: `month` (1 to 12 or a name), `year`, `mark`: [days circled; their weekday is "?"], `from`, `to` (days between are "?"), `weekStart` ("Sunday" default).

Geometry
- angle (Angle maker): `deg` (or "?" with `answer`), `parts`: [30, "?"] (an angle split into parts; with `deg` as the whole), `snap` (degrees a step, default 5), `show`. Drag the yellow dot; the type (acute, right, obtuse, straight, reflex) is "?".
- protractor: `deg`, `base`: "right" (default, read the outer scale) | "left" (inner scale), `show`.
- nets: `shape`: "cube" | "cuboid" (`l`, `w`, `h`) | "square pyramid" | "triangular prism" | "triangular pyramid" | "cylinder" | "cone" (cylinder and cone are flat only), `net` 0 to 10 (the 11 cube nets), `valid`: false (a 6-square shape that is not a cube net; `variant` 0 to 2), `folded`: true. Fold / Unfold / slider; drag to turn.
- geoboard: `pegs` (5), `shape`: [[x, y], ...] or `bands`: [[...], ...] (pegs from 0 at the bottom left). Tap pegs to stretch a band, tap the first peg to close it; sides, vertices and area are "?".
- symmetry (Mirror and symmetry): `cells`: [[x, y], ...] (the given half), `line`: "vertical" | "horizontal", `cols`, `rows`. Color the other half; Check; Show reflection.

Statistics
- tally (Tally chart): `rows`: [["cats", 7], ...] (or {cats: 7}; a count may be "?" with `answers`), `build`: true (start at 0), `hide`: false (totals shown). Tap a row to add a mark.
- pictogram: `rows` as tally, `key` (each picture is; halves drawn), `item`, `color`. Tap a row to add a picture.
- barchart: `bars`: [["red", 5], ...] or [{label, value}] (a "?" value: the bar is not drawn until shown), `max`, `step`, `title`, `yLabel`, `hide`: false (values shown), `snap`. Drag a bar to change it; Most, Least, Total are "?".
- linegraph: `points` as bars, `max`, `step`, `title`, `yLabel`, `hide`. Drag a point.
- lineplot (Line plot): `data`: [values or "1 1/4"], `from`, `to`, `step` or `den` (fraction ticks, simplified labels; `simplify`: false keeps 2/4), `title`, `unit`, `build`: true (starts empty with the data listed). Tap above a tick to add an ×.
- datatable: `headers`: [...], `rows`: [[...], ...] ("?" cells with `answers`), `total`: true (a total row).

Position and direction
- position (Position scene): `scene`: "table" | "box" (default box when anything is "in"), `items`: [{item, at, color}] with at: "on", "in", "under", "next to" (or "left of", "right of"), "above", "below", "behind", "in front of"; or one `item` with `at`; `ask`: n (only item n's word is a "?"), `name` (the scene's name). Drag objects; the word updates to where it is now.
- turns: `facing`: "north" | "east" | "south" | "west" (or up, right...), `turn`: "quarter" | "half" | "three-quarter" | "full" | degrees, `dir`: "clockwise" | "counterclockwise", `item` (a picture that turns), `compass`: false. "Ends facing" is a "?"; Do the turn.
- gridmap (Grid map moves): `cols`, `rows`, `start`: [x, y] (from 0 at the bottom left), `moves`: ["right 3", "up 2"] or "R3, U2", `items`: [{at: [x, y], item}], `target`: [x, y], `mover`, `moverColor`. Arrow buttons; Next move ▶; "Ends at" is a "?".
- coordgrid (Coordinate grid): `max` (10), `maxY`, `points`: [[x, y, "A"], ...] or [{x, y, label}] (x or y may be "?"), `hide`: true (all coordinates "?"), `connect`: true (join in order). Tap to plot more points.

Algebra and patterns
- patternmaker (Pattern maker): `pattern`: "AB" | "ABB" | "AABB" | "ABC"..., `items`: [colors or pictures for A, B, C], `kind`: "cubes" | "counters" | "shapes" | "pictures", `show` (items given, default 2 units), `length` (spaces), `missing`: [positions from 1 shown as "?"]. Tap a space to cycle; Add buttons, Next ▶, Check, Show the unit. Growing pattern: `grow`: [1, 3, 5] (or `start`, `step`), `terms` shown, `ask` (terms to find, default 1), `per` (squares in a row), `color`.
- ruletable (Rule table): `rule`: "× 4", "+ 3", "× 2 + 1" (done in order), `inputs`: [...], `outputs`: [...] (either may hold "?"), `hide`: "outputs" (default) | "inputs" | "rule" | "none", `layout`: "columns" | "rows", `inLabel`, `outLabel`.
- functionmachine: `rule` ("× 3" or ["× 2", "+ 1"]: one box per step), `input`, `output` (`input`: "?" with an `output` works backwards), `inputs`: [to step through], `hideRule`: true. Go ▶ moves through one box at a time.
- expression (Order of operations stepper): `expr`: "3 + 4 × (6 − 2)" (( ) [ ] { }, ^ for exponents, × ÷ x * /), `step` (start step). Next step highlights the next part and names it ("Inside the parentheses: Subtract: 6 − 2"); the answer is a "?".
