"""Grade 3, batch g3d of goal_match: the wrong answers of the changed exit tickets."""
from kit import *
import g3_2
import g3_3
from g3_3 import GZ, poly, ln, tx, INK, RED, BLUE
from g3_2 import equal

D = {}
FILL = '#CBDDF2'

# ---------------------------------------------------------------- hundredths
D['g3-hundredths-as-fractions'] = [Q('38/100 is shaded. 50/100 = 5/10', '38/100; 5/10', [
    W('38/10', 'Thinks 1 square is a tenth', 'Called each small square a tenth. But the whole has **100** small squares.', 'The bottom number is all the squares: 100.', [
        S('Count all the squares', GZ(38, tens=10), '“10 in each column. 10, 20, 30 ... **100** squares.”'),
        S('Compare 1 tenth and 1 square', MM((GZ(10), '1/10'), (GZ(1), '1/100')), '“A column is 1 tenth. One small square is **1 hundredth**.”'),
        S('Name the shaded part', GZ(38, '38 of 100'), '“38 squares out of 100. **38/100**”')],
        ('A grid has 100 squares. 24 are shaded. What fraction?', '24/100', '24/10'), use='a hundred grid'),
    W('38/62', 'Shaded over not shaded', 'Put the white squares on the bottom: 100 − 38 = 62. The bottom number is **all** the squares.', 'The bottom number counts all the squares.', [
        S('Count the shaded squares', GZ(38, tens=3), '“3 full columns: 30. 8 more: **38**.”'),
        S('Write the bottom number', TB(['shaded', '38'], ['white', '62'], ['all', '100'], hi=[(2, None)]), '“38 and 62 make 100. The bottom is **all** of them.”'),
        S('Write the fraction', GZ(38, '38 of 100'), '“38 are shaded. **38/100**”')],
        ('100 squares, 45 are shaded. What fraction is shaded?', '45/100', '45/55'), use='a hundred grid'),
    W('50 tenths', 'Changed only the bottom', 'Kept the 50 on top. But 10 hundredths make only 1 tenth, so 50 hundredths make **5** tenths.', '10 hundredths make 1 tenth.', [
        S('Show 50 hundredths', GZ(50, '50 squares'), '“50 of the 100 squares are shaded.”'),
        S('Count the full columns', GZ(50, tens=5), '“Each column is 1 tenth. 1, 2, 3, 4, **5** columns.”'),
        S('Write the tenths', FR((5, 10, '5/10')), '“50 hundredths is **5 tenths**. 50/100 = 5/10”')],
        ('20 hundredths = how many tenths?', '2', '20'), use='a hundred grid')])]


# ---------------------------------------------------------------- hours, minutes, seconds
HRS = lambda n: BM([(60, '60', 'by'[i % 2]) for i in range(n)], top=f'{n * 60} minutes')
D['g3-hours-minutes-and-seconds'] = [Q('8 hours = 480 minutes', '480', [
    W('800', 'Used 100 minutes', 'Multiplied by 100: **8 × 100 = 800**. 1 hour is 60 minutes, not 100.', '1 hour is 60 minutes.', [
        S('Watch 1 hour', CK((12, 0), five=2), '“The long hand goes round once. That is **60** minutes.”'),
        S('Make 8 hours', HRS(8), '“8 hours is 8 groups of 60.”'),
        S('Multiply', E('8 × 6 = 48', '8 × 60 = **480**'), '“8 hours is **480** minutes.”')],
        ('3 hours = ? minutes', '180', '300'), use='a clock'),
    W('68', 'Added 60', 'Added: **8 + 60 = 68**. Each of the 8 hours has 60 minutes.', '8 hours is 8 groups of 60.', [
        S('Show 1 hour', BM([(60, '60', 'b'), (180, '', 'x')]), '“1 hour is 60 minutes. We have **8** hours.”'),
        S('Make 8 hours', HRS(8), '“60, 120, 180, 240, 300, 360, 420, **480**.”'),
        S('Multiply', E('8 × 60 = **480**'), '“8 hours is **480** minutes.”')],
        ('3 hours = ? minutes', '180', '63'), use='a clock')], short='8 hours'),
    g3_2.D['g3-hours-minutes-and-seconds'][1]]

