# A+ "Calm stage with tabs": the new lesson container, menu / toolbar and guide

Built 27 Nov 2026 (branch `aplus`, from `drafts-w09`). Tim chose mockup **A+** (`handoff/fable/mockups/a2.html`) for the
lesson container, the menu / toolbar and the guide (PLAN.md "Change of plan"). This is that design in the **real player**,
behind a setting, so the classic player is untouched until Tim switches it on. Tools keep their insides for now (the
Touch + Context tool redesign comes next, in waves); they are wrapped in the new window chrome and placements.

## Switching it on

- **⚙ Settings → ✨ New layout (A+)** (the classic player's ⚙ menu has the same switch). Remembered on this device
  (`localStorage['awsajPlayer:layout'] = 'aplus' | 'classic'`). Default: off.
- For testing: `lessons/<slug>/index.html?layout=aplus` (and `?layout=classic` to switch back; also remembered).
- No lesson needs a re-render: every lesson loads `../player/player.js`, which loads `aplus.css` + `aplus.js` (and
  `aplus_places.js`) only when the setting is on.

## What the teacher sees

| Part | A+ |
|---|---|
| Header (64 px) | ≡ lesson menu (contents, print, whole guide, notes, answer, Extra Practice, You Do big, the PDF, full screen, settings, feedback) · title · 👁 Answer (slides with an answer) · ➕ Extra · 📘 Guide · 🧩 Support · ☰ Contents · ☾ / ☀ · 🖨 Print (the print checklist, "Open in new tab") · ⚙ |
| Stage | The current problem, centred in the free space and never under the deck, a stage tool, the pen colours or a floating window. On a slide with several boxes (warm-up, check, You Do, exit) one box is **focused**: zoomed, framed outside, the rest dimmed. Every move animates in 220 ms. |
| Bottom bar (92 px) | **Navigate**: ◀ problem ▶ (the slide's boxes one by one, then on; the sheet's order on the sheet), Slides · Sheet · PDF. **Teach**: 👆 pointer, ✏️ pen (colours, thin / medium / thick, 🗑 pop up above the bar), 🖍 highlighter, 🧽 eraser, 🪄 magic colour (6 colours + 💬), ✨ magic answer (+ 💬), ↶ undo, ⇲ Tidy. **★ Best tools**: the problem's 2 best built tools (from the guide's `gbest` data) + 🧰 all tools (★ best, support card, this lesson, all, each with its place) · 💬 feedback. Buttons 56 px. |
| Side deck | ONE deck on the right. Pinned tabs 📘 **Guide** (the one Guide D, as a teacher script: Say, steps, Watch for / ELL / Tier 2 chips, ★ best tools; only the focused box's note on a multi-box slide), 🧩 **Support** (the visual / concrete card of the problem in focus, with its ✋ concrete and 👁 visual tools), ☰ **Contents** (every part and problem with its slide and sheet page; a tap goes there in the current view). Then up to **5 tool tabs** (a 6th closes the one used longest ago, with a toast). ▾ lists all tabs (+ float, tidy, close all). ⟩ folds the deck to a 76 px rail; its left edge resizes it. Open tools, their places, width and fold are remembered **per lesson**. |
| Dark mode | ☾ / ☀ in the header; Settings: Auto (device) / Light / Dark, and Dim slides. Slides, sheet and PDF stay white (dimmed only if asked); the chrome, the deck and the guide pass WCAG AA (tested). |

### Tools: tab, band, split, overlay, floating

- Each built tool has a **place** in the catalogue (`lessons/_kit/tools_catalog.py` `PLACE`, written to
  `lessons/player/aplus_places.js` and the "A+ place" column of `TOOLS_CATALOG.md`): **tab** (default), **band**
  (number line, bar models, fraction bars / lines, number track, rekenrek, number cards, line plot, mixed numbers),
  **split** (bundles / base-ten, PV chart, area tiles, array, 100 square, multiplication chart, decimal grid, column
  method, grid paper, coordinate grid, grid map, pattern blocks, tangram, volume, 3D shapes, equal groups),
  **overlay** (ruler, protractor, angle: see-through, on the problem). It is only the first place: the teacher can
  move a tool, and its place, edge and size are remembered **per tool**.
- One tool holds the stage at a time; the stage re-fits so the whole problem shows. ⤢ (tab or title bar) sends a
  tool to its place, ⤡ brings it back into its tab. Drag a title bar 8 px and it floats; drop zones show on the
  stage's edges (band top / bottom, split left / right) and the deck (into its tab). The divider resizes a band /
  split. ⇱ floats a tool (pop-out window, moved by its title bar, ⇲ corner resize; it counts as an obstacle: the
  problem moves out from under it).
- A tool that is out leaves a **shadow tab** (dashed): tap = it flies back into its tab (values kept), tap again =
  back out to the same place and size. **⇲ Tidy** brings every tool in at once.
- A split on a laptop screen would leave the problem too small: the deck folds to its rail by itself while that
  split is out (a tab or ⟩ opens it again for that tool).
- Unchanged inside each tool: values loaded from the problem, the "↻ Use I Do 2" refresh strip when the problem
  changes, A− / A+, 💬 feedback with the tool and problem, the decimal grid's switches. Pieces tools (counters, ten
  frame, rods, cubes, PV counters) still drop pieces on the slide (a window on the sheet).

### Focus, sheet and PDF

