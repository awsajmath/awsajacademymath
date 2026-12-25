"""Prerequisite chains for every small step (HANDOFF_STREAMS section 3).

    python3 lessons/_kit/strands/build_prereq.py      # writes prereq.json and prereq_review.md; exit 1 if a check fails

Edges ("requires", direct prerequisites only):
  wrm-order     the step before it in the same Sheet unit (calendar week, then WRM step number): read from the pacing
  cross-grade   the best match in the grade below, among the units the Strand Map gives that strand and grade
                (borrowed cells included). Scored on shared CCSS codes, same domain and standard number one grade down,
                title words, and unit_map.json comes_from (unit level). The step choice is inferred, so every
                cross-grade edge is listed in prereq_review.md. HAND (below) overrides the choice; hand-checked edges
                are marked so.
"chain" is computed, never hand-edited: for each lower grade of the strand, the nearest step (fewest edges) reachable
through "requires", preferring steps of that strand and grade's Strand Map units. A grade whose Strand Map units have no
published step yet gets {"grade", "step": null, "to_build": "<unit ids>"} and is listed under "To build".
Checks (exit 1): no cycles; every chain reaches PK (the lowest grade of every strand on the Strand Map); every chain step
is a published step or a to-build entry.
"""
import json, os, re, sys
from collections import Counter, defaultdict, deque
import strandlib as S
import coverage_check as CC

STOP = set('a an and the of to by in on with from up for using use find any numbers number objects more less within'.split())
SYN = {'division': 'divide', 'dividing': 'divide', 'multiplication': 'multiply', 'multiplying': 'multiply', 'times': 'multiply',
       'subtraction': 'subtract', 'subtracting': 'subtract', 'addition': 'add', 'adding': 'add', 'sharing': 'share',
       'grouping': 'group', 'groups': 'group', 'fractions': 'fraction', 'decimals': 'decimal', 'percentages': 'percent',
       'percentage': 'percent', 'multiples': 'multiple', 'factors': 'factor', 'doubling': 'double', 'doubles': 'double',
       'halving': 'half', 'halves': 'half', 'shapes': 'shape', 'lengths': 'length', 'tables': 'table', 'arrays': 'array'}
# Pilot strand Multiplication, Division, Operations (28 Nov; since 4 Dec split into Multiplication and Division and
# Operations and Algebra): every cross-grade edge hand-checked. Values are real slugs.
# topic classes: a lower step in the same class as the step scores 2 more (keeps money with money, time with time ...)
CLASSES = {
    'money': 'money coin coins note notes riyal riyals dirham dirhams dollar dollars cent cents pence pound pounds change price',
    'time': 'time clock minute minutes hour hours day days week weeks month months year o clock past quarter am pm 24 schedule schedules second seconds before after morning',
    'length': 'length lengths height heights long longer short tall taller cm metre metres m km inch inches feet foot yard ruler perimeter distance',
    'mass': 'mass heavy heavier light lighter kg gram grams kilogram weigh weight balance',
    'capacity': 'capacity volume litre litres ml millilitre full empty pitcher cup',
    'area': 'area square squares rectilinear cover',
    'angle': 'angle angles turn turns degree degrees protractor right acute obtuse',
    'fraction': 'fraction fractions half halves quarter quarters third thirds whole part parts equal unequal numerator denominator share sharing',
    'decimal': 'decimal decimals tenth tenths hundredth hundredths thousandth thousandths percent percentage percentages',
    'data': 'data tally chart charts table tables picture graph picture graphs bar graph graphs plot mean sort categories',
    'shape': 'shape shapes 2d 3d 2 d 3 d triangle triangles circle square rectangle polygon polygons cube rectangular prism sphere cone cylinder pyramid prism sides vertices faces symmetry quadrilateral quadrilaterals',
    'position': 'position direction left right above below forward turn coordinates coordinate grid translation map maps',
    'pattern': 'pattern patterns rule rules sequence sequences repeating',
}
CLASSW = {k: set(v.split()) for k, v in CLASSES.items()}


def classes(t):
    w = set(re.findall(r'[a-z0-9]+', S.norm(t)))
    return {k for k, v in CLASSW.items() if w & v}


