"""Grade 5: the exit questions that changed in the goal check, batch g5g."""
from kit import *
import g5_1, g5_2, g5_3, g5_4
from g5_1 import DP, SHIFT
from g5_2 import RH, SQR
from g5_3 import CIR
from g5_4 import CGRID, TRI, TRO, XM

D = {}

# ---- circles
D['g5-circles'] = [Q('Line A is a radius. Line B is 18 cm', 'radius, 18 cm', [
    W('diameter', 'Mixed up the 2 names', 'Called line A a diameter. Line A stops at the **center**, so it is a radius.', 'Center to edge is a radius.', [
        S('Trace line A', CIR(r='A'), '“Line A starts at the center. It stops at the edge.”'),
        S('Trace a diameter', CIR(d='B'), '“A **diameter** goes edge to edge, through the center.”'),
        S('Name line A', CIR(r='radius'), '“Center to edge: line A is a **radius**.”')],
        ('A line goes from the center to the edge. What is it?', 'a radius', 'a diameter'), show=2, use='a paper circle to fold'),
    W('4.5', 'Halved the radius', 'Halved: **9 ÷ 2 = 4.5**. Line B is longer than line A, so we double.', 'Line B is 2 radii. Double 9.', [
        S('Trace line A', CIR(r='9 cm'), '“From the center to the edge: **9 cm**.”'),
        S('Go all the way across', CIR(two=('9', '9')), '“Line B is 2 radii. 9 and 9.”'),
        S('Double it', CIR(d='18 cm'), '“9 + 9 = 18. Line B is **18 cm**.”')],
        ('The radius of a circle is 6 cm. Find the diameter.', '12 cm', '3 cm'), use='a paper circle to fold')], short='Lines A and B'), g5_3.D['g5-circles'][1]]

# ---- draw shapes
D['g5-draw-shapes-accurately'] = [g5_3.D['g5-draw-shapes-accurately'][0], Q('Draw a rectangle 7 squares by 3 squares', '7 by 3 rectangle', [
    W('Drew 6 by 2', 'Counted the lines', 'Counted 7 lines and 3 lines. 7 lines have only **6 squares** between them.', 'Count the squares, not the lines.', [
        S('Count the squares across', SQ('bbbbbbb', num=1), '“Touch each square: 1, 2, 3, 4, 5, 6, **7**.”'),
        S('Count the rows', A(3, 7, sq=1, by='r', s=1), '“1 row, 2 rows, **3 rows**.”'),
        S('Draw around the squares', A(3, 7, sq=1, lb=1), '“The rectangle is **7 squares long and 3 squares wide**.”')],
        ('Draw a rectangle 5 squares long and 4 squares wide.', '5 by 4 rectangle', '4 by 3 rectangle'), use='squared paper and a ruler'),
    W('Drew 4 by 3', 'Took the 3 away from 7', 'Drew 7 − 3 = 4 squares across. 7 is the length of the whole long side.', 'All 7 squares go along the long side.', [
        S('Read the 2 numbers', TB(['long', 'wide'], ['7', '3'], h=1, z=34), '“7 squares long. 3 squares wide.”'),
        S('Draw the long side', SQ('bbbbbbb', num=1), '“The long side is **7 squares**. We do not take 3 away.”'),
        S('Draw 3 rows', A(3, 7, sq=1, lb=1), '“**7 squares long and 3 squares wide**.”')],
        ('Draw a rectangle 6 squares long and 2 squares wide.', '6 by 2 rectangle', '4 by 2 rectangle'), use='squared paper and a ruler')], short='The rectangle')]

# ---- nets
NA, NB, NC = ('b b ', 'bbbb'), ('bbb  ', '  bbb'), ('  b ', 'bbbb', 'b   ')
def sqnet(cells, **o):
    """squares and rectangles at (x, y, w, h, color, word)"""
    X = max(c[0] + c[2] for c in cells); Y = max(c[1] + c[3] for c in cells); z = 40; s = ''
    for x, y, w, h, f, t in cells:
        s += f"<rect x='{4 + x * z:g}' y='{4 + y * z:g}' width='{w * z:g}' height='{h * z:g}' fill='{f}' stroke='#1c1c1c' stroke-width='3'/>"
        if t: s += f"<text x='{4 + (x + w / 2) * z:g}' y='{12 + (y + h / 2) * z:g}' font-size='24' text-anchor='middle' font-family='Andika,Lexend,sans-serif' font-weight='700' fill='#1c1c1c'>{t}</text>"
    return SV(X * z + 8, Y * z + 8, s)
