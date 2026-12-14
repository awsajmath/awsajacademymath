# L6 status (job: one pass per problem type, L6 + L5 together)

Started 14 Dec 2026 by the L6 + L5 thread. Branch claude/project-thread-5j7oc5 (draft PR 87). Main merged in at 078afde514.

## Done
| type | problems | lessons | notes |
|---|---|---|---|
| make-10-to-add | 66 | 3 | earlier job |
| number-bonds | | | earlier job |
| times-table-array | | | earlier job |
| count-sequence | 314 | 120 | count on, count back, count in 2s to 1,000s. Make it: a counter on a track (1s), cube towers when the lesson teaches towers (1s within 10), towers/rods/flats/big cubes/bundles of the step. See it: number track, given numbers plain, gaps filled in blue, gold jumps. Numbers come from the problem, else the guide lines. List: types/count-sequence.md |

## Next
shapes-2d, fraction-of-shape, add-sub-one-place, rounding, time-durations, fraction-of-set, count-money, then the rest of CATALOG.md. Then the D M S B strip above G4-G5 written division.

## Not run here
Browser tests (cpa_test and the others) need Chromium, which this environment can't download. Run `npm test` or the lesson test pages locally.

## How the checks were made
cpa.js now passes the card's guide lines to the type templates (ctx.card.tp, make, see) and the grade. Every K-G5 lesson was loaded in jsdom and run through cpa_types.js; pictures were drawn with resvg for before/after mockups (project files: wrm-l6-l5/mockups/<type>/).