HAND = {
    # K (K.OA.3) <- PK (PK.CC.8)
    'k-count-in-10s': ['pk-grouping'],
    'k-make-doubles': ['pk-play-with-and-build-doubles'],
    # G1 (G1.OA.2) <- K
    'g1-doubling-and-halving': ['k-make-doubles'],
    # G2 (G2.OA.1, G2.OA.2) <- G1. The G1 equal-groups lessons are enrichment, so counting in steps and doubling carry the rung.
    'g2-solve-one-step-word-problems-using-bar-models': ['g1-solve-one-step-word-problems-within-20-using-bar-models'],
    'g2-solve-two-step-word-problems-identifying-both-operations': ['g1-solve-one-step-word-problems-within-20-using-bar-models'],
    'g2-multiples-of-10': ['g1-count-in-2s-5s-and-10s'],
    'g2-multiplication-equal-groups': ['g1-doubling-and-halving'],
    'g2-use-arrays': ['g1-count-in-2s-5s-and-10s'],
    'g2-multiples-of-2': ['g1-count-in-2s-5s-and-10s'],
    'g2-multiples-of-5-and-10': ['g1-count-in-2s-5s-and-10s'],
    'g2-multiply-by-3': ['g1-count-in-3s'],
    'g2-the-3-times-table': ['g1-count-in-3s'],
    'g2-multiply-by-4': ['g1-doubling-and-halving'],
    'g2-the-4-times-table': ['g1-doubling-and-halving'],
    'g2-odd-and-even-numbers': ['g1-count-in-2s-5s-and-10s'],
    'g2-reasoning-about-multiplication': ['g1-doubling-and-halving'],
    'g2-doubling-and-halving': ['g1-doubling-and-halving'],
    # G3 (G3.OA.1, G3.OA.2) <- G2
    'g3-multiples-of-3': ['g2-the-3-times-table'],
    'g3-multiply-and-divide-by-6': ['g2-the-3-times-table'],
    'g3-6-times-table-and-division-facts': ['g2-the-3-times-table'],
    'g3-multiply-and-divide-by-9': ['g2-the-3-times-table'],
    'g3-9-times-table-and-division-facts': ['g2-the-3-times-table'],
    'g3-the-3-6-and-9-times-tables': ['g2-the-3-times-table'],
    'g3-multiply-and-divide-by-7': ['g2-reasoning-about-multiplication'],
    'g3-7-times-table-and-division-facts': ['g2-reasoning-about-multiplication'],
    'g3-11-times-table-and-division-facts': ['g2-multiples-of-10'],
    'g3-12-times-table-and-division-facts': ['g2-the-4-times-table'],
    'g3-multiply-by-1-and-0': ['g2-multiplication-equal-groups'],
    'g3-divide-a-number-by-1-and-itself': ['g2-reasoning-about-multiplication'],
    'g3-find-the-rule-in-an-input-output-table': ['g2-reasoning-about-multiplication'],
    'g3-patterns-on-the-multiplication-table': ['g2-odd-and-even-numbers'],
    'g3-properties-of-multiplication-commutative-identity-and-distributive': ['g2-reasoning-about-multiplication'],
    'g3-multiply-three-numbers': ['g2-reasoning-about-multiplication'],
    'g3-two-step-word-problems-with-the-four-operations': ['g2-solve-two-step-word-problems-identifying-both-operations'],
    'g3-factor-pairs': ['g2-use-arrays'],
    'g3-use-factor-pairs': ['g2-use-arrays'],
    'g3-correspondence-problems': ['g2-multiplication-equal-groups'],
    'g3-efficient-multiplication': ['g2-reasoning-about-multiplication'],
    'g3-multiply-by-10': ['g2-multiples-of-10'],
    'g3-related-facts-multiplication-and-division': ['g2-reasoning-about-multiplication'],
    'g3-divide-a-2-digit-number-by-a-1-digit-number-1': ['g2-multiplication-equal-groups'],
    # G4 (G4.OA.1, G4.NBT.3) <- G3. G3 has no written multiplication step (CCSS starts it at 4.NBT.B.5).
    'g4-multiply-by-10-100-and-1000': ['g3-multiply-by-10'],
    'g4-divide-by-10-100-and-1000': ['g3-multiply-by-10'],
    'g4-multiply-up-to-a-4-digit-number-by-a-1-digit-number': ['g3-properties-of-multiplication-commutative-identity-and-distributive'],
    'g4-multiply-a-2-digit-number-by-a-2-digit-number-area-model': ['g3-properties-of-multiplication-commutative-identity-and-distributive'],
    'g4-multiply-a-2-digit-number-by-a-2-digit-number': ['g3-multiply-by-10'],
    'g4-short-division': ['g3-divide-a-2-digit-number-by-a-1-digit-number-1'],
    'g4-divide-a-4-digit-number-by-a-1-digit-number': ['g3-divide-a-2-digit-number-by-a-1-digit-number-1'],
    'g4-divide-with-remainders': ['g3-divide-a-2-digit-number-by-a-1-digit-number-1'],
    'g4-efficient-division': ['g3-divide-a-2-digit-number-by-a-1-digit-number-1'],
    'g4-multiples': ['g3-multiples-of-3'],
    'g4-common-multiples': ['g3-multiples-of-3'],
    'g4-factors': ['g3-factor-pairs'],
    'g4-common-factors': ['g3-use-factor-pairs'],
    'g4-prime-numbers': ['g3-use-factor-pairs'],
    'g4-extend-growing-shape-patterns': ['g3-find-the-rule-in-an-input-output-table'],
    'g4-find-emergent-features-e-g-units-digit-cycle': ['g3-patterns-on-the-multiplication-table'],
    'g4-follow-a-given-rule-to-extend-a-number-pattern': ['g3-find-the-rule-in-an-input-output-table'],
    'g4-multiples-of-10-100-and-1000': ['g3-multiply-by-10'],
    'g4-multiplicative-comparison-times-as-many': ['g3-correspondence-problems'],
    'g4-multiplicative-comparison-word-problems-how-many-times-as-many-unknown-multiplier': ['g3-correspondence-problems'],
    'g4-solve-problems-with-multiplication': ['g3-two-step-word-problems-with-the-four-operations'],
    'g4-multi-step-word-problems-divide-and-interpret-the-remainder': ['g3-two-step-word-problems-with-the-four-operations'],
    'g4-solve-problems-with-multiplication-and-division': ['g3-two-step-word-problems-with-the-four-operations'],
    # G5 (G5.NBT.2 Four Operations, G5.OA.1-3) <- G4. Two edges leave the strand (marked "other strand" in the review).
    'g5-add-and-subtract-integers': ['g4-add-whole-numbers-with-more-than-four-digits', 'g4-subtract-whole-numbers-with-more-than-four-digits'],
    'g5-multiply-up-to-a-4-digit-number-by-a-2-digit-number': ['g4-multiply-a-2-digit-number-by-a-2-digit-number'],
    'g5-solve-problems-with-multiplication': ['g4-solve-problems-with-multiplication'],
    'g5-short-division': ['g4-short-division'],
    'g5-division-using-factors': ['g4-factors'],
    'g5-introduction-to-long-division': ['g4-divide-a-4-digit-number-by-a-1-digit-number'],
    'g5-long-division-with-remainders': ['g4-divide-with-remainders'],
    'g5-solve-problems-with-division': ['g4-multi-step-word-problems-divide-and-interpret-the-remainder'],
    'g5-reason-from-known-facts': ['g4-solve-problems-with-multiplication-and-division'],
    'g5-multiply-by-10-100-and-1000': ['g4-multiply-by-10-100-and-1000'],
    'g5-divide-by-10-100-and-1000': ['g4-divide-by-10-100-and-1000'],
    'g5-common-factors': ['g4-common-factors'],
    'g5-common-multiples': ['g4-common-multiples'],
    'g5-factors': ['g4-factors'],
    'g5-mental-calculations-and-estimation': ['g4-round-to-check-answers'],
    'g5-rules-of-divisibility': ['g4-multiples'],
    'g5-primes-to-100': ['g4-prime-numbers'],
    'g5-solve-multi-step-problems': ['g4-solve-problems-with-multiplication-and-division'],
    'g5-order-of-operations': ['g4-solve-problems-with-multiplication-and-division'],
    'g5-evaluate-expressions-with-parentheses-brackets-and-braces': ['g4-solve-problems-with-multiplication-and-division'],
    'g5-write-and-interpret-numerical-expressions-words-to-expressions-expressions-to-words': ['g4-multiplicative-comparison-times-as-many'],
    'g5-1-step-function-machines': ['g4-follow-a-given-rule-to-extend-a-number-pattern'],
    'g5-2-step-function-machines': ['g4-follow-a-given-rule-to-extend-a-number-pattern'],
    'g5-form-ordered-pairs-from-corresponding-terms': ['g4-follow-a-given-rule-to-extend-a-number-pattern'],
    'g5-generate-two-sequences-using-two-different-rules': ['g4-follow-a-given-rule-to-extend-a-number-pattern'],
    'g5-add-or-multiply': ['g4-multiplicative-comparison-times-as-many'],
    'g5-consolidation-of-arithmetic': ['g4-solve-problems-with-multiplication-and-division'],
    'g5-end-of-year-investigation-projects': ['g4-solve-problems-with-multiplication-and-division'],
    'g5-problem-solving-across-strands': ['g4-multi-step-word-problems-divide-and-interpret-the-remainder'],
    'g5-reasoning-tasks': ['g4-solve-problems-with-multiplication-and-division'],
}


