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

## Questions for Tim
(none yet)
