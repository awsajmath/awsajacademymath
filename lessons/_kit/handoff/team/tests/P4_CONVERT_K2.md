# Convert the K–G2 unit test banks (branch `unit3-k2`) to the Phase 4 lesson test rules

The K–G2 session built its banks in the 28 Nov format: one test per track, versions named intervention / priority /
normal, 1–2 items per lesson, no `accept`, no read-aloud, no pre/post. Branch `streams-p4` has the Phase 4 generator
(`lessons/_kit/render_unit_test.py`) and the place value pilot (K.NBT.1, K.NBT.2, G1.NBT.1, G2.NBT.1) already in the new
format. The K–G2 banks are reusable: each needs a parallel post item per lesson and a few small edits. Nothing in the
generator has to change.

## Phase 4 rules the banks must meet (recap)

- One lesson test per unit and pacing: **Standard, Priority, Essential** (never "Intervention", never "normal").
  The calendar key `intervention` is read as Essential by `tests/tracks.py`; nothing to do in the banks.
- Each version is a **pre-test and a post-test**: parallel forms, same skills, different items, about 8 minutes.
- Item cap per form: **K and G1: 6, G2: 8**. When a pacing taught more lessons than the cap, the most central lessons
  go on both forms and the rest alternate pre / post, so every taught lesson is assessed once (more than 2 x cap
  lessons: the cap rises to n / 2 and the report says so). Short units take 2 or 3 pairs per lesson.
- CCSS code on every problem (student page and key), large SPED sheet format (unchanged).
- Every item has `kind`, `accept`, `normalize` (derived automatically from the answer boxes; add `accept=[...]` for
  other correct forms) and a read-aloud script (automatic; `say="..."` overrides it). K–G2 are always read aloud, so
  check the scripts on picture items.
- `lessons/tests/<slug>/items.json` is written for the Google Forms generator.

## Steps

All commands from `lessons/_kit` on a branch made from `streams-p4` (or after `streams-p4` is merged).

1. **Bring the banks and pictures over** (not the pilot place value banks, which are already converted here):

   ```
   git fetch origin unit3-k2
   git checkout origin/unit3-k2 -- lessons/_kit/tests/k2pics.py \
     lessons/_kit/tests/banks/K_CC_1.py lessons/_kit/tests/banks/K_CC_2.py lessons/_kit/tests/banks/K_G_1.py \
     lessons/_kit/tests/banks/K_G_3.py lessons/_kit/tests/banks/K_MD_1.py lessons/_kit/tests/banks/K_MD_2.py \
     lessons/_kit/tests/banks/K_OA_1.py lessons/_kit/tests/banks/K_OA_2.py lessons/_kit/tests/banks/K_OA_3.py \
     lessons/_kit/tests/banks/G1_G_1.py lessons/_kit/tests/banks/G1_G_2.py lessons/_kit/tests/banks/G1_G_3.py \
     lessons/_kit/tests/banks/G1_MD_2.py lessons/_kit/tests/banks/G1_MD_3.py lessons/_kit/tests/banks/G1_MD_4.py \
     lessons/_kit/tests/banks/G1_MD_5.py lessons/_kit/tests/banks/G1_OA_1.py
   ```

   Do **not** take `render_unit_test.py` or the place value banks from `unit3-k2`. Its one generator change (a lesson
   code written `K.CC.B.4 (readiness)` counts as the lesson's own code) is already in the Phase 4 generator. Do not
   take its `lessons/tests/` outputs either: they are rebuilt in step 7.
   G2 banks (other than G2.NBT.1) were not on `unit3-k2` when this was written; if they land later, treat them the
   same way. If none exist, build G2 from `--stub` exactly as G3–G5 were built (see UNIT3_SCALE.md).

2. **Imports.** Change each bank's `from tests.items import Q, B, ...` line to `from tests.items import *` (keep
   `from tests.k2pics import *`). This brings the Phase 4 helpers: `FB(n, d)` stacked fraction answer, `mixed`,
   `fbar`, `fline`, `grid_rect`, `rows_shape`, `rect_lab`, `poly_lab`, `bar_chart`, `table_svg`, `lineplot`,
   `clock` (dial numerals are skipped by the exam-repeat check), `angle_pic`, `sym_pic`, `reg_pts`, `hgrid`.