# D15 prerequisite review (29 Nov): links checked against the CCSS progressions and the lessons; reasons in
# lessons/_kit/handoff/PREREQ_REVIEW_D15.md. Applied after the wrm-order and cross-grade edges: step -> (drop, add).
REVIEW_D15 = {
    'pk-compare-amounts': (['pk-create-sorting-rules'], ['pk-match-objects']),
    'pk-combine-2-groups': (['pk-double-to-8-make-a-double'], ['pk-composition-of-6-7-and-8']),
    'k-less-than-greater-than-equal-to': (['pk-bonds-to-10-3-parts'], ['pk-compare-numbers-to-10']),
    'k-1-more': (['pk-1-less'], ['pk-1-more']),
    'k-count-backwards-within-10': (['pk-build-numbers-beyond-10-10-13'], ['pk-1-less']),
    'k-order-objects-and-numbers': (['pk-match-objects'], ['pk-compare-numbers-to-10']),
    'k-compare-numbers-to-20': (['k-estimate-on-a-number-line-to-20'], ['k-count-within-20']),
    'k-1-more-1-less': (['k-estimate-on-a-number-line-to-50'], ['k-count-from-20-to-50']),
    'g1-compare-objects': (['g1-estimate-numbers-on-a-number-line'], ['g1-recognise-tens-and-ones']),
    'g2-number-line-to-100': (['g2-count-in-50s'], []),
    'g3-round-to-the-nearest-100': (['g2-number-line-to-100'], ['g2-number-line-to-1000']),
    'g4-numbers-to-10000': (['g3-round-to-the-nearest-10-100-or-1000'], ['g3-represent-numbers-to-1000']),
    'g4-numbers-to-100000': (['g3-round-to-the-nearest-10-100-or-1000'], ['g3-represent-numbers-to-1000']),
    'g4-numbers-to-1000000': (['g3-number-line-to-1000'], ['g3-represent-numbers-to-1000']),
    'g4-read-and-write-numbers-to-1000000': (['g3-number-line-to-1000'], ['g3-represent-numbers-to-1000']),
    'g4-compare-and-order-numbers-to-100000': (['g3-round-to-the-nearest-10-100-or-1000'], ['g3-number-line-to-1000']),
    'g4-powers-of-10': (['g3-round-to-the-nearest-10'], ['g3-multiply-by-10']),
    'g4-10-100-1000-10000-100000-more-or-less': (['g3-round-to-the-nearest-10-100-or-1000'], ['g3-partition-numbers-to-1000']),
    'g4-place-value-10-times-and-one-tenth-of-a-digit-s-value': (['g3-round-to-the-nearest-10'], ['g3-multiply-by-10']),
    'g4-multiply-and-divide-multiples-of-10-using-basic-facts-e-g-90-x-50-300-30': (['g3-round-to-the-nearest-10'], ['g3-multiply-by-10']),
    'g5-numbers-to-10000000': (['g4-numbers-to-10000'], ['g4-numbers-to-1000000']),
    'g5-number-line-to-10000000': (['g4-place-value-10-times-and-one-tenth-of-a-digit-s-value'], ['g4-number-line-to-1000000']),
    'g1-add-by-making-10': (['k-doubles'], ['k-number-bonds-to-10']),
    'g1-add-to-the-next-10': (['k-doubles'], ['k-number-bonds-to-10']),
    'g1-add-across-a-10': (['k-doubles'], ['k-number-bonds-to-10']),
    'g1-subtract-across-10': (['k-doubles'], ['k-number-bonds-to-10']),
    'g1-add-and-subtract-1s': (['k-subtraction-finding-the-difference'], ['k-add-by-counting-on-within-20', 'k-subtraction-counting-back']),
    'g1-10-more-10-less': (['k-add-by-counting-on-within-20'], ['k-partition-into-tens-and-ones']),
    'g1-solve-one-step-word-problems-within-20-using-bar-models': (['g1-add-three-1-digit-numbers'], ['g1-fact-families-addition-and-subtraction-bonds-within-20']),
    'g1-add-and-subtract-10s': (['k-add-and-subtract-within-5-written-vertically-column-form'], ['k-tens-to-100']),
    'g1-add-two-2-digit-numbers-not-across-a-10': (['k-add-or-subtract-1-or-2'], ['k-partition-into-tens-and-ones']),
    'g1-add-two-2-digit-numbers-across-a-10': (['k-add-or-subtract-1-or-2'], ['k-partition-into-tens-and-ones']),
    'g2-add-and-subtract-100s': (['g1-mixed-addition-and-subtraction'], ['g1-add-and-subtract-10s']),
    'g2-apply-number-bonds-within-10': (['g2-add-up-to-four-two-digit-numbers'], []),
    'g3-add-two-4-digit-numbers-more-than-one-exchange': (['g2-inverse-operations'], ['g2-add-two-numbers-across-a-100']),
    'g3-subtract-two-4-digit-numbers-more-than-one-exchange': (['g2-inverse-operations'], ['g2-subtract-two-numbers-across-a-100']),
    'g2-multiples-of-2': (['g2-use-arrays'], ['g2-multiplication-equal-groups']),
    'g2-odd-and-even-numbers': (['g2-multiply-by-4'], []),
    'g3-correspondence-problems': (['g3-use-factor-pairs'], []),
    'g4-multiplicative-comparison-times-as-many': (['g4-multiples-of-10-100-and-1000'], []),
    'g4-solve-problems-with-multiplication': (['g4-efficient-division'], ['g4-multiply-up-to-a-4-digit-number-by-a-1-digit-number']),
    'g4-multi-step-word-problems-divide-and-interpret-the-remainder': (['g4-multiplicative-comparison-word-problems-how-many-times-as-many-unknown-multiplier'], ['g4-divide-with-remainders']),
    'g5-multiply-up-to-a-4-digit-number-by-a-2-digit-number': (['g5-add-and-subtract-integers'], []),
    'g5-mental-calculations-and-estimation': (['g5-common-multiples'], []),
    'g1-introduction-to-parts-and-whole': (['pk-even-and-odd-sharing'], ['pk-composition-to-10']),
    'g1-equal-and-unequal-parts': (['pk-even-and-odd-sharing'], ['pk-sharing']),
    'g1-recognise-a-half': (['pk-even-and-odd-sharing'], []),
    'g1-recognise-a-quarter': (['pk-even-and-odd-sharing'], []),
    'g1-find-a-quarter': (['pk-even-and-odd-sharing'], ['pk-sharing']),
    'g1-find-the-whole': (['pk-even-and-odd-sharing'], []),
    'g1-unit-fractions': (['pk-even-and-odd-sharing'], []),
    'g1-recognise-three-quarters': (['pk-even-and-odd-sharing'], []),
    'g2-partition-a-rectangle-into-rows-and-columns-of-squares': (['g1-recognise-three-quarters'], ['g1-compose-and-recompose-shapes', 'g1-equal-and-unequal-parts']),
    'g5-multiply-and-divide-decimals-by-powers-of-10-written-with-exponents-10-1-10-2-10-3-and-explain-the-pattern': (['g5-round-decimals', 'g4-round-to-1-decimal-place'], ['g4-thousandths-on-a-place-value-chart', 'g5-powers-of-10', 'g5-divide-by-10-100-and-1000']),
    'g5-fractions-as-division': (['g4-subtract-fractions'], ['g4-convert-improper-fractions-to-mixed-numbers']),
    'pk-compare-mass-spring': (['pk-compare-capacity'], ['pk-compare-mass']),
    'pk-explore-capacity': (['pk-find-a-balance'], ['pk-compare-capacity']),
    'k-compare-lengths-and-heights': (['k-sort-into-categories-count-each-group-and-find-the-total'], []),
    'k-full-and-empty': (['k-compare-mass'], []),
    'g1-o-clock-and-half-past': (['k-months-of-the-year'], ['k-count-within-20']),
    'g1-hours-in-a-day': (['k-months-of-the-year'], []),
    'g1-minutes-in-an-hour': (['k-months-of-the-year'], ['g1-count-in-2s-5s-and-10s']),
    'g2-add-and-subtract-within-100-on-a-number-line-jumps-of-tens-and-ones': (['g1-order-lengths-and-heights'], ['g1-10s-and-1s-on-the-number-line-to-100']),
    'g2-add-lengths': (['g2-compare-lengths'], ['g2-measure-in-metres-and-centimetres']),
    'g2-solve-longer-by-problems-using-bar-models': (['g2-show-measurement-data-on-a-line-plot'], ['g2-compare-lengths']),
    'g2-pounds-and-pence-us-dollars-cents': (['g1-minutes-in-an-hour'], ['g1-count-in-2s-5s-and-10s']),
    'g2-convert-pounds-and-pence-us-dollars-cents': (['g1-minutes-in-an-hour'], []),
    'g2-add-money-us-dollars-cents': (['g1-minutes-in-an-hour'], ['g1-add-two-2-digit-numbers-across-a-10']),
    'g2-subtract-money-us-dollars-cents': (['g1-minutes-in-an-hour'], []),
    'g3-partition-shapes-into-equal-areas': (['g2-measure-lengths-of-a-set-of-objects-to-the-nearest-whole-unit'], ['g2-understand-the-whole', 'g2-partition-a-rectangle-into-rows-and-columns-of-squares']),
    'g3-what-is-area': (['g2-solve-shorter-by-problems-using-bar-models'], ['g2-partition-a-rectangle-into-rows-and-columns-of-squares']),
    'g3-make-shapes': (['g2-solve-shorter-by-problems-using-bar-models'], []),
    'g3-measure-to-the-half-and-quarter-inch': (['g3-perimeter-of-polygons'], ['g3-fractions-on-a-number-line']),
    'g4-kilograms-and-kilometres': (['g4-line-plots-with-fractions', 'g3-convert-between-pounds-and-pence'], ['g3-measure-and-estimate-mass-and-liquid-volume-g-kg-ml-l', 'g4-multiply-by-10-100-and-1000']),
    'g4-millimetres-and-millilitres': (['g3-convert-between-pounds-and-pence'], ['g3-measure-and-estimate-mass-and-liquid-volume-g-kg-ml-l']),
    'g4-customary-capacity-cups-pints-quarts-and-gallons': (['g3-convert-between-pounds-and-pence'], []),
    'g4-convert-units-of-length': (['g3-convert-between-pounds-and-pence'], ['g2-metres-centimetres-and-millimetres']),
    'g4-convert-units-of-time': (['g3-convert-between-pounds-and-pence'], ['g3-hours-minutes-and-seconds', 'g3-years-months-weeks-and-days']),
    'g4-customary-length-and-weight-inches-feet-yards-ounces-and-pounds': (['g3-convert-between-pounds-and-pence'], ['g3-measure-to-the-half-and-quarter-inch']),
    'g4-convert-between-metric-and-imperial-units': (['g3-convert-between-pounds-and-pence'], []),
    'g4-calculate-with-timetables': (['g3-calculate-with-money-us-dollars-cents'], ['g3-convert-from-the-24-hour-clock', 'g4-read-and-interpret-timetables']),
    'g5-volume-of-a-cuboid': (['g4-estimate-capacity'], ['g4-area-of-rectangles']),
    'g5-volume-of-composite-solids': (['g4-estimate-capacity'], ['g4-area-of-compound-shapes']),
    'g5-convert-customary-units-of-length-inches-feet-yards-miles': ([], ['g4-customary-length-and-weight-inches-feet-yards-ounces-and-pounds']),
    'g5-imperial-measures': ([], ['g4-customary-length-and-weight-inches-feet-yards-ounces-and-pounds']),
    'pk-describe-position': (['pk-shapes-in-the-environment'], []),
    'pk-my-day-and-night': (['pk-combine-shapes-with-4-sides'], []),
    'pk-copy-and-continue-patterns': (['pk-use-3-d-shapes-for-tasks'], ['pk-copy-and-continue-simple-patterns']),
    'pk-describe-positions': (['pk-replicate-and-build-scenes-and-constructions'], ['pk-describe-position']),
    'g1-sort-3d-shapes': (['k-sort-2d-shapes'], ['k-sort-3-d-shapes']),
    'g1-compose-and-recompose-shapes': (['k-sort-2d-shapes'], ['k-compose-shapes-from-smaller-shapes']),
    'g1-count-faces-on-3d-shapes': (['k-patterns-with-2d-and-3d-shapes'], ['k-recognise-and-name-3d-shapes']),
    'g1-recognise-2d-and-3d-shapes': (['k-patterns-with-2d-and-3d-shapes'], ['k-recognise-and-name-2d-shapes']),
    'g1-count-edges-on-3d-shapes': (['k-patterns-with-2d-and-3d-shapes'], ['k-recognise-and-name-3d-shapes']),
    'g1-count-vertices-on-3d-shapes': (['k-patterns-with-2d-and-3d-shapes'], ['k-recognise-and-name-3d-shapes']),
    'g2-right-angles': (['g1-count-vertices-on-3d-shapes'], ['g1-describe-turns']),
    'g4-classify-angles': (['g3-quadrilaterals'], ['g2-right-angles']),
    'g4-lengths-and-angles-in-shapes': ([], ['g4-measure-angles-up-to-180', 'g4-angles-are-additive-find-an-unknown-angle-in-a-decomposed-angle']),
    'g5-classify-two-dimensional-figures-in-a-hierarchy': (['g5-draw-shapes-accurately'], []),
    'g1-draw-pictograms-1-1': (['g1-block-diagrams'], ['g1-make-tally-charts']),
    'g2-interpret-bar-charts': (['g2-draw-pictograms'], ['g1-block-diagrams']),
    'g3-comparison-sum-and-difference': (['g2-two-way-tables'], ['g2-interpret-bar-charts']),
    'g4-two-way-tables': (['g4-angles-are-additive-find-an-unknown-angle-in-a-decomposed-angle'], ['g4-read-and-interpret-tables']),
    'g4-read-and-interpret-timetables': ([], ['g3-convert-from-the-24-hour-clock']),
    'g5-line-graphs': (['g5-the-mean'], ['g5-the-first-quadrant']),
    'g4-angles-are-additive-find-an-unknown-angle-in-a-decomposed-angle': (['g4-read-and-interpret-timetables', 'g3-comparison-sum-and-difference'], ['g4-measure-angles-up-to-180']),
    'pk-talk-about-time': ([], ['pk-my-day-and-night']),
    'pk-explore-simple-patterns': (['pk-compare-size'], []),
    'g3-12-times-table-and-division-facts': (['g2-the-4-times-table'], ['g2-multiples-of-10', 'g2-multiples-of-2']),
    'g4-add-fractions-within-1': (['g3-fractions-on-a-number-line'], ['g3-equivalent-fraction-families']),
    'g4-subtract-fractions': (['g3-fractions-on-a-number-line'], ['g3-equivalent-fraction-families']),
    'g4-add-fractions-with-total-greater-than-1': (['g3-fractions-on-a-number-line'], ['g3-understand-improper-fractions']),
    'g4-add-to-a-mixed-number': (['g3-fractions-on-a-number-line'], ['g3-understand-improper-fractions']),
    'g4-add-two-mixed-numbers': (['g3-fractions-on-a-number-line'], ['g3-understand-improper-fractions']),
    'g4-subtract-from-a-mixed-number': (['g3-fractions-on-a-number-line'], ['g3-understand-improper-fractions']),
    'g4-subtract-two-mixed-numbers': (['g3-fractions-on-a-number-line'], ['g3-understand-improper-fractions']),
    'g1-bonds-to-100-tens': (['g1-missing-number-problems'], ['k-tens-to-100']),
    'g4-draw-lines-and-angles-accurately': (['g3-quadrilaterals'], ['g3-measure-to-the-half-and-quarter-inch']),
}
# Operations and Algebra (Tim, 4 Dec): its steps moved from the pilot strand into one block at the end of each grade, where
# several share a week with a supplement lesson; the "previous step in the unit" rule would then order them by WRM block
# (a supplement lesson has none, so it sorts first). These are the pilot strand's hand-checked links, kept as they were
# (the new block teaches the steps in this order). Applied after the D15 review: step -> its full requires list.
OPS_ALGEBRA_KEEP = {
    'g3-patterns-on-the-multiplication-table': ['g3-12-times-table-and-division-facts', 'g2-odd-and-even-numbers'],
    'g3-find-the-rule-in-an-input-output-table': ['g3-divide-a-number-by-1-and-itself', 'g2-reasoning-about-multiplication'],
    'g3-properties-of-multiplication-commutative-identity-and-distributive': ['g3-find-the-rule-in-an-input-output-table', 'g2-reasoning-about-multiplication'],
    'g3-two-step-word-problems-with-the-four-operations': ['g3-properties-of-multiplication-commutative-identity-and-distributive', 'g2-solve-two-step-word-problems-identifying-both-operations'],
    'g4-extend-growing-shape-patterns': ['g4-prime-numbers', 'g3-find-the-rule-in-an-input-output-table'],
    'g4-find-emergent-features-e-g-units-digit-cycle': ['g4-extend-growing-shape-patterns', 'g3-patterns-on-the-multiplication-table'],
    'g4-multi-step-word-problems-divide-and-interpret-the-remainder': ['g3-two-step-word-problems-with-the-four-operations', 'g4-divide-with-remainders'],
    'g5-solve-multi-step-problems': ['g5-primes-to-100', 'g4-solve-problems-with-multiplication-and-division'],
    'g5-write-and-interpret-numerical-expressions-words-to-expressions-expressions-to-words': ['g5-evaluate-expressions-with-parentheses-brackets-and-braces', 'g4-multiplicative-comparison-times-as-many'],
    'g5-2-step-function-machines': ['g5-1-step-function-machines', 'g4-follow-a-given-rule-to-extend-a-number-pattern'],
    'g5-form-ordered-pairs-from-corresponding-terms': ['g5-2-step-function-machines', 'g4-follow-a-given-rule-to-extend-a-number-pattern'],
}
# D15: steps whose unit sits in another strand on the Sheet but whose content belongs here (applied after the edges).
STRAND_D15 = {
    'g4-angles-are-additive-find-an-unknown-angle-in-a-decomposed-angle': 'Geometry',
    'pk-my-day-and-night': 'Measurement',
    'pk-explore-simple-patterns': 'Geometry',
    'pk-copy-and-continue-simple-patterns': 'Geometry',
    'pk-create-simple-patterns': 'Geometry',
}
# D15: steps to build that no Strand Map cell shows (the cell has published steps, but not this one).
EXTRA_TO_BUILD = [{'units': 'G4.G.1', 'strand': 'Geometry', 'grade': 'G4', 'step': 'Position and direction: describe position on a grid with coordinates (no G4 step does this; G5 The first quadrant needs it)'}]
# D15 (Tim, 29 Nov): steps the builder no longer finds as published (off-grade codes: percent 6.RP, common multiples 6.NS)
# stay in the FULL CHAIN only, never on the critical path. Kept from the previous prereq.json, at their old place.
FULL_CHAIN_KEEP = [
    'g4-common-factors', 'g4-common-multiples', 'g5-common-factors', 'g5-common-multiples',
    'g4-understand-percentages', 'g4-percentages-as-fractions', 'g4-percentages-as-decimals',
    'g4-equivalent-fractions-decimals-and-percentages', 'g5-understand-percentages', 'g5-fractions-to-percentages',
    'g5-equivalent-fractions-decimals-and-percentages', 'g5-order-fractions-decimals-and-percentages',
    'g5-percentage-of-an-amount-one-step', 'g5-percentage-of-an-amount-multi-step', 'g5-percentages-missing-values',
]