BL, YE, RE = '#CFE3F7', '#FFE08A', '#F6B7B7'
def netA(t=('', ''), c=BL): return sqnet([(0, 0, 1, 1, c, t[0]), (2, 0, 1, 1, c, t[1])] + [(i, 1, 1, 1, BL, '') for i in range(4)])
def netC(c=BL, t=('', '')): return sqnet([(2, 0, 1, 1, c, t[0]), (0, 2, 1, 1, c, t[1])] + [(i, 1, 1, 1, BL, '') for i in range(4)])
def netB(num=0): return sqnet([(i, 0, 1, 1, BL, str(i + 1) if num else '') for i in range(3)] + [(i + 2, 1, 1, 1, BL, str(i + 4) if num else '') for i in range(3)])
def box(num=0, c=YE): return sqnet([(1, i, 3, 1, BL, str(i + 1) if num else '') for i in range(4)] + [(0, 1, 1, 1, c, '5' if num else ''), (4, 1, 1, 1, c, '6' if num else '')])
D['g5-nets-of-3d-shapes'] = [Q('Nets B and C make a cube', 'B and C', [
    W('A, B and C', 'Counted, did not fold', 'Counted 6 squares in each net. In net A the 2 top squares fold onto the **same** face.', 'Fold it: no 2 squares can overlap.', [
        S('Count the squares in A', netA(), '“Net A has 6 squares. Does it fold into a cube?”'),
        S('Fold the 2 top squares', netA(('top', 'top'), RE), '“Both squares land on the **top**. The bottom is open.”'),
        S('Fold net C', netC(YE, ('top', 'end')), '“1 on the top, 1 on the bottom. It closes. **B and C** make a cube.”')],
        ('4 squares in a row, 2 more on the same side. Is it a net of a cube?', 'No', 'Yes'), use='paper nets to fold'),
    W('C', 'Knew only the long row', 'Looked for 4 squares in a row. Net B has no row of 4, but it folds into a cube too.', 'Fold B. Every square gets its own face.', [
        S('Count the squares in B', netB(1), '“6 squares. There is no row of 4. Can it still fold?”'),
        S('Fold it', SH('cube'), '“Fold each square. No overlap, no gap. It is a **cube**.”'),
        S('Look at both nets', MM((netB(), 'B'), (netC(), 'C')), '“Both close. **B and C** make a cube.”')],
        ('Must every net of a cube have 4 squares in a row?', 'No', 'Yes'), use='paper nets to fold')], short='Nets of a cube'),
    Q('4 rectangles and 2 squares: rectangular prism', 'b) rectangular prism', [
    W('a) cube', 'Counted only the faces', 'Counted 6 faces and chose the cube. In a cube **all 6** faces are squares.', 'Look at the shapes of the faces too.', [
        S('Count the faces', box(1), '“1, 2, 3, 4, 5, 6 faces. A cube has 6 too.”'),
        S('Look at the shapes', box(), '“Only the 2 yellow faces are squares. 4 are **long rectangles**.”'),
        S('Fold it', SH('prism'), '“It makes a long box: **b) rectangular prism**.”')],
        ('A net has 2 squares and 4 long rectangles. Is it a cube?', 'No', 'Yes'), use='a long box'),
    W('c) triangular prism', 'Saw only the 3 rectangles', 'Saw long rectangles and chose the prism with triangles. This net has **no triangles**.', 'The 2 end faces name the prism.', [
        S('Find the 2 end faces', box(), '“What shape are the yellow ends?” (**Squares**)'),
        S('Look at a triangular prism', SH('tri-prism'), '“Its 2 ends are triangles. Our net has no triangles.”'),
        S('Fold our net', SH('prism'), '“Square ends and 4 rectangles: **b) rectangular prism**.”')],
        ('A net has 6 rectangles. Which prism does it make?', 'rectangular prism', 'triangular prism'), use='a long box')], short='Which 3D shape?')]

