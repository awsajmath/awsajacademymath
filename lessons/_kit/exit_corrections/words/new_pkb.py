"""PK4: the wrong answers of the exit questions changed by goal_match (batch pkb)."""
from kit import *
import pk_1 as a, pk_2 as b

D = {}
B4, G4, ORA = '#5B8CF0', '#3FAE5A', '#F4B183'
row, T, quad, fold, duo = a.row, a.T, a.quad, a.fold, a.duo


# ================================================================ the square and the rectangle
SQR = lambda: quad(110, 110, B4, 1)
REC = lambda: quad(190, 100, '#fff', 1)
BOTH = lambda: SH(dict(t='square', c='b', l='square'), dict(t='rectangle', c='w', l='rectangle', ring=1))
def longs(c='#fff'):
    """The rectangle with its 2 long sides in red and its 2 short sides in blue."""
    return SV(240, 150, a.rect(25, 20, 190, 100, c, 3) + a.ln(25, 20, 215, 20, a.RED, 8) + a.ln(25, 120, 215, 120, a.RED, 8) + a.ln(25, 20, 25, 120, a.BLUE, 8) + a.ln(215, 20, 215, 120, a.BLUE, 8))
D['pk-identify-and-name-shapes-with-4-sides'] = [Q('Color the square. Circle the rectangle.', 'square and rectangle', [
    W('Colored the rectangle', 'Mixed up the 2 names', 'Both have 4 sides. The square has 4 sides that are all the same.', 'Are all the sides the same?', [
        S('Count the sides of both', duo(SQR(), '4', REC(), '4'), '“4 sides and 4 sides. Which is which?”'), S('Find the long sides', longs(), '“2 long, 2 short. This is a **rectangle**.”'),
        S('Color and circle', BOTH(), '“All the same: **square**. 2 long, 2 short: **rectangle**.”')], ('Put out a square tile and a rectangle tile. Which is the square?', 'the one with equal sides', 'the rectangle'), use='a square tile, a rectangle tile'),
    W('Circled the triangle', 'Did not count the sides', 'The triangle has 3 sides. A rectangle has 4 sides.', 'Count the sides: 4.', [
        S('Count the sides', a.tri(a.UP, '#fff', 1), '“1, 2, 3. Only **3** sides. Not a rectangle.”'), S('Count these sides', REC(), '“1, 2, 3, **4** sides.”'),
        S('Color and circle', BOTH(), '“The **square** is blue. The **rectangle** has a ring.”')], ('Put out a triangle and a book. Which is a rectangle?', 'the book', 'the triangle'), use='paper shapes'),
    W('Colored only 1 shape', a.NEW, 'The square is right. There is 1 more job: circle the rectangle.', 'Job 2: circle the rectangle.', [
        S('Look at job 1', SH(dict(t='square', c='b', l='square')), '“You colored the **square**. Good!”'), S('Find the rectangle', longs(), '“2 long sides, 2 short sides. What is it?”'),
        S('Do job 2', BOTH(), '“Color the square. Circle the **rectangle**.”')], ('Touch the square. Then touch the rectangle.', 'touches both', 'touches only 1'), show=2, use='paper shapes')])]


# ================================================================ fold and join
def strips(gap=26):
    """2 rectangles, one over the other: gap = 0 they touch and make a square."""
    return SV(190, 176, a.rect(25, 13 - gap / 2 + 10, 140, 70, B4, 3) + a.rect(25, 83 + gap / 2 + 10, 140, 70, G4, 3))
def made(s=1, r=1):
    i = []
    if r: i.append((fold('done'), 'fold'))
    if s: i.append((strips(0), 'join'))
    return b.side(*i, gap=30)