3. **Make every entry a list of pairs: `[pre, post, (pre 2, post 2, ...)]`.** The items of a lesson alternate pre /
   post. For each lesson:
   - keep the existing item as the **pre** item (index 0);
   - write a **post** item right after it: the same skill, the same picture type and difficulty, new numbers (never a
     lesson problem copied, never a domain exam number), answer computed, not guessed;
   - an entry that already has 2 items: if they are the same skill (only the numbers differ), they are already a
     pair; if they are different skills, keep them as pre 1 and pre 2 and add a post after each:
     `[A, A', B, B']`.
   - Order matters: the first pair is the one every pacing sees, so make it the lesson's core skill.

4. **Short units need more pairs.** Run `python3 render_unit_test.py --plan <unit>`: it prints each pacing's lessons
   and whether each goes to the pre, the post or both. A pacing with n lessons and n <= cap takes
   `k = min(3, cap // n)` pairs per lesson, so units with 1–3 lessons on a pacing need 2–3 pairs per lesson
   (K and G1: 1 lesson -> 3 pairs, 2 lessons -> 3 pairs, 3 lessons -> 2 pairs; G2: up to 4 lessons -> 2 pairs).
   A lesson that has fewer pairs simply gives fewer items (the test is shorter, no FAIL).

5. **Answer forms.** Most items need nothing: `kind`, `accept` and `normalize` come from the boxes (`B(...)`), circled
   choices (`ch(...)`) and stacked fraction boxes (`FB(...)`). Add `accept=[...]` when a child may write the answer
   another correct way:
   - a number with its unit after the box: `accept=["7 cm"]` (or `"7 cubes"`, `"7 children"`);
   - money: `B(5)` + `" QR"` gives a number; add `accept=["5 QR"]` (the normalizer then also takes `QR 5`, `5QR`,
     `5 riyals`);
   - time: `kind="time"` on clock items (`B("3:30")`); half past / o'clock wording goes in `accept`;
   - an old `accept="4 + 5 = 9"` string still works (it is added to the derived list).
   The gate FAILs an item whose own answer does not match its accept list, or whose kind is not one of number, text,
   choice, money, time, fraction, measure.

6. **Read-aloud.** The script is built from the prompt and the answer line ("Say: ... Point to the picture. Read:
   ..."). For K–G2 picture items where that reads badly (counting pictures, part-whole models), add
   `say="Say: \"How many apples? Count them.\" Point to the apples."`. Check a few in each key's notes table.

7. **Gate, render, look.**
   ```
   python3 render_unit_test.py --check-only K.OA.1         # items, alignment, forms (pre and post share no item,
                                                          # every taught lesson in pre or post), keys
   nice python3 render_unit_test.py K.OA.1                 # 6 forms (3 pacings x pre / post) + keys + items.json
   ```
   Fix every FAIL. Typical ones: `exam` (a number set from the domain exam: change the numbers), `forms` (the post
   item is identical to the pre item, or a lesson has no item in either form: add its post item), `language` (12
   words, a command verb first; the verb list now includes Add, Subtract, Multiply, Divide, Estimate, Convert, Solve,
   Name, Measure, Compare, Read, Shade, Plot, Start). K–G2 forms may run to 4 pages (big type is never shrunk).
   Look at one page per pacing as an image (`pdftoppm -r 40 -png -f 1 -l 1 ../tests/<slug>/standard-pre.pdf x`).
   Old `normal.*`, `priority.*`, `intervention.*` files in a unit folder are deleted by the render.

8. **Final run.** When every K–G2 bank passes: `nice python3 render_unit_test.py` (no unit) rewrites
   `lessons/tests/ALIGNMENT.md`, `lessons/tests/index.json` (`unit_tests`) and `lessons/tests/unit-tests.html`.
   Commit banks, `k2pics.py` and outputs; never commit `lessons/index.json`.

## Units skipped on `unit3-k2` (carry the reasons over)

- K.MD.4: no gradable code. G1.OA.2: only above-grade codes (normal track only). These stay without a test.
- G1.NBT.1, G2.NBT.1, K.NBT.1, K.NBT.2 (place value pilot) are already converted on `streams-p4`.

## Estimate

About 17 banks x 8–12 lessons: one new post item per lesson (about 180 items), plus extra pairs for the 1–3 lesson
units, then one render per unit (about 45 s each). Roughly the same effort as one G3–G5 grade.
