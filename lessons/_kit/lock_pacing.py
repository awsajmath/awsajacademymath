"""L8 pacing lock (Tim's answers in handoff L8 QUESTIONS.md, 11-13 Dec): apply every pacing change already decided to
the K-5 grade-level calendar, on all three pacings. PK is not touched. Safe to run again (a second run changes nothing).

    python3 lessons/_kit/lock_pacing.py            # patches index.html and handoff/scripts/pacing.json (+ schedule.json)
    python3 lessons/_kit/lock_pacing.py --dry      # prints the change list per grade, writes nothing
    python3 lessons/_kit/lock_pacing.py --dry --json out.json [--base REV]
                                                   # also writes the before/after grids and one row per change;
                                                   # --base REV reads the "before" from git (e.g. HEAD) instead of the file
    then:  node home/build_sequence.js             # rebuilds home/sequence.json

What it applies (decision ids as in QUESTIONS.md; the tables below are the whole plan, edit them to change it):
  D3   REMOVE   a block's sequence holds grade-level lessons only: a lesson with no CCSS code of its pacing grade leaves
                that grade's calendar (all pacings, review copies too). Its folder, pathway rungs and pills stay.
  P2   G2 x     the Grade 2 lessons that teach with the x sign leave Grade 2 (x starts in Grade 3). Three days get a
                x-free lesson (REPLACE); the others become support blocks.
  P7   G2 graphs  scaled picture graphs (keys 2, 5, 10) leave Grade 2 (they are already on Grade 3); Grade 2 gets the key-of-1
                lessons in the same slots.
  Q18  ADD      the 24 off-calendar key lessons, each in its CCSS grade and domain block.
  P1/P6/Q25  ADD  the pill-only RELABEL lessons: 5 division facts (G3 OA), liquid volume problems (G3 MD), 3 Grade 5 days.
  Q24  ESSENTIAL  the 57 key lessons that were on Standard but not on Essential (less those D3/P2 took off the calendar).
  P3   ENRICH   the Grade 6 topics join the Grade 5 "Enrichment (beyond CCSS)" list; 1 lesson joins Grade 4's.
Kept as they are: the 4 build-3 lessons (patch_site_build3.py) and the 2 area model division lessons
(patch_site_area_div.py).

How a day is found (week capacity = the week's school days; a week holds lessons + support blocks):
  a lesson that leaves frees its day: the day becomes a support block (unless the week was over capacity already);
  a lesson that joins takes, in this order: a free day in its week, a review copy (rv) in its week, a support block in
  its week; if the week has none, the week's last lesson moves to the next week and the same is tried there. A domain
  exam or the MAP window never moves; a week that cannot pass a lesson on is listed as OVER (see --dry).
Order: Standard follows the anchors in ADD (CCSS learning order). Priority and Essential follow the Standard order: a
lesson goes right after the nearest earlier Standard lesson of its block that the pacing also has.
Other copies: the CCSS map lists each added lesson under its standard; the Units tab notes each removed own-grade
lesson; the Enrichment lists get the P3 lessons; handoff/scripts/pacing.json gets the same calendar edits and
schedule.json is rebuilt.
"""
import base64, copy, gzip, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SITE = os.path.join(ROOT, 'index.html')
PJ = os.path.join(HERE, 'handoff', 'scripts', 'pacing.json')
INDEX = os.path.join(ROOT, 'lessons', 'index.json')
sys.path.insert(0, HERE)
from us_titles import cl_norm, us_title, us_sp   # noqa: E402

TRACKS = ('standard', 'priority', 'essential')
GRADES = ('K', 'G1', 'G2', 'G3', 'G4', 'G5')
GNAME = {'K': 'Kindergarten', 'G1': 'Grade 1', 'G2': 'Grade 2', 'G3': 'Grade 3', 'G4': 'Grade 4', 'G5': 'Grade 5'}
MARK = 'L8 lock'

