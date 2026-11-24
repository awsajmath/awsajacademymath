# Customized lessons

Simplified White Rose lessons for SPED / ELL students: an HTML slide deck and an A4 student sheet per lesson,
played on the site with one shared player.

| Path | What it is |
|---|---|
| `player/` | The shared player: `player.js`, `player.css`, fonts (Andika, Lexend) and pdf.js. Every lesson uses it. |
| `<grade>-<title>/` | One lesson: `index.html` (slides + settings), `img/` (its pictures), `sheet.pdf` (the student sheet). |
| `index.json` | The list of finished lessons. The site reads it (through `_kit/patch_site_lessons.py`) to show ▶ READY and the paperclip links. |
| `_kit/` | The build kit: `lessons.py` (all lesson content as data, including Guide D notes for each problem), `render_site.py`, the sheet renderer, drawings, WRM picture crops. |

## Player
Slides: arrow keys, pen (P), highlighter (H), eraser (E), pencil size (thin, medium, thick; [ and ] keys, remembered in that browser), undo, the 🧰 Tools menu (this lesson's tools first, then the whole library), 👁 Answer, 📝 teacher notes (N).
Picking a problem: on slides with several problems, click one (or press ↑ ↓ or ▲ ▼, which work with the pen on) and it glows yellow, with its Guide D note glowing too. ⛶ full screen (F) is at the far left of the toolbar.
You Do pop-up: on the You Do slide, click a problem (or pick it and press ⤢ or Enter) to show it big for the whole class. The pen draws on it (each problem keeps its own marks). ◀ Back and Next ▶ on the pop-up, ↑ ↓, the toolbar ◀ ▶ and the arrow keys cycle through the You Do problems without closing it (after the last comes the first). ✕ Close or Esc closes it.
On answer slides (warm-up, check and You Do answers) each answer appears one at a time: press → or ▶, or click a question to show just its answer. Going back shows them all.
Tools: drag the blue dot on a piece (or the corner of a tool panel) to make it bigger or smaller; panels also have A− / A+. The 100 square has colours: pick one, then click or drag over squares (click again to clear, ⌫ erases).
📄 Sheet (S): the student sheet page by page, to write on with the same pens; 🖨 Print saves a marked copy as a PDF.
📘 Guide (G): a sidebar with Guide D notes for this problem, this part of the lesson, or the whole guide.
💬 Feedback (K): a note on the exact slide or sheet page, sent to the tracker (see `_kit/TRACKER_FEEDBACK.md`).
Marks and pieces are saved in that browser only. Link to a slide with `#slide=8`, to the sheet with `#sheet`.

## Add or rebuild a lesson
    cd lessons/_kit
    pip install weasyprint            # once (the drawings); the sheets are printed by Chrome through Playwright
    python3 render_site.py            # all lessons, or: python3 render_site.py G4_Multiples
    python3 patch_site_lessons.py ../../index.html ../index.json
Then check every slide, sheet page and answer before publishing.

## Student sheet layout (render_sheet2.py)
Page 1 is always I can + Warm-up + Check. Everything after is packed onto as few A4 pages as possible without any
problem going below its minimum size, then every page is stretched so it is full: the extra room goes to the problems
(bigger pictures and work space), never to empty margins. Target 4 pages; 5 only when the work needs the room.
A section bar stays with its first problem and the exit ticket stays whole.

Grid paper: every multi-digit addition or subtraction the student works out (both numbers 2 digits or more, including money
and decimals such as $2.50 + $1.25, answer to write)
gets written working space on square grid paper (6 mm squares), so digits line up in columns. The grid is 5 squares high:
a row for carried or exchanged digits, the first number, the second number with its sign, the answer, and a spare row for
crossing out and rewriting in subtraction. It is the digits + 2 squares wide: one column for the + or − sign and one for an
answer that grows a digit (a 5-digit problem gets 7 by 5; the $ sign and decimal point take no column of their own). On page 1 (warm-up and check, which must stay one page) and when a
sheet will not fit its pages, it is 4 squares high, never fewer; on page 1 it sits beside the calculation when there is room. Problems with a picture, bar model or drawing box keep their own work space. `gridify()` in
`render_sheet2.py` adds the grid; a check must confirm every such problem has one.
