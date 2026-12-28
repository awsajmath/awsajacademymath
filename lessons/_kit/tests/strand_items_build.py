"""Build tests/strand_items.json (the strand-test items, Phase 3) from Claude Duet's Sheet export.

    python3 tests/strand_items_build.py        (from lessons/_kit)

Input   tests/strand_items_sheet.json  verbatim export of the Google Sheet "Strand test items (draft)" (7 tabs, 294 rows)
Fixes   FIX below: every change to the Sheet's row, with the reason (also listed in STRAND_ITEMS_REVIEW.md for Tim)
Render  tests/strand_render.py: the source lesson's picture helper call with the item's numbers
Output  tests/strand_items.json: one record per item (blank item, key, accept forms, CCSS, read-aloud line, source
        lesson and picture). Blank items and keys only: no student data.
Then the gate (tests/strand_check.py) runs on the result.
"""
import json, os, re, sys, io, contextlib

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if B not in sys.path: sys.path.insert(0, B)
from tests.strand_render import RENDER
from tests import strand_check as CK

SHEET = os.path.join(B, 'tests', 'strand_items_sheet.json')
OUT = os.path.join(B, 'tests', 'strand_items.json')
CODE = {'Multiplication, Division, Operations': 'MDO', 'Counting and Place Value': 'CPV', 'Addition and Subtraction': 'ADD',
        'Fractions, Decimals and Percentages': 'FDP', 'Measurement': 'MEA', 'Geometry': 'GEO', 'Statistics and Data': 'STA'}
FIELDS = ['grade', 'form', 'item', 'unit', 'ccss', 'prompt', 'answer', 'accept', 'kind', 'choices', 'picture', 'read_aloud',
          'role', 'source', 'source_problem', 'lesson_visual', 'changed_in_rework']
US_TITLE = [('Recognise', 'Recognize'), ('recognise', 'recognize'), ('kilometres', 'kilometers'), ('Millimetres', 'Millimeters'),
            ('millilitres', 'milliliters'), ('analogue', 'analog')]

