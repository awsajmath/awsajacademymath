"""Kindergarten: the wrong answers of the exit questions changed by goal_match (batch kb)."""
from kit import *
import k_1, k_2
from k_1 import fr, beads, teen, tb2, track, NL, FR1, FR2, TRACK, BLOCKS
from k_2 import P, SO, SQR, sided, hop, patt, circ, rect, path, tx, rows3, item, COUNT, TRI, REC, CNT, INK, YEL

D = {}

# ---------------------------------------------------------------- facts to 10
D['k-fact-families-the-eight-facts'] = [Q('2 + 5 = 7, 7 = 5 + 2, 7 − 2 = 5, 2 = 7 − 5', '7, 2, 5, 2', [
    W('9 for 7 − 2', 'Added, did not subtract', 'Added 7 and 2. The sign says take away.', 'Take away: the answer is smaller than 7.', [
        S('Circle the sign', E('7 ((−)) 2'), '“This sign says **take away**.”'), S('Cross out 2', P('rrrr|rrr', x=2), '“7 counters. Take 2 away.”'),
        S('Count what is left', PW(7, 2, 5, hi=1), '“5 are left. **7 − 2 = 5**”')], ('6 − 1 =', '5', '7'), use=COUNT),
    W('12 for 5 + □', 'Added all the numbers', 'Added 7 and 5. But 7 is the whole. The 5 is in the 7.', '7 is all of it. Find the other part.', [
        S('Find the whole', PW(7, 5, '?', hi='w'), '“7 is all of it. 5 is 1 part.”'), S('Show 7. Point to 5', P('rrrrryy', hi=(0, 5)), '“5 are red. How many are yellow? **2**.”'),
        S('Write the other part', PW(7, 5, 2, hi=1), '“7 is 5 and **2**. **7 = 5 + 2**”')], ('6 = 4 + _', '2', '10'), use='2-color counters'),
    W('5 for 7 − 5', 'Wrote the part that went away', 'Wrote 5. That is the part we take away, not the part that is left.', 'Take 1 part away. The other part is left.', [
        S('Show the 2 parts', PW(7, 2, 5), '“7 is 2 and 5.”'), S('Cover the 5', PW(7, 2, '', hi=0), '“I take 5 away. What do I see? **2**.”'),
        S('Write the fact', E('**2** = 7 − 5'), '“2 are left. **2 = 7 − 5**”')], ('The whole is 8. The parts are 3 and 5. 8 − 3 =', '5', '3'), show=1, use='a part-whole model and a card')])]

D['k-add-or-subtract-1-or-2'] = [Q('8 + 2 = 10', '10', [
    W('9', 'Said 8 again', 'Counted on but said 8 first: 8, 9. That is only 1 more.', '8 is done. Say 9, 10.', [
        S('Put your finger on 8', NL(5, 10, 1, W=240, m=[(8, 'start', 'b')]), '“I am on 8. I do not count yet.”'), S('Do 1 jump', hop(8, 9, 5, 10), '“1 jump. I land on 9. 1 more jump to go.”'),
        S('Do 2 jumps', hop(8, 10, 5, 10), '“1, 2. I land on 10. **8 + 2 = 10**”')], ('6 + 2 =', '8', '7'), show=2, use='a number line'),
    W('6', 'Jumped back', 'Took 2 away from 8. The sign says add.', 'Plus: jump forward.', [
        S('Circle the sign', E('8 ((+)) 2'), '“Plus or minus? **Plus**. Put more.”'), S('Show 8. Put 2 more', P('bbbbb|bbbyy'), '“8, and 2 more.”'),
        S('Count on', P('bbbbb|bbbyy', (7, 8)), '“8 ... 9, **10**. **8 + 2 = 10**”')], ('4 + 2 =', '6', '2'), use=COUNT)], short='8 + 2'),
    Q('4 − 1 = 3', '3', [
    W('5', 'Jumped forward', 'Added 1. The sign says take away.', 'Minus: jump back.', [
        S('Circle the sign', E('4 ((−)) 1'), '“Plus or minus? **Minus**. Take away.”'), S('Take 1 away', P('bbbb', x=1), '“4 counters. 1 goes away.”'),
        S('Jump back 1', hop(4, 3, 0, 6), '“1 back from 4 is 3. **4 − 1 = 3**”')], ('6 − 1 =', '5', '7'), use=COUNT)], short='4 − 1')]

