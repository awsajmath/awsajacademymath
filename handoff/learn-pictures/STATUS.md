# M8 (job 1d-2): Learn slide picture as its own block

Branch `claude/project-thread-80ena3`. Ana chose (11 Dec): change the renderer, then rebuild only the Learn slide in each
lesson page, not a full re-render (a full re-render of one lesson also changed its warm-up, sheet and PDFs).

## What changed
- `lessons/_kit/render_html.py`: the Learn slide writes `<div class="learn lsplit">` (key words only) and the picture
  `.lvis` after it, as its own block.
- `lessons/_kit/learn_split.py`: makes the same change in built pages (`python3 learn_split.py ../ --write`). Checked:
  on 4 lessons (G2 Pounds and pence, G2 Add 10s across a 100, G3 Perimeter of a rectangle, G3 Plot coordinates) a full
  render with the new renderer gives the same Learn section, byte for byte. Run on all 935 lesson pages (3 have no Learn).
- `lessons/player/player.js`: `.learn` counts as a picture only when it still holds `.lvis` (old pages); new pages get
  the picture rule's layouts, plus `learnSide`: key words beside the picture, rule and "Say it" under both, words at
  1x down to the 0.75x floor, the key words column at 50/60/70% of the width; the layout with the biggest picture wins.
- `player.css`: the `fillearn` grid for that layout. `slide_fit3_audit.js`: same `.learn` rule, and `--sec=Learn`.

## Measured (1366x768, every 5th lesson, 186 Learn slides; `learn_measure.js`)
| | before (main) | after |
|---|---|---|
| picture size, share of the slide area's height or width (avg) | 0.78 | 0.72 |
| pictures meeting the 85% rule | 48 | 34 |
| Learn slides with key words under the 0.75x floor | 40 | 0 |

The "224 -> 37 misses" on main counted the whole `.learn` block (key words + picture) as the picture. Measured on the
picture alone, most Learn slides miss the rule before and after. main's growLearn reaches bigger pictures by shrinking
the key words (down to about 0.5x on 40 of 186 slides). With the 0.75x words floor, a Learn slide with 3 key words,
Arabic lines, a rule and a "Say it" line has no room for an 85% picture.

## Question for Tim
Keep the words floor (this branch: words readable, pictures a little smaller), or let Learn key words go under 0.75x
so the picture can be bigger (main today)?