RENAMED = {'Multiplication, Division, Operations': 'Multiplication and Division'}   # strand 3, renamed 4 Dec


def keep_full_chain(out):
    """Put FULL_CHAIN_KEEP steps that the builder did not produce back in, from the previous prereq.json, after the
    step that came before them there."""
    p = os.path.join(S.HERE, 'prereq.json')
    if not os.path.exists(p): return out, []
    prev = S.jload(p)['steps']
    have = {e['step'] for e in out}
    kept = []
    for i, e in enumerate(prev):
        if e['step'] in FULL_CHAIN_KEEP and e['step'] not in have:
            after = next((prev[j]['step'] for j in range(i - 1, -1, -1) if prev[j]['step'] in have), None)
            k = next((n for n, x in enumerate(out) if x['step'] == after), -1)
            e['strand'] = RENAMED.get(e['strand'], e['strand'])
            out.insert(k + 1, e); have.add(e['step']); kept.append(e['step'])
    return out, kept


def words(t):
    out = set()
    for w in re.findall(r'[a-z0-9]+', S.norm(t)):
        w = SYN.get(w, w)
        if w.endswith('s') and len(w) > 4 and w not in ('less', 'plus', 'minus'): w = w[:-1]
        if w not in STOP: out.add(w)
    return out


def code_parts(c):
    m = re.match(r'^(K|\d)\.([A-Z]+)\.([A-D?])\.(\d+)', c)
    return m.groups() if m else None


