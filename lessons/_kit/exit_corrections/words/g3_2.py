"""Grade 3, second batch: area, perimeter, measuring, time, graphs, shapes, thousands, multiplying and dividing, adding fractions, tenths."""
import math
from kit import *

D = {}
INK, RED, BLUE, FILL, YEL = '#1A1614', '#C62828', '#0D47A1', '#7A9AC2', '#F6C96A'
TILES = 'square tiles'


# ---------------------------------------------------------------- my own drawings
def tx(x, y, s, z=20, c=BLUE): return f"<text x='{x:g}' y='{y:g}' font-size='{z}' fill='{c}' text-anchor='middle' font-family='Andika,Lexend,sans-serif' font-weight='700'>{s}</text>"
def ln(x, y, u, v, c=INK, w=3, d=''): return f"<path d='M{x:g} {y:g}L{u:g} {v:g}' fill='none' stroke='{c}' stroke-width='{w}' stroke-linecap='round'" + (f" stroke-dasharray='{d}'" if d else '') + '/>'


def edges(w, h, upto=0, c=32):
    """A w by h rectangle on a grid; the first `upto` edges round it are red and numbered (clockwise from the top left corner)."""
    m = 30; s = ''.join(f"<rect x='{m + i * c}' y='{m + j * c}' width='{c}' height='{c}' fill='#CBDDF2' stroke='#8FA9C6' stroke-width='1.4'/>" for i in range(w) for j in range(h))
    s += f"<rect x='{m}' y='{m}' width='{w * c}' height='{h * c}' fill='none' stroke='{INK}' stroke-width='4'/>"
    P = [((i, 0), (i + 1, 0), (0, -1)) for i in range(w)] + [((w, j), (w, j + 1), (1, 0)) for j in range(h)] + [((i, h), (i - 1, h), (0, 1)) for i in range(w, 0, -1)] + [((0, j), (0, j - 1), (-1, 0)) for j in range(h, 0, -1)]
    for k, ((a, b), (d, e), (p, q)) in enumerate(P[:upto], 1):
        x, y, u, v = m + a * c, m + b * c, m + d * c, m + e * c
        s += ln(x, y, u, v, RED, 5) + f"<circle cx='{x:g}' cy='{y:g}' r='3.5' fill='{INK}'/>" + tx((x + u) / 2 + p * 16, (y + v) / 2 + q * 16 + 6, k, 17)
    return SV(2 * m + w * c, 2 * m + h * c, s)


def U(pts, words, k=26, ln=(), in_=None):
    """A shape with measures; corners in units (1 unit = k wide), clockwise from the top left. ln = red sides (corner numbers from 0) or (x1, y1, x2, y2), in_ = (x, y, word) inside."""
    X0, Y0, n, z = 58, 30, len(pts), 20; P = [(X0 + x * k, Y0 + y * k) for x, y in pts]; wide = lambda w: len(w) * 10.5
    turn = [(P[i][0] - P[i - 1][0]) * (P[(i + 1) % n][1] - P[i][1]) - (P[i][1] - P[i - 1][1]) * (P[(i + 1) % n][0] - P[i][0]) for i in range(n)]
    s = "<path d='M" + 'L'.join(f'{x:g} {y:g}' for x, y in P) + f"Z' fill='#DCE8F5' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
    for a in ln:
        q = (*P[a], *P[(a + 1) % n]) if isinstance(a, int) else (X0 + a[0] * k, Y0 + a[1] * k, X0 + a[2] * k, Y0 + a[3] * k)
        s += f"<path d='M{q[0]:g} {q[1]:g}L{q[2]:g} {q[3]:g}' stroke='{RED}' stroke-width='6'" + ("/>" if isinstance(a, int) else " stroke-dasharray='8 6'/>")
    for i, w in enumerate(words):
        (x, y), (u, v) = P[i], P[(i + 1) % n]; c = RED if w == '?' else BLUE
        if not w: continue
        if y == v: s += tx((x + u) / 2 + (0 if u > x and not (turn[i] < 0 or turn[(i + 1) % n] < 0) else 10 if turn[i] < 0 and u > x else 0), y - 9 if u > x else y + 23, w, z, c)
        else: up = (17 if abs(v - y) < 50 else 10) * ((turn[i] < 0) * (1 if v > y else -1) - (turn[(i + 1) % n] < 0) * (1 if v > y else -1)); s += tx(x + (9 + wide(w) / 2) * (1 if v > y else -1), (y + v) / 2 + 7 + up, w, z, c)
    s += ''.join(tx(X0 + x * k, Y0 + y * k + 7, w, 22, INK) for x, y, w in in_ or ())
    return SV(X0 + max(p[0] for p in pts) * k + max(62, max(map(wide, words)) + 14), Y0 + max(p[1] for p in pts) * k + 32, s)
def tiles(row, counters=0, gap=0):
    """Rows of squares ('bb.y'); counters = 1 puts a counter on each, gap = a column that gets a red cross."""
    c = 32; C = {'b': FILL, 'y': YEL}; s = ''
    for j, r in enumerate(row):
        for i, q in enumerate(r):
            if q in C: s += f"<rect x='{4 + i * c}' y='{4 + j * c}' width='{c}' height='{c}' fill='{C[q]}' stroke='{INK}' stroke-width='2'/>" + (f"<circle cx='{20 + i * c}' cy='{20 + j * c}' r='11' fill='{YEL}' stroke='{INK}' stroke-width='2'/>" if counters else '')
    if gap: x = 4 + gap * c; s += ln(x + 5, 9, x + c - 5, 31, RED, 5) + ln(x + c - 5, 9, x + 5, 31, RED, 5)
    return SV(8 + c * max(map(len, row)), 8 + c * len(row), s)
def LP(w, a, h, b): return [(0, 0), (a, 0), (a, b), (w, b), (w, h), (0, h)]      # low part sticks out: top a, bottom w, height h, step down b
def LT(w, a, h, b): return [(0, 0), (w, 0), (w, b), (a, b), (a, h), (0, h)]      # top part sticks out: top w, bottom a
def round_(sides, u='cm', q=''): return BM([(v, str(v), 'by'[i % 2]) for i, v in enumerate(sides)], top=q or f'{sum(sides)} {u}')
def rec(w, h, words, **o): return U([(0, 0), (w, 0), (w, h), (0, h)], words, **o)


# ================================================================ area
AR = ('bbb.', 'bbbb', 'b...')
D['g3-what-is-area'] = [Q('The area is 8 square units', '8', [
    W('7', 'Missed 1 square', 'Counted in any order and missed 1 square. The shape has 8 squares.', 'Count row by row. Write a number in each square.', [
        S('Look at the rows', SQ(*AR), '“This shape has 3 rows. We count 1 row at a time.”'),
        S('Write a number in each square', SQ(*AR, num=1), '“Each square gets 1 number. 1, 2, 3 ... **8**.”'),
        S('Add the rows', E('3 + 4 + 1 = **8**'), '“3 squares, 4 squares, 1 square. The area is **8** square units.”')],
        ('Draw 2 rows of 3 squares. Add 1 more square. What is the area?', '7', '6'), use=TILES),
    W('9', 'Counted 1 square twice', 'Counted 1 square two times. The shape has 8 squares.', 'Put 1 counter on each square. Then count the counters.', [
        S('Put 1 counter on each square', tiles(AR, 1), '“1 square, 1 counter. No square gets 2.”'),
        S('Take them off and line them up', OB((8, 'c', 'y'), num=1), '“Now count the counters. 1, 2, 3 ... **8**.”'),
        S('Say the area', SQ(*AR, num=1), '“8 counters, 8 squares. The area is **8** square units.”')],
        ('Draw 2 rows of 3 squares. Add 1 more square. What is the area?', '7', '8'), use=TILES + ', counters'),
    W('12', 'Counted the empty squares', 'Counted the 4 empty squares near the shape too: **8 + 4 = 12**.', 'Area is only the squares inside the shape.', [
        S('Trace the edge', SQ(*AR), '“Move your finger round the blue shape. Stay on the edge.”'),
        S('Take away the empty squares', SQ('bbb ', 'bbbb', 'b   '), '“White squares are outside. They do not count.”'),
        S('Count the blue squares', SQ(*AR, num=1), '“1, 2, 3 ... **8**. The area is **8** square units.”')],
        ('Draw 3 squares in a row. Put 1 square under the first. Area?', '4', '6'), use=TILES)])]

CS = ('bbb...', 'bbbb..', '..bbb.', '....b.')
D['g3-count-squares'] = [Q('Area of the shape = 11 squares', '11', [
    W('10', 'Missed 1 square', 'Missed 1 square. The rows are 3, 4, 3 and 1.', 'Count row by row. Add the rows.', [
        S('Look at the rows', SQ(*CS), '“How many rows? 4. We count 1 row at a time.”'),
        S('Write a number in each square', SQ(*CS, num=1), '“Each blue square gets 1 number. The last number is **11**.”'),
        S('Add the rows', E('3 + 4 + 3 + 1', '= **11**'), '“The area is **11** squares.”')],
        ('Draw rows of 2, 3 and 2 squares. Area?', '7', '6'), use=TILES),
    W('24', 'Counted the whole grid', 'Counted the white squares too: 4 rows of 6 is 24.', 'Count only the blue squares.', [
        S('Trace the edge', SQ(*CS), '“Move your finger round the blue shape.”'),
        S('Take away the white squares', SQ('bbb   ', 'bbbb  ', '  bbb ', '    b '), '“The white squares are outside. Do not count them.”'),
        S('Count the blue squares', SQ(*CS, num=1), '“1, 2, 3 ... **11**. The area is **11** squares.”')],
        ('Draw 2 rows of 5. Color 6. Colored area?', '6', '10'), use=TILES)], short='The shape'),
    Q('3 rows of 4 squares = 12 squares', '12', [
    W('7', 'Added 3 and 4', 'Added the rows and the squares: **3 + 4 = 7**.', '3 rows of 4 is 4 + 4 + 4.', [
        S('Make 1 row of 4', SQ('bbbb'), '“This is 1 row. It has 4 squares.”'),
        S('Make 3 rows', SQ('bbbb', 'yyyy', 'gggg'), '“3 rows. Each row has 4: 4, 8, **12**.”'),
        S('Count to check', SQ('bbbb', 'bbbb', 'bbbb', num=1), '“4 + 4 + 4 = 12. The area is **12** squares.”')],
        ('A rectangle has 2 rows of 5 squares. Find the area.', '10', '7'), use=TILES),
    W('14', 'Counted the edges', 'Counted round the outside: **4 + 3 + 4 + 3 = 14**. That is the perimeter.', 'Count the squares inside.', [
        S('Show round the outside', edges(4, 3, 14), '“This is **around**. It is the perimeter, not the area.”'),
        S('Show the inside', SQ('bbbb', 'bbbb', 'bbbb', num=1), '“Area is **inside**. Count the squares.”'),
        S('Multiply to check', E('3 rows of 4', '3 × 4 = **12**'), '“The area is **12** squares.”')],
        ('A rectangle has 2 rows of 5 squares. Find the area.', '10', '14'), use=TILES)], short='3 rows of 4')]

D['g3-make-shapes'] = [Q('3 squares + 5 more = 8 square units', '5', [
    W('8', 'Forgot the 3 squares', 'Shaded 8 more and forgot the 3 that are already there. Now the area is 11: **3 + 8 = 11**.', '3 are done. Count on from 3 to 8.', [
        S('Count what is there', SQ('bbb.....', '........', num=1), '“**3** squares are blue already.”'),
        S('Count on to 8', SQ('bbbyyyyy', '........', num=1), '“4, 5, 6, 7, **8**. Stop at 8.”'),
        S('Count the new squares', E('3 + **5** = 8'), '“I shaded **5** more squares. The area is 8.”')],
        ('4 squares are blue. Make the area 6. How many more?', '2', '6'), use=TILES),
    W('6', 'Counted the 3 again', 'Counted on but started on 3: 3, 4, 5, 6, 7, 8. That is 6 numbers.', 'Start on 4. 3 is already there.', [
        S('Put 3 tiles', OB((3, 'sq', 'b'), num=1), '“I have 3 already. I do not count 3 again.”'),
        S('The next tile is 4', NL(3, 8, 1, j=[(i, i + 1, str(i - 2)) for i in range(3, 8)]), '“Count the jumps from 3 to 8. **5** jumps.”'),
        S('Shade 5 more', SQ('bbbyyyyy', '........', num=1), '“3 and **5** more make 8 square units.”')],
        ('4 squares are blue. Make the area 6. How many more?', '2', '3'), use=TILES),
    W('Left a gap', 'The squares do not touch', 'Shaded 5 more, but they do not touch the 3 squares. Then it is 2 shapes, not 1.', 'The squares must touch side to side.', [
        S('Look at a gap', tiles(['bbb.yyy', '....yy.'], gap=3), '“There is a gap. This is 2 shapes, not 1.”'),
        S('Touch side to side', SQ('bbb.', 'yyyy', 'y...'), '“Each new square touches the side of another square.”'),
        S('Count all the squares', SQ('bbb.', 'bbbb', 'b...', num=1), '“1 shape. 3 and **5** more make 8 square units.”')],
        ('Make 1 shape with 5 tiles. Do all the tiles touch?', 'yes, side to side', 'no, there is a gap'), use=TILES)])]

