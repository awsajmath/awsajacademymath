# Code map: the lesson player and how a lesson page is made

Line numbers are from drafts-w09 on 27 Nov 2026 (they drift; search for the function name).

## 1. How a lesson page is produced

```
lessons/_kit/defs/<id>.py        one lesson as Python data (problems, pictures, teacher notes via _gd(...), best tools)
        │   (imported by)
lessons/_kit/lessons.py          LESSONS (all defs), helpers: money / coins_svg / notes_svg, _gd(), set_best(), set_support_tools()
        │
lessons/_kit/render_html.py      build(L): the slides (<section data-sec=...>), warm4(), teacher_notes(), key_words(), You Do templates
lessons/_kit/render_sheet2.py    the A4 student sheet layout (+ render_sheet_weasy.py → sheet.pdf / extra.pdf via WeasyPrint)
        │
lessons/_kit/render_site.py      render(L): lessons/<slug>/index.html + img/ + sheet.pdf/html + extra.pdf/html,
                                 window.LESSON = {...}, then <script> tags for ../player/*.js; also updates lessons/index.json
```

- Render one lesson: `cd lessons/_kit && python3 render_site.py G2_Hundreds` then **`git checkout -- lessons/index.json`**
  (render_site writes a partial index; never commit it).
- Publish to main ONLY through `cd lessons/_kit && python3 publish_main.py ...` (the gate: audit + check_layout +
  fractions; WARN lines for missing best tools). Never push to main by hand.
- Slug: `render_site.slug(L)` = grade id + title, or `L['slug']` (keeps live URLs when titles change).
- **Player changes need no re-render**: every lesson loads `../player/*.js|css` at run time. Only wiring changes
  (new script tags, new LESSON fields) need `render_site.py` (or `patch_player_nav.py`-style patchers).

### What the page gives the player (`window.LESSON`, set in index.html)
| Field | Meaning |
|---|---|
| `id, grade, gradeName, title, wrm, ccss` | lesson identity |
| `tools` | this lesson's tool keys (🧰 Tools ▾ "This lesson" first) |
| `notes[]` | per-slide teacher notes (📝, old format) |
| `guide{Title, Warm-up, Check, Learn, I Do, We Do, You Do, Exit, Sheet}` | Guide D notes per part (HTML) |
| `guideSlides[]`, `guideIntros[]` | the per-slide "This problem" note (HTML with `.gq`, `.gtools`, `.gbest`, `details.gsupport`) |
| `guideProblems{q: {label, sec, html, intro}}` | the note for each sheet problem id (`warm-0..3`, `pre-0`, `ido-0`, `wedo-1`, `youdo-2`, `exit-0`, ...) |
| `sheetMap[{q, p, t, b, l, r}]` | where each problem sits on the sheet pages (fractions of the page) |
| `sheet, sheetHtml, extra, extraHtml` | `sheet.pdf` / `sheet.html`, `extra.pdf` / `extra.html` |
| `studentIntro, keyWords, warm4` | student line, key words (Arabic + transliteration), the 4 warm-up boxes |

### Data attributes inside the guide HTML (made by `lessons._gd`, lessons.py ~line 370)
- `<div class="gtools" data-tools='[{"k":"pvchart","digits":500}, ...]'>`: the problem's "Tools:" row (each dict =
  a tool key `k` + its setup values, documented per tool in `lessons/_kit/TOOLS_SPEC.md` and `tools_catalog.py`).
- `<div class="gbest" data-src="best" data-best='[...]' data-meta='{...}'>`: the ★ Best tools (2-3, ranked); meta has
  name / why for planned tools. Set with `_gd(best=[...])` or `lessons.set_best(L, {...})` after the def.
- `<details class="gsupport"><summary>Visual / concrete support</summary> ... <div class="gstool" data-role="concrete|visual" data-best='[...]'>`:
  the support card and its ✋ / 👁 tools (`_gd(support=dict(concrete=..., concrete_tool=..., visual=..., visual_tool=...))`
  or `lessons.set_support_tools`).