def score(x, y, comes):
    """How well lower-grade step y fits as the direct prerequisite of x."""
    sx = {S.std_of(c) for c in x['ccss']}; sy = {S.std_of(c) for c in y['ccss']}
    s = min(4.0, 2.0 * len(sx & sy))
    s += 2.0 * bool(classes(x['title']) & classes(y['title']))
    px = [code_parts(c) for c in sx if code_parts(c)]; py = [code_parts(c) for c in sy if code_parts(c)]
    s += 1.0 * any(a[1] == b[1] for a in px for b in py)                                    # same domain
    s += 1.5 * any(a[1] == b[1] and a[2] == b[2] and a[3] == b[3] for a in px for b in py)  # same cluster and number
    wx, wy = words(x['title']), words(y['title'])
    s += 4.0 * len(wx & wy) / max(1, len(wx | wy))                                        # title words (Jaccard)
    s += 1.0 * (y['unit'] in comes)
    return s


def main():
    steps = CC.analyse()[3]
    for r in steps.values():
        if not r['strand']: r['strand'] = CC.proposed_strand(r, CC.ccss()[1]) or r.get('proposed_strand')
    # fill missing proposed strands the same way coverage_check does (block siblings)
    for r in steps.values():
        if not r['strand'] and r['block']:
            v = Counter(x['strand'] for x in steps.values() if x['block'] == r['block'] and x['grade'] == r['grade'] and x['strand'])
            r['strand'] = v.most_common(1)[0][0] if v else None
    U = {u['unit']: u for u in S.units()['units']}
    cells = {(c['strand'], c['grade']): c for c in S.jload(os.path.join(S.HERE, 'strand_map.json'))['cells']}
    UM = {x['id']: x for x in S.unit_map()['units']}
    comes = defaultdict(set)
    for x in UM.values():
        for y in x.get('comes_from') or []: comes[x.get('test_with') or x['id']].add(y)
    order = {}
    for r in steps.values():
        order[r['slug']] = (min(r['weeks']) if r['weeks'] else 99, r['block'] or ('', '', 0), r['wstep'] or 0, r['slug'])
    # pools: published steps of the Strand Map units for (strand, grade); no-unit steps are not chain targets
    pool = {}
    for (sn, g), c in cells.items():
        pool[(sn, g)] = sorted([r for r in steps.values() if r['unit'] in c['units']], key=lambda r: order[r['slug']])
    req = defaultdict(list)     # slug -> [(prereq slug, kind, note)]
    # 1. WRM order inside a unit (no-unit steps: inside their WRM block)
    groups = defaultdict(list)
    for r in steps.values():
        groups[r['unit'] or ('block', r['grade'], r['block'])].append(r)
    for k, rs in groups.items():
        rs.sort(key=lambda r: order[r['slug']])
        for a, b in zip(rs, rs[1:]):
            req[b['slug']].append((a['slug'], 'wrm-order', f'previous step in {k if isinstance(k, str) else "its WRM block"}'))
    # 2. cross-grade
    inferred = []
    for r in steps.values():
        gi = S.GN[r['grade']]
        if gi == 0 or not r['strand']: continue
        P = []
        for below in reversed(S.GRADES[:gi]):       # the grade below; skip down past a cell with no published step
            P = pool.get((r['strand'], below)) or []
            if P: break
        if r['slug'] in HAND:
            for t in HAND[r['slug']]:
                req[r['slug']].append((t, 'cross-grade', 'hand-checked'))
                inferred.append((r, steps[t], None, 'hand-checked' + ('; other strand' if steps[t]['strand'] != r['strand'] else '')))
            continue
        if not P: continue
        cf = comes.get(r['unit'], set())
        best = max(P, key=lambda y: (score(r, y, cf), order[y['slug']]))
        sc, flag = score(r, best, cf), ''
        if sc < 2:      # weak match in the strand's own units: try every step of that grade, 1.5 penalty for leaving the strand
            allg = [y for y in steps.values() if y['grade'] == best['grade'] and y['unit'] and y['strand'] != r['strand']]
            alt = max(allg, key=lambda y: (score(r, y, cf), order[y['slug']]), default=None)
            if alt and score(r, alt, cf) - 1.5 > sc: best, sc, flag = alt, score(r, alt, cf) - 1.5, 'other strand'
        req[r['slug']].append((best['slug'], 'cross-grade', f'score {sc:.1f}'))
        inferred.append((r, best, sc, ('weak match' if sc < 2 else flag)))
    # D15 review: drop and add links, then move misfiled steps to their content strand
    d15_miss = []
    for s, (dr, ad) in REVIEW_D15.items():
        if s not in steps: d15_miss.append(s); continue
        have = [p for p, _, _ in req.get(s, [])]
        d15_miss += [f'{s} does not require {p}' for p in dr if p not in have]
        req[s] = [e for e in req.get(s, []) if e[0] not in dr] + [(a, 'review-d15', 'D15 review') for a in ad if a not in have]
    for s, sn in STRAND_D15.items():
        if s in steps: steps[s]['strand'] = sn
    for s, rq in OPS_ALGEBRA_KEEP.items():
        if s not in steps: d15_miss.append(s); continue
        req[s] = [(a, 'ops-algebra', 'pilot link kept (4 Dec)') for a in rq if a in steps]
    # graph checks
    G = {s: [p for p, _, _ in req.get(s, [])] for s in steps}
    bad = [p for s in G for p in G[s] if p not in steps]
    state, cyc = {}, []
    def dfs(u, path):
        state[u] = 1
        for v in G.get(u, []):
            if state.get(v) == 1: cyc.append(path + [v])
            elif not state.get(v): dfs(v, path + [v])
        state[u] = 2
    sys.setrecursionlimit(10000)
    for s in G:
        if not state.get(s): dfs(s, [s])
    # chains
    out, to_build, fail, bridges = [], {}, [], []
    badhand = [k for k, v in HAND.items() if k not in steps or any(t not in steps for t in v)]
    for r in sorted(steps.values(), key=lambda r: (S.GN[r['grade']], r['strand'] or '', order[r['slug']])):
        def bfs(src, d0, dist):
            q = deque([src]); dist.setdefault(src, d0)
            while q:
                u = q.popleft()
                for v in G.get(u, []):
                    if v not in dist: dist[v] = dist[u] + 1; q.append(v)
        dist = {}; bfs(r['slug'], 0, dist)
        chain = []
        for g in reversed(S.GRADES[:S.GN[r['grade']]]):
            pu = set(cells.get((r['strand'], g), {}).get('units', []))
            reach = [s for s in dist if steps[s]['grade'] == g]
            inpool = [s for s in reach if steps[s]['unit'] in pu]
            pick = min(inpool or reach, key=lambda s: (dist[s], order[s]), default=None)
            if not pool.get((r['strand'], g)): pick = None      # the cell has no published step: to build, never another strand
            if pick: chain.append({'grade': g, 'step': pick})
            elif pool.get((r['strand'], g)) and r['grade'] != g:
                # the edges left the strand and skip this grade: bridge to the best step of the strand's units here
                pick = max(pool[(r['strand'], g)], key=lambda y: (score(r, y, set()), order[y['slug']]))['slug']
                chain.append({'grade': g, 'step': pick, 'bridge': True}); bridges.append((r['slug'], g, pick))
                bfs(pick, max(dist.values()) + 1, dist)
            else:
                tb = ', '.join(sorted(pu)); to_build.setdefault(tb, (r['strand'], g)); chain.append({'grade': g, 'step': None, 'to_build': tb})
        if r['grade'] != 'PK' and (not chain or chain[-1]['grade'] != 'PK' or any(c['step'] is None and 'to_build' not in c for c in chain)):
            fail.append(r['slug'])
        out.append({'step': r['slug'], 'title': r['title'], 'unit': r['unit'], 'strand': r['strand'], 'grade': r['grade'],
                    'ccss': r['ccss'], 'requires': [p for p, _, _ in req.get(r['slug'], [])],
                    'requires_kind': {p: k for p, k, _ in req.get(r['slug'], [])}, 'chain': chain})
    out, kept = keep_full_chain(out)
    json.dump({'about': 'Prerequisite chains, one entry per published small step (HANDOFF_STREAMS section 3). Built by build_prereq.py: '
                        'do not hand-edit chain. requires = direct prerequisites; requires_kind says where each edge came from. '
                        'A step with unit null is on no pacing (see coverage.md Leftovers); its strand is the proposed one.',
               'count': len(out), 'to_build': [{'units': k, 'strand': v[0], 'grade': v[1]} for k, v in sorted(to_build.items())] + EXTRA_TO_BUILD,
               'steps': out}, open(os.path.join(S.HERE, 'prereq.json'), 'w'), indent=1, ensure_ascii=False)
    review(out, steps, inferred, to_build, cells, pool, bridges)
    print(f'prereq.json: {len(out)} steps; edges {sum(len(e["requires"]) for e in out)} '
          f'({sum(1 for e in out for k in e["requires_kind"].values() if k == "cross-grade")} cross-grade); '
          f'cycles {len(cyc)}; missing targets {len(bad)}; bad HAND entries {len(badhand)}; chains failing {len(fail)}; '
          f'bridges {len(bridges)}; to build {len(to_build)}')
    if kept: print(f'  kept in the full chain only (FULL_CHAIN_KEEP): {len(kept)} steps')
    for m in d15_miss: print('  D15 review entry not applied (step not published or link not there):', m)
    for b in badhand: print('  HAND entry not a published step:', b)
    for f in fail[:20]: print('  chain fails:', f)
    for c in cyc[:5]: print('  cycle:', ' -> '.join(c))
    return 1 if (cyc or bad or fail or badhand) else 0


