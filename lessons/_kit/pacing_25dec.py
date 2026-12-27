#!/usr/bin/env python3
"""Two pacing corrections from the full audit (Tim, 25 Dec 2026).

    python3 lessons/_kit/pacing_25dec.py          # patches index.html and handoff/scripts/pacing.json
    python3 lessons/_kit/pacing_25dec.py --dry    # prints the change list, writes nothing
    then:  python3 lessons/_kit/assess/sequence.py ; node home/build_sequence.js ; the quizzes and unit tests of the
           changed weeks ; quiz_names.py ; publish.py --write

1. Grade 1 Essential teaches tens and ones first (Tim's card, "Grade 1 now, then every grade"). The 4 lessons the 16 Dec
   trim (even_pacing.py) took off come back, copied from Standard, at the start of Base Ten. Weeks 1 to 6 hold the same
   lessons as before plus these 4, about 2 to 3 a week; week 6 was empty. The unit's tests move with its last lesson.
   Weeks 7 on do not change, so the Geometry lessons are still taught before the Geometry domain assessment.
2. A "review" of a lesson the pacing never taught is not a review. Its rv mark goes, so the page says "New lesson" and the
   weekly quiz asks about it. (Priority and Essential: the first copy was trimmed, the late one stayed.)
3. First steps before harder steps (Tim's card, "Yes, all three grades"): Grade 1 makes 10 before it adds across a 10,
   Grade 3 (Standard, Priority) meets equal groups and the x symbol before times 10 and related facts, and 4 before 8,
   Grade 4 (Standard, Priority) learns turns, degrees and measuring before it draws angles. No lesson is dropped; review
   copies make room. Grade 3 and 4 Essential change with their must-teach lists.
4. Must-teach list for Grade 3 Essential (Tim's card, "Yes, use this list"): 11 first steps come back from Standard, 7 later
   ones go, 7 move. Base Ten gets its strand and unit tests, and a unit's tests come before its first lesson.
Safe to run again until pacing_priority.py has run; after that it stops, and changes go there. even_pacing.py must not be run after it: it would trim the 4 lessons again.
"""
import base64, copy, gzip, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lock_pacing as L                                  # noqa: E402

BACK = ['Numbers to 20', 'Recognize tens and ones', 'Use a place value chart', 'Break apart numbers to 100']
STRAND, PRE, POST = 'strand', 'upre', 'upost'
# week: the steps in order; a test is (kind, unit)
G1_ESS = {
    'W01': [(STRAND, 'G1.NBT.1'), (PRE, 'G1.NBT.1'), 'Numbers to 20', 'Recognize tens and ones'],
    'W02': ['Use a place value chart', 'Break apart numbers to 100', 'Write numbers to 100 in words'],
    'W03': ['10s on the number line to 100', 'Compare numbers', 'Order objects and numbers'],
    'W04': ['Count in 2s, 5s and 10s', 'Count on to 120', (POST, 'G1.NBT.1'), (STRAND, 'G1.OA.1')],
    'W05': [(PRE, 'G1.OA.1'), 'Bonds to 100 (tens)', 'Add across a 10'],
    'W06': ['10 more, 10 less', 'Add and subtract 10s'],
}


def g1_essential(P, log):
    W = {w['wk']: w for w in P['grades']['G1']['weeks']}
    pool = {}
    for wk in G1_ESS:
        for s in W[wk]['t']['essential'].get('st', []):
            pool[(s.get('k'), s.get('u')) if s.get('f') == 'test' else s['n']] = s
    if any(s.get('n') == BACK[0] for s in W['W01']['t']['essential'].get('st', [])): return
    for w in P['grades']['G1']['weeks']:
        for s in w['t']['standard'].get('st', []):
            if s.get('n') in BACK and s['n'] not in pool and not s.get('rv'): pool[s['n']] = copy.deepcopy(s)
    want = [x for v in G1_ESS.values() for x in v]
    assert set(want) == set(pool), (set(want) ^ set(pool))
    for wk, v in G1_ESS.items():
        t = W[wk]['t']['essential']
        t['st'] = [pool[x] for x in v]
        t['sup'] = max(0, L.days(P, wk) - len(v))
        log.append(f'G1 essential {wk}: ' + ' | '.join(s['n'] for s in t['st']) + f' (+{t["sup"]} support)')