D['pk-combine-shapes-with-4-sides'] = [Q('Fold: a rectangle. Join: a square.', 'rectangle, square', [
    W('Matched fold to square', 'Thinks it stays a square', 'The paper was a square. After the fold it is half as big.', 'Look at it after the fold.', [
        S('Look before the fold', fold('open'), '“4 sides, all the **same**. A square.”'), S('Fold on the line', fold('half'), '“Fold it. Is it the same shape now? **No**.”'),
        S('Look after the fold', fold('done'), '“2 long, 2 short. It is a **rectangle**.”')], ('Fold a square cloth on its middle line. What shape is it now?', 'a rectangle', 'a square'), show=2, use='a paper square'),
    W('Matched join to long', 'Looked at 1 strip only', '1 strip is a rectangle. 2 strips together make a new shape.', 'Push them together. Look again.', [
        S('Look at the 2 strips', strips(), '“2 rectangles. Now we **join** them.”'), S('Push them together', strips(0), '“No gap. Look at the new shape.”'),
        S('Count the sides', quad(140, 140, '#DDE6F0', 1), '“4 sides, all the same. It is a **square**.”')], ('Push 2 sticky notes together, side by side. What shape?', 'a rectangle', 'a square'), use='2 paper strips, each half of a square'),
    W('Drew only 1 line', a.NEW, 'Did the fold. The 2 strips have no line yet.', '2 jobs: fold and join.', [
        S('Look at job 1', fold('done'), '“Fold: a **rectangle**. Done!”'), S('Do job 2', strips(0), '“Join the 2 strips. What do they make?”'),
        S('Say both', made(), '“Fold: a **rectangle**. Join: a **square**.”')], ('Fold 1 paper square. Then push 2 squares together.', 'names 2 rectangles', 'does only 1'), show=2, use='paper shapes')])]


# ================================================================ day and night
D['pk-my-day-and-night'] = [Q('Night: pajamas, bed. Day: school, breakfast.', 'the pajamas and the bed', [
    W('Circled only 1 picture', a.NEW, 'Found 1 night picture and stopped. There are 2.', 'Ask for each picture: day or night?', [
        S('Look at the moon', row(T('moon', 'night')), '“The moon is up. It is **night**.”'), S('Ask 4 times', row(T('pj', 'night'), T('school', 'day'), T('bed', 'night'), T('bowl', 'day'), per=2), '“Night? Yes. Night? No. Night? **Yes!** Night? No.”'),
        S('Circle 2 pictures', row(T('pj', ring=1), T('bed', ring=1)), '“The **pajamas** and the **bed**.”')], ('Act: brush teeth for bed, sleep, play outside. Which are at night?', 'brush teeth and sleep', 'only sleep'), use='day and night picture cards'),
    W('Circled the school', 'Mixed up day and night', 'We go to school in the day. The sun is up.', 'Sun: day. Moon: night.', [
        S('Show the sun and the moon', row(T('sun', 'day'), T('moon', 'night')), '“Sun: **day**. Moon: **night**.”'), S('Put the school under the sun', row(T('sun', 'day'), T('school', 'school')), '“Is the sun up at school? **Yes**. It is day.”'),
        S('Put the rest under the moon', row(T('moon', 'night'), T('pj', 'pajamas'), T('bed', 'bed')), '“At night: the **pajamas and the bed**.”')], ('Hold up a school bag. Day or night?', 'day', 'night'), use='day and night picture cards'),
    W('Said sleep for the day', 'Told about night again', 'Did not hear “day”. We want something we do when the sun is up.', 'Day: the sun is up.', [
        S('Look at the sun', row(T('sun', 'day')), '“The sun is up. It is **day**.”'), S('Look at the 2 cards left', row(T('school', 'school'), T('bowl', 'breakfast')), '“We did not circle these. When do we do them?”'),
        S('Say the sentence', row(T('sun', 'day'), T('school', 'school'), T('bowl', 'breakfast')), '“In the day, I go to **school**. I eat **breakfast**.”')], ('Hold up a paper sun. Say: What do you do in the day?', 'play or go to school', 'sleep at night'), show=2, use='a paper sun, picture cards')])]


