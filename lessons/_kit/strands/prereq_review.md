# Prerequisite edges for review

Built by `build_prereq.py`. Every edge below was inferred (chosen by the script or by hand), not read from a source. The only edges read from a source are the "previous step in the same unit" edges (WRM order on the pacing calendar); they are not listed. Please mark any edge you want changed; the fix goes into `HAND` in `build_prereq.py`.

Score: shared CCSS codes (2 each, up to 4), same topic class such as money, time or angles (2), same domain (1), same cluster and standard number (1.5), title words (Jaccard, up to 4), the lower unit is in the unit's `comes_from` in unit_map.json (1). Under 2 is a weak match.

Pilot strand Multiplication and Division (with Operations and Algebra, split from it on 4 Dec): hand-checked (see the notes at the top of its section). Other strands: drafted by script and spot-checked (about 10 chains each).

## To build

Strand Map cells with no published step yet. Chains show these as `to_build`:

- Fractions, Decimals and Percentages K: K.G.2
- Operations and Algebra G1: 

- Geometry G4: Position and direction: describe position on a grid with coordinates (no G4 step does this; G5 The first quadrant needs it) (hand entry, EXTRA_TO_BUILD)

## D15 review

118 steps have links set by the D15 review (`REVIEW_D15`; reasons in `handoff/PREREQ_REVIEW_D15.md`). The tables below list the inferred cross-grade edges before that review; links it dropped are not in prereq.json. Moved to their content strand (`STRAND_D15`): g4-angles-are-additive-find-an-unknown-angle-in-a-decomposed-angle, pk-copy-and-continue-simple-patterns, pk-create-simple-patterns, pk-explore-simple-patterns, pk-my-day-and-night.

## Chain bridges

A chain whose edges leave the strand and skip a grade takes the best step of the strand's units in that grade (marked `"bridge": true` in prereq.json). Also inferred:

- none

## Counting and Place Value (98 edges, 3 weak)

Spot check (10 chains): good. Number line and rounding chains run G5 to PK.

Steps 147; chain length (grades below) average 1.8; chains with a to-build rung 0.

| Grade | Step | Requires (grade below) | Score | Flag |
|---|---|---|---|---|
| K | k-1-less | pk-1-less | 8.5 |  |
| K | k-1-more | pk-1-less | 8.5 |  |
| K | k-compare-groups-by-matching | pk-compare-numbers-to-10 | 5.5 |  |
| K | k-compare-numbers | pk-compare-numbers-to-10 | 6.5 |  |
| K | k-count-backwards-within-10 | pk-build-numbers-beyond-10-10-13 | 1.7 | weak match |
| K | k-count-objects | pk-find-9-and-10 | 6.5 |  |
| K | k-count-objects-from-a-larger-group | pk-build-numbers-beyond-10-14-20 | 5.5 |  |
| K | k-count-on-from-any-number | pk-verbal-counting-patterns | 5.5 |  |
| K | k-fewer-more-same | pk-compare-numbers-to-10 | 4.5 |  |
| K | k-less-than-greater-than-equal-to | pk-bonds-to-10-3-parts | 2.0 |  |
| K | k-order-objects-and-numbers | pk-match-objects | 1.3 | weak match |
| K | k-recognise-numbers-as-words | pk-represent-9-and-10 | 4.5 |  |
| K | k-represent-objects | pk-introduce-zero | 6.5 |  |
| K | k-sort-objects | pk-sort-objects-to-a-type | 9.2 |  |
| K | k-the-number-line | pk-verbal-counting-patterns | 1.0 | weak match |
| K | k-1-more-and-1-less | pk-1-less | 8.5 |  |
| K | k-compare-numbers-to-20 | pk-compare-numbers-to-10 | 5.8 |  |
| K | k-count-within-20 | pk-verbal-counting-patterns | 6.5 |  |
| K | k-estimate-on-a-number-line-to-20 | pk-represent-9-and-10 | 4.5 |  |
| K | k-order-numbers-to-20 | pk-compare-numbers-to-10 | 4.5 |  |
| K | k-the-number-line-to-20 | pk-represent-9-and-10 | 4.5 |  |
| K | k-understand-10 | pk-build-numbers-beyond-10-10-13 | 5.3 |  |
| K | k-understand-11-12-and-13 | pk-build-numbers-beyond-10-10-13 | 5.1 |  |
| K | k-understand-14-15-and-16 | pk-build-numbers-beyond-10-14-20 | 5.0 |  |
| K | k-understand-17-18-and-19 | pk-build-numbers-beyond-10-14-20 | 4.5 |  |
| K | k-understand-20 | pk-build-numbers-beyond-10-14-20 | 5.2 |  |
| K | k-use-a-number-line-to-20 | pk-represent-9-and-10 | 4.5 |  |
| K | k-1-more-1-less | pk-1-less | 8.5 |  |
| K | k-20-30-40-and-50 | pk-verbal-counting-beyond-20 | 5.1 |  |
| K | k-count-by-making-groups-of-tens | pk-build-numbers-beyond-10-14-20 | 4.5 |  |
| K | k-count-from-20-to-50 | pk-verbal-counting-beyond-20 | 5.2 |  |
| K | k-estimate-on-a-number-line-to-50 | pk-verbal-counting-patterns | 4.5 |  |
| K | k-groups-of-tens-and-ones | pk-build-numbers-beyond-10-14-20 | 4.5 |  |
| K | k-partition-into-tens-and-ones | pk-build-numbers-beyond-10-14-20 | 4.5 |  |
| K | k-the-number-line-to-50 | pk-verbal-counting-patterns | 4.5 |  |
| K | k-count-from-50-to-100 | pk-verbal-counting-patterns | 4.5 |  |
| K | k-tens-to-100 | pk-verbal-counting-patterns | 4.5 |  |
| K | k-the-number-line-to-100 | pk-verbal-counting-patterns | 4.5 |  |
| G1 | g1-10s-and-1s-on-the-number-line-to-100 | k-the-number-line-to-100 | 7.5 |  |
| G1 | g1-10s-on-the-number-line-to-100 | k-the-number-line-to-100 | 8.2 |  |
| G1 | g1-compare-numbers | k-compare-numbers-to-20 | 7.5 |  |
| G1 | g1-compare-objects | k-compare-numbers-to-20 | 6.8 |  |
| G1 | g1-count-in-2s-5s-and-10s | k-count-from-50-to-100 | 6.2 |  |
| G1 | g1-count-in-3s | k-count-from-50-to-100 | 6.5 |  |
| G1 | g1-count-objects-to-100-by-making-10s | k-count-from-50-to-100 | 6.8 |  |
| G1 | g1-count-on-to-120 | k-count-from-50-to-100 | 6.5 |  |
| G1 | g1-estimate-numbers-on-a-number-line | k-estimate-on-a-number-line-to-50 | 7.2 |  |
| G1 | g1-flexibly-partition-numbers-to-100 | k-tens-to-100 | 6.5 |  |
| G1 | g1-numbers-to-20 | k-tens-to-100 | 5.5 |  |
| G1 | g1-order-objects-and-numbers | k-order-numbers-to-20 | 6.8 |  |
| G1 | g1-partition-numbers-to-100 | k-tens-to-100 | 6.8 |  |
| G1 | g1-recognise-tens-and-ones | k-groups-of-tens-and-ones | 6.5 |  |
| G1 | g1-use-a-place-value-chart | k-tens-to-100 | 5.5 |  |
| G1 | g1-write-numbers-to-100-in-expanded-form | k-tens-to-100 | 6.3 |  |
| G1 | g1-write-numbers-to-100-in-words | k-the-number-line-to-100 | 6.5 |  |
| G2 | g2-compare-numbers-to-1000 | g1-compare-numbers | 3.3 |  |
| G2 | g2-count-in-50s | g1-count-in-2s-5s-and-10s | 6.3 |  |
| G2 | g2-estimate-on-a-number-line-to-1000 | g1-estimate-numbers-on-a-number-line | 7.5 |  |
| G2 | g2-find-1-10-or-100-more-or-less | g1-partition-numbers-to-100 | 2.8 |  |
| G2 | g2-flexible-partitioning-of-numbers-to-1000 | g1-write-numbers-to-100-in-expanded-form | 5.5 |  |
| G2 | g2-hundreds | g1-flexibly-partition-numbers-to-100 | 5.5 |  |
| G2 | g2-hundreds-tens-and-ones | g1-flexibly-partition-numbers-to-100 | 5.5 |  |
| G2 | g2-number-line-to-100 | g1-10s-on-the-number-line-to-100 | 8.2 |  |
| G2 | g2-number-line-to-1000 | g1-estimate-numbers-on-a-number-line | 6.5 |  |
| G2 | g2-order-numbers-to-1000 | g1-order-objects-and-numbers | 2.0 |  |
| G2 | g2-partition-numbers-to-100 | g1-flexibly-partition-numbers-to-100 | 8.2 |  |
| G2 | g2-partition-numbers-to-1000 | g1-flexibly-partition-numbers-to-100 | 6.3 |  |
| G2 | g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form | g1-write-numbers-to-100-in-expanded-form | 6.8 |  |
| G2 | g2-represent-numbers-to-100 | g1-flexibly-partition-numbers-to-100 | 6.5 |  |
| G2 | g2-represent-numbers-to-1000 | g1-write-numbers-to-100-in-expanded-form | 5.5 |  |
| G3 | g3-number-line-to-1000 | g2-number-line-to-1000 | 11.5 |  |
| G3 | g3-partition-numbers-to-1000 | g2-partition-numbers-to-1000 | 11.5 |  |
| G3 | g3-represent-numbers-to-1000 | g2-represent-numbers-to-1000 | 11.5 |  |
| G3 | g3-round-to-the-nearest-10 | g2-estimate-on-a-number-line-to-1000 | 3.5 |  |
| G3 | g3-round-to-the-nearest-10-100-or-1000 | g2-number-line-to-1000 | 4.5 |  |
| G3 | g3-round-to-the-nearest-100 | g2-number-line-to-100 | 4.5 |  |
| G4 | g4-10-100-1000-10000-100000-more-or-less | g3-round-to-the-nearest-10-100-or-1000 | 6.4 |  |
| G4 | g4-compare-and-order-numbers-to-100000 | g3-round-to-the-nearest-10-100-or-1000 | 2.9 |  |
| G4 | g4-compare-and-order-numbers-to-1000000 | g3-number-line-to-1000 | 3.6 |  |
| G4 | g4-multiply-and-divide-multiples-of-10-using-basic-facts-e-g-90-x-50-300-30 | g3-round-to-the-nearest-10 | 3.8 |  |
| G4 | g4-number-line-to-1000000 | g3-number-line-to-1000 | 6.0 |  |
| G4 | g4-numbers-to-10000 | g3-round-to-the-nearest-10-100-or-1000 | 3.1 |  |
| G4 | g4-numbers-to-100000 | g3-round-to-the-nearest-10-100-or-1000 | 3.1 |  |
| G4 | g4-numbers-to-1000000 | g3-number-line-to-1000 | 4.7 |  |
| G4 | g4-partition-numbers-to-1000000 | g3-partition-numbers-to-1000 | 6.0 |  |
| G4 | g4-place-value-10-times-and-one-tenth-of-a-digit-s-value | g3-round-to-the-nearest-10 | 3.9 |  |
| G4 | g4-powers-of-10 | g3-round-to-the-nearest-10 | 4.5 |  |
| G4 | g4-read-and-write-numbers-to-1000000 | g3-number-line-to-1000 | 3.6 |  |
| G4 | g4-round-to-the-nearest-10-100-or-1000 | g3-round-to-the-nearest-10-100-or-1000 | 9.5 |  |
| G4 | g4-round-within-100000 | g3-round-to-the-nearest-10-100-or-1000 | 7.2 |  |
| G4 | g4-round-within-1000000 | g3-round-to-the-nearest-10-100-or-1000 | 7.2 |  |
| G5 | g5-compare-and-order-any-integers | g4-compare-and-order-numbers-to-1000000 | 7.1 |  |
| G5 | g5-number-line-to-10000000 | g4-place-value-10-times-and-one-tenth-of-a-digit-s-value | 5.9 |  |
| G5 | g5-numbers-to-1000000 | g4-numbers-to-1000000 | 9.5 |  |
| G5 | g5-numbers-to-10000000 | g4-numbers-to-10000 | 9.5 |  |
| G5 | g5-powers-of-10 | g4-powers-of-10 | 9.5 |  |
| G5 | g5-read-and-write-numbers-to-10000000 | g4-read-and-write-numbers-to-1000000 | 7.9 |  |
| G5 | g5-round-any-integer | g4-round-within-1000000 | 6.5 |  |

