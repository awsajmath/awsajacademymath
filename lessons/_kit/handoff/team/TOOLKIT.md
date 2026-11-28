# Tool kit: how to build a tool on the "Touch + Context" shell (waves 1-4)

Wave 0 (branch `tools-w0`): the shared kit is in `lessons/player/tk/` and three tools are rebuilt on it (`numberline`, `bundles`, `decimalgrid`). This is the guide for the next waves (TOOL_AUDIT.md section 7). The design rules are in [../fable/TOOL_DESIGN.md](../fable/TOOL_DESIGN.md); the per-tool plans (gestures, bubbles, header, colour parts, help steps) are in [../fable/TOOL_AUDIT.md](../fable/TOOL_AUDIT.md) section 4. Read both before you start a tool.

## 1. Files and loading

| File | What |
|---|---|
| `lessons/player/tk/tk.js` | the shell: window chrome, header band, bubbles, keypad / digit picker / choice list, toasts, undo, saved state, ink, recolour, help + Show me, coach marks, keyboard, theme, settings rows, `AwsajTK.open` / `AwsajTK.mount` |
| `lessons/player/tk/tk.css` | every kit style; tokens on `.wy` (light) and `html[data-tk-theme="dark"] .wy` (dark) |
| `lessons/player/tk/<key>.js` | one tool def per file (`numberline.js`, `bundles.js`, `decimalgrid.js`) |
| `lessons/player/tools.js` (end) | `document.write`s `tk/tk.js` then each tool file, right after `tools2.js` and before `player.js` (so no lesson file changes) |
| `lessons/_kit/handoff/team/tests/tools_w0_test.js` | the acceptance tests (copy its part B function for a new tool) |

To add a tool: write `tk/<key>.js`, add it to the list in `tools.js` (the `['tk/tk.js', ...]` array), add its tests. Nothing in a lesson changes.

**The switch.** `AwsajTool.define(def)` wraps the old `LESSON_TOOLS_EXTRA[key]` (tools.js / tools2.js / tools3d.js / toolscol.js) so that `AwsajTK.wants(key)` picks the kit tool, else the old one. Tools that live in player.js's own `TOOLS` (like `numberline`, `hundred`, `tenframe`, `multchart`) need a one-line dispatch in player.js, as `numberline` has:

```js
numberline: ['📏 Number line', cfg => (window.AwsajTK && window.AwsajTK.wants('numberline')) ? window.AwsajTK.open('numberline', cfg) : numberLine(cfg)],
```

`wants(key)` is true when ⚙ **New tools (beta)** is on (localStorage `awsajPlayer:newTools`, default on) and the def does not set `beta: false`. Keep the old implementation until Tim retires it.