CA, CB = ('bbb',) * 3, ('yyyy', 'yyy.')
D['g3-compare-areas'] = [Q('A = 9 and B = 7, so A > B', 'A > B', [
    W('A < B', 'The sign points the wrong way', 'Counted 9 and 7 but wrote the sign the wrong way. 9 is greater than 7.', 'The big open side is next to the greater number.', [
        S('Count both areas', MM((SQ(*CA, num=1), 'A = 9'), (SQ(*CB, num=1), 'B = 7')), '“A has 9 squares. B has 7. Which is greater? **A**.”'),
        S('Open the sign to the greater', E('9 ((>)) 7'), '“The big open side is next to **9**.”'),
        S('Write it with the letters', E('A **>** B'), '“A is greater than B.”')],
        ('Area A is 6. Area B is 10. Write < or >.', 'A\u00a0<\u00a0B', 'A\u00a0>\u00a0B'), use=TILES),
    W('B = 8', 'Counted a missing square', 'Thought B has 2 full rows of 4: **2 × 4 = 8**. The second row has only 3.', 'Look at each row. Is it full?', [
        S('Look at the rows of B', SQ(*CB), '“Is each row full? The second row has only **3**.”'),
        S('Count each square', SQ(*CB, num=1), '“4 and 3 make **7**. B = 7.”'),
        S('Compare', MM((SQ(*CA), '9'), (SQ(*CB), '7')), '“9 is greater than 7. **A > B**”')],
        ('Draw a row of 5 squares. Put 4 squares under it. Area?', '9', '10'), show=1, use=TILES)], short='Compare A and B'),
    Q('B has the greater area: 9 is more than 8', 'B', [
    W('A', 'Picked the longer shape', 'Picked A because it is long. But A has only 8 squares and B has 9.', 'Long does not mean a greater area. Count.', [
        S('Look at both shapes', MM((SQ('bbbbbbbb'), 'A'), (SQ('yyy', 'yyy', 'yyy'), 'B'), v=1), '“A is longer. Is its area greater? We count.”'),
        S('Count the squares', MM((SQ('bbbbbbbb', num=1), 'A = 8'), (SQ('yyy', 'yyy', 'yyy', num=1), 'B = 9'), v=1), '“A has 8 squares. B has **9** squares.”'),
        S('Compare the numbers', E('9 > 8', '**B** is greater'), '“B covers more. Circle **B**.”')],
        ('A is 1 row of 7 squares. B is 2 rows of 4. Greater area?', 'B', 'A'), use=TILES)], short='Greater area')]

D['g3-area-as-multiplication'] = [Q('5 rows of 6 = 30 square units', '30', [
    W('22', 'Found the perimeter', 'Added the 4 sides: **6 + 5 + 6 + 5 = 22**. That is around, not inside.', 'Area is inside: rows × squares in a row.', [
        S('Show inside', A(5, 6, sq=1), '“Area is all the squares **inside**.”'),
        S('Count rows and columns', A(5, 6, sq=1, lb=1), '“5 rows. 6 squares in each row.”'),
        S('Multiply', E('5 × 6 = **30**'), '“6, 12, 18, 24, **30**. The area is 30 square units.”')],
        ('Draw 3 rows of 4 squares. Find the area.', '12', '14'), use=TILES),
    W('25', 'Missed 1 column', 'Counted 5 squares in a row, not 6: **5 × 5 = 25**.', 'Count 1 row with care. Then count the rows.', [
        S('Count 1 row', SQ('bbbbbb', num=1), '“Touch each square: 1, 2, 3, 4, 5, **6**.”'),
        S('Count the rows', A(5, 6, sq=1, lb=1), '“There are **5** rows. Each row has 6.”'),
        S('Multiply', E('5 × 6 = **30**'), '“5 rows of 6 is **30** square units.”')],
        ('Draw 3 rows of 4 squares. Find the area.', '12', '9'), use=TILES)], short='The grid'),
    Q('Rug 9 ft by 8 ft: 9 × 8 = 72 square feet', '72', [
    W('17', 'Added the 2 sides', 'Added the sides: **9 + 8 = 17**.', '8 rows of 9 squares. Multiply.', [
        S('Draw the rug', rec(9, 8, ['9 feet', '8 feet'], k=16), '“The rug is 9 feet wide and 8 feet long.”'),
        S('Put squares on it', A(8, 9, sq=1, lb=1), '“8 rows. 9 squares in each row. 17 squares do not fill it.”'),
        S('Multiply', E('9 × 8 = **72**'), '“8 × 9 has the same answer as 9 × 8. The area is **72** square feet.”')],
        ('A mat is 6 feet wide and 3 feet long. Find its area.', '18', '9'), use='squared paper'),
    W('63', '1 group of 9 short', 'Counted 9 only 7 times: **7 × 9 = 63**. The rug needs 8 groups of 9.', 'Count in 9s. Stop after 8 jumps.', [
        S('Show 8 rows of 9', A(8, 9, sq=1, lb=1), '“8 rows. Each row has 9.”'),
        S('Count in 9s', HC(9, 72, by=9, c=4, hi=[72]), '“Touch 1 box for each row. **8** boxes. The last one is **72**.”'),
        S('Write the fact', E('9 × 8 = **72**'), '“8 × 9 has the same answer as 9 × 8. The area is **72** square feet.”')],
        ('A mat is 9 feet wide and 4 feet long. Find its area.', '36', '27'), use='squared paper')], short='The rug')]

DA = A(4, 8, sq=1, s=5, by='c')
LA = LT(6, 4, 5, 2)
D['g3-distributive-and-additive-area'] = [Q('A = 20, B = 12, so 20 + 12 = 32', '32', [
    W('12', 'Added the sides', 'Added the numbers on the picture: **5 + 3 + 4 = 12**. Or found only part B: 4 × 3.', 'Find each part. Multiply, then add.', [
        S('Find part A', A(4, 5, sq=1, lb=1), '“A has 4 rows of 5. 4 × 5 = **20**.”'),
        S('Find part B', MM((A(4, 5, sq=1), 'A = 20'), (A(4, 3, sq=1, s=0, fill=12), 'B = 12')), '“B has 4 rows of 3. 4 × 3 = **12**.”'),
        S('Put the parts together', E('20 + 12 = **32**'), '“The whole area is **32** square units.”')],
        ('4 rows. Part A is 2 wide, part B is 3 wide. Whole area?', '20', '9'), use=TILES),
    W('20', 'Forgot part B', 'Found only part A: **5 × 4 = 20**. Part B is missing.', 'There are 2 parts. Add both.', [
        S('Point to the 2 parts', DA, '“Blue is A. Yellow is B. The shape has **2** parts.”'),
        S('Write the area in each part', GM([5, 3], [4], [[20, 12]]), '“5 × 4 = 20 and 3 × 4 = 12.”'),
        S('Add the parts', E('20 + 12 = **32**'), '“The whole area is **32** square units.”')],
        ('4 rows. Part A is 2 wide, part B is 3 wide. Whole area?', '20', '8'), use=TILES)], short='Parts A and B'),
    Q('L shape: 12 + 12 = 24 square cm', '24', [
    W('32', 'Used 5 cm for part B', 'Used the whole side, 5 cm, for part B: 4 × 5 = 20, and **12 + 20 = 32**.', 'Part B is only 3 cm high.', [
        S('Cut the shape in 2 parts', U(LA, ['6 cm', '2 cm', '', '3 cm', '4 cm', ''], ln=[(0, 2, 4, 2)], in_=[(3, 1, 'A'), (2, 3.5, 'B')]), '“The line makes 2 rectangles, A and B.”'),
        S('Find the sides of B', rec(4, 3, ['4 cm', '3 cm'], in_=[(2, 1.5, 'B')]), '“B is 4 wide and **3** high. 5 cm is A and B together.”'),
        S('Multiply, then add', E('6 × 2 = 12', '4 × 3 = 12', '12 + 12 = **24**'), '“The area is **24** square cm.”')],
        ('An L shape: top part 5 by 2, low part 3 by 2. Area?', '16', '22'), use='squared paper'),
    W('30', 'Made it a full rectangle', 'Multiplied the longest sides: **6 × 5 = 30**. That counts the empty corner too.', 'The corner is empty. Cut the shape into 2 parts.', [
        S('Look at the empty corner', SQ('bbbbbb', 'bbbbbb', 'bbbb..', 'bbbb..', 'bbbb..'), '“6 white squares are not part of the shape.”'),
        S('Cut it into 2 parts', SQ('bbbbbb', 'bbbbbb', 'yyyy  ', 'yyyy  ', 'yyyy  '), '“Blue: 6 × 2 = 12. Yellow: 4 × 3 = 12.”'),
        S('Add the parts', E('12 + 12 = **24**'), '“The area is **24** square cm.”')],
        ('An L shape: top part 5 by 2, low part 3 by 2. Area?', '16', '20'), use='squared paper')], short='The L shape')]


# ================================================================ perimeter
D['g3-perimeter-on-a-grid'] = [Q('A 7 cm by 2 cm rectangle: 18 cm around', '18 cm', [
    W('14 cm', 'Counted the squares inside', 'Counted the squares: **7 × 2 = 14**. That is the area, not the perimeter.', 'Perimeter is around. Count the edges.', [
        S('Walk round the edge', edges(7, 2), '“Put your finger on a corner. Go **around**, not inside.”'),
        S('Count each edge', edges(7, 2, 18), '“1, 2, 3 ... **18**. Each edge is 1 cm.”'),
        S('Add the 4 sides', E('7 + 2 + 7 + 2', '= **18**'), '“The perimeter is **18 cm**.”')],
        ('Draw a rectangle 4 squares by 2 squares. Perimeter?', '12 cm', '8 cm'), use='squared paper'),
    W('9 cm', 'Added only 2 sides', 'Added 1 long side and 1 short side: **7 + 2 = 9**. A rectangle has 4 sides.', 'Go all the way round: 4 sides.', [
        S('Count 2 sides', edges(7, 2, 9), '“7 and 2 is 9. Am I back at the start? No.”'),
        S('Go on to the start', edges(7, 2, 18), '“7 more and 2 more. Now I am back: **18**.”'),
        S('Add the 4 sides', round_([7, 2, 7, 2]), '“7 + 2 + 7 + 2 = 18. The perimeter is **18 cm**.”')],
        ('Draw a rectangle 4 squares by 2 squares. Perimeter?', '12 cm', '6 cm'), use='squared paper'),
    W('22 cm', 'Counted squares outside', 'Counted the squares round the outside, with the 4 corner squares: **18 + 4 = 22**.', 'Count the edge lines, not the squares.', [
        S('Look at the corner squares', SQ('yyyyyyyyy', 'ybbbbbbby', 'ybbbbbbby', 'yyyyyyyyy'), '“The yellow corners do not touch a side of the blue shape.”'),
        S('Count the edge lines', edges(7, 2, 18), '“Touch each red line: 1, 2, 3 ... **18**.”'),
        S('Add the 4 sides', E('7 + 2 + 7 + 2', '= **18**'), '“The perimeter is **18 cm**.”')],
        ('Draw a rectangle 4 squares by 2 squares. Perimeter?', '12 cm', '16 cm'), use='squared paper')])]

R74 = lambda **o: rec(7, 4, ['7 cm', '4 cm', '7 cm', '4 cm'], **o)
D['g3-perimeter-of-a-rectangle'] = [Q('A 7 cm by 4 cm rectangle: 22 cm', '22 cm', [
    W('28 cm', 'Multiplied the sides', 'Multiplied: **7 × 4 = 28**. That is the area, the squares inside.', 'Perimeter is around. Add the 4 sides.', [
        S('Trace around the shape', rec(7, 4, ['7 cm', '', '', '4 cm'], ln=[0, 1, 2, 3]), '“Perimeter is the way **around**. It is not inside.”'),
        S('Write all 4 sides', R74(), '“Opposite sides are the same. 7, 4, 7, 4.”'),
        S('Add the sides', round_([7, 4, 7, 4]), '“7 + 4 + 7 + 4 = 22. The perimeter is **22 cm**.”')],
        ('A rectangle is 5 cm by 3 cm. Find the perimeter.', '16 cm', '15 cm'), use='a ruler, string'),
    W('11 cm', 'Added only 2 sides', 'Added the 2 numbers on the picture: **7 + 4 = 11**. 2 sides are missing.', 'Write a number on all 4 sides first.', [
        S('Count the sides', rec(7, 4, ['1', '2', '3', '4']), '“How many sides? 1, 2, 3, **4**.”'),
        S('Write all 4 sides', R74(), '“The side across from 7 is 7. The side across from 4 is 4.”'),
        S('Add the sides', round_([7, 4, 7, 4]), '“7 + 4 = 11 and 11 + 11 = 22. It is **22 cm**.”')],
        ('A rectangle is 5 cm by 3 cm. Find the perimeter.', '16 cm', '8 cm'), use='a ruler'),
    W('18 cm', 'Forgot the last side', 'Added 3 sides and stopped: **7 + 4 + 7 = 18**. The last 4 cm is missing.', 'Stop only when you are back at the start.', [
        S('Go round 3 sides', rec(7, 4, ['7 cm', '4 cm', '7 cm', ''], ln=[0, 1, 2]), '“7, 4, 7. Am I back at the start? Not yet.”'),
        S('Go round the last side', R74(ln=[0, 1, 2, 3]), '“1 more side: **4 cm**. Now I am back.”'),
        S('Add the sides', round_([7, 4, 7, 4]), '“18 + 4 = 22. The perimeter is **22 cm**.”')],
        ('A rectangle is 5 cm by 3 cm. Find the perimeter.', '16 cm', '13 cm'), use='a ruler')])]