# ---------------------------------------------------------------------------------------------------------- the plan
# REMOVE: (pacing grade, title on the calendar, folder grade if the step is a copy from another grade, id, reason)
REMOVE = [
    # Grade 1: Kindergarten standards in the Geometry and Measurement blocks
    ('G1', 'Make patterns with 2D and 3D shapes', None, 'D3', 'Kindergarten content (K.G.A.2); no Grade 1 standard'),
    ('G1', 'Language of position', None, 'D3', 'Kindergarten content (K.G.A.1); no Grade 1 standard'),
    ('G1', 'Describe movement', None, 'D3', 'Kindergarten content (K.G.A.1); no Grade 1 standard'),
    ('G1', 'Describe turns', None, 'D3', 'Kindergarten content (K.G.A.1); no Grade 1 standard'),
    ('G1', 'Describe movement and turns', None, 'D3', 'Kindergarten content (K.G.A.1); no Grade 1 standard'),
    ('G1', 'Compare mass', None, 'D3', 'Kindergarten content (K.MD.A.2); no Grade 1 standard'),
    ('G1', 'Compare volume and capacity', None, 'D3', 'Kindergarten content (K.MD.A.2); no Grade 1 standard'),
    # Grade 2
    ('G2', 'Equal and unequal parts', 'G1', 'D3', 'Grade 1 lesson and standard (1.G.A.3)'),
    ('G2', 'Multiply by 3', None, 'P2', 'teaches with the x sign; times-table facts are Grade 3 (3.OA.C.7)'),
    ('G2', 'The 3 times-table', None, 'P2', 'teaches with the x and ÷ signs; times-table facts are Grade 3 (3.OA.C.7)'),
    ('G2', 'Multiply by 4', None, 'P2', 'teaches with the x sign; times-table facts are Grade 3 (3.OA.C.7)'),
    ('G2', 'The 4 times-table', None, 'P2', 'teaches with the x and ÷ signs; times-table facts are Grade 3 (3.OA.C.7)'),
    ('G2', 'Doubling and halving', 'G1', 'P2', 'teaches x 2 and ÷ 2 (3.OA.A.1, 3.OA.A.2)'),
    ('G2', 'Reasoning about multiplication', None, 'P2', 'teaches with the x and ÷ signs (3.OA.B.5)'),
    ('G2', 'Multiples of 10', None, 'P2', 'teaches with the x sign; multiplying by multiples of 10 is Grade 3 (3.NBT.A.3)'),
    ('G2', 'Count squares', 'G3', 'P2', 'Grade 3 lesson that writes rows as x (3.MD.C.6); 2.G.A.2 is taught by Partition a rectangle into rows and columns of squares'),
    # Grade 3: Grade 2 place value, Grade 2 review copies, money (Grade 2 and Grade 4 standards)
    ('G3', 'Represent numbers to 1,000', None, 'D3', 'Grade 2 content (2.NBT.A.1, 2.NBT.A.3)'),
    ('G3', 'Break apart numbers to 1,000', None, 'D3', 'Grade 2 content (2.NBT.A.1, 2.NBT.A.3)'),
    ('G3', 'Number line to 1,000', None, 'D3', 'Grade 2 content (2.MD.B.6, 2.NBT.A.1)'),
    ('G3', 'Add two numbers (across a 100)', 'G2', 'D3', 'Grade 2 review lesson (2.NBT.B.7)'),
    ('G3', 'Subtract two numbers (across a 100)', 'G2', 'D3', 'Grade 2 review lesson (2.NBT.B.7)'),
    ('G3', 'Add 2-digit and 3-digit numbers', 'G2', 'D3', 'Grade 2 review lesson (2.NBT.B.7)'),
    ('G3', 'Subtract a 2-digit number from a 3-digit number', 'G2', 'D3', 'Grade 2 review lesson (2.NBT.B.7)'),
    ('G3', 'Add two numbers (across a 10)', 'G2', 'D3', 'Grade 2 review lesson (2.NBT.B.7)'),
    ('G3', 'Subtract two numbers (across a 10)', 'G2', 'D3', 'Grade 2 review lesson (2.NBT.B.7)'),
    ('G3', 'Add 10s across a 100', 'G2', 'D3', 'Grade 2 review lesson (2.NBT.B.7)'),
    ('G3', 'Subtract 10s across a 100', 'G2', 'D3', 'Grade 2 review lesson (2.NBT.B.7)'),
    ('G3', 'Compare amounts of money', None, 'D3', 'Grade 2 content (2.MD.C.8); no Grade 3 money standard'),
    ('G3', 'Riyals, tens, ones and dirhams', None, 'D3', 'Grade 2 content (2.MD.C.8); no Grade 3 money standard'),
    ('G3', 'Convert between riyals and dirhams', None, 'D3', 'Grade 2 and Grade 4 codes (2.MD.C.8, 4.MD.A.1); none for Grade 3'),
    ('G3', 'Solve problems with money (riyals and dirhams)', None, 'D3', 'Grade 2 and Grade 4 codes (2.MD.C.8, 4.MD.A.2); none for Grade 3'),
    # Grade 4
    ('G4', 'Triangles', 'G3', 'D3', 'Grade 3 lesson and standard (3.G.A.1)'),
    ('G4', '3D shapes', None, 'D3', 'Grade 1 content (1.G.A.1); no Grade 4 standard'),
    ('G4', 'Perimeter of rectilinear shapes', None, 'D3', 'Grade 3 content (3.MD.D.8)'),
    ('G4', 'Perimeter of polygons', None, 'D3', 'Grade 3 content (3.MD.D.8)'),
    ('G4', 'Estimate capacity', None, 'D3', 'Grade 3 content (3.MD.A.2)'),
    # Grade 5
    ('G5', 'Add and subtract integers', None, 'D3', 'Grade 4 content (4.NBT.B.4)'),
    ('G5', 'Factors', 'G4', 'D3', 'Grade 4 lesson and standard (4.OA.B.4)'),
    ('G5', 'Rules of divisibility', None, 'D3', 'Grade 4 content (4.OA.B.4)'),
    ('G5', 'Primes to 100', None, 'D3', 'Grade 4 content (4.OA.B.4)'),
    ('G5', 'Equivalent fractions and simplifying', None, 'D3', 'Grade 4 content (4.NF.A.1)'),
    ('G5', 'Equivalent fractions on a number line', None, 'D3', 'Grade 4 content (4.NF.A.1)'),
    ('G5', 'Compare and order (denominator)', None, 'D3', 'Grade 4 content (4.NF.A.2)'),
    ('G5', 'Compare and order (numerator)', None, 'D3', 'Grade 4 content (4.NF.A.2)'),
    ('G5', 'Shapes - same area', None, 'D3', 'Grade 3 content (3.MD.D.8)'),
    ('G5', 'Area and perimeter', None, 'D3', 'Grade 3 and Grade 4 content (3.MD.D.8, 4.MD.A.3)'),
    ('G5', 'Area of a triangle (counting squares)', None, 'D3', 'Grade 3 content (3.MD.C.6)'),
    ('G5', 'Dual bar charts', None, 'D3', 'Grade 3 content (3.MD.B.3)'),
    ('G5', 'Measure and classify angles', None, 'D3', 'Grade 4 content (4.MD.C.5, 4.MD.C.6)'),
    ('G5', 'Calculate angles', None, 'D3', 'Grade 4 content (4.MD.C.7)'),
    ('G5', 'Draw shapes accurately', None, 'D3', 'Grade 4 content (4.G.A.1, 4.MD.C.6)'),
    ('G5', 'Solve multi-step problems', None, 'D3', 'Grade 4 content (4.OA.A.3)'),
]