# ---------------------------------------------------------------- shapes
FIVE = lambda **r: SO(*[(t, 'g', l, {'ring': 1} if l in r else {}) for t, l in zip(('cylinder', 'cone', 'cube', 'pyramid', 'sphere'), 'ABCDE')], z=62)
D['k-recognise-and-name-3d-shapes'] = [Q('The cone is B. The pyramid is D', 'B, D', [
    W('A for the cone', 'Both have a round face', 'Circled the cylinder. It has round faces too, but it has no point.', 'A cone has 1 round face and a point.', [
        S('Touch the top of each', SO(('cylinder', 'g', 'flat top', {}), ('cone', 'g', 'point', {})), '“This top is flat. This top is a **point**.”'), S('Name them', SO(('cylinder', 'g', 'cylinder', {}), ('cone', 'g', 'cone', {})), '“Like a can: cylinder. Like a party hat: **cone**.”'),
        S('Circle the cone', FIVE(B=1, D=1), '“A round face and a point: **B**. The pyramid is **D**.”')], ('Show a can and a party hat. Which one is the cone?', 'the hat', 'the can'), use='a can and a party hat'),
    W('B for the pyramid', 'Both have a point', 'Mixed up the cone and the pyramid. Both have a point. Only the cone has a curved side.', 'A pyramid has flat faces.', [
        S('Touch the points', SO(('cone', 'g', 'point', {}), ('pyramid', 'g', 'point', {})), '“They both have a **point**. What is different?”'), S('Touch the sides', SO(('cone', 'g', 'curved', {}), ('pyramid', 'g', 'flat', {})), '“This side is curved. These sides are **flat**.”'),
        S('Circle the pyramid', FIVE(B=1, D=1), '“Flat sides and a point: **D**. The cone is **B**.”')], ('Show a cone and a pyramid. Which one has flat sides?', 'the pyramid', 'the cone'), use='a solid cone and pyramid'),
    W('C for the pyramid', 'Saw only the flat faces', 'Circled the cube. It has flat faces too, but it has no point at the top.', 'Look for the point at the top.', [
        S('Touch the top of each', SO(('cube', 'g', 'flat top', {}), ('pyramid', 'g', 'point', {})), '“This top is flat. This top is a **point**.”'), S('Name them', SO(('cube', 'g', 'cube', {}), ('pyramid', 'g', 'pyramid', {})), '“Like a block: cube. Like a tent: **pyramid**.”'),
        S('Circle the pyramid', FIVE(B=1, D=1), '“Flat faces and a point: **D**. The cone is **B**.”')], ('Show a block and a tent shape. Which one is the pyramid?', 'the tent shape', 'the block'), use='a solid cube and pyramid')])]

G3 = dict(A=('cube', 'r'), B=('sphere', 'r'), C=('cone', 'b'), D=('prism', 'b'))
so3 = lambda ls, w=None: SO(*[(*G3[l], (w or {}).get(l, l), {}) for l in ls])
D['k-sort-3-d-shapes'] = [Q('Flat: A, D. Curved: B, C. By shape', 'A, D · B, C · by shape', [
    W('A, B and C, D', 'Sorted by color', 'Put red with red and blue with blue. The hoops say flat faces and curved surface.', 'Read the hoops. Look for flat or curved.', [
        S('Look at A and B', so3('AB'), '“Both are red. Do they both have a curved surface? **No**.”'), S('Feel each one', so3('ABCD', dict(A='flat', B='curved', C='curved', D='flat')), '“Flat. Curved. Curved. Flat.”'),
        S('Put the same ones together', MM((so3('AD'), 'flat'), (so3('BC'), 'curved'), v=1), '“Flat: **A, D**. Curved: **B, C**. We sort **by shape**.”')], ('A red ball, a red box, a blue ball. Which 2 are curved?', 'the 2 balls', 'the 2 red ones'), show=2, use='solid shapes and 2 hoops'),
    W('C with the flat ones', 'Felt only the bottom', 'Put the cone with the flat ones. A cone has 1 flat face, but its side is curved.', 'Is there any curved part? Then it is curved.', [
        S('Feel the bottom', SO(('cone', 'b', 'flat', {})), '“The bottom is flat. Is **all** of it flat?”'), S('Feel the side', SO(('cone', 'b', 'curved', {'rot': 90})), '“The side is **curved**. It can roll.”'),
        S('Put C with B', MM((so3('AD'), 'flat'), (so3('BC'), 'curved'), v=1), '“Curved: **B, C**. Only flat: **A, D**. The rule is **by shape**.”')], ('Does a can have only flat faces?', 'No', 'Yes'), use='a solid cone and 2 hoops'),
    W('Circled by color', 'Looked at the colors', 'Sorted well, but circled the wrong rule. Each hoop has red and blue.', 'Red and blue in 1 hoop? Then not color.', [
        S('Look at 1 hoop', so3('AD'), '“A is red. D is blue. Is the color the same? **No**.”'), S('Look at the other hoop', so3('BC'), '“B is red. C is blue. The rule is not color.”'),
        S('Say the rule', MM((so3('AD'), 'flat'), (so3('BC'), 'curved'), v=1), '“Flat: A, D. Curved: B, C. We sorted **by shape**.”')], ('Hoop 1: red and blue cubes. Hoop 2: red and blue balls. The rule?', 'by shape', 'by color'), show=0, use='solid shapes and 2 hoops')])]