# ---------------------------------------------------------------------------------------------------------------- fixes
# key -> dict(field=new value, ..., why=reason, flag=True when Tim should look again)
ABOVE = 'dropped the code(s) above the grade'
FIX = {
    # 27 Dec 2026: 4 Grade 5 questions were above the grade (triangle angles, the mean); swapped for Grade 5 skills
    'GEOG5A2': dict(ccss='5.G.B.3; 5.G.B.4', prompt='What do all rhombuses have?', answer='4 equal sides', accept='4 equal sides ; equal sides ; four equal sides', kind='choice', choices='4 equal sides ; 4 right angles', picture="The lesson picture without marks: quad('rhombus', marks=[]): one light blue rhombus, no marks and no letter", read_aloud='Look at the rhombus. What do all rhombuses have: 4 equal sides or 4 right angles?', source='g5-classify-two-dimensional-figures-in-a-hierarchy (Classify two-dimensional figures in a hierarchy)', lesson_visual='g5-classify-two-dimensional-figures-in-a-hierarchy, Extra Practice 2; defs/g5_classify_two_dimensional_figures.py, quad(): one quadrilateral with its marks', source_problem='Extra Practice 2', role="Core of the grade's units: a property that every shape in the group has", changed_in_rework='Swapped 27 Dec: the missing angle of a triangle is Grade 8 work (8.G.A.5)', why='Swapped 27 Dec: the missing angle of a triangle is Grade 8 work (8.G.A.5)'),
    'GEOG5B2': dict(ccss='5.G.B.3; 5.G.B.4', prompt='What do all rectangles have?', answer='4 right angles', accept='4 right angles ; right angles ; four right angles', kind='choice', choices='4 equal sides ; 4 right angles', picture="The lesson picture without marks: quad('rectangle', marks=[]): one light blue rectangle, no marks and no letter", read_aloud='Look at the rectangle. What do all rectangles have: 4 equal sides or 4 right angles?', source='g5-classify-two-dimensional-figures-in-a-hierarchy (Classify two-dimensional figures in a hierarchy)', lesson_visual='g5-classify-two-dimensional-figures-in-a-hierarchy, Extra Practice 2; defs/g5_classify_two_dimensional_figures.py, quad(): one quadrilateral with its marks', source_problem='Extra Practice 2', role="Core of the grade's units: a property that every shape in the group has", changed_in_rework='Swapped 27 Dec: the missing angle of a triangle is Grade 8 work (8.G.A.5)', why='Swapped 27 Dec: the missing angle of a triangle is Grade 8 work (8.G.A.5)'),
    'STAG5A3': dict(ccss='5.MD.B.2', prompt='Find the total water in the 1/2-liter cups.', answer='3 liters', accept='3 liters ; 3 ; 3 L ; 3L ; 3 l ; 3l ; 3 liter ; three ; three liters', kind='measure', choices='', picture="A line plot from 0 to 1 in fourths, Water in cups (liters): 2 X's above 1/4, 6 above 1/2, 3 above 3/4, 1 above 1 (the lesson's fplot)", read_aloud="Look at the line plot. Each X is 1 cup. Find the X's above one half. How many liters of water are in all the one-half-liter cups?", source='g5-fraction-line-plots (Fraction line plots)', lesson_visual='g5-fraction-line-plots, Extra Practice 3; defs/g5_fraction_line_plots.py, fplot(): a number line with a blue X for each piece of data', source_problem='Extra Practice 3', role="Core of the grade's units: a line plot in fractions, and a total from it", changed_in_rework='Swapped 27 Dec: the mean is Grade 6 work (6.SP.A.3)', why='Swapped 27 Dec: the mean is Grade 6 work (6.SP.A.3)'),
    'STAG5B3': dict(ccss='5.MD.B.2', prompt='Find the total milk in the 1/2-liter bottles.', answer='2 liters', accept='2 liters ; 2 ; 2 L ; 2L ; 2 l ; 2l ; 2 liter ; two ; two liters', kind='measure', choices='', picture="A line plot from 0 to 1 in fourths, Milk in bottles (liters): 3 X's above 1/4, 4 above 1/2, 1 above 3/4, 2 above 1 (the lesson's fplot)", read_aloud="Look at the line plot. Each X is 1 bottle. Find the X's above one half. How many liters of milk are in all the one-half-liter bottles?", source='g5-fraction-line-plots (Fraction line plots)', lesson_visual='g5-fraction-line-plots, Extra Practice 3; defs/g5_fraction_line_plots.py, fplot(): a number line with a blue X for each piece of data', source_problem='Extra Practice 3', role="Core of the grade's units: a line plot in fractions, and a total from it", changed_in_rework='Swapped 27 Dec: the mean is Grade 6 work (6.SP.A.3)', why='Swapped 27 Dec: the mean is Grade 6 work (6.SP.A.3)'),
    # Multiplication, Division, Operations
    'MDOKA1': dict(ccss='K.CC.A.1', why=ABOVE + ' (2.NBT.A.2)'), 'MDOKB1': dict(ccss='K.CC.A.1', why=ABOVE + ' (2.NBT.A.2)'),
    'MDOKA2': dict(ccss='K.CC.A.1', why=ABOVE + ' (2.NBT.A.2)'), 'MDOKB2': dict(ccss='K.CC.A.1', why=ABOVE + ' (2.NBT.A.2)'),
    'MDOKA3': dict(ccss='K.OA.A.1', why=ABOVE + ' (1.OA.C.6)'), 'MDOKB3': dict(ccss='K.OA.A.1', why=ABOVE + ' (1.OA.C.6)'),
    **{f'MDOG1{f}{n}': dict(ccss='1.OA.C.6', ccss_note='nearest G1 code (the Sheet\'s codes were all above G1)',
                            why='all three Sheet codes (2.OA.C.3, 3.OA.A.1, 3.OA.A.2) are above G1 and the G1.OA.2 unit has no code; '
                                '1.OA.C.6 (add and subtract within 20, doubles): decided by the curriculum lead')
       for f in 'AB' for n in (1, 2, 3)},
    'MDOG2A2': dict(ccss='2.OA.C.4', why=ABOVE + ' (3.OA.A.1, 3.OA.C.7)'), 'MDOG2B2': dict(ccss='2.OA.C.4', why=ABOVE + ' (3.OA.A.1, 3.OA.C.7)'),
    **{f'MDOG2{f}3': dict(ccss='2.NBT.A.2', prompt=f'Use the ten frames to find how many {n} tens are.',
                          read_aloud=f'Each counter is 10. There are {n} tens. How many is that?',
                          why=ABOVE + ' (3.NBT.A.3); "x 10" is not G2 work: the item asks to count tens (2.NBT.A.2, count by 10s; curriculum lead, 29 Nov)')
       for f, n in (('A', 13), ('B', 21))},
    'MDOG4A1': dict(ccss='4.NBT.B.5', why='multiplying by a multiple of 10 is 4.NBT.B.5, not 4.OA.B.4 (curriculum lead, 29 Nov)'),
    'MDOG4B1': dict(ccss='4.NBT.B.5', why='multiplying by a multiple of 10 is 4.NBT.B.5, not 4.OA.B.4 (curriculum lead, 29 Nov)'),
    'STAG4A1': dict(ccss='3.MD.B.3', why='reading a table is 3.MD.B.3 (the prerequisite step), not 4.OA.A.3 (curriculum lead, 29 Nov)'),
    'STAG4B1': dict(ccss='3.MD.B.3', why='reading a table is 3.MD.B.3 (the prerequisite step), not 4.OA.A.3 (curriculum lead, 29 Nov)'),
    'MDOG3A1': dict(ccss='3.OA.C.7', why=ABOVE + ' (4.OA.B.4)'), 'MDOG3B1': dict(ccss='3.OA.C.7', why=ABOVE + ' (4.OA.B.4)'),
    'STAG1B3': dict(prompt='Find how many more children like yellow than red.', why='"how many more like yellow" had no subject; parallel to Form A'),
    'MDOG3A3': dict(prompt='Find how many eggs are left from 4 boxes of 7 after 5 are used.',
                    why='prompt was 15 words; 14 words keep the boxes of eggs (the online Form has no read-aloud line, and the bar only shows 4 × 7)'),
    'MDOG3B3': dict(prompt='Find how many apples are left from 3 bags of 8 after 6 are eaten.',
                    why='prompt was 15 words; 14 words keep the bags of apples (the online Form has no read-aloud line, and the bar only shows 3 × 8)'),
    'MDOG4A3': dict(prompt='Divide 437 by 3 and write the remainder.', answer='145 r 2',
                    accept='145 r 2 ; 145 r2 ; 145r2 ; 145 R 2 ; 145 R2 ; 145R2 ; 145 remainder 2',
                    picture="B('437', 3): short division bus stop, 437 inside, 3 outside, answer boxes and a remainder box",
                    read_aloud='437 divided by 3. Use short division. Write the answer and the remainder.',
                    source_problem='We Do 4', role="Core of the grade's units: division with a remainder (3-digit by 1-digit)", flag=True,
                    why="Duet's flag: the 4-digit bus stop (3,659 ÷ 4) is replaced by a 3-digit one from the same lesson "
                        "(We Do 4 is 254 ÷ 8 on the same bus-stop picture); 4.NBT.B.6 needs no more than this for a placement item"),
    'MDOG4B3': dict(prompt='Divide 586 by 4 and write the remainder.', answer='146 r 2',
                    accept='146 r 2 ; 146 r2 ; 146r2 ; 146 R 2 ; 146 R2 ; 146R2 ; 146 remainder 2',
                    picture="B('586', 4): short division bus stop, 586 inside, 4 outside, answer boxes and a remainder box",
                    read_aloud='586 divided by 4. Use short division. Write the answer and the remainder.',
                    source_problem='We Do 4', role="Core of the grade's units: division with a remainder (3-digit by 1-digit)", flag=True,
                    why="parallel to Form A: 3-digit by 1-digit with a remainder on the lesson's bus stop (was 5,243 ÷ 3)"),
    # Counting and Place Value
    'CPVKA3': dict(ccss='K.CC.C.7', why=ABOVE + ' (1.NBT.B.3)'), 'CPVKB3': dict(ccss='K.CC.C.7', why=ABOVE + ' (1.NBT.B.3)'),
    'CPVG1A1': dict(ccss='1.NBT.A.1', prompt='Count in 10s to find the missing number.',
                    read_aloud='Count in 10s with me. 20, 30, 40. What number goes where the question mark is?',
                    why=ABOVE + ' (2.MD.B.6); the empty box in the track is now a "?" (no answer box inside a picture: the '
                        'curriculum lead, 28 Nov), so the prompt and the read-aloud line say "missing number" / "question mark"'),
    'CPVG1B1': dict(ccss='1.NBT.A.1', prompt='Count in 10s to find the missing number.',
                    read_aloud='Count in 10s with me. 50, 60, 70. What number goes where the question mark is?',
                    why=ABOVE + ' (2.MD.B.6); the empty box in the track is now a "?" (as Form A)'),
    'FDPG3A3': dict(prompt='Write the missing fraction at the question mark.',
                    read_aloud='The number line goes from 0 to 2. Each whole is split into thirds. Write the missing fraction at the question mark.',
                    why='the write-in box on the number line is now a "?" (no answer box inside a picture); the answer box is under the picture'),
    'FDPG3B3': dict(prompt='Write the missing fraction at the question mark.',
                    read_aloud='The number line goes from 0 to 2. Each whole is split into quarters. Write the missing fraction at the question mark.',
                    why='as Form A (the box on the number line is now a "?")'),
    # Addition and Subtraction
    'ADDG4A3': dict(prompt='Find the books left: 1,250 books, 380 lent, then 415 lent.', why='prompt was 17 words in one long sentence'),
    'ADDG4B3': dict(prompt='Find the eggs left: 2,340 eggs, 1,125 sold, then 460 sold.', why='prompt was 17 words in one long sentence'),
    'ADDG5A2': dict(ccss_note='G5 has no whole-number add and subtract standard (Strand Map note)', prompt='Find the money left: get QR 14,375 and QR 8,650, spend QR 16,000.', kind='money',
                    accept='7,025 ; 7025 ; 7 025 ; QR 7,025 ; QR 7025 ; 7,025 QR ; 7025 QR ; seven thousand twenty-five ; seven thousand and twenty-five',
                    why='prompt was 19 words; kind money (a QR answer); accept adds "7,025 QR" and "7025 QR" (the word forms are kept)'),
    'ADDG5B2': dict(ccss_note='G5 has no whole-number add and subtract standard (Strand Map note)', prompt='Find the money left: get QR 11,860 and QR 9,540, spend QR 13,500.', kind='money',
                    accept='7,900 ; 7900 ; 7 900 ; QR 7,900 ; QR 7900 ; 7,900 QR ; 7900 QR ; seven thousand nine hundred',
                    why='prompt was 19 words; kind money (a QR answer); accept adds "7,900 QR" and "7900 QR" (the word form is kept)'),
    'ADDG5A1': dict(ccss_note='G5 has no whole-number add and subtract standard (Strand Map note)'),
    'ADDG5B1': dict(ccss_note='G5 has no whole-number add and subtract standard (Strand Map note)'),
    'GEOG1A3': dict(ccss_note='no G1 code for turns'), 'GEOG1B3': dict(ccss_note='no G1 code for turns'),
    'FDPG1A1': dict(prompt='Circle yes or no: are the 4 parts equal?', why='two sentences in the prompt'),
    'FDPG1B1': dict(prompt='Circle yes or no: are the 4 parts equal?', why='two sentences in the prompt'),
    # Fractions, Decimals and Percentages
    **{k: dict(ccss='K.G.B.6', ccss_note='readiness for 1.G.A.3: no K standard covers halves',
               why='1.G.A.3 is above K and CCSS has no K fractions; K.G.B.6 (compose shapes: two halves make the whole) with '
                   'the note "readiness for 1.G.A.3": decided by the curriculum lead (K fractions kept)')
       for k in ('FDPKA1', 'FDPKA3', 'FDPKB1', 'FDPKB3')},
    'FDPKA2': dict(ccss='K.OA.A.3', ccss_note='readiness for 1.G.A.3: no K standard covers halves',
                   why='the Sheet had no CCSS ("None in CCSS"); K.OA.A.3 (decompose 10 into pairs) fits half of 10, with the note '
                       '"readiness for 1.G.A.3": decided by the curriculum lead'),
    'FDPKB2': dict(ccss='K.OA.A.3', ccss_note='readiness for 1.G.A.3: no K standard covers halves',
                   prompt='Share 8 cookies into 2 groups.', answer='4', accept='4 ; four ; 4 cookies ; 4cookies',
                   picture="8 cookies in 2 rows on the left, an arrow, 2 empty plates on the right; frame: Half of 8 is ___.",
                   read_aloud='Here are 8 cookies. Share them into 2 equal groups. Half of 8 is how many?',
                   why='no CCSS on the Sheet; K.OA.A.3 is within 10, so 12 cookies became 8 (Form A has 10); code decided by the curriculum lead'),
    'FDPG3A2': dict(ccss='3.NF.A.3.B', why=ABOVE + ' (4.NF.A.1)'), 'FDPG3B2': dict(ccss='3.NF.A.3.B', why=ABOVE + ' (4.NF.A.1)'),
    'FDPG4A3': dict(ccss='4.NF.C.7', why=ABOVE + ' (5.NBT.A.3)'), 'FDPG4B3': dict(ccss='4.NF.C.7', why=ABOVE + ' (5.NBT.A.3)'),
    # Measurement
    'MEAKA3': dict(ccss='K.MD.A.2', unit='K.MD.2', prompt='Choose the container that holds more.', answer='B',
                   accept='B ; b ; the bucket ; bucket', kind='choice', choices='A ; B',
                   picture="holds_row([('mug', 3, 'A'), ('bucket', 6, 'B')]): a mug (3 cups) and a bucket (6 cups), letters A and B",
                   read_aloud='Look at A and B. Count the cups each one holds. Which one holds more, A or B?',
                   role="Core of the grade's units: compare capacity", source='k-compare-capacity (Compare capacity)',
                   source_problem='You Do 1', flag=True,
                   lesson_visual="k-compare-capacity, You Do 1; defs/k_compare_capacity.py, holds_row([(\"glass\", 2, \"A\"), (\"jug\", 5, \"B\")]): two containers with the cups each holds, letters A and B",
                   why='the days of the week lesson has no CCSS and K.MD.4 has no code in units.json; replaced by the K '
                       'capacity lesson (K.MD.A.2), a third kind of measure beside mass (item 1) and length (item 2)'),
    'MEAKB3': dict(ccss='K.MD.A.2', unit='K.MD.2', prompt='Choose the container that holds more.', answer='A',
                   accept='A ; a ; the pot ; pot', kind='choice', choices='A ; B',
                   picture="holds_row([('pot', 5, 'A'), ('glass', 2, 'B')]): a pot (5 cups) and a glass (2 cups), letters A and B",
                   read_aloud='Look at A and B. Count the cups each one holds. Which one holds more, A or B?',
                   role="Core of the grade's units: compare capacity", source='k-compare-capacity (Compare capacity)',
                   source_problem='You Do 1', flag=True,
                   lesson_visual="k-compare-capacity, You Do 1; defs/k_compare_capacity.py, holds_row([(\"glass\", 2, \"A\"), (\"jug\", 5, \"B\")]): two containers with the cups each holds, letters A and B",
                   why='parallel to Form A (capacity replaces days of the week)'),
    'MEAG1A1': dict(ccss='1.MD.A.2', why='1.MD.A.1 is ordering and 2.MD.A.4 is above G1; length as a count of units is 1.MD.A.2'),
    'MEAG1B1': dict(ccss='1.MD.A.2', why='1.MD.A.1 is ordering and 2.MD.A.4 is above G1; length as a count of units is 1.MD.A.2'),
    'MEAG1A3': dict(ccss='1.MD.A.1', unit='G1.MD.2', prompt='Order the towers, starting with the tallest.', answer='B, C, A',
                    accept='B, C, A ; B C A ; BCA ; B,C,A ; b, c, a ; b c a ; bca', kind='text', choices='',
                    picture="towers([5, 9, 7]): three cube towers A, B and C on one line (5, 9 and 7 cubes); 3 letter boxes",
                    read_aloud='Look at towers A, B and C. Write the letters in order. Start with the tallest.',
                    role="Core of the grade's units: order three lengths", source='g1-order-lengths-and-heights (Order lengths and heights)',
                    source_problem='I Do 3', flag=True,
                    lesson_visual="g1-order-lengths-and-heights, I Do 3; defs/g1_order_lengths_and_heights.py, towers([6, 8, 5]) with LET(): three lettered cube towers, 3 letter boxes",
                    why='the temperature lesson has no CCSS; replaced by the G1 order-lengths lesson (1.MD.A.1)'),
    'MEAG1B3': dict(ccss='1.MD.A.1', unit='G1.MD.2', prompt='Order the towers, starting with the tallest.', answer='A, C, B',
                    accept='A, C, B ; A C B ; ACB ; A,C,B ; a, c, b ; a c b ; acb', kind='text', choices='',
                    picture="towers([8, 4, 6]): three cube towers A, B and C on one line (8, 4 and 6 cubes); 3 letter boxes",
                    read_aloud='Look at towers A, B and C. Write the letters in order. Start with the tallest.',
                    role="Core of the grade's units: order three lengths", source='g1-order-lengths-and-heights (Order lengths and heights)',
                    source_problem='I Do 3', flag=True,
                    lesson_visual="g1-order-lengths-and-heights, I Do 3; defs/g1_order_lengths_and_heights.py, towers([6, 8, 5]) with LET(): three lettered cube towers, 3 letter boxes",
                    why='parallel to Form A (temperature replaced)'),
    'MEAG2A1': dict(ccss='2.MD.A.1', why='2.MD.D.9 is line plots; measuring with a ruler is 2.MD.A.1 (a G2 Measurement unit code)'),
    'MEAG2B1': dict(ccss='2.MD.A.1', why='2.MD.D.9 is line plots; measuring with a ruler is 2.MD.A.1 (a G2 Measurement unit code)'),
    'MEAG4A1': dict(ccss='4.MD.A.3', why='dropped the G3 code 3.MD.C.7 (the item is on-grade 4.MD.A.3)'),
    'MEAG4B1': dict(ccss='4.MD.A.3', why='dropped the G3 code 3.MD.C.7 (the item is on-grade 4.MD.A.3)'),
    'MEAG5A3': dict(ccss='5.MD.A.1', why='dropped the G4 code 4.MD.A.1 (the item is on-grade 5.MD.A.1)'),
    'MEAG5B3': dict(ccss='5.MD.A.1', why='dropped the G4 code 4.MD.A.1 (the item is on-grade 5.MD.A.1)'),
}
NOTE = {   # flagged for Tim without a change
    'CPVG3A1': 'prerequisite item coded 2.NBT.A.1 and 2.NBT.A.3 (the G3 lesson\'s own codes): below grade by design',
    'ADDG5A1': 'G5 has no whole-number add/subtract standard: coded 4.NBT.B.4 (the source lesson\'s code), as the Strand Map note says',
    'ADDG5A2': 'G5 has no whole-number add/subtract standard: coded 4.NBT.B.4 (the source lesson\'s code), as the Strand Map note says',
    'GEOG1A3': 'turns are coded K.G.A.1 (the lesson\'s own code); there is no G1 code for turns, and the G1.G.3 unit has none in units.json',
    'MDOPKA3': 'PK doubles: K.OA.A.1 is the lesson\'s code (readiness)',
}
FLAGGED_DUET = {
    'MDOG4A3': "Duet's flag: G4 division item 3 was a 4-digit bus stop with a remainder",
    'MDOG4B3': "Duet's flag: G4 division item 3 was a 4-digit bus stop with a remainder",
}
NO_NUMBER = {   # PK items with no number to change (Tim: a reordered or re-pictured copy of the lesson problem)
    'MEAPKA2': 'balance: pans swapped', 'MEAPKB2': 'balance: pans swapped', 'GEOPKA1': 'match the shape: new framed target',
    'GEOPKB1': 'match the shape: new framed target', 'GEOPKA2': 'a triangle always has 3 sides: picture reused',
    'GEOPKB2': 'a square always has 4 sides: picture reused', 'GEOPKA3': 'position: on in place of under',
    'GEOPKB3': 'position: next to in place of under', 'STAPKA1': 'match row: new order', 'STAPKB1': 'match row: new order',
    'STAPKA2': 'odd one out: new order', 'STAPKB2': 'odd one out: 5 ducks and a ball',
}


