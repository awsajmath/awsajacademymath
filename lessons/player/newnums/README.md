# New numbers in the slide: how to write a kit

Easier, Same and Harder on a problem change the numbers **in the slide itself** (`../newnums.js`). Grade 3 facts are built into `newnums.js`.
Every other kind of problem has a kit here, one file each. `KIT_OF` in `newnums.js` says which kit knows a problem type (`regen_matches.json`).

## A kit

```js
(function (reg) { if (typeof module !== 'undefined' && module.exports) module.exports = reg; else reg(window.AwsajNewNums.core); })(function (C) {
  C.kit('place', { read(at) { ... return D or null }, make(D, lv) { ... return p or null } });
});
```

**read(at)** gets the lesson's own problem: `{ slug, q, type, params, grade, kind: 'slide' | 'cell', blocks: [{ tag, cls, html }], ans, warm, note, intro }`.
It returns null unless it understands EVERY word, number, box, choice and picture of the problem, and the rule filled with the lesson's own numbers gives exactly the lesson's problem and answer. Never guess: a problem that is not taken keeps the old window, which is safe.
D needs `lv` (its level now), `lo`, `hi` (whole numbers, inside what is right for the grade), `key` (its numbers), `harder` (a number: how hard the lesson's own problem is).

**make(D, lv)** gives a new problem at a level (null = try again, 120 tries):
- `key`, `harder` (same scale as D.harder; must go up with the level),
- `blocks`: one entry per block, the new inner HTML, null = it stays. Same words, same look, same kind of picture; only the numbers and what follows from them change. Pictures are redrawn from the lesson's own SVG (same colors, sizes and line widths). Words must agree with the new numbers (1 ten, 2 tens; a or an).
- `answers`: the answer strings, in order; `answerHTML` when they need HTML (a stacked fraction),
- `marks` (slides only, for Show answer): `{ v: [value of each box that is not a .jbox/.sbox with data-an, in order], pick: [places of the right choices, from 0], pic: { m: marks, n, u } }`. Boxes with `data-an` fill in by themselves (`C.boxHTML(token, value)`),
- `ansBlocks`: only when the "answers" slide shows the problem in other blocks than the slide does,
- `goal`, `eqs` (whole true sentences), `plain` (one line for lists), `tools: { best, hands, see }` (tool set-ups with the new numbers, in the same form as the lesson's own `data-best` / `data-tools`),
- `talk`: `{ intro, point, steps[], idea, last, ask, no, fix, tier, why, hands[], draw[], show: [[words, picture]] }`.
  `idea` and `last` are the Class echo: chunks split by ` / `, at most 7 words each, `*bold idea words*`, `[answer]` = blank until Show answer. `no` starts with "Writes". `show` = the Show me steps; a picture is `['eq', ...]` lines, or a Steps picture (`{ k: 'line', lo, hi, step, jumps }`, see `../probsteps.js`), the last step gives the whole answer ("So 73 rounds to 70.").

Words: short, plain, US English, for students learning English and SPED students. No dashes as punctuation, no arrows, no jokes or rhymes. Mathematically exact.

## Geometry

`geometry.js` makes no problems itself: it puts a whole new problem from `lessons/regen/strands/geometry*.js` in the places of the slide (words, picture, boxes, choices). A kit can have `load(dir)`: it runs once before the buttons are made; geometry loads its makers there, only on pages with a geometry problem.

## Show answer finishes the picture

`finish.js` runs after every kit. It draws what the picture still needs (jumps, counters, the number on a bar, crosses, equal shares) as `<g class="nqa">`, which shows only with the answer, and turns a lone `?` into its number. It tries other numbers when these can't be finished, and `leave(D)` sends a problem to the window when nobody can finish its picture for the teacher. A kit that finishes its own picture gives `marks.pic`, and is left alone.
`newnums.js` also drops numbers that make "1 cubes" or "a fourths".

## Check it

- `node lessons/_kit/handoff/team/tests/dump_problems.js` writes every matched problem (what `at` is) to a folder.
- `node lessons/_kit/handoff/team/tests/kit_check.js KIT FOLDER [how many to print] [type]`: makes 4 problems per level for each, checks sums, words, echo length. `-1` lists what is not taken.
- `KIT=place node lessons/_kit/handoff/team/tests/new_nums_test.js PORT 25 1 SHOTS_DIR` in the real player: 25 random problems.