## Addition and Subtraction (77 edges, 2 weak)

Spot check (10 chains): good. Written methods chain G4 to G1 by digits; problem-solving steps chain through Inverse operations and Mixed addition and subtraction.

Steps 81; chain length (grades below) average 2.3; chains with a to-build rung 0.

| Grade | Step | Requires (grade below) | Score | Flag |
|---|---|---|---|---|
| K | k-add-or-subtract-1-or-2 | pk-add-more | 2.8 |  |
| K | k-addition-add-more | pk-add-more | 9.5 |  |
| K | k-addition-add-together | pk-add-more | 7.5 |  |
| K | k-addition-problems | pk-add-more | 7.5 |  |
| K | k-fact-families-addition-facts | pk-add-more | 6.8 |  |
| K | k-fact-families-the-eight-facts | pk-how-many-did-i-take-away | 5.5 |  |
| K | k-find-a-part | pk-how-many-did-i-take-away | 2.0 |  |
| K | k-introduce-parts-and-wholes | pk-how-many-did-i-take-away | 5.5 |  |
| K | k-number-bonds-to-10 | pk-how-many-did-i-take-away | 2.0 |  |
| K | k-number-bonds-within-10 | pk-how-many-did-i-take-away | 2.0 |  |
| K | k-part-whole-model | pk-how-many-did-i-take-away | 2.0 |  |
| K | k-subtraction-find-a-part | pk-how-many-did-i-take-away | 5.5 |  |
| K | k-subtraction-on-a-number-line | pk-how-many-did-i-take-away | 5.5 |  |
| K | k-subtraction-take-away-cross-out-how-many-left | pk-how-many-did-i-take-away | 7.1 |  |
| K | k-subtraction-take-away-how-many-left | pk-how-many-did-i-take-away | 7.5 |  |
| K | k-systematic-number-bonds-within-10 | pk-how-many-did-i-take-away | 2.0 |  |
| K | k-write-number-sentences | pk-how-many-did-i-take-away | 5.5 |  |
| K | k-add-and-subtract-within-5-written-vertically-column-form | pk-add-more | 1.6 | weak match |
| K | k-add-by-counting-on-within-20 | pk-add-more | 7.8 |  |
| K | k-doubles | pk-how-many-did-i-take-away | 4.5 |  |
| K | k-missing-number-problems | pk-how-many-did-i-take-away | 4.5 |  |
| K | k-subtraction-counting-back | pk-how-many-did-i-take-away | 6.5 |  |
| K | k-subtraction-finding-the-difference | pk-how-many-did-i-take-away | 4.5 |  |
| G1 | g1-10-more-10-less | k-add-by-counting-on-within-20 | 2.3 |  |
| G1 | g1-add-across-a-10 | k-doubles | 5.5 |  |
| G1 | g1-add-and-subtract-10s | k-add-and-subtract-within-5-written-vertically-column-form | 2.0 |  |
| G1 | g1-add-and-subtract-1s | k-subtraction-finding-the-difference | 6.3 |  |
| G1 | g1-add-by-making-10 | k-doubles | 5.5 |  |
| G1 | g1-add-three-1-digit-numbers | k-fact-families-addition-facts | 5.2 |  |
| G1 | g1-add-to-the-next-10 | k-doubles | 5.5 |  |
| G1 | g1-add-two-2-digit-numbers-across-a-10 | k-add-or-subtract-1-or-2 | 2.9 |  |
| G1 | g1-add-two-2-digit-numbers-not-across-a-10 | k-add-or-subtract-1-or-2 | 2.8 |  |
| G1 | g1-bonds-to-10 | k-number-bonds-to-10 | 8.5 |  |
| G1 | g1-bonds-to-100-tens | k-number-bonds-to-10 | 5.5 |  |
| G1 | g1-compare-number-sentences | k-write-number-sentences | 2.3 |  |
| G1 | g1-fact-families-addition-and-subtraction-bonds-within-20 | k-fact-families-the-eight-facts | 7.6 |  |
| G1 | g1-missing-number-problems | k-missing-number-problems | 9.5 |  |
| G1 | g1-mixed-addition-and-subtraction | k-subtraction-finding-the-difference | 4.3 |  |
| G1 | g1-related-facts | k-fact-families-the-eight-facts | 5.5 |  |
| G1 | g1-solve-one-step-word-problems-within-20-using-bar-models | k-missing-number-problems | 3.9 |  |
| G1 | g1-subtract-across-10 | k-doubles | 5.5 |  |
| G2 | g2-add-10s-across-a-100 | g1-add-and-subtract-10s | 3.6 |  |
| G2 | g2-add-1s-across-a-10 | g1-add-across-a-10 | 5.0 |  |
| G2 | g2-add-2-digit-and-3-digit-numbers | g1-add-two-2-digit-numbers-across-a-10 | 5.7 |  |
| G2 | g2-add-and-subtract-100s | g1-mixed-addition-and-subtraction | 4.0 |  |
| G2 | g2-add-and-subtract-10s | g1-add-and-subtract-10s | 6.0 |  |
| G2 | g2-add-and-subtract-1s | g1-add-and-subtract-1s | 6.0 |  |
| G2 | g2-add-two-numbers-across-a-10 | g1-add-across-a-10 | 5.0 |  |
| G2 | g2-add-two-numbers-across-a-100 | g1-add-two-2-digit-numbers-across-a-10 | 3.7 |  |
| G2 | g2-add-two-numbers-no-exchange | g1-add-two-2-digit-numbers-across-a-10 | 3.0 |  |
| G2 | g2-add-up-to-four-two-digit-numbers | g1-add-two-2-digit-numbers-across-a-10 | 3.7 |  |
| G2 | g2-apply-number-bonds-within-10 | g1-bonds-to-10 | 4.7 |  |
| G2 | g2-complements-to-100 | g1-bonds-to-100-tens | 3.0 |  |
| G2 | g2-estimate-answers | g1-mixed-addition-and-subtraction | 2.0 |  |
| G2 | g2-inverse-operations | g1-mixed-addition-and-subtraction | 2.0 |  |
| G2 | g2-make-connections | g1-mixed-addition-and-subtraction | 2.0 |  |
| G2 | g2-make-decisions | g1-mixed-addition-and-subtraction | 2.0 |  |
| G2 | g2-spot-the-pattern | g1-mixed-addition-and-subtraction | 2.0 |  |
| G2 | g2-subtract-10s-across-a-100 | g1-add-and-subtract-10s | 3.6 |  |
| G2 | g2-subtract-1s-across-a-10 | g1-subtract-across-10 | 4.0 |  |
| G2 | g2-subtract-a-2-digit-number-from-a-3-digit-number | g1-add-two-2-digit-numbers-across-a-10 | 5.0 |  |
| G2 | g2-subtract-two-numbers-across-a-10 | g1-subtract-across-10 | 4.0 |  |
| G2 | g2-subtract-two-numbers-across-a-100 | g1-add-two-2-digit-numbers-across-a-10 | 3.0 |  |
| G2 | g2-subtract-two-numbers-no-exchange | g1-mixed-addition-and-subtraction | 2.7 |  |
| G3 | g3-add-two-4-digit-numbers-more-than-one-exchange | g2-inverse-operations | 5.5 |  |
| G3 | g3-add-two-4-digit-numbers-one-exchange | g2-add-2-digit-and-3-digit-numbers | 5.7 |  |
| G3 | g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models | g2-inverse-operations | 5.5 |  |
| G3 | g3-subtract-two-4-digit-numbers-more-than-one-exchange | g2-inverse-operations | 5.5 |  |
| G3 | g3-subtract-two-4-digit-numbers-one-exchange | g2-subtract-a-2-digit-number-from-a-3-digit-number | 5.7 |  |
| G4 | g4-add-whole-numbers-with-more-than-four-digits | g3-add-two-4-digit-numbers-more-than-one-exchange | 3.3 |  |
| G4 | g4-compare-calculations | g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models | 1.0 | weak match |
| G4 | g4-find-missing-numbers | g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models | 2.0 |  |
| G4 | g4-inverse-operations-addition-and-subtraction | g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models | 2.7 |  |
| G4 | g4-mental-strategies | g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models | 5.5 |  |
| G4 | g4-multi-step-addition-and-subtraction-problems | g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models | 3.1 |  |
| G4 | g4-round-to-check-answers | g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models | 2.0 |  |
| G4 | g4-subtract-whole-numbers-with-more-than-four-digits | g3-subtract-two-4-digit-numbers-more-than-one-exchange | 3.3 |  |