# ---- the first quadrant
PA = (9, 4, 'A', 'b')
D['g5-the-first-quadrant'] = [Q('A is (9, 4). B (2, 7): 2 across, 7 up', 'A (9, 4), B plotted', [
    W('(4, 9)', 'Swapped the 2 numbers', 'Wrote up first, then across. A is **9 across** and 4 up.', 'Across first, then up.', [
        S('Go across to A', CO(10, 10, pt=[PA], ar=[(0, 0, 9, 0)]), '“Start at 0. Go **across** 9. Write 9 first.”'),
        S('Go up to A', CO(10, 10, pt=[PA], ar=[(0, 0, 9, 0), (9, 0, 9, 4)]), '“Now go **up** 4. Write 4 second.”'),
        S('Write both numbers', TB(['across', 'up'], ['9', '4'], h=1, z=36), '“A is **(9, 4)**.”')],
        ('A point is 6 across and 1 up. Write its coordinates.', '(6, 1)', '(1, 6)'), use='squared paper'),
    W('Drew B at (7, 2)', 'Went up first', 'Used the first number to go up. The first number of (2, 7) is for **across**.', 'First number: across. Then up.', [
        S('Go across 2', CO(10, 10, ar=[(0, 0, 2, 0)]), '“B is (2, 7). The first number is 2. Go **across** 2.”'),
        S('Go up 7', CO(10, 10, ar=[(0, 0, 2, 0), (2, 0, 2, 7)], pt=[(2, 7, 'B', 'b')]), '“The second number is 7. Go **up** 7. Draw a dot.”'),
        S('Compare the 2 points', CO(10, 10, pt=[(2, 7, '(2, 7)', 'b'), (7, 2, '(7, 2)', 'r')]), '“Two different points. B is at **(2, 7)**.”')],
        ('Plot (1, 5). How far across? How far up?', '1 across, 5 up', '5 across, 1 up'), use='squared paper')], short='Points A and B'), g5_2.D['g5-the-first-quadrant'][1]]

# ---- four quadrants
T = (-3, -4, 'T', 'b')
D['g5-read-and-plot-points-in-four-quadrants'] = [Q('T is (−3, −4). V (−2, 5): left 2, up 5', 'T (−3, −4), V plotted', [
    W('Drew V at (2, 5)', 'Forgot the minus sign', 'Went right 2, not left 2. **−2** is on the left of 0.', 'Minus 2 means go left 2.', [
        S('Find −2', CO(5, neg=1, pt=[(-2, 0, '−2', 'b')]), '“Is −2 left or right of 0?” (**Left**)'),
        S('Go left 2, then up 5', CO(5, neg=1, ar=[(0, 0, -2, 0), (-2, 0, -2, 5)]), '“Across first: **left** 2. Then up 5.”'),
        S('Compare the 2 points', CO(5, neg=1, pt=[(-2, 5, 'V', 'b'), (2, 5, '(2, 5)', 'r')]), '“The red point is on the right. V is at **(−2, 5)**.”')],
        ('Plot (−4, 1). Do you go left or right first?', 'left 4', 'right 4'), use=CGRID),
    W('T is (−4, −3)', 'Read down first', 'Read down 4 first, then left 3. The first number is for left or right.', 'Across first, then up or down.', [
        S('Start at (0, 0)', CO(5, neg=1, pt=[T]), '“Put your finger where the 2 dark lines cross.”'),
        S('Go across first', CO(5, neg=1, pt=[T], ar=[(0, 0, -3, 0)]), '“Left 3. The first number is **−3**.”'),
        S('Then go down', CO(5, neg=1, pt=[T], ar=[(0, 0, -3, 0), (-3, 0, -3, -4)]), '“Down 4. The second number is −4. T is **(−3, −4)**.”')],
        ('Start at (0, 0). Go 2 left and 5 down. Write the point.', '(−2, −5)', '(−5, −2)'), use=CGRID)], short='Points T and V'), g5_4.D['g5-read-and-plot-points-in-four-quadrants'][1]]

