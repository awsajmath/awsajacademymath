# fix-answer-choices: status (stopped for handoff, 4 Dec)

Branch `fix-answer-choices` (GitHub only; never pushed to main, nothing deployed). Task: audit 05 (`handoff/audits/05-answer-choices.md` on `audit-reports-4dec`), the 24 multiple choice questions whose key was not one of their choices, so the Google Form could not score them.

## Done (commit ba69eb5ba, outputs re-rendered and re-cut)
- **Fix layer** `lessons/_kit/tests/choice_fixes.py`, applied in `render_unit_test.build_items` (so every pacing, pre and post, and the rung assessments, which call `RU.build_items`). Keyed by (source lesson id, problem label). Lesson defs are not changed.
  - `accept` and the key are the exact choice text (G1 shapes "C"/"B", "fewer", "8:15 p.m.", "book", "spoon", "True", "angles 60° and 60°").
  - "Circle all" / "every name" items: `"multi": true`, every right choice in `accept` (G1_MD_4, G2_MD_5, G3_NF_1, G4_NF_3, G5_NBT_1, G5_OA_3, G5_G_1 names). 24 multi items in all.
  - G5_OA_3 key complete and checked by code: (2 + 4) × 4 = 24, 48 ÷ (4 − 2) = 24, 30 − 3 × 2 = 24; 2 + 4 × 4 = 18.
  - G4_NF_3: the stacked-fraction choices now read whole ("6/10", "6/100"; were "6" and "6"); `choices_of` and the key's red ring read nested spans.
  - **Splits** (one question per item): K_G_1 "Count the sides" (number, digit box) + "Circle the name/shape" (choice); G2_OA_2 into 3 items (30 ÷ 6, 30 ÷ 5, each with its own bar; then bowl or plate); G4_OA_1 "Write the next 2 numbers" (11, 14; Form also takes "11 14", "11; 14") + "What do you notice?" (choice). Gate: a split counts once for the pre/post parallel check; each part's number sentences must be true.
  - `mistakes` map in items.json (and in the key's answer text) for every wrong choice of every fixed item.
  - Fixed items print option 5 choices (letter circle + bare choice, one per line at the bottom; picture letters as a row of circles). Split number answers use one box per digit at the DESIGN_RULES size (`dgt` boxes in `render_sheet2.py`, red digits on the key).
- `handoff/COWORK_FORMS_PROMPT.md`: multi items become checkbox questions (all of `accept` correct); `mistakes` is key only; 3,992 questions.
- `lessons/tests/forms-manifest.json`: question counts updated (G2.OA.2 30, G4.OA.1 51, K.G.1 48, rung Geometry K 15; total 3,992).
- Forms with no fixed item were reverted to main (only the forms that hold a fixed item changed). Unit items.json: no other item changed (script check). `lessons/tests/index.json` and `layout-units.json` not committed.
- Rungs: Geometry rungs were rendered with `pathways.json` from 940c9c2c4 (their build commit), because today's pathways pick different items. Rung K, G1, G5 kept; PK, G2, G3, G4 reverted to main.
- Check run on this commit: 395 choice items, **every one has at least one `accept` value that is one of its choices**; every multi item has all its `accept` values among its choices; no duplicate choices. Strict "every accept value is a choice" is 170 of 395: the rest are case and alias variants (e.g. "no", "n") the Form ignores; they were left alone on purpose.

## Left to do
1. **Uncommitted-then-committed code not yet rendered** (in the WIP commit after ba69eb5ba): the key's answer box for fixed items now shows the answer only, in the flow under the CCSS tag (the long answer-with-mistakes box overlapped the choices, e.g. G3_NF_1 letter D); mistakes stay in the key's notes table and items.json. Picture-letter circles made smaller so 4 fit in a narrow card. Split number items print no answer box (the red digits show it). **Re-render needed:** `bash handoff/fix-answer-choices/scripts/full.sh` with `python3 -m http.server 8984` serving the repo root (about 20 minutes; it renders the 13 units and the geometry rungs, re-cuts, reverts untouched forms, regenerates the review pages and runs the checks). Then commit by explicit path.
2. Screenshots in `handoff/answer-choice-fix/` (paper and key of each changed question) are mostly from ba69eb5ba; retake with `scripts/shots.js` after step 1 and look at each.
3. Write `handoff/answer-choice-fix/REPORT.md` (each fix: ids, before/after, mistake notes; renumbered ids; overlap list below).
4. Run `node lessons/_kit/handoff/team/tests/menus_test.js 8984` (0 failed), then `git checkout -- lessons/_kit/handoff/team/qa`. Not run yet.
5. Push.

## Ids that moved (splits; cut-outs re-made)
K_G_1 standard/priority/essential pre (+2 each), G2_OA_2 standard/priority pre and post (+2 each), G4_OA_1 standard/priority/essential pre (+1 each), RUNG_geometry_K pre (+1). Run `scripts/drift.py -r` for the full old -> new list. RUNG_geometry_G5 items 1 and 2 (G5_The_first_quadrant) also changed: that lesson was republished since the rung was built, so a re-render picks different problems.

## Overlap with `audit-assessments` (not merged)
That branch hand-patched answer/accept in items.json (same 24 items: single keys, e.g. "plate", "square", joined multi keys) and key pages. Both branches change: items.json of g1-shape, g1-time, g2-multiplication-and-division-b, g2-statistics, g2-time, g3-fractions, g4-decimals-tenths-and-hundredths, g4-multiplication-and-division-a, g5-place-value, g5-projects-taskmaster, g5-shape, k-mass-and-volume, k-shape, rung-geometry-g1, rung-geometry-g5, rung-geometry-k; and key pages (html and pdf) in those folders, plus g3-fractions paper pages. Full list: `comm -12 <(git diff --name-only old-github/main...fix-answer-choices | sort) <(git diff --name-only old-github/main...old-github/audit-assessments | sort)`. Suggestion: for these 24 items take this branch (it is generated, has multi and splits); re-apply audit-assessments' other item fixes on top, or regenerate after merging both generators.

## Questions for Tim
1. Mistake notes the audit did not give (I wrote them): G1_MD_4 (mixes up day and night), K_MD_2 spoon/bucket, both G5 True/False, RUNG G5 triangle angles (over 180°), G2_MD_5 blue (7 cars) and yellow (3 cars) — the audit's "yellow = exactly 8" does not match the picture. OK?
2. G1 "Circle the odd one out" still asks a second thing on paper ("It is the only one with a ___."). Split it too?
3. G2 bowls/plates became 3 questions (two divisions and the choice). OK, or keep the two divisions as one item?
4. Option 5 and digit boxes are only on the fixed items; the rest of the assessments still use boxed choice cards and wide boxes. Do a global change separately?