- Warm-up: `L['warm4_guides']` = 4 `_gd(...)` notes, one per box (`.gq` per box inside the slide's note); fallback `L['warm_guide']`.
- Sheet HTML: every problem has `data-q="<id>"` (links a sheet problem to its guide note and tools).
- You Do: `<ol class="ylist">` + one `<template class="ypop">` per problem (the pop-up content).

## 2. The player files (`lessons/player/`)

Load order (index.html): `pdf.min.js` → `tools.js` (loads tools2.js) → `tools3d.js` → `toolscol.js` → `player.js` → `nav.js`;
`player.js` injects `dock.js` + `dock.css` when the page does not load them.

| File | Lines | Responsibility |
|---|---|---|
| `player.js` | 1,558 | The shell: toolbar `#bar`, slides, scaling `fit()`, problem picking, You Do pop-up, ink (pen / highlighter / eraser), pen palette, pieces on the slide, tool windows `panel()`, the core tools (hundred square, multiplication chart, number line, ten frame, rods, cubes, counters, pvchart pieces, timer, grid, dots), Tools menu, student sheet view, Guide D panel + best tools row, Extra Practice, feedback, `fitSvgs`. Exposes `window.AwsajPlayer`. |
| `player.css` | 398 | Shell styles; responsive bar rules (`@media max-width 1800 / 1500 / 1440 / 1400`: at < 1500 px the colour swatches and sizes are hidden). |
| `nav.js` / `nav.css` | 672 / 102 | Top bar `#navbar` (52 px): ☰ Contents (parts + problems, slides or sheet), where-am-I, 🖨 Print checklist + `openCombined()` (one document in a new tab), teacher-script shaping of guide notes (`scriptGuide`: Say / steps / chips / ▾ Expand all), teacher-wording print (Cards / Table). Exposes `window.AwsajNav`. |
| `dock.js` / `dock.css` | 381 / 55 | Tool layout: Auto / ◫ Side by side (column at the right or left, scaled to fit) / ⧉ Popup; 🔍 zoom to the problem (dims the rest with `.dk-dim`, wording strip `#dockStrip` or the guide); ⚙ settings menu (`#dockMenu`: zoom on/off, layout, side, guide position). Watches `<body>` for `.panel`s. `window.AwsajDock` = `{reserve, layout, zoomIn, zoomOut, undock, dock, float, auto, side, setZoom, state}`. |
| `tools.js` / `tools.css` | 1,196 / 40 | Tool framework helpers `window.AwsajTools` (`open`, `frame` = view / readout / buttons / "Change numbers" details, `btn`, `fields`, `hq` tap-to-reveal readouts, `fracH` stacked fractions, `wholeRing`) and tools: barmodel, partwhole, fractionbar, array, equalgroups, clock, coins / money, rekenrek, numbertrack, **bundles** (+ hundreds bucket), pvchart (window), mixedfrac, fractioncircles, fractionlines. |
| `tools2.js` / `tools2.css` | 2,037 / 95 | More tools via `window.LESSON_TOOLS_EXTRA`: fingers, dice, dotcards, numcards, objects, compare, patternblocks / tangram, position, patternmaker, ruler, unitmeasure, scale, jug, angle, protractor, **decimalgrid**, lineplot, ruletable, convert, barchart / bargraph / pictogram / picturegraph, tally, calendar, datatable, turns, gridmap, coordgrid, functionmachine, factorpairs, sorter, balance. |
| `tools3d.js` / `tools3d.css` | 804 / 24 | shapes2d, shapes3d, volume (90° turns, no perspective). |
| `toolscol.js` / `toolscol.css` | 595 / 29 | `column`: column + − × ÷ (DMSB), step by step or manual. |
| `vendor/pdf.min.js` | | pdf.js, for a sheet that has only a PDF. |

### Key functions in player.js (search these names)
- **Container / fit**: `guideBox()` (room the guide takes), `placeGuide()`, `setGuidePos(v)`, `fit()` (stage scale =
  min(w/1600, h/900) after guide, dock column, top bar 52, bottom bar 64), `fitSlide(sec)` + `fitBox` + `zoomWrap`
  (CSS zoom on `.fitz` when a slide or problem box overflows: "the whole problem is always visible").
- **Navigation**: `show(i)` (slide i: closes pop-up, hides answers, redraws ink, renders pieces + guide, stores pos),
  `setPick(n)` / `stepProblem(d)` / `arrowStep(d)` (problem picking, yellow `.picked`), `revealNext()` (answers one by
  one), `$('next').onclick` / `$('prev').onclick`, keyboard handler (arrows, P H E, S, G, N, K, C, Shift+P, [ ]).
- **You Do pop-up**: `openPop(n)`, `closePop()`, `fitPop()`, `stepPop(d)`; elements `#ydpop .ypb .ypi`, `#ydhead`.
- **Ink**: `bindInk(cv, getList, setList, redrawFn, k, save)` (Pointer Events, capture, coalesced points, palm rule,
  two-finger scroll on the sheet), `inkKey()` (slide index, or `i:yN` for a pop-up problem), `strokes` / `sheetInk`
  (localStorage `lesson:<id>:ink` / `:sheet`), `paint`, `sizeCanvas` (devicePixelRatio), `setTool`, `setSize`,
  `#undo` / `#clear` handlers, pen palette `#penpal` (`syncPal`, 60 px buttons, ⇆ side).
- **Pieces** (ten frame, counters, cubes, rods, pvchart, grid paper on the slide): `addPiece`, `buildPiece`, `tapPiece`,
  `renderPieces`, `pieces[cur]` (stored per slide; removed only by 🗑 clear, which also clears the ink).
- **Tool windows**: `panel(id, title, bodyFn, x, y)` (title bar: 💬 A− A+ ▾ ✕; dock.js adds 🔍 ◫ ⇆; ⇲ corner resize
  `.rz` = zoom; drag on title / frame = move only; `keepIn` clamps to `panelArea()`), `openPanel` (replace a set-up
  tool in place), `PANEL_ZOOM`, `showPieces` / `piecePanel` (pieces in the sheet view go in a window).
  Tool registry: `TOOLS = { key: [label, fn(cfg)] }` + `LESSON_TOOLS_EXTRA`; each fn is wrapped to record `toolCtx`
  (key, cfg, problem) for 💬. Opening: guide buttons call `TOOLS[k][1](cfg)`; the Tools menu calls it with no cfg.
- **Student sheet**: `setMode('sheet'|'slides')`, `loadSheet()` → `loadHtmlSheet()` (pages of sheet.html, each an
  iframe `.hframe` + ink canvas `canvas.sink`, fitted by `fitHtmlPages`) or pdf.js pages; `visiblePage`,
  `scrollToPage`, `sheetSpotAt`, `focusSheet(m)` (`.sfocus` frame on the problem), `stepSheetProblem(d)`.
- **Guide**: `renderGuide()` (slides: "This problem" + part notes; sheet: the focused problem's note from
  `guideProblems`), `toggleGuide(on)`, `bestTop()` (copies the picked problem's ★ row to the top; in top/bottom mode a
  strip above the columns), `bestFill(el)` (buttons 1-2-3; planned chips → `bestPop` popover with 💬), `shapeNotes` /
  `shapeHost` (coloured blocks), `lessonCard()`.
- **Feedback**: `openFb(opt)` (scope switch `#fbScope`: problem / tool / slide / general; quick tags `#fbTags` per scope),
  `fbItem` (payload: TRACKER_FEEDBACK.md), `sendOne` / `flush` (TRACKER `/api/feedback`, offline queue `awsaj_feedback_queue`,
  flushed on load, every 3 min, on `online`), 💬 hooks: `fbGuideMarks` (guide problem headings), `fbSheetMarks` (`.sqfb` by sheet
  problems), `pieceChip` (`.pcchip` on pieces), `#mgFb` (magic pens). Site pill: `sitefb.js`; viewer: `lessons/feedback.html`.
- **Public API** `window.AwsajPlayer` = `{ panel, addPiece, TOOLS, guideBox, setGuidePos, guidePos, guide(on),
  currentProblem, feedback, bestFill, bestParse, nav: { mode, cur, sheetQ, toast, fit, go(i, n), sheet(m) } }`.

### DOM landmarks (what the harness and CSS target)
`#navbar` (top 52 px) · `#wrap > #stage > section.on` (the slide, 1600×900, `transform: scale`) · `#ink` (slide ink) ·
`#manip` (pieces) · `#paper` (grid / dot background) · `#ydpop`, `#ydhead` (pop-up) · `#sheet .spage .hframe + canvas.sink` ·
`.sfocus` · `#guide.open` (`#guideBody`, `.gthis`, `.gq.gpick`, `.gbest-top`, `.tws`, `.tws-chip`, `.tws-all`, `details.gsupport`) ·
`#dockStrip` · `.dk-dim` · `body > .panel[data-tool][data-docked]` (`.ph .pt`, `.ph .x`, `.pb2`, `.rz`) · `#more` (Tools menu) ·
`#dockMenu` · `#penpal` · `#fbm` · `#navTocBox`, `#navPrintBox` · `#bar` (bottom 64 px).

### Body classes that change layout
`guideopen`, `gpos-side|top|bottom` (+ `--gband`), `sheetmode`, `popopen`, `inking`, `dock-zoom` (and dock.js column
classes). dock.js re-lays out on any `body` class change (MutationObserver) and on panels added / removed.

## 3. Tool catalogue
- `lessons/_kit/tools_catalog.py`: EXISTING tools (71 keys incl. variants: name, file, what it shows, concepts,
  CCSS, grades, setup keys, example) and PLANNED tools (ranked: purpose, build spec, setup, example, bridges, "use today
  instead"). `python3 tools_catalog.py` regenerates `handoff/team/TOOLS_CATALOG.md` and checks it against the keys
  registered in `player/*.js`. `validate_best()` makes unknown keys fail at render.
- `lessons/_kit/TOOLS_SPEC.md`: setup keys per tool (what `cfg` each accepts). `lessons/_kit/TOOLS_CATALOGUE.md`: the
  older human catalogue. `handoff/team/BESTTOOLS.md`: how best tools are chosen (pedagogy rules 1-9).
- `lessons/_kit/best_tools_report.py [--missing] [--all] [IDS]`: coverage, and which planned tools are most wanted.

## 4. Existing tests (lessons/_kit/handoff/team/tests/)
| Script | What it checks |
|---|---|
| `pl1_player_test.js [port]` | 6 lessons × 1366 / 1920: slides fit 1600×900, tool window ✕ reachable after open and after a far drag, drag keeps size, guide one at a time (side / top / bottom), feedback, print checklist. Screens → `qa/pl1/`. |
| `pl1_pen_test.js [port]` | touch emulation 1920×1080 and 3840×2160: pen / touch / stylus strokes, palm rejection, palette. |
| `tools_preload_test.js` | census of every `data-tools` config in all lessons; opens each in a browser; values shown; blue whole rings. |
| `besttools_test.js` | ★ row first, rank order, planned chips + popover + 💬, warm-up rows, support card tools, print text. |
| `team/qa/crawler/` | whole-site crawl (links, lessons, slides, tools, print). |
| `lessons/_kit/check_layout.py` | the PDF sheet layout gate (not the player). |
The Fable harness (`../fable/journeys/`) adds teacher journeys with invariants after every step (JOURNEYS.md).

## 5. Where the known in-progress bugs live
- Highlight / zoom frame over the problem; tools shrinking or clipping the lesson: `dock.js` `zoom()`, `drawDim()`,
  `reserve()` + `player.js` `fit()` (stage scale with guide + dock column; at 1366×768 with the side guide and a docked
  tool the slide is drawn at about 34%), `.picked` / `.sfocus` styles in player.css. Branch `hlfix`.
- Number line window not resizable: `numberLine()` in player.js (~line 691) draws a fixed-width SVG; `⇲` scales (zoom)
  rather than widening the range. Branch `hlfix`.
- Magic colour / magic answer ink: new ink tools in `player.js` ink section + palette. Branch `magicpen`.
