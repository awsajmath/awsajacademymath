# L6 status (job: one pass per problem type, L6 + L5 together)

Started 14 Dec 2026 by the L6 + L5 thread. Branch claude/project-thread-5j7oc5 (draft PR 87). Main merged in at 078afde514, then c7417fb829.

## Done
| type | problems | lessons | notes |
|---|---|---|---|
| make-10-to-add | 66 | 3 | earlier job |
| number-bonds | | | earlier job |
| times-table-array | | | earlier job |
| count-sequence | 314 | 123 | count on, count back, count in 2s to 1,000s. Make it: a counter on a track (1s), cube towers when the lesson teaches towers (1s within 10), towers/rods/flats/big cubes/bundles of the step. See it: number track, given numbers plain, gaps filled in blue, gold jumps. Numbers come from the problem, else the guide lines. List: types/count-sequence.md |
| shapes-2d | 421 | 190 | Make it: straws or geostrips (one color per side), counters on vertices, a geoboard, a folded paper right angle corner, sorting hoops. See it: the shape with sides numbered, vertices dotted, right angles boxed, parallel sides arrowed. A choice between names shows no answer: it tests the clues. List: types/shapes-2d.md |

## Next
fraction-of-shape, add-sub-one-place, rounding, time-durations, fraction-of-set, count-money, then the rest of CATALOG.md. Then the D M S B strip above G4-G5 written division.

## Not run here
Browser tests (cpa_test and the others) need Chromium, which this environment can't download. Run `npm test` or the lesson test pages locally.

## How the checks were made
cpa.js now passes the card's guide lines to the type templates (ctx.card.tp, make, see) and the grade. Every K-G5 lesson was loaded in jsdom and run through cpa_types.js; pictures were drawn with resvg for before/after mockups (project files: wrm-l6-l5/mockups/<type>/).

## count-sequence design check (Fable, medium, 14 Dec)
Fixed after the check: "Start at A ... to B" builds its own track (only A given); the counter starts on the last given number before the first gap; "Say" lists end on the last number; ten rods show 10 cubes, hundreds a flat, thousands a cube, with an "each = N" label for other steps; take-away is a full gold X and all units go when the count reaches 0; the count is named ("Use 7 bundles of 50"); K says "Jump back 1" / "Jump on 2", "box" not "square", "Write the missing numbers"; "Look at the number track" when the problem has one.
Left: ten frames for K count-in-2s (the card teaches a ten frame; the template uses towers), and answer numbers from guide-line runs print black (the template can't see the answer key).
