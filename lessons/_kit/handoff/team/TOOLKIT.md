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

## 10. Planned tools, part 1: base10, fractionstrips, countmat (branch `planned-1`)

These are the three model tools from `../fable/TOOL_SPECS.md` (sections 3.1 to 3.3), now built on the kit: `lessons/player/tk/base10.js`, `fractionstrips.js` and `countmat.js`. Shared helpers and styles are in `tk/p1.js` and `tk/p1.css`: English number words and speech, the names of fraction parts, and the counting mat's pictures.

**How they reach the lessons**
- They are new keys with no old tool behind them. Each file registers itself in `LESSON_TOOLS_EXTRA`, so they open the kit tool even when "New tools (beta)" is off.
- Every best-tools row and support card that already named them now opens the real tool. The player shows a grey "coming soon" chip only for keys it does not know.
- `tools_catalog.py` moves them from PLANNED to EXISTING and now also scans `tk/*.js` when it checks which keys the player registers.
- A+ places: base10 opens in split, fractionstrips in band, countmat in a tab.

**Setups.** Every setup shape the lessons use (scanned from `lessons/_kit/defs`) works.

`base10` (3,173 uses):
- Shapes: `{a, op}` and `{a, b, op}`, with or without `cols`, `answer` and `whole`.
- `op`: show, + or −. Show with `b` compares the two numbers.
- Whole numbers up to 4 digits; the thousands place uses thousands cubes.
- Decimals: a flat is 1 whole with `whole: "flat"`, or for any decimal with no `whole`.
- Decimals with 3 places, or `whole: "cube"` with a decimal: the thousands cube is 1 whole.
- Meanings I added where the spec is silent:
  - `cols` is the smallest set of places. A place the number or the sum needs is added; the lessons contain `{a: 100, cols: ["T","O"]}`.
  - `whole: "flat"` with whole numbers below Grade 4 gives whole-number blocks and a note.
  - A `"?"` for a or b is worked out from `answer`.

`fractionstrips` (1,157 uses):
- Shapes: `{dens}`, with or without `shade` and `line`.
- Meanings I added where the spec is silent:
  - An improper or mixed `line` ("7/4", "2 3/4", "7 5/8", "107/10") makes the wall that many wholes long, up to 12. Parts too thin to label lose their labels.
  - If no strip has a part end at the `line`, a strip for the line's own fraction is added.
  - In `pieces`, "9/12" means 9 pieces of 1 twelfth.

`countmat` (583 uses):
- Shapes: `{n, kind, layout}`, plus `target` (count out onto a plate) and `done_side`.
- n runs from 0 to 27, and the lessons use 42 different picture words. An unknown word is drawn as a counter.

**Gaps**
- The written column beside base10 is the tool's own compact version, not the `column` tool driven step by step.
- Not built yet: the `rod`, `cube`, `flat` and `fractionbar` aliases that would open the new tools, and countmat's "which number" mode.
- At 1366 with the guide open, the counting-mat pictures are about 56–60 px wide. The spec asks for at least 80 px; they reach about 90 px at 1920.

**Test results (28 Nov 2026), run after merging `drafts-w09`**

| Suite | Passed | Failed |
|---|---|---|
| `tools_planned1_test.js` (A: 12 real lessons per tool at 1920/1366/1160; K: 40 setups; B: every gesture; C: beta off, tips, mount) | 1,262 | 0 |
| `besttools_test.js` | 266 | 0 |
| `tools_w0` (part A) | 434 | 0 |
| `tools_w1a` (part A) | 524 | 0 |
| `tools_w1b` (part A) | 538 | 0 |
| `tools_w2` (part A) | 681 | 0 |
| `pl1_player_test.js` | all pass | 0 |
| `aplus_test.js --quick` | 4,598 | 0 |

Screenshots are in `qa/planned1/`.
## 11. Wave 4: data, rule and classroom tools (branch `tools-w4`)