RS = LT(7, 4, 5, 3); RW = ['7 cm', '3 cm', '3 cm', '2 cm', '4 cm', '5 cm']
D['g3-perimeter-of-rectilinear-shapes'] = [Q('The 6 sides add up to 24 cm', '24 cm', [
    W('21 cm', 'Missed a 3 cm side', 'Two sides are 3 cm. Added only one of them: **7 + 3 + 2 + 4 + 5 = 21**.', 'Mark each side when you add it.', [
        S('Count the sides', U(RS, list('123456')), '“Start at the top. Go round: 1, 2, 3, 4, 5, **6** sides.”'),
        S('Find both 3 cm sides', U(RS, RW, ln=[1, 2]), '“2 sides are 3 cm. They are different sides. Add **both**.”'),
        S('Add 6 numbers', round_([7, 3, 3, 2, 4, 5]), '“7 + 3 + 3 + 2 + 4 + 5 = 24. It is **24 cm**.”')],
        ('An L shape has sides 5, 2, 2, 4, 3 and 6 cm. Perimeter?', '22 cm', '20 cm'), use='a ruler'),
    W('29 cm', 'Found the area', 'Found the squares inside: 7 × 3 = 21, 4 × 2 = 8 and **21 + 8 = 29**. That is the area.', 'Perimeter is around. Add the sides.', [
        S('Show inside and around', MM((SQ('bbbbbbb', 'bbbbbbb', 'bbbbbbb', 'bbbb   ', 'bbbb   '), 'area'), (U(RS, [''] * 6, ln=range(6)), 'perimeter')), '“Which one do we want? **Around**.”'),
        S('Trace the 6 sides', U(RS, RW, ln=range(6)), '“Move your finger round and read each side.”'),
        S('Add the sides', round_([7, 3, 3, 2, 4, 5]), '“7 + 3 + 3 + 2 + 4 + 5 = 24. It is **24 cm**.”')],
        ('An L shape has sides 4, 1, 2, 1, 2 and 2 cm. Perimeter?', '12 cm', '6 cm'), use='a ruler')], short='Find the perimeter'),
    Q('5 sides are not the perimeter: False', 'False', [
    W('True', 'Added only 5 sides', 'Thought 5 sides are enough. The shape has 6 sides, so 1 side is missing.', 'Count the sides first. Then add them all.', [
        S('Go round 5 sides', U(RS, RW, ln=range(5)), '“5 sides are red. Am I back at the start? No.”'),
        S('Find the last side', U(RS, list('123456')), '“Number the sides. There are **6**.”'),
        S('Add all 6', U(RS, RW, ln=range(6)), '“All 6 sides make the perimeter. 5 sides: **False**.”')],
        ('A square has 4 sides. Sami adds 3. Is it the perimeter?', 'No', 'Yes'), use='a ruler')], short='True or false?')]

F1, F2 = LP(6, 4, 5, 2), LP(7, 3, 7, 4)
D['g3-find-missing-lengths-in-rectilinear-shapes'] = [Q('Missing side: 6 − 4 = 2 cm', '2 cm', [
    W('10 cm', 'Added the 2 sides', 'Added: **6 + 4 = 10**. The missing side is only a part of the 6 cm side.', '6 is the whole. 4 is a part. Subtract.', [
        S('Find the sides that go across', U(F1, ['4 cm', '', '?', '', '6 cm', ''], ln=[0, 2, 4]), '“4 and ? go across. Together they are as long as 6.”'),
        S('Draw it as a bar', BM([(6, '6 cm', 'b')], [(4, '4 cm', 'y'), (2, '?')]), '“6 is the whole. 4 is one part. ? must be less than 6.”'),
        S('Subtract', E('6 − 4 = **2**'), '“The missing side is **2 cm**.”')],
        ('An L shape: bottom 9 cm, top 5 cm. The missing step is:', '4 cm', '14 cm'), use='a ruler'),
    W('3 cm', 'Used the up and down sides', 'Used the sides that go up and down: **5 − 2 = 3**. The missing side goes across.', 'Across goes with across.', [
        S('Which way does ? go?', U(F1, ['', '', '?', '', '', ''], ln=[2]), '“Show it with your arm. ? goes **across**.”'),
        S('Find the sides that go across', U(F1, ['4 cm', '', '?', '', '6 cm', ''], ln=[0, 2, 4]), '“4 and 6 go across too. 5, 2 and 3 go up and down.”'),
        S('Subtract', BM([(6, '6 cm', 'b')], [(4, '4 cm', 'y'), (2, '2 cm', 'g')]), '“6 − 4 = 2. The missing side is **2 cm**.”')],
        ('L shape: across 8 and 5, up 6 and 2. The missing side across is:', '3 cm', '4 cm'), use='a ruler')], short='Box 1'),
    Q('Missing side: 4 + 3 = 7 cm', '7 cm', [
    W('1 cm', 'Subtracted the 2 parts', 'Subtracted: **4 − 3 = 1**. But ? is the long side. 4 and 3 are its parts.', '? is the whole height. Add the parts.', [
        S('Find the sides that go up', U(F2, ['', '4 cm', '', '3 cm', '', '?'], k=20, ln=[1, 3, 5]), '“4, 3 and ? go up and down. Which is the longest? **?**”'),
        S('Draw it as a bar', BM([(7, '?', 'l')], [(4, '4 cm', 'y'), (3, '3 cm', 'g')]), '“? is the whole. 4 and 3 are the parts.”'),
        S('Add the parts', E('4 + 3 = **7**'), '“The missing side is **7 cm**.”')],
        ('An L shape: the 2 short up sides are 5 and 2. The long side is:', '7 cm', '3 cm'), use='a ruler')], short='Box 2')]

PC = LP(11, 7, 8, 2); PW_ = lambda q: ['7 cm', '2 cm', q, '6 cm', '11 cm', '8 cm']
D['g3-calculate-the-perimeter-of-rectilinear-shapes'] = [Q('7 + 2 + 4 + 6 + 11 + 8 = 38 cm', '38', [
    W('34', 'Left out the missing side', 'Added only the 5 numbers on the picture: **7 + 2 + 6 + 11 + 8 = 34**.', 'Find the missing side. Add 6 sides.', [
        S('Count the sides', U(PC, PW_('?'), k=22, ln=[2]), '“6 sides, but only 5 numbers. One side is **?**.”'),
        S('Find the missing side', BM([(11, '11 cm', 'b')], [(7, '7 cm', 'y'), (4, '4 cm', 'g')]), '“11 − 7 = 4. The missing side is **4 cm**.”'),
        S('Add all 6 sides', U(PC, PW_('4 cm'), k=22), '“34 + 4 = 38. The perimeter is **38 cm**.”')],
        ('L shape: top 5, then 1, ?, 3, bottom 8, 4. Perimeter?', '24 cm', '21 cm'), use='a ruler'),
    W('52', 'Added to find the side', 'Added to find the missing side: 11 + 7 = 18. Then **34 + 18 = 52**.', 'Subtract to find the missing side.', [
        S('Look at the missing side', U(PC, ['7 cm', '', '?', '', '11 cm', ''], k=22, ln=[0, 2, 4]), '“7 and ? together are as long as 11. Can ? be 18? **No**.”'),
        S('Subtract', BM([(11, '11 cm', 'b')], [(7, '7 cm', 'y'), (4, '4 cm', 'g')]), '“11 − 7 = 4. The missing side is **4 cm**.”'),
        S('Add all 6 sides', E('7 + 2 + 4 + 6', '+ 11 + 8 = **38**'), '“The perimeter is **38 cm**.”')],
        ('L shape: top 5, then 1, ?, 3, bottom 8, 4. Perimeter?', '24 cm', '34 cm'), use='a ruler')], short='The L shape'),
    Q('Rectangle 7 cm by 5 cm: 24 cm', '24', [
    W('35', 'Multiplied: found the area', 'Multiplied: **7 × 5 = 35**. That is the area, the squares inside.', 'Perimeter is around. Add 4 sides.', [
        S('Trace around it', rec(7, 5, ['7 cm', '', '', '5 cm'], ln=[0, 1, 2, 3], k=22), '“Perimeter is **around**. Area is inside.”'),
        S('Write all 4 sides', rec(7, 5, ['7 cm', '5 cm', '7 cm', '5 cm'], k=22), '“Opposite sides are the same: 7, 5, 7, 5.”'),
        S('Add the sides', round_([7, 5, 7, 5]), '“7 + 5 + 7 + 5 = 24. It is **24 cm**.”')],
        ('A 6 cm by 2 cm rectangle. Perimeter?', '16 cm', '12 cm'), use='a ruler'),
    W('12', 'Added only 2 sides', 'Added the length and the width one time: **7 + 5 = 12**. That is halfway round.', 'Go all the way round: 4 sides.', [
        S('Go halfway', rec(7, 5, ['7 cm', '5 cm', '', ''], ln=[0, 1], k=22), '“7 and 5 is 12. I am only halfway.”'),
        S('Go all the way', rec(7, 5, ['7 cm', '5 cm', '7 cm', '5 cm'], ln=[0, 1, 2, 3], k=22), '“7 more and 5 more. Now I am back at the start.”'),
        S('Add 12 and 12', E('12 + 12 = **24**'), '“The perimeter is **24 cm**.”')],
        ('A 6 cm by 2 cm rectangle. Perimeter?', '16 cm', '8 cm'), use='a ruler')], short='The rectangle')]

def poly(n, words=1, c='#CBDDF2'):
    """A regular polygon with a word outside each side (1 = the numbers 1, 2, 3 ...), side 1 at the top right."""
    a0 = -90 if n % 2 else -90 + 180 / n; at = lambda r, a: (100 + r * math.cos(math.radians(a)), 100 + r * math.sin(math.radians(a))); w = list(range(1, n + 1)) if words == 1 else words
    s = "<path d='M" + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in (at(72, a0 + i * 360 / n) for i in range(n))) + f"Z' fill='{c}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
    for i in range(n): x, y = at(72 * math.cos(math.pi / n) + 16, a0 + (i + .5) * 360 / n); s += tx(x, y + 7, w[i], 21)
    return SV(200, 200, s)
def equal(n, w, top, c='by'): return BM([(1, w, c[i % 2]) for i in range(n)], top=top)
D['g3-perimeter-of-regular-polygons'] = [Q('8 sides of 4 inches: 32 inches', '32', [
    W('12', 'Added 8 and 4', 'Added the number of sides and the length: **8 + 4 = 12**.', '8 sides of 4: count 4 eight times.', [
        S('Write 4 on each side', poly(8, ['4'] * 8), '“It has 8 sides. Each side is 4 inches.”'),
        S('Put the sides in a line', equal(8, '4', '8 sides of 4'), '“4, 8, 12, 16, 20, 24, 28, **32**.”'),
        S('Multiply', E('8 × 4 = **32**'), '“The perimeter is **32 inches**.”')],
        ('A square with sides of 6 cm. Perimeter?', '24 cm', '10 cm'), use='craft sticks'),
    W('28', 'Counted only 7 sides', 'Missed 1 side: **7 × 4 = 28**. An octagon has 8 sides.', 'Mark the side where you start.', [
        S('Number the sides', poly(8), '“Mark side 1. Go round until you are back: **8** sides.”'),
        S('Put the sides in a line', equal(8, '4', '8 sides of 4'), '“1 bar for each side. 8 bars of 4.”'),
        S('Multiply', E('8 × 4 = **32**'), '“The perimeter is **32 inches**.”')],
        ('A hexagon: 6 sides of 5 cm. Perimeter?', '30 cm', '25 cm'), use='craft sticks')], short='The octagon'),
    Q('6 equal sides make 30 cm: 1 side is 5 cm', '5', [
    W('180', 'Multiplied', 'Multiplied: **30 × 6 = 180**. But 30 cm is already all 6 sides.', '30 is the whole. Share it: ÷ 6.', [
        S('What is 30?', SH(dict(t=6, l='all around: 30 cm'), z=130), '“30 cm is all the way round. 1 side is much **shorter**.”'),
        S('Share 30 into 6 sides', equal(6, '?', '30 cm'), '“6 equal parts make 30.”'),
        S('Divide', poly(6, ['5'] * 6), '“30 ÷ 6 = 5. 1 side is **5 cm**.”')],
        ('A square: perimeter 20 cm. 1 side?', '5 cm', '80 cm'), use='string'),
    W('24', 'Subtracted 6', 'Subtracted: **30 − 6 = 24**. 6 is how many sides.', '6 is how many sides. 30 ÷ 6.', [
        S('What is 6?', poly(6), '“6 is how many **sides**. It is not cm.”'),
        S('Share 30 into 6 sides', equal(6, '5', '30 cm'), '“5, 10, 15, 20, 25, 30. That is 6 fives.”'),
        S('Divide', E('30 ÷ 6 = **5**'), '“1 side is **5 cm**.”')],
        ('A square: perimeter 20 cm. 1 side?', '5 cm', '16 cm'), use='string')], short='The hexagon')]

