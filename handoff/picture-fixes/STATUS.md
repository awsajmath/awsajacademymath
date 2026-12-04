# picture-fixes: status

Brief: `handoff/subsessions/picture-fixes.md`. Audit: branch `picture-audit-all` (`handoff/picture-audit/SUMMARY.md`) and `picture-audit-<grade>`.
Order (Tim, 4 Dec): WRONG and MISLEADING pictures in every grade first (PK4 to G5), cosmetic only after that.
Re-rated as misleading: every "can't tell what the object is" row (searched in the cosmetic rows of each grade report).

## Skipped on purpose
Shared patterns 1 to 5 in SUMMARY.md (answer box covering slides, lost < >, fraction bars on slides, run-together slide
choices, answer-box shapes) and pattern 6 (key labels, waiting for Tim's key decision): other sessions own them.
`lessons/tests/strand-measurement`: not touched (waits for Tim).

## Shared picture code changed
- `defs/_pk_a.py` `balance()`: every object now sits IN its pan (its lowest point on the pan floor; the pan's front lip is drawn
  over it). New `pic_bottom(kind, s)` finds how far a picture reaches below its center. Lessons pick this up when re-rendered.
- `defs/_pk_b1.py` `held(left, right, heavy)`: a child holding one object in each hand (the heavier hand drops, red arrow down);
  3 skin tones. New picture kind `applebucket` (a bucket of apples).

## Grades
| Grade | State | Tests |
|---|---|---|
| PK4 | in progress: compare-mass done (Tim's example); 4 lesson slices and the assessments in progress | menus 110/0, checker 2082/0 |
| K to G5 | not started | |

cards_test: 34 fails already there after merging cpv-lesson-fixes (pk-1-less, pk-conceptual-subitising-to-10,
pk-continue-patterns-beyond-10-14-20, pk-subitise-1-2-and-3); none from this branch.

## Before/after screenshots
- `pk4/compare-mass-ido1-{before,after}.png`: "Which is heavier?" was a bucket, a blank person and a blue blob; now a child holds a
  bucket of apples and a teddy, the bucket hand drops.
- `pk4/compare-mass-exit-{before,after}.png`: "Hold a book and a pencil" (nothing to mark on paper) is now "Circle the heavier
  one." with the book and pencil sitting in the balance pans.

## Next, after the wrong/misleading pass (coordinator, Tim decision "Simplify" item 8)
One look per manipulative everywhere (base-ten style A as in tools-frame, counters, ten frames, place value counters, number
lines, fraction bars). Step 1: `handoff/picture-fixes/MANIPULATIVES.md` plus a picture sheet, matched to the tools-frame
drawings (coordinate with the tools-frame session). Send the sheet for Tim BEFORE changing any drawing code.


## Tim's answers (4 Dec, in this session)
1. **Player faults** (No-writing hold-up boards show no picture, about 60 G1 rows; tools and banners stay open after a slide
   change; printed number cards shown again above the tap tiles): pass to the player owner. The one-line fix the G1 helper tested
   in `lessons/player/nopencil.js`: hold-up boards should use `const v = visualOf(e.key);` so they draw the problem's picture.
2. **K to G5 partial work: hold for a later session.** Stopped at the coordinator's usage limit; nothing from these branches is
   merged. Each is a local worktree branch (not pushed), listed below with what is left.
3. **Assessment picture fixes: copy them into the lesson problems** the assessments are built from, so re-running
   `render_unit_test.py` / `render_rung_test.py` keeps them (PK4 assessment fixes are page patches today).
4. **Money lessons: rename to riyals** (keep the QR pictures): k-recognise-notes-us-dollars-cents and the G1/G3 "us-dollars-cents"
   lessons become riyals and dirhams.
5. **L-shape labels: option A**, each length beside its own edge (notch labels inside the notch), in the shared `poly` helper.
   Mockup: `mockups-labels-and-dots.png`, row 1.
6. **Factors of a prime over 20: option A**, no dot picture (just "1 × 43 = 43"); dot arrays stay for numbers up to 20.
   Mockup: `mockups-labels-and-dots.png`, row 2.

## K to G5: held branches (local worktree branches, not pushed; finish in a later session)
| Grade | Branch | Last commit | Done | Left |
|---|---|---|---|---|
| K | worktree-agent-a37c8246a955d9698 | 2393179f | about 60 rows, all wrong rows, 16 assessments re-made | re-render after merge; clock lessons; 3 assessments + cut-outs; pairs; tests |
| G1 | worktree-agent-abb79b21ea8571f1e | 0bf58bf3 | 7 of 9 wrong, about 70 misleading, 64 pairs | 6 uncommitted lessons; 37 small clocks; tests |
| G2 | worktree-agent-a73c823e7235736d8 | c83d2044 | about 150 of 246 (all wrong) | a few re-renders; unit cut-outs; pairs; merge; tests |
| G3 | worktree-agent-af4f09a5150776660 | 65a1598f | about 77 of 255 (all wrong); clock helpers use clock_svg | 76 lessons to re-render (check Exit 2 fits); pairs; tests |
| G4 | worktree-agent-a144b352413d1e275 | 7238dc9b | wrong rows, protractors, about 25 misleading, pairs | clocks uncommitted; about 26 misleading rows; tests |
| G5 | worktree-agent-a854b595383a6088e | dd2acb61 | about 60 rows (all wrong), 6 assessments, pairs | 3 re-renders; 2 rung assessments |
Note: these branches live only in this container's worktrees. To keep them, a later session should push them (with Tim's OK).

## Questions for Tim
(none yet)