Tools (TOOL_AUDIT.md section 7, wave 4; `calendar` was done in wave 2): `dice`, `position`, `tally`, `lineplot`, `ruletable`, `functionmachine`, `factorpairs`, `sorter`, `barchart` (+ `bargraph`, `pictogram`, `picturegraph` as aliases: the picture keys open in Pictures mode, titled Picture graph), `turns`, `volume`, `timer`. One file each in `lessons/player/tk/`, shared helpers in `tk/w4.js` + `tk/w4.css` (an arc arrow whose head tip is exactly the arc's end, text that fits a width with stacked fractions, the rule parser / inverse of tools2.js). Loaded by the wave 4 line in tools.js. `volume` lives in tools3d.js (loaded after the kit) and `timer` in player.js, so both call `AwsajTK.open` themselves when ⚙ "New tools (beta)" is on. tools2.js now also exports `charSVG, PIC, quarters, dirOf, turnName, wayWord, PIPS, niceStep, listOf` (additive).

| Tool | Direct touch | Bubble (tap a part) | Header |
|---|---|---|---|
| dice | flick a dice = roll | dice: roll, one more, dots / numbers, colour; mat: roll both, doubles, add / take a dice | each dice · total (?) ; 1 dice / 2 dice, sides |
| position | drag the picture to a place (settles on the nearest) | picture: on / under / next to, colour; place: put it here, say it, hide the word; table: colour | the position word (? with `hide`) ; picture |
| tally | tap a row = add a mark (the tally move); drag a mark off = take 1 | row: add, take 1, hide the count, colour | total (one row: how many) ; Tally marks / Numbers |
| lineplot | tap above a number = add an X; drag an X off = take 1 | column: take 1, add, show the count, colour | from · to · parts in 1 · X marks · the most (?, stacked) |
| ruletable | drag an In number into the rule = show its Out | cell: hide, next, add a column, colour; rule: show / hide, next, colour | rule (? with `hideRule`; choice list) ; Next ▶ |
| functionmachine | drag In into a machine (Out shows); drag Out back = run it backwards | In / Out: put it in, change it, colour; machine: hide the rule, change it, add / take a machine, colour | In · each rule · Out (?) |
| factorpairs | drag the array's corner = more / fewer rows (equal rows show their pair) | pair: build, turn, hide, colour; array: 1 more / less row, turn, colour | number · rows · pairs (?) |
| sorter | drag a card into a box (or back to the pile) | card: move to …, back to the pile, colour; box: count, empty, colour | sorted · right (?: marks each card) ; 👁 sorts them all |
| barchart | drag a bar's top (a picture row's end) | bar: compare (2 bars: difference in the header), show its number / hide a ? bar, colour; graph: show numbers, all to 0, bars / pictures | total (?) · how many more (?) · scale step / key ; Bars / Pictures |
| turns | drag the picture round (settles on a quarter turn; the turn animates) | dot on the circle: turn clockwise / counterclockwise to face it; picture: quarter, half, quarter back, back to start | start · it faces · the turn (? with `hide`) ; ▶ Show the turn |
| volume | drag up / down on the cubes = build / take off a layer; sideways = turn | layer: count, take off, build, colour; edge: 1 more / less, hide; cuboid: turn, build all, take all off | length · width · height · volume (?) · cubes so far |
| timer | drag the dial's handle = set the time | start / pause, back to the start time, 1 more minute, colour | minutes · seconds · time left |

- Every set-up key the lessons use still works (checked by `tools_w4_test.js` part K against real set-ups from `lessons/_kit/defs`), including `"?"` In / Out / rules / bars / edges worked out (`answer`, `answers`, the inverse rule, `volume` ÷ the other edges). New optional keys: `timer` `minutes` / `seconds` (a `label` "Timer: 2 minutes" sets 2).
- Picture checks in the tests: arrow heads at the end of their lines (line plot axis, rule table and machine arrows, the turn arc), dice / tally pictures / picture-graph pictures / the position picture at least 40 px, every svg label inside the picture and at least 11 px tall (graph scale, names, axis titles; part K on every set-up).
- Not done: volume's `capacity` jug (no lesson uses it; the old tool keeps it with beta off); 3 dice (the old tool had at most 2). Left to wave 3 (branch `tools-w3`): convert, fractionlines, shapes3d, ruler, mixedfrac (+fractioncircles), angle (+protractor), jug, numcards, rekenrek, patternmaker, unitmeasure, datatable, scale (+balance), gridmap (+coordgrid), patternblocks (+tangram). `base10`, `fractionstrips`, `countmat`: branch `planned-1`.

