# Draw the pictures of the challenge problems

Each lesson of our elementary math site (Pre-K to Grade 5, English learners and students with special needs) gets new open problems with more than one right answer. They are written (`data/<file>.json`). You draw the pictures: **one empty picture for the student, and marks that finish it** (shown when the teacher presses Show answer).

Work in `/home/claude/awsajacademymath/lessons/_kit/lesson_challenge/`. Write ONLY `pics/<your file>.py`. Read first: `lc_draw.py` (all of it), `pics/g1-b.py` (the example).

## What to do
1. `python3 look.py <file>` prints which problems still need a picture or marks, and makes pages in /tmp/look/<file>-N.png. Give your own OUT folder: `python3 look.py <file> /tmp/look-<file>`.
2. `draw` with `"pic"`: write `P['<slug>.<y or e>'] = lambda: (S(640, h, ...), [marks])`. Follow the description exactly: numbers, order, labels, colors.
3. `draw` with a ready-made kind (`blank`, `grid`, `dots`, `line`, `axes`, `clock`) needs only marks: `P[key] = lambda: Grid(15, 6).rect(1, 1, 4, 3, label='12') + ...`. Build the same object with the same values as in the data. You may return (picture, marks) when the ready-made one is not clear enough (for example a number line that needs other labels).
4. `cards`: nothing to do, unless the prompt asks students to draw or color and there is no room for it: then `cards_and([...], Blank(1))`.
5. The finished picture shows **the sample answer of the problem's `lines`** (the numbers in `{ }`), in order: way 1 in box 1. With no lines, the example in `open` or `also`. Check it against the prompt: it must be a right answer and mathematically exact (equal parts equal, angles and scales exact, counts right). Compute positions, never guess them.
6. Look at EVERY page you make (Read the png). Fix: words that touch, tiny things, marks not in place, things cut off, two ways that look the same, a picture that gives the answer away.

## Look
- 640 wide, height 60 to 400 (best 150 to 300). Few things, large. Labels 22 or bigger. Plain and calm, no shiny or game look, no decoration, no faces on math objects (a pictogram's smiley is fine). Colors of `lc_draw.py`.
- The empty picture never shows the answer. The slide already has the prompt, the number lines and the answer boxes under it: do not draw them again. No title in the picture.
- Drawings of real things (cup, tree, fish, apple): simple, a few shapes, right away clear. Helpers that exist: `defs/_pk_a.py` `pkpic(name, cx, cy, size, color)` returns svg parts for many things (see its names), `defs/_g1_shapes.py` `solid(name, size=, color=, hidden=False)` for 3D shapes, `svg.py`, `lessons.py` coins_svg and notes_svg (Qatari riyals and dirhams), `clock.py`. The lesson's own def file `defs/<slug with _>.py` shows how that lesson draws its pictures: use the same kind of picture when the description names it (for example "the lesson's map", its bar graph, its ruler). Put a finished svg into yours only with `put(svg, x, y, w=...)`: an svg inside an svg prints cut.
- Marks: only the kinds in the top of lc_draw.py, in the picture's own units. A drawing a student makes (a tree, a cup) is made with `path` and `paint` marks; keep it simple.
- Money: QR 5, 50 dh. US words. No em dashes.
- Write small helper functions at the top of your file and reuse them.

If a problem itself is wrong or cannot be drawn clearly, draw the nearest clear picture and report it; do not edit the data. Do not start other agents, do not commit, do not touch other files. Finish when `look.py` says 0 without a picture and 0 faults, and you have looked at every page. Reply under 150 words: how many, and the problems I should look at (key and why).
