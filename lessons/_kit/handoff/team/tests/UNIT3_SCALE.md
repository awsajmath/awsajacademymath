# Lesson tests, Phase 4 (28 Nov, branch streams-p4): read this first

The three-version recipe below still holds, with these Phase 4 changes (handoff/streams/HANDOFF_STREAMS.md 5.3-5.6,
Phase 4 and "Tim's additions"):

- Versions are **Standard, Priority, Essential** pacing (the calendar key `intervention` is read as Essential;
  "Intervention" never names a pacing). Files: `lessons/tests/<slug>/{standard,priority,essential}-{pre,post}.pdf`
  (+ `.html`, `-key.pdf`, `-key.html`) and `items.json` (blank items + keys for the Google Forms generator).
- Each version is a **pre-test and a parallel post-test**, about 8 minutes: cap per form K-G1 6, G2 8, G3-G5 10 items.
- Bank entries are pairs: `[pre, post, (pre 2, post 2, ...)]`, each pair the same skill with new numbers.
  n lessons <= cap: every lesson on both forms, `k = min(3, cap // n)` pairs per lesson. n > cap: the `2 x cap - n`
  most central lessons on both forms, the rest alternate pre / post (every taught lesson assessed once; n > 2 x cap
  raises the cap to n / 2 and says so). Optional `CORE = [titles]` in a bank sets the most central lessons.
- Every item has `kind`, `accept`, `normalize` (derived from the boxes; `accept=[...]` adds forms; `kind="time"` etc.)
  and a read-aloud script (`say=` overrides). Rules and tests: `tests/normalize.py`, `tests/test_normalize.py`
  (`python3 -m unittest tests.test_normalize`).
- Gate adds: pre and post share no item, every taught lesson is in pre or post, item cap, every item's answer matches
  its own accept list. Prompt verbs now include Add, Subtract, Multiply, Divide, Estimate, Convert, Solve, Name,
  Measure, Compare, Read, Shade, Plot, Start, Work, Simplify, Link.
- New picture helpers in `tests/items.py`: `FB` (stacked fraction answer), `mixed`, `fbar`, `fbars`, `fline`,
  `grid_rect`, `rows_shape`, `rect_lab`, `poly_lab`, `bar_chart`, `dual_bar`, `line_graph`, `table_svg`, `lineplot`,
  `hgrid`, `clock`, `lineray`, `angle_pic`, `sym_pic`, `reg_pts`, `cuboid`, `coord_grid`. Clock numerals and chart
  axis numbers are marked `data-fixed` so the exam-repeat check ignores them.
- `--stub` writes `from tests.items import *` and the pair layout; `--plan` shows which lessons go to pre / post.
- K-G2 banks from branch `unit3-k2`: convert with `P4_CONVERT_K2.md`.

# Unit tests in three versions: how to build every unit (scale plan)

Tim, 28 Nov (UNIT_TEST_DESIGN.md, "Tim's decisions, 28 Nov"): one curriculum unit test per unit, in three versions,
**intervention**, **priority** and **normal**. "The pacing of intervention is 2 lessons, priority is 3 lessons, and
normal is 4 lessons [a week]. So I only want the lesson content that they encountered on the assessment."

The place value pilot is built this way (7 units, 21 tests): `lessons/tests/<unit>/{normal,priority,intervention}.pdf`
(+ `.html`, `-key.pdf`, `-key.html`), review page `lessons/tests/unit-tests.html`, report `lessons/tests/ALIGNMENT.md`.
This file is the recipe for the other units.

## What decides the content (do not choose lessons by hand)

