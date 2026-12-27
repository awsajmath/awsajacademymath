"""Pre-K: the wrong answers of the exit questions changed by goal_match (batch pkd)."""
from kit import *
import pk_3
from pk_3 import SV, tx, ln, rect, circ, oval, path, at, ring, pg, groups, scene, INK, RED, BLUE, TREE, HOUSE, SCHOOL, PARK, POND, BALL, CNT, P

D = {}
GRN, TEAL, PINK = '#4CAF50', '#2AB3A6', '#EC7FA9'


def tent(inside='', num=0):
    """The tent space of the slide. inside = 'tri', 'sq' or 'circ' on the space, num = 1 counts the sides."""
    t = pg((75, 34), (12, 144), (138, 144)); s = ln(75, 34, 75, 6, INK, 4) + path('M75 6L98 15L75 24Z', RED, 2)
    s += path(t, GRN if inside == 'tri' else '#F3F4F6', 3)
    if inside == 'sq': s += rect(25, 48, 100, 96, '#EF8E38') + path(t, 'none', 3, INK)
    if inside == 'circ': s += circ(75, 104, 40, '#F2C230') + path(t, 'none', 3, INK)
    return SV(170, 170, s + (tx(26, 84, 1, 24) + tx(124, 84, 2, 24) + tx(75, 166, 3, 24) if num else ''))
SIDES = SH(dict(t='triangle', c='g', sides=1), dict(t='square', c='o', sides=1))

D['pk-select-shapes-for-a-purpose'] = [Q('The triangle fits the tent', 'the triangle', [
    W('Circled the square', 'Did not count the sides', 'The tent has 3 sides. The square has 4 sides, so its corners stick out.', 'Count the sides: 1, 2, 3.', [
        S('Count the sides of the tent', tent(num=1), '“1, 2, 3 sides.”'), S('Count the sides of each shape', SIDES, '“3 sides here. 4 sides here.”'),
        S('Put the triangle in the tent', tent('tri'), '“I chose the **triangle** because it fits.”')], ('Draw a door with 4 sides. What fits: a square or a triangle?', 'the square', 'the triangle'), use='a triangle block and a square block'),
    W('Circled the circle', 'Did not look at the corners', 'A circle is round. The tent has straight sides and 3 corners.', 'Straight sides or round?', [
        S('Try the circle', tent('circ'), '“Does it fit? No. I see gaps.”'), S('Touch the sides of the tent', tent(num=1), '“The sides are straight. 1, 2, 3.”'),
        S('Put the triangle in the tent', tent('tri'), '“3 sides and 3 sides. The **triangle** fits.”')], ('Draw a round plate. What fits: a circle or a triangle?', 'the circle', 'the triangle'), show=0, use='a triangle block and a circle block'),
    W('Gave no reason', 'Chose it, did not say why', 'The triangle is right. But the exit also asks **why**.', 'Say: “because it fits.”', [
        S('Point to the shape', SH(dict(t='triangle', c='g')), '“I chose a triangle. Why?”'), S('Count the sides', tent(num=1), '“The tent has 3 sides. So does the triangle.”'),
        S('Say it all', tent('tri'), '“I chose the **triangle** because it fits the tent.”')], ('Choose a block for the wheel of a car. Say why.', 'a circle: it rolls', '“a circle”, no why'), show=2, use='a triangle block')])]


def roof(tri='', leg='', low='', word=''):
    """The roof with 2 spaces. tri / leg = 1 the piece is in its space. low = 'tri' the triangle point down below, 'up' point up, 'leg' the blue shape as on the slide, 'over' after the flip."""
    T, L = pg((92, 6), (174, 84), (10, 84)), pg((96, 6), (258, 6), (340, 84), (178, 84))
    s = path(T, PINK if tri else '#F3F4F6', 3) + path(L, TEAL if leg else '#F3F4F6', 3)
    X = {'tri': (pg((10, 108), (174, 108), (92, 186)), PINK), 'up': (pg((92, 108), (174, 186), (10, 186)), PINK), 'leg': (pg((178, 108), (340, 108), (258, 186), (96, 186)), TEAL), 'over': (pg((96, 108), (258, 108), (340, 186), (178, 186)), TEAL)}
    if low: s += path(X[low][0], X[low][1], 3) + (tx({'tri': 230, 'up': 230}.get(low, 48), 156, word, 26, RED) if word else '')
    return SV(350, 192 if low else 92, s)