`tools_w4_test.js` (28 Nov 2026, after merging `drafts-w09` e8084b2e): 2,631 passed / 0 failed (A real lessons at 1920 light, 1366 dark, 1160 light; K 52 real set-ups; B every tool at 1920 light and 1366 dark; C beta off, tips, mount, 1160 dark). Re-run with ONLY=A: `tools_w0` 434 / 0, `tools_w1a` 524 / 0, `tools_w1b` 538 / 0, `tools_w2` 681 / 0; `pl1_player_test` all pass; `aplus_test --quick` 4,598 / 0. `besttools_test` 80 passed and then crashes on `#guide` being null: drafts-w09 e8084b2e made A+ the default layout and that test does not ask for the classic layout yet (not a wave 4 change). Screenshots: `qa/tools_w4/` (bubbles at both sizes, Pictures mode, first-time tips, 1160 light / dark).
## 12. Wave 3: measures, shapes and fractions (branch `tools-w3`)

Tools (TOOL_AUDIT.md section 7, wave 3): `convert`, `fractionlines`, `shapes3d`, `ruler`, `mixedfrac` (+ `fractioncircles`), `angle` (+ `protractor`), `jug`, `numcards`, `unitmeasure`, `datatable`, `scale` (+ `balance`), `gridmap` (+ `coordgrid`), `patternblocks` (+ `tangram`), `rekenrek`, `patternmaker`. One file each in `lessons/player/tk/`, shared helpers in `tk/w3.js` + `tk/w3.css`, loaded by the wave 3 line in tools.js. All of them were old `LESSON_TOOLS_EXTRA` tools, so `AwsajTool.define` switches them; `shapes3d` lives in tools3d.js (loaded after tools.js), so its entry there calls `AwsajTK.open` when ⚙ "New tools (beta)" is on, like `shapes2d`.