## Multiplication and Division (68 edges, 0 weak)

Hand check (pilot strand, every cross-grade edge read and set in `HAND`):
- The rungs below G2 are thin. G1 has one step on its Strand Map unit (G1.OA.2: Doubling and halving) and K has two (K.OA.3: Count in 10s, Make doubles). The G1 equal-groups, sharing and grouping lessons exist but are enrichment, so they are not chain steps. G2 counting-in-steps edges go to G1 Count in 2s, 5s and 10s and Count in 3s (Counting and Place Value).
- G3 has no written multiplication step (2-digit x 1-digit); CCSS starts it at 4.NBT.B.5, so the G4 multiplication steps go back to G3 properties of multiplication (distributive) and Multiply by 10.
- G5 Add and subtract integers sits in Four Operations (G5.NBT.2) but is addition and subtraction; its edges go to the G4 addition and subtraction steps, and its chain follows the Addition and Subtraction strand.
- G5.NBT.2 pilot chains (Four Operations) were read in full; each reaches PK through division (sharing, grouping) or multiplication (doubles).

Steps 73; chain length (grades below) average 4.0; chains with a to-build rung 0.

| Grade | Step | Requires (grade below) | Score | Flag |
|---|---|---|---|---|
| K | k-count-in-10s | pk-grouping |  | hand-checked |
| K | k-make-doubles | pk-play-with-and-build-doubles |  | hand-checked |
| G1 | g1-doubling-and-halving | k-make-doubles |  | hand-checked |
| G2 | g2-multiples-of-2 | g1-count-in-2s-5s-and-10s |  | hand-checked; other strand |
| G2 | g2-multiples-of-5-and-10 | g1-count-in-2s-5s-and-10s |  | hand-checked; other strand |
| G2 | g2-multiplication-equal-groups | g1-doubling-and-halving |  | hand-checked |
| G2 | g2-multiply-by-3 | g1-count-in-3s |  | hand-checked; other strand |
| G2 | g2-multiply-by-4 | g1-doubling-and-halving |  | hand-checked |
| G2 | g2-odd-and-even-numbers | g1-count-in-2s-5s-and-10s |  | hand-checked; other strand |
| G2 | g2-the-3-times-table | g1-count-in-3s |  | hand-checked; other strand |
| G2 | g2-the-4-times-table | g1-doubling-and-halving |  | hand-checked |
| G2 | g2-use-arrays | g1-count-in-2s-5s-and-10s |  | hand-checked; other strand |
| G2 | g2-multiples-of-10 | g1-count-in-2s-5s-and-10s |  | hand-checked; other strand |
| G2 | g2-reasoning-about-multiplication | g1-doubling-and-halving |  | hand-checked |
| G2 | g2-doubling-and-halving | g1-doubling-and-halving |  | hand-checked |
| G3 | g3-11-times-table-and-division-facts | g2-multiples-of-10 |  | hand-checked |
| G3 | g3-12-times-table-and-division-facts | g2-the-4-times-table |  | hand-checked |
| G3 | g3-6-times-table-and-division-facts | g2-the-3-times-table |  | hand-checked |
| G3 | g3-7-times-table-and-division-facts | g2-reasoning-about-multiplication |  | hand-checked |
| G3 | g3-9-times-table-and-division-facts | g2-the-3-times-table |  | hand-checked |
| G3 | g3-multiples-of-3 | g2-the-3-times-table |  | hand-checked |
| G3 | g3-multiply-and-divide-by-6 | g2-the-3-times-table |  | hand-checked |
| G3 | g3-multiply-and-divide-by-7 | g2-reasoning-about-multiplication |  | hand-checked |
| G3 | g3-multiply-and-divide-by-9 | g2-the-3-times-table |  | hand-checked |
| G3 | g3-multiply-three-numbers | g2-reasoning-about-multiplication |  | hand-checked |
| G3 | g3-the-3-6-and-9-times-tables | g2-the-3-times-table |  | hand-checked |
| G3 | g3-correspondence-problems | g2-multiplication-equal-groups |  | hand-checked |
| G3 | g3-divide-a-2-digit-number-by-a-1-digit-number-1 | g2-multiplication-equal-groups |  | hand-checked |
| G3 | g3-divide-a-number-by-1-and-itself | g2-reasoning-about-multiplication |  | hand-checked |
| G3 | g3-efficient-multiplication | g2-reasoning-about-multiplication |  | hand-checked |
| G3 | g3-factor-pairs | g2-use-arrays |  | hand-checked |
| G3 | g3-multiply-by-1-and-0 | g2-multiplication-equal-groups |  | hand-checked |
| G3 | g3-multiply-by-10 | g2-multiples-of-10 |  | hand-checked |
| G3 | g3-related-facts-multiplication-and-division | g2-reasoning-about-multiplication |  | hand-checked |
| G3 | g3-use-factor-pairs | g2-use-arrays |  | hand-checked |
| G4 | g4-divide-a-4-digit-number-by-a-1-digit-number | g3-divide-a-2-digit-number-by-a-1-digit-number-1 |  | hand-checked |
| G4 | g4-divide-with-remainders | g3-divide-a-2-digit-number-by-a-1-digit-number-1 |  | hand-checked |
| G4 | g4-efficient-division | g3-divide-a-2-digit-number-by-a-1-digit-number-1 |  | hand-checked |
| G4 | g4-multiply-a-2-digit-number-by-a-2-digit-number | g3-multiply-by-10 |  | hand-checked |
| G4 | g4-multiply-a-2-digit-number-by-a-2-digit-number-area-model | g3-properties-of-multiplication-commutative-identity-and-distributive |  | hand-checked; other strand |
| G4 | g4-multiply-up-to-a-4-digit-number-by-a-1-digit-number | g3-properties-of-multiplication-commutative-identity-and-distributive |  | hand-checked; other strand |
| G4 | g4-short-division | g3-divide-a-2-digit-number-by-a-1-digit-number-1 |  | hand-checked |
| G4 | g4-solve-problems-with-multiplication | g3-two-step-word-problems-with-the-four-operations |  | hand-checked; other strand |
| G4 | g4-solve-problems-with-multiplication-and-division | g3-two-step-word-problems-with-the-four-operations |  | hand-checked; other strand |
| G4 | g4-divide-by-10-100-and-1000 | g3-multiply-by-10 |  | hand-checked |
| G4 | g4-factors | g3-factor-pairs |  | hand-checked |
| G4 | g4-multiples | g3-multiples-of-3 |  | hand-checked |
| G4 | g4-multiples-of-10-100-and-1000 | g3-multiply-by-10 |  | hand-checked |
| G4 | g4-multiplicative-comparison-times-as-many | g3-correspondence-problems |  | hand-checked |
| G4 | g4-multiplicative-comparison-word-problems-how-many-times-as-many-unknown-multiplier | g3-correspondence-problems |  | hand-checked |
| G4 | g4-multiply-by-10-100-and-1000 | g3-multiply-by-10 |  | hand-checked |
| G4 | g4-prime-numbers | g3-use-factor-pairs |  | hand-checked |
| G5 | g5-add-and-subtract-integers | g4-add-whole-numbers-with-more-than-four-digits |  | hand-checked; other strand |
| G5 | g5-add-and-subtract-integers | g4-subtract-whole-numbers-with-more-than-four-digits |  | hand-checked; other strand |
| G5 | g5-divide-by-10-100-and-1000 | g4-divide-by-10-100-and-1000 |  | hand-checked |
| G5 | g5-division-using-factors | g4-factors |  | hand-checked |
| G5 | g5-factors | g4-factors |  | hand-checked |
| G5 | g5-introduction-to-long-division | g4-divide-a-4-digit-number-by-a-1-digit-number |  | hand-checked |
| G5 | g5-long-division-with-remainders | g4-divide-with-remainders |  | hand-checked |
| G5 | g5-mental-calculations-and-estimation | g4-round-to-check-answers |  | hand-checked; other strand |
| G5 | g5-multiply-by-10-100-and-1000 | g4-multiply-by-10-100-and-1000 |  | hand-checked |
| G5 | g5-multiply-up-to-a-4-digit-number-by-a-2-digit-number | g4-multiply-a-2-digit-number-by-a-2-digit-number |  | hand-checked |
| G5 | g5-primes-to-100 | g4-prime-numbers |  | hand-checked |
| G5 | g5-reason-from-known-facts | g4-solve-problems-with-multiplication-and-division |  | hand-checked |
| G5 | g5-rules-of-divisibility | g4-multiples |  | hand-checked |
| G5 | g5-short-division | g4-short-division |  | hand-checked |
| G5 | g5-solve-problems-with-division | g4-multi-step-word-problems-divide-and-interpret-the-remainder |  | hand-checked; other strand |
| G5 | g5-solve-problems-with-multiplication | g4-solve-problems-with-multiplication |  | hand-checked |