D['pk-manipulate-shapes'] = [Q('Turn the triangle. Flip the blue shape', 'turn, then flip', [
    W('Turned the blue shape', 'A turn does not make it fit', 'It leans the wrong way. A turn does not change that. A flip does.', 'Flip it over, like bread.', [
        S('Turn it all the way around', roof(1, 0, 'leg', 'turn'), '“I turned it. It still leans the wrong way.”'), S('Flip it over', roof(1, 0, 'over', 'flip'), '“Now it leans the **same** way as the space.”'),
        S('Put it in', roof(1, 1), '“I **flip** the blue shape. It fits!”')], ('Cut out a paper foot. Make it fit your other foot.', 'flips it over', 'only turns it'), show=1, use='a paper copy of the blue shape'),
    W('Said “It does not fit”', 'Did not move the triangle', 'The point is down. The space has its point up. Turn it and it fits.', 'Look at the point: up or down?', [
        S('Look at the point', roof(0, 0, 'tri'), '“The point is **down**. In the roof it is up.”'), S('Turn it around', roof(0, 0, 'up', 'turn'), '“Turn, turn. Now the point is **up**.”'),
        S('Put it in', roof(1, 0), '“I **turn** the triangle. It fits!”')], ('Hold a triangle block point down. Put it on a square: a house.', 'turns it, point up', 'leaves it point down'), show=1, use='a paper triangle'),
    W('Used no move word', 'Made it, did not say how', 'The roof is right. But the exit also asks **how** you moved each shape.', 'Say: turn or flip.', [
        S('Show the first move', roof(0, 0, 'up', 'turn'), '“I **turn** the triangle.”'), S('Show the next move', roof(1, 0, 'over', 'flip'), '“I **flip** the blue shape.”'),
        S('Say it all', roof(1, 1), '“I **turn** the triangle. I **flip** the blue shape.”')], ('Turn a cup upside down. What did you do?', '“I turned it”', '“I did it”'), show=2, use='2 paper shapes')])]


pk_3_item = pk_3.item
def item(c): return path('M20 12Q4 4 4 21Q6 37 16 36Q20 34 24 36Q34 37 36 21Q36 4 20 12Z', '#D9362F', 2) + path('M20 12Q20 6 24 3', 'none', 2.6, '#6B3D16') if c == 'l' else pk_3_item(c)
pk_3.item = item                 # one more thing: l = an apple

D['pk-explore-sharing'] = [Q('Share 8 apples: 4 and 4', '4 and 4', [
    W('Drew 5 and 3', 'Did not share one by one', 'All 8 apples are shared, but 1 plate has more. That is not fair.', 'One here, one there.', [
        S('Look at 5 and 3', groups('lllll', 'lll', w=('5', '3')), '“Is it fair?” (No)'), S('Start again: 1 each', groups('l', 'l', gap='llllll'), '“One here. One there. Go on.”'),
        S('Go on until all are gone', groups('llll', 'llll', w=('4', '4')), '“**4** and **4**. The same! It is fair.”')], ('Share 6 cubes on 2 plates.', '3 and 3', '4 and 2'), use='8 cubes and 2 plates'),
    W('Drew 3 and 3', 'Stopped too soon', 'It is the same on both plates, but 2 apples are not shared yet.', 'Share until none are left.', [
        S('Look: are any left?', groups('lll', 'lll', gap='ll'), '“3 and 3. But 2 apples are still here!”'), S('Give 1 more to each', groups('llll', 'llll'), '“One here. One there. All gone.”'),
        S('Count each plate', groups('llll', 'llll', w=('4', '4')), '“**4** and **4**. All 8 are shared.”')], ('Share 10 cubes on 2 plates.', '5 and 5', '4 and 4, 2 are left'), show=0, use='8 cubes and 2 plates'),
    W('Drew 8 and 8', 'Put all 8 on each plate', 'We have only 8 apples in all. Each plate cannot have 8.', 'When 1 goes on a plate, cross it out.', [
        S('Count the apples', P('llll|llll', 1), '“We have 8. No more.”'), S('Move them, one by one', groups('ll', 'll', gap='llll'), '“This one goes here. Now it is not over there.”'),
        S('Count each plate', groups('llll', 'llll', w=('4', '4')), '“**4** here and **4** here.”')], ('Draw 4 dates shared on 2 plates.', '2 and 2', '4 and 4'), show=2, use='8 cubes and 2 plates')])]