- **`tk/w3.js`**: `live(ctx, { grab, move, end, bg, noTap })` (a drag where the part follows the finger: one undo step per drag, a press that does not move is a tap -> `def.tap`); stacked fractions in SVG (`frac`, `mixed`) and in the header (`fracH`, `fracT` for words: never a slash); `tapQ` (a ? on the picture shows on tap); `seg` (a mode switch for `extras`).
- **Shell**: one additive line in tk.js, `ctx.ask(anchor, ed)`: a keypad / choice list opened from a bubble action (convert's Change the number). tools2.js now also exports `CONV, OBJ, BLOCKS, TANGRAM, PSETS, pshape, charSVG, PIC, dirOf`, and tools3d.js `render3, flatFaces, fitPolys, SOLIDS`, so the kit tools reuse the old drawings and data (no copies).
- Every set-up key the lessons use still works (checked by `tools_w3_test.js` part K, which reads every set-up shape from `lessons/_kit/defs` at run time). New readings kept from the old tools: fractionlines marks as `{ den, num }` and mixed numbers (`"2 1/3"`); ruler ends as `"1 1/2"`; datatable `answers` in reading order; coordgrid `plot` (points hidden to plot).
- Pictures: the protractor has a tick every degree (longer every 5 and 10), both scales 0-180 with no number overlapping (0 / 180 sit just under the base); ruler marks evenly spaced, numbers on every whole unit; jug and dial numbers outside the water / needle; fraction pieces are exact (equal rectangles or sectors); fraction labels stacked; the arrows (convert ×, coordinate axes, grid map steps) end exactly at their lines' ends.
- Gestures with bubble parity: drag the water / needle / arm / ruler / object end / mark / card / block / character / bead row; paint parts (mixedfrac); drag from a tray (balance, patternmaker, patternblocks); drag a 3D shape to turn it. Rekenrek keeps its one exception: a tap on a bead slides it (and every bead before it).
- Not done: the planned `nets`, `pour` / `pourfill`, `equationbalance`, `shapepicture`, `ratiotable`, `doublenumberline` companions; `fractionstrips` (planned, another helper) will sit beside `mixedfrac` / `fractionbar`. The coordinate grid makes every point a tab stop (up to 256); a later pass could use arrow keys instead.


`tools_w3_test.js` (28 Nov 2026): 4,277 passed / 0 failed (A real lessons at 1920 light, 1366 dark, 1160 light; K every set-up shape in lessons/_kit/defs; B every tool at 1920 light and 1366 dark plus protractor / ruler / fraction-piece / rekenrek / balance picture checks; C beta off, tips, mount, 1160 dark). Re-run after merging drafts-w09 (e8084b2e): `tools_w0` 434 / 0, `tools_w1a` 524 / 0, `tools_w1b` 538 / 0, `tools_w2` 681 / 0 (ONLY=A), `besttools_test` 266 / 0, `pl1_player_test` all pass, `aplus_test --quick` 4,598 / 0. Screenshots: `qa/tools_w3/`.

## 13. Planned tools, batch A (branch `planned-a`)

Four planned tools are now built on the kit: `barbuilder`, `doublenumberline`, `areamodel`, `zoomline` (`lessons/player/tk/pa.js` shared helpers + `pa.css`, one `pa_<key>.js` each; one loader line in tools.js). They had no old tool, so `tk/pa.js` registers the keys in `LESSON_TOOLS_EXTRA` (best-tools rows, support cards, the Tools menu and the A+ bar open them; ⚙ New tools off still opens them). `tools_catalog.py` lists them as built (A+ place: `areamodel` split, the others tab) and its sync check now also reads `lessons/player/tk/*.js`.

Set-up shapes (every one in `lessons/_kit/defs`, tested by part K of `tools_planned_a_test.js`):
- `barbuilder`: `story` + `target` (any barmodel set-up: partwhole / compare / equal / share / group, values numbers, "?", decimals, fractions, money; `target.k` / `target.label` ignored). No lesson gives `start`: G1-G2 open with the target's bars placed (no numbers), G3+ blank. `answer` (top level) is the one "?" (barmodel's compare solver assumes bar 1 is longer).
- `doublenumberline`: `top` / `bottom` `{from, to, step, label}` (strings like "10,560", "2.5"; `den` or step "1/4" = fraction ticks), `pairs` (numbers, "?", "1 2/4", "QR 1 and 75 dh" = 1.75 written as given), `answers` in "?" order.
- `areamodel`: `a`, `b`, `split` ("place" or `[[parts of a], [parts of b]]`), `units`; `mode: "divide"` with `area`, `b`, `a: "?"`, `answer`; `mode: "fraction"` with `a`, `b` ("1/2", "1 1/2").
- `zoomline`: `n`, `from`, `to` (numbers or strings), `levels` (= lines open at the start, max 3), `round` ("1000000" ... "0.01"), `showHalf`. A `to` that is not a whole number of steps moves out to the next step (3 to 3.25 -> 3 to 3.3). G1-G3 zoom stops at ones unless the problem itself has decimals.

Not built (gaps): barbuilder `tiny` (wrong model beside), typed fractions in the builder (keypad has no fraction entry), story-number ↔ part two-way highlight is one way; areamodel base-ten shading in sketch mode and the column method beside it; doublenumberline `write` mode; zoomline thousandths stop at 3 lines. In a narrow A+ tab the pictures (1100 units wide) scale down.

