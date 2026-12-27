# Mixed review days: how to make them

Tim, 27 Dec 2026 (second audit #44): the last weeks of the year must not repeat old lessons. Each repeat day becomes a
mixed review day: **8 new problems from 4 old lessons**. Problems 1 to 4 are done together (one from each lesson), 5 to 8 alone
(one from each lesson, in another order), so students choose the method each time.

Look first at `lessons/g3-mixed-review-1/` to `-9/` (live), made by `defs/_g3_mixed.py` (72 problems) and `defs/_mixed_review.py`.

## Rules
- The 4 lessons of a day are from 4 different topics, all taught before that week in **Standard** (`handoff/scripts/pacing.json`),
  most of them in Priority too. Titles exactly as in `lessons/index.json`. Do not use one lesson on 2 days unless you run out;
  put must-know work first (adding, subtracting, place value, the times tables, fractions of the grade).
- New numbers and new stories. Never a problem that is already in the old lesson, on another review day, or on that grade's tests.
- US words and spelling. Short sentences for ELL and SPED students. No em dash. Names that fit Qatar. Money is riyals and dirhams.
- Mathematically correct: the picture shows the problem's own numbers, true to scale. The picture never gives the answer away.
- A picture on the slide whenever it helps. Kindergarten to Grade 2: nearly every problem has a picture, and the words can be read
  aloud in one breath. Use the picture helpers of the old lessons (find the lesson's def in `defs/`, import its drawing function).
- **3 Best tools for each problem**, each set up with the problem's numbers so it works all the way through to the answer.
  Copy the set-ups from the old lesson's own problems (`best=` / `tools=` in its def). Avoid "perimeter" and "venn".
- `steps`: 2 to 4 short written steps with the numbers; the last one says the answer. `say`: 3 lines, 2 short ideas (max 7 words)
  and the answer line. `wrong`: a real mistake, worked out ("Adds: 4 + 6 = 10."). `hands`, `draw`: what to do with objects, what to draw.
- Text only in the problem's `prompt`, picture and answer boxes (`work=fr("{B} apples")`, `choices([...])`). Look at `_g3_mixed.py`.

## Make them
1. `defs/_<name>_mixed.py`: the problems, one function for each kind of problem (so the wording stays the same), and `make(n)`.
   `defs/<grade>_mixed_review_<n>.py`: 3 lines each, as `defs/g3_mixed_review_1.py`.
2. `python3 lessons/_kit/mixed_review_build.py G2 1 2 3` builds pages, sheet, Steps, Class echo, teacher notes. The sheet must be 2 pages.
3. `python3 lessons/_kit/mixed_review_build.py --marks` makes the Show answer marks and packs the word files (the browser reads the
   packed copy: skip this and you see OLD Steps).
4. `node lessons/_kit/mixed_review_look.js g2 1,2,3 /tmp/look_g2`, then LOOK at every picture: slide, Show answer, end of Show me. It also plays
   every Best tool; it must say 0 to look at.
   - Show me must end on a finished picture that fits the last step: no "?" left, no wrong number, no empty box. When the player's own picture
     is wrong, give the problem `keep=[one picture for each step]` (kinds: `player/cpa_types.js`, search "GH."; helpers in `_mixed_review.py`).
     Two short steps can be joined by the player: write them as one step then, and give one picture.
5. `handoff/team/tests/mixed_review_solve_<name>.py`: `DAYS = {"g2": range(1, 11)}` and `solve(q, svg, body)`, which works out every answer
   again from the words and the picture on the slide, never from the def. Helpers to read pictures are in `mixed_review_check.py`.
   Run `mixed_review_check.py g2 1 2 3`: 0 faults.
6. The calendar: add the weeks to `PLAN` in `review_days.py`, run it, then the scripts in its header, `build_number_fluency.py`,
   `check_copies.py`, `publish.py --write`.
7. Steps ask before they tell: a problem whose steps hold no question gets one in `steps_ask/<grade>.json` (`steps_ask.py`). `--marks` puts the
   questions back into the word files, so run it after a day is built again.
8. `node lessons/_kit/slide_check.js g2-mixed-review-1 ...` reads every slide with Show answer pressed, the last one (You Do answers) too.