# ---- translations
P0, P1 = [(1, 1), (4, 1), (1, 3)], [(-2, -4), (1, -4), (-2, -2)]
G5 = lambda *a, new=0, **o: CO(5, neg=1, pg=[(P0, 'n')] + ([(P1, 'b')] if new else []), ar=list(a), **o)
D['g5-translations'] = [Q('The triangle goes 3 left and 5 down', '(1, 1) goes to (−2, −4)', [
    W('Left a gap of 5', 'Counted the gap', 'Counted 5 squares **between** the 2 triangles. We count from a vertex to its new place.', 'Count from vertex to vertex.', [
        S('Pick 1 vertex', G5(pt=[(1, 1, '', 'r')]), '“Start at the vertex (1, 1).”'),
        S('Count 3 left, 5 down', G5((1, 1, -2, 1), (-2, 1, -2, -4), pt=[(1, 1, '', 'r'), (-2, -4, '', 'b')]), '“3 left, 5 down. The same vertex is now at **(−2, −4)**.”'),
        S('Move every vertex', G5(new=1), '“The new triangle is at **(−2, −4), (1, −4), (−2, −2)**.”')],
        ('Vertex (−4, 2) of a square moves 6 right. Where is it now?', '(2, 2)', '(3, 2)'), use=CGRID),
    W('Moved it right', 'Went the wrong way', 'Went 3 right: (4, −4) (7, −4) (4, −2). **Left** makes x smaller.', 'Left goes to smaller x numbers.', [
        S('Point left', G5((1, 1, -2, 1)), '“Which way is left? From 1 go to 0, −1, **−2**.”'),
        S('Then go down', G5((1, 1, -2, 1), (-2, 1, -2, -4), pt=[(-2, -4, '', 'b')]), '“Down 5: from 1 to **−4**.”'),
        S('Move every vertex', G5(new=1), '“The new triangle is at **(−2, −4), (1, −4), (−2, −2)**.”')],
        ('Point (2, 3) moves 4 left. Write the new point.', '(−2, 3)', '(6, 3)'), use=CGRID)], short='Move the triangle'), g5_4.D['g5-translations'][1]]

# ---- reflections
P, PN, YM = (-4, -2, 'P', 'b'), (4, -2, '', 'r'), (0, -4, 0, 4)
D['g5-reflections'] = [Q('The triangle flips down. P goes to (4, −2)', 'P (4, −2)', [
    W('P is (−4, 2)', 'Used the x-axis again', 'Changed y, not x. For P the mirror is the **y-axis**.', 'The y-axis goes up. Flip across it.', [
        S('Trace the mirror line', CO(4, neg=1, pt=[P], mir=YM), '“For P the mirror is the y-axis. It goes **up**.”'),
        S('Go straight across', CO(4, neg=1, pt=[P], mir=YM, ar=[(-4, -2, 4, -2)]), '“P is 4 left of the mirror. Go to **4 right**.”'),
        S('Write the new point', CO(4, neg=1, pt=[P, PN], mir=YM), '“Only x changes sign. P goes to **(4, −2)**.”')],
        ('Reflect the point (−3, 1) in the y-axis.', '(3, 1)', '(−3, −1)'), use='a mirror and a grid'),
    W('P is (4, 2)', 'Changed both numbers', 'Changed the sign of x **and** y. That flips P 2 times.', 'One mirror: only x changes here.', [
        S('Trace the mirror line', CO(4, neg=1, pt=[P], mir=YM), '“We have only **one** mirror for P: the y-axis.”'),
        S('Go straight across', CO(4, neg=1, pt=[P], mir=YM, ar=[(-4, -2, 4, -2)]), '“P does not go up. y stays **−2**.”'),
        S('Write the new point', CO(4, neg=1, pt=[P, PN], mir=YM), '“P goes to **(4, −2)**.”')],
        ('Reflect the point (−3, −1) in the y-axis.', '(3, −1)', '(3, 1)'), use='a mirror and a grid'),
    W('Slid the triangle', 'Slid it, did not flip it', 'Moved the triangle 5 down: (1, −4) (3, −4) (1, −1). It must turn upside down.', 'Fold on the mirror line. It flips over.', [
        S('Trace the mirror line', CO(4, neg=1, pg=[(TRI, 'n')], mir=XM), '“The flat side is close to the mirror. The point is far.”'),
        S('Fold on the mirror', CO(4, neg=1, pg=[(TRI, 'n')], mir=XM, ar=[(1, 4, 1, -4), (3, 1, 3, -1)]), '“1 above goes to 1 below. 4 above goes to 4 below.”'),
        S('Draw the flipped triangle', CO(4, neg=1, pg=[(TRI, 'n'), (TRO, 'b')], mir=XM), '“It is upside down: **(1, −1) (3, −1) (1, −4)**.”')],
        ('Reflect triangle (1, 1) (4, 1) (1, 2) in the x-axis.', '(1, −1) (4, −1) (1, −2)', '(1, −2) (4, −2) (1, −1)'), show=2, use='a grid to fold')])]