# REPLACE in the same slot: (pacing grade, old title, old folder grade, new lesson slug, CCSS of the new lesson, id, reason)
REPLACE = [
    ('G2', 'Use arrays', None, 'g1-make-equal-groups', ['2.OA.C.4'], 'P2',
     'Use arrays writes x facts; its day goes to Make equal groups (equal groups, no x sign)'),
    ('G2', 'Multiples of 2', None, 'g1-add-equal-groups', ['2.OA.C.4'], 'P2',
     'Multiples of 2 writes n x 2; its day goes to Add equal groups (repeated addition, no x sign)'),
    ('G2', 'Multiples of 5 and 10', None, 'k-make-arrays', ['2.OA.C.4'], 'P2',
     'Multiples of 5 and 10 writes x facts; its day goes to Make arrays (rows and columns, no x sign)'),
    ('G2', 'Interpret picture graphs', None, 'g1-interpret-pictograms-1-1', ['2.MD.D.10'], 'P7',
     'keys of 2, 5 and 10 are Grade 3 (3.MD.B.3, already on Grade 3 W25); Grade 2 keeps 1 picture = 1'),
    ('G2', 'Draw picture graphs', None, 'g1-draw-pictograms-1-1', ['2.MD.D.10'], 'P7',
     'keys of 2, 5 and 10 are Grade 3 (3.MD.B.3, already on Grade 3 W25); Grade 2 keeps 1 picture = 1'),
]

# ADD: (pacing grade, lesson slug, CCSS at that grade, 'after' | 'before', anchor, pacings, id, reason)
# anchor: a slug from this table, or (title on the calendar, folder grade or None). Applied in this order.
# pacings: 'spe' = Standard, Priority and Essential (key lessons), 'sp' = Standard and Priority (support lessons)
ADD = [
    ('G2', 'g1-subtract-two-2-digit-numbers-across-a-10', ['2.NBT.B.5'], 'before', ('Subtract two numbers (across a 10)', None), 'spe', 'Q18',
     '2-digit minus 2-digit with an exchange; Grade 2 went straight to 3-digit'),
    # Grade 3, Operations and Algebraic Thinking
    ('G3', 'g1-introduce-the-multiplication-symbol', ['3.OA.A.1'], 'after', ('Multiplication - equal groups', 'G2'), 'spe', 'Q18',
     'first lesson that teaches x as "groups of" (Q19: the x sign starts in Grade 3)'),
    ('G3', 'g1-make-equal-groups-grouping', ['3.OA.A.2'], 'after', 'g1-introduce-the-multiplication-symbol', 'spe', 'Q18', 'division as making groups, with ÷'),
    ('G3', 'g1-make-equal-groups-sharing', ['3.OA.A.2'], 'after', 'g1-make-equal-groups-grouping', 'spe', 'Q18', 'division as sharing, with ÷'),
    ('G3', 'g2-link-multiplication-and-division', ['3.OA.B.6'], 'after', ('Sharing and grouping', 'G2'), 'spe', 'Q18', 'one array gives 2 x facts and 2 ÷ facts'),
    ('G3', 'g1-divide-by-5', ['3.OA.C.7'], 'after', ('The 5 and 10 times-tables', 'G1'), 'sp', 'P1', 'division facts for 5'),
    ('G3', 'g1-divide-by-10', ['3.OA.C.7'], 'after', 'g1-divide-by-5', 'sp', 'P1', 'division facts for 10'),
    ('G3', 'g2-divide-by-4', ['3.OA.C.7'], 'after', ('The 2, 4 and 8 times-tables', 'G2'), 'sp', 'P1', 'division facts for 4'),
    ('G3', 'g2-divide-by-8', ['3.OA.C.7'], 'after', 'g2-divide-by-4', 'sp', 'P1', 'division facts for 8'),
    ('G3', 'g2-divide-by-3', ['3.OA.C.7'], 'after', ('Multiples of 3', None), 'sp', 'P1', 'division facts for 3'),
    ('G3', 'g2-the-4-times-table', ['3.OA.C.7'], 'after', ('The 2, 4 and 8 times-tables', 'G2'), 'spe', 'C5', 'a full day on the 4s (Tim 13 Dec, choice 5 B)'),
    ('G3', 'g2-the-3-times-table', ['3.OA.C.7'], 'after', ('Multiples of 3', None), 'spe', 'C5', 'a full day on the 3s (Tim 13 Dec, choice 5 B)'),
    # Grade 3, Fractions
    ('G3', 'g2-understand-the-denominators-of-unit-fractions', ['3.NF.A.1'], 'before', ('Understand the numerators of non-unit fractions', 'G2'), 'spe', 'Q18',
     'the unit fraction 1/b and what the denominator counts'),
    ('G3', 'g2-compare-and-order-unit-fractions', ['3.NF.A.3.D'], 'before', ('Compare and order non-unit fractions', 'G2'), 'spe', 'Q18', 'compare unit fractions'),
    ('G3', 'g2-equivalent-fractions-as-bar-models', ['3.NF.A.3.B'], 'before', ('Equivalent fractions on a number line', None), 'spe', 'Q18', 'equivalent fractions on bars'),
    # Grade 3, Measurement and Data
    ('G3', 'g2-what-is-perimeter', ['3.MD.D.8'], 'before', ('Perimeter on a grid', None), 'spe', 'Q18', 'what perimeter is, before perimeter on a grid'),
    ('G3', 'g2-use-scales', ['3.MD.A.2'], 'before', ('Measure and estimate mass and liquid volume (g, kg, ml, l)', None), 'spe', 'Q18', 'what 1 interval is worth'),
    ('G3', 'g2-measure-mass-in-kilograms-and-grams', ['3.MD.A.2'], 'after', 'g2-use-scales', 'spe', 'Q18', 'read a mass in kg and g'),
    ('G3', 'g2-measure-capacity-and-volume-in-litres-and-millilitres', ['3.MD.A.2'], 'after', 'g2-measure-mass-in-kilograms-and-grams', 'spe', 'Q18', 'read a pitcher in L and mL'),
    ('G3', 'g1-four-operations-with-volume-and-capacity', ['3.MD.A.2'], 'after', ('Add and subtract mass', 'G2'), 'sp', 'Q25',
     'one-step problems with liquid volume (pill-only RELABEL)'),
    ('G3', 'g2-tell-the-time-to-the-minute', ['3.MD.A.1'], 'after', ('Hours, minutes and seconds', None), 'spe', 'Q18', 'time to the minute'),
    ('G3', 'g2-hours-and-minutes-use-start-and-end-times', ['3.MD.A.1'], 'after', ('Convert between analogue and digital times', None), 'spe', 'Q18', 'elapsed time'),
    # Grade 4
    ('G4', 'g3-thousands', ['4.NBT.A.1'], 'before', ('Numbers to 10,000', None), 'spe', 'Q18', '10 hundreds make 1 thousand'),
    ('G4', 'g3-multiply-a-2-digit-number-by-a-1-digit-number', ['4.NBT.B.5'], 'before', ('Multiply up to a 4-digit number by a 1-digit number', None), 'spe', 'Q18',
     '2-digit x 1-digit with partial products'),
    ('G4', 'g3-multiply-a-3-digit-number-by-a-1-digit-number', ['4.NBT.B.5'], 'after', 'g3-multiply-a-2-digit-number-by-a-1-digit-number', 'spe', 'Q18', '3-digit x 1-digit, column method'),
    ('G4', 'g3-divide-a-3-digit-number-by-a-1-digit-number', ['4.NBT.B.6'], 'before', ('Divide with an area model', None), 'spe', 'Q18', 'division by breaking apart'),
    ('G4', 'g2-divide-a-2-digit-number-by-a-1-digit-number-with-remainders', ['4.NBT.B.6', '4.OA.A.3'], 'before', ('Divide with remainders', None), 'spe', 'Q18',
     'what a remainder is, with small numbers'),
    ('G4', 'g3-subtract-two-fractions', ['4.NF.B.3.A'], 'after', ('Add two or more fractions', 'G3'), 'spe', 'Q18', 'subtract fractions with the same denominator'),
    ('G4', 'g3-lines-of-symmetry', ['4.G.A.3'], 'before', ('Lines of symmetry', None), 'spe', 'Q18', 'day 1 of symmetry: test a fold line'),
    # Grade 5
    ('G5', 'g4-multiply-a-3-digit-number-by-a-2-digit-number', ['5.NBT.B.5'], 'before', ('Multiply up to a 4-digit number by a 2-digit number', None), 'sp', 'P6',
     '3-digit x 2-digit before 4-digit'),
    ('G5', 'g4-add-decimals-with-the-same-number-of-decimal-places', ['5.NBT.B.7'], 'before', ('Add and subtract decimals', None), 'spe', 'Q18', 'column addition of decimals'),
    ('G5', 'g4-subtract-decimals-with-the-same-number-of-decimal-places', ['5.NBT.B.7'], 'after', 'g4-add-decimals-with-the-same-number-of-decimal-places', 'spe', 'Q18',
     'column subtraction of decimals'),
    ('G5', 'g4-read-and-plot-coordinates', ['5.G.A.1'], 'before', ('The first quadrant', None), 'spe', 'Q18', 'day 1 of coordinates'),
    ('G5', 'g4-problem-solving-with-coordinates', ['5.G.A.2'], 'after', ('The first quadrant', None), 'sp', 'P6', 'problems with coordinates'),
    ('G5', 'g4-draw-line-graphs', ['5.G.A.2'], 'after', ('Line graphs', None), 'sp', 'P6', 'a full day drawing line graphs'),
]

