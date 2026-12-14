# Icons: one set (Lucide) for the lesson player, the tools and the site

The curriculum lead (interactive board): the button graphics in the lesson browser menus and the tool bars "often don't
look good". The old icons were a mix of hand-drawn SVG paths (three slightly different sets: aplus.js `ICP`, tk.js `P`,
index.html `MA_P`) and emoji or Unicode arrows used as button icons (🪄 ✨ ⤢ ⤡ ⇱ ⇲ ↗ ✕ ⊙ ⇞ ⇟ ＋ 🖨 📝 📘 💬 🔍 ⧉ ◫ ...), each drawn
at a different size and weight by the browser's emoji font.

Now every button, tab, rail and menu icon is a **Lucide** icon (https://lucide.dev, lucide-static 1.83.0, ISC license:
`lessons/player/vendor/LUCIDE_LICENSE.txt`). The inner SVG markup is vendored (no runtime network):

- `lessons/player/vendor/lucide.js` defines `window.AwsajIcons` (`svg(name, {cls, sw})`, `inner(name)`). `tools.js` loads it
  first (document.write, before `tk/tk.js`), so `tk.js`, `player.js`, `nav.js`, `aplus.js`, `dock.js`, `magic.js` and
  `nopencil.js` can all use it. `tk/tk.js` also loads it itself if a page loads the kit without `tools.js`.
- `index.html` (the site) has its own copy of the icons it uses in `MA_P` (the site does not load the player).
- `lessons/player/sitefb.js` inlines the one icon it needs (message-square).
- To add an icon: copy the inner markup of `lucide-static/icons/<name>.svg` into `vendor/lucide.js` (or `MA_P`).

Every helper keeps its API, so callers did not change: `ic(key)` in aplus.js, `icon(key)` / `TK.util.icon(key)` in tk.js,
`MaIc({n})` in index.html. Each now maps its old key to a Lucide name and inserts the full inner markup (paths, circles,
rects). Drawing: 24 px grid, `currentColor`, round caps and joins, stroke 2 (2.25 in the tool windows, which are larger on
the board). One optical size per bar: 24 px in the A+ bars, rails and menus (26 px in the tool window header and the camera
rail), 22 px in the classic bar and the classic panel title bars, 30 px on the touch pen palette.

Kept as they are (content, not button icons): lesson pictures; the tool identity emoji in tool names and window titles
(📏 Number line, 🍎 Counting mat, ...); ✋ No-pencil (a named feature; its strip buttons got Lucide icons beside it); the
No-pencil mode words (👉 Point, 🧱 Build, ...) and the big ✓ when a child is right; the teacher-wording line markers in the
guide (💬 say, 🙋 students say, ⚠ watch for) and the guide's section headings; the "A−" / "A+" text size buttons everywhere (tool windows, panels, the site: the curriculum
lead chose text over the Lucide a-arrow icons);
typographic arrows inside link text ("OPEN ↗", "↓ HANDBOOK"); the old (beta-off) tools' own buttons in player.js.

## Table: old icon -> Lucide

### A+ player (lessons/player/aplus.js `ICP` / `ic()`, aplus.css)

