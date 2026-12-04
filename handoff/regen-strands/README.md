# Regenerate strands: plug-in contract

Branch `regen-strands`. The CPV engine (`lessons/regen/regen.js`) is owned by `regen-engine-2`; the only edit here (coordinator decision, 4 Dec) is `finish()` using `meta.answerText` for `p.answer` and the key, plus `canEasier()` (same code as `regen-engine-2`) and `canHarder()`.
Each strand adds its own files; the shared runner, coverage script and demo pick them up automatically.

| File | Owner | What |
|---|---|---|
| `lessons/regen/strands/<name>.js` | each strand | registers the strand's types |
| `lessons/regen/strands/<name>_test.js` | each strand | independent solvers for those types |
| `lessons/regen/strands/<name>_rules.json` | each strand | coverage rules |
| `lessons/regen/strands_test.js` | shared | the runner: `node lessons/regen/strands_test.js 60 [name]` |
| `lessons/regen/coverage_strands.py` | shared | `python3 lessons/regen/coverage_strands.py --json handoff/regen-strands/coverage.json` |
| `lessons/regen/demo_strands.html` | shared | demo page; loads `regen.js`, then `strands/addsub.js`, `multdiv.js`, `fractions.js` (missing files are skipped) |

Names in use: `addsub` (Addition and Subtraction), `multdiv` (Multiplication and Division), `fractions`.
**Type names must be unique across all strands**: prefix them with the strand name (`addsub_facts`, `multdiv_array`, `fractions_shade` ...).

## 1. A strand file: `lessons/regen/strands/<name>.js`

Works in node and in the browser. Template:

```js
(function (root) {
  'use strict';
  var Regen = (typeof module !== 'undefined' && module.exports) ? require('../regen.js') : root.Regen;
  var K = Regen.kit; // ri, pick, shuffle, mulberry, fmt, fmtDec, answerFrom, svgWrap, blocks, counters, tenFrames, rowsOf,
                     // numberLine, hopsChart, pvChart, track, sideBySide, storyName, NAMES, OBJECTS, gi, nd, digitAt, randD ...
  Regen.register('addsub_example', {
    label: 'Add within 10',             // shown in menus
    grades: ['K', 'G1'],                // grades this type is offered for
    defaults: { K: 1, G1: 3 },          // Same tier per grade: an index, or an object matched against tier fields
    tiers: function (P) { return [{ hi: 5, simple: 1 }, { hi: 10, simple: 1 }, { hi: 20 }]; },  // easy to hard
    defaultTier: function (P, list) { return 1; },   // optional, instead of defaults
    pick: function (r, tier, P) { return { a: .., b: .. }; },  // seeded r(): use K.ri(r, lo, hi), K.pick(r, arr)
    build: function (v, P) {            // v = values from pick (or the lesson's own values for Original)
      return {
        prompt: 'How many in all?', story: P.story ? '...' : '', frame: '3 + 4 = []', picture: '<svg ...>', focus: '',
        ans: ['7'],                     // one string per answer box, formatted ('1,250', '0.47', '<')
        join: ', ',                     // how ans are joined into p.answer (optional)
        leak: '',                       // 'joined': only the whole joined answer counts as a leak
        steps: [{ text, change, say }], // 2 to 6; text <= 12 words; the last change contains the last answer
        mistake: '6 = counted one less.',
        meta: { ..., format: 'number' } // see answer formats
      };
    },
    demo: [ { label: 'K, add within 10', params: { grade: 'K', tier: 1 }, values: { a: 3, b: 4 },
              src: 'KG · Addition - add together · We Do 2 (exact)' } ]  // optional: lesson problems for the demo
  });
  if (typeof module !== 'undefined' && module.exports) module.exports = { strand: '<name>' };
})(typeof window !== 'undefined' ? window : this);
```

Engine rules that apply to every type (from `regen.js`):
- **Easier** = nearest lower tier with `simple: 1`; **Harder** = next tier (next non-simple tier if Same is not simple). A default Same tier is never the lowest one.
- A problem is thrown away and made again if its answer appears in the student text (story, prompt, frame, picture text). Use `leak: 'joined'` when single digits of the answer are bound to appear (fractions, lists).
- Stories (`P.story` is true for generated problems, false for Original): **Qatar names and Qatar settings, US spelling** (Tim, decided). Use `K.storyName(r)` or `K.NAMES`; a solver module can add more names in `names`.
- Wording: beginning-level English, present tense, the same question verbs every time; no em dashes; "assessment" never "test"; "instructional assistant" never "TA".

