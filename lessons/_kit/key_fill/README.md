# Keys that look like a finished student page (Ana, 29 Dec 2026)

Red answers stand in the boxes, tables, number lines and part-whole circles, and a red ring stands around the right choice.
The red answer line stays only where the page can't say all of it (a reason, working, more than one answer).

| File | What it does |
|---|---|
| `page.js` | runs on a key page, returns for each problem what goes in which box (`b`), drawn box (`c`), choice (`r`), word of a picture (`w`, `x`) |
| `draw.js` | works out what is drawn (`d`): clock hands and coordinate grids by itself; coloring, matching, crossing out, counters, jumps, arrows, bars, angles and more from `draws.json`, about 1,300 questions in short words such as `c 0-3` or `nj 3:5,5:8` (the list of words stands at the top of `keyDrawSpec`) |
| `solve.js` | runs `page.js` on a list of pages |
| `fixes.json` | right values, checked by eye, for the problems `page.js` would get wrong or can't read; `skip` keeps the red line |
| `apply.py` | writes them in the assessment keys (`lessons/tests/**/*-key.html`) |
| `lessons.py` | writes them for the lesson keys in `../key_fills.json`; `add_keys.py` puts them in the page, `player/sheetkey.js` draws them when `?key` is open |
| `box_digits.py`, `box_small.json` | assessments: a digit box for each digit instead of one wide box; the size where the full one does not fit |
| `../key_boxes.py` | the check (also in `before_publish.py`): the number in each box is the one in the answer line, every sum with its boxes is true |
| `sheet_digits.py`, `sheet_small.json` | the same for lesson sheets and Extra Practice |

## After a change to a problem or its answer
Assessments: `solve.js OUT.json <key>.html`, `apply.py OUT.json`, then `answer_boxes.py --pdf` on the pages in `OUT.json.pages`.
Lessons: `solve.js OUT.json <sheet>.html`, `lessons.py OUT.json`, `add_keys.py`. `add_keys.py` names the problems whose answer
changed since: their boxes stay empty and the red line says the answer, so an old number never stands in a box.

Look at the new key pages: `page.js` reads the answer line, and an answer that names numbers in another order than the boxes
lands in the wrong box. The digits of a stacked fraction or "a number, any one works" must not become digit boxes.

## Drawings
`draws.json` names the parts of a picture by their number in it (`keyShapes`). The key of a line is the `sig` of the question, or `page#question` for one page whose picture is different.
When a picture changes, look at its key again: the numbers may stand for other parts. `solve.js` says "the drawing does not fit the picture" only when a part is gone.
A question with no one right picture ("Draw what you will do tomorrow") has no line here and keeps only its red answer line.