# The Google Form version (curriculum lead, 28 Nov): a "Draw" / "Shade" / "Use" prompt or a paper sentence frame
# becomes a real question with one typed answer that tests the same skill with the item's own numbers. key -> dict(
# form_prompt, and kind / choices / answer / accept only when the Form question needs them). The picture stays the Form
# image; help = the read-aloud line. A "Circle" prompt on a choice item reads "Choose" on the Form.
FORM = {
    'MDOPKA2': dict(form_prompt='There are 6 cookies and 2 plates. How many cookies go on each plate?'),
    'MDOPKB2': dict(form_prompt='There are 4 strawberries and 2 children. How many strawberries does each child get?'),
    'MDOKA3': dict(form_prompt='There are 6 counters. How many counters will there be after you draw 6 more?'),
    'MDOKB3': dict(form_prompt='There are 3 counters. How many counters will there be after you draw 3 more?'),
    'MDOG2A3': dict(form_prompt='Each counter is worth 10. There are 13 counters. What is 13 × 10?'),
    'MDOG2B3': dict(form_prompt='Each counter is worth 10. There are 21 counters. What is 21 × 10?'),
    'ADDKA3': dict(form_prompt='Start at 8 on the number line. Jump back 6. What number do you land on?'),
    'ADDKB3': dict(form_prompt='Start at 9 on the number line. Jump back 6. What number do you land on?'),
    'ADDG1A2': dict(form_prompt='The picture shows 39 and 25 in tens and ones. What is 39 + 25?'),
    'ADDG1B2': dict(form_prompt='The picture shows 47 and 36 in tens and ones. What is 47 + 36?'),
    'ADDG3A3': dict(form_prompt='Omar says 487 + 312 = 699. Round each number to the nearest 100. Does his answer make sense?'),
    'ADDG3B3': dict(form_prompt='Omar says 296 + 405 = 601. Round each number to the nearest 100. Does his answer make sense?'),
    'FDPPKA2': dict(form_prompt='Share 12 buttons equally between 2 teddies. How many buttons does each teddy get?'),
    'FDPPKB2': dict(form_prompt='Share 12 cookies equally between 3 teddies. How many cookies does each teddy get?'),
    'FDPPKA3': dict(form_prompt='Look at the 2 plates. Are they fair (the same on each plate)?'),
    'FDPPKB3': dict(form_prompt='Look at the 2 plates. Are they fair (the same on each plate)?'),
    'FDPKA2': dict(form_prompt='Share 10 cookies into 2 equal groups. How many cookies are in each group?'),
    'FDPKB2': dict(form_prompt='Share 8 cookies into 2 equal groups. How many cookies are in each group?'),
    'FDPG2A2': dict(form_prompt='The bar has 3 equal parts and 2 are shaded. How many more thirds do you shade to make 1 whole?'),
    'FDPG2B2': dict(form_prompt='The bar has 4 equal parts and 3 are shaded. How many more quarters do you shade to make 1 whole?'),
}