## Fractions, Decimals and Percentages (116 edges, 23 weak)

Spot check (10 chains): fraction chains are good from G5 to G1. K has no published fraction step (K.G.2 Fractions: to build), so G1 fraction steps go straight to PK sharing (PK.CC.8, borrowed cell). The G3 and G4 decimals lessons that are on no pacing (coverage.md Leftovers) have weak edges: G3 has no decimals unit.

Steps 127; chain length (grades below) average 4.9; chains with a to-build rung 127.

| Grade | Step | Requires (grade below) | Score | Flag |
|---|---|---|---|---|
| G1 | g1-equal-and-unequal-parts | pk-even-and-odd-sharing | 2.0 |  |
| G1 | g1-find-a-half | pk-even-and-odd-sharing | 2.0 |  |
| G1 | g1-find-a-quarter | pk-even-and-odd-sharing | 2.0 |  |
| G1 | g1-find-the-whole | pk-even-and-odd-sharing | 2.0 |  |
| G1 | g1-introduction-to-parts-and-whole | pk-even-and-odd-sharing | 2.0 |  |
| G1 | g1-recognise-a-half | pk-even-and-odd-sharing | 2.0 |  |
| G1 | g1-recognise-a-quarter | pk-even-and-odd-sharing | 2.0 |  |
| G1 | g1-recognise-three-quarters | pk-even-and-odd-sharing | 2.0 |  |
| G1 | g1-unit-fractions | pk-even-and-odd-sharing | 2.0 |  |
| G2 | g2-partition-a-rectangle-into-rows-and-columns-of-squares | g1-recognise-three-quarters | 2.0 |  |
| G2 | g2-understand-the-whole | g1-find-the-whole | 7.5 |  |
| G3 | g3-compare-and-order-non-unit-fractions | g2-understand-the-whole | 3.0 |  |
| G3 | g3-equivalent-fraction-families | g2-understand-the-whole | 3.0 |  |
| G3 | g3-equivalent-fractions-on-a-number-line | g2-understand-the-whole | 3.0 |  |
| G3 | g3-fractions-on-a-number-line | g2-understand-the-whole | 3.0 |  |
| G3 | g3-understand-improper-fractions | g2-understand-the-whole | 4.0 |  |
| G3 | g3-understand-the-numerators-of-non-unit-fractions | g2-understand-the-whole | 8.2 |  |
| G3 | g3-understand-the-whole | g2-understand-the-whole | 7.0 |  |
| G3 | g3-compare-decimals | g2-understand-the-whole | 0.0 | weak match |
| G3 | g3-divide-a-1-digit-number-by-10 | g2-multiples-of-10 | 1.8 | weak match |
| G3 | g3-divide-a-1-or-2-digit-number-by-100 | g2-partition-a-rectangle-into-rows-and-columns-of-squares | 2.0 |  |
| G3 | g3-divide-a-2-digit-number-by-10 | g2-partition-a-rectangle-into-rows-and-columns-of-squares | 2.0 |  |
| G3 | g3-flexibly-partition-decimals | g2-partition-numbers-to-100 | 2.0 | other strand |
| G3 | g3-halves-and-quarters-as-decimals | g2-understand-the-whole | 2.0 |  |
| G3 | g3-hundredths-as-decimals | g2-understand-the-whole | 0.0 | weak match |
| G3 | g3-hundredths-as-fractions | g2-understand-the-whole | 2.0 |  |
| G3 | g3-hundredths-on-a-place-value-chart | g2-draw-bar-charts | 1.2 | weak match |
| G3 | g3-make-a-whole-with-hundredths | g2-understand-the-whole | 3.0 |  |
| G3 | g3-make-a-whole-with-tenths | g2-understand-the-whole | 3.0 |  |
| G3 | g3-order-decimals | g2-understand-the-whole | 0.0 | weak match |
| G3 | g3-partition-decimals | g2-partition-numbers-to-100 | 2.3 | other strand |
| G3 | g3-round-to-the-nearest-whole-number | g2-understand-the-whole | 3.0 |  |
| G3 | g3-tenths-as-decimals | g2-understand-the-whole | 0.0 | weak match |
| G3 | g3-tenths-as-fractions | g2-understand-the-whole | 2.0 |  |
| G3 | g3-tenths-on-a-number-line | g2-understand-the-whole | 0.0 | weak match |
| G3 | g3-tenths-on-a-place-value-chart | g2-draw-bar-charts | 1.2 | weak match |
| G4 | g4-add-and-subtract-fractions-with-the-same-denominator | g3-fractions-on-a-number-line | 4.7 |  |
| G4 | g4-add-fractions-with-total-greater-than-1 | g3-fractions-on-a-number-line | 4.6 |  |
| G4 | g4-add-fractions-within-1 | g3-fractions-on-a-number-line | 5.0 |  |
| G4 | g4-add-tenths-and-hundredths-rename-tenths-as-hundredths | g3-fractions-on-a-number-line | 2.0 |  |
| G4 | g4-add-to-a-mixed-number | g3-fractions-on-a-number-line | 2.0 |  |
| G4 | g4-add-two-mixed-numbers | g3-fractions-on-a-number-line | 2.0 |  |
| G4 | g4-compare-and-order-fractions-greater-than-1 | g3-fractions-on-a-number-line | 6.1 |  |
| G4 | g4-compare-fractions-less-than-1 | g3-fractions-on-a-number-line | 6.3 |  |
| G4 | g4-convert-improper-fractions-to-mixed-numbers | g3-understand-improper-fractions | 5.6 |  |
| G4 | g4-convert-mixed-numbers-to-improper-fractions | g3-understand-improper-fractions | 5.6 |  |
| G4 | g4-decompose-a-fraction-into-a-sum-of-fractions-equations-and-drawings | g3-fractions-on-a-number-line | 4.6 |  |
| G4 | g4-find-fractions-equivalent-to-a-non-unit-fraction | g3-equivalent-fraction-families | 9.1 |  |
| G4 | g4-find-fractions-equivalent-to-a-unit-fraction | g3-equivalent-fraction-families | 9.5 |  |
| G4 | g4-order-fractions-less-than-1 | g3-fractions-on-a-number-line | 6.3 |  |
| G4 | g4-recognise-equivalent-fractions | g3-equivalent-fraction-families | 9.5 |  |
| G4 | g4-subtract-fractions | g3-fractions-on-a-number-line | 5.3 |  |
| G4 | g4-subtract-from-a-mixed-number | g3-fractions-on-a-number-line | 2.0 |  |
| G4 | g4-subtract-from-a-mixed-number-breaking-the-whole | g3-understand-the-whole | 4.8 |  |
| G4 | g4-subtract-two-mixed-numbers | g3-fractions-on-a-number-line | 2.0 |  |
| G4 | g4-calculate-a-fraction-of-a-quantity | g3-fractions-on-a-number-line | 4.0 |  |
| G4 | g4-find-the-whole | g3-understand-the-whole | 5.0 |  |
| G4 | g4-fraction-of-an-amount | g3-fractions-on-a-number-line | 4.3 |  |
| G4 | g4-multiply-a-mixed-number-by-an-integer | g3-fractions-on-a-number-line | 1.0 | weak match |
| G4 | g4-multiply-a-non-unit-fraction-by-an-integer | g3-compare-and-order-non-unit-fractions | 4.7 |  |
| G4 | g4-multiply-a-unit-fraction-by-an-integer | g3-compare-and-order-non-unit-fractions | 4.1 |  |
| G4 | g4-use-fractions-as-operators | g3-fractions-on-a-number-line | 4.0 |  |
| G4 | g4-decimals-up-to-2-decimal-places | g3-write-money-using-decimals | 5.8 | other strand |
| G4 | g4-equivalent-fractions-and-decimals | g3-equivalent-fraction-families | 5.0 |  |
| G4 | g4-equivalent-fractions-and-decimals-hundredths | g3-equivalent-fraction-families | 4.6 |  |
| G4 | g4-equivalent-fractions-and-decimals-tenths | g3-equivalent-fraction-families | 4.6 |  |
| G4 | g4-order-and-compare-any-decimals-with-up-to-3-decimal-places | g3-compare-and-order-non-unit-fractions | 2.0 |  |
| G4 | g4-order-and-compare-decimals-same-number-of-decimal-places | g3-compare-and-order-non-unit-fractions | 2.0 |  |
| G4 | g4-round-to-1-decimal-place | g3-write-money-using-decimals | 1.2 | weak match |
| G4 | g4-round-to-the-nearest-whole-number | g3-understand-the-whole | 3.0 |  |
| G4 | g4-thousandths-as-decimals | g3-write-money-using-decimals | 1.3 | weak match |
| G4 | g4-thousandths-as-fractions | g3-fractions-on-a-number-line | 4.0 |  |
| G4 | g4-thousandths-on-a-place-value-chart | g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models | 1.5 | weak match |
| G4 | g4-add-and-subtract-decimals-across-1 | g3-write-money-using-decimals | 1.1 | weak match |
| G4 | g4-add-decimals-with-different-numbers-of-decimal-places | g3-write-money-using-decimals | 1.2 | weak match |
| G4 | g4-add-decimals-with-the-same-number-of-decimal-places | g3-write-money-using-decimals | 1.2 | weak match |
| G4 | g4-complements-to-1 | g3-number-line-to-1000 | 0.5 | weak match |
| G4 | g4-decimal-sequences | g3-write-money-using-decimals | 1.5 | weak match |
| G4 | g4-efficient-strategies-for-adding-and-subtracting-decimals | g3-write-money-using-decimals | 1.1 | weak match |
| G4 | g4-multiply-and-divide-decimals-missing-values | g3-write-money-using-decimals | 1.1 | weak match |
| G4 | g4-subtract-decimals-with-different-numbers-of-decimal-places | g3-write-money-using-decimals | 1.2 | weak match |
| G4 | g4-subtract-decimals-with-the-same-number-of-decimal-places | g3-write-money-using-decimals | 1.2 | weak match |
| G4 | g4-use-known-facts-to-add-and-subtract-decimals-within-1 | g3-write-money-using-decimals | 1.0 | weak match |
| G5 | g5-add-and-subtract-decimals | g4-thousandths-as-decimals | 4.8 |  |
| G5 | g5-compare-digit-values-a-digit-is-worth-10-times-the-place-to-its-right-and-1-10-of-the-place-to-its-left | g4-thousandths-on-a-place-value-chart | 4.1 |  |
| G5 | g5-divide-by-a-decimal | g4-thousandths-as-decimals | 5.0 |  |
| G5 | g5-divide-decimals-by-integers | g4-thousandths-as-decimals | 4.8 |  |
| G5 | g5-multiply-and-divide-decimals-by-powers-of-10-written-with-exponents-10-1-10-2-10-3-and-explain-the-pattern | g4-round-to-1-decimal-place | 4.6 |  |
| G5 | g5-multiply-and-divide-decimals-in-context | g4-thousandths-as-decimals | 4.7 |  |
| G5 | g5-multiply-decimals-by-decimals | g4-thousandths-as-decimals | 5.0 |  |
| G5 | g5-multiply-decimals-by-integers | g4-thousandths-as-decimals | 4.8 |  |
| G5 | g5-place-value-integers-and-decimals | g4-thousandths-on-a-place-value-chart | 8.8 |  |
| G5 | g5-place-value-within-1 | g4-thousandths-on-a-place-value-chart | 7.1 |  |
| G5 | g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form | g4-thousandths-as-decimals | 8.5 |  |
| G5 | g5-round-decimals | g4-round-to-1-decimal-place | 9.5 |  |
| G5 | g5-add-and-subtract-any-two-fractions | g4-recognise-equivalent-fractions | 5.2 |  |
| G5 | g5-add-and-subtract-simple-fractions | g4-recognise-equivalent-fractions | 5.2 |  |
| G5 | g5-add-mixed-numbers | g4-add-to-a-mixed-number | 5.0 |  |
| G5 | g5-compare-and-order-denominator | g4-compare-and-order-fractions-greater-than-1 | 7.6 |  |
| G5 | g5-compare-and-order-numerator | g4-compare-and-order-fractions-greater-than-1 | 7.6 |  |
| G5 | g5-equivalent-fractions-and-simplifying | g4-recognise-equivalent-fractions | 8.5 |  |
| G5 | g5-equivalent-fractions-on-a-number-line | g4-recognise-equivalent-fractions | 8.5 |  |
| G5 | g5-multi-step-problems | g4-compare-and-order-fractions-greater-than-1 | 2.5 |  |
| G5 | g5-subtract-mixed-numbers | g4-subtract-from-a-mixed-number | 5.0 |  |
| G5 | g5-divide-a-fraction-by-an-integer | g4-multiply-a-unit-fraction-by-an-integer | 4.6 |  |
| G5 | g5-divide-a-whole-number-by-a-unit-fraction | g4-find-fractions-equivalent-to-a-unit-fraction | 4.6 |  |
| G5 | g5-divide-any-fraction-by-an-integer | g4-multiply-a-unit-fraction-by-an-integer | 4.6 |  |
| G5 | g5-find-the-area-of-a-rectangle-with-fractional-side-lengths | g4-order-and-compare-any-decimals-with-up-to-3-decimal-places | 3.0 |  |
| G5 | g5-fraction-of-an-amount | g4-fraction-of-an-amount | 8.5 |  |
| G5 | g5-fraction-of-an-amount-find-the-whole | g4-fraction-of-an-amount | 7.2 |  |
| G5 | g5-mixed-questions-with-fractions | g4-convert-mixed-numbers-to-improper-fractions | 4.6 |  |
| G5 | g5-multiplication-as-scaling | g4-thousandths-as-fractions | 1.8 | weak match |
| G5 | g5-multiply-fractions-by-fractions | g4-multiply-a-unit-fraction-by-an-integer | 6.5 |  |
| G5 | g5-multiply-fractions-by-integers | g4-multiply-a-unit-fraction-by-an-integer | 7.5 |  |
| G5 | g5-decimal-and-fraction-equivalents | g4-equivalent-fractions-and-decimals | 10.5 |  |
| G5 | g5-fractions-as-division | g4-subtract-fractions | 5.5 |  |