# ================================================================ zero to 5: match each card to its number
die3 = lambda n=0: SV(150, 150, a.rect(6, 6, 138, 138, '#fff', 3, a.INK, 18) + ''.join(a.ball(x, x, 16, a.CL['r'], 1.4) + (a.tx(x, x + 7, i, 20, '#fff') if n else '') for i, x in enumerate((38, 75, 112), 1)))
none = lambda: SV(150, 150, a.rect(6, 6, 138, 138, '#fff', 3, a.INK, 18))
ALL = lambda: b.side((die3(), '3'), (none(), '0'), (a.hand(4), '4'), gap=20, H=150)
D['pk-find-0-to-5'] = [Q('3 dots, no dots, 4 fingers: 3, 0, 4', '3, 0 and 4', [
    W('Said 1 for no dots', 'Counted the card', 'Counted 1 card. We count what is on the card.', 'Count the dots, not the card.', [
        S('Show 1 dot on a card', row(T('die:1', '1')), '“1 dot is **1**.”'), S('Take the dot away', row(T('die:0', '0')), '“How many **dots** now? None: **0**.”'),
        S('Say each card', ALL(), '“**3**. **0**. **4**.”')], ('Show an empty plate. Ask: How many cookies?', '0', '1'), use='dot cards, counters'),
    W('Matched 3 dots to 4', 'Counted 1 dot 2 times', 'Touched 1 dot again and said 4.', '1 touch, 1 number.', [
        S('Look at the dots', die3(), '“How many dots?”'), S('Touch each dot 1 time', die3(1), '“1, 2, **3**. Stop!”'),
        S('Say each card', ALL(), '“3 dots go to **3**. The rest: **0** and **4**.”')], ('Put 2 cubes on a plate. How many?', '2', '3'), use='dot cards, number cards'),
    W('Matched 4 fingers to 3', 'Missed 1 finger', 'Stopped too soon. The last finger got no number.', 'Count every finger that is up.', [
        S('Look at the hand', a.hand(4), '“How many fingers are up?”'), S('Count each finger', a.hand(4, 1), '“1, 2, 3, **4**.”'),
        S('Say each card', ALL(), '“4 fingers go to **4**. The rest: **3** and **0**.”')], ('Hold up 5 fingers. How many?', '5', '4'), use='your hands, number cards')])]


# ================================================================ show 2
TWO = lambda: b.side((a.f5('rr...'), 'counters'), (a.hand(2), 'fingers'), gap=30)
D['pk-represent-0-to-5'] = [Q('Show 2: 2 counters, 2 fingers', '2 counters, 2 fingers', [
    W('Drew 5 counters', 'Filled every box', 'Put a counter in every box. The number says 2.', 'Look at the number. Stop at 2.', [
        S('Look at the number', row(T('num:2')), '“What number is this? **2**.”'), S('Draw and stop', a.f5('rr...', 1), '“1, **2**. Stop! 3 boxes are empty.”'),
        S('Show it 2 ways', TWO(), '“**2** counters. **2** fingers.”')], ('Show the number 3. Put counters on a five frame.', '3 counters', '5 counters'), use='a five frame, counters, a number card'),
    W('Drew 1 counter', 'Stopped too soon', 'Drew 1 counter and stopped. 2 needs 1 more.', 'Count to 2: 1, 2.', [
        S('Count what is there', a.f5('r....', 1), '“Only **1**. We need 2.”'), S('Draw 1 more', a.f5('rr...', 1), '“1, **2**.”'),
        S('Show it 2 ways', TWO(), '“**2** counters. **2** fingers.”')], ('Show the number 4. Put counters on a five frame.', '4 counters', '3 counters'), use='a five frame, counters, a number card'),
    W('Drew 2, no fingers', a.NEW, 'The counters are right. We want 1 more way: fingers.', 'Show it 2 ways.', [
        S('Look at way 1', a.f5('rr...', 1), '“1, **2** counters. Good!”'), S('Show way 2', a.hand(2, 1), '“Now your hand: 1, **2** fingers.”'),
        S('Say it', TWO(), '“**2** counters and **2** fingers. Both show 2.”')], ('Show the number 3 with cubes. Then show it another way.', '3 cubes, 3 fingers', 'only 3 cubes'), use='a five frame, counters')])]