`lessons/_kit/tests/tracks.py` reads the site's pacing calendar (index.html `<script id="__data">` -> `PACING.grades[g]
.weeks[i].t.{standard, priority, intervention}.st[]`; standard = "normal"). For one unit and one track the test covers:

- the calendar entries of that track that are **steps of the unit** (Units tab `step_titles` in unit_map.json, plus the
  steps of supplement units whose `test_with` is this unit), from week 1 up to the track's **test week**;
- leaving out exam / map entries, entries copied from another grade (`g` field), **enrichment** lessons and lessons
  with **no published page**; a lesson taught twice counts once (first week);
- test week = the unit's last week (or its supplements'), extended week by week while the track still brings a NEW
  step of the unit in the next week, never past the unit's domain exam week (slower tracks finish later).

Check it before writing anything: `python3 render_unit_test.py --plan G3.OA.1` prints each track's lessons (id, week,
codes) and the calendar notes (later test week, lessons taught before the unit weeks, repeats, left-out lessons).

## Steps for one unit

All commands from `lessons/_kit`. Machine is shared: run one render at a time (`nice`), never in parallel jobs above 2.

1. `python3 render_unit_test.py --list K-G2` (or `G3-G5`): the units of your band, lessons per track (I / P / N) and
   whether a bank exists. 70 units get a test (K-G5 units on the calendar; PK gets observation cards; supplements
   are tested with their core unit). A track with 0 lessons gets no test (the script prints SKIP).
2. `python3 render_unit_test.py --stub G3.OA.1` writes `tests/banks/G3_OA_1.py`: one entry per lesson any track
   taught, in calendar order, each with the lesson id, week, codes and its first You Do / exit ticket problems as
   comments (to match the skill and difficulty).
3. Fill each entry with **2 items** (`Q(...)`, helpers in `tests/items.py`). A test takes 2 per lesson when the track
   has few lessons (K 4 or fewer, G1-G2 6, G3-G5 8), else 1, so the first item is the one every track sees: make it
   the core skill of the lesson.
   - `Q("3.OA.A.1", "Fill in.", svg=..., work=frame("4 × 5 = ", B(20)), wrong=[("9", "added")])`
   - `ccss` = one of **that lesson's own codes** (lesson def or calendar), on or below the grade. If a lesson lists an
     above-grade code too (e.g. 1.NBT.B.2 + 2.NBT.A.3), test only the on-grade part.
   - Same skill and difficulty as the lesson's You Do / exit ticket, **new numbers**, never a lesson problem copied,
     never a domain exam number (the gate checks exam items, not lessons: check lessons yourself).
   - Answers in the markup: `B(20)` box with answer 20, `BS("&lt;")` symbol box, `BW("up")` word box,
     `ch("a", "b", right=1)` circle. Work the answer out (python), do not guess it.
   - Pictures where the lesson uses them: `b10`, `ten_frames`, `counters`, `cubes_rows`, `nline`, `round_line`,
     `pvchart`, `numbers_row`, `labeled`, `frac(n, d)` (stacked), or an svg.py drawing. No slash fractions, no US money.
   - Prompt: 12 words or fewer, starts with a command verb (Write, Circle, Fill, Count, Draw, Find, Round, Match,
     Color, Order, Use, Look) or How many / What / Which. Add `wrong=[(answer, what it means)]` for the key.
   - Reuse items from `tests/defs/<unit>.py` where a pilot def exists (only the place value strand has them).
4. `python3 render_unit_test.py --check-only G3.OA.1`: the gate (items + alignment). Fix every FAIL.
5. `nice python3 render_unit_test.py G3.OA.1`: prints the 3 tests and keys, then the layout check. Fix FAILs
   (usually a picture too wide: smaller `s=`/`W=`, or `wide=True` for a full-width cell). WARN `space` is fine.
   Page cap: K-G2 5 pages (the big type is never shrunk), G3-G5 4.
6. Look at one page of each version as an image (`pdftoppm -r 45 -png -f 1 -l 1 ../tests/<slug>/priority.pdf x`):
   it must look like the student sheets (one problem per cell, CCSS pill on every problem, boxes, pictures).
7. When your band is done: `nice python3 render_unit_test.py` (no unit: all banks) rewrites `lessons/tests/ALIGNMENT.md`,
   `lessons/tests/index.json` (`unit_tests`) and `lessons/tests/unit-tests.html`. Commit banks + outputs. Never commit
   `lessons/index.json`.

## The gate (render_unit_test.py; FAIL = the test is not printed)

- **item rules** (from render_test.check_content): valid CCSS, nothing above grade, decimals only from G4 (tenths,
  hundredths) and G5 (thousandths), no percent, no US money words, no slash fractions, prompt length / verb, every
  item has an answer, no domain exam item repeated.
- **alignment**: every item sits under a lesson that this track taught in this unit by its test week; the lesson is
  published, on-grade (the unit's grade) and not enrichment; the item's code is one of the lesson's codes, not above
  the grade and in the school's standards list (`window.CURRICULUM.standards`); every lesson the track taught has an
  item (WARN when it has fewer than the test takes per lesson).
- **layout** (check_test_layout.py): the lesson sheets' measured rules (overflow, box size and shape, digits,
  centering, splits), the page cap, the key on the same page plan, one numbered cell per item.

## Split by grade band (two helpers, or one per grade)

| Band | Units (core, on the calendar) | Notes |
|---|---|---|
| K-G2 | 32 (K 12, G1 10, G2 10) | read aloud; big type; counters, ten frames, base ten, number lines |
| G3-G5 | 38 (G3 11, G4 13, G5 14) | Explain items optional; fractions stacked with `frac` |

Place value (K.NBT.1, K.NBT.2, G1-G5 NBT.1) is done. Units with 0 lessons on a slower track (e.g. G1.OA.2, G3.MD.3,
G4.MD.4, G5.OA.1, G5.OA.3: normal only) get only the versions that have lessons. Order: by calendar week, so the
next tests Tim needs come first (`--list` is in that order).

## Files

- `lessons/_kit/render_unit_test.py`: generator (gate, print, keys, report, `--list`, `--plan`, `--stub`).
- `lessons/_kit/tests/tracks.py`: the calendar reader (lessons per track, test week, calendar notes).
- `lessons/_kit/tests/banks/<unit>.py`: one bank per unit (`UNIT`, `BANK = {lesson title: [Q(...)]}`).
- `lessons/_kit/tests/items.py`: item helpers (`Q`, boxes, pictures).
- `lessons/_kit/render_test.py`: the pilot pre-tests and the diagnostic ladder (unchanged; a full run also rewrites
  ALIGNMENT.md through render_unit_test.write_report, so neither drops the other's tables).