SY = lambda **k: SH(dict(t='square', c='y', **k))
sm = lambda: SO(('triangle', 'r', 'A', {}), ('rectangle', 'b', 'B', {'rot': 90, 'ring': 1}), ('square', 'y', 'C', {'rot': 45, 'ring': 1}), ('circle', 'g', 'D', {}), ('pentagon', 'o', 'E', {}), z=62)
D['k-recognise-and-name-2d-shapes'] = [Q('The rectangle is B. The square is C', 'B, C', [
    W('Left out C', 'Thinks turning changes it', 'Thinks a turned square is not a square. Turning does not change a shape.', 'Turn the paper. Is it a square now?', [
        S('Look at C', SY(l='C', rot=45), '“It stands on a corner. Let us turn it.”'), S('Turn it slowly', SH(dict(t='square', c='y', rot=45), dict(t='square', c='y', rot=20), dict(t='square', c='y')), '“Is it a new shape? No. It is a **square**.”'),
        S('Circle both shapes', sm(), '“4 sides, all the same: **C**. The rectangle is **B**.”')], ('Turn a square card on 1 corner. What shape is it?', 'square', 'diamond'), use='a paper square'),
    W('Left out B', 'Thinks it must lie down', 'Did not circle the rectangle, because it stands up. It is still a rectangle.', 'Turn it. It is the same shape.', [
        S('Look at B', SO(('rectangle', 'b', 'B', {'rot': 90})), '“It stands up. Let us turn it.”'), S('Turn it', SO(('rectangle', 'b', '', {'rot': 90}), ('rectangle', 'b', '', {})), '“Now it lies down. It is a **rectangle**.”'),
        S('Circle both shapes', sm(), '“2 long sides, 2 short sides: **B**. The square is **C**.”')], ('Stand a rectangle card up. What shape is it?', 'rectangle', 'not a rectangle'), use='a paper rectangle'),
    W('E', 'Did not count the sides', 'Circled E. It has 5 sides. A square and a rectangle have 4 sides.', 'Count the sides. We need 4.', [
        S('Count the sides of E', SO(('pentagon', 'o', 'E', {'sides': 1})), '“1, 2, 3, 4, **5**. That is 1 too many.”'), S('Count the sides of C', SY(l='C', rot=45, sides=1), '“1, 2, 3, **4**. All the same. A **square**.”'),
        S('Circle both shapes', sm(), '“4 sides each: rectangle **B**, square **C**.”')], ('How many sides does a rectangle have?', '4', '5'), use='paper shapes')])]