def sc(*where, over=''):
    """The scene of the slide: a tree, a house and the ball ('mid' or 'far'), or no ball."""
    X = {'mid': (128, 146), 'far': (238, 146)}
    return scene((TREE, 62, 138, 1.15), (HOUSE, 186, 138, 1.1), *[(BALL, *X[k], .95) for k in where], W=256, over=over)

D['pk-replicate-and-build-scenes-and-constructions'] = [Q('Ball: between the tree and the house', 'in between', [
    W('Drew it by the house', 'Put it on the wrong side', 'The ball is next to the house, but on the far side. In the scene it is in between.', 'What is on each side of the ball?', [
        S('Look at the first picture', sc('mid'), '“On this side: the tree. On that side: the house.”'), S('Look at your picture', sc('far'), '“Is the tree next to the ball? No. Move it.”'),
        S('Draw it in between', sc('mid', over=ring(128, 132, 26, RED)), '“The ball is **in between** the tree and the house.”')], ('Put a cube between a cup and a book. Copy it.', 'the cube in between', 'the cube on the far side'), show=1, use='a toy tree, a toy house, a ball'),
    W('Said “there”', 'Used no position word', 'The ball is in the right place. But “there” does not tell a friend where.', 'In between: say 2 names.', [
        S('Point to one side', sc('mid', over=ring(62, 86, 57)), '“On this side: the **tree**.”'), S('Point to the other side', sc('mid', over=ring(186, 104, 48)), '“On that side: the **house**.”'),
        S('Say both', sc('mid', over=ring(128, 132, 26, RED)), '“The ball is **in between** the tree and the house.”')], ('Put a toy between 2 cups. Where is it?', 'in between the cups', '“there”'), show=2, use='3 toys')])]


COW = "<g stroke='#222' stroke-width='1.6'>" + ''.join(rect(x, -18, 6, 18, '#fff', 1.6) for x in (-20, -10, 10, 19)) + oval(2, -28, 27, 15, '#fff', 2) + path('M-6 -40Q4 -44 8 -34Q2 -26 -6 -30ZM16 -34Q26 -36 26 -26Q18 -20 14 -26Z', '#4A4A4A', .6) + oval(-27, -40, 11, 13, '#fff', 2) + oval(-28, -32, 9, 6, '#F3B6C0', 1.4) + circ(-31, -43, 1.6, INK, .5) + circ(-24, -43, 1.6, INK, .5) + path('M-36 -51L-39 -58M-19 -51L-16 -58', 'none', 2.4, INK) + '</g>'
BOX = rect(-30, -44, 60, 44, '#D9A55A', 2.4) + path('M-30 -44L-20 -56H40L30 -44Z', '#EBC588', 2) + path('M30 -44L40 -56V-12L30 0Z', '#B98440', 2)
def farm(cow=1, ball='', over=''):
    X = {'top': (253, 97), 'by': (192, 148)}
    return scene((TREE, 52, 140, 1.25), *([(COW, 122, 148, 1.05)] if cow else []), (BOX, 248, 146, 1), *([(BALL, *X[ball], .95)] if ball else []), W=310, over=over)

