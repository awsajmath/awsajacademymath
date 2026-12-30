# Keys that look like a finished student page (Ana, 29 Dec 2026)

Red answers stand in the boxes, tables, number lines and part-whole circles, and a red ring stands around the right choice.
The red answer line stays only where the page can't say all of it (a drawing, a reason, working, more than one answer).

| File | What it does |
|---|---|
| `page.js` | runs on a key page, returns for each problem what goes in which box (`b`), drawn box (`c`), choice (`r`), word of a picture (`w`, `x`) |
| `draw.js` | works out what is drawn (`d`): the hands of a clock, points, lines and shapes on a coordinate grid; `draws.json`: the times or points where it can't read them |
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