# (grade, track): {week: steps in order}; "(R) " is the review copy, a tuple is a test, 'exam' the domain exam
EXAM = 'exam'
ORDER = {
    ('G1', 'standard'): {
        'W06': [(PRE, 'G1.OA.1'), 'Bonds to 10', 'Bonds to 100 (tens)', 'Add by making 10', 'Add to the next 10'],
        'W07': ['Add across a 10', '10 more, 10 less', 'Add and subtract 10s', '(R) Numbers to 20'],
    },
    ('G1', 'priority'): {
        'W06': [(PRE, 'G1.OA.1'), 'Bonds to 10', 'Bonds to 100 (tens)', 'Add by making 10', 'Add to the next 10'],
        'W07': ['Add across a 10', '10 more, 10 less', 'Add and subtract 10s'],
    },
    ('G1', 'essential'): {
        'W05': [(PRE, 'G1.OA.1'), 'Bonds to 10', 'Add by making 10'],
        'W06': ['Bonds to 100 (tens)', 'Add across a 10', '10 more, 10 less', 'Add and subtract 10s'],
    },
    ('G3', 'standard'): {
        'W04': [(POST, 'G3.NBT.2'), 'Estimate with money (riyals and dirhams)'],
        'W07': ['Multiply by 10', 'Divide by 5', 'Divide by 10', 'Related facts - multiplication and division', 'The 4 times-table'],
        'W08': ['Divide by 4', 'The 8 times-table', 'Divide by 8', 'The 2, 4 and 8 times-tables', 'Multiples of 3'],
        'W09': ['The 3 times table', 'Divide by 3', 'Multiply and divide by 6', '6 times-table and division facts', 'Multiply and divide by 9'],
        'W10': ['9 times-table and division facts', 'The 3, 6 and 9 times-tables', 'Multiply and divide by 7',
                '7 times-table and division facts', 'Multiply three numbers'],
    },
    ('G3', 'priority'): {
        'W03': ['Solve addition and subtraction word problems within 1,000 using bar models', (STRAND, 'G3.OA.1')],
        'W04': [(PRE, 'G3.OA.1'), 'Multiplication - equal groups', 'Introduce the multiplication symbol'],
        'W05': ['Make equal groups – grouping', (STRAND, 'G3.OA.1'), 'Make equal groups – sharing'],
        'W06': ['The 5 and 10 times-tables', 'Multiply by 10', 'Divide by 5'],
        'W07': ['Related facts - multiplication and division', 'The 4 times-table', 'The 8 times-table', 'The 2, 4 and 8 times-tables'],
        'W08': ['Multiples of 3', 'The 3 times table', 'Multiply and divide by 6', '6 times-table and division facts'],
        'W09': ['Multiply and divide by 9', '9 times-table and division facts', 'The 3, 6 and 9 times-tables'],
        'W10': ['Multiply and divide by 7', '7 times-table and division facts', (POST, 'G3.OA.1')],
    },
    ('G4', 'standard'): {
        'W22': [(PRE, 'G4.G.1'), 'Points, lines, line segments and rays', 'Understand angles as turns', 'Identify angles', 'Classify angles'],
        'W23': ['Understand and use degrees', 'Measure angles up to 180°', 'Draw lines and angles accurately',
                'Parallel and perpendicular', 'Regular and irregular polygons'],
        'W24': ['Sort shapes by lines and angles'],
        'W25': ['Lines of symmetry', 'Lines of symmetry', 'Lengths and angles in shapes', EXAM],
        'W26': [(STRAND, 'G4.G.1'), 'Write money using decimals', 'Estimate angles', 'Calculate angles around a point',
                'Calculate angles on a straight line'],
        'W27': [(POST, 'G4.G.1'), (STRAND, 'G4.MD.1')],
    },
    ('G4', 'priority'): {
        'W21': [EXAM, (STRAND, 'G4.G.1'), (PRE, 'G4.G.1'), 'Points, lines, line segments and rays', 'Understand angles as turns'],
        'W22': ['Identify angles', 'Classify angles', 'Understand and use degrees', 'Measure angles up to 180°'],
        'W23': ['Draw lines and angles accurately', 'Parallel and perpendicular', 'Regular and irregular polygons',
                'Sort shapes by lines and angles'],
        'W24': ['Lines of symmetry'],
        'W25': ['Lengths and angles in shapes', EXAM, (STRAND, 'G4.G.1'), 'Write money using decimals'],
        'W26': ['Calculate angles around a point', 'Perimeter of rectangles'],
        'W27': ['Area of rectangles'],
    },
}
# taught early now, so the later copy is a review
LATER = ['Bonds to 10', 'Add by making 10']