## Measurement (107 edges, 5 weak)

Spot check (10 chains): length and perimeter chains are good. Weak where the grade below has no lesson of that kind: G3 has no mass or capacity lessons (Sheet unit G2.MD.2 Mass and Capacity has no published step either), so G4 capacity and conversion edges fall back to G3 money conversions. Some lessons carry next-grade codes (G3 money steps carry 4.MD.A.2), which pulls G4 steps toward them.

Steps 121; chain length (grades below) average 3.2; chains with a to-build rung 0.

| Grade | Step | Requires (grade below) | Score | Flag |
|---|---|---|---|---|
| K | k-compare-lengths-and-heights | pk-compare-height | 10.2 |  |
| K | k-sort-into-categories-count-each-group-and-find-the-total | pk-explore-height | 2.0 |  |
| K | k-compare-capacity | pk-compare-capacity-spring | 11.5 |  |
| K | k-compare-mass | pk-compare-mass-spring | 11.5 |  |
| K | k-compare-volume | pk-compare-capacity-spring | 8.8 |  |
| K | k-full-and-empty | pk-explore-capacity | 7.5 |  |
| K | k-heavier-and-lighter | pk-find-a-balance | 7.5 |  |
| K | k-measure-capacity | pk-explore-capacity | 8.8 |  |
| K | k-measure-mass | pk-compare-mass-spring | 8.8 |  |
| K | k-before-and-after | pk-order-and-sequence-time | 2.0 |  |
| K | k-days-of-the-week | pk-order-and-sequence-time | 2.0 |  |
| K | k-months-of-the-year | pk-order-and-sequence-time | 2.0 |  |
| G1 | g1-compare-lengths-and-heights | k-compare-lengths-and-heights | 9.5 |  |
| G1 | g1-measure-in-centimetres | k-compare-lengths-and-heights | 6.3 |  |
| G1 | g1-order-lengths-and-heights | k-compare-lengths-and-heights | 7.5 |  |
| G1 | g1-compare-mass | k-compare-mass | 11.5 |  |
| G1 | g1-compare-volume-and-capacity | k-compare-capacity | 10.2 |  |
| G1 | g1-temperature | k-compare-capacity | 1.0 | weak match |
| G1 | g1-hours-in-a-day | k-months-of-the-year | 3.0 |  |
| G1 | g1-minutes-in-an-hour | k-months-of-the-year | 3.0 |  |
| G1 | g1-o-clock-and-half-past | k-months-of-the-year | 3.0 |  |
| G2 | g2-add-and-subtract-within-100-on-a-number-line-jumps-of-tens-and-ones | g1-order-lengths-and-heights | 2.0 |  |
| G2 | g2-add-lengths | g1-order-lengths-and-heights | 5.0 |  |
| G2 | g2-compare-lengths | g1-compare-lengths-and-heights | 10.2 |  |
| G2 | g2-compare-units-inches-feet-yards-and-centimetres | g1-measure-in-centimetres | 5.5 |  |
| G2 | g2-measure-and-estimate-in-inches-and-feet | g1-measure-in-centimetres | 4.7 |  |
| G2 | g2-measure-in-centimetres-and-millimetres | g1-measure-in-centimetres | 4.3 |  |
| G2 | g2-measure-in-metres-and-centimetres | g1-measure-in-centimetres | 6.3 |  |
| G2 | g2-measure-in-millimetres | g1-measure-in-centimetres | 4.5 |  |
| G2 | g2-measure-lengths-of-a-set-of-objects-to-the-nearest-whole-unit | g1-measure-in-centimetres | 5.0 |  |
| G2 | g2-metres-centimetres-and-millimetres | g1-order-lengths-and-heights | 5.5 |  |
| G2 | g2-record-the-measurement-data-in-a-table | g1-order-lengths-and-heights | 2.0 |  |
| G2 | g2-show-measurement-data-on-a-line-plot | g1-order-lengths-and-heights | 2.0 |  |
| G2 | g2-solve-longer-by-problems-using-bar-models | g1-order-lengths-and-heights | 4.0 |  |
| G2 | g2-solve-shorter-by-problems-using-bar-models | g1-order-lengths-and-heights | 2.0 |  |
| G2 | g2-subtract-lengths | g1-order-lengths-and-heights | 5.0 |  |
| G2 | g2-add-money-us-dollars-cents | g1-minutes-in-an-hour | 1.0 | weak match |
| G2 | g2-convert-pounds-and-pence-us-dollars-cents | g1-minutes-in-an-hour | 1.0 | weak match |
| G2 | g2-find-change-us-dollars-cents | g1-mixed-addition-and-subtraction | 3.0 | other strand |
| G2 | g2-pounds-and-pence-us-dollars-cents | g1-minutes-in-an-hour | 1.0 | weak match |
| G2 | g2-subtract-money-us-dollars-cents | g1-minutes-in-an-hour | 1.0 | weak match |
| G2 | g2-days-and-hours | g1-minutes-in-an-hour | 8.8 |  |
| G2 | g2-minutes-and-seconds | g1-minutes-in-an-hour | 8.8 |  |
| G2 | g2-read-time-on-a-digital-clock | g1-minutes-in-an-hour | 7.5 |  |
| G2 | g2-tell-the-time-to-5-minutes | g1-minutes-in-an-hour | 8.3 |  |
| G2 | g2-units-of-time | g1-minutes-in-an-hour | 7.5 |  |
| G2 | g2-use-am-and-pm | g1-minutes-in-an-hour | 7.5 |  |
| G2 | g2-years-months-and-days | g1-minutes-in-an-hour | 7.5 |  |
| G3 | g3-compare-areas | g2-compare-lengths | 3.3 |  |
| G3 | g3-count-squares | g2-solve-shorter-by-problems-using-bar-models | 2.0 |  |
| G3 | g3-make-shapes | g2-solve-shorter-by-problems-using-bar-models | 2.0 |  |
| G3 | g3-what-is-area | g2-solve-shorter-by-problems-using-bar-models | 2.0 |  |
| G3 | g3-area-as-multiplication | g2-units-of-time | 2.5 |  |
| G3 | g3-build-a-line-plot-from-inch-measurements | g2-show-measurement-data-on-a-line-plot | 5.7 |  |
| G3 | g3-calculate-the-perimeter-of-rectilinear-shapes | g2-solve-longer-by-problems-using-bar-models | 4.0 |  |
| G3 | g3-distributive-and-additive-area | g2-units-of-time | 2.5 |  |
| G3 | g3-find-missing-lengths-in-rectilinear-shapes | g2-subtract-lengths | 4.8 |  |
| G3 | g3-measure-and-estimate-mass-and-liquid-volume-g-kg-ml-l | g2-measure-in-centimetres-and-millimetres | 3.9 |  |
| G3 | g3-measure-to-the-half-and-quarter-inch | g2-measure-in-metres-and-centimetres | 4.7 |  |
| G3 | g3-partition-shapes-into-equal-areas | g2-measure-lengths-of-a-set-of-objects-to-the-nearest-whole-unit | 3.0 |  |
| G3 | g3-perimeter-of-a-rectangle | g2-solve-longer-by-problems-using-bar-models | 4.0 |  |
| G3 | g3-perimeter-of-polygons | g2-solve-longer-by-problems-using-bar-models | 4.0 |  |
| G3 | g3-perimeter-of-rectilinear-shapes | g2-solve-longer-by-problems-using-bar-models | 4.0 |  |
| G3 | g3-perimeter-of-regular-polygons | g2-solve-longer-by-problems-using-bar-models | 4.0 |  |
| G3 | g3-perimeter-on-a-grid | g2-solve-longer-by-problems-using-bar-models | 4.0 |  |
| G3 | g3-calculate-with-money-us-dollars-cents | g2-subtract-money-us-dollars-cents | 4.5 |  |
| G3 | g3-compare-amounts-of-money | g2-subtract-money-us-dollars-cents | 8.2 |  |
| G3 | g3-convert-between-pounds-and-pence | g2-convert-pounds-and-pence-us-dollars-cents | 8.2 |  |
| G3 | g3-estimate-with-money-us-dollars-cents | g2-subtract-money-us-dollars-cents | 4.5 |  |
| G3 | g3-pounds-tens-ones-and-pence-us-dollars-cents | g2-find-change-us-dollars-cents | 7.5 |  |
| G3 | g3-solve-problems-with-money-us-dollars-cents | g2-subtract-money-us-dollars-cents | 7.9 |  |
| G3 | g3-write-money-using-decimals | g2-subtract-money-us-dollars-cents | 4.7 |  |
| G3 | g3-convert-between-analogue-and-digital-times | g2-read-time-on-a-digital-clock | 2.5 |  |
| G3 | g3-convert-from-the-24-hour-clock | g2-days-and-hours | 4.8 |  |
| G3 | g3-convert-to-the-24-hour-clock | g2-days-and-hours | 4.8 |  |
| G3 | g3-hours-minutes-and-seconds | g2-minutes-and-seconds | 6.7 |  |
| G3 | g3-years-months-weeks-and-days | g2-years-months-and-days | 7.0 |  |
| G4 | g4-area-of-compound-shapes | g3-make-shapes | 5.0 |  |
| G4 | g4-area-of-rectangles | g3-distributive-and-additive-area | 8.5 |  |
| G4 | g4-estimate-area | g3-what-is-area | 8.5 |  |
| G4 | g4-perimeter-of-polygons | g3-perimeter-of-polygons | 11.5 |  |
| G4 | g4-perimeter-of-rectangles | g3-perimeter-of-a-rectangle | 11.5 |  |
| G4 | g4-perimeter-of-rectilinear-shapes | g3-perimeter-of-rectilinear-shapes | 11.5 |  |
| G4 | g4-calculate-with-timetables | g3-calculate-with-money-us-dollars-cents | 5.2 |  |
| G4 | g4-convert-between-metric-and-imperial-units | g3-convert-between-pounds-and-pence | 5.6 |  |
| G4 | g4-convert-units-of-length | g3-convert-between-pounds-and-pence | 5.2 |  |
| G4 | g4-convert-units-of-time | g3-convert-between-pounds-and-pence | 5.2 |  |
| G4 | g4-customary-capacity-cups-pints-quarts-and-gallons | g3-convert-between-pounds-and-pence | 4.5 |  |
| G4 | g4-customary-length-and-weight-inches-feet-yards-ounces-and-pounds | g3-convert-between-pounds-and-pence | 6.9 |  |
| G4 | g4-kilograms-and-kilometres | g3-convert-between-pounds-and-pence | 4.5 |  |
| G4 | g4-line-plots-with-fractions | g3-measure-to-the-half-and-quarter-inch | 5.5 |  |
| G4 | g4-measurement-word-problems-distance-time-mass-money-and-capacity | g3-solve-problems-with-money-us-dollars-cents | 7.2 |  |
| G4 | g4-millimetres-and-millilitres | g3-convert-between-pounds-and-pence | 4.5 |  |
| G4 | g4-estimate-capacity | g3-measure-and-estimate-mass-and-liquid-volume-g-kg-ml-l | 7.9 |  |
| G5 | g5-calculate-with-metric-measures | g4-convert-units-of-length | 5.5 |  |
| G5 | g5-convert-metric-measures | g4-convert-units-of-length | 8.3 |  |
| G5 | g5-imperial-measures | g4-convert-units-of-length | 5.5 |  |
| G5 | g5-metric-measures | g4-convert-units-of-length | 5.5 |  |
| G5 | g5-miles-and-kilometres | g4-convert-units-of-length | 5.5 |  |
| G5 | g5-area-and-perimeter | g4-perimeter-of-rectangles | 9.8 |  |
| G5 | g5-area-of-a-triangle-counting-squares | g4-estimate-area | 7.3 |  |
| G5 | g5-convert-customary-units-of-length-inches-feet-yards-miles | g4-convert-units-of-length | 8.0 |  |
| G5 | g5-fraction-line-plots | g4-line-plots-with-fractions | 7.0 |  |
| G5 | g5-shapes-same-area | g4-perimeter-of-rectilinear-shapes | 7.3 |  |
| G5 | g5-volume-counting-cubes | g4-estimate-capacity | 4.0 |  |
| G5 | g5-volume-of-a-cuboid | g4-estimate-capacity | 4.0 |  |
| G5 | g5-volume-of-composite-solids | g4-estimate-capacity | 4.0 |  |