D['pk-give-instructions-to-build'] = [Q('Put the cow next to the tree', 'next to the tree', [
    W('Said “there”', 'Used no position word', 'Pointed and said “Put it there”. A builder who does not look cannot do it.', 'Say next to, on top, inside.', [
        S('Turn your back', farm(0), '“I do not see your finger. **Where** do I put the cow?”'), S('Look what is near the cow', farm(over=ring(52, 84, 54) + ring(122, 120, 40, RED)), '“The cow is near the **tree**.”'),
        S('Say it all', farm(), '“Put the cow **next to** the tree.”')], ('Show a spoon next to a cup. Tell me where to put it.', 'next to the cup', '“there”'), show=2, use='a toy cow and a toy tree')], short='Say it: the cow'),
    Q('The ball is on top of the box', 'on top of the box', [
    W('Drew it by the box', 'Mixed up on top and next to', 'The ball is on the grass. On top means up, on the box.', 'On top: the box is under it.', [
        S('Look at next to', farm(ball='by'), '“The ball is **next to** the box. Is it on top?” (No)'), S('Point to the top', farm(over=path('M252 40V66', 'none', 5, BLUE) + path('M252 82l-10 -15h20Z', BLUE, 1, BLUE)), '“This is the **top** of the box.”'),
        S('Put the ball on the box', farm(ball='top'), '“Now the ball is **on top of** the box.”')], ('Put a toy on top of a book.', 'on top of the book', 'next to the book'), show=2, use='a ball and a box')], short='Draw the ball')]


def pl(kind, tree=0, hi='', q=0):
    """The map or the model of the slide. tree = 1 next to the house, 2 by the pond."""
    s = (rect(3, 3, 150, 112, '#fff', 2.4, 8) + rect(11, 11, 134, 96, '#E3F2D8', .8) if kind == 'map' else rect(3, 3, 150, 112, '#C98B4A', 3.4, 14) + rect(16, 15, 124, 88, '#BCE09A', 2, 6))
    s += (at(40, 62, TREE, .46) if tree == 1 else at(48, 100, TREE, .42) if tree == 2 else '') + at(84, 62, HOUSE, .66) + at(110, 101, POND, .66)
    if q: s += tx(40, 54, '?', 32, RED)
    if hi: s += ring(*((84, 42, 28) if hi == 'h' else (40, 40, 25)), RED)
    return SV(156, 118, s)
def mm(a, b): return MM((a, 'map'), (b, 'model'))

D['pk-represent-maps-with-models'] = [Q('The tree goes next to the house', 'next to the house', [
    W('Drew it by the pond', 'Did not look at the map', 'There is a tree now, but in the wrong place. On the map it is next to the house.', 'Find it on the map first.', [
        S('Look at both', mm(pl('map', 1, 't'), pl('model', 2)), '“Are the trees in the **same** place?” (No)'), S('What is it next to on the map?', mm(pl('map', 1, 'h'), pl('model', 0, 'h', 1)), '“The **house**. Here is the house on the model.”'),
        S('Draw the tree next to it', mm(pl('map', 1, 't'), pl('model', 1, 't')), '“**Next to the house**. The same place!”')], ('Draw a cup next to a book. Put them out for real.', 'the cup by the book', 'the cup far away'), show=0, use='the map and toys'),
    W('Drew it on the map', 'Mixed up map and model', 'The map has the tree already. The **model** is the one that needs a tree.', 'Read the word: model.', [
        S('Point to the map', pl('map', 1), '“This is the map. It has a tree.”'), S('Point to the model', pl('model', 0, '', 1), '“This is the **model**. What is missing?”'),
        S('Draw the tree on the model', mm(pl('map', 1, 't'), pl('model', 1, 't')), '“**Next to the house**. Now they are the same.”')], ('Draw 2 blocks on paper. Now build it.', 'builds with 2 blocks', 'draws 2 more blocks'), show=1, use='the map and toys')])]


def way(a='', b='', hi='', upto=0):
    """The story map of the slide: school, 2 boxes, park. a, b = 't' tree, 'h' house, '?'. hi = 's' ring on the start."""
    p = 'M40 116Q70 126 98 118Q132 108 150 76Q170 46 200 62Q236 84 270 128'
    s = rect(3, 3, 314, 184, '#EAF5DF', 2, 8) + path(p, 'none', 18, '#D9C197') + at(42, 92, SCHOOL, .9) + at(276, 156, PARK, .85) + circ(36, 116, 9, '#2E7D32')
    for (x, y), k in (((106, 118), a), ((194, 58), b)):
        s += rect(x - 31, y - 31, 62, 62, '#F2F8FF', 3, 4, BLUE, '7 5')
        s += tx(x, y + 12, '?', 34, RED) if k == '?' else at(x, y + 26, TREE, .56) if k == 't' else at(x, y + 23, HOUSE, .72) if k == 'h' else ''
    if hi: s += ring(36, 116, 17, RED)
    return SV(320, 190, s)