def split(s, sep=r'\s*;\s*'):
    return [x for x in re.split(sep, s.strip()) if x] if s else []


def build():
    raw = json.load(open(SHEET, encoding='utf-8'))
    items, changes = [], []
    with contextlib.redirect_stderr(io.StringIO()):
        import lessons  # noqa: F401  (every def module)
    from tests import tracks as T
    for strand, rows in raw['tabs'].items():
        code = CODE[strand]
        for row in rows:
            r = dict(zip(FIELDS, row))
            key = f'{code}{r["grade"]}{r["form"]}{r["item"]}'
            fx = FIX.get(key, {})
            for k, v in fx.items():
                if k in ('why', 'flag', 'ccss_note'): continue
                if r.get(k) != v: changes.append(dict(key=key, field=k, old=r.get(k), new=v))
                r[k] = v
            slug, title = re.match(r'(\S+) \((.*)\)$', r['source']).groups()
            mod = re.search(r'defs/(\w+)\.py', r['lesson_visual']).group(1)
            M = sys.modules['defs.' + mod]
            for a, b in US_TITLE: title = title.replace(a, b)
            acc = split(r['accept'])
            for form in sorted(CK.comma_forms(r['answer'])):
                if form not in acc: acc.append(form); changes.append(dict(key=key, field='accept', old=r['accept'], new=f'+ {form}'))
            it = dict(id=f'{code}-{r["grade"]}-{r["form"]}{r["item"]}', key=key, strand=strand,
                      strand_slug=next(s['slug'] for s in json.load(open(os.path.join(B, 'strands', 'units.json'), encoding='utf-8'))['strands'] if s['name'] == strand),
                      grade=r['grade'], form=r['form'], item=int(r['item']), unit=r['unit'],
                      ccss=split(r['ccss'], r'\s*[;,]\s*'), prompt=r['prompt'], answer=r['answer'], accept=acc, kind=r['kind'],
                      choices=split(r['choices']), picture=r['picture'], read_aloud=r['read_aloud'], role=r['role'],
                      source_lesson=slug, source_title=title, source_problem=r['source_problem'], def_module=mod,
                      lesson_id=M.L.get('id'), lesson_url=f'../../{T.lesson_slug(M.L)}/', lesson_visual=r['lesson_visual'],
                      changed_in_rework=r['changed_in_rework'], render=RENDER[key])
            if fx.get('ccss_note'): it['ccss_note'] = fx['ccss_note']
            fm = FORM.get(key, {})
            fp = fm.get('form_prompt') or it['prompt']
            if 'form_prompt' not in fm and it['kind'] == 'choice': fp = re.sub(r'^Circle\b', 'Choose', fp)
            it['gform'] = dict(prompt=fp, help=it['read_aloud'], rephrased='form_prompt' in fm)
            rv = []
            if fx.get('why'): rv.append(dict(change=fx['why'], flag=bool(fx.get('flag'))))
            if key in NOTE: rv.append(dict(change=NOTE[key], flag=True, note=True))
            if key in FLAGGED_DUET: rv.append(dict(change=FLAGGED_DUET[key], flag=True, duet=True))
            if key in NO_NUMBER: rv.append(dict(change='PK item with no number to change: ' + NO_NUMBER[key], flag=False))
            if rv: it['review'] = rv
            items.append(it)
    return raw, items, changes