`tools_planned_a_test.js` (28 Nov 2026): 1,985 passed / 0 failed. Re-run: w0 1,308 / 0, w1a 2,428 / 0, w1b 1,334 / 0, w2 (ONLY=A) 681 / 0, besttools 266 / 0 (as on the base commit), pl1 all pass, aplus_test --quick 4,598 / 0. Screenshots: `qa/planned_a/`.
## 14. Planned tools, batch B (branch `planned-b`)

Four planned tools built on the kit: `arrowcards` (Place value arrow cards), `countingstick` (Counting stick), `sharemat` (Share and group: deal one by one), `partmat` (Part-whole mat with counters). Files: `tk/pb.js` + `tk/pb.css` (shared: number words, counters / pictures, stacked fractions in any SVG text, and the four keys registered in `LESSON_TOOLS_EXTRA`, so the best-tools rows that named them as "coming soon" now open the real tool), `tk/pb_<key>.js` (one per tool); one loader line in `tools.js`. They are `EXISTING` in `tools_catalog.py` (its sync check now also reads `lessons/player/tk/*.js`); A+ places: `partmat` and `sharemat` split, `arrowcards` and `countingstick` tab. They have no old implementation, so ⚙ New tools (beta) off still opens them.

Set-up shapes the lessons use (scanned from `lessons/_kit/defs`), all supported:

| Tool | Shapes (uses) | Notes |
|---|---|---|
| `arrowcards` | `{n, split: true}` (540), `{n}` (154); n 2 to 9,999,999, number or string | Also `words`, `cols`, `target` (build mode), `blocks` (up to 999), `ask`, `"?"` + `answer`, decimals to 3 places. More than 7 digits opens 347 with a "Too big" note. Whole cards line up by their arrow at the ones, decimal cards at the point. |
| `countingstick` | `{step}` (371), `{step, ask: [i]}` (225), `{step, from}` (97), `{step, from, ask: i}` (69) | `step: 0` (multiply by 0) draws every mark as 0; an asked mark past 10 makes the stick longer (up to 12 sections); fraction steps are stacked (mixed past 1), decimal steps are decimals. Also `hide`, `marks`. |
| `sharemat` | `{total, groups, mode: "share"}` (+ `answer`, `pairs`, `item`, `plate`), `{total, each, mode: "group"}`, `{total, mode: "fair", pairs}`, `{mode: "fair", start, total, groups, item}` | `total: "?"` (find the whole, 25 uses) deals from a bag and counts the whole; `groups: 37` with total 0 draws 37 small plates (up to 40). Dealing stops when there is not enough for one each and flags the remainder. `answer` only fills the header's "?" (the picture is always the true deal). The words show the answer only once its header field is shown. |
| `partmat` | `{whole, parts, start}` (142), `{whole, parts, start, hide: "part"}` (38), `{whole, parts, hide}`, `{whole, parts, kind: "ten", start}` | `hide: "part"` puts the second part under a cup (its counters go under it; tap to lift); a whole over 30 uses tens and ones; `"?"` parts are worked out (or `answer`). Also `side`, `facts`. |

`tools_planned_b_test.js` (28 Nov 2026): 1,477 passed / 0 failed (A: 8 real lessons per tool, PK-G5, at 1920 light, 1366 dark and 1160 light, with best-tools rows opening the real tool; K: 49 set-up shapes + free mode; B: every gesture, bubble action, reveal, recolour, ink, help at 1920 light and 1366 dark; P: the A+ layout at 1366 dark, 1920 light and 1160 light). Re-run: `tools_w0` 1,308 / 0, `tools_w1a` 2,428 / 0, `tools_w1b` 1,334 / 0, `tools_w2` (ONLY=A) 681 / 0, `besttools_test` 266 / 0 (its planned-chip check now picks a slide whose planned tool is still unbuilt), `pl1_player_test` all pass, `aplus_test --quick` 4,598 / 0. Screenshots: `qa/planned_b/`.
## 15. Planned tools, batch C: geoboard, paperfold, partition, matchline (branch `planned-c`)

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