def review(out, steps, inferred, to_build, cells, pool, bridges):
    o = ['# Prerequisite edges for review', '',
         'Built by `build_prereq.py`. Every edge below was inferred (chosen by the script or by hand), not read from a source. '
         'The only edges read from a source are the "previous step in the same unit" edges (WRM order on the pacing calendar); '
         'they are not listed. Please mark any edge you want changed; the fix goes into `HAND` in `build_prereq.py`.', '',
         'Score: shared CCSS codes (2 each, up to 4), same topic class such as money, time or angles (2), same domain (1), '
         'same cluster and standard number (1.5), title words (Jaccard, up to 4), '
         'the lower unit is in the unit\'s `comes_from` in unit_map.json (1). Under 2 is a weak match.', '',
         f'Pilot strand Multiplication and Division (with Operations and Algebra, split from it on 4 Dec): hand-checked (see the notes at the top of its section). Other strands: '
         'drafted by script and spot-checked (about 10 chains each).', '']
    o += ['## To build', '', 'Strand Map cells with no published step yet. Chains show these as `to_build`:', '']
    o += [f'- {v[0]} {v[1]}: {k}' for k, v in sorted(to_build.items(), key=lambda kv: (kv[1][0], S.GN[kv[1][1]]))] or ['- none']
    o.append('')
    o += [f'- {e["strand"]} {e["grade"]}: {e["step"]} (hand entry, EXTRA_TO_BUILD)' for e in EXTRA_TO_BUILD]
    o.append('')
    o += ['## D15 review', '', f'{len(REVIEW_D15)} steps have links set by the D15 review (`REVIEW_D15`; reasons in '
          '`handoff/PREREQ_REVIEW_D15.md`). The tables below list the inferred cross-grade edges before that review; links it dropped '
          f'are not in prereq.json. Moved to their content strand (`STRAND_D15`): {", ".join(sorted(STRAND_D15))}.', '']
    o += ['## Chain bridges', '', 'A chain whose edges leave the strand and skip a grade takes the best step of the strand\'s units in that grade '
          '(marked `"bridge": true` in prereq.json). Also inferred:', '']
    o += [f'- {a} ({steps[a]["strand"]}): {g} {b}' for a, g, b in bridges] or ['- none']
    o.append('')
    by = defaultdict(list)
    for r, y, sc, flag in inferred: by[r['strand']].append((r, y, sc, flag))
    for sn in CC.STRAND_ORDER:
        rows = sorted(by.get(sn, []), key=lambda t: (S.GN[t[0]['grade']], t[0]['unit'] or 'zz', t[0]['slug']))
        o += [f'## {sn} ({len(rows)} edges, {sum(1 for t in rows if t[3] == "weak match")} weak)', '']
        if sn in NOTES: o += NOTES[sn] + ['']
        es = [e for e in out if e['strand'] == sn]
        o += [f"Steps {len(es)}; chain length (grades below) average {sum(len(e['chain']) for e in es) / max(1, len(es)):.1f}; "
              f"chains with a to-build rung {sum(1 for e in es if any('to_build' in c for c in e['chain']))}.", '']
        o += ['| Grade | Step | Requires (grade below) | Score | Flag |', '|---|---|---|---|---|']
        o += [f"| {r['grade']} | {r['slug']} | {y['slug']} | {'' if sc is None else f'{sc:.1f}'} | {flag} |" for r, y, sc, flag in rows]
        o.append('')
    open(os.path.join(S.HERE, 'prereq_review.md'), 'w', encoding='utf-8').write('\n'.join(o).replace('—', ',') + '\n')