# ESSENTIAL (Q24): the 57 key lessons on Standard but not on Essential (site inventory of 11 Dec), as (pacing grade, slug).
# One taken off the calendar above is skipped. A lesson that Priority also lacks joins Priority too (Essential stays
# inside Priority).
ESSENTIAL = [
    ('K', 'k-recognise-numbers-as-words'), ('K', 'k-addition-problems'), ('K', 'k-find-a-part'), ('K', 'k-fact-families-the-eight-facts'),
    ('K', 'k-make-doubles'), ('K', 'k-sort-objects'), ('K', 'k-measure-mass'), ('K', 'k-measure-capacity'), ('K', 'k-describe-turns'),
    ('K', 'k-sort-2d-shapes'), ('K', 'k-patterns-with-2d-and-3d-shapes'), ('K', 'k-before-and-after'),
    ('G1', 'g1-related-facts'), ('G1', 'g1-add-and-subtract-1s'), ('G1', 'g1-compare-number-sentences'), ('G1', 'g1-write-numbers-to-100-in-words'),
    ('G1', 'g1-draw-2d-shapes'), ('G1', 'g1-count-faces-on-3d-shapes'), ('G1', 'g1-unit-fractions'), ('G1', 'g1-describe-movement'),
    ('G1', 'g1-minutes-in-an-hour'), ('G1', 'g1-tables'), ('G1', 'g1-block-diagrams'), ('G1', 'g1-doubling-and-halving'),
    ('G2', 'g2-complements-to-100'), ('G2', 'g2-inverse-operations'), ('G2', 'g2-reasoning-about-multiplication'), ('G2', 'g2-years-months-and-days'),
    ('G2', 'g2-minutes-and-seconds'), ('G2', 'g2-two-way-tables'),
    ('G3', 'g3-multiply-by-1-and-0'), ('G3', 'g3-multiply-three-numbers'), ('G3', 'g3-number-line-to-1000'),
    ('G3', 'g3-related-facts-multiplication-and-division'), ('G3', 'g3-perimeter-of-rectilinear-shapes'), ('G3', 'g3-convert-to-the-24-hour-clock'),
    ('G3', 'g3-comparison-sum-and-difference'), ('G3', 'g3-polygons'), ('G3', 'g3-quadrilaterals'),
    ('G4', 'g3-add-two-or-more-fractions'), ('G4', 'g3-tenths-as-fractions'), ('G4', 'g3-tenths-as-decimals'), ('G4', 'g3-tenths-on-a-place-value-chart'),
    ('G4', 'g3-hundredths-as-fractions'), ('G4', 'g3-hundredths-on-a-place-value-chart'), ('G4', 'g4-compare-and-order-numbers-to-100000'),
    ('G4', 'g4-multiples-of-10-100-and-1000'), ('G4', 'g4-recognise-equivalent-fractions'), ('G4', 'g4-add-two-mixed-numbers'),
    ('G4', 'g4-subtract-from-a-mixed-number-breaking-the-whole'), ('G4', 'g4-read-and-interpret-tables'), ('G4', 'g4-calculate-angles-around-a-point'),
    ('G4', 'g4-calculate-angles-on-a-straight-line'), ('G4', 'g4-millimetres-and-millilitres'),
    ('G5', 'g5-round-decimals'), ('G5', 'g5-solve-multi-step-problems'), ('G5', 'g5-2-step-function-machines'),
]