D['pk-create-own-maps-and-plans-from-story-situations'] = [Q('First a tree, next a house', 'a tree, then a house', [
    W('Drew the house first', 'Mixed up first and next', 'Both things are there, but the order is wrong. First is the box near the start.', 'First: near the green dot.', [
        S('Find the start', way(hi='s'), '“The green dot. We **start** here.”'), S('Walk to the first box', way('t', '?'), '“**First** a tree. Draw it here.”'),
        S('Walk to the next box', way('t', 'h'), '“**Next** a house. A tree, then a house!”')], ('Tell it: first a cup, next a ball. Put them in a line.', 'cup, then ball', 'ball, then cup'), show=0, use='a toy tree and a toy house'),
    W('Drew only the tree', 'Stopped after the first thing', 'The story has 2 things. The next box is still empty.', 'Go on to the next box.', [
        S('Look for an empty box', way('t', '?'), '“First a tree. Good! This box is **empty**.”'), S('Say the story', TB(['First', 'a tree'], ['Next', 'a house'], z=26, hi=[(1, 1)]), '“First a tree. **Next** ... a house.”'),
        S('Draw the house', way('t', 'h'), '“**A tree, then a house**. The map is done.”')], ('Tell it: first a bag, next a shoe. Put them in a line.', 'bag, then shoe', 'only the bag'), show=0, use='a toy tree and a toy house')])]


def GOAT(x, k=0, h=0):
    """A goat of the slide at x with its 4 legs. k = the number under the first leg (0 none), h = yellow behind the legs."""
    s = f"<rect x='{x + 6}' y='62' width='98' height='66' rx='10' fill='#FFE79A'/>" if h else ''
    L = (18, 38, 68, 88)
    s += ''.join(ln(x + l, 60, x + l, 102, INK, 6) + (tx(x + l, 126, k + i, 22) if k else '') for i, l in enumerate(L))
    return s + oval(x + 53, 48, 48, 26, '#E9E1D2', 2.4) + circ(x + 104, 28, 15, '#E9E1D2') + circ(x + 108, 25, 2.4, INK, 1) + path(f'M{x + 104} 13Q{x + 100} 2 {x + 90} 2', 'none', 3)
def goats(k=0, h=0): return SV(270, 134, GOAT(4, k and 1, h) + GOAT(142, k == 2 and 5, h))

D['pk-deepen-understanding'] = [Q('2 goats have 8 legs', '8', [
    W('Colored 4 boxes', 'Counted only 1 goat', 'One goat has 4 legs. The next goat has 4 legs too.', 'Count the legs of both goats.', [
        S('Count the first goat', goats(1), '“1, 2, 3, **4**. Is that all?” (No)'), S('Go on with the next goat', goats(2), '“5, 6, 7, **8**.”'),
        S('Color 1 box for each leg', P('YYYYA|AAA..', 1, frame=1), '“4 and 4 more. **8** boxes.”')], ('Draw 2 bikes. How many wheels in all?', '4: 2 and 2', '2'), show=1, use='8 cubes and a ten frame'),
    W('Colored 2 boxes', 'Counted the goats', 'There are 2 goats. But we count the **legs**.', 'Touch the legs, not the goats.', [
        S('Point to the legs', goats(0, 1), '“These are the **legs**.”'), S('Count all the legs', goats(2), '“1, 2, 3 ... 7, **8**.”'),
        S('Color 1 box for each leg', P('YYYYA|AAA..', 1, frame=1), '“1 leg, 1 box. **8** boxes.”')], ('Hold up 2 hands. How many fingers in all?', '10', '2'), show=0, use='8 cubes and a ten frame'),
    W('Colored 10 boxes', 'Colored every box', 'Colored all the boxes. We need only 1 box for each leg.', '1 leg, 1 box. Then stop.', [
        S('Count the legs', goats(2), '“**8** legs.”'), S('Put 1 cube in each box', P('YYYYA|AAA..', 1, frame=1), '“1 leg, 1 box. No more legs? **Stop**.”'),
        S('Say how you know', goats(2), '“4 here and 4 there. **8** legs in all.”')], ('Show 7 cubes. Color 1 box for each on a ten frame.', '7 boxes', '10 boxes'), show=1, use='8 cubes and a ten frame')])]
