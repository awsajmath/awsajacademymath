# Picture and answer box audit: plan (4 Dec)

Tim's decisions (4 Dec answers):

| Topic | Decision |
|---|---|
| Answer boxes | One box per digit on every paper, like the slides. Commas and decimal points printed between boxes. |
| Box size | Decide from samples of real problems per grade (`handoff/mockups/answer-boxes/`). |
| Long numbers | Shrink only as much as needed to fit on one line; never wrap. |
| Slides vs paper | Same boxes (count and order) as the slide, drawn in paper style. |
| Hands | Original drawings that follow Tim's reference sheet (palm out, folded fingers under the thumb). We do not copy the reference art, because it is a third party's copyright. Light, brown and dark brown, mixed on every page. |
| Finger order | 1 index; 2 index and middle; 3 adds ring; 4 adds little; 5 open hand. |
| Faults that matter | Wrong or unclear count; picture looks unfinished; details that don't match (arrowheads off line ends); cut off or overlapping. |
| Scope | Everything: assessments and keys first, then lesson sheets, slides, No-writing cards. |
| Done means | Every problem picture checked by eye. Automatic checks first. Tim approves a sample per grade before the rest is fixed. |
| Answer keys | Same boxes as the student paper, answer digits in red. |
| Choice cards | Labeled A, B, C; replace the stacked layout (options in `handoff/mockups/stacking/`). |
| ×/÷ 10ⁿ charts | Try number-line hops instead of long arrows (samples in `handoff/mockups/hops/`). |

## Blocker found
The assessment renderers are **not on GitHub** (on no branch): `lessons/_kit/render_strand_test.py`, `lessons/_kit/paper_cutouts.py`, `lessons/_kit/tests/strand_items.json`. Only `paper_cutouts.js` and an older `render_unit_test.py` (on the 28 Nov branches) are there. They were in the old container. Until they are pushed, assessments (Measurement, PK4 Q1) can't be re-rendered from GitHub.

## Phases
1. **Shared parts first (one change, used everywhere).**
   - Digit box component: size by grade band, shrink-to-fit, printed punctuation, red key mode.
   - Hand set 0 to 5, three tones, left and right.
   - Lettered choice layout.
   - Hop chart for ×/÷ 10ⁿ.
   Each one is built once in `lessons/_kit` and used by the sheet, slide, assessment and card generators.
2. **Automatic checks (script, every page, every grade).** Render every paper to images and data, then flag:
   - answer box count differs from the slide's for the same problem, or box under the grade's minimum size;
   - anything clipped by its card or page, or overlapping text or another drawing;
   - arrow and line ends that don't meet their arrowheads (SVG geometry check);
   - counted pictures whose drawn count differs from the number in the source data;
   - unlettered choice cards, stacked choices.
3. **By-eye pass (agent team, one agent per grade, PK4 to G5, in parallel).**
   - Each agent views every problem picture in its grade: assessments and keys first, then sheets, slides, cards.
   - It logs each fault in one shared table: item id, file, fault type, screenshot.
4. **Tim reviews a sample.** About 10 fixed problems per grade, before and after. Then fix the rest.
5. **Fix and re-render by grade.** One branch per grade. Tests pass, then merge to main and push. Re-run the paper cut-outs after every assessment re-render.
6. **Final check.** Re-run the automatic checks: 0 flags. By-eye spot-check 5% of every grade. menus_test 0 failed.

## Order
Assessments and keys (all grades), then lesson sheets, then slides, then No-writing cards.