TR = lambda w, **o: MS([[34, 0], [68, 100], [0, 100]], w, **o)
R85 = lambda q, **o: rec(8, 5, ['8 cm', q, '8 cm', q], k=20, **o)
D['g3-perimeter-of-polygons'] = [Q('Triangle: 6 + 8 + 8 = 22 cm', '22', [
    W('14', 'Used 8 only once', 'Added **6 + 8 = 14**. Two sides are 8 cm, and only one was added.', '3 sides, 3 numbers. Mark each side.', [
        S('Count the sides', TR(['1', '2', '3']), '“A triangle has 3 sides. So I add **3** numbers.”'),
        S('Read each side', TR(['8 cm', '6 cm', '8 cm']), '“8, 6 and 8. Two sides are 8. Add **both**.”'),
        S('Add the sides', round_([6, 8, 8]), '“6 + 8 + 8 = 22. The perimeter is **22 cm**.”')],
        ('A triangle has sides of 5 cm, 5 cm and 3 cm. Perimeter?', '13 cm', '8 cm'), use='a ruler')], short='The triangle'),
    Q('Perimeter 26 cm, length 8 cm: width 5 cm', '5', [
    W('10', 'Forgot to halve', 'Took away the 2 lengths: 26 − 16 = 10. But 10 is **2** widths, not 1.', '10 is 2 widths. Share it by 2.', [
        S('Take away the 2 lengths', BM([(8, '8', 'b'), (8, '8', 'b'), (10, '10', 'y')], top='26 cm'), '“8 + 8 = 16 and 26 − 16 = **10**.”'),
        S('What is 10?', R85('?', ln=[1, 3]), '“2 sides are left. 10 is for **both** of them.”'),
        S('Halve it', BM([(8, '8', 'b'), (8, '8', 'b'), (5, '5', 'y'), (5, '5', 'y')], top='26 cm'), '“10 ÷ 2 = 5. The width is **5 cm**.”')],
        ('A rectangle has a perimeter of 14 cm. The length is 4 cm. Width?', '3 cm', '6 cm'), use='string'),
    W('18', 'Took away 8 once', 'Subtracted 1 length: **26 − 8 = 18**. That is 1 length and 2 widths.', 'Take away both lengths, then halve.', [
        S('Write all 4 sides', R85('?'), '“2 sides are 8. 2 sides are ?.”'),
        S('Take away both lengths', BM([(8, '8', 'b'), (8, '8', 'b'), (10, '10', 'y')], top='26 cm'), '“26 − 8 − 8 = **10**. 10 is 2 widths.”'),
        S('Halve it', E('10 ÷ 2 = **5**'), '“The width is **5 cm**. Check: 8 + 5 + 8 + 5 = 26.”')],
        ('A rectangle has a perimeter of 14 cm. The length is 4 cm. Width?', '3 cm', '10 cm'), use='string')], short='Find the width')]


# ================================================================ measuring
def dial(at=None, marks=(), arc=None, small=False, red=()):
    """The scale of the exit slide: 0 to 500 g round a circle. at = where the needle points, marks = [(value, word)] in red, arc = (from, to) a red arc."""
    c = 100; pt = lambda r, v: (c + r * math.sin(v / 500 * 2 * math.pi), c - r * math.cos(v / 500 * 2 * math.pi)); s = f"<circle cx='{c}' cy='{c}' r='90' fill='#fff' stroke='{INK}' stroke-width='5'/>"
    for v in range(0, 500, 50): a, b = pt(86, v), pt(72 if v % 100 == 0 else 78, v); s += ln(*a, *b, INK, 3)
    for v in range(0, 500, 100): x, y = pt(55, v); s += tx(x, y + 7, v, 20, RED if v in red else INK)
    if arc: a, b = pt(83, arc[0]), pt(83, arc[1]); s += f"<path d='M{a[0]:.1f} {a[1]:.1f}A83 83 0 0 1 {b[0]:.1f} {b[1]:.1f}' fill='none' stroke='{RED}' stroke-width='8'/>"
    if at is not None: s += ln(c, c, *pt(70, at), RED, 5)
    s += f"<circle cx='{c}' cy='{c}' r='6' fill='{INK}'/>"
    for v, w in marks: x, y = pt(110, v); s += tx(x - 8, y + 4, w, 22, RED)
    return SV(204, 204, f"<g transform='translate(2 4)'>{s}</g>") if not marks else SV(236, 206, f"<g transform='translate(34 6)'>{s}</g>")
CLIP = SV(200, 130, f"<path d='M60 62H140A16 16 0 0 0 140 30H50A24 24 0 0 0 50 78H150A34 34 0 0 0 150 12H70' transform='translate(0 6)' fill='none' stroke='#6B747D' stroke-width='7' stroke-linecap='round'/>" + tx(100, 120, 'about 1 g', 24))
def T400(m): return NL(400, 500, 50, t=[(400, '400'), (500, '500')], m=m)

D['g3-measure-and-estimate-mass-and-liquid-volume-g-kg-ml-l'] = [Q('The scale shows 450 g', '450', [
    W('405', 'Thinks halfway is 5', 'Saw that the needle is halfway past 400, but wrote 5 more. Halfway to 500 is **50** more.', 'Halfway from 400 to 500 is 50 more.', [
        S('Find the 2 numbers', dial(450, arc=(400, 500)), '“The needle is after 400. After 400 comes 500, at the top.”'),
        S('Find halfway', NL(400, 500, 50, j=[(400, 450, '+ 50'), (450, 500, '+ 50')]), '“400 to 500 is 100. Half of 100 is **50**.”'),
        S('Read the mass', dial(450, marks=[(450, '450')]), '“400 and 50 more. The mass is **450 g**.”')],
        ('A needle is halfway from 200 to 300 g. Mass?', '250 g', '205 g'), use='a kitchen scale'),
    W('400', 'Read the nearest number', 'Read **400**, the number near the needle. The needle has gone past 400.', 'Look at where the needle points.', [
        S('Follow the needle', dial(450), '“Does it point at 400? No. It has gone **past** 400.”'),
        S('Look between the numbers', T400([(450, '?', 'r')]), '“It is halfway from 400 to 500.”'),
        S('Read the mass', dial(450, marks=[(450, '450')]), '“Halfway is **450**. The mass is 450 g.”')],
        ('A needle is halfway from 100 to 200 g. Mass?', '150 g', '100 g'), use='a kitchen scale')], short='Read the scale'),
    Q('A melon is about 2 kg', '2 kg', [
    W('2 g', 'Mixed up g and kg', 'Saw the same number, 2, and did not look at the unit. 2 g is about 2 paper clips.', '1 g is very light. 1 kg is 1,000 g.', [
        S('Feel 1 gram', CLIP, '“Hold a paper clip. It is about 1 gram. Very light.”'),
        S('Feel 1 kilogram', JG((1000, 1000, '1 kg')), '“Hold 1 liter of water. It is about **1 kg**.”'),
        S('Think of a melon', TB(['2 g', '2 kg'], ['2 paper clips', '2 L of water'], h=1, z=18, hi=[(1, 1)]), '“A melon feels like 2 bottles of water. **2 kg**.”')],
        ('A big bag of rice: 5 g or 5 kg?', '5 kg', '5 g'), show=2, use='a paper clip, a 1 L bottle of water')], short='The melon')]

def IN(a, b, sub, at=None, big=None, **o): return RL(b - a, (a, at) if at else None, a=a, u='in', sub=sub, **o)
D['g3-measure-to-the-half-and-quarter-inch'] = [Q('The pencil is 5 1/2 inches', '5 1/2', [
    W('6', 'Rounded up to an inch', 'Went to the next whole inch, 6. The pencil stops halfway from 5 to 6.', 'Halfway from 5 to 6 is 5 1/2.', [
        S('Go down from the tip', RL(6, (0, 5.5), sub=2, u='in'), '“Where does it stop? After 5. Before 6.”'),
        S('Look between 5 and 6', NL(5, 6, .5, t=[(5, '5'), (5.5, '5 1/2'), (6, '6')], m=[(5.5, 'tip', 'r')]), '“The short mark is halfway. It is **5 1/2**.”'),
        S('Write the length', RL(6, (0, 5.5), sub=2, u='in', w='5 and a half'), '“5 whole inches and 1 half. **5 1/2** inches.”')],
        ('A line goes from 0 to halfway between 3 and 4. How long?', '3 1/2 inches', '4 inches'), use='an inch ruler'),
    W('5', 'Left out the half', 'Counted the whole inches, 5, and did not look at the part after 5.', '5 inches and 1 half inch more.', [
        S('Count the whole inches', NL(0, 6, 1, j=[(i, i + 1, str(i + 1)) for i in range(5)]), '“1, 2, 3, 4, 5 whole inches. Is that all of it?”'),
        S('Look at what is left', NL(4, 6, .5, t=[(4, '4'), (5, '5'), (5.5, '5 1/2'), (6, '6')], j=[(5, 5.5, '1/2')]), '“There is **1 half** inch more.”'),
        S('Write both parts', RL(6, (0, 5.5), sub=2, u='in', w='5 and a half'), '“5 and 1 half. The pencil is **5 1/2** inches.”')],
        ('A line goes from 0 to halfway between 3 and 4. How long?', '3 1/2 inches', '3 inches'), use='an inch ruler')], short='The pencil'),
    Q('The crayon is 1 3/4 inches', '1 3/4', [
    W('1 1/2', 'Read the halfway mark', 'Read the middle mark, 1 1/2. The crayon stops 1 mark after it.', 'Count in quarters after 1.', [
        S('Go down from the end', RL(2, (0, 1.75), sub=4, u='in'), '“Does it stop on the middle mark? No, **1 mark after**.”'),
        S('Count the quarters', NL(1, 2, .25, t=[(1, '1'), (2, '2')], j=[(1, 1.25, '1/4'), (1.25, 1.5, '2/4'), (1.5, 1.75, '3/4')]), '“Each space is 1/4. 1, 2, **3** quarters after 1.”'),
        S('Write the length', NL(0, 2, .25, t=[(0, '0'), (1, '1'), (1.75, '1 3/4'), (2, '2')], m=[(1.75, 'end', 'r')]), '“**1 3/4** inches: 1 whole inch and 3 quarters.”')],
        ('A line stops 1 quarter mark after 2 inches. How long?', '2 1/4 inches', '2 1/2 inches'), use='an inch ruler')], short='The crayon')]

LPL = lambda a, b, c, **o: BG(('2', a), ('2 1/2', b), ('3', c), g='dots', **o)
CR = lambda n: TB(['2', '2 1/2', '3', '2 1/2'], ['✓' if i < n else '' for i in range(4)], z=22)
D['g3-build-a-line-plot-from-inch-measurements'] = [Q('Line plot: 1 X at 2, 2 X at 2 1/2, 1 X at 3', '1 X, 2 X, 1 X', [
    W('3 X marks', 'Missed 1 length', 'Drew 1 X for each number on the line. There are 4 crayons, and two are 2 1/2 inches.', '4 lengths, so 4 X marks.', [
        S('Count the lengths', TB(['2', '2 1/2', '3', '2 1/2'], hi=[(0, 1), (0, 3)]), '“4 crayons. Two of them are the **same** length.”'),
        S('1 length, 1 ✓, 1 X', MM((CR(4), ''), (LPL(1, 2, 1), ''), v=1), '“Check off each length when you draw its X.”'),
        S('Count the X marks', LPL(1, 2, 1, hi=1), '“1, 2, 1. That is **4** X marks for 4 crayons.”')],
        ('Lengths: 1, 2, 2, 3, 3 inches. How many X marks?', '5', '3'), use='crayons, sticky notes'),
    W('3 X at 2', 'Put 2 1/2 over the 2', 'Looked only at the 2 in 2 1/2. Put both of those X marks over 2, so 2 has 3 X marks.', '2 1/2 is halfway from 2 to 3.', [
        S('Find 2 1/2', NL(2, 3, .5, t=[(2, '2'), (2.5, '2 1/2'), (3, '3')], m=[(2.5, 'here', 'r')]), '“2 1/2 is more than 2. It is **halfway** to 3.”'),
        S('Read the whole length', TB(['2', '2 1/2', '3', '2 1/2'], hi=[(0, 1), (0, 3)]), '“Only 1 crayon is 2. Two crayons are **2 1/2**.”'),
        S('Draw the X marks', LPL(1, 2, 1, hi=1), '“1 X at 2, **2 X** at 2 1/2, 1 X at 3.”')],
        ('Lengths: 4, 4 1/2, 4 1/2 inches. How many X at 4?', '1', '3'), show=0, use='crayons, sticky notes'),
    W('Drew X side by side', 'The X marks are not in a stack', 'Drew the 2 X marks for 2 1/2 next to each other, so one is not over 2 1/2.', 'Same length: put the X on top.', [
        S('Find the same lengths', TB(['2', '2 1/2', '3', '2 1/2'], hi=[(0, 1), (0, 3)]), '“These two are the same: 2 1/2 and 2 1/2.”'),
        S('Draw the first X', LPL(0, 1, 0, hi=1), '“The first X goes over **2 1/2**.”'),
        S('Stack the next X on top', LPL(1, 2, 1, hi=1), '“Same number, same place. 1 X, **2 X**, 1 X.”')],
        ('Lengths: 1, 1, 1 inch. Where do the 3 X marks go?', 'in a stack over 1', 'side by side'), show=2, use='sticky notes')])]


# ================================================================ time
D['g3-years-months-weeks-and-days'] = [Q('6 weeks = 42 days, 60 months = 5 years', '42, 5', [
    W('6 years', 'Divided by 10', 'Divided 60 by 10: **60 ÷ 10 = 6**. But 1 year is 12 months, not 10.', '1 year is 12 months. Count in 12s.', [
        S('Count the months in 1 year', TB(['Jan', 'Feb', 'Mar', 'Apr'], ['May', 'Jun', 'Jul', 'Aug'], ['Sep', 'Oct', 'Nov', 'Dec'], z=19), '“Say them with me. **12** months.”'),
        S('Count in 12s to 60', NL(0, 60, 12, j=[(i * 12, i * 12 + 12, str(i + 1)) for i in range(5)]), '“12, 24, 36, 48, **60**. How many jumps? 5.”'),
        S('Write it', E('60 ÷ 12 = **5**'), '“60 months is **5** years.”')],
        ('120 months = ? years', '10', '12'), use='a calendar'),
    W('30 days', 'Used 5 days in a week', 'Counted only the school days: **6 × 5 = 30**. 1 week has 7 days.', '1 week is 7 days. Count in 7s.', [
        S('Count the days in 1 week', TB(['Sun', 'Mon', 'Tue', 'Wed'], ['Thu', 'Fri', 'Sat', ''], z=20), '“School days and the weekend: **7** days.”'),
        S('Make 6 weeks of 7', A(6, 7, sq=1, lb=1), '“6 rows for 6 weeks. 7 days in each week.”'),
        S('Multiply', E('6 × 7 = **42**'), '“7, 14, 21, 28, 35, 42. It is **42** days.”')],
        ('3 weeks = ? days', '21', '15'), use='a calendar')], short='Days and years'),
    Q('2040 is a leap year: the gap is 24 years', 'Yes, 24', [
    W('No', 'Did not count in 4s', 'Did not use the gap. Leap years come every 4 years, and 24 is a multiple of 4.', 'Count in 4s from 2016.', [
        S('Find the gap', NL(2016, 2040, 4, t=[(2016, '2016'), (2040, '2040')], j=[(2016, 2040, '+ 24')]), '“2040 − 2016 = **24**. The gap is 24 years.”'),
        S('Count in 4s', NL(0, 24, 4, j=[(i * 4, i * 4 + 4, '') for i in range(6)]), '“4, 8, 12, 16, 20, **24**. I land on 24.”'),
        S('Decide', E('24 ÷ 4 = 6', '**Yes**'), '“24 is in the 4s. 2040 **is** a leap year.”')],
        ('2016 was a leap year. Is 2028 a leap year?', 'Yes, 12 years', 'No'), use='a number line')], short='Leap year')]