**Keys never change.** Keep the tool key, every set-up key (`cfg`) and the window id (`winId`, e.g. `p-nl` for the number line) so every lesson's `best`, support card and Tools row keeps working. Read the old implementation's cfg handling first and port it into `init(cfg)` line by line (aliases such as `mark` -> `marks`, `step: "1/4"` -> `den: 4`, `answers[i]` to the `?` marks in order, conversions like the decimal grid's hundredths counts).

## 2. A tool def

```js
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { esc, clamp, int, num, T, icon, NS, P2S, R2S, elC, ellipse, HELPBTN, svgPt, pt, size, grade, COLORS, LS, fracHTML } = TK.util;
  TK.define({
    key: 'tenframe', aliases: [], title: 'Ten frame', icon: '🔟', place: 'tab', kit: 'Counting',
    headH: 0,                                  // px above the picture for heading steppers (bundles: 84)
    winId: 'p-tenframe',                       // keep the old window id
    winW: (ctx, AW) => Math.min(800, AW * 0.5),// optional: the floating window's first width
    init(cfg, ctx) { return { n: clamp(int(cfg.count, 0), 0, 20) }; },   // the model from the problem's set-up: plain JSON
    col0: s => ({}),                           // empty colours (by stable part id)
    fix(ctx) {},                               // optional: repair a model read back from storage / undo
    load(ctx) {},                              // optional: first open on this problem (e.g. an older memory)
    read(ctx) { return [{ k: 'n', label: 'Counters', val: String(ctx.s.n), big: true }]; },  // header fields
    edit: { n: ctx => ({ title: 'How many? (0 to 20)', value: ctx.s.n, ok: v => v >= 0 && v <= 20 ? void (ctx.s.n = v) : false }) },
    settings: {},                              // range fields: buttons with data-f="name" in extras()
    extras(ctx) { return ''; },                // the mode switch / range fields (HTML) at the header's right
    headClick(ctx, button) {},                 // clicks on extras() buttons that are not data-f fields
    note(ctx) { return ''; },                  // optional one-line note under the header (HTML)
    answer(ctx, on) {},                        // optional: 👁 plays the model to its end (on) / back (off)
    summary(ctx) { return {}; },               // the state sent with 💬 feedback
    draw(ctx) { ctx.v.box.innerHTML = '<svg viewBox="0 0 600 300">...</svg>'; size(ctx, 600, 300); /* then apply ctx.s.col by id */ },
    parts: '[data-cell]',                      // tappable parts: focusable, magic-pen targets
    part: (ctx, el) => { const c = el.closest && el.closest('.wyt [data-cell]'); return c ? 'c' + c.dataset.cell : null; },
    partLabel: (ctx, el) => 'Box ' + (+el.dataset.cell + 1),
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol: (ctx, id, c) => { if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    tap(ctx, el, at) { /* open the part's bubble: ctx.bubble(at, () => ({ title, acts })) */ },
    mount(ctx) { /* pointer gestures on ctx.v.box; they call the same functions as the bubble actions */ },
    help: [{ demo: 'tap', say: 'Tap a box. A bubble shows what you can do.', show: ctx => ({ tap: true, pts: [P2S(ctx, 50, 50)] }) }],
    tips: ['Teacher tip ...'],
    coach: [{ at: ctx => R2S(ctx, 0, 0, 100, 100), say: 'Tap a box to see what you can do.', side: 'right' }, { /* the main gesture */ }, HELPBTN],
  });
})();
```

Rules the shell relies on:

- **The model is plain JSON** (`ctx.s`): numbers, strings, arrays, objects. The shell snapshots it for Undo (30 moves), Start again (the snapshot right after `init`), 👁 and saving. Never keep DOM nodes or functions in it. `s.rev` (shown values), `s.all` (👁), `s.col` (colours by part id) and `s.ink` (strokes) are the shell's; the tool reads them.
- **Change the model only inside `ctx.act(fn)`** (snapshot, run, redraw; return `false` to drop the snapshot) or in a bubble action's `run` (the shell wraps it in `act`). A gesture that changes many things in one drag calls `ctx.save()` once at its start, then `ctx.draw()`.
- **`draw(ctx)` redraws everything from `ctx.s`**: the SVG in `ctx.v.box`, then `size(ctx, W, H)` with its viewBox size (the shell fits the picture into the window, keeping its shape; never transform-scale it), then the colours by part id. Use the material tokens (`--stick`, `--grid-line`, `--jump`, ...) through CSS classes, never fixed UI colours; only the part colours and the materials the lessons fix (the decimal grid's #9ecbe8 / #f6c17a) are literal.
- **Part ids are stable** (`t3`, `c37`, `v300000000`, `j0`): the same part has the same id after any redraw, so a colour stays on it. When parts move (break, make, cut, join), move their colours too (colour follows the material: TOOL_DESIGN 5.1).
- **Parity**: every gesture that changes the model is also a bubble action, and the action's hint names the gesture ("Or drag it to the Ones"). Gestures act at once; a tap only opens the bubble (except `tapActs` parts: adding with nothing lost, like showing a "?" or the next jump).
- **Bubbles**: 2 to 4 actions, the most likely first with `pri: true`; every action has a `hint`; a disabled action has `dis: true` and a `why` (said as a toast when tapped); `colour: { get, set }` makes it the Colour ▸ action (the swatches are `def.swatches` or the 6 magic colours); `close: true` closes the bubble after it runs. The bubble stays open and repeats.
- **Header fields** come from `read(ctx)`: `{ k, label, val, html?, big?, small? }`. Hidden ("?") until `ctx.shown(k)`; a tap shows it; a tap on a shown field opens `edit[k](ctx)`: `{ title, value, ok(v), dot?, neg?, digits?, max?, choice?: [[value, label]], bad? }`. Put the limit in the title ("How many tens? (0 to 30)"). `ok` returns `false` to refuse (the toast says `bad`). `small` fields hide in a narrow window.
- **Words**: student words (help `say`, coach, bubble labels and hints, toasts, field labels) follow WORDBANK.md: present tense, imperative, at most 15 words, the tool's own nouns, US spelling. Teacher words go in `tips`.

## 3. The shell's API (`ctx`, one per open tool)

| | |
|---|---|
| `ctx.s`, `ctx.cfg`, `ctx.def`, `ctx.key` | the model, the problem's set-up, the def, the key it was opened with |
| `ctx.act(fn)`, `ctx.save()`, `ctx.undo()`, `ctx.reset()`, `ctx.draw()` | change / snapshot / undo / start again / redraw |
| `ctx.toast(msg)` | one short line at the bottom of the tool (`role=status`) |
| `ctx.bubble(at, specFn)` | open a bubble at a rect (`TK.util.pt(e)` for a pointer event); `specFn()` returns `{ title, acts }` or `null` to close |
| `ctx.shown(k)` | is value `k` shown (its own reveal, or 👁) |
| `ctx.sel` | the highlighted part, for `draw` (cleared when the bubble closes) |
| `ctx.toScreen(x, y)`, `TK.util.P2S / R2S / elC / elR / ellipse` | drawing units -> screen, for help Show me paths and coach targets |
| `ctx.partAt(el)`, `ctx.getColour(id)`, `ctx.setColour(id, c)` | the magic-pen bridge (magic.js calls these on `.wyt` elements) |
| `ctx.setZoom(z)`, `ctx.inkMode(on)`, `ctx.help(i)`, `ctx.coach(force)`, `ctx.summary()` | A− / A+, ✎, ?, tips, the feedback state |
| `ctx.close()` / `ctx.destroy()` | ✕ (keeps the values, clears the ink) / just unmount |
| `ctx.v.box`, `ctx.v.head`, `ctx.root`, `ctx.win` | the SVG box, the heading strip (`headH`), the tool root `.wyt`, the `.panel` when floating |

Global: `AwsajTK.open(key, cfg)` (floating window, replaces the open one keeping its place; no cfg twice = close), `AwsajTK.mount(key, container, cfg, { chrome: true })` (for the A+ deck: tab / band / split; `chrome` adds the tool's own ? ✎ 💬 A− A+ row), `AwsajTK.place(key)` (`tab | band | split | overlay`, from TOOL_AUDIT), `AwsajTK.wants(key)`, `AwsajTK.live()`, `AwsajTK.last`.

## 4. What every tool gets for free

- **Window chrome** (64 px bar, every control 56 px): icon + title, `?` (help), `✎` (ink), 🔍 ◫ ⇆ (dock.js), 💬, A− / A+, ✕. The floating window is placed beside or under the problem in view when there is room (it never moves, shrinks or clips the lesson), sized to the picture, resized with its ⇲ handle (redrawn, never scaled). Docked (◫ Side by side) it takes the column's width at 1:1 (dock.js asks `p._tkH(width)`).
- **Header band**: the value fields, the tool's extras, Undo, Start again, 👁 Show answer (hide goes back exactly). In a window under 1700 px the Undo / Start again labels hide; under 600 px (docked, a tab) the heading words, labels and `small` fields hide.
- **Recolour**: Colour ▸ in any bubble, 🪄 Colour parts in the ink bar, and the player's 🪄 magic pen over the window (magic.js asks the tool, so colours survive redraws). Colours are in the model (undo, saved, cleared by Start again).
- **Ink on the tool**: ✎ swaps the header for the ink bar (Pen, Highlighter, Eraser, 🪄 Colour parts, colour, Clear, Done). Strokes are stored in drawing units in `s.ink`, so they move and scale with the tool, are kept when the tool opens again on the same problem (and after a reload), and are cleared by Start again and ✕. The player's own pen / highlighter / eraser over a kit window draw into the tool's ink.
- **Help**: `?` popover (For students: 3-7 steps with a demo, Back / Show me / Next; For the teacher: tips + "Show the first-time tips again"). Demos: `tap drag circle paint colour field jump step ink`. Show me plays the step's `show(ctx)` path with a ghost finger (`{ pts: [[x, y], ...] }` in screen px, or `{ tap: true, pts: [p] }`); it never changes the tool.
- **Coach marks**: up to 3, one at a time, the first time a tool opens on a device (`awsajPlayer:coach:<key>`); ⚙ "Tool tips" on / off and "Show the tool tips again". Order: the main tap, the main gesture, `HELPBTN`. A tip stays while the tool is used; a press outside the tool (its title bar, the lesson, the feedback dialog) puts it away until the tool opens again (only Got it / Skip tips mark them done).
- **Remembering**: the problem's set-up -> the saved state for this lesson + problem + set-up (`awsajTK:s:<lesson>:<problem>:<key>:<cfg hash>`, every move) -> device preferences (`awsajTK:pref:<key>`: zoom, ink tool and colour) -> the def's defaults. Opened from the Tools menu (no set-up) the problem key is `menu`.
- **Keyboard**: Tab reaches the title bar, the header fields and every part (`parts` get `tabindex=0`, `role=button`, `aria-label` from `partLabel`); Enter / Space opens its bubble; arrows move in a bubble; Escape closes any popover; keypads take digits, ".", Backspace, Enter.
- **Theme**: ⚙ Tool colours Light / Dark / Like this device (`awsajPlayer:toolTheme`; the lesson stays light). Contrast fixes from TOOL_DESIGN 7.2 are in the tokens (`--q` #b45f0e light; dark ink on the dark green `--go`).
- **💬 feedback**: the player's feedback dialog with type `tool`, the tool key, the set-up, the problem and `summary(ctx)` as `toolState`.

## 5. Tests for a new tool (copy `bundlesB` / `gridB` / `lineB` in tools_w0_test.js)

Run `python3 -m http.server PORT` at the repo root (avoid ports 8765 / 8770 / 8791 / 28913 / 28771 and any port another session uses: check `curl localhost:PORT/lessons/player/tk/tk.js` returns 200 from your tree), then `node lessons/_kit/handoff/team/tests/tools_w0_test.js PORT [--shots]` (`ONLY=A,B,C` picks parts; `BV=1366-dark` one size and theme of part B; `BF=lineB` one tool). Add the tool's lessons to `LESSONS` (part A opens it from the guide on real lessons and checks the values loaded from the problem, the layout, the problem's place and the 56 px floor) and a part B function: every gesture and its bubble action give the same state; every bubble action has a hint; a disabled action toasts its reason; header ? -> shown -> keypad; 👁 show / hide restores; Undo; Start again; recolour by bubble and by 🪄 survives a redraw and a value change; the shared `common()` (help, Show me, A− / A+, ink, keyboard), `reopenInk`, `feedbackCheck`, `dockCheck`. Then run the existing suites: `besttools_test.js`, `fb2_feedback_test.js`, `pl1_player_test.js PORT` (it rewrites qa/pl1 screenshots: `git checkout -- lessons/_kit/handoff/team/qa/pl1/` unless you mean to update them).

## 6. Wave 0 notes (what the three tools keep from the old ones)

- **numberline** (`place: band`): every old set-up key (`from to step den decimals open labels marks mark jumps answer answers label`) plus a new optional `hide: [values]`. Jumps are shown one at a time (the faint next jump, the band above the line, or Next jump in the header); `"?"` jump sizes and marks are tapped to show; tapping a number opens its bubble (the old tool toggled its label: now "Show / Hide this number"). Labels thin out on crowded lines as before; fraction labels are stacked.
- **bundles** (`place: tab`): `tens`, `ones`, `hundreds` (the bucket shows when `hundreds` is set, when there are hundreds, or once a hundred is made). Limits 9 / 30 / 40 as before. Default with no set-up: 2 tens 4 ones.
- **decimalgrid** (`place: tab`): `grid`, `shaded`, `shaded2`, `show: "hidden"`. Keeps the hlfix behaviour: the switch at the top (Thousandths in G4-G5), inference from the problem when there is no `grid`, switching keeps the shading (a coarser grid rounds and says so), up to 3 wholes, "1 whole" ring, the lessons' blue / orange, and the old `awsajDecGrid:` memory (read on the first kit open, written on every change).

## 7. Known gaps after wave 0 (pick these up in wave 1)

- Gestures are written per tool in `mount(ctx)`; the declarative `gestures: [...]` list of TOOL_DESIGN 10.2 is not built yet (do it when the Counting kit's second tool, `pvchart` or `tenframe`, needs the same drag / ring code as bundles).
- The A+ deck (`lessons/player/aplus.js`, branch `aplus`) should call `AwsajTK.mount(key, box, cfg, { chrome: true })` for kit tools and `AwsajTK.place(key)` for where they go; the old tools still need the floating window.
- "Quick tap" (a per-tool teacher setting where a tap does the main action) is not built (TOOL_DESIGN 2.4, later).

## 8. Wave 0 test results (27 Nov 2026, `tools-w0`)

`tools_w0_test.js` 1,292 passed / 0 failed (part A 418 on 15 lessons PK-G5 at 1920 light and 1366 dark; parts B and C at 1920 and 1366, light and dark). Existing suites: `besttools_test.js` 284 / 0, `fb2_feedback_test.js` 263 / 0, `pl1_player_test.js` all pass. Screenshots: `qa/tools-w0/` (jpg, deviceScaleFactor 1).

## 9. Wave 2: early years, money and time (branch `tools-w2`)

Tools (TOOL_AUDIT.md section 7, wave 2, plus `calendar` from the Time family): `counters`, `numbertrack`, `grid` (+ `areatiles`), `coins` (+ `money`), `clock`, `cube` (+ `cubes`), `objects`, `dotcards` (+ `dots` with a number), `hundred`, `compare`, `fingers`, `calendar`. One file each in `lessons/player/tk/`, shared helpers in `tk/w2.js` + `tk/w2.css` (arrows whose head tip is exactly the line's end point, the picture counters' pictures from tools2.js `ICON`, Qatari money words by grade, Colour ▸, the +/− heading). Loaded by the wave 2 line in tools.js; the player.js tools (`counters`, `cube`, `cubes`, `grid`, `areatiles`, `hundred`) call `AwsajTK.open` when ⚙ "New tools (beta)" is on, like `tenframe` / `multchart`.

- Every set-up key the lessons use still works (checked by `tools_w2_test.js` part K against `lessons/_kit/defs`); `areatiles` now also reads `w` / `h` as cols / rows (old tool too).
- `counters` and `cube` were pieces on the slide; they are now mats in a window (beta off keeps the pieces). `grid` and `dots` with no set-up stay the slide's background paper toggle.
- Picture checks in the tests: arrow heads at the end of their lines (number track hops, 100 square jumps, the clock's time line), clock hands never over a number (the minute hand stops inside the ring of numbers, numbers drawn on top), coin / note amounts at least 13 px tall, pictures at least 40 px.
- Not done: `rod`, `flat` (to become presets of the planned `base10` mat); `timer` (classroom timer, wave 4); `timeline`, `countmat`, `partmat`, `matchline` (planned, not built); `dice`, `rekenrek`, `numcards` (Number and counting family, waves 3-4).

`tools_w2_test.js` (28 Nov 2026): 2,677 passed / 0 failed (A real lessons at 1920 light, 1366 dark, 1160 light; K 56 set-ups; B every tool at 1920 light and 1366 dark; C beta off, tips, mount, 1160 dark). Re-run: `tools_w0` 1,308 / 0, `tools_w1a` 2,428 / 0, `tools_w1b` 1,334 / 0, `pl1_player_test` all pass; `besttools_test` 80 / 22 failing exactly as on `drafts-w09` before this branch (its "other" lessons now have best tools, so the "falls back to Tools" checks are out of date). Screenshots: `qa/tools_w2/`.

## 10. Planned tools, batch C: geoboard, paperfold, partition, matchline (branch `planned-c`)

New keys (no old tool): each file in `lessons/player/tk/` defines the kit tool and adds its key to `LESSON_TOOLS_EXTRA`, so best-tools rows, support cards and the Tools menu open the real tool (no more "coming soon"), with ⚙ New tools on or off. Shared helpers in `tk/pc.js` + `tk/pc.css` (fraction words, stacked fractions in SVG, polygon area / crossing, the extra pictures matchline needs). One loader line in `tools.js`. `tools_catalog.py` lists them as built (A+ places: geoboard and partition split, paperfold and matchline tab: the strip and its header need more height than a band); its sync check now also reads `lessons/player/tk/*.js`.

Every set-up shape the lessons use (scanned from `lessons/_kit/defs`: 854 geoboard, 720 paperfold, 338 partition, 212 matchline set-ups) and how it is read:

| Tool | Keys used by lessons | Reading |
|---|---|---|
| `geoboard` | `size` 4-11, `shapes` (0-3 shapes, 3 to 12 pegs each, incl. the G1 plus shape and concave stars), `show` (`sides`, `vertices`, `area`, `perimeter`, `angles`); spec also `copy` | Pegs are `[column, row]` from the TOP-LEFT peg (row 0 at the top: `[[2,0],[4,1],[3,3],[1,3],[0,1]]` is an upright pentagon). The board grows to fit the shapes (3 to 11). Each shape is a band in its own colour; `show` picks the header counts (default sides + vertices), each "?" until tapped; the header counts the band tapped last. Corners on a straight side do not count; self-crossing bands say "Sides cross"; a half square of area shows as a stacked half. |
| `paperfold` | `shape` strip / square, `parts` 2-28, `shade` 0-16, `line`, `folds` (`["half","half"]`, `["half"]`), `refold`, `cols` `rows` `shadeCols` `shadeRows` | Strip with `parts`: opens creased into that many equal parts, the first `shade` shaded (the problem's numbers); "Flat paper again" starts the folding from scratch. `folds`: opens flat; 👁 plays the folds. `line`: the opened strip sits on a 0 to 1 line, creases become marks (0, stacked fractions, 1). Square with `folds` (a PK lesson): opens flat, 👁 plays the folds one way then the other. Square with `parts`: folded both ways where possible (2 = 2×1, 4 = 2×2, 6 = 3×2, 8 = 4×2, 9 = 3×3, 12 = 4×3, 16 = 4×4, else n columns); `cols`/`shadeCols` shade columns orange, `rows`/`shadeRows` rows blue; the header gives one way, the other way (reduced) and both (out of all the parts, e.g. 6 twentieths). `refold` needs nothing: "Fold it in half again" is always in the part bubble. Up to 30 strip parts, 12 × 12 square parts. |
| `partition` | `shape` rectangle / circle / square / triangle / hexagon / pentagon, `parts` 2-12, `shade`, `ways` 2-3, `unequal`, `cut` "line" / "triangle", `label` only | `ways`: that many copies side by side, each cut a different exact way (strips, the other strips, a grid, corner to corner; sectors turned; a triangle from its top corner or from its inside centre; regular shapes from the centre at a corner or a side). `unequal`: a non-example (same cut, unequal) first, then the equal one. `cut: "triangle"` puts corner-to-corner first. A set-up with only a `label` shows halves: unequal beside equal. Cut lines drag and snap to equal within 3% (✂ Free cut turns snapping off). "Equal?" under each shape is tapped to check; then a bar shows each part's size. Fraction labels only on equal parts. |
| `matchline` | `a` 0-20, `b` 0-20 or `"?"`, `kind_a` / `kind_b` (apple, counter, cube, teddy, ball, star, car, cookie, cup, balloon, sweet, fish, banana, bun), `spread` even / tricky, `mode` objects / towers / lengths | objects: two rows, drag a line from one to a partner (one to one: a new line replaces any line at either end); leftovers glow once the smaller row is all matched; tricky spreads the smaller row wider. `b: "?"` starts the bottom row empty (students build it). towers: two cube towers, tricky stands the right one on a step ("Line up the bottoms", or drag a tower). lengths: the pictures packed end to end, tricky starts the bottom row 2 along. Header: which has more / taller / longer (?), then each count. |

Not done: paperfold `cut` (cut on the folds into loose pieces) and diagonal folds (in the catalog's planned keys, no lesson uses them); geoboard "parallel sides" marks; matchline "Show answer" only reveals the header values and the sentence (it does not draw the lines). `TOOLS_SPEC.md` is not updated.

`tools_planned_c_test.js` (28 Nov 2026): 1,728 passed / 0 failed (A 9 real lessons per tool at 1920 light, 1366 dark, 1160 light; K 70 set-ups; B every tool at 1920 light and 1366 dark; C beta off, tips, mount, 1160 light and dark; P the A+ layout at 1920 light and 1366 dark). Re-run: `tools_w0` 1,308 / 0, `tools_w1a` 2,428 / 0, `tools_w1b` 1,334 / 0, `tools_w2` (ONLY=A) 681 / 0, `besttools_test` 266 / 0, `pl1_player_test` all pass, `aplus_test --quick` 4,598 / 0. Screenshots: `qa/planned_c/`.