# Must-teach lists: {grade: {week: steps in order}} for Essential. A step the week list names but Essential does not have
# yet is copied from Standard. OUT = the lessons Tim agreed to take off.
MAP = 'MAP Growth window (spring)'
TWO = 'Two-step word problems with the four operations'
MUST = {
    'K': {
        'W01': [(STRAND, 'K.CC.1'), (PRE, 'K.CC.1'), 'Count objects', 'Count objects from a larger group'],
        'W02': ['Represent objects', 'Recognize numbers as words', 'Count on from any number'],
        'W03': ['1 more', 'Count backward within 10', '1 less'],
        'W04': ['Compare groups by matching', 'Fewer, more, same'],
        'W05': ['Less than, greater than, equal to', 'Compare numbers', (POST, 'K.CC.1')],
        'W06': [(PRE, 'K.CC.2'), 'Count within 20', '1 more and 1 less'],
        'W07': ['Compare numbers to 20', 'Order numbers to 20'],
        'W11': [(STRAND, 'K.CC.2'), 'Understand 10', 'Understand 11, 12 and 13', 'Understand 14, 15 and 16', 'Understand 17, 18 and 19'],
        'W12': [(POST, 'K.CC.2'), 'Count by making groups of tens'],
        'W13': ['Groups of tens and ones', (POST, 'K.NBT.1'), EXAM, 'Sort objects', 'Sort into categories, count each group and find the total'],
        'W16': ['Full and empty', 'Measure capacity', 'Compare capacity', (POST, 'K.MD.2')],
        'W17': [EXAM, (STRAND, 'K.G.3'), (PRE, 'K.G.3'), 'Describe position - above and below'],
        'W18': ['Describe position - left and right', 'Describe position - forward and backward', (POST, 'K.G.3'), (PRE, 'K.G.1')],
        'W19': ['Recognize and name 2D shapes', 'Count sides on 2D shapes', 'Recognize and name 3D shapes'],
        'W20': ['Build and draw shapes', 'Compose shapes from smaller shapes', EXAM],
        'W21': [(STRAND, 'K.OA.1'), (PRE, 'K.OA.1'), 'Introduce parts and wholes', 'Part-whole model'],
        'W22': ['Write number sentences', 'Fact families - addition facts', 'Number bonds within 10'],
        'W23': ['Number bonds to 10', 'Addition - add together'],
        'W26': ['Subtraction - find a part', 'Subtraction - take away cross out (How many left)'],
        'W27': ['Fact families - the eight facts', 'Add or subtract 1 or 2'],
        'W28': [(POST, 'K.OA.1'), (PRE, 'K.OA.2'), 'Add by counting on within 10'],
        'W29': ['Subtraction - counting back', 'Missing number problems'],
        'W31': ['(R) Number bonds within 10', '(R) Understand 11, 12 and 13'],
        'W32': ['(R) Number bonds to 10', '(R) Compare numbers to 20'],
        'W33': ['(R) Count on from any number', '(R) Count in 10s'],
        'W34': ['(R) Write number sentences', '(R) Addition problems'],
        'W35': ['(R) Count objects from a larger group', '(R) Understand 14, 15 and 16'],
        'W36': ['(R) Subtraction - take away cross out (How many left)', '(R) Recognize and name 2D shapes'],
        'W37': ['Before and after', '(R) Compare groups by matching'],
        'W38': ['Days of the week', '(R) Subtraction - find a part'],
    },
    'G5': {
        'W01': [(STRAND, 'G5.NBT.1'), (PRE, 'G5.NBT.1'), 'Numbers to 1,000,000', 'Numbers to 10,000,000'],
        'W02': ['Read and write numbers to 10,000,000', 'Powers of 10', (POST, 'G5.NBT.1'), (STRAND, 'G5.NBT.2')],
        'W03': [(PRE, 'G5.NBT.2'), 'Multiply a 3-digit number by a 2-digit number', 'Multiply up to a 4-digit number by a 2-digit number',
                'Solve problems with multiplication'],
        'W04': ['Short division', 'Divide by a 2-digit number with an area model', 'Introduction to long division'],
        'W05': ['Long division with remainders', 'Solve problems with division', (POST, 'G5.NBT.2')],
        'W06': [(STRAND, 'G5.NBT.3'), (PRE, 'G5.NBT.3'), 'Place value within 1', 'Place value - integers and decimals'],
        'W07': ['Compare digit values: a digit is worth 10 times the place to its right and 1/10 of the place to its left',
                'Read and write decimals to thousandths in word form and expanded form', 'Order and compare any decimals with up to 3 decimal places'],
        'W08': ['Round decimals', 'Add decimals with the same number of decimal places', 'Subtract decimals with the same number of decimal places'],
        'W09': ['Multiply and divide decimals by powers of 10 written with exponents (10^1, 10^2, 10^3) and explain the pattern',
                'Multiply decimals by integers', 'Multiply decimals by decimals'],
        'W10': ['Divide decimals by integers', 'Divide by a decimal', (POST, 'G5.NBT.3'), EXAM, (STRAND, 'G5.NF.1')],
        'W11': [(PRE, 'G5.NF.1'), 'Add and subtract simple fractions', 'Add and subtract any two fractions', 'Add mixed numbers'],
        'W12': ['Subtract mixed numbers', 'Multi-step problems', (POST, 'G5.NF.1'), (PRE, 'G5.NF.2')],
        'W13': ['Multiply fractions by integers', 'Multiply fractions by fractions', 'Multiplication as scaling'],
        'W14': ['Find the area of a rectangle with fractional side lengths', 'Fraction of an amount', 'Fractions as division'],
        'W15': ['Divide a fraction by an integer', 'Divide a whole number by a unit fraction', 'Mixed questions with fractions'],
        'W16': [(POST, 'G5.NF.2'), EXAM, 'Convert metric measures'],
        'W17': ['Calculate with metric measures', (STRAND, 'G5.MD.2'), (PRE, 'G5.MD.2'), 'Convert customary units of length (inches, feet, yards, miles)'],
        'W18': ['Convert customary units of weight and capacity', 'Cubic centimeters', 'Volume - counting cubes'],
        'W19': ['Volume of a rectangular prism', 'Volume of composite solids'],
        'W20': ['Fraction line plots', (POST, 'G5.MD.2')],
        'W21': ['(R) Volume of a rectangular prism', EXAM],
        'W22': [(STRAND, 'G5.G.2'), 'Read and plot coordinates'],
        'W23': ['The first quadrant', 'Problem solving with coordinates'],
        'W25': ['(R) Classify two-dimensional figures in a hierarchy'],
        'W26': [EXAM, (STRAND, 'G5.OA.2'), (PRE, 'G5.OA.2')],
        'W27': ['Order of operations'],
        'W28': ['Evaluate expressions with parentheses, brackets and braces',
                'Write and interpret numerical expressions (words to expressions, expressions to words)', '1-step function machines'],
        'W29': ['Form ordered pairs from corresponding terms', 'Generate two sequences using two different rules', (POST, 'G5.OA.2'), EXAM],
        'W30': [MAP, 'Compare and order any integers', 'Solve ratio problems with a ratio table'],
        'W31': ['(R) Multiply up to a 4-digit number by a 2-digit number', '(R) Long division with remainders'],
        'W32': ['(R) Order and compare any decimals with up to 3 decimal places', '(R) Multiply decimals by decimals'],
        'W33': ['Find a percent of a number with a percent bar', '(R) Divide by a decimal'],
        'W34': ['(R) Add and subtract any two fractions', '(R) Multi-step problems'],
        'W35': ['(R) Multiply fractions by fractions', '(R) Mixed questions with fractions'],
        'W36': ['Solve one-step equations with a bar model', '(R) Write and interpret numerical expressions (words to expressions, expressions to words)'],
        'W37': ['(R) Volume of a rectangular prism', '(R) The first quadrant'],
        'W38': ['(R) Convert metric measures', '(R) Divide a whole number by a unit fraction'],
    },
    'G2': {
        'W01': [(STRAND, 'G2.NBT.1'), (PRE, 'G2.NBT.1'), 'Represent numbers to 100', 'Break apart numbers to 100'],
        'W02': ['Hundreds', 'Represent numbers to 1,000', 'Break apart numbers to 1,000'],
        'W03': ['Hundreds, tens and ones', 'Read and write numbers to 1,000 in words, numerals and expanded form', 'Compare numbers to 1,000'],
        'W04': ['Count in 2s, 5s and 10s', 'Number line to 1,000', (POST, 'G2.NBT.1')],
        # weeks 5 to 8 also hold the 4 lessons of pacing_facts20.py (2.OA.B.2)
        'W05': [(STRAND, 'G2.NBT.2'), (PRE, 'G2.NBT.2'), 'Apply number bonds within 10', 'Find and make number bonds to 20'],
        'W06': ['Near doubles', 'Add within 20: pick a fast way', 'Subtract within 20: think of the add fact', 'Add and subtract 1s'],
        'W07': ['Add and subtract 10s', 'Add and subtract 100s', 'Add 1s across a 10', 'Subtract 1s across a 10'],
        'W08': ['Add two numbers (no exchange)', 'Subtract two numbers (no exchange)', 'Add two numbers (across a 10)',
                'Subtract two 2-digit numbers (across a 10)', 'Subtract two numbers (across a 10)'],
        'W09': ['Add two numbers (across a 100)', 'Subtract two numbers (across a 100)', 'Add up to four two-digit numbers', (POST, 'G2.NBT.2'), EXAM],
        'W10': [(STRAND, 'G2.MD.1'), (PRE, 'G2.MD.1'), 'Add and subtract within 100 on a number line (jumps of tens and ones)'],
        'W11': ['Measure in meters and centimeters'],
        'W22': [(POST, 'G2.MD.4'), (STRAND, 'G2.MD.5'), (PRE, 'G2.MD.5')],
        'W23': ['Interpret picture graphs (1-1)', 'Interpret bar charts', 'Draw bar charts', (POST, 'G2.MD.5'), EXAM],
        'W24': ['Partition a rectangle into rows and columns of squares'],
        'W27': [(POST, 'G2.G.2')],
        'W29': ['Make equal groups', 'Add equal groups', 'Make arrays'],
        'W32': ['(R) Compare numbers to 1,000', '(R) Hundreds, tens and ones'],
        'W33': ['(R) Add two numbers (across a 10)', '(R) Subtract two 2-digit numbers (across a 10)'],
        'W34': ['(R) Add two numbers (across a 100)', '(R) Subtract two numbers (across a 100)'],
        'W35': ['(R) Tell the time to 5 minutes', '(R) Riyals and dirhams'],
        'W36': ['(R) Solve one-step word problems using bar models', '(R) Solve two-step word problems identifying both operations'],
        'W37': ['(R) Make arrays', '(R) Subtract lengths'],
    },
    'G3': {
        'W01': ['Round to the nearest 10', 'Round to the nearest 100'],
        'W02': [(STRAND, 'G3.NBT.2'), (PRE, 'G3.NBT.2'), 'Add two 3-digit numbers - one exchange', 'Add two 3-digit numbers - more than one exchange'],
        'W03': ['Subtract two 3-digit numbers - one exchange', 'Subtract two 3-digit numbers - more than one exchange',
                'Solve addition and subtraction word problems within 1,000 using bar models', (POST, 'G3.NBT.2')],
        'W04': [(STRAND, 'G3.OA.1'), (PRE, 'G3.OA.1'), 'Multiplication - equal groups', 'Introduce the multiplication symbol'],
        'W05': ['Make equal groups – grouping', 'Make equal groups – sharing', 'Link multiplication and division'],
        'W06': ['The 5 and 10 times-tables', 'Multiply by 10'],
        'W07': ['The 4 times-table', 'The 8 times-table', 'The 2, 4 and 8 times-tables'],
        'W10': ['9 times-table and division facts', 'Multiply and divide by 7', '7 times-table and division facts',
                'Related facts - multiplication and division'],
        'W11': [(POST, 'G3.OA.1'), (STRAND, 'G3.OA.4'), (PRE, 'G3.OA.4'),
                'Properties of multiplication: commutative, identity and distributive'],
        'W12': ['One-step multiplication and division word problems'],
        'W13': [TWO],
        'W14': ['Calculate with money (riyals and dirhams)'],
        'W15': ['Patterns on the multiplication table', EXAM],
        'W16': [EXAM, (STRAND, 'G3.NF.1'), (PRE, 'G3.NF.1'), 'Understand the denominators of unit fractions',
                'Understand the numerators of non-unit fractions'],
        'W17': ['Understand the whole', 'Compare and order unit fractions', 'Fractions on a number line'],
        'W18': ['Compare and order non-unit fractions', 'Equivalent fractions as bar models', 'Equivalent fractions on a number line'],
        'W23': ['Perimeter of a rectangle', 'Measure mass in kilograms and grams', 'Measure capacity and volume in liters and milliliters',
                'Measure and estimate mass and liquid volume (g, kg, ml, l)'],
        'W27': ['Hours and minutes - use start and end times'],
        'W36': [],
        'W38': [],
    },
    'G4': {
        'W01': [(STRAND, 'G4.NBT.1'), (PRE, 'G4.NBT.1'), 'Numbers to 10,000', 'Numbers to 100,000'],
        'W02': ['Numbers to 1,000,000', 'Break apart numbers to 1,000,000', "Place value: 10 times and one tenth of a digit's value"],
        'W03': ['Compare and order numbers to 1,000,000', 'Round to the nearest 10, 100 or 1,000', 'Round within 1,000,000'],
        'W04': ['Multiply by 10, 100 and 1,000', 'Multiply and divide multiples of 10 using basic facts (e.g., 90 x 50, 300 ÷ 30)',
                (POST, 'G4.NBT.1'), (STRAND, 'G4.NBT.2')],
        'W05': [(PRE, 'G4.NBT.2'), 'Add whole numbers with more than four digits', 'Subtract whole numbers with more than four digits',
                'Multi-step addition and subtraction problems'],
        'W06': [(POST, 'G4.NBT.2'), (STRAND, 'G4.NBT.3'), (PRE, 'G4.NBT.3'), 'Multiply a 2-digit number by a 1-digit number'],
        'W07': ['Multiply a 3-digit number by a 1-digit number', 'Multiply up to a 4-digit number by a 1-digit number'],
        'W08': ['Multiply a 2-digit number by a 2-digit number (area model)', 'Multiply a 2-digit number by a 2-digit number'],
        'W09': ['Divide a 2-digit number by a 1-digit number - with remainders', 'Divide with an area model',
                'Divide a 3-digit number by a 1-digit number'],
        'W10': ['Divide a 4-digit number by a 1-digit number', (POST, 'G4.NBT.3'), EXAM],
        'W11': [(STRAND, 'G4.NF.1'), (PRE, 'G4.NF.1'), 'Find fractions equivalent to a unit fraction', 'Find fractions equivalent to a non-unit fraction'],
        'W12': ['Recognize equivalent fractions', 'Convert improper fractions to mixed numbers', 'Convert mixed numbers to improper fractions'],
        'W13': ['Compare fractions less than 1', 'Order fractions less than 1',
                'Decompose a fraction into a sum of fractions (equations and drawings)'],
        'W14': ['Add and subtract fractions with the same denominator', 'Add fractions within 1', 'Subtract two fractions'],
        'W15': ['Add two mixed numbers', 'Subtract two mixed numbers'],
        'W16': ['Multiply a unit fraction by an integer', 'Multiply a non-unit fraction by an integer',
                'Add tenths and hundredths (rename tenths as hundredths)'],
        'W21': [(POST, 'G4.NF.3'), EXAM, (STRAND, 'G4.G.1'), (PRE, 'G4.G.1')],
        'W22': ['Points, lines, line segments and rays', 'Understand angles as turns', 'Identify angles', 'Classify angles'],
        'W23': ['Understand and use degrees', 'Measure angles up to 180°', 'Draw lines and angles accurately', 'Parallel and perpendicular'],
        'W25': [(STRAND, 'G4.G.1'), 'Sort shapes by lines and angles', EXAM],
        'W26': ['Write money using decimals'],
        'W31': [(POST, 'G4.MD.3'), 'Angles are additive: find an unknown angle in a decomposed angle'],
        'W32': [MAP, 'Multiples', EXAM],
        'W35': ['Multiplicative comparison word problems: how many times as many? (unknown multiplier)', (POST, 'G4.OA.1'), (STRAND, 'G4.OA.3')],
        'W38': ['(R) Round within 1,000,000', '(R) Add whole numbers with more than four digits', '(R) Subtract whole numbers with more than four digits'],
    },
}
OUT = {
    'K': ['Describe turns', 'Systematic number bonds within 10', '(R) Systematic number bonds within 10',
          'Add and subtract within 5 written vertically (column form)'],
    'G5': [(PRE, 'G5.G.2'), (POST, 'G5.G.2'), 'Number line to 10,000,000', 'Decimal and fraction equivalents', 'The mean', '2-step function machines', 'Round any integer',
           'Use known facts to add and subtract decimals within 1', '(R) Calculate with metric measures', '(R) Convert customary units of weight and capacity',
           '(R) Fraction line plots'],
    # the site gives no unit tests to a unit with fewer than 3 lessons on a pacing, so its test days go too
    'G2': ['Estimate on a number line to 1,000', 'Inverse operations', 'Measure in millimeters', 'Measure in centimeters and millimeters',
           'Minutes and seconds', '(R) Apply number bonds within 10'],
    'G3': [(PRE, 'G3.OA.2'), (POST, 'G3.OA.2'), (STRAND, 'G3.NBT.1'), (PRE, 'G3.NBT.1'), (POST, 'G3.NBT.1'),
           'Round to the nearest 10, 100 or 1,000', 'Factor pairs', '(R) Factor pairs', 'Divide a 2-digit number by a 1-digit number (1)',
           'Find the rule in an input-output table', 'Understand improper fractions', 'Use scales', 'Convert to the 24 hour clock'],
    'G4': [(STRAND, 'G4.MD.2'), (PRE, 'G4.MD.2'), 'Thousands', 'Powers of 10', '10 / 100 / 1,000 / 10,000 / 100,000 more or less', 'Number line to 1,000,000',
           'Compare and order numbers to 100,000', 'Mental strategies', 'Regular and irregular polygons', 'Lengths and angles in shapes',
           'Read and interpret schedules', 'Read and interpret tables'],
}