def minutes(n): return BM([(60, '60', 'by'[i % 2]) for i in range(n)], top=f'{n * 60} seconds')
D['g3-hours-minutes-and-seconds'] = [Q('4 minutes = 240 seconds', '240', [
    W('400', 'Used 100 seconds', 'Multiplied by 100: **4 × 100 = 400**. 1 minute is 60 seconds, not 100.', '1 minute is 60 seconds.', [
        S('Watch 1 minute', CK((12, 0), five=2), '“The second hand goes round once. That is **60** seconds.”'),
        S('Make 4 minutes', minutes(4), '“4 minutes is 4 groups of 60.”'),
        S('Multiply', E('4 × 6 = 24', '4 × 60 = **240**'), '“4 minutes is **240** seconds.”')],
        ('2 minutes = ? seconds', '120', '200'), use='a clock with a second hand'),
    W('64', 'Added 60', 'Added: **4 + 60 = 64**. Each of the 4 minutes has 60 seconds.', '4 minutes is 60 + 60 + 60 + 60.', [
        S('Show 1 minute', BM([(60, '60', 'b'), (180, '', 'x')]), '“1 minute is 60 seconds. We have **4** minutes.”'),
        S('Make 4 minutes', minutes(4), '“60, 120, 180, **240**.”'),
        S('Multiply', E('4 × 60 = **240**'), '“4 minutes is **240** seconds.”')],
        ('2 minutes = ? seconds', '120', '62'), use='a clock with a second hand')], short='4 minutes'),
    Q('360 seconds is longer than 5 minutes', '360 seconds', [
    W('5 minutes', 'Looked only at the unit', 'Thought that minutes are always longer than seconds. But 360 seconds is 6 minutes.', 'Change to the same unit. Then compare.', [
        S('Change 5 minutes to seconds', minutes(5), '“60, 120, 180, 240, **300**. 5 minutes is 300 seconds.”'),
        S('Compare', LB(('360 s', 360, 'y', '360'), ('5 min', 300, 'b', '300')), '“Now both are seconds. 360 is more than 300.”'),
        S('Circle the longer time', E('360 > 300', '**360 seconds**'), '“360 seconds is longer. It is 6 minutes.”')],
        ('Which is longer: 200 seconds or 3 minutes?', '200 seconds', '3 minutes'), use='a clock with a second hand')], short='The longer time')]

D['g3-convert-between-analogue-and-digital-times'] = [Q('The clock shows 5:15 p.m.', '5:15', [
    W('5:03', 'Read the 3 as 3 minutes', 'Read the number the minute hand points at, 3, as 3 minutes. The 3 means 15 minutes.', 'Count in 5s to the minute hand.', [
        S('Find the minute hand', CK((5, 15), hi='m'), '“The long hand shows minutes. It points at the 3.”'),
        S('Count in 5s', CK((5, 15), hi='m', five=1), '“Start at 12. 5, 10, **15**. The 3 means 15 minutes.”'),
        S('Write the time', E('**5:15** p.m.'), '“5 hours and 15 minutes. In the evening it is p.m.”')],
        ('Draw a clock at 7:20. What time is it?', '7:20', '7:04'), use='a paper clock'),
    W('3:25', 'Mixed up the 2 hands', 'Read the long hand as the hour, 3, and the short hand as the minutes, 25.', 'Short hand: hour. Long hand: minutes.', [
        S('Find the short hand', CK((5, 15), hi='h'), '“Short hand first. It is just after 5. The hour is **5**.”'),
        S('Find the long hand', CK((5, 15), hi='m', five=1), '“Then the long hand: 5, 10, **15** minutes.”'),
        S('Write the hour first', E('**5:15** p.m.'), '“Hour, two dots, minutes. **5:15** p.m.”')],
        ('Draw a clock at 4:10. What time is it?', '4:10', '2:20'), show=0, use='a paper clock'),
    W('6:15', 'Read the next hour', 'Saw the short hand between 5 and 6 and read 6. It has only gone past 5.', 'The hour is the number it has passed.', [
        S('Start at 5:00', CK((5, 0, '5:00'), hi='h'), '“At 5:00 the short hand points at the 5.”'),
        S('Move on 15 minutes', CK((5, 15), hi='h'), '“The short hand moves a little **past 5**. It is not at 6 yet.”'),
        S('Write the time', E('**5:15** p.m.'), '“The hour is still 5. It is **5:15** p.m.”')],
        ('Draw a clock at 7:20. What time is it?', '7:20', '8:20'), use='a paper clock')])]

DAY = lambda *m, **o: NL(0, 24, 6, t=[(0, '00:00'), (12, '12:00'), (24, '24:00')], m=m, **o)
D['g3-convert-to-the-24-hour-clock'] = [Q('5:50 p.m. = 17:50', '17:50', [
    W('05:50', 'Forgot to add 12', 'Kept the 5 and put a 0 in front. 05:50 is 5:50 in the **morning**.', 'p.m. is after 12 noon. Add 12 to the hour.', [
        S('Is it before or after noon?', DAY((17 + 5 / 6, '5:50 p.m.', 'r')), '“p.m. is after 12 noon. The hours go on: 13, 14, 15 ...”'),
        S('Add 12 to the hour', L(17, (12, 17, '+ 5')), '“12 and 5 more is **17**.”'),
        S('Write the time', E('5:50 p.m.', '**17:50**'), '“The minutes stay the same. **17:50**”')],
        ('Write 3:20 p.m. on the 24-hour clock.', '15:20', '03:20'), use='a paper clock'),
    W('15:50', 'Added 10, not 12', 'Put a 1 in front of the 5. That adds 10: **5 + 10 = 15**. 15:50 is 3:50 p.m.', 'Add 12, not 10.', [
        S('Count on from noon', TB(['p.m.', '1', '2', '3', '4', '5'], ['24-hour', '13', '14', '15', '16', '17'], z=17, hi=[(None, 5)]), '“1 p.m. is 13. 5 p.m. is **17**.”'),
        S('Add 12', E('5 + 12 = **17**'), '“Half a day is 12 hours, so I add 12.”'),
        S('Write the time', DAY((17 + 5 / 6, '17:50', 'r')), '“5:50 p.m. is **17:50**.”')],
        ('Write 3:20 p.m. on the 24-hour clock.', '15:20', '13:20'), show=0, use='a paper clock')], short='5:50 p.m.'),
    Q('6:10 a.m. = 06:10', '06:10', [
    W('18:10', 'Added 12 to an a.m. time', 'Added 12: **6 + 12 = 18**. 18:10 is 6:10 in the evening.', 'a.m.: do not add 12. Put a 0 in front.', [
        S('Is it before or after noon?', DAY((6 + 1 / 6, '6:10 a.m.', 'r')), '“a.m. is before noon. So I do **not** add 12.”'),
        S('Sort a.m. and p.m.', TB(['a.m.', 'p.m.'], ['hour stays', 'add 12'], h=1, z=20, hi=[(1, 0)]), '“Morning: the hour stays 6.”'),
        S('Write 4 digits', E('6:10 a.m.', '**06:10**'), '“A 0 goes in front: **06:10**.”')],
        ('Write 8:30 a.m. on the 24-hour clock.', '08:30', '20:30'), show=0, use='a paper clock'),
    W('6:10', 'No 0 in front', 'The hour is right, but a 24-hour time has 4 digits.', '4 digits: put a 0 in front of the 6.', [
        S('Count the boxes', TB(['?', '6', ':', '1', '0'], hi=[(0, 0)]), '“There are 4 boxes for digits. I have only 3 digits.”'),
        S('Put a 0 in front', TB(['0', '6', ':', '1', '0'], hi=[(0, 0)]), '“The first box gets **0**.”'),
        S('Read the time', DAY((6 + 1 / 6, '06:10', 'r')), '“**06:10** is ten past 6 in the morning.”')],
        ('Write 8:30 a.m. on the 24-hour clock.', '08:30', '8:30'), use='mini whiteboards')], short='6:10 a.m.')]

D['g3-convert-from-the-24-hour-clock'] = [Q('22:35 = 10:35 p.m.', '10:35', [
    W('12:35', 'Subtracted 10', 'Took away 10: **22 − 10 = 12**. Take away 12.', 'After 12:00, take away 12.', [
        S('Find 22:35', DAY((22 + 35 / 60, '22:35', 'r')), '“It is after noon, late in the evening.”'),
        S('Take away 12', L(10, (22, 12, '− 10'), (12, 10, '− 2')), '“22 − 12 = **10**. The first 12 hours are done.”'),
        S('Write the time', E('22:35', '**10:35** p.m.'), '“The minutes stay the same. **10:35 p.m.**”')],
        ('Write 21:15 as a 12-hour time.', '9:15 p.m.', '11:15 p.m.'), use='a paper clock'),
    W('22:35', 'Did not change the hour', 'Copied the hour. A 12-hour clock has no 22. It stops at 12.', '12-hour clocks go from 1 to 12 only.', [
        S('Look at a clock', CK((10, 35)), '“Can you see a 22? No. The numbers stop at 12.”'),
        S('Take away 12', E('22 − 12 = **10**'), '“The hands went round once. That is 12 hours.”'),
        S('Write the time', CK((10, 35, '10:35 p.m.')), '“22:35 is **10:35 p.m.**”')],
        ('Write 21:15 as a 12-hour time.', '9:15 p.m.', '21:15 p.m.'), use='a paper clock')], short='22:35'),
    Q('00:20 = 12:20 a.m.', '12:20', [
    W('0:20', 'Kept the 00', 'Kept the 0 from 00:20. A 12-hour clock has no 0. Midnight is 12.', '00 is midnight. Write 12.', [
        S('Find 00:20', DAY((1 / 3, '00:20', 'r')), '“00:00 is midnight. 00:20 is 20 minutes after.”'),
        S('Look at a clock', CK((12, 20)), '“Is there a 0 on the clock? No. At midnight it shows **12**.”'),
        S('Write the time', E('00:20', '**12:20** a.m.'), '“20 minutes after midnight: **12:20 a.m.**”')],
        ('Write 00:45 as a 12-hour time.', '12:45 a.m.', '0:45 a.m.'), use='a paper clock')], short='00:20')]


# ================================================================ graphs
SWIM = lambda n=4: OB((n, 'c', 'o', 'Swim'))
D['g3-interpret-charts'] = [Q('4 circles of 2 children = 8 children', '8', [
    W('4', 'Counted the circles', 'Counted 4 circles as 4 children. The key says 1 circle is **2** children.', 'Read the key. Count in 2s.', [
        S('Read the key', G(2, w='1 circle = 2', t='heart', c='r'), '“1 circle stands for **2** children, not 1.”'),
        S('Write 2 under each circle', G(2, 2, 2, 2, w='2', t='heart', c='r'), '“2, 4, 6, **8**.”'),
        S('Multiply', E('4 × 2 = **8**'), '“4 circles of 2 is **8** children.”')],
        ('1 star = 5 books. Draw 3 stars. How many books?', '15', '3'), use='counters'),
    W('6', 'Added the 2', 'Added the circles and the key: **4 + 2 = 6**.', '4 circles, and each one is 2.', [
        S('Count the circles', SWIM(), '“Swim has 4 circles.”'),
        S('Give 2 to each circle', G(2, 2, 2, 2, w='2', t='heart', c='r'), '“**Each** circle is 2 children: 2 + 2 + 2 + 2.”'),
        S('Multiply', E('4 × 2 = **8**'), '“4 groups of 2 is **8** children.”')],
        ('1 star = 5 books. Draw 3 stars. How many books?', '15', '8'), use='counters')], short='How many swim?'),
    Q('1 circle stands for 4 children: False', 'False', [
    W('True', 'Did not read the key', 'Did not look at the key. The key says 1 circle = 2 children.', 'Always read the key first.', [
        S('Find the key', BG(('Run', 6), ('Jump', 4), g='pic', key=2), '“Point to the key under the chart. What does it say?”'),
        S('Read the key', G(2, w='1 circle = 2', t='heart', c='r'), '“1 circle is **2** children. Eman said 4.”'),
        S('Decide', E('2 is not 4', '**False**'), '“Eman is not right. Circle **False**.”')],
        ('Key: 1 star = 3 cars. Someone says 1 star is 5 cars. True or false?', 'False', 'True'), show=0, use='the chart on the slide')], short='True or false?')]