# ENRICH (P3: Grade 6 topics only; Q25): (grade list, slug, CCSS, why)
ENRICH = [
    ('G5', 'g4-find-the-difference', ['6.NS.C.7'], 'The difference between a positive and a negative number is Grade 6 (6.NS.C.7).'),
    ('G5', 'g5-negative-numbers', ['6.NS.C.6'], 'Negative numbers are Grade 6 (6.NS.C.6).'),
    ('G5', 'g5-read-and-plot-points-in-four-quadrants', ['6.NS.C.6'], 'Four quadrants need negative numbers, which are Grade 6 (6.NS.C.6); Grade 5 uses the first quadrant (5.G.A.1).'),
    ('G5', 'g5-solve-problems-with-coordinates', ['6.NS.C.8'], 'Its problems use negative coordinates, which are Grade 6 (6.NS.C.8).'),
    ('G5', 'g5-area-of-a-parallelogram', ['6.G.A.1'], 'The area of a parallelogram is Grade 6 (6.G.A.1).'),
    ('G5', 'g5-nets-of-3d-shapes', ['6.G.A.4'], 'Nets of 3D shapes are Grade 6 (6.G.A.4).'),
    ('G5', 'g5-find-pairs-of-values', ['6.EE.B.6'], 'Equations with two unknowns are Grade 6 algebra (6.EE.B.6).'),
    ('G5', 'g5-ratio-and-fractions', ['6.RP.A.1'], 'Ratio is Grade 6 (6.RP.A.1).'),
    ('G5', 'g5-pie-charts-with-percentages', ['6.RP.A.3.C'], 'Percent of a total on a pie chart is Grade 6 (6.RP.A.3.C).'),
    ('G4', 'g3-complete-a-symmetric-figure', ['4.G.A.3'], 'Completing a figure across a mirror line goes one step past 4.G.A.3, which asks to find and draw lines of symmetry.'),
]


# ---------------------------------------------------------------------------------------------------------- helpers
def T(week, tr):
    t = (week.get('t') or {}).get(tr)
    if t is None and tr == 'essential':
        t = (week.get('t') or {}).get('intervention')
    return t


def is_fixed(st):   # a domain exam or the MAP window: never moves, never counted as a lesson
    return st.get('f') in ('exam', 'map', 'test') or re.match(r'domain exam', st.get('n') or '', re.I) is not None


def key(st):
    return (cl_norm(st.get('n') or ''), st.get('g') or None)


def tkey(title, g, grade):
    return (cl_norm(title), None if g in (None, grade) else g)


def load_site(text):
    m = re.search(r'(<script id="__data"[^>]*>)(.*?)(</script>)', text, re.S)
    return m, json.loads(gzip.decompress(base64.b64decode(m.group(2).strip())))


def custom_lessons(text):
    tag = 'CUSTOM_LESSONS=/*CUSTOM_LESSONS*/'
    i = text.index(tag) + len(tag)
    return json.JSONDecoder().raw_decode(text[i:])[0]


class Ctx:
    """The lesson list (lessons/index.json), the site's lesson table and resources: what a plan row needs to become a step."""
    def __init__(self, site_text, D):
        self.idx = {x['path'].strip('/').split('/')[-1]: x for x in json.load(open(INDEX, encoding='utf-8'))['lessons']}
        self.cl = custom_lessons(site_text)
        self.res = D.get('RESOURCES') or {}
        self.pw = {g: {c for u in G.get('units', {}).values() for c in u.get('pw', [])} for g, G in D['PACING']['grades'].items()}

    def title(self, slug):
        return us_title(self.idx[slug]['title'])

    def grade(self, slug):
        return self.idx[slug]['grade']

    def slugs(self, grade, st):   # the lesson folders a calendar step opens (as the site's customLesson)
        r = self.cl.get((st.get('g') or grade) + '|' + cl_norm(st.get('n') or ''))
        if not r: return set()
        return {e['path'].strip('/').split('/')[-1] for e in (r.get('alts') or [r])}

    def step(self, grade, slug, codes, like=None):
        """A calendar step for a lesson folder: n = its site title, g = its folder grade when that is another grade,
        b and s = its own White Rose block and step (what the site's resources and tracker read)."""
        x = self.idx[slug]; g = x['grade']; t = us_title(x['title'])
        assert (g + '|' + cl_norm(t)) in self.cl, f'{slug}: "{t}" is not in the site lesson table (run patch_site_lessons.py)'
        hit = ((self.res.get(g) or {}).get('n') or {}).get(re.sub(r'[^a-z0-9]', '', us_sp(t.lower())))
        b, s = (int(hit[0][0]), int(hit[0][1])) if hit and str(hit[0][0]).isdigit() and str(hit[0][1]).isdigit() else (None, None)
        st = {'s': s, 'b': b}
        if g != grade: st['g'] = g
        st.update({'n': t, 'c': list(codes), 'p': 1 if set(codes) & self.pw.get(grade, set()) else 0, 'x': 'l8lock'})
        if like:
            for k in ('rv',):
                if like.get(k): st[k] = like[k]
            if like.get('rv') and like.get('x'): st['x'] = like['x']
        return st