# ---- hierarchy
RL2 = dict(RH, l='4 equal sides')
D['g5-classify-two-dimensional-figures-in-a-hierarchy'] = [Q('4 equal sides, no right angles: 3 names', 'rhombus and 2 more names', [
    W('rhombus', 'Gave only 1 name', 'Rhombus is right, but a shape also has every name **above** it in the family tree.', 'Go up the tree for more names.', [
        S('Name the shape', SH(RL2, z=110), '“4 equal sides, no right angles: a **rhombus**.”'),
        S('Go up the tree', TB(['quadrilateral', '4 sides'], ['parallelogram', '2 pairs of parallel sides'], ['rhombus', '4 equal sides'], z=20, hi=[(0, None), (1, None)]), '“Does it have 2 pairs of parallel sides? Does it have 4 sides?” (**Yes**)'),
        S('Say all 3 names', E('**rhombus**', '**parallelogram**', '**quadrilateral**'), '“It has 3 names: **quadrilateral, parallelogram, rhombus**.”')],
        ('A shape is a rectangle. Is it a parallelogram too?', 'Yes', 'No'), use='the family tree'),
    W('square too', 'Looked at the sides only', 'Saw 4 equal sides and circled square. A square must have 4 **right angles** too.', 'No right angles, so not a square.', [
        S('Look at the 2 shapes', SH(RL2, dict(SQR, l='4 equal sides'), z=100), '“Both have 4 equal sides. Now look at the corners.”'),
        S('Check the corners', SH(dict(RH, l='no right angles'), dict(SQR, l='4 right angles'), z=100), '“Our shape has **no right angles**. Is it a square?” (No)'),
        S('Say the names', SH(dict(RH, l='rhombus', ring=1), z=120), '“Not a square: **quadrilateral, parallelogram, rhombus**.”')],
        ('A shape has 4 sides of 5 cm and no right angles. Is it a square?', 'No', 'Yes'), use='4 straws and a paper corner')])]

# ---- digit values
CD = 'g5-compare-digit-values-a-digit-is-worth-10-times-the-place-to-its-right-and-1-10-of-the-place-to-its-left'
D[CD] = [Q('0.8: 10 times is 8 (C), 1/10 is 0.08 (B)', 'C and B', [
    W('B, then C', 'Went the wrong way', 'Moved right for 10 times and left for 1/10. **Left** is bigger, right is smaller.', 'Left: 10 times. Right: 1/10.', [
        S('Find the 8 in 157.82', DP('157.82', w=3, d=2, hi=3), '“The 8 is in the tenths. It is worth **0.8**.”'),
        S('Move 1 place left', DP('0.8', '8', d=2, side=['', '× 10']), '“10 times 0.8 is **8**. The 8 is in the ones: **C**, 618.5.”'),
        S('Move 1 place right', DP('0.8', '0.08', d=2, side=['', '÷ 10']), '“1/10 of 0.8 is **0.08**. That is 3.08. We write **C and B**.”')],
        ('The 5 in 2.5 is worth 0.5. What is 10 times as much?', '5', '0.05'), use=SHIFT),
    W('A for 10 times', 'Moved 2 places', 'The 8 in 82.4 is worth 80. That is **100 times** 0.8, not 10 times.', '10 times is only 1 place left.', [
        S('Find the 8 in 157.82', DP('157.82', w=3, d=2, hi=3), '“The 8 is in the tenths. It is worth **0.8**.”'),
        S('Move only 1 place left', DP('0.8', '8', d=2, side=['', '× 10']), '“1 place left is 10 times: **8 ones**.”'),
        S('Look for 8 ones', DP('82.4', '618.5', w=3, d=2, hi=2), '“Which number has 8 in the ones? 618.5 is C. We write **C and B**.”')],
        ('The 3 in 4.3 is worth 0.3. What is 10 times as much?', '3', '30'), use=SHIFT)])]