BRG = lambda r, **o: BG(('Blue', 20), ('Red', r), ('Green', 10), step=10, max=40, **o)
D['g3-draw-scaled-picture-and-bar-graphs'] = [Q('20 books = 4 circles of 5', '4', [
    W('20', '1 circle for each book', 'Drew 20 circles. The key says 1 circle is **5** books.', 'Count in 5s to 20. 1 circle for each 5.', [
        S('Read the key', G(5, w='1 circle = 5', t='sq', c='b'), '“1 circle stands for **5** books.”'),
        S('Put 20 books in groups of 5', G(5, 5, 5, 5, t='sq', c='b', w=['5', '10', '15', '20']), '“5, 10, 15, **20**. That is 4 groups.”'),
        S('Draw 1 circle for each group', OB((4, 'c', 'o', 'Ali'), num=1), '“20 ÷ 5 = 4. Ali gets **4** circles.”')],
        ('1 circle = 2 books. Draw 10 books. How many circles?', '5', '10'), use='cubes, counters'),
    W('15', 'Subtracted 5', 'Subtracted: **20 − 5 = 15**. We need groups of 5.', 'How many 5s make 20?', [
        S('Show 20 books', OB((20, 'sq', 'b'), per=10), '“Here are 20 books. 1 circle is for 5 of them.”'),
        S('Make groups of 5', G(5, 5, 5, 5, t='sq', c='b', w=['5', '10', '15', '20']), '“5, 10, 15, 20. How many groups? **4**.”'),
        S('Divide', E('20 ÷ 5 = **4**'), '“Draw **4** circles.”')],
        ('1 circle = 2 books. Draw 10 books. How many circles?', '5', '8'), use='cubes, counters')], short='The circles'),
    Q('The Red bar stops at 30', '30', [
    W('3', 'Counted 3, not 30', 'Drew the bar to 3, near 0. The scale counts in 10s, so 1 space is 10.', '1 space is 10. Go up 3 spaces.', [
        S('Read the scale', NL(0, 40, 10, j=[(i, i + 10, '+ 10') for i in range(0, 40, 10)]), '“0, 10, 20, 30, 40. Each jump is **10**.”'),
        S('Find 30', NL(0, 40, 10, m=[(3, '3', 'b'), (30, '30', 'r')]), '“3 is near 0. **30** is 3 jumps up.”'),
        S('Draw the bar', BRG(30, hi=1), '“The Red bar stops at **30**.”')],
        ('A scale counts in 10s. A bar goes up 4 spaces. What number is it?', '40', '4'), show=2, use='squared paper')], short='The Red bar')]

SUN = lambda *hi: BG(('Mon', 7), ('Tue', 4), ('Wed', 5), ('Thu', 0), ('Fri', 3), step=1, max=8, **({'hi': hi[0]} if hi else {}))
D['g3-comparison-sum-and-difference'] = [Q('Wednesday 5, Friday 3: 2 more hours', '2', [
    W('8', 'Added', 'Added: **5 + 3 = 8**. “How many more” asks for the difference.', '“How many more”: compare and subtract.', [
        S('Read the 2 bars', LB(('Wed', 5, 'g', '5'), ('Fri', 3, 'p', '3')), '“Wednesday is 5. Friday is 3.”'),
        S('Match them', OB((5, 'c', 'g', 'Wed'), (3, 'c', 'p', 'Fri'), match=1), '“Match 1 to 1. How many have no partner? **2**.”'),
        S('Subtract', E('5 − 3 = **2**'), '“Wednesday has **2** more hours.”')],
        ('Bars: Red 6, Blue 4. How many more is Red?', '2', '10'), use='counters'),
    W('5', 'Read only 1 bar', 'Read the bar for Wednesday, **5**, and stopped. We must compare it with Friday.', 'Read both bars. Then find the difference.', [
        S('Read Wednesday', SUN(2), '“Wednesday is **5**. That is only 1 of the 2 days.”'),
        S('Read Friday', SUN(4), '“Friday is **3**.”'),
        S('Find the difference', NL(0, 8, 1, j=[(3, 4, '1'), (4, 5, '2')]), '“From 3 up to 5 is **2** more hours.”')],
        ('Bars: Red 6, Blue 4. How many more is Red?', '2', '6'), show=2, use='cubes')], short='How many more?'),
    Q('Monday 7 and Tuesday 4: 11 hours', '11', [
    W('3', 'Subtracted', 'Subtracted: **7 − 4 = 3**. “In all” means put together.', '“In all”: put together and add.', [
        S('Read the 2 bars', LB(('Mon', 7, 'b', '7'), ('Tue', 4, 'o', '4')), '“Monday is 7. Tuesday is 4.”'),
        S('Put them together', BM([(7, '7', 'b'), (4, '4', 'o')], top='?'), '“**In all** means both days together.”'),
        S('Add', E('7 + 4 = **11**'), '“There are **11** hours of sun in all.”')],
        ('Bars: Red 6, Blue 4. How many in all?', '10', '2'), use='cubes'),
    W('10', 'Read a bar 1 too low', 'Read 7 as 6: **6 + 4 = 10**. The top of the bar is halfway from 6 to 8.', 'Halfway from 6 to 8 is 7.', [
        S('Look at the scale', NL(0, 8, 1, t=[(k, str(k)) for k in range(0, 9, 2)], m=[(7, '?', 'r')]), '“The scale shows 0, 2, 4, 6, 8. The top is between 6 and 8.”'),
        S('Find halfway', NL(6, 8, 1, j=[(6, 7, '+ 1'), (7, 8, '+ 1')]), '“Halfway from 6 to 8 is **7**.”'),
        S('Add', E('7 + 4 = **11**'), '“7 on Monday, 4 on Tuesday: **11** hours.”')],
        ('A scale shows 0, 2, 4, 6. A bar stops halfway from 4 to 6. Read it.', '5', '4'), use='a ruler to go across')], short='In all')]


# ================================================================ shapes
PT = ('bbb', 'ogg', 'oog')
D['g3-partition-shapes-into-equal-areas'] = [Q('1 of 3 equal parts is 1/3', '1/3', [
    W('3', 'Wrote how many parts', 'Wrote the number of parts, 3. The question asks for the fraction of **1** part.', '1 part out of 3 equal parts is 1/3.', [
        S('Count the parts', FR((0, 3)), '“The rectangle has **3** equal parts.”'),
        S('Color 1 part', FR((1, 3)), '“We look at only **1** part.”'),
        S('Write the fraction', FR((1, 3, '1/3')), '“1 part out of 3 parts. Each part is **1/3**.”')],
        ('A bar has 4 equal parts. What fraction is 1 part?', '1/4', '4'), use='paper strips'),
    W('3/1', 'Upside down', 'Put the 3 on top and the 1 on the bottom. The number of equal parts, 3, goes on the **bottom**. 1 part goes on top.', 'Bottom: all the parts. Top: 1 part.', [
        S('Fold a strip in 3', FR((0, 3)), '“How many equal parts? **3**. That goes on the bottom.”'),
        S('Color 1 part', FR((1, 3)), '“How many parts are colored? **1**. That goes on top.”'),
        S('Write the fraction', E('**1/3**'), '“1 out of 3. Say it: **one third**.”')],
        ('A bar has 4 equal parts. What fraction is 1 part?', '1/4', '4/1'), use='paper strips')], short='Fraction of 1 part'),
    Q('3 squares in each part: equal', 'equal', [
    W('not equal', 'The parts look different', 'Saw different shapes and thought the areas are different. Each part has 3 squares.', 'Different shape, same area. Count squares.', [
        S('Look at the 3 parts', SQ(*PT), '“The parts do not look the same. Are the areas the same?”'),
        S('Count each part', MM((SQ('bbb', num=1), '3'), (SQ('o ', 'oo', num=1), '3'), (SQ('gg', ' g', num=1), '3')), '“Blue 3. Orange 3. Green 3.”'),
        S('Compare', E('3 = 3 = 3', '**equal**'), '“Each part has 3 squares. The areas are **equal**.”')],
        ('Part A is 4 squares in a row. Part B is 2 rows of 2. Equal areas?', 'equal', 'not equal'), use=TILES)], short='Are they equal?')]

D['g3-polygons'] = [Q('8 equal straight sides: octagon', 'octagon, equal', [
    W('hexagon', 'Mixed up 6 and 8', 'Chose the name for 6 sides. A shape with 8 sides is an octagon.', 'Hexagon: 6. Octagon: 8. Count the sides.', [
        S('Count the sides', poly(8), '“Mark side 1. Count round: **8** sides.”'),
        S('Match the names', SH(dict(t=6, l='hexagon: 6', c='y'), dict(t=8, l='octagon: 8', c='b')), '“6 sides is a hexagon. 8 sides is an **octagon**.”'),
        S('Think of an octopus', E('**octo** = 8', '**octagon**'), '“An octopus has 8 arms. An octagon has 8 sides.”')],
        ('Draw a shape with 6 straight sides. What is its name?', 'hexagon', 'octagon'), use='craft sticks')], short='Name the shape'),
    Q('5 sides of 5 cm: 25 cm', '25', [
    W('10', 'Added 5 and 5', 'Added the number of sides and the length: **5 + 5 = 10**. Or added only 2 sides.', '5 sides of 5: count 5 five times.', [
        S('Write 5 on each side', poly(5, ['5'] * 5), '“A pentagon has 5 sides. **Each** side is 5 cm.”'),
        S('Put the sides in a line', equal(5, '5', '5 sides of 5'), '“5, 10, 15, 20, **25**.”'),
        S('Multiply', E('5 × 5 = **25**'), '“The perimeter is **25 cm**.”')],
        ('A square has sides of 6 cm. Find the perimeter.', '24 cm', '10 cm'), use='craft sticks'),
    W('20', 'Counted only 4 sides', 'Missed 1 side: **4 × 5 = 20**. A pentagon has 5 sides.', 'Mark the side where you start.', [
        S('Number the sides', poly(5), '“Mark side 1. Go round until you are back: **5** sides.”'),
        S('Put the sides in a line', equal(5, '5', '5 sides of 5'), '“1 bar for each side. 5 bars of 5.”'),
        S('Multiply', E('5 × 5 = **25**'), '“The perimeter is **25 cm**.”')],
        ('A hexagon has sides of 2 cm. Find the perimeter.', '12 cm', '10 cm'), show=0, use='craft sticks')], short='Perimeter')]

ISO = MS([[36, 0], [72, 100], [0, 100]], ['6 cm', '4 cm', '6 cm'])
D['g3-triangles'] = [Q('Sides 6 cm, 6 cm and 4 cm: isosceles', 'b) isosceles', [
    W('a) equilateral', 'Saw that 6 and 6 are the same', 'Saw 2 equal sides and stopped. Equilateral means all **3** sides are equal.', '3 equal: equilateral. 2 equal: isosceles.', [
        S('Compare all 3 sides', LB(('1', 6, 'b', '6'), ('2', 6, 'b', '6'), ('3', 4, 'y', '4')), '“6 and 6 are equal. Is 4 equal too? **No**.”'),
        S('Match the names', TB(['Equal sides', 'Name'], ['3', 'equilateral'], ['2', 'isosceles'], ['0', 'scalene'], h=1, z=20, hi=[(2, None)]), '“We have **2** equal sides.”'),
        S('Write the name', ISO, '“2 equal sides: this triangle is **isosceles**.”')],
        ('A triangle has sides 5, 5 and 8 cm. What type is it?', 'isosceles', 'equilateral'), use='craft sticks'),
    W('c) scalene', 'Saw 1 different side', 'Saw that 4 is different and stopped. Scalene means **no** sides are equal.', 'Look for 2 equal sides first.', [
        S('Look at the 3 sides', ISO, '“6, 6 and 4. Which sides are the same? **6 and 6**.”'),
        S('Mark the equal sides', LB(('1', 6, 'b', '6'), ('2', 6, 'b', '6'), ('3', 4, 'y', '4')), '“Scalene has no equal sides. Here **2** are equal.”'),
        S('Match the name', TB(['Equal sides', 'Name'], ['3', 'equilateral'], ['2', 'isosceles'], ['0', 'scalene'], h=1, z=20, hi=[(2, None)]), '“2 equal sides: **isosceles**.”')],
        ('A triangle has sides 5, 5 and 8 cm. What type is it?', 'isosceles', 'scalene'), use='craft sticks')], short='What type?'),
    Q('A curved side: not a triangle, False', 'False', [
    W('True', 'Counted the curved side', 'Counted 3 sides and did not look at how they go. All sides of a triangle are **straight**.', 'A triangle has 3 straight sides.', [
        S('Look at the shape', SV(200, 150, f"<path d='M20 130L100 14L180 130' fill='#CBDDF2' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/><path d='M20 130Q100 170 180 130' fill='#CBDDF2' stroke='{RED}' stroke-width='6'/>"), '“3 sides. Move your finger along the red one. It is **curved**.”'),
        S('Look at a triangle', poly(3), '“3 sides. All 3 are **straight**. This is a triangle.”'),
        S('Decide', E('curved side', '**False**'), '“1 side is curved, so it is not a triangle. **False**.”')],
        ('A shape has 4 sides. 1 side is curved. Is it a square?', 'No', 'Yes'), show=0, use='a ruler')], short='True or false?')]

