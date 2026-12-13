# Materials lists (M9)

One JSON file per lesson: `lessons/_kit/materials/<slug>.json` (935 lessons, PK to G5).
Print page: `lessons/_kit/materials/print.html?lesson=<slug>` (several: `?lesson=a,b,c`), with a Print button; A4, tick boxes.
`index.json` has the item catalogue and, per lesson, the list of manipulative ids.

Rebuild after lesson changes: `python3 -I lessons/_kit/materials_build.py`

## Fields in `<slug>.json`
- `manipulatives`: ids of the hands-on items the lesson uses (lesson items first, then warm-up/check only).
- `materials`: one row per item:
  - `item` (name), `amount` (ready-to-print text, e.g. "10 counters per student (110 for the class with the teacher set)"),
  - `per` (`student`, `group` of 3 or 4, or `class`), `per_amount`, `class_total`,
  - `type` (`print` = from the printable library, `real` = real object), `print_instead` (stand-in for a real object),
  - `used_in` (`lesson` or `warm-up or check only`), `example` (the step that needs the most), `sources` (problems).
- `printouts`: the lesson's own papers (sheet.pdf, cards.pdf, extra.pdf) with amounts.
- `screen_tools`: the on-screen tools of the lesson.
- `support_line`: the old "Support" line of the Student sheet note, for comparison.

## How amounts are worked out
Class of 10 students, per student, class total = 10 student sets + 1 teacher set (Tim, 8 Dec).
The per-student amount is the biggest single build in any problem's Concrete (hands-on) steps
("Put 14 counters on 2 ten frames" = 14 counters, 2 ten frames; "Build 67 and 28 with rods and cubes"
= 8 rods, 15 cubes; "Put 3 cubes on each of 4 plates" = 12 cubes), rounded up to a tidy number and capped.
Real-only objects (balance, jugs, meter stick, dice, 3D solids) are per group of 3 or 4.
Items named only in the Support line get a default amount.

## Printable materials and the one-PDF lesson kit (11 Dec; moved 13 Dec)
lessons/_kit is not on the live site (publish.py EXCLUDE), so the kit's runtime files are in **lessons/materials/**:
- `lessons/materials/printables.js`: the printable library (top 15, Ana's order). A4 pages drawn as SVG in mm, true to
  size at 100%, straight dashed cut lines edge to edge, round pieces in square cells. `sheetsFor()` works out copies for
  the class (10 students + 1 teacher set); `variantFor()` picks the number line, track, chart and place value mat.
- `lessons/materials/print/<id>[_<variant>].pdf`: the pages, pre-rendered. Rebuild after changing printables.js:
  `node lessons/_kit/render_printables.js` (Playwright).
- `lessons/materials/lists/<grade>.json`: the served copy of these lists (only the fields the kit page uses), one file
  per grade to keep the file count low. Written by `lessons/_kit/materials_publish.py` (materials_build.py runs it).
- `lessons/materials/print.html?lesson=<slug>`: every printable ticked; the teacher unticks what they have.
  **Print kit (one PDF)**: the list, one copy of each ticked printable, one copy of each ticked lesson paper; the list
  says how many copies to make (Tim, 11 Dec). Each row also has a copies number and **Print this** (Tim, option A).
- `TODO.md`: the printables still to make.