def tag(s):
    if s.get('f') == 'test': return (s.get('k'), s.get('u'))
    if s.get('f') == 'exam': return EXAM
    return ('(R) ' if s.get('rv') else '') + s['n']


def first_steps_first(P, log):
    for (g, tr), plan in ORDER.items():
        W = {w['wk']: w for w in P['grades'][g]['weeks']}
        if all([tag(s) for s in W[wk]['t'][tr].get('st', [])] == v for wk, v in plan.items()): continue
        pool = {}
        for wk in plan:
            for s in W[wk]['t'][tr].get('st', []): pool.setdefault(tag(s), []).append((wk, s))
        for wk, v in plan.items():
            st = []
            for x in v:
                own = next((i for i, (w0, _) in enumerate(pool.get(x, [])) if w0 == wk), 0)      # a test keeps its own week
                if pool.get(x): st.append(pool[x].pop(own)[1]); continue
                assert x in LATER, (g, tr, wk, x)
                late = next(s for w in P['grades'][g]['weeks'] for s in w['t'][tr].get('st', []) if s.get('n') == x and not s.get('rv'))
                st.append(copy.deepcopy(late)); late['rv'] = 1
            t = W[wk]['t'][tr]; t['st'] = st; t['sup'] = max(0, L.days(P, wk) - len(st))
            log.append(f'{g} {tr} {wk}: ' + ' | '.join(s['n'] for s in st) + f' (+{t["sup"]} support)')
        for x, left in pool.items():
            for wk, s in left:
                assert s.get('rv'), ('a lesson would be dropped', g, tr, wk, x)
                log.append(f'{g} {tr} {wk}: review copy "{s["n"]}" makes room')