ABCD = lambda **o: [dict(t='square', l='A', c='b'), dict(t='trapezoid', l='B', c='y'), dict(t='rhombus', l='C', c='p'), dict(t='kite', l='D', c='g')]
D['g3-quadrilaterals'] = [Q('A is a square, C is a rhombus', 'A and C', [
    W('Only A', 'Forgot the rhombus', 'Circled the square only. C has 4 equal sides, so it is a rhombus.', 'Rhombus: 4 equal sides. It can lean.', [
        S('Look at C', MS([[30, 0], [100, 0], [70, 88.5], [0, 88.5]], ['1', '2', '3', '4'], c='p'), '“The little marks on the 4 sides are the same: **4 equal sides**.”'),
        S('Push a square over', SH(dict(t='square', l='square'), dict(t='rhombus', l='rhombus', c='p')), '“Push a square of 4 sticks. It leans. The sides stay equal.”'),
        S('Circle both', E('A: square', 'C: rhombus', '**A and C**'), '“The question asks for rhombuses too. Circle **A and C**.”')],
        ('Make 4 equal sticks lean. Is it a rhombus?', 'Yes', 'No'), use='4 equal craft sticks'),
    W('A, C and D', 'Thinks a kite is a rhombus', 'D looks like a diamond, but its sides are not all equal. It is a kite.', 'Check all 4 sides. A kite has 2 lengths.', [
        S('Look at the kite', SH(dict(t='kite', l='D', c='g')), '“2 short sides at the top. 2 **long** sides at the bottom.”'),
        S('Compare the sides', SH(dict(t='rhombus', l='4 equal', c='p'), dict(t='kite', l='2 short, 2 long', c='g')), '“A rhombus has 4 equal sides. A kite does not.”'),
        S('Decide', E('D: kite', '**A and C**'), '“D is not a rhombus. Circle **A and C**.”')],
        ('Sides: 3, 3, 5 and 5 cm in a kite. Is it a rhombus?', 'No', 'Yes'), use='craft sticks')], short='Circle the shapes'),
    Q('4 equal sides, no right angles: rhombus', 'b) rhombus', [
    W('a) square', 'Forgot the right angles', 'Read “4 equal sides” and stopped. A square has 4 right angles too.', 'A square needs 4 right angles.', [
        S('Check the corners of a square', SH(dict(t='square', sq=1)), '“A square: 4 equal sides **and** 4 right angles.”'),
        S('Push it over', SH(dict(t='rhombus', c='p')), '“The sides are still equal. The right angles are **gone**.”'),
        S('Write the name', E('4 equal sides', 'no right angles', '**rhombus**'), '“4 equal sides and no right angles: it is a **rhombus**.”')],
        ('Make 4 equal sticks lean. Is it a square or a rhombus?', 'rhombus', 'square'), show=0, use='4 craft sticks, a paper corner')], short='Name the shape')]


# ================================================================ thousands, multiply, divide
BACK = NL(5000, 8000, 1000, j=[(8000, 7000, '−1,000'), (7000, 6000, '−1,000'), (6000, 5000, '−1,000')])
D['g3-thousands'] = [Q('8,000, 7,000, 6,000, 5,000', '7,000, 6,000, 5,000', [
    W('7,900', 'Counted back in 100s', 'Took away 100, not 1,000: 7,900, 7,800, 7,700.', 'Only the thousands digit changes.', [
        S('Look at the thousands', TB(['Th', 'H', 'T', 'O'], ['8', '0', '0', '0'], h=1, hi=[(1, 0)]), '“8,000 is 8 thousands.”'),
        S('Take 1 thousand away', TB(['Th', 'H', 'T', 'O'], ['8', '0', '0', '0'], ['7', '0', '0', '0'], h=1, hi=[(None, 0)]), '“8 thousands take away 1 thousand is **7** thousands.”'),
        S('Count back', BACK, '“8,000, **7,000, 6,000, 5,000**.”')],
        ('Count back in 1,000s: 5,000, ?', '4,000', '4,900'), use='a place value chart'),
    W('9,000', 'Counted on, not back', 'Went up: 9,000, 10,000, 11,000. “Back” means the numbers get smaller.', 'Back means smaller.', [
        S('Which way is back?', NL(5000, 9000, 1000, m=[(8000, 'start', 'r')]), '“Back is this way: the numbers get **smaller**.”'),
        S('Jump back 1,000', BACK, '“Each jump back takes away 1,000.”'),
        S('Write the numbers', E('8,000', '**7,000 6,000 5,000**'), '“7,000, 6,000, 5,000.”')],
        ('Count back in 1,000s: 5,000, ?', '4,000', '6,000'), use='a number line')], short='Count back'),
    Q('7,000 = 70 hundreds', '70', [
    W('7', 'Wrote the thousands', 'Wrote how many **thousands**. The question asks for hundreds.', '1 thousand is 10 hundreds.', [
        S('Show 1 thousand', B((10, 0, 0)), '“10 hundreds make 1 thousand.”'),
        S('Count in 10s', TB(['Thousands', 'Hundreds'], ['1', '10'], ['2', '20'], ['7', '70'], h=1, hi=[(3, 1)]), '“1 thousand is 10 hundreds. 7 thousands is **70**.”'),
        S('Multiply', E('7 × 10 = **70**'), '“There are **70** hundreds in 7,000.”')],
        ('How many hundreds are in 3,000?', '30', '3'), use='hundreds blocks'),
    W('700', 'Counted the tens', 'Took off only one 0. 7,000 has 700 **tens** and 70 hundreds.', '100 has two 0s. 70 hundreds.', [
        S('Show 1 hundred', B(100), '“We count these: hundreds. Not tens.”'),
        S('Make 1 thousand', B((10, 0, 0)), '“**10** of them make 1,000.”'),
        S('Make 7 thousands', E('7 × 10 = **70**'), '“7 thousands is **70** hundreds.”')],
        ('How many hundreds are in 3,000?', '30', '300'), use='hundreds blocks')], short='How many hundreds?')]

D['g3-multiply-a-2-digit-number-by-a-1-digit-number'] = [Q('34 × 6 = 204', '204', [
    W('184', 'Forgot the 2 new tens', 'Multiplied: 4 × 6 = 24, wrote 4 and forgot the 2 tens. Then 3 × 6 = 18: 184.', 'Write the 2 new tens. Add them.', [
        S('Multiply the ones', C(' 34', '  6', '×', hi=2, ans='  4'), '“4 × 6 = 24. That is 2 tens and 4 ones.”'),
        S('Write the 2 new tens', C(' 34', '  6', '×', top={1: '2'}, hi=1, ans='  4'), '“I write the **2** over the tens, so I do not forget it.”'),
        S('Multiply the tens, add 2', C(' 34', '  6', '×', top={1: '2'}, ans='204'), '“3 × 6 = 18 and 18 + 2 = 20 tens. The answer is **204**.”')],
        ('26 × 4 =', '104', '84'), use=BLOCKS),
    W('1,824', 'Wrote 18 and 24', 'Wrote 18 tens and 24 ones next to each other. 24 ones is 2 tens and 4 ones.', 'Add the 2 parts: 180 + 24.', [
        S('Break apart 34', B(34), '“34 is 30 and 4.”'),
        S('Multiply each part', GM([30, 4], [6], [[180, 24]]), '“30 × 6 = 180 and 4 × 6 = 24.”'),
        S('Add the parts', E('180 + 24 = **204**'), '“Add them. Do not write them side by side.”')],
        ('26 × 4 =', '104', '824'), use=BLOCKS)], short='34 × 6'),
    Q('71 × 3 = 213', '213', [
    W('73', 'Multiplied only the ones', 'Multiplied 1 × 3 = 3 and copied the 7. The 7 tens need × 3 too.', 'Multiply the ones and the tens.', [
        S('Make 3 groups of 71', B((0, 21, 3)), '“71 × 3 = 3 × 71. 3 groups of 7 tens is **21 tens**. 3 groups of 1 is 3.”'),
        S('Multiply the ones', C(' 71', '  3', '×', hi=2, ans='  3'), '“1 × 3 = 3. Now the tens.”'),
        S('Multiply the tens', C(' 71', '  3', '×', hi=1, ans='213'), '“7 × 3 = 21 tens. The answer is **213**.”')],
        ('52 × 3 =', '156', '56'), show=2, use=BLOCKS)], short='71 × 3')]

D['g3-multiply-a-3-digit-number-by-a-1-digit-number'] = [Q('214 × 4 = 856', '856', [
    W('846', 'Forgot the new ten', 'Multiplied 4 × 4 = 16, wrote 6 and forgot the 1 new ten.', 'Write the new ten. Then add it.', [
        S('Multiply the ones', C(214, '  4', '×', hi=2, ans='  6'), '“4 × 4 = 16. That is 1 ten and 6 ones.”'),
        S('Write the new ten', C(214, '  4', '×', top={1: '1'}, hi=1, ans=' 56'), '“1 × 4 = 4. Add the new ten: 4 + 1 = **5**.”'),
        S('Multiply the hundreds', C(214, '  4', '×', top={1: '1'}, ans='856'), '“2 × 4 = 8. The answer is **856**.”')],
        ('317 × 3 =', '951', '931'), use=BLOCKS),
    W('8,416', 'Wrote 16 in the ones', 'Wrote 8, 4 and 16 next to each other. One place holds only 1 digit.', '16 ones is 1 ten and 6 ones.', [
        S('Break apart 214', B(214), '“2 hundreds, 1 ten, 4 ones.”'),
        S('Multiply each part', GM([200, 10, 4], [4], [[800, 40, 16]]), '“800, 40 and 16.”'),
        S('Add the parts', E('800 + 40 + 16', '= **856**'), '“40 + 16 = 56. The answer is **856**.”')],
        ('317 × 3 =', '951', '9,321'), use=BLOCKS)], short='214 × 4'),
    Q('Estimate 600, then 198 × 3 = 594', '600, 594', [
    W('600 and 600', 'Stopped at the estimate', 'Used the estimate as the answer. 198 is less than 200, so the answer is less than 600.', '198 is 200 − 2. Take away 3 groups of 2.', [
        S('Compare 198 and 200', L(200, (198, 200, '+ 2')), '“198 is **2** less than 200.”'),
        S('Take away 3 groups of 2', BM([(198, '198', 'b'), (45, '2', 'y')] * 3, top='600'), '“198 × 3 = 3 × 198. 3 groups of 200 is 600. Each group has 2 too many.”'),
        S('Work it out', E('3 × 2 = 6', '600 − 6 = **594**'), '“600 is close. The answer is **594**.”')],
        ('99 × 4 =', '396', '400')),
    W('598', 'Took away 2 only once', 'Used 200 × 3 = 600, then **600 − 2 = 598**. Each of the 3 groups is 2 too big.', 'Take away 2 for each group: 6.', [
        S('Show 3 groups of 200', BM([(200, '200', 'b')] * 3, top='600'), '“200 × 3 = 3 × 200 = 600. But each group must be 198.”'),
        S('Take 2 from each group', G(2, 2, 2, w='− 2', c='y'), '“2 + 2 + 2 = **6**. Take away 6, not 2.”'),
        S('Subtract', E('600 − 6 = **594**'), '“198 × 3 = **594**.”')],
        ('99 × 4 =', '396', '399'))], short='198 × 3')]

D['g3-divide-a-3-digit-number-by-a-1-digit-number'] = [Q('636 ÷ 6 = 106', '106', [
    W('16', 'Left out the 0 tens', 'Wrote 1 and 6 but no 0 for the tens. The 1 is 1 **hundred**.', 'Write 0 in the tens place.', [
        S('Break apart 636', BM([(600, '600', 'b'), (150, '36', 'y')], top='636'), '“600 and 36. Both are easy to divide by 6.”'),
        S('Divide each part', TB(['600 ÷ 6', '36 ÷ 6'], ['100', '6'], z=24, hi=[(1, None)]), '“600 ÷ 6 = 100. 36 ÷ 6 = 6.”'),
        S('Write each place', TB(['H', 'T', 'O'], ['1', '0', '6'], h=1, hi=[(1, 1)]), '“1 hundred, **0** tens, 6 ones: **106**.”')],
        ('824 ÷ 8 =', '103', '13'), show=2, use=BLOCKS),
    W('1,006', 'Wrote 100 and 6', 'Wrote 100 and 6 next to each other. They must be added.', 'Add the parts: 100 + 6.', [
        S('Break apart 636', BM([(600, '600', 'b'), (150, '36', 'y')], top='636'), '“600 ÷ 6 = 100 and 36 ÷ 6 = 6.”'),
        S('Show 100 and 6', B(106), '“1 hundred and 6 ones.”'),
        S('Add the parts', E('100 + 6 = **106**'), '“636 ÷ 6 = **106**. It is less than 636.”')],
        ('824 ÷ 8 =', '103', '1,003'), use=BLOCKS)], short='636 ÷ 6'),
    Q('848 cm ÷ 4 = 212 cm', '212', [
    W('424', 'Divided by 2', 'Made 2 pieces, not 4: **848 ÷ 2 = 424**.', '4 pieces: halve, then halve again.', [
        S('Draw the string', BM([(1, '?', 'l')] * 4, top='848 cm'), '“How many equal pieces? **4**.”'),
        S('Halve and halve again', BM([(2, '424', 'b')] * 2, [(1, '212', 'y')] * 4, top='848 cm'), '“2 pieces of 424. Halve them: 4 pieces of **212**.”'),
        S('Check each place', TB(['8 H ÷ 4', '4 T ÷ 4', '8 O ÷ 4'], ['2', '1', '2'], h=1, hi=[(1, None)]), '“2 hundreds, 1 ten, 2 ones. 1 piece is **212 cm**.”')],
        ('484 cm in 4 equal pieces. 1 piece?', '121 cm', '242 cm'), use='string'),
    W('844', 'Subtracted 4', 'Took away 4: **848 − 4 = 844**. The string is shared into 4 pieces.', 'Cut into equal pieces: divide.', [
        S('Cut the string', BM([(1, '?', 'l')] * 4, top='848 cm'), '“4 equal pieces. Can 1 piece be 844? **No**.”'),
        S('Share the blocks', TB(['8 H ÷ 4', '4 T ÷ 4', '8 O ÷ 4'], ['2', '1', '2'], h=1, hi=[(1, None)]), '“Share the hundreds, the tens, the ones.”'),
        S('Write the answer', B(212), '“2 hundreds, 1 ten, 2 ones. **848 ÷ 4 = 212**”')],
        ('484 cm in 4 equal pieces. 1 piece?', '121 cm', '480 cm'), use='string')], short='The string')]