| Where | Old | Lucide |
|---|---|---|
| Header: Answer / Hide | drawn eye / eye-slash | `eye` / `eye-off` |
| Header: Extra | drawn plus | `plus` |
| Header: Lesson ▾ | drawn menu + chevron | `menu` + `chevron-down` |
| Header: Settings | drawn gear | `settings` |
| Bar: Previous / Next problem | drawn chevrons | `chevron-left` / `chevron-right` |
| Bar: Slides / Sheet | drawn monitor / page | `presentation` / `file-text` |
| Bar: Pointer | drawn hand | `pointer` |
| Bar: Pen | drawn pencil | `pen-line` |
| Bar: Highlight | drawn marker | `highlighter` |
| Bar: Eraser | drawn eraser | `eraser` |
| Bar: Color (magic color) | drawn wand (🪄 in the classic bar) | `paintbrush` (pink) |
| Bar: Reveal (magic answer) | drawn sparkles (✨ in the classic bar) | `scan-eye` (gold) |
| Bar: Undo | drawn arrow | `undo-2` |
| Bar: Redo (Tim, 6 Dec) | none | `redo-2` |
| Bar: Tidy | drawn arrows in a corner | `shrink` |
| Bar: All tools, tool fallback | drawn case | `toolbox` |
| Bar: Feedback, menus: Feedback | drawn bubble | `message-square` |
| Deck tabs: Guide / Support / Contents | drawn book / helping hand / list | `notebook-text` / `hand-helping` / `list` |
| Deck tab: bigger / back into its tab | ⤢ / ⤡ | `maximize-2` / `minimize-2` |
| Deck tab: close | ✕ | `x` |
| Deck tab: tucked, tap to send it out | ↗ | `arrow-up-right` |
| Deck: Bring it in | ⇲ | `square-arrow-down-left` |
| Deck: fold | drawn chevron | `chevron-right` |
| Tool window header: bigger / back | ⤢ / ⤡ | `maximize-2` / `minimize-2` |
| Tool window header: float (pop out) / back in its tab | ⇱ / ⇲ | `square-arrow-out-up-right` / `square-arrow-down-left` |
| Overlay tool: turn handle | ⟳ | `rotate-cw` |
| Drop zones while dragging a tool | ⬆ ⬇ ⬅ ➡ 📑 | `panel-top` `panel-bottom` `panel-left` `panel-right` `square-arrow-down-left` |
| Camera rail, slides: Whole slide | ⤢ | `maximize` + word "Slide" |
| Camera rail, sheet: Zoom in / Zoom out | ＋ / − | `zoom-in` / `zoom-out` + words |
| Camera rail, sheet: Focus | ⊙ | `focus` + word |
| Camera rail, sheet: Whole page | ⤢ | `file` + word "Page" |
| Camera rail, sheet: Page up / Page down | ⇞ / ⇟ | `chevron-up` / `chevron-down` + words |
| Lesson menu: Teacher notes | drawn notepad | `notepad-text` |
| Lesson menu: You Do problem big | drawn arrows | `maximize-2` |
| Lesson menu: Two tabs side by side | drawn split | `columns-2` |
| Lesson menu: Float | drawn arrow out of a box | `square-arrow-out-up-right` |
| Lesson menu: Close all tools | drawn x | `x` |
| Lesson menu: Print checklist | drawn printer | `printer` |
| Lesson menu: Whole guide | drawn book | `book-open` |
| Lesson menu: Open the PDF | drawn page + arrow | `file-down` |
| Lesson menu: Full screen | drawn corners | `maximize` |
| Lesson menu: Lesson list | drawn steps | `house` |
| Lesson menu: selected | drawn check | `check` |
| Settings: Auto / Light / Dark | drawn half circle / sun / moon | `sun-moon` / `sun` / `moon` |
| Settings: Put every tool back | drawn arrow | `rotate-ccw` |
| Settings: layout line | drawn layout | `layout-dashboard` |
| Settings: close | drawn x | `x` |
| Pen options: Clear | drawn bin | `trash-2` |
| Tool line icons (tabs, All tools, Best tools) | drawn bars / line / grid / clock / coin / shape / dots / ruler / case | `rows-3` / `move-horizontal` / `grid-3x3` / `clock` / `coins` / `shapes` / `grip` / `ruler` / `toolbox`; new: base ten (flat, rod, bundles) `boxes`; "Times chart" now `grid-3x3` (it matched "time" and showed a clock) |

### Tool windows and tools (lessons/player/tk/tk.js `P` / `icon()`, tk.css; tool files through `TK.util.icon`)

