# Per-problem tools: setup contract (shared by every builder and note writer)

Teacher's rule: "you pull it up and it automatically has the problem in it, you don't need to set the interactive tool because it already has it". So every problem's teacher note lists its tools, each with the problem's own numbers, and the tool opens already set up. Free setting stays as an option inside the tool, never needed.

## Where it lives
- Lesson data: `_gd(..., intro=..., steps=[...], tools=[{...}, ...])` in lessons/_kit/lessons.py. `tools` is a list of setup dicts. Each has `k` (the tool key) and the fields below; an optional `label` overrides the button text (e.g. "Number line: 97 to 103").
- Player: the guide panel shows a "Tools:" row; each button calls `TOOLS[k][1](cfg)` with the whole dict. A tool called with no cfg (from the Tools menu) opens with sensible defaults and its own controls.
- New tools live in lessons/player/tools.js (+ tools.css), registered as `window.LESSON_TOOLS_EXTRA = { key: [label, fn(cfg)] }`, loaded before player.js. They use `window.AwsajPlayer.panel(id, title, bodyFn, x, y)` at call time. Existing tools are upgraded in lessons/player/player.js.
- Opening the same tool again with a different cfg replaces the panel's content (close the old panel and reopen), so the teacher can step through problems.

## Setup fields by tool (all optional unless marked)
Any number field may also be the string "?" (an unknown, drawn as an empty box with "?" that the teacher can tap to reveal the value given in `answer` / `answers`).

- numberline: `from`*, `to`*, `step` (tick spacing, default 1), `labels`: "all" | "ends" | "none" | [values to label], `marks`: [values to mark with a dot; "?" entries shown as blank boxes at `at`: {at, show:"?"}], `jumps`: [[from, to, "label"], ...] drawn as arcs above, `open`: true (an open number line: no ticks, only the jumps' ends), `den`: n (fraction ticks: each whole split into n, labels as fractions; mixed numbers past 1), `decimals`: places.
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
- coins (button "Money"; generic money, no real coin or note designs): `currency`: "$" (default) or "QR". `coins`: list of coin values in cents, e.g. [25, 25, 10, 5, 1] (circles showing "25¢"; with QR they show "25 dh"); 100 is allowed; "$1" or "QR 1" is a whole-unit coin. Old letter codes p, n, d, q, h still work. `bills`: notes [1, 5, 10, 20, 50, 100] drawn as plain rectangles ("$5", "QR 5"). `price`: a number in cents, or "45¢", "$4.50", "QR 15" (a plain number counts as whole units when there are notes). `total`: true shows the total from the start (otherwise tap to show). Totals read "75¢" / "135¢" with only cent coins, otherwise "$4.50" or "QR 15"; change or "still to pay" appear when there is a price. With QR and no coins or notes given, it opens with QR 1, 5 and 10 notes.
- rekenrek: `beads` 20 or 100, `show` (how many slid across).
- numbertrack: `from`*, `to`* (from may be bigger than to: counting back), `hide`: [values shown blank], `marker` (start).
- bundles: `tens`, `ones`.
- mixedfrac (button "Mixed numbers"): `num`, `den` (an improper fraction, e.g. 11, 4) or `whole`, `num`, `den` (a mixed number, e.g. 2, 3, 4); den up to 12, up to 6 wholes. `shape`: "square" (default) | "circle". `show`: "both" (default) | "mixed" (the improper fraction is the tap-to-show unknown) | "improper" (the mixed number is the unknown). `whole`: "?" makes the mixed number the unknown; `num`: "?" makes the improper fraction the unknown (or the mixed number when `whole` is given), with the amount from `answer` ("2 1/5" or "11/5"). Tap a part to shade it; both readings update.
- fractionlines (button "Compare fraction lines"): `dens`: [2, 4, 8] (2 to 5 lines, each den up to 12), `to`: 1 (default) up to 3, `marks`: fractions to mark, each "3/4", "1 1/4", {den, num} or {at: "3/4", show: "?"} (a "?" box that reveals on tap, and that tick's label stays hidden until then); a mark goes on the line with its own den, else the first line where it falls on a tick. `labels`: false hides the tick labels (a button turns them back on), `align`: false drops the dashed lines through the whole numbers. Tap or drag across the lines: a guide line snaps to ticks, rings the equal points and writes the equal fractions (1/2 = 2/4 = 4/8). The single fraction line stays `numberline` with `den`.
- grid: `cols`, `rows` (grid paper sized for the method).

Unknown keys still show as a button (disabled, "Coming soon") until the tool exists.

## Teacher note wording (ELL and SPED)
- intro: one short sentence that introduces the problem ("We count on from 97. What comes after 99?").
- steps: 2 to 5 numbered steps, each one action, at most about 12 words, imperative, in the lesson's own math words (the vocab box and the sentence stem), the same term every time.
- Keep the existing notes (point, say, ell, tier2, watch, ...); intro, steps and tools come first.
