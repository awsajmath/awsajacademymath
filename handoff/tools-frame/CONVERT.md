# Converting a kit tool to the touch frame (tools-frame branch)

Rules come from `handoff/TOOLS_PLAN.md` and the tools section of `handoff/DESIGN.md` (Tim, 4 Dec). The frame is
`lessons/player/tk/tk.js` (do not change it while converting a tool). Converted examples to copy from:
`tenframe.js`, `array.js`, `partwhole.js`, `barmodel.js`, `multchart.js`, `pvchart.js`, `numberline.js`, `base10.js`.

## What a converted tool has
- **No pop-ups.** No `edit:` keypads, no `settings:` choice lists / digit pickers, no `ctx.bubble(...)` context menus,
  no own `wy-kp` / `wy-pop` popups. Delete `edit`, `settings`, `extras`, `headClick`, and every `...Acts()` bubble builder.
- **Taps act at once.** `tap(ctx, el)`: a "?" shows (tap again hides); a part is picked (`ctx.sel = {...}; ctx.draw()`) so
  its − / + appears under the picture; or the obvious single action (add a counter, flip a color, split here). Every
  change goes through `ctx.act(() => { ...; return false to cancel })`. Drags that already work stay (W1.gestures /
  TK.touch); drop the ring-then-bubble path (`noRing: () => true`, or ring = the one obvious action).
- **`controls(ctx)`** returns the tool's big buttons, always visible, under the picture (one row if possible, at most 2):
  `{ t: 'step', k, label, val, html?, min, max, inc(), dec() }` (− / +, hold to go faster; return false to refuse,
  toast why), `{ t: 'seg', k, label, val, opts: [[v, text], ...], pick(v) }`, `{ t: 'btn', k, label, ic, html?, pri?,
  on?, dis?, why?, run() }`. Add `opt: true` to anything secondary: it goes behind the gear (tool options: sizes,
  modes, layouts, Clear, Turn around, Do it all). Keep at most 2 or 3 visible controls. `html` is a short visible word
  when `label` is long (label stays the aria-label).
- **No head band over the picture.** If the tool had `headH` with − / + steppers (`heads()`), set `headH: 0`, remove
  `heads()` and its `v.head` click listener, and make them `controls` steppers.
- **Readings (`read`)**: keep only readings that are a "?" to reveal and are not already visible on the picture or as a
  stepper value. Fewer rows = a bigger picture (Tim: the picture fills the tool).
- **`shows(ctx)`**: an array of strings: every number the model shows right now (values on the picture, revealed "?",
  stepper values that describe the model). Never include a hidden answer. tools_touch_test checks that after Load every
  number the problem gives is in `shows`, and the answer is not until Show answer.
- **`hideAnswer(cfg, A)`** (when the tool could show the answer on load): `A.hit(v)` is true when v is the problem's
  answer and not a number it gives; turn that value into `'?'` (or hide it) and return cfg.
- **`steps(ctx)`**: Show steps; `[{ say: 'plain words', run: S => { change S, the model state } }]`, 1 to 10 steps, built
  from `ctx.s` (run is applied in order to a copy of the start state; the last step should reveal what the answer
  reveals, e.g. `S.rev.k = true`). Plain short words, US spelling, no em dashes.
- **Help, tips and coach text** must match: no "bubble", "tap a number to type", "at the top"; point at
  `[data-cc="key"]` (a control), `[data-t="gear"]` (the gear) instead of removed selectors.
- Update the comment at the top of the file (what taps do, what is under the picture, what is behind the gear).
- Wording: "assessment" not "test" in visible text; US spelling; no em dashes; plain words for a child.

## Size (Tim, 4 Dec): the picture fills the tool area
- Tools open as a tab in the A+ Guide panel. A tool marked band / split in `lessons/player/aplus_places.js` gets a panel
  half the screen wide (683 px at 1366); others keep the narrower panel. In a tab the frame moves the controls and the bar
  into a column beside the picture whenever that draws the picture bigger (not for `fluid` tools).
- The picture must fill its area: no wide empty margins inside the drawing (tighten fixed paddings, minimum cell sizes,
  label bands), shapes as big as their cells allow (dots, counters, cubes: about 80% of their cell), and nothing drawn
  that the readings already show. Compare a screenshot before and after: the main shapes should be clearly bigger.
- Set `ctrlAt` in the def (never a def key named `layout`: some tools use it for their own function) by model type (Tim, 4 Dec): `'side'` for a tall model (upright rods, upright lines,
  containers: the controls go beside it), `'under'` for a wide model (number lines, bar models, strips: the controls go
  under it), nothing for a grid, array or set (square fit: beside when that draws it bigger). When it depends on the
  problem, `ctrlAt` can be a function of ctx (unitmeasure: 'side' for upright towers, 'under' for lengths).
- A tool whose drawing can match its room's shape (fluid: 'both') may read `ctx.room()` in draw and lay out for it
  (see `fitRoom` in base10.js and the row choice in numbertrack.js).

## Testing (each helper uses its own port)
```
cd /home/user/awsajacademymath
python3 -m http.server PORT --bind 127.0.0.1 >/dev/null 2>&1 &  SP=$!
TOOLS=key1,key2 PROB='{"key1": {"k":"key1", ...a problem with a "?" answer...}, "key2": {...}}' \
  node lessons/_kit/handoff/team/tests/tools_touch_test.js PORT
ONLY=key1,key2 node lessons/_kit/handoff/team/tests/tools_aplus_test.js PORT
kill $SP
```
Both must show 0 failed for your tools. `SHOTS=dir` with tools_touch_test saves screenshots: look at them (the picture
should be big, the controls in one or two rows, nothing overlapping). Do not commit or push; do not edit tk.js, tk.css,
aplus.js or the test files; edit only your tools' own files (and their own CSS block inside them, or w1a.css / w2.css /
p1.css / pa.css / pb.css rules that belong only to your tool).
