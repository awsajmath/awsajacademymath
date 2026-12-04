# audit-assessments: status (4 Dec, third account sub-session)

Branch `audit-assessments` (GitHub only, nothing deployed, never pushed to main). Brief: `handoff/subsessions/audit-assessments.md`.

## Done
1. **Audit report fixes for assessments** (`handoff/mockups/audit/REPORT.md`):
   - A1 to A6 (Google Form keys), B (key rings the right choice), C1 (G3 equivalent-fraction answer lines): done by the earlier sessions, checked and kept.
   - C2: G1 compare answer line now matches the blocks (G1_NBT_1 standard pre/post 6, G1 place value rung pre/post 5): "2 tens 3 ones [ ] 1 ten 7 ones" and so on.
   - C3: G4 rung bar end label 30 (pre) and 21 (post), not 20.
   - D: "4.NF.B.3.b" written "4.NF.B.3.B".
   - E2/E3 inside assessments: spotted, striped, cookie(s), candies, math, tally "groups of 5", "an 80°", "an 8 cm", "subtraction facts" (56 files, 275 changes; `lessons/_kit/tests/tests_wording.py`).
   - Every changed paper and key re-printed (`lessons/_kit/tests/rebuild_pdf.py`, checked pixel-identical to the generator's PDFs on an unchanged form); `paper_cutouts.py` re-run on every changed folder.
2. **fix-answer-choices merged** (commit a78148df).
   - The 13 units with a fixed choice item were re-rendered with the fix branch's generator (its unrendered key-box change included); the geometry rungs K, G1, G5 keep the fix branch's build (today's pathways pick different rung items, so a re-render would change the rung assessments).
   - The audit's hand fixes were put back on top (`lessons/_kit/tests/reapply_audit.py`): forms with no fixed item are the audit's copies; in fixed forms 54 audit item fixes re-applied and the G3 fraction answer lines re-applied; for the 24 fixed problems the generator wins (multi, splits, mistakes).
   - **Proof:** `python3 lessons/_kit/tests/check_choice_agree.py` checks every items.json: each single-choice Form item has exactly one right option; each multi (checkbox) item has every `accept` among its choices; the student paper prints the same choices; the key rings exactly the right ones. Result: **314 Form choice items (287 single, 27 multi), 0 failures.** The fix branch's own check (`handoff/fix-answer-choices/scripts/check_choices.py`): 398 choice items, 0 with no right option, 0 bad multi, 0 duplicate choices.

## Step 3: site-wide wording pass (outside lessons/tests): counts first
Tool: `python3 lessons/_kit/tests/wording_pass.py` (dry run) / `--apply`. Full table: `handoff/audit-assessments/wording_counts.txt`.
Scope: tracked .html, .js, .json, .mjs outside `lessons/tests/`, `handoff/`, `lessons/_kit/` (generators), `lessons/index.json`. Not .css or .md notes.
Code is protected: in JS, JSON and `<script>` only prose string literals change (never keys, ids, URLs, file names; strings with "|" are lookup keys and are skipped); in short labels the spelling is kept.

| Rule | Changes | Where (most) |
|---|---|---|
| "TA" -> "instructional assistant" | 1,110 | lesson pages ("run the TA pre-teach"), old/ |
| "test" (the noun: an assessment) -> "assessment" | 483 | "a test question", "test format", "unit tests", "pre-tests" |
| US spelling | 1,946 | sweets 814, subitising/subitise 524, spotty 158, biscuit(s) 231, stripy 95, labelled 42, practise 39, maths 12, recognise 11, metric -metre words 13, colour/centre/cancelled 5 |
| em dash -> comma | 53 | home app (index.html), old/, feedback page |
| **Files** | **586** | |

**Left alone on purpose (questions below):**
- The verb "test" (try or check): "Test each corner", "we test Tiny's idea", "test which nets make a cube" (about 1,800). It does not mean an assessment.
- **Lesson titles** with UK spelling (384 places, e.g. "Recognise a half", "Conceptual subitising"): they are White Rose step names and the home app looks lessons up by title ("G1|recognise a half"), so changing them needs a coordinated rename in the generator and `lessons/index.json`.
- The lesson generators (`lessons/_kit/defs`, `render_*.py`) still hold the old words, so a re-render of a lesson page brings them back.

3. **Wording pass applied** (commit ca59b8b6): the counts above, plus 6 noun uses fixed by hand ("OPEN THE ASSESSMENT", "lesson assessments for this unit", "strand assessment on Day 1", "Two kinds of assessment", "Three ways to take an assessment"). The vendored pdf.js was left alone. The home app's code still compiles (`node --check`).
4. **Screenshots** (1366 x 768, before = main, after = this branch), in `handoff/audit-assessments/shots/`:
   - `g1-compare-q6-before.png` / `-after.png`: the answer line now matches the blocks (2 tens 3 ones [ ] 1 ten 7 ones).
   - `g3-fractions-key-q2-before.png` / `-after.png`: "Circle all": option 5 letter circles, the key rings A and C, the answer box no longer overlaps the choices.
   - `g5-shape-key-q8-before.png` / `-after.png`: "every name for this rhombus": option 5 list, key rings quadrilateral, parallelogram, rhombus (a checkbox question on the Form).

5. **Tim's answers to the fix-answer-choices questions** (coordinator, 4 Dec; `handoff/SPED_ELL_DECISIONS.md`):
   - The mistake notes are listed, every one, in `handoff/answer-choice-fix/REPORT.md` (25 questions, made from items.json).
   - G1 "Circle the odd one out" is split in two (`choice_fixes.split_odd_one_out`): circle the odd one out (A, B, C), then "Look at the odd one out. It is the only one with a ___. Circle." (curved surface / flat face / corner; mistakes noted). G1.G.1 re-rendered, audit item fixes re-applied, cut-outs re-made; Standard pre now 9 questions, Priority pre 7. `forms-manifest.json` and `COWORK_FORMS_PROMPT.md`: 3,994 questions.
   - G2 bowls and plates stays 3 questions; lettered lists and joined boxes wait for the joined-box job (nothing applied).

## Tests (port 8984)
- `menus_test.js`: 110 passed, 0 failed.
- `lessonlist_test.js` 2879 / 0 failed; `toolfb_test.js` 247 / 0; `tools_aplus_test.js` 256 / 0; `guide_tabs_test.js` 828 / 0.
- `checker_test.py` 2078 / 0 failed (after putting back "rectangular prism" in g1-shape key notes, which the re-render had turned into "cuboid"; also fixed in choice_fixes.py); `cards_test.py` 26303 / 0 failed.
- `nopencil_test.js` (3 of its 4 passes ran; the 4th, 1920x1080 classic, stopped when the browser closed): 21 failures, all in PK No-writing cards. 18 are the 6 position answers the audit lists in F3 (pk-make-pairs-odd-and-even pre-1, pk-my-day-and-night exit-0, pk-patterns-and-relationships pre-1, pk-play-with-and-build-doubles pre-0, pk-replicate-and-build-scenes-and-constructions pre-1, pk-select-shapes-for-a-purpose wedo-3), failing in every pass; 3 are one-pass "point adult" flakes (pk-1-less, pk-build-numbers-beyond-10-14-20, pk-how-many-did-i-take-away). None comes from this branch: 4 of those lessons are unchanged here and the rest only had a tool label respelled ("Subitizing flash"). Lesson cards are outside this brief (audit F).
- `check_choice_agree.py`: 314 choice items, 0 failures. Unit render gate: 13 units, 0 FAIL.

## Left
- Inside lessons/tests the papers still say "Unit test", "Pre-test", "Post-test" (from `render_unit_test.py` / `render_rung_test.py`); step 3 was outside lessons/tests only. Changing it needs the generators and a re-render of every assessment.
- Number answers on the assessments outside the 24 fixed items still use one wide box (DESIGN_RULES 1); a global job (fix-answer-choices question 4).
- Not in this brief: F (No-writing card answers, lesson pages), G cosmetic cut-outs, D grade codes (196 items with only below-grade codes need a teacher's choice of on-grade code).
- The screenshots in `handoff/answer-choice-fix/` are from the fix branch's first render; not retaken (the 3 before/after pairs above are current).
- `handoff/fix-answer-choices/scripts/drift.py` and `tidy.py` now compare with `origin/main` (was `old-github/main`, which this repo does not have).

## Questions for Tim
0. G1 split question 8: its word choices are lettered A, B, C, the same letters as the shapes above them (A cube, B prism, C sphere). Recommended: number the shapes 1, 2, 3 in part 2, or drop the shape letters there; or leave it for the joined-box/choices pass.
1. Verb "test" ("Test each corner"): leave it (recommended), or change to "check"?
2. Lesson titles with UK spelling ("Recognise", "subitise"): rename everywhere in one go later (recommended, needs the generator and lessons/index.json), or keep the White Rose names?
3. Should the same wording pass run on the lesson generators (`lessons/_kit/defs`) so a re-render keeps it? Recommended: yes, as its own small job.