- Slides: tap a box (or ◀ ▶, or the camera column's numbered buttons) to focus it; a drag of 8 px, a pinch, the
  wheel or "⤢ Slide" lets go smoothly. The guide, the support card and ★ best tools follow the focused box.
- Sheet (sheet.html pages) and PDF (sheet.pdf pages, pdf.js): the page moves freely: drag, wheel, Ctrl + wheel or
  two-finger pinch to zoom, camera column (＋ − ⊙ Focus, ⤢ Page, ⇞ ⇟). A tap on a problem focuses it (frame,
  zoom); a drag past 8 px lets go exactly where the page is (no jump). With the pen on, one finger or the stylus
  writes and two fingers move the page.
- Switching Slides / Sheet / PDF keeps the tabs, the stage tool and the same problem in focus. Ink is kept per view
  and anchored: slides per slide (and per You Do pop-up problem), sheet per page, PDF per page (its own store,
  `lesson:<id>:pdfink`). Undo and 🗑 act on the view on screen.

## Files

| File | What |
|---|---|
| `lessons/player/aplus.js` | Everything above (window.AwsajAplus: `state()`, `layout()`, `activate(tab)`, `openTool(cfg)`, `toStage(id, edge)`, `toTab`, `popOut`, `bringIn`, `sendOut`, `tidy`, `setView`, `problemRect()`, `freeRect()`). |
| `lessons/player/aplus.css` | Its styles; every rule starts with `html.aplus`. |
| `lessons/player/aplus_places.js` | Generated by `python3 tools_catalog.py` (do not edit). |
| `lessons/player/player.js` | Hooks only: the setting (`APLUS`), `fit()` and `panelArea()` ask `AwsajAplus`, panels expose `_setZ/_getZ`, `.panel` (not only `body > .panel`) for the refresh strip, more of `window.AwsajPlayer` (setMode, show, setPick, step, pick, unpick, probs, slides, sheetPages, sheetMap, focusSheet, inkApi, color, size, setSize, extraPractice ...). Fix: the best row label no longer includes the heading's 💬. |
| `lessons/player/dock.js` | No column or zoom in A+; the ⚙ menu has the layout switch. |
| `lessons/player/magic.js` | Ignores taps on the A+ chrome (`.ap-ui`). |
| `lessons/player/nav.js` | C opens the Contents tab in A+. |
| `lessons/_kit/tools_catalog.py` | `PLACE` + `write_places_js()`. |

## Tests

- `lessons/_kit/handoff/team/tests/aplus_test.js PORT [--shots] [--only ...] [--sizes ...] [--themes ...]`: the mockup's
  runA2 / featuresA2 checks on 15 real lessons PK–G5 at 1920×1080, 1366×768 and 1160×825, light and dark, with the
  invariants after every step (whole problem on screen and uncovered except overlay tools, no horizontal scroll, no
  console errors, targets ≥ 44 px and tabs ≥ 56 px, WCAG AA contrast). `--shots` writes `qa/aplus/*.jpg`.
- The older suites run with the setting off (as before) and on (`APLUS=1`): `besttools_test.js`, `fb2_feedback_test.js`,
  `pl1_player_test.js`, and the journeys (`handoff/fable/journeys`, `APLUS=1 node run.js ...`; `JOURNEY_PORT` picks the
  port). In A+ they press the A+ buttons that do the same thing (a small selector map) and accept a tool sitting in a
  tab or on the stage.

### Results (27 Nov, branch `aplus`)

| Suite | Off (classic) | On (A+) |
|---|---|---|
| `aplus_test.js` main flow, 15 lessons × 3 sizes × 2 themes | n/a | 5,448 passed, 0 failed |
| `aplus_test.js` features (g2-hundreds, g4 tenths; 1920 light, 1366 dark, 1160 light) | n/a | 458 passed, 0 failed |
| `besttools_test.js` | 284 / 0 | 284 / 0 |
| `fb2_feedback_test.js` | 263 / 0 | 263 / 0 |
| `pl1_player_test.js` | all pass | 5 fail, by design: a drag that ends near a stage edge docks the tool (3), tools in background tabs are hidden (2) |
| journeys smoke (j01 g2-hundreds, j02 k-part-whole-model, p1, laptop) | 26/54 steps OK (same as `e63eef60` without A+: tool windows cover the problem) | 54/54 steps OK, 2/2 passes clean |

Screenshots (deviceScaleFactor 1): `qa/aplus/*.jpg` (`node aplus_test.js PORT --shots`).

## Known gaps (next)

- **Tool internals** are unchanged (the WY tool redesign comes next): many tools' own buttons are under 44 px, some
  tools scroll inside their window (number line, bar model), and their pictures stay light in dark mode.
- No "two tabs at once" (the mockup's ⊟ split of the deck) and the Guide / Support / Contents tabs cannot float.
- The PDF view has no magic pens (they work on the slides and the sheet view) and no 💬 marks by its problems (the sheet
  view has them); its problem map is the sheet's (`sheetMap`), so a frame can be a little off where the PDF and
  sheet.html lay out differently.
- The overlay tools (ruler, protractor, angle) are see-through windows placed on the problem; they do not rotate yet.
- A drag to a screen edge docks a tool (by design); the classic pl1 test "drag must not resize" and the 3-tools column
  test therefore fail in A+ (see the test results in the hand-off).
- Feedback, print, You Do pop-up, Extra Practice and keyboard keys are the classic ones, pressed from the new bar.
- Tim has not trialled it on the Promethean yet (stage 4 of the plan).