def days(P, wk):
    return int((P['weekDates'].get(wk) or {}).get('days') or 0)


def load(t):
    return len(t.get('st') or []) + int(t.get('sup') or 0)


class Grade:
    """One grade's calendar on one data copy, with the day bookkeeping."""
    def __init__(self, P, g, notes):
        self.P, self.g, self.G, self.notes = P, g, P['grades'][g], notes
        self.base = {(w['wk'], tr): load(T(w, tr)) for w in self.G['weeks'] for tr in TRACKS if T(w, tr) is not None}

    def cap(self, wi, tr):
        w = self.G['weeks'][wi]
        return max(days(self.P, w['wk']), self.base.get((w['wk'], tr), 0))

    def find(self, tr, k, review=False):
        for wi, w in enumerate(self.G['weeks']):
            t = T(w, tr)
            for i, st in enumerate((t or {}).get('st') or []):
                if not is_fixed(st) and key(st) == k and bool(st.get('rv')) == review:
                    return wi, i
        return None

    def has(self, tr, k):
        return self.find(tr, k) is not None

    def remove_all(self, k):
        """Every copy of a lesson (taught and review) leaves every pacing; each freed day becomes a support block."""
        n = 0
        for w in self.G['weeks']:
            for tr in TRACKS:
                t = T(w, tr)
                if not t: continue
                i = 0
                while i < len(t.get('st') or []):
                    st = t['st'][i]
                    if not is_fixed(st) and key(st) == k:
                        full = load(t) <= days(self.P, w['wk'])
                        del t['st'][i]; n += 1
                        if full: t['sup'] = int(t.get('sup') or 0) + 1
                    else: i += 1
        return n

    def take(self, tr, wi):
        """Week wi gives up a review copy or a support block, if it has one."""
        t = T(self.G['weeks'][wi], tr)
        rv = [i for i, st in enumerate(t.get('st') or []) if st.get('rv') and not is_fixed(st)]
        if rv:
            del t['st'][next((i for i in reversed(rv) if t['st'][i].get('x') == 'enr27'), rv[-1])]; return True
        if int(t.get('sup') or 0) > 0:
            t['sup'] -= 1; return True
        return False

    def settle(self, tr, wi):
        """Week wi of a pacing just gained a lesson: find it a day (see the module text)."""
        W = self.G['weeks']; w0 = wi
        while True:
            t = T(W[wi], tr)
            if load(t) <= self.cap(wi, tr) or self.take(tr, wi): return
            nxt = T(W[wi + 1], tr) if wi + 1 < len(W) else None
            if not t['st'] or is_fixed(t['st'][-1]) or nxt is None or days(self.P, W[wi + 1]['wk']) == 0: break
            nxt.setdefault('st', []).insert(0, t['st'].pop())
            wi += 1
        # no day later on before the exam or MAP window: look earlier (the week's first lesson moves back a week)
        j = wi
        while j > 0:
            first = (T(W[j], tr).get('st') or [None])[0]
            prev = T(W[j - 1], tr)
            if first is None or is_fixed(first) or prev is None: break
            j -= 1
            if load(prev) < self.cap(j, tr) or any(st.get('rv') and not is_fixed(st) for st in prev.get('st') or []) or int(prev.get('sup') or 0) > 0:
                for k in range(wi, j, -1):
                    T(W[k - 1], tr)['st'].append(T(W[k], tr)['st'].pop(0))
                if load(prev) > self.cap(j, tr): self.take(tr, j)
                return
        t = T(W[wi], tr)
        self.notes.append(f'{self.g} {tr} {W[wi]["wk"]}: OVER by {load(t) - self.cap(wi, tr)} (no free day in the block; the lesson was added in {W[w0]["wk"]})')

    def insert(self, tr, wi, i, st):
        T(self.G['weeks'][wi], tr).setdefault('st', []).insert(i, st)
        self.settle(tr, wi)

    def flat(self, tr):
        """The pacing's taught lessons in order: (week index, place in the week, step, block segment). A segment is the
        run of lessons between two domain exams."""
        out, seg = [], 0
        for wi, w in enumerate(self.G['weeks']):
            for i, st in enumerate((T(w, tr) or {}).get('st') or []):
                if st.get('f') == 'exam' or re.match(r'domain exam', st.get('n') or '', re.I): seg += 1; continue
                if is_fixed(st) or st.get('rv'): continue
                out.append((wi, i, st, seg))
        return out

    def place_like_standard(self, tr, st):
        """Put a lesson that Standard has on Priority or Essential, in the Standard order of its block."""
        k = key(st); S = self.flat('standard'); F = self.flat(tr)
        m = next((j for j, x in enumerate(S) if key(x[2]) == k), None)
        if m is None or any(key(x[2]) == k for x in F): return False
        seg = S[m][3]; mine = {key(x[2]): x for x in F if x[3] == seg}
        new = copy.deepcopy(st); new.pop('rv', None)
        if st.get('e') is not None:   # an Enrichment week lesson keeps its week
            wi = S[m][0]; t = T(self.G['weeks'][wi], tr)
            at = next((i for i, x in enumerate(t.get('st') or []) if is_fixed(x)), len(t.get('st') or []))
            self.insert(tr, wi, at, new); return True
        for j in range(m - 1, -1, -1):
            if S[j][3] != seg: break
            if key(S[j][2]) in mine:
                wi, i = mine[key(S[j][2])][:2]; self.insert(tr, wi, i + 1, new); return True
        for j in range(m + 1, len(S)):
            if S[j][3] != seg: break
            if key(S[j][2]) in mine:
                wi, i = mine[key(S[j][2])][:2]; self.insert(tr, wi, i, new); return True
        # the pacing has no lesson of this block: right after the exam that opens it (or the first day of the year)
        n = 0
        for wi, w in enumerate(self.G['weeks']):
            for i, x in enumerate((T(w, tr) or {}).get('st') or []):
                if x.get('f') == 'exam':
                    n += 1
                    if n == seg: self.insert(tr, wi, i + 1, new); return True
        if seg == 0: self.insert(tr, 0, 0, new); return True
        return False