## Geometry (57 edges, 6 weak)

Spot check (10 chains): shape chains are good. G4 and G5 angle steps go back to G3 Quadrilaterals, because G3 has no angle lesson on its Strand Map unit.

Steps 92; chain length (grades below) average 1.9; chains with a to-build rung 0.

| Grade | Step | Requires (grade below) | Score | Flag |
|---|---|---|---|---|
| K | k-build-and-draw-shapes | pk-replicate-and-build-scenes-and-constructions | 5.2 |  |
| K | k-compose-shapes-from-smaller-shapes | pk-compose-shapes | 10.2 |  |
| K | k-patterns-with-2d-and-3d-shapes | pk-rotate-shapes | 8.3 |  |
| K | k-recognise-and-name-2d-shapes | pk-recognise-and-name-3-d-shapes | 10.5 |  |
| K | k-recognise-and-name-3d-shapes | pk-recognise-and-name-3-d-shapes | 10.5 |  |
| K | k-sort-2d-shapes | pk-rotate-shapes | 8.5 |  |
| K | k-sort-3-d-shapes | pk-find-2-d-shapes-within-3-d-shapes-summer | 10.9 |  |
| K | k-sort-3d-shapes | pk-decompose-shapes | 4.0 |  |
| K | k-describe-position-above-and-below | pk-describe-position | 8.5 |  |
| K | k-describe-position-forwards-and-backwards | pk-describe-position | 8.5 |  |
| K | k-describe-position-left-and-right | pk-describe-position | 8.5 |  |
| K | k-describe-turns | pk-describe-positions | 6.8 |  |
| K | k-ordinal-numbers | pk-continue-patterns-beyond-10-14-20 | 3.0 | other strand |
| G1 | g1-count-edges-on-3d-shapes | k-patterns-with-2d-and-3d-shapes | 5.3 |  |
| G1 | g1-count-faces-on-3d-shapes | k-patterns-with-2d-and-3d-shapes | 5.3 |  |
| G1 | g1-count-sides-on-2d-shapes | k-sort-2d-shapes | 5.6 |  |
| G1 | g1-count-vertices-on-2d-shapes | k-sort-2d-shapes | 5.6 |  |
| G1 | g1-count-vertices-on-3d-shapes | k-patterns-with-2d-and-3d-shapes | 5.3 |  |
| G1 | g1-draw-2d-shapes | k-build-and-draw-shapes | 9.5 |  |
| G1 | g1-make-patterns-with-2d-and-3d-shapes | k-patterns-with-2d-and-3d-shapes | 10.7 |  |
| G1 | g1-recognise-2d-and-3d-shapes | k-patterns-with-2d-and-3d-shapes | 6.4 |  |
| G1 | g1-sort-2d-shapes | k-sort-2d-shapes | 11.5 |  |
| G1 | g1-sort-3d-shapes | k-sort-2d-shapes | 9.5 |  |
| G1 | g1-compose-and-recompose-shapes | k-sort-2d-shapes | 5.3 |  |
| G1 | g1-describe-movement | k-describe-turns | 6.8 |  |
| G1 | g1-describe-movement-and-turns | k-describe-turns | 10.2 |  |
| G1 | g1-describe-turns | k-describe-turns | 11.5 |  |
| G1 | g1-language-of-position | k-describe-position-above-and-below | 8.3 |  |
| G1 | g1-shape-patterns-with-turns | k-describe-turns | 6.5 |  |
| G2 | g2-draw-polygons | g1-draw-2d-shapes | 8.5 |  |
| G2 | g2-make-3d-shapes | g1-count-vertices-on-3d-shapes | 9.1 |  |
| G2 | g2-measure-and-draw-accurately | g1-draw-2d-shapes | 1.8 | weak match |
| G2 | g2-recognise-and-describe-2d-shapes | g1-recognise-2d-and-3d-shapes | 5.4 |  |
| G2 | g2-recognise-and-describe-3d-shapes | g1-recognise-2d-and-3d-shapes | 5.4 |  |
| G2 | g2-right-angles | g1-count-vertices-on-3d-shapes | 5.5 |  |
| G2 | g2-turns-and-angles | g1-describe-turns | 5.8 |  |
| G3 | g3-polygons | g2-draw-polygons | 7.5 |  |
| G3 | g3-quadrilaterals | g2-draw-polygons | 5.5 |  |
| G3 | g3-triangles | g2-draw-polygons | 5.5 |  |
| G4 | g4-3d-shapes | g3-quadrilaterals | 5.5 |  |
| G4 | g4-calculate-angles-around-a-point | g3-quadrilaterals | 1.0 | weak match |
| G4 | g4-calculate-angles-on-a-straight-line | g3-quadrilaterals | 1.0 | weak match |
| G4 | g4-classify-angles | g3-quadrilaterals | 3.5 |  |
| G4 | g4-draw-lines-and-angles-accurately | g3-quadrilaterals | 3.5 |  |
| G4 | g4-estimate-angles | g3-quadrilaterals | 1.0 | weak match |
| G4 | g4-lengths-and-angles-in-shapes | g3-quadrilaterals | 4.0 |  |
| G4 | g4-measure-angles-up-to-180 | g3-quadrilaterals | 1.0 | weak match |
| G4 | g4-points-lines-line-segments-and-rays | g3-quadrilaterals | 3.5 |  |
| G4 | g4-regular-and-irregular-polygons | g3-polygons | 5.3 |  |
| G4 | g4-understand-and-use-degrees | g3-quadrilaterals | 1.0 | weak match |
| G4 | g4-lines-of-symmetry | g3-quadrilaterals | 3.0 |  |
| G4 | g4-angles-are-additive-find-an-unknown-angle-in-a-decomposed-angle | g3-comparison-sum-and-difference | 2.0 |  |
| G5 | g5-calculate-angles | g4-calculate-angles-on-a-straight-line | 9.5 |  |
| G5 | g5-classify-two-dimensional-figures-in-a-hierarchy | g4-regular-and-irregular-polygons | 5.5 |  |
| G5 | g5-draw-shapes-accurately | g4-draw-lines-and-angles-accurately | 9.1 |  |
| G5 | g5-measure-and-classify-angles | g4-measure-angles-up-to-180 | 9.5 |  |
| G5 | g5-the-first-quadrant | g4-lengths-and-angles-in-shapes | 2.5 |  |