NOTES = {
    'Operations and Algebra': [
        'Split from the pilot strand (Tim, 4 Dec): its cross-grade edges are the pilot\'s hand-checked edges. No K or Grade 1 '
        'unit: G2 word problems chain to G1 Solve one-step word problems (Addition and Subtraction), and PK patterns end the chain.',
    ],
    'Multiplication and Division': [
        'Hand check (pilot strand, every cross-grade edge read and set in `HAND`):',
        '- The rungs below G2 are thin. G1 has one step on its Strand Map unit (G1.OA.2: Doubling and halving) and K has two '
        '(K.OA.3: Count in 10s, Make doubles). The G1 equal-groups, sharing and grouping lessons exist but are enrichment, so they '
        'are not chain steps. G2 counting-in-steps edges go to G1 Count in 2s, 5s and 10s and Count in 3s (Counting and Place Value).',
        '- G3 has no written multiplication step (2-digit x 1-digit); CCSS starts it at 4.NBT.B.5, so the G4 multiplication steps '
        'go back to G3 properties of multiplication (distributive) and Multiply by 10.',
        '- G5 Add and subtract integers sits in Four Operations (G5.NBT.2) but is addition and subtraction; its edges go to the G4 '
        'addition and subtraction steps, and its chain follows the Addition and Subtraction strand.',
        '- G5.NBT.2 pilot chains (Four Operations) were read in full; each reaches PK through division (sharing, grouping) or '
        'multiplication (doubles).',
    ],
    'Measurement': [
        'Spot check (10 chains): length and perimeter chains are good. Weak where the grade below has no lesson of that kind: '
        'G3 has no mass or capacity lessons (Sheet unit G2.MD.2 Mass and Capacity has no published step either), so G4 capacity and '
        'conversion edges fall back to G3 money conversions. Some lessons carry next-grade codes (G3 money steps carry 4.MD.A.2), '
        'which pulls G4 steps toward them.',
    ],
    'Fractions, Decimals and Percentages': [
        'Spot check (10 chains): fraction chains are good from G5 to G1. K has no published fraction step (K.G.2 Fractions: to '
        'build), so G1 fraction steps go straight to PK sharing (PK.CC.8, borrowed cell). The G3 and G4 decimals lessons that '
        'are on no pacing (coverage.md Leftovers) have weak edges: G3 has no decimals unit.',
    ],
    'Statistics and Data': [
        'Spot check (10 chains): good. Note: "Angles are additive" (4.MD.C.7) sits in the site\'s G4 Statistics unit (G4.MD.2); '
        'it looks misfiled and probably belongs in G4 Shape (Geometry).',
    ],
    'Geometry': [
        'Spot check (10 chains): shape chains are good. G4 and G5 angle steps go back to G3 Quadrilaterals, because G3 has no '
        'angle lesson on its Strand Map unit.',
    ],
    'Counting and Place Value': ['Spot check (10 chains): good. Number line and rounding chains run G5 to PK.'],
    'Addition and Subtraction': ['Spot check (10 chains): good. Written methods chain G4 to G1 by digits; problem-solving steps '
                                 'chain through Inverse operations and Mixed addition and subtraction.'],
}

if __name__ == '__main__':
    sys.exit(main())