def must_teach(P, log):
    for g, plan in MUST.items():
        W = {w['wk']: w for w in P['grades'][g]['weeks']}
        if all([tag(s) for s in W[wk]['t']['essential'].get('st', [])] == v for wk, v in plan.items()): continue
        pool, std = {}, {}
        for wk in plan:
            for s in W[wk]['t']['essential'].get('st', []): pool.setdefault(tag(s), []).append((wk, s))
        for w in P['grades'][g]['weeks']:
            for s in w['t']['standard'].get('st', []): std.setdefault(tag(s), s)
        for wk, v in plan.items():
            st = []
            for x in v:
                left = pool.get(x)
                if left:
                    own = next((i for i, (w0, _) in enumerate(left) if w0 == wk), None)
                    assert own is not None or x != EXAM, (g, wk, 'an exam does not move')
                    st.append(left.pop(own or 0)[1])
                else:
                    new = copy.deepcopy(std[x] if x in std else std[x[len('(R) '):]])       # '(R) ' = a review copy
                    if x not in std: new['rv'] = 1
                    st.append(new); log.append(f'{g} essential {wk}: + "{x}"')
            n = L.days(P, wk) - len(st); assert n >= 0, (g, wk, 'too many days')
            t = W[wk]['t']['essential']; t['st'] = st; t['sup'] = n
            log.append(f'{g} essential {wk}: ' + ' | '.join(s['n'] for s in st) + f' (+{n} support)')
        for x, left in pool.items():
            for wk, s in left:
                assert x in OUT[g], ('a lesson would be dropped', g, wk, x)
                log.append(f'{g} essential {wk}: - "{s["n"]}"')