D['g3-convert-between-analogue-and-digital-times'] = [Q('The clock shows 9:35 in the morning: 9:35 a.m.', '9:35 a.m.', [
    W('9:07', 'Read the 7 as 7 minutes', 'Read the number the minute hand points at, 7, as 7 minutes. The 7 means 35 minutes.', 'Count in 5s to the minute hand.', [
        S('Find the minute hand', CK((9, 35), hi='m'), '“The long hand shows minutes. It points at the 7.”'),
        S('Count in 5s', CK((9, 35), hi='m', five=1), '“Start at 12. 5, 10, 15, 20, 25, 30, **35**.”'),
        S('Write the time', E('**9:35** a.m.'), '“9 hours and 35 minutes. In the morning it is a.m.”')],
        ('Draw a clock at 4:40. What time is it?', '4:40', '4:08'), use='a paper clock'),
    W('10:35', 'Read the next hour', 'Saw the short hand near 10 and read 10. It has only gone past 9.', 'The hour is the number it has passed.', [
        S('Start at 9:00', CK((9, 0, '9:00'), hi='h'), '“At 9:00 the short hand points at the 9.”'),
        S('Move on 35 minutes', CK((9, 35), hi='h'), '“The short hand moves **past 9**. It is not at 10 yet.”'),
        S('Write the time', E('**9:35** a.m.'), '“The hour is still 9. It is **9:35** a.m.”')],
        ('Draw a clock at 2:45. What time is it?', '2:45', '3:45'), use='a paper clock'),
    W('9:35 p.m.', 'Mixed up a.m. and p.m.', 'Wrote p.m. for the morning. p.m. starts at 12 noon.', 'a.m. is before noon. p.m. is after noon.', [
        S('Read the clock', CK((9, 35, '9:35')), '“It is 9:35. Is it morning or evening? **Morning**.”'),
        S('Look at the day', NL(0, 24, 6, t=[(0, 'midnight'), (12, 'noon'), (24, 'midnight')], m=[(9 + 35 / 60, 'morning', 'r')]), '“Morning is before noon. Before noon is **a.m.**”'),
        S('Write the time', E('**9:35 a.m.**'), '“Morning: a.m. It is **9:35 a.m.**”')],
        ('We eat dinner at 7:10 in the evening. a.m. or p.m.?', 'p.m.', 'a.m.'), use='a paper clock')])]


# ---------------------------------------------------------------- polygons
OCT = [(48, 12), (156, 12), (201, 57), (201, 102), (156, 147), (48, 147), (3, 102), (3, 57)]
def octa(num=0, red=()):
    """The octagon of the exit slide; num = 1 numbers its sides, red = these sides are red."""
    s = poly(OCT, FILL, INK, 4)
    for i, (x, y) in enumerate(OCT):
        u, v = OCT[(i + 1) % 8]
        if i in red: s += ln(x, y, u, v, RED, 7)
        if num: a, b = (x + u) / 2, (y + v) / 2; s += tx(a + (102 - a) * .2, b + (79.5 - b) * .2 + 7, i + 1, 20)
    return SV(204, 160, s)
D['g3-polygons'] = [Q('8 sides, not all equal: an irregular octagon', 'octagon, irregular', [
    W('regular', 'Did not compare the sides', 'Thinks every octagon is regular. Regular means **all** sides and **all** angles are equal.', 'Regular: all sides equal, all angles equal.', [
        S('Count the sides', octa(1), '“Mark side 1. Count round: **8**. It is an octagon.”'),
        S('Compare 2 sides', octa(red=(0, 2)), '“Look at the red sides. Are they the same length? **No**.”'),
        S('Choose the word', E('not all equal', '**irregular**'), '“The sides are not all equal. It is an **irregular** octagon.”')],
        ('A rectangle is 6 cm long and 2 cm wide. Is it regular?', 'No, irregular', 'Yes, regular'), use='a strip of paper'),
    W('hexagon', 'Mixed up 6 and 8', 'Wrote the name for 6 sides. A shape with 8 sides is an octagon.', 'Hexagon: 6. Octagon: 8. Count the sides.', [
        S('Count the sides', octa(1), '“Mark side 1. Count round: **8** sides.”'),
        S('Match the names', SH(dict(t=6, l='hexagon: 6', c='y'), dict(t=8, l='octagon: 8', c='b')), '“6 sides is a hexagon. 8 sides is an **octagon**.”'),
        S('Write the name', E('8 sides', '**octagon**'), '“It has 8 sides. It is an **octagon**. It is irregular.”')],
        ('Draw a shape with 6 straight sides. What is its name?', 'hexagon', 'octagon'), use='craft sticks')], short='Name the shape'),
    {**g3_2.D['g3-polygons'][1], 'wrong': g3_2.D['g3-polygons'][1]['wrong'][:1]}]