G2 = dict(A=('square', 'r', {'rot': 45}), B=('triangle', 'b', {}), C=('square', 'y', {}), D=('triangle', 'g', {'rot': 20}))
so2 = lambda ls, up=0: SO(*[(G2[l][0], G2[l][1], l, {} if up else G2[l][2]) for l in ls])
two = lambda: MM((so2('BD'), 'triangles'), (so2('AC'), 'squares'), v=1)
D['k-sort-2d-shapes'] = [Q('Triangles B, D. Squares A, C. By shape', 'B, D · A, C · by shape', [
    W('Left out A', 'Thinks a turned one is new', 'Put only C with the squares. A is turned, but it is a square too.', 'Turn the paper. Is it a square now?', [
        S('Look at A and C', so2('AC'), '“They look different. Let us turn A.”'), S('Turn A', so2('AC', 1), '“Now what are they? **Squares**.”'),
        S('Put A with C', two(), '“Squares: **A, C**. Triangles: **B, D**. The rule is **by shape**.”')], ('Cut out 2 squares. Turn 1 of them. How many squares?', '2', '1'), use='paper shapes and 2 hoops'),
    W('A with the triangles', 'Saw the point at the top', 'A has a point at the top, like a triangle. But A has 4 sides.', 'Count the sides of A.', [
        S('Count the sides of B', sided(TRI, '#7A9AC2', 'B'), '“1, 2, 3. A triangle has **3** sides.”'), S('Count the sides of A', SH(dict(t='square', c='r', l='A', rot=45, sides=1)), '“1, 2, 3, **4**. A is not a triangle.”'),
        S('Put A with the squares', two(), '“Squares: **A, C**. Triangles: **B, D**. The rule is **by shape**.”')], ('Hold a square card on 1 corner. Triangle or square?', 'square', 'triangle'), use='paper shapes and 2 hoops'),
    W('Circled by color', 'Looked at the colors', 'Saw many colors. But the 2 squares are not the same color.', 'Same color in 1 hoop? No. Then not color.', [
        S('Look at the squares', so2('AC'), '“Pink and yellow. Is the color the same? **No**.”'), S('Count the sides', SH(dict(t='square', c='r', l='A', sides=1), dict(t='square', c='y', l='C', sides=1)), '“4 sides and 4 sides. The **shape** is the same.”'),
        S('Say the rule', two(), '“Triangles: B, D. Squares: A, C. We sorted **by shape**.”')], ('Hoop 1: red and blue triangles. Hoop 2: red and blue squares. The rule?', 'by shape', 'by color'), show=0, use='paper shapes and 2 hoops')])]

def pt(s, new=0, hi=()):
    """The pattern line of the exit: t yellow triangle, s blue square, _ an empty box; the last new ones and the places in hi are yellow behind."""
    c = 50; o = ''; n = len(s)
    for i, k in enumerate(s):
        x = 4 + i * c
        if i in hi or i >= n - new: o += f"<rect x='{x}' y='4' width='{c}' height='{c}' rx='9' fill='#FFE79A'/>"
        o += path(f'M{x + 25} 10L{x + 44} 46L{x + 6} 46Z', '#F2A93B') if k == 't' else rect(x + 7, 11, 36, 36, '#2F66C9') if k == 's' else f"<rect x='{x + 6}' y='10' width='38' height='38' rx='9' fill='#fff' stroke='{INK}' stroke-width='2.4' stroke-dasharray='6 5'/>"
    return SV(8 + n * c, 58, o)
D['k-patterns-with-2d-and-3d-shapes'] = [Q('Triangle, square, square. Next: triangle, square', 'triangle, square', [
    W('Drew square, triangle', 'Did not start the part again', 'Drew a square first. But the 2 squares are done. The part starts again with a triangle.', 'The part is done. Start again.', [
        S('Find the part that repeats', pt('tss', hi=(0, 1, 2)), '“Triangle, square, square. This part comes **again**.”'), S('Cut the pattern in parts', rows3(pt('tss'), pt('tss'), pt('__')), '“1 part. 2 parts. Now a **new** part starts.”'),
        S('Start the new part', rows3(pt('tss'), pt('tss'), pt('ts', 2)), '“A new part starts with **triangle, square**.”')], ('Clap, stamp, stamp, clap, stamp, stamp. What are the next 2?', 'clap, stamp', 'stamp, clap'), use='triangles and squares'),
    W('Drew 2 triangles', 'Thinks each shape comes 2 times', 'Saw 2 squares, so drew 2 triangles. Only 1 triangle comes before the squares.', 'Say it out loud: triangle, square, square.', [
        S('Say the pattern', rows3(pt('tss'), pt('tss')), '“Triangle, square, square. Triangle, square, square.”'), S('Count the triangles', pt('tss', hi=(0,)), '“How many triangles before the squares? **1**.”'),
        S('Say it again and draw', rows3(pt('tss'), pt('tss'), pt('ts', 2)), '“1 triangle, then a square: **triangle, square**.”')], ('Red, blue, blue, red, blue, blue. What are the next 2?', 'red, blue', 'red, red'), show=2, use='triangles and squares'),
    W('Circled 2 shapes', 'Stopped too soon', 'Circled triangle, square. The part has 2 squares. Then the triangle comes again.', 'Go on until the first shape comes again.', [
        S('Try triangle, square', rows3(pt('ts'), pt('ts')), '“Is this our pattern? **No**. We need 1 more square.”'), S('Go on to the next triangle', pt('tsst', hi=(3,)), '“The triangle comes **again** here. Stop before it.”'),
        S('Circle all 3 shapes', rows3(pt('tss', hi=(0, 1, 2)), pt('tss'), pt('ts')), '“Triangle, square, square repeats. Next: **triangle, square**.”')], ('Red, blue, blue, red, blue, blue. How many are in the part?', '3', '2'), use='triangles and squares')])]