def not_a_review(P, log):
    for g, G in P['grades'].items():
        for tr in L.TRACKS:
            seen = set()
            for w in G['weeks']:
                for s in (L.T(w, tr) or {}).get('st', []):
                    if L.is_fixed(s) or not s.get('n'): continue
                    if s.get('rv') and s['n'] not in seen and not s['n'].startswith('Mixed review '):
                        del s['rv']; log.append(f'{g} {tr} {w["wk"]}: "{s["n"]}" is a new lesson, not a review')
                    seen.add(s['n'])


def save(text, m, D):
    """Write the calendar: index.html, its copy pacing.json, and schedule.json."""
    P = D['PACING']
    Pj = json.load(open(L.PJ, encoding='utf-8'))
    for g in P['grades']: Pj['grades'][g] = json.loads(json.dumps(P['grades'][g]))      # the copy follows the site
    blob = base64.b64encode(gzip.compress(json.dumps(D, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), 9, mtime=0)).decode()
    open(L.SITE, 'w', encoding='utf-8').write(text[:m.start(2)] + blob + text[m.end(2):])
    json.dump(Pj, open(L.PJ, 'w', encoding='utf-8'), ensure_ascii=False)
    import spaced
    json.dump(spaced.build_schedule(L.PJ), open(spaced.SCHEDULE, 'w', encoding='utf-8'), indent=0, ensure_ascii=False)


def main():
    dry = '--dry' in sys.argv
    text = open(L.SITE, encoding='utf-8').read(); m, D = L.load_site(text)
    log = []; P = D['PACING']
    if any(s.get('ad') for G in P['grades'].values() for w in G['weeks'] for t in w['t'].values() for s in t.get('st', [])):
        sys.exit('The lessons of pacing_priority.py are in the calendar, so this script is finished: change the weeks there.')
    g1_essential(P, log); first_steps_first(P, log); must_teach(P, log); not_a_review(P, log)
    print(len(log), 'changes'); print('\n'.join('  ' + x for x in log))
    if dry or not log: return
    save(text, m, D)


if __name__ == '__main__':
    main()