### Answer formats
- `ans` strings go through `K.answerFrom`: one joined digit box per string. Commas (`'1,250'`) and decimal points (`'0.47'`, circles between every pair of digit spaces) are kept in the box description. `'<' '>' '='` make a symbol box.
- **Fractions:** `ans: [numerator, denominator]` with `meta.format: 'fraction'`, or `ans: [whole, numerator, denominator]` with `meta.format: 'mixed'`. The demo draws the denominator box under the numerator box with a bar (provisional look, mockups pending Tim). Use `join: '/'` (and `' '` before the whole for mixed if you like) and `leak: 'joined'`.
- Negative numbers are not supported by the box format (a `-` would be counted as a digit). Put the sign in the frame.
- Frames: `[]` marks where the answer boxes sit. One `[]` = all answer boxes there; several `[]` = one per box, in order. Write fractions in frames and prompts as `3/4`; the demo draws them stacked.
- `meta.join`: the sign drawn between several boxes in the demo (`'+'`, `','`); default `+` if `p.answer` has ` + `, else `,`.

### Pictures
- Use the site's model colors and styles (`lessons/_kit/model_colors.py`, `svg.py`). The kit's blocks (flats `#8cc63f`, rods `#f2c300`, cubes `#d62828`), counters and ten frames are what the CPV checker counts.
- **Every picture must match its numbers and the solver must count it.** Wrap parts of a picture in `<g data-part="NAME">...</g>` so a solver can count each part (`H.part(svg, 'NAME')`).

## 2. A solver module: `lessons/regen/strands/<name>_test.js`

```js
module.exports = {
  strand: '<name>',
  solve: {                            // one solver per registered type (the runner fails a type with none)
    addsub_example(p, H) {            // p = the generated problem; H = helpers
      const m = /^(\d+) \+ (\d+) = \[\]$/.exec(p.frame), a = +m[1], b = +m[2];
      H.ok(H.countObjects(p.picture) === a + b, 'addsub_example: picture shows both parts');
      return { answer: [String(a + b)],   // display strings, one per box ('1,250', '0.47', '<')
               score: [a + b > 10 ? 1 : 0, a + b] };  // difficulty tuple: Easier < Same < Harder, compared left to right
    }
  },
  params: { addsub_example: [{}, { op: '-' }] },   // param sets to sweep (default [{}]); add grades: ['G1'] to limit
  pages: [[[{ type: 'addsub_example', params: { grade: 'K' } }], { count: 8, level: 'mixed' }]],  // practice pages to check
  leak: { addsub_example(p, text, H) { return false; } },  // optional: your own leak test (true = leaks)
  names: [],                          // optional: extra checked names allowed in stories
  extra(H, runs) { }                  // optional: any other checks, with H.ok(cond, what)
};
```

`H` = `{ ok, num, digits, fmt, svgTexts, countFill, readBlocks, countObjects, part, lt, R }` (`R` is the engine).
Solvers must work the answer out from `p.prompt`, `p.frame`, `p.story` and `p.picture` only, never from `p.values` or `p.meta`.

The runner then checks, for every type, grade and param set, `runs` codes at Easier, Same and Harder:
answer = solver's answer; one box space per digit; commas; decimal circles only for decimals and in the right place;
box size for the grade; no answer on the student page; 2 to 6 short steps with Say lines, the last one giving the answer;
wording (US spelling, no em dashes, no "test" or "TA"); stories use a checked Qatar name; same code gives the same problem;
20 codes give at least 3 problems; Easier < Same < Harder on the solver's score; the example twin; each `demo` Original;
the practice pages (count, no duplicates, key matches, same code same page); speed.
`node lessons/regen/strands_test.js 60` must show **0 failed** before a push.

## 3. A rules file: `lessons/regen/strands/<name>_rules.json`

```json
{ "strand": "addition-subtraction",
  "not_yet": "regex for problems that never match (word problems, reasoning, drawing ...)",
  "rules": [ { "type": "addsub_example", "pattern": "regex on the problem text", "grades": "K G1" } ] }
```
`strand` is the strand id in `lessons/intervention/pathways.json`. The first rule whose pattern matches AND whose `grades`
include the problem's grade wins (a rule for other grades is skipped); case-insensitive; no rule = "not yet". The problem text is the prompt and the work text, with SVG replaced by `[PIC]` (same as `coverage.py`).
Run `python3 lessons/regen/coverage_strands.py --samples 40` to see unmatched problems.