def picture_check(items):
    import svg as _svg
    ok = {}
    for it in items:
        R = it['render']
        M = sys.modules['defs.' + (R.get('mod') or it['def_module'])]
        ns = dict(vars(M)); ns.setdefault('svg', _svg)
        try:
            if R.get('pre'): exec(R['pre'], ns)
            if R.get('svg'):
                s = eval(R['svg'], ns)
                assert isinstance(s, str) and '<svg' in s, 'not an svg'
            ok[it['key']] = True
        except Exception as e:
            ok[it['key']] = f'{type(e).__name__}: {e}'
    return ok


def main():
    raw, items, changes = build()
    # a replaced item names its new source module
    for it in items:
        if it['render'].get('mod'): it['def_module'] = it['render']['mod']
    pics = picture_check(items)
    F = CK.check(items, picture_ok=pics)
    data = dict(about='Strand-test items (Phase 3, HANDOFF_STREAMS 5.1-5.2): 7 strands x PK..G5 x Forms A and B (alternated unit by unit) x 3 '
                      'items. Imported from the Google Sheet "Strand test items (draft)" (Claude Duet, 28 Nov; verbatim export in '
                      'strand_items_sheet.json) with the fixes in strand_items_build.py FIX (listed in STRAND_ITEMS_REVIEW.md). '
                      'Every item is a real lesson problem with that lesson\'s picture (render: the helper call, evaluated in the '
                      'source def module). Blank items and keys only: no student data.',
                generated='2026-11-28', count=len(items), gate=CK.summary(F),
                normalize=['strip', 'lowercase', 'collapse_spaces', 'remove_commas_in_numbers'],
                items=items)
    json.dump(data, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(dict(changes=changes, findings=F), open(os.path.join(B, 'tests', '.strand_build_log.json'), 'w'), ensure_ascii=False, indent=1)
    for f in F:
        if f['level'] == 'FAIL': print(f"FAIL {f['rule']:<9} {f['where']:<16} {f['msg']}")
    print(f'{len(items)} items, {len(changes)} field changes, gate: {CK.summary(F)}; wrote {OUT}')
    return 1 if any(f['level'] == 'FAIL' for f in F) else 0


if __name__ == '__main__':
    os.chdir(B)
    sys.exit(main())