# ---------------------------------------------------------------- numbers to 20
S7 = [S('Look at the frames', teen(7), '“**1** full frame. **7** more.”'), S('Look at 17 and 71', MM((B(17), '17'), (B(71), '71')), '“71 has 7 tens. We have **1** ten.”')]
D['k-count-within-20'] = [Q('17 counters. Next: 18, 19', '17, 18, 19', [
    W('71', 'Wrote the 7 first', 'We say **seven** first in seventeen. So the 7 was written first.', 'The ten goes first.', S7 + [
        S('Write the ten first', tb2(1, 7, 0), '“1 ten, 7 ones: **17**. Next: 18, 19.”')], ('Show 1 ten and 6 ones. What number?', '16', '61'), use=FR2),
    W('16', 'Missed 1 counter', 'Counted all the counters from 1 and missed one. Start at 10.', 'A full frame is 10. Count on.', [
        S('Look at the full frame', fr('r' * 10, lab=['10']), '“It is full. I do not count again. **10**.”'), S('Count on', fr('r' * 10, 'y' * 7, num=1), '“10 ... 11, 12, 13, 14, 15, 16, **17**.”'),
        S('Write the number', tb2(1, 7), '“There are **17**. Next: **18, 19**.”')], ('Show 10 counters and 4 more. How many?', '14', '13'), use=FR2),
    W('Next: 16, 15', 'Counted back', 'Wrote numbers that are smaller. Next means count on: 1 more each time.', 'After 17 comes 18.', [
        S('Count to 17', track(['15', '16', '17', '?', '?'], [2]), '“15, 16, 17 ... what is **next**?”'), S('Step on 1 each time', track(['15', '16', '17', '18', '19'], [3, 4], [(2, 3, ''), (3, 4, '')]), '“17, **18**, **19**.”'),
        S('Check on the line', NL(15, 20, 1, m=[(18, '18', 'r'), (19, '19', 'r')]), '“There are 17. Next: **18, 19**.”')], ('What are the next 2 numbers after 12?', '13, 14', '11, 10'), use=TRACK)])]

T2 = 'rr' + 'y' * 8
D['k-understand-10'] = [Q('8 more fill it. 10 ones make 1 ten', '10', [
    W('1', 'Told how many tens', 'Wrote 1. That is 1 ten. The box asks how many **ones** make it.', 'Count the ones in the frame.', [
        S('Read the word after the box', E('((ones)) make 1 ten.'), '“How many **ones**? I count the counters.”'), S('Count them all', fr(T2, num=1), '“1, 2, 3, 4, 5, 6, 7, 8, 9, **10**.”'),
        S('Join them', MM((B((0, 0, 10)), '10 ones'), (B(10), '1 ten')), '“**10** ones make 1 ten.”')], ('How many cubes are in 1 stick of ten?', '10', '1'), use=FR1),
    W('8', 'Counted only the new ones', 'Wrote 8, the counters we put in. The 2 that were there count too.', 'Count both colors.', [
        S('Count the red ones', fr('rr........', num=1), '“1, **2**. Now go on.”'), S('Count on in yellow', fr(T2, num=1), '“2 ... 3, 4, 5, 6, 7, 8, 9, **10**.”'),
        S('Put the parts together', PW(10, 2, 8, hi='w'), '“2 and 8 make 10. **10** ones make 1 ten.”')], ('Put 3 red and 7 blue on a ten frame. How many?', '10', '7'), use='a ten frame and 2-color counters'),
    W('Left empty boxes', 'Did not fill the frame', 'Stopped before the frame was full. A ten has no empty boxes.', '1 counter in each box.', [
        S('Look for empty boxes', fr('rryyy'), '“Is it full? **No**. Go on.”'), S('Put 1 in each box', fr(T2), '“Is it full now? **Yes**. 8 more.”'),
        S('Count them all', fr(T2, num=1), '“1, 2, 3 ... **10**. 10 ones make 1 ten.”')], ('A ten frame has 6 counters. How many more fill it?', '4', '3'), use=FR1)])]