# ---------------------------------------------------------------------------------------------------------- the patch
def patch_pacing(P, C, notes):
    why = {}                                             # (grade, step key) -> (decision id, reason)
    for g in GRADES:
        X = Grade(P, g, notes)
        for gg, title, src, did, reason in REMOVE:
            if gg != g: continue
            k = tkey(title, src, g); why[(g, k)] = (did, reason)
            X.remove_all(k)
        for gg, old, src, slug, codes, did, reason in REPLACE:
            if gg != g: continue
            ko = tkey(old, src, g); why[(g, ko)] = (did, reason)
            new0 = C.step(g, slug, codes); why[(g, key(new0))] = (did, 'takes the day of ' + old + ': ' + reason)
            for w in X.G['weeks']:
                for tr in TRACKS:
                    t = T(w, tr)
                    for i, st in enumerate((t or {}).get('st') or []):
                        if is_fixed(st) or key(st) != ko: continue
                        if X.has(tr, key(new0)) and not st.get('rv'): continue
                        t['st'][i] = C.step(g, slug, codes, like=st)
        for gg, slug, codes, how, anchor, tracks, did, reason in ADD:
            if gg != g: continue
            new = C.step(g, slug, codes); k = key(new); why[(g, k)] = (did, reason)
            if not X.has('standard', k):
                ka = key(C.step(g, anchor, [])) if isinstance(anchor, str) else tkey(anchor[0], anchor[1], g)
                f = X.find('standard', ka)
                if f is None:
                    notes.append(f'{g}: anchor not found for {new["n"]} ({anchor}); not added'); continue
                X.insert('standard', f[0], f[1] + (1 if how == 'after' else 0), new)
            for tr, c in (('priority', 'p'), ('essential', 'e')):
                if c in tracks and not X.has(tr, k):
                    if not X.place_like_standard(tr, new): notes.append(f'{g} {tr}: no place found for {new["n"]}')
        for gg, slug in ESSENTIAL:
            if gg != g: continue
            S = X.flat('standard')
            st = next((x[2] for x in S if slug in C.slugs(g, x[2])), None)
            if st is None: continue                      # off the calendar now (D3 / P2): nothing to add
            why.setdefault((g, key(st)), ('Q24', 'key lesson missing from Essential'))
            for tr in ('priority', 'essential'):
                if not X.has(tr, key(st)):
                    if not X.place_like_standard(tr, st): notes.append(f'{g} {tr}: no place found for {st["n"]}')
    return why


def patch_ccssmap(M, C, log):
    for g, slug, codes in [(r[0], r[1], r[2]) for r in ADD] + [(r[0], r[3], r[4]) for r in REPLACE]:
        src, t = C.grade(slug), C.title(slug)
        rows = [r for dm in M['grades'][g]['domains'] for r in dm['rows']]
        for c in codes:
            r = next((r for r in rows if r['c'] == c), None) or next((r for r in rows if c.startswith(r['c'] + '.')), None)
            if r is None or any(cl_norm(x['t']) == cl_norm(t) and x.get('g') == src for x in r['ls']): continue
            r['ls'].append({'g': src, 't': t, 'f': 'native' if src == g else 'above'})
            log.append(f'CCSS map {g}: {r["c"]} + {t} ({src})')


def patch_curriculum(Cu, log):
    for g, title, src, did, reason in REMOVE + [(r[0], r[1], r[2], r[5], r[6]) for r in REPLACE]:
        if src not in (None, g): continue                # a copy from another grade is not in this grade's Units tab
        for dm in Cu['grades'][g]['domains']:
            for u in dm.get('coreUnits') or []:
                for s in u.get('steps') or []:
                    if cl_norm(s.get('title') or '') != cl_norm(title) or MARK in (s.get('note') or ''): continue
                    s['note'] = ((s.get('note') or '').rstrip() + ' ' if s.get('note') else '') + \
                        f'Off the {GNAME[g]} weekly pacing ({MARK}, {did}): {reason}. Kept for support and the intervention pathway.'
                    log.append(f'Units tab {g}: note on {title}')


def patch_enrich(E, C, log):
    for g, slug, codes, why in ENRICH:
        t = C.title(slug); L = E.setdefault(g, [])
        if any(cl_norm(e['t']) == cl_norm(t) for e in L): continue
        L.append({'t': t, 'c': list(codes), 'why': f'Beyond the {GNAME[g]} CCSS: {why}', 'was': ''})
        L.sort(key=lambda e: e['t'].lower()); log.append(f'Enrichment {g} + {t}')


# ---------------------------------------------------------------------------------------------------------- the report
def grid(P):
    """{grade: {pacing: [[week, days, support blocks, [[title, folder grade, kind, codes]]]]}}; kind: l lesson, r review
    copy, x exam or MAP."""
    out = {}
    for g in GRADES:
        out[g] = {}
        for tr in TRACKS:
            rows = []
            for w in P['grades'][g]['weeks']:
                t = T(w, tr) or {}
                rows.append([w['wk'], days(P, w['wk']), int(t.get('sup') or 0),
                             [[st.get('n') or '', st.get('g') or '', 'x' if is_fixed(st) else 'r' if st.get('rv') else 'l', st.get('c') or []]
                              for st in t.get('st') or []]])
            out[g][tr] = rows
    return out