## Statistics and Data (19 edges, 1 weak)

Spot check (10 chains): good. Note: "Angles are additive" (4.MD.C.7) sits in the site's G4 Statistics unit (G4.MD.2); it looks misfiled and probably belongs in G4 Shape (Geometry).

Steps 19; chain length (grades below) average 3.6; chains with a to-build rung 0.

| Grade | Step | Requires (grade below) | Score | Flag |
|---|---|---|---|---|
| G1 | g1-block-diagrams | k-sort-objects | 1.0 | weak match |
| G1 | g1-draw-pictograms-1-1 | k-sort-objects | 3.0 |  |
| G1 | g1-interpret-pictograms-1-1 | k-sort-objects | 3.0 |  |
| G1 | g1-make-tally-charts | k-sort-objects | 3.0 |  |
| G1 | g1-tables | k-sort-objects | 3.0 |  |
| G2 | g2-collect-and-represent-data | g1-interpret-pictograms-1-1 | 7.5 |  |
| G2 | g2-draw-bar-charts | g1-draw-pictograms-1-1 | 8.3 |  |
| G2 | g2-draw-pictograms | g1-draw-pictograms-1-1 | 10.2 |  |
| G2 | g2-interpret-bar-charts | g1-interpret-pictograms-1-1 | 8.3 |  |
| G2 | g2-interpret-pictograms | g1-interpret-pictograms-1-1 | 10.2 |  |
| G2 | g2-two-way-tables | g1-interpret-pictograms-1-1 | 7.5 |  |
| G3 | g3-comparison-sum-and-difference | g2-two-way-tables | 2.0 |  |
| G3 | g3-interpret-charts | g2-interpret-bar-charts | 6.7 |  |
| G4 | g4-read-and-interpret-tables | g3-interpret-charts | 4.0 |  |
| G4 | g4-read-and-interpret-timetables | g3-interpret-charts | 3.0 |  |
| G4 | g4-two-way-tables | g3-interpret-charts | 3.0 |  |
| G5 | g5-dual-bar-charts | g4-two-way-tables | 3.0 |  |
| G5 | g5-line-graphs | g4-two-way-tables | 3.0 |  |
| G5 | g5-the-mean | g4-two-way-tables | 3.0 |  |