D['k-understand-11-12-and-13'] = [k_1.D['k-understand-11-12-and-13'][0], Q('1 ten and 1 one is 11', '11', [
    W('2', 'Added 1 and 1', 'Put 1 and 1 together. But one of them is a **ten**. A ten is 10 ones.', '1 ten is 10. Then 1 more.', [
        S('Show 1 ten', B(10), '“This is 1 ten. It is **10**, not 1.”'), S('Put 1 more', teen(1), '“10 ... **11**.”'),
        S('Write the number', tb2(1, 1), '“1 ten and 1 one is **11**.”')], ('1 ten and 2 ones is _.', '12', '3'), use=BLOCKS),
    W('101', 'Wrote 10, then 1', 'Wrote 10 and 1 side by side. 11 has only 2 digits.', '1 ten, 1 one: 2 digits.', [
        S('Show 10 and 1', teen(1), '“10 and 1 more.”'), S('Write 1 digit in each box', tb2(1, 1), '“**1** ten. **1** one.”'),
        S('Find it on the track', track('9 10 11 12 13'.split(), [2], [(1, 2, '1 more')]), '“1 more than 10. It is **11**.”')], ('1 ten and 3 ones is _.', '13', '103'), use=FR2)], short='1 ten and 1 one')]

def beadq(n):
    """The bead question for 1 ten and o ones."""
    o = n - 10; name = {16: ('six', 'sixteen'), 17: ('seven', 'seventeen')}[n]; m = 14 if n == 16 else 18; end = f'“1 ten and {o} ones. There are **{n}**.”'
    on = ', '.join(str(i) for i in range(11, n))
    return [W(f'{n} ones', 'Counted the ten again', f'Wrote {n} ones. That is all the beads. 10 of them are the 1 ten.', 'The ten is done. Count only the white.', [
        S('Cover the red beads', beads(10, 0), '“10 red. This is the **1 ten**.”'), S('Count the white beads', SV(o * 24 + 18, 58, beads(0, o, 1)['s']), f'“{", ".join(str(i) for i in range(1, o))}, **{o}**. {o} ones.”'),
        S('Say the sentence', teen(o), end)], (f'Show {m} beads. 1 ten and how many ones?', str(m - 10), str(m)), use='beads or counters'),
      W(f'There are {o}{1}', 'Wrote the ones first', f'We say **{name[0]}** first in {name[1]}. So the {o} was written first.', 'The ten goes first.', [
        S('Show the number', B(n), f'“**1** ten. **{o}** ones.”'), S(f'Look at {n} and {o}1', MM((B(n), str(n)), (B(o * 10 + 1), f'{o}1')), f'“{o}1 has {o} tens. We have **1** ten.”'),
        S('Write the ten first', tb2(1, o, 0), end)], (f'Show 1 ten and {m - 10} ones. What number?', str(m), f'{m - 10}1'), use=BLOCKS),
      W(f'There are {o}', 'Counted the white beads', f'Counted only the {o} ones. The 10 red beads count too.', f'All the beads: 10 and {o}.', [
        S('Look at the string', beads(10, o), '“Red **and** white. We count all.”'), S('Start at 10', beads(10, o, 2), f'“10 ... {on}, **{n}**.”'),
        S('Write the number', tb2(1, o), end)], ('Show 10 red and 2 white beads. How many?', '12', '2'), use='beads or counters')]
D['k-understand-14-15-and-16'] = [Q('1 ten and 6 ones. There are 16', '6, 16', beadq(16))]
D['k-understand-17-18-and-19'] = [Q('1 ten and 7 ones. There are 17', '7, 17', beadq(17))]