| Where | Old | Lucide |
|---|---|---|
| Header: How to use (?) | "?" in a ring | `circle-help` (accent on a soft accent fill) |
| Header: Draw on this tool | drawn pencil | `pen-line` |
| Header: Tell us about this tool | 💬 | `message-square` |
| Header: Smaller / Bigger writing | "A−" / "A+" text | kept as the text "A−" / "A+" (curriculum lead's decision), same 56 px button, muted ink like the icons |
| Header: Close | drawn x | `x` |
| Header (classic): fold | ▾ | `chevron-down` |
| Resize handle | ⇲ | `move-diagonal-2` |
| Undo / Start again | drawn arrows | `undo-2` / `rotate-ccw` |
| Show answer / Hide answer | drawn eye | `eye` / `eye-off` |
| Keypad: delete / OK | ⌫ / "OK ✓" | `delete` / `check` + OK |
| Tips: Next tip / Got it | "✓" | `check` |
| Bubbles: plus / minus | drawn | `plus` / `minus` |
| Bubbles: make a bundle / break it | drawn sticks | `group` / `ungroup` |
| Bubbles: split, cut, fold, line up | drawn grid | `grid-2x2` |
| Bubbles: join | drawn columns | `columns-3` |
| Bubbles: jump | drawn arc | `redo` |
| Bubbles: next, put it here | drawn arrow | `arrow-right` |
| Bubbles: tap, count, point | drawn hand | `pointer` |
| Bubbles: mark | drawn flag | `map-pin` |
| Bubbles: color / no color / fill | drawn palette / circle-slash / box | `palette` / `ban` / `paint-bucket` |
| Bubbles: highlight / eraser / clear / done | drawn | `highlighter` / `eraser` / `trash-2` / `check` |
| Bubbles: back / forward | drawn chevrons | `chevron-left` / `chevron-right` |
| Array: Turn around | drawn arrows | `rotate-cw` |
| Counting mat: Speak / Quiet | 🔊 / 🔇 | `volume-2` / `volume-x` |
| Rule table: Next | "Next ▶" | "Next" + `arrow-right` |
| Turns: Show the turn | "▶ Show the turn" | `play` + words |
| Bar builder: Check | "✓ Check" | `check` + word |
| Compare: Towers | "▮▮ Towers" | `chart-column` + word |
| Grid map: Route | "▶ Route" | `route` + word |
| Picture counters: Hoops | "◯ ◯ Hoops" | `circle-dashed` + word |
| Equal parts: Free cut | "✂ Free cut" | `scissors` + word |
| Tool identity icons in titles and menus (📏 🍎 🧱 ...) | emoji | kept (content: they name the tool) |

### Classic player (lessons/player/player.js, player.css, magic.js, dock.js, nav.js, nopencil.js)

| Where | Old | Lucide |
|---|---|---|
| Full screen | ⛶ | `maximize` |
| Previous / Next slide | ◀ / ▶ | `chevron-left` / `chevron-right` |
| Pick a problem up / down / big | ▲ / ▼ / ⤢ | `chevron-up` / `chevron-down` / `maximize-2` |
| Slides / Sheet | 🖥 / 📄 | `presentation` / `file-text` |
| Pointer / Pen / Highlighter / Eraser | 👆 / ✏️ / 🖍 / 🧽 | `pointer` / `pen-line` / `highlighter` / `eraser` |
| Undo / Clear | ↶ / 🗑 | `undo-2` / `trash-2` |
| Magic color / Magic answer | 🪄 / ✨ | `paintbrush` / `scan-eye` |
| Tools ▾ | 🧰 + ▾ | `toolbox` + `chevron-down` |
| Answer / Hide | 👁 / 🙈 | `eye` / `eye-off` |
| Teacher notes | 📝 | `notepad-text` |
| Print | 🖨 | `printer` |
| Open the PDF / Open the sheet | ↗ | `file-down` / `external-link` |
| Extra Practice | ➕ | `plus` |
| Guide | 📘 | `notebook-text` |
| Feedback (bar, panels, guide headings, sheet, pieces) | 💬 | `message-square` |
| Pen palette: flip side | ⇆ | `arrow-left-right` |
| Guide position side / top / bottom | ◧ / ⬒ / ⬓ | `panel-right` / `panel-top` / `panel-bottom` |
| Guide: hide, piece chip: take off | ✕ | `x` |
| Guide: Whole guide / Back to this slide | 📖 / ◀ | `book-open` / `chevron-left` |
| You Do pop-up: Back / Next / Close | ◀ / ▶ / ✕ | `chevron-left` / `chevron-right` / `x` |
| Tool: Use this problem | ↻ | `rotate-ccw` |
| Panel title bar: feedback / fold / close / resize | 💬 / ▾ / ✕ / ⇲ | `message-square` / `chevron-down` / `x` / `move-diagonal-2` (A− / A+ stay text) |
| Dock: zoom to the problem | 🔍 | `zoom-in` / `zoom-out` |
| Dock: side by side / popup | ◫ / ⧉ | `columns-2` / `picture-in-picture-2` |
| Dock: move the column | ⇆ | `arrow-left-right` |
| Dock: settings | ⚙ | `settings` (menu lines too) |
| Navbar: Contents / Print | ☰ / 🖨 | `list` / `printer` |
| Contents / Print panels: close | ✕ | `x` |
| Contents: go to Slides / Student sheet | 🖥 / 📄 | `presentation` / `file-text` |
| Print checklist parts | 🔥 📄 ➕ 🗣 | `flame` `file-text` `plus` `speech` |
| Print: Cards / Table layout | ▦ / ☰ | `layout-grid` / `table-2` |
| Print: Open in new tab, PDF links | ↗ | `external-link` |
| Print: Student sheet with my writing | ✏️ | `pen-line` |
| Print window: Print / Save as PDF | 🖨 | `printer` |
| Guide: More steps / Fewer steps / Expand all / chip caret | ▾ / ▴ | `chevron-down` / `chevron-up` |
| Guide: Additional supports | 🧩 | `puzzle` |
| No-pencil strip: Open the tool / Answer cards | (none) / 🖨 | `toolbox` / `printer` (✋ kept) |
| No-pencil board: close, adult Right, Yes | ✕ / ✓ | `x` / `check` |
| No-pencil classic: cards | ✋🖨 | ✋ + `printer` |

### Site (index.html `MA_P` / `MaIc`, sitefb.js)

| Where | Old (hand-drawn path) | Lucide |
|---|---|---|
| My Teaching | user | `user-round` |
| Whole school menu, pages | school / star / bolt / check / flag / teach | `school` / `star` / `zap` / `circle-check` / `flag` / `presentation` |
| Menus: open / chevrons | down / right / prev / next | `chevron-down` / `chevron-right` / `chevron-left` / `chevron-right` |
| Lesson list: Open / Sheet | play / sheet | `play` / `file-text` |
| Pathway switch: Grade level / Intervention | grade / path | `layout-grid` / `route` |
| My settings, Sign out, inbox, calendar, info, home | gear / out / inbox / cal / info / home | `settings` / `log-out` / `inbox` / `calendar` / `info` / `house` |
| Strand / tool icons | list / dots / grid / plusminus / times / algebra / bars / ruler / chart / shape | `list` / `grip` / `grid-3x3` / `diff` / `x` / `variable` (inlined: not in lucide.js) / `rows-3` / `ruler` / `chart-column` / `shapes` |
| READY menu: Presentation / Student sheet / Extra Practice / Print | 🖥 / 📄 / ➕ / 🖨 | `presentation` / `file-text` / `plus` / `printer` |
| READY menu and panels: close | ✕ | `x` |
| READY menu: Write on the student sheet | ✏️ | `pen-line` |
| Grade page: All grades | "←" | `chevron-left` |
| Site Feedback button and dialog | 💬 | `message-square` |

## Visual checks

Before / after screenshots at 1366 x 768, light and dark: `lessons/_kit/handoff/team/qa/icons/` (`before_*.png`,
`after_*.png`): the A+ lesson, top bar, bottom bar (pen on), tools in tabs, a floating tool window, the camera rails
(slides and sheet), Lesson menu, Settings, Guide / Support / Contents tabs, All tools, Feedback, Print checklist, the
magic color pen, No-pencil guide strip and board, the classic player and its tool window, and the site (home, Whole school
menu, grade lessons, Intervention pathway).
