# New tools and tool modes: handoff (13 Dec 2026)

Tim moved the 5 new tools and the 9 tool modes to his other account (13 Dec). This page covers what they are, what is already done, and how a tool plugs into the kit.

## Tim's rules for this work
- **Mockups first, then ask.** Show before (today's coming-soon chip or tool) and after, side by side. Ask one decision card at a time with options and a recommendation. Build only after Tim picks.
- **Design advisor:** Tim wants Fable 5.2 (`claude-fable-5-2`) as the designer advisor and reviewer on tool design.
- **Effort:** start at medium. If the quality falls short, move to higher Opus effort (high, then extra high). Never max.
- **Tool design:** smooth, with layouts and graphics that work well. Easy, 1 to 3 steps. Mostly touch (tap or drag), not many buttons. Fluid and intuitive. Answers in blue. Number line jumps bounce (tk/hop.js).
- Student-friendly and uncluttered, with large visuals and clear teaching for ELL and SPED students. The maths must be correct. Class echo uses plain wording, no rhymes.

## The work
Counts are the number of lesson set-ups (data-best rows). Full set-ups and examples are in `map.json` (the `/tmp/m18/alias` scratch copy is gone; regenerate it with `handoff/tool-demos/analyze.py`). Verdicts and reasons are in `SWAPS.md`.

### 5 new tools
| Tool | Keys | Set-ups | Notes |
|---|---|---|---|
| Order cards | sequencecards, seqcards, sequence | 77 + 59 + 9 | Mockups done: `/mnt/project-files/m18-tools/mockups/ordercards-A-show-me.png` and `ordercards-A-try-it-B-and-days.png`. The card (A: big cards in a row, recommended; B: a list top to bottom) was asked 11 Dec and is still waiting on Tim. seqcards covers days and months, a marker, ask before/after, and counting. sequence is Pre-K picture pairs. Generator script was `/tmp/m18/mock/order/gen.js` (scratch, gone). |
| Position scene | placescene | 96 | SWAPS.md calls it a mode of `position` (today only "thing vs table"). It needs other references, left/right and maps. |
| Write a number | numeralwrite | 49 | Trace or write a numeral. Nothing takes it today. |
| Expression steps | expression | 12 | Order of operations, one step at a time. |
| Roman numerals | (no key yet) | - | Lessons: g2-roman-numerals-to-12, g3-roman-numerals, g4-roman-numerals-to-1000 (defs in `lessons/_kit/defs/`). |

### 9 modes (new code inside an existing tool)
| Key | Set-ups | Home tool | What is missing |
|---|---|---|---|
| shapehunt | 120 | shapes3d | Real-object pictures and an overlay. |
| pour, pourfill | 118 + 19 | jug | Big/small compare, scoops, fill with cups. |
| pvslide | 94 | pvchart | The × / ÷ 10 slide. |
| actionpattern | 78 | patternmaker | Clap and stamp pictures. |
| topview | 74 | gridmap | Side view. |
| equationbalance | 41 | scale | Numbers on the pans; more than 6 things a pan. |
| shapepicture | 29 | shapes2d | Picture presets, copy and spot modes. |
| linegraph | 24 | coordgrid | A joining line and the axis step. |

### Waiting on these tools
Part B's ★ fixes (PR 41, branch claude/project-thread-z396s5) hold 36 problems for new models: expression 19, sequencecards 10, venn 1, plus 6 with no model yet. They are in `lessons/_kit/best_fixes_pending.json` on that branch. When a tool is built, move its rows into `best_fixes.json`.

## How a tool plugs into the kit
- **One file per tool:** `lessons/player/tk/<tool>.js` calls `TK.define(def)`. Copy the closest built tool. `storymat.js` is the newest full example (scene, tabs, tap to move, Show me, Try it, verbs).
- **Loading:** add the file to `lessons/player/tools.js`. A tool that uses `AwsajP1` (pictures) must load in the p1 wave, after `tk/p1.js`. Otherwise `define` never runs.
- **Chip:** `window.LESSON_TOOLS_EXTRA = { key: ['🐸 Name', c => TK.open(key, c)] }`. player.js reads it as TOOLS.
- **Old key to a built tool:** `SWAP` / `toolSwap` in `lessons/player/player.js` turns a coming-soon key into a built tool at run time (cfg mapping, plus a test for what the target can show). Add a row to `SWAPS.md` too.
- **Show me (tk.js):** `def.demo(ctx, P)` returns `{ eq(done), steps: [{ say, run(S), anim(ctx) }], opt, hint, hidden }`, or null when it has no plan for the problem.
  - P = `{ text, ex, exA, ans, gives, grade }`. exA is a missing first number ("? × 2 = 14").
  - Steps apply from `ctx.start`. The last step lands on the answer in blue. Use 2 to 6 steps.
  - `TK.EQ` (g, a, op, why, echo, b, end) draws the equation strip, the Why line and the Class echo.
  - `plan.hint` is a one-line Try it hint. `plan.hidden === false` skips the "answer hidden" toast.
- **Set-up from the problem:** `def.fromSum(cfg, ex)` builds a set-up from the problem's sum. `def.fromProb(cfg, P)` builds one from its words (Area tiles uses it). Both run at Load.
- **One window for two keys:** `def.redirect(cfg, probInfo)` sends one key's window to another tool (Share and group uses it).
- **Steps without a plan:** `def.steps(ctx)` gives `[{ say, run, hi }]`. The bar now has Next step and Play steps (PR 75).
- **Answers:** `def.hideAnswer(cfg, A)` turns the answer into a "?". `def.shows(ctx)` lists what the model shows, for the touch test.
- **Hops:** `AwsajHop.play(svg, hops) -> { stop, done }` (tk/hop.js). Keep this API stable, because the Steps code uses it.

## Tests
- `lessons/_kit/handoff/team/tests/tools_touch_test.js`: add a PROB line for the new key. It needs static servers on 8977 and 8991. Run it in `ONLY=key1,key2` chunks of under 10 minutes.
- Before going live, run the full test list in `handoff/NEXT_SESSION.md`.

## File ownership
| Files | Owner |
|---|---|
| New tool files (`tk/<new>.js`), mode code inside jug, pvchart, patternmaker, gridmap, scale, shapes2d, shapes3d, coordgrid, position | Tim's other account |
| `tk/tk.js` (the frame, Show me, step bar), `tk/tk.css`, `aplus.js` (panel and Aa size), `multchart.js` (colorful times chart), `base10.js` | This project's thread "Build best-tool demos and missing tools" (PR 75, branch claude/project-thread-7gvykh) |
| Old-look redesigns (tenframe, barmodel, pvchart demo, equalgroups, grid) | This project's thread "Streamline tools and redesign weak ones" / audit thread |
| `lessons/player/probsteps.js` | Steps work. Do not edit. |

To change tk.js, ask this project's demos thread first, or send a small PR on top of PR 75.