# ================================================================ lighter and heavier
WHY = ('up: lighter', 'down: heavier')
D['pk-compare-mass-spring'] = [Q('The ball is lighter. The brick is heavier.', 'the ball', [
    W('Circled the brick', 'Mixed up the 2 words', 'The brick side is down. Down means heavier, not lighter.', 'Up is lighter. Down is heavier.', [
        S('Hold up your arms', b.scale(b.BALL, b.BRICK, 'r'), '“Arm up: **lighter**. Arm down: **heavier**.”'), S('Look at the 2 sides', b.scale(b.BALL, b.BRICK, 'r', ('up', 'down')), '“Which side is **up**? The ball.”'),
        S('Say both words', b.scale(b.BALL, b.BRICK, 'r', ('lighter', 'heavier'), b.BLUE), '“The **ball** is lighter. The brick is heavier.”')], ('Put a crayon and a book on the scale. Which is lighter?', 'the crayon', 'the book'), use='a balance scale, a ball, a brick'),
    W('Said ball is heavier', 'Thinks high means heavy', 'Picked the high side again. The heavy side goes **down**.', 'The heavy side goes down.', [
        S('Start with nothing', b.scale('', ''), '“It is flat.”'), S('Put the brick on', b.scale('', b.BRICK, 'r'), '“The brick goes **down**. It is heavy.”'),
        S('Put the ball on', b.scale(b.BALL, b.BRICK, 'r', ('lighter', 'heavier'), b.BLUE), '“The ball stays up. The **ball** is lighter.”')], ('Put a shoe and a leaf on the scale. Which is heavier?', 'the shoe', 'the leaf'), use='a balance scale, a ball, a brick'),
    W('Said big is heavier', 'Looked at the size', 'The ball looks big. But the scale shows that it is lighter.', 'Look at the scale, not the size.', [
        S('Look at the scale', b.scale(b.BALL, b.BRICK, 'r'), '“Do not look at the size. Look at the **sides**.”'), S('Find the side that is up', b.scale(b.BALL, b.BRICK, 'r', ('up', '')), '“The ball side is **up**.”'),
        S('Say both words', b.scale(b.BALL, b.BRICK, 'r', ('lighter', 'heavier'), b.BLUE), '“The **ball** is lighter. The brick is heavier.”')], ('Put a big balloon and a key on the scale. Which is heavier?', 'the key', 'the balloon'), use='a balance scale, a ball, a brick, a balloon, a key')])]


# ================================================================ the scale that is balanced
LEVEL = lambda n=0: b.scale(b.PLUM, b.cubes(3, n), '', ('plum', '3') if n else ('', ''), b.BLUE)
TIP = lambda w=('', ''): b.scale(b.PLUM, b.cubes(2), 'l', w)
D['pk-find-a-balance'] = [Q('Balanced: the plum and 3 cubes', '3 cubes', [
    W('Circled the tipped one', 'Thinks tipped is balanced', 'The plum side is down. The 2 sides are not the same.', 'Balanced: the line is flat.', [
        S('Look at this line', TIP(('down', 'up')), '“Is it flat? **No**. The plum is down.”'), S('Add 1 cube', LEVEL(), '“Now it is **flat**. It is balanced.”'),
        S('Count the cubes', LEVEL(1), '“1, 2, **3**. The plum is 3 cubes.”')], ('Put 4 cubes on 1 side and 1 on the other. Is it balanced?', 'No', 'Yes'), use='a balance scale and cubes'),
    W('Said 2', 'Counted the wrong scale', 'Counted the cubes on the scale that tips. Or missed 1 cube.', 'Count on the flat scale.', [
        S('Find the flat line', LEVEL(), '“This line is **flat**. We count here.”'), S('Touch every cube', b.towers((3, '3', 'r'), num=1), '“1, 2, **3**.”'),
        S('Say how many', LEVEL(1), '“The plum is **3** cubes.”')], ('Make a tower of 4 cubes. How many cubes?', '4', '3'), use='a balance scale and cubes'),
    W('Said 4', 'Counted a cube 2 times', 'Touched 1 cube 2 times. Said 4 numbers for 3 cubes.', '1 touch, 1 number.', [
        S('Look at the cubes', LEVEL(), '“The scale is flat. How many cubes?”'), S('Take the cubes off. Count.', b.P('RRR', 1), '“1, 2, 3. I move each cube.”'),
        S('Say how many', LEVEL(1), '“The plum is **3** cubes.”')], ('Make a tower of 5 cubes. How many cubes?', '5', '6'), use='a balance scale and cubes')])]