## Operations and Algebra (23 edges, 0 weak)

Split from the pilot strand (Tim, 4 Dec): its cross-grade edges are the pilot's hand-checked edges. No K or Grade 1 unit: G2 word problems chain to G1 Solve one-step word problems (Addition and Subtraction), and PK patterns end the chain.

Steps 25; chain length (grades below) average 4.8; chains with a to-build rung 23.

| Grade | Step | Requires (grade below) | Score | Flag |
|---|---|---|---|---|
| G2 | g2-solve-one-step-word-problems-using-bar-models | g1-solve-one-step-word-problems-within-20-using-bar-models |  | hand-checked; other strand |
| G2 | g2-solve-two-step-word-problems-identifying-both-operations | g1-solve-one-step-word-problems-within-20-using-bar-models |  | hand-checked; other strand |
| G3 | g3-find-the-rule-in-an-input-output-table | g2-reasoning-about-multiplication |  | hand-checked; other strand |
| G3 | g3-patterns-on-the-multiplication-table | g2-odd-and-even-numbers |  | hand-checked; other strand |
| G3 | g3-properties-of-multiplication-commutative-identity-and-distributive | g2-reasoning-about-multiplication |  | hand-checked; other strand |
| G3 | g3-two-step-word-problems-with-the-four-operations | g2-solve-two-step-word-problems-identifying-both-operations |  | hand-checked |
| G4 | g4-extend-growing-shape-patterns | g3-find-the-rule-in-an-input-output-table |  | hand-checked |
| G4 | g4-find-emergent-features-e-g-units-digit-cycle | g3-patterns-on-the-multiplication-table |  | hand-checked |
| G4 | g4-follow-a-given-rule-to-extend-a-number-pattern | g3-find-the-rule-in-an-input-output-table |  | hand-checked |
| G4 | g4-multi-step-word-problems-divide-and-interpret-the-remainder | g3-two-step-word-problems-with-the-four-operations |  | hand-checked |
| G5 | g5-add-or-multiply | g4-multiplicative-comparison-times-as-many |  | hand-checked; other strand |
| G5 | g5-1-step-function-machines | g4-follow-a-given-rule-to-extend-a-number-pattern |  | hand-checked |
| G5 | g5-2-step-function-machines | g4-follow-a-given-rule-to-extend-a-number-pattern |  | hand-checked |
| G5 | g5-evaluate-expressions-with-parentheses-brackets-and-braces | g4-solve-problems-with-multiplication-and-division |  | hand-checked; other strand |
| G5 | g5-form-ordered-pairs-from-corresponding-terms | g4-follow-a-given-rule-to-extend-a-number-pattern |  | hand-checked |
| G5 | g5-generate-two-sequences-using-two-different-rules | g4-follow-a-given-rule-to-extend-a-number-pattern |  | hand-checked |
| G5 | g5-order-of-operations | g4-solve-problems-with-multiplication-and-division |  | hand-checked; other strand |
| G5 | g5-solve-multi-step-problems | g4-solve-problems-with-multiplication-and-division |  | hand-checked; other strand |
| G5 | g5-write-and-interpret-numerical-expressions-words-to-expressions-expressions-to-words | g4-multiplicative-comparison-times-as-many |  | hand-checked; other strand |
| G5 | g5-consolidation-of-arithmetic | g4-solve-problems-with-multiplication-and-division |  | hand-checked; other strand |
| G5 | g5-end-of-year-investigation-projects | g4-solve-problems-with-multiplication-and-division |  | hand-checked; other strand |
| G5 | g5-problem-solving-across-strands | g4-multi-step-word-problems-divide-and-interpret-the-remainder |  | hand-checked |
| G5 | g5-reasoning-tasks | g4-solve-problems-with-multiplication-and-division |  | hand-checked; other strand |