def changes(A, B, why):
    """One row per change between two grids: [grade, pacing, week, lesson, action, decision id, reason, from week]."""
    rows = []
    for g in GRADES:
        for tr in TRACKS:
            def occ(R):
                d = {}
                for wk, _, _, sts in R:
                    for n, sg, kind, _ in sts:
                        if kind != 'x': d.setdefault((n, sg, kind), []).append(wk)
                return d
            a, b = occ(A[g][tr]), occ(B[g][tr])
            for k in sorted(set(a) | set(b)):
                x, y = list(a.get(k, [])), list(b.get(k, []))
                for wk in list(x):
                    if wk in y: x.remove(wk); y.remove(wk)
                n, sg, kind = k
                did, reason = why.get((g, (cl_norm(n), sg or None)), ('', ''))
                name = n + (' (' + sg + ' lesson)' if sg else '') + (' (review copy)' if kind == 'r' else '')
                while x and y:
                    f, t = x.pop(0), y.pop(0)
                    rows.append([g, tr, t, name, 'move', 'room', f'moved from {f} to make room', f])
                for wk in x:
                    rows.append([g, tr, wk, name, 'remove', did or 'room', reason or 'review copy gives its day to a new lesson', ''])
                for wk in y:
                    rows.append([g, tr, wk, name, 'add', did, reason, ''])
    rows.sort(key=lambda r: (GRADES.index(r[0]), TRACKS.index(r[1]), r[2], {'remove': 0, 'add': 1, 'move': 2}[r[4]], r[3]))
    return rows


def checks(P, C):
    """After the lock: nesting of the pacings, lessons the site cannot open, lessons with no code of their grade."""
    out = []
    for g in GRADES:
        X = Grade(P, g, [])
        S = {tr: {key(x[2]) for x in X.flat(tr)} for tr in TRACKS}
        if S['essential'] - S['priority']: out.append(f'{g}: {len(S["essential"] - S["priority"])} Essential lessons are not on Priority')
        if S['priority'] - S['standard']: out.append(f'{g}: {len(S["priority"] - S["standard"])} Priority lessons are not on Standard')
        pre = 'K.' if g == 'K' else g[1] + '.'
        over = []
        for tr in TRACKS:
            o = [f'{w["wk"]} ({load(T(w, tr))}/{days(P, w["wk"])})' for w in X.G['weeks'] if T(w, tr) and days(P, w['wk']) > 1 and load(T(w, tr)) > days(P, w['wk'])]
            if o: over.append(tr + ' ' + ' '.join(o))
        if over: out.append(f'{g} weeks holding more than their days (items + support / days): ' + '; '.join(over))
        for w in X.G['weeks']:
            for st in (T(w, 'standard') or {}).get('st') or []:
                if is_fixed(st) or st.get('e') is not None: continue
                if st.get('c') and not any(c.startswith(pre) for c in st['c']):
                    ic = [c for sl in C.slugs(g, st) for c in (C.idx[sl].get('ccss') or '').replace(',', ' ').split()]
                    if not any(c.startswith(pre) for c in ic):
                        out.append(f'{g} {w["wk"]}: no {GNAME[g]} code on "{st["n"]}" ({", ".join(st["c"])})')
    return out


def main():
    dry = '--dry' in sys.argv
    arg = lambda k: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else None
    text = open(SITE, encoding='utf-8').read()
    m, D = load_site(text)
    C = Ctx(text, D)
    base = D
    if arg('--base'):
        base = load_site(subprocess.run(['git', '-C', ROOT, 'show', arg('--base') + ':index.html'], capture_output=True, check=True).stdout.decode('utf-8'))[1]
    before = grid(base['PACING']); snap = json.dumps(D, sort_keys=True)
    notes, log = [], []
    why = patch_pacing(D['PACING'], C, notes)
    patch_ccssmap(D['CCSSMAP'], C, log)
    patch_curriculum(D['CURRICULUM'], log)
    patch_enrich(D['ENRICH'], C, log)
    after = grid(D['PACING']); rows = changes(before, after, why)
    ch = json.dumps(D, sort_keys=True) != snap

    Pj = json.load(open(PJ, encoding='utf-8')); snap2 = json.dumps(Pj, sort_keys=True); n2 = []
    patch_pacing(Pj, C, n2)
    pj = json.dumps(Pj, sort_keys=True) != snap2

    for g in GRADES:
        R = [r for r in rows if r[0] == g]
        print(f'== {GNAME[g]}: ' + ', '.join(f'{tr} +{sum(1 for r in R if r[1] == tr and r[4] == "add")} '
              f'-{sum(1 for r in R if r[1] == tr and r[4] == "remove")} ~{sum(1 for r in R if r[1] == tr and r[4] == "move")}' for tr in TRACKS))
        for r in R:
            print(f'  {r[1][:3]} {r[2]} {dict(add="+", remove="-", move="~")[r[4]]} {r[3]}  [{r[5]}] {r[6]}')
    for x in log: print(x)
    for x in notes: print('NOTE', x)
    for x in checks(D['PACING'], C): print('CHECK', x)
    if arg('--json'):
        json.dump({'before': before, 'after': after, 'rows': rows, 'notes': notes, 'log': log, 'checks': checks(D['PACING'], C),
                   'units': {g: D['PACING']['grades'][g]['units'] for g in GRADES}}, open(arg('--json'), 'w', encoding='utf-8'), ensure_ascii=False)
    if dry:
        print(f'dry run: site {"would change" if ch else "no change"}; pacing.json {"would change" if pj else "no change"}'); return
    if ch:
        blob = base64.b64encode(gzip.compress(json.dumps(D, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), 9, mtime=0)).decode()
        open(SITE, 'w', encoding='utf-8').write(text[:m.start(2)] + blob + text[m.end(2):])
    if pj:
        json.dump(Pj, open(PJ, 'w', encoding='utf-8'), ensure_ascii=False)
        import spaced
        json.dump(spaced.build_schedule(PJ), open(spaced.SCHEDULE, 'w', encoding='utf-8'), indent=0, ensure_ascii=False)
    print(f'site: {"patched" if ch else "no change"}; pacing.json: {"patched" if pj else "no change"}')


if __name__ == '__main__':
    main()