# ================================================================ odd and even
PR = lambda n, **k: b.pairs(n, sq=1, **k)
D['pk-make-pairs-odd-and-even'] = [Q('8 is even. 5 is odd.', '8 is even', [
    W('Circled the 5 cubes', 'Missed the one left over', '5 makes 2 pairs, and 1 cube is alone. So 5 is odd.', 'Look for the one left over.', [
        S('Make pairs with 5', PR(5, num=1), '“2 pairs. Who has no partner? **1** cube.”'), S('Make pairs with 8', PR(8, num=1), '“4 pairs. Is one left over? **No**.”'),
        S('Say both', b.side((PR(5), '5 is odd'), (PR(8), '8 is even'), gap=30), '“One left over: odd. None left over: **8 is even**.”')], ('Put out 3 cubes and 6 cubes. Which is even?', '6', '3'), use='cubes'),
    W('Said 8 is odd', 'Mixed up the 2 words', 'The pairs are right, but the words are the wrong way round.', 'Even: all have a partner.', [
        S('Look at the pairs', PR(8), '“All have a partner. That is **even**.”'), S('Look at the one alone', PR(5), '“One is left over. That is **odd**.”'),
        S('Say both', b.side((PR(5), '5 is odd'), (PR(8), '8 is even'), gap=30), '“5 is odd. **8 is even**.”')], ('4 children stand in pairs. Is 4 odd or even?', 'even', 'odd'), show=2, use='cubes'),
    W('Circled both groups', 'Both have pairs', 'Both groups have pairs. But in 1 group a cube is left over.', 'Even: no cube is left over.', [
        S('Loop the pairs', b.side((PR(5, left=0), '5'), (PR(8), '8'), gap=30), '“I see pairs here. I see pairs **here**.”'), S('Find the cube left over', PR(5), '“This cube is alone. 5 is **odd**.”'),
        S('Circle the even group', PR(8, num=1), '“4 pairs. No one is alone. **8 is even**.”')], ('Put out 2 cubes and 7 cubes. Which is even?', '2', 'both'), use='cubes')])]


# ================================================================ 7 with new parts
X = b.D['pk-conceptual-subitising']
D['pk-conceptual-subitising'] = [X[0], Q('7 is 5 and 2 too', '5 and 2, or 4 and 3', [
    W('Drew 6 and 1 again', 'The same 2 parts', '6 and 1 is the way on the slide. We want new parts.', 'Move 1 counter over.', [
        S('Look at 6 and 1', b.P('rrrrrr y'), '“6 and 1. We have this way.”'), S('Move 1 counter', b.P('rrrrr yy'), '“Now 5 and 2. **New** parts!”'),
        S('Count to check', b.P('rrrrr yy', 1), '“1 to 7. **5 and 2** make 7 too.”')], ('Show 8 cubes as 6 and 2. Show 8 a new way.', '5 and 3', '6 and 2'), use='counters'),
    W('Drew 5 and 1', 'Lost 1 dot', '5 and 1 is only 6. The whole must be 7.', 'Count all: is it 7?', [
        S('Count all the dots', b.P('rrrrr y', 1), '“1, 2, 3, 4, 5, **6**. We need 7.”'), S('Draw 1 more', b.P('rrrrr yy', 1), '“... 6, **7**. Stop.”'),
        S('Say the parts', b.P('rrrrr yy'), '“**5 and 2** make 7.”')], ('Show 6 cubes in 2 parts. Check the whole.', '4 and 2', '4 and 1'), use='counters')], short='A new way')]


# ================================================================ longer and shorter
Y = b.D['pk-compare-length'][0]
PEN, RIB = b.PENCIL(200), b.RIBBON(300)
D['pk-compare-length'] = [Q('The ribbon is longer. The pencil is shorter.', 'the ribbon', [*Y['wrong'],
    W('Said ribbon is shorter', 'Mixed up the 2 words', 'Longer goes further. Shorter stops first.', 'Shorter: it stops first.', [
        S('Look at the start', b.lay(PEN, RIB, start=1), '“They start at the same line.”'), S('Find the one that stops', b.lay(PEN, RIB, ends=(200, 300)), '“The pencil stops **first**. It is shorter.”'),
        S('Say both words', b.lay(PEN, RIB, words=['shorter', 'longer']), '“The **ribbon** is longer. The pencil is shorter.”')], ('Start a spoon and a ruler at 1 line. Which is shorter?', 'the spoon', 'the ruler'), use='a pencil and a ribbon')])]