# ================================================================ fractions and tenths
STR = 'fraction strips'
D['g3-add-two-or-more-fractions'] = [Q('3/8 + 1/8 = 4/8', '4/8', [
    W('4/16', 'Added the bottoms too', 'Added the tops and the bottoms: 3 + 1 = 4 and 8 + 8 = 16. The parts are still eighths.', 'The size of the parts stays: eighths.', [
        S('Show both fractions', FR((3, 8, '3/8'), (1, 8, '1/8', 'y')), '“3 eighths and 1 eighth. The parts are the same size.”'),
        S('Put them in 1 bar', BM([(1, '1/8', 'b')] * 3 + [(1, '1/8', 'y')] + [(1, '', 'w')] * 4), '“1 bar still has **8** parts, not 16. 4 parts are colored.”'),
        S('Write the answer', FR((4, 8, '4/8')), '“3 eighths and 1 eighth is **4 eighths**.”')],
        ('2/6 + 3/6 =', '5/6', '5/12'), use=STR)], short='First sum'),
    Q('3/5 + 4/5 = 7/5 = 1 2/5', '7/5 = 1 2/5', [
    W('1 7/5', 'Kept all 7 fifths', 'Wrote 1 whole but kept all 7 fifths. 5 of the 7 fifths make the whole.', '5 fifths make 1 whole. 2 are left.', [
        S('Show 7 fifths', FR((7, 5)), '“3 fifths and 4 fifths is **7 fifths**.”'),
        S('Take out 1 whole', MM((FR((5, 5)), '1'), (FR((2, 5, '', 'y')), '2/5'), v=1), '“5 fifths make 1 whole. 7 − 5 = **2** fifths are left.”'),
        S('Write the mixed number', E('7/5 = **1 2/5**'), '“1 whole and 2 fifths.”')],
        ('4/6 + 3/6 as a mixed number:', '1 1/6', '1 7/6'), use=STR),
    W('2/5', 'Forgot the whole', 'Took out 5 fifths to make 1 whole, but wrote only the 2 fifths that are left. The answer is more than 1 whole.', 'Write the 1 whole and what is left.', [
        S('Show 7 fifths', FR((7, 5)), '“1 bar is full. The next bar has 2 parts.”'),
        S('Name each bar', MM((FR((5, 5)), '1'), (FR((2, 5, '', 'y')), '2/5'), v=1), '“The full bar is **1**. The next bar is 2/5.”'),
        S('Write both', E('**1 2/5**'), '“1 and 2/5. More than 1 whole.”')],
        ('4/6 + 3/6 as a mixed number:', '1 1/6', '1/6'), use=STR)], short='Second sum')]

D['g3-subtract-two-fractions'] = [Q('11/6 − 5/6 = 6/6 = 1', '6/6 = 1', [
    W('6/0', 'Subtracted the bottoms too', 'Subtracted the tops and the bottoms: 11 − 5 = 6 and 6 − 6 = 0. The size of the parts does not change: they are still sixths.', 'Take away parts. They are still sixths.', [
        S('Show 11 sixths', FR((11, 6)), '“1 bar has 6 parts. 11 sixths is almost 2 bars.”'),
        S('Cross out 5 sixths', FR((11, 6, '', 'b', 5)), '“Take away 5. **6 sixths** are left. The parts did not change.”'),
        S('Look at what is left', FR((6, 6, '6/6')), '“6 out of 6 parts: 1 full bar. 6/6 = **1**.”')],
        ('9/4 − 5/4 =', '4/4 = 1', '4/0'), use=STR),
    W('6', 'Thinks 6/6 is 6', 'Got 6/6 and wrote 6. 6/6 is 6 **parts** of 1 bar, so it is 1 whole.', '6 sixths fill 1 bar: 1 whole.', [
        S('Show 6 sixths', BM([(1, '1/6', 'b')] * 6), '“Count: 1, 2, 3, 4, 5, 6 sixths.”'),
        S('How many full bars?', MM((FR((6, 6)), '6/6'), (FR((1, 1)), '1'), v=1), '“6 sixths are as long as **1** whole bar.”'),
        S('Write the whole number', E('6/6 = **1**'), '“6 parts, but only **1** whole.”')],
        ('9/4 − 5/4 as a whole number:', '1', '4'), use=STR)], short='First one'),
    Q('7/9 − 5/9 = 2/9', '2/9', [
    W('12/9', 'Added', 'Added the tops: **7 + 5 = 12**. The sign is −.', 'Circle the sign. Take away.', [
        S('Circle the sign', E('7/9 ((−)) 5/9'), '“Minus: take away. The answer is less than 7/9.”'),
        S('Cross out 5 ninths', FR((7, 9, '', 'b', 5)), '“7 ninths. Take away 5. How many are left? **2**.”'),
        S('Write what is left', FR((2, 9, '2/9')), '“2 ninths are left: **2/9**.”')],
        ('5/8 − 2/8 =', '3/8', '7/8'), use=STR)], short='Second one')]

D['g3-tenths-as-fractions'] = [Q('Shaded 7/10, not shaded 3/10', '7/10 and 3/10', [
    W('7/3', 'White parts on the bottom', 'Counted 7 shaded and 3 white and wrote 7 over 3. The bottom number must count **all** the parts, shaded and white: 10.', 'Bottom: count all the parts.', [
        S('Count all the parts', FR((0, 10)), '“1, 2, 3 ... **10** equal parts. 10 goes on the bottom.”'),
        S('Count the shaded parts', FR((7, 10, '', 'y')), '“**7** are shaded. 7 goes on top.”'),
        S('Write both fractions', E('shaded **7/10**', 'white **3/10**'), '“7 out of 10 are shaded. 3 out of 10 are not.”')],
        ('Draw 10 equal parts. Shade 4. What fraction is shaded?', '4/10', '4/6'), show=0, use='a paper strip in 10 parts'),
    W('10/7', 'Upside down', 'Put all the parts, 10, on top. The number of all the parts goes on the bottom.', 'Top: shaded. Bottom: all the parts.', [
        S('Look at 1 part', FR((1, 10, '1/10', 'y')), '“1 part out of 10 is 1/10. The 10 is on the **bottom**.”'),
        S('Count the tenths', FR((7, 10, '7/10', 'y')), '“7 parts out of 10 is **7/10**.”'),
        S('Write both fractions', E('shaded **7/10**', 'white **3/10**'), '“Both have 10 on the bottom.”')],
        ('Draw 10 equal parts. Shade 4. What fraction is shaded?', '4/10', '10/4'), use='a paper strip in 10 parts'),
    W('3/10 shaded', 'Mixed up the 2 fractions', 'Counted right but wrote 3/10 for shaded and 7/10 for not shaded.', 'Point to the word. Then count.', [
        S('Point to the shaded parts', FR((7, 10, '', 'y')), '“Shaded means colored. Count the yellow: **7**.”'),
        S('Point to the white parts', BM([(7, '7 shaded', 'y'), (3, '3 not', 'w')], top='10 parts'), '“Not shaded means white. Count the white: **3**.”'),
        S('Write both fractions', E('shaded **7/10**', 'white **3/10**'), '“Together they make 10 tenths. That is the whole bar.”')],
        ('Draw 10 equal parts. Shade 4. What fraction is shaded?', '4/10', '6/10'), use='a paper strip in 10 parts')])]

def ot(a, b, dot=1):
    """The place value chart of the exit slide: a red counters of 1 and b pink counters of 0.1."""
    s = ''.join(f"<rect x='{x}' y='3' width='140' height='34' fill='{c}' stroke='{INK}' stroke-width='2.5'/><rect x='{x}' y='37' width='140' height='88' fill='#fff' stroke='{INK}' stroke-width='2.5'/>" + tx(x + 70, 27, w, 20, INK) for x, w, c in ((3, 'Ones', '#F6D3CC'), (143, 'Tenths', '#F8DCE8')))
    for x0, n, w, c in ((3, a, '1', '#E07A6C'), (143, b, '0.1', '#EBA3C4')):
        for i in range(n): x, y = x0 + 26 + i % 4 * 30, 60 + i // 4 * 34; s += f"<circle cx='{x}' cy='{y}' r='14' fill='{c}' stroke='{INK}' stroke-width='1.6'/>" + tx(x, y + 5, w, 13, INK)
    return SV(286, 128, s + (f"<circle cx='143' cy='112' r='6' fill='{INK}'/>" if dot else ''))
def tenth_line(m): return NL(0, 1, .1, t=[(0, '0'), (.5, '0.5'), (1, '1')], m=m)

D['g3-tenths-as-decimals'] = [Q('7 tenths = 7/10 = 0.7', '7/10, 0.7', [
    W('7/1', 'Forgot that tenths means 10', 'Wrote 7 over 1. The word “tenths” tells us that 1 whole has **10** equal parts, so 10 goes on the bottom.', 'Tenths: 10 on the bottom.', [
        S('Cut 1 whole in tenths', FR((0, 10)), '“Tenths: **10** equal parts in 1 whole.”'),
        S('Color 7 tenths', FR((7, 10, '7/10')), '“7 of the 10 parts: **7/10**.”'),
        S('Write it 2 ways', E('7/10 = **0.7**'), '“7 tenths. Fraction 7/10, decimal 0.7.”')],
        ('Write 3 tenths as a fraction.', '3/10', '3/1'), use='a strip in 10 parts'),
    W('0.07', 'Put the 7 in hundredths', 'Wrote an extra 0. 0.07 is 7 hundredths. Tenths is the **first** place after the dot.', 'Tenths: the first place after the dot.', [
        S('Compare 0.7 and 0.07', DG((70, '0.7'), (7, '0.07')), '“7 full columns is 7 tenths. 7 small squares is much less.”'),
        S('Use the chart', TB(['Ones', '.', 'Tenths'], ['0', '.', '7'], h=1, hi=[(1, 2)]), '“The 7 goes in the first place after the dot.”'),
        S('Write it 2 ways', E('7/10 = **0.7**'), '“7 tenths is **0.7**. No extra 0.”')],
        ('Write 3 tenths as a decimal.', '0.3', '0.03'), use='a place value chart'),
    W('7.10', 'Changed the line to a dot', 'Used the numbers of 7/10 with a dot: 7.10. That is more than 7. 7 tenths is less than 1.', '0 ones and 7 tenths: 0.7.', [
        S('Is it more than 1?', FR((7, 10)), '“The bar is not full. 7 tenths is **less than 1**.”'),
        S('Use the chart', TB(['Ones', '.', 'Tenths'], ['0', '.', '7'], h=1, hi=[(1, 0)]), '“There are **0** ones. There are 7 tenths.”'),
        S('Find it on the line', tenth_line([(.7, '0.7', 'r')]), '“7 jumps of 1 tenth. 7/10 = **0.7**.”')],
        ('Write 3 tenths as a decimal.', '0.3', '3.10'), use='a place value chart')])]

D['g3-tenths-on-a-place-value-chart'] = [Q('3 ones and 5 tenths = 3.5', '3.5', [
    W('8', 'Counted all the counters', 'Counted every counter as 1: **3 + 5 = 8**. The pink counters are only 1 tenth each.', '10 pink counters make 1 red counter.', [
        S('Compare the counters', FR((1, 1, '1', 'r'), (1, 10, '0.1 ', '#EBA3C4')), '“Red is 1 whole. Pink is only 1 tenth of it.”'),
        S('Count each column', ot(3, 5), '“**3** ones. **5** tenths. Do not add them.”'),
        S('Write the number', TB(['Ones', '.', 'Tenths'], ['3', '.', '5'], h=1, hi=[(1, None)]), '“3 ones and 5 tenths is **3.5**.”')],
        ('Draw 2 ones and 4 tenths. Write the number.', '2.4', '6'), use='place value counters'),
    W('35', 'Left out the dot', 'Wrote 3 and 5 with no dot. 35 is 3 tens and 5 ones.', 'Write the dot after the ones.', [
        S('Count each column', ot(3, 5), '“3 ones and 5 tenths. Point to the dot.”'),
        S('Write the dot', TB(['Ones', '.', 'Tenths'], ['3', '.', '5'], h=1, hi=[(1, 1)]), '“The **dot** goes after the ones.”'),
        S('Find it on the line', NL(3, 4, .1, t=[(3, '3'), (4, '4')], m=[(3.5, '3.5', 'r')]), '“**3.5** is between 3 and 4. It is not 35.”')],
        ('Draw 2 ones and 4 tenths. Write the number.', '2.4', '24'), use='place value counters')], short='Write the number'),
    Q('Wafa is not right: 0.9, then 1', 'No, 1', [
    W('Yes, 0.10', 'Counted 9, 10 after the dot', 'Read the digits after the dot like 9, 10. But 10 tenths is 1 whole.', '10 tenths make 1.', [
        S('Show 9 tenths', FR((9, 10, '0.9')), '“9 tenths. 1 part is empty.”'),
        S('Add 1 tenth', FR((10, 10, '1')), '“10 tenths. The bar is full. That is **1**.”'),
        S('Look at the line', NL(0, 1.2, .1, t=[(0, '0'), (.9, '0.9'), (1.2, '1.2')], m=[(1, '1', 'r')]), '“0.8, 0.9, then **1**. Wafa is not right: **No**.”')],
        ('Count in tenths: 1.8, 1.9, ?', '2', '1.10'), use='a strip in 10 parts')], short='After 0.9')]