# ---------------------------------------------------------------- triangles
TRI = MS([[0, 0], [100, 75], [0, 75]], ['5 cm', '4 cm', '3 cm'], sq=[2])
NAMES = lambda i: TB(['Equal sides', 'Name'], ['3', 'equilateral'], ['2', 'isosceles'], ['0', 'scalene'], h=1, z=20, hi=[(i, None)])
SIDES = LB(('1', 3, 'y', '3'), ('2', 4, 'g', '4'), ('3', 5, 'b', '5'))
D['g3-triangles'] = [Q('Sides 3, 4, 5 cm, right angle: right, scalene', 'right and scalene', [
    W('right', 'Looked only at the angle', 'Found the right angle and stopped. The sides give a **second** name.', '1 name for the angles, 1 for the sides.', [
        S('Find the square mark', TRI, '“The square mark is a right angle. Name 1 is **right**.”'),
        S('Compare the sides', SIDES, '“3, 4 and 5. Are any 2 equal? **No**.”'),
        S('Match the second name', NAMES(3), '“No equal sides: scalene. It is **right and scalene**.”')],
        ('Sides 6, 8 and 10 cm, 1 right angle. Give 2 names.', 'right and scalene', 'right'), use='craft sticks'),
    W('right and isosceles', 'Mixed up the side names', 'Wrote the name for 2 equal sides. Here all 3 sides are different.', '2 equal: isosceles. 0 equal: scalene.', [
        S('Look at the triangle', TRI, '“1 right angle: **right**. Now read the 3 lengths.”'),
        S('Compare the sides', SIDES, '“3, 4 and 5 are all different. **0** equal sides.”'),
        S('Match the name', NAMES(3), '“0 equal sides: scalene. It is **right and scalene**.”')],
        ('A triangle has sides 4, 6 and 7 cm. Name it by its sides.', 'scalene', 'isosceles'), use='craft sticks')], short='2 names'),
    g3_2.D['g3-triangles'][1]]


# ---------------------------------------------------------------- symmetry
CUT = [(10, 10), (101, 10), (101, 59), (150, 59), (150, 150), (59, 150), (59, 101), (10, 101)]
def cut(lines=(), flip=None, w=''):
    """The exit shape. lines: d (down), a, b (corner to corner); flip = the left half (d) folded over, dashed red."""
    s = poly(CUT, FILL, INK, 4)
    if flip: s += poly([(80, 10), (150, 10), (150, 101), (101, 101), (101, 150), (80, 150)], 'none', RED, 3.5, '7 5')
    for k in lines: s += ln(*{'d': (80, 0, 80, 160), 'a': (0, 0, 160, 160), 'b': (0, 160, 160, 0)}[k], RED if w == 'x' else BLUE, 4, '3 8')
    return SV(160, 160, s)
D['g3-lines-of-symmetry'] = [Q('2 lines of symmetry, both diagonal', '2 diagonal lines', [
    W('Drew a line down', 'Thinks the line goes down', 'Cut the shape down the middle. When we fold it there, the 2 halves do **not** match.', 'Fold it. Do the 2 halves match?', [
        S('Fold it down the middle', cut('d', flip=1), '“The red half does not land on the other half. **No** match.”'),
        S('Fold corner to corner', cut('a'), '“Now the 2 halves match. This is a **line of symmetry**.”'),
        S('Try the other corners', cut('ab'), '“These halves match too. There are **2** lines.”')],
        ('Fold a paper square corner to corner. Do the halves match?', 'yes', 'no'), use='a paper copy of the shape'),
    W('Drew 1 line', 'Stopped after 1 line', 'Found 1 line and stopped. The question asks for **all** the lines.', 'After 1 line, try the other folds.', [
        S('Start with 1 line', cut('a'), '“The halves match. Good. Is there **another** line?”'),
        S('Try the other 2 corners', cut('b'), '“Fold corner to corner the other way. The halves match.”'),
        S('Count the lines', cut('ab'), '“1, **2** lines of symmetry. Both are diagonal.”')],
        ('Draw a rectangle that is not a square. How many lines?', '2', '1'), use='a paper copy of the shape'),
    W('4 lines', 'Counted it like a square', 'A square has 4 lines. But this shape has 2 corners cut off, so 2 of the folds do not match.', 'Try every fold. Count only the matches.', [
        S('Look at a full square', SH(dict(t='square', c='y', sym=[0, 45, 90, 135])), '“A square has 4 lines. Is our shape a full square? (No)”'),
        S('Fold our shape down the middle', cut('d', flip=1), '“The halves do **not** match. Straight across does not match either.”'),
        S('Count the folds that match', cut('ab'), '“Only the 2 diagonal folds match: **2** lines.”')],
        ('Draw a rectangle that is not a square. How many lines?', '2', '4'), use='a paper copy of the shape')])]
