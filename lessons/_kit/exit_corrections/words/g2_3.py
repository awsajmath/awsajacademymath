"""Grade 2, batch 3: division, multiplication, fractions, measures, lines and angles."""
from kit import *

D = {}


# ---------------------------------------------------------------- small pictures for this file
def loose(n):
    """n squares, 10 in a row."""
    r = ['b' * min(10, n - i) for i in range(0, n, 10)]
    return SQ(*[x.ljust(len(r[0])) for x in r])
def shared(n, each, groups=None):
    """n squares in groups of each, 2 groups in a line; what is left is red."""
    q = n // each if groups is None else groups; left = n - q * each; w = 2 * each + 1; rows = []
    for i in range(0, q, 2):
        rows += [('b' * each + (' ' + 'y' * each if i + 1 < q else '')).ljust(w), ' ' * w]
    for i in range(0, left, w): rows.append(('r' * min(w, left - i)).ljust(w))
    return SQ(*(rows if left else rows[:-1]))
def same(n, k): return MM(*[(B(n), str(n))] * k)
def times(n, k, op='×'): return E(f'{n} (({op})) {k}')
def rect(w, h, y, sides): return MS([[0, 0], [100, 0], [100, y], [0, y]], [f'{w} cm', f'{h} cm', f'{w} cm' if sides == 4 else '', f'{h} cm' if sides == 4 else ''], c='l')
def round_(w, h, u='cm'): return BM([(w, str(w), 'b'), (h, str(h), 'y'), (w, str(w), 'b'), (h, str(h), 'y')], top=f'{2 * (w + h)} {u}')
def bar(n, word, top, on=0, c='b'): return BM([(1, word, c if i < on else 'l') for i in range(n)], top=top)
def full(n, *more): return JG(*[(1000, 1000, '1 L')] * n, *more)


# ---------------------------------------------------------------- 1
Y = 'counters'
D['g2-divide-a-2-digit-number-by-a-1-digit-number-with-remainders'] = [Q('26 ÷ 4 = 6 r 2', '6 r 2', [
    W('6', 'Forgot what is left over', 'Made 6 groups of 4 and stopped. **6 × 4 = 24**, so 2 are still left.', '6 groups of 4 is 24. 2 are left over.', [
        S('Show 26', loose(26), '“I have 26. I make groups of 4.”'), S('Make groups of 4', shared(26, 4), '“6 groups of 4. How many are left over?” (2)'),
        S('Write what is left', E('6 × 4 = 24', '26 ÷ 4 = **6 r 2**'), '“2 are left. I write **r 2**. The answer is **6 r 2**.”')], ('19 ÷ 4 =', '4 r 3', '4'), use=Y),
    W('5 r 6', 'Stopped too soon', 'Made only 5 groups: **5 × 4 = 20**, and 6 are left. But 6 is more than 4.', '6 left over makes 1 more group of 4.', [
        S('Show 5 groups', shared(26, 4, 5), '“6 are left. Can I make 1 more group of 4?” (Yes)'), S('Make 1 more group', shared(26, 4), '“Now I have **6** groups. 2 are left.”'),
        S('Check what is left', E('2 is less than 4', '26 ÷ 4 = **6 r 2**'), '“2 is less than 4. I stop. The answer is **6 r 2**.”')], ('19 ÷ 4 =', '4 r 3', '3 r 7'), use=Y)], short='Find 26 ÷ 4'),
    Q('23 ÷ 5: no remainder of 5. 23 ÷ 5 = 4 r 3', 'No. 4 r 3', [
    W('Yes', 'Thinks 5 can be left over', 'Thinks any number can be left over. But 5 left over makes 1 more group of 5.', '5 left over is 1 more group. The remainder is less than 5.', [
        S('Show 5 left over', SQ('rrrrr'), '“5 are left. Can I make 1 more group of 5?” (Yes)'), S('Ring the new group', G(5, w='group'), '“So 5 is never left over. It is a group.”'),
        S('Now share 23', shared(23, 5), '“**No**. 4 groups of 5, and 3 are left. **23 ÷ 5 = 4 r 3**”')], ('Can 17 ÷ 3 have r 3?', 'No, 5 r 2', 'Yes'), use=Y),
    W('5 r 2', 'Went past 23', 'Counted in 5s to 25, 1 group too many. Wrote the 2 from 23 to 25.', 'Stop before you pass 23: 20, not 25.', [
        S('Count in 5s', HC(5, 25, by=5, c=5, hi=[20]), '“Which is the last number before 23?” (20)'), S('Make 4 groups', shared(23, 5), '“4 groups of 5 is 20. **3** are left.”'),
        S('Check it', E('4 × 5 + 3 = 23', '23 ÷ 5 = **4 r 3**'), '“20 and 3 is 23. The answer is **4 r 3**.”')], ('17 ÷ 3 =', '5 r 2', '6 r 1'), use=Y)], short='Remainder of 5?')]

# ---------------------------------------------------------------- 2
PAR = [(40, 130, 120, 20), (120, 130, 200, 20)]
PER = [(40, 121, 200, 29), (85.5, 15, 154.5, 135)]
CORNER = [(120, 75, -30)]
D['g2-parallel-and-perpendicular'] = [Q('A is parallel, B is perpendicular', 'parallel, perpendicular', [
    W('Swapped the words', 'Mixed up the 2 words', 'Wrote perpendicular for A and parallel for B. The words are the wrong way round.', 'Parallel: never meet. Perpendicular: a square corner.', [
        S('Look at A', LN(*PAR), '“Do these lines ever meet?” (No) “They are **parallel**.”'), S('Look at B', LN(*PER, sq=CORNER), '“These lines make a square corner. They are **perpendicular**.”'),
        S('Say both words', LN((15, 105, 65, 15), (55, 105, 105, 15), (150, 95, 246, 40), (177.3, 31.5, 218.7, 103.5), sq=[(198, 67.5, -30)], w=[(55, 138, 'parallel'), (195, 138, 'perpendicular')], W=275), '“A is **parallel**. B is **perpendicular**.”')],
        ('Hold 2 pencils so that they never meet. Which word?', 'parallel', 'perpendicular'), show=2, use='2 pencils'),
    W('not parallel', 'Thinks slanted is not parallel', 'Thinks parallel lines must go straight across. The lines in A are slanted, so said A is not parallel.', 'Turned lines are still parallel if they never meet.', [
        S('Show 2 parallel lines', LN((30, 45, 210, 45), (30, 105, 210, 105)), '“The space between them stays the same. They are parallel.”'), S('Turn the paper', LN(*PAR), '“I turned them. Do they meet now?” (No)'),
        S('Check the space', LN(*PAR, (76, 80.5, 128.3, 118.6, 'r'), (112, 31, 164.3, 69.1, 'r')), '“The space is the same here and here. A is **parallel**.”')],
        ('Draw 2 lines straight down, side by side. Which word?', 'parallel', 'perpendicular'), use='2 pencils'),
    W('B: parallel', 'Did not see them cross', 'Thinks any 2 straight lines are parallel. But the lines in B cross.', 'Do they cross? Test the corner with paper.', [
        S('Look at B', LN(*PER), '“Do these lines meet?” (Yes) “Then they are not parallel.”'), S('Test the corner', LN(*PER, sq=CORNER), '“Put the corner of a paper here. It fits. It is a square corner.”'),
        S('Say the word', LN((120, 15, 120, 135), (40, 75, 200, 75), sq=[(120, 75, 0)]), '“Square corner: the lines are **perpendicular**.”')],
        ('Draw a plus sign (+). Are its 2 lines parallel or perpendicular?', 'perpendicular', 'parallel'), use='a paper corner')])]

# ---------------------------------------------------------------- 3
OUT = JG((450, 1000, 'poured out', 100), (550, 1000, 'left', 100))
BACK = L(550, (1000, 950, '− 50'), (950, 550, '− 400'))
D['g2-add-and-subtract-capacity-and-volume'] = [Q('2 L 600 mL and 1 L 300 mL is 3 L 900 mL', '3 L 900 mL', [
    W('2 L 900 mL', 'Forgot to add the 1 liter', 'Added only the milliliters: **600 + 300 = 900**. The 1 L was not added.', 'Add the milliliters, then add the liters.', [
        S('Show 2 L 600 mL', full(2, (600, 1000, '600 mL')), '“2 full liters and 600 mL.”'), S('Add the milliliters', full(2, (900, 1000, '900 mL')), '“600 + 300 = **900 mL**.”'),
        S('Add the liters', full(3, (900, 1000, '900 mL')), '“2 L and 1 L more is 3 L. The answer is **3 L 900 mL**.”')], ('Add 3 L 200 mL and 2 L 500 mL.', '5 L 700 mL', '3 L 700 mL'), use='jugs')], short='Add'),
    Q('1 L − 450 mL is 550 mL', '550 mL', [
    W('450', 'Copied the 450', 'Wrote 450 again. That is what we take out, not what is left.', '1 L is 1,000 mL. Find what is left.', [
        S('Fill 1 liter', JG((1000, 1000, '1 L', 100)), '“1 liter is **1,000 mL**.”'), S('Pour out 450 mL', OUT, '“450 mL is out. How much is still in the jug?”'),
        S('Count up to 1,000', L(1000, (450, 500, '+ 50'), (500, 1000, '+ 500')), '“50 + 500 = 550. **550 mL** is left.”')], ('Find 1 L − 350 mL.', '650 mL', '350 mL'), use='jugs'),
    W('1,450', 'Added', 'Added: **1,000 + 450 = 1,450**.', 'Circle the sign. The answer is less than 1,000 mL.', [
        S('Circle the sign', E('1 L ((−)) 450 mL'), '“Take away. The answer is less than 1 L.”'), S('Pour out 450 mL', OUT, '“1 L is 1,000 mL. 450 mL is poured out.”'),
        S('Jump back 450', BACK, '“1,000 − 450 = 550. **550 mL** is left.”')], ('Find 1 L − 350 mL.', '650 mL', '1,350 mL'), use='jugs'),
    W('650', 'Added the 50', 'Took away 400, then added the 50: **600 + 50 = 650**.', 'Take away 50, then take away 400 too.', [
        S('Break apart 450', PW(450, 400, 50), '“450 is 400 and 50. I take away both.”'), S('Take away 50', L(950, (1000, 950, '− 50')), '“1,000 − 50 = 950. Now the 400.”'),
        S('Take away 400 too', BACK, '“950 − 400 = 550. **550 mL** is left.”')], ('Find 1 L − 350 mL.', '650 mL', '750 mL'), show=2)], short='Subtract')]

# ---------------------------------------------------------------- 4
EI = BM([(1, '1/8', 'b')] * 5 + [(1, '1/8', 'y')] * 2 + [(1, '', 'w')])
FS = 'fraction strips'
D['g2-add-fractions'] = [Q('5/8 + 2/8 = 7/8', '7/8', [
    W('7/16', 'Added the bottom numbers too', 'Added the tops and the bottoms: 5 + 2 = 7 and 8 + 8 = 16. But the parts are still eighths.', 'The parts stay eighths. Add only the tops.', [
        S('Show both fractions', FR((5, 8, '5/8'), (2, 8, '2/8', 'y')), '“Each bar has 8 equal parts. Each part is 1 eighth.”'), S('Put the parts together', EI, '“5 eighths and 2 eighths. The parts are still **eighths**.”'),
        S('Count the eighths', FR((7, 8, '7/8')), '“7 parts out of 8. **5/8 + 2/8 = 7/8**”')], ('3/6 + 2/6 =', '5/6', '5/12'), use=FS),
    W('3/8', 'Subtracted', 'Took away 2 from 5 and wrote 3 eighths. The sign is plus, so the answer must be more than 5 eighths.', 'Circle the sign. Put the parts together.', [
        S('Circle the sign', E('5/8 ((+)) 2/8'), '“Plus. The answer is more than 5/8.”'), S('Put the parts together', EI, '“5 blue parts and 2 more yellow parts.”'),
        S('Count the parts', FR((7, 8, '7/8')), '“7 eighths. **5/8 + 2/8 = 7/8**”')], ('3/6 + 2/6 =', '5/6', '1/6'), use=FS),
    W('7', 'Forgot the bottom number', 'Added the tops, **5 + 2 = 7**, and wrote no 8. 7 is 7 wholes, not 7 parts.', '7 what? 7 eighths.', [
        S('Name 1 part', FR((1, 8, '1/8')), '“1 of 8 equal parts. Its name is **1 eighth**.”'), S('Put the parts together', EI, '“7 parts. 7 what?” (7 eighths)'),
        S('Write both numbers', E('5/8 + 2/8 = **7/8**'), '“7 says how many parts. 8 says what kind. **7/8**”')], ('3/6 + 2/6 =', '5/6', '5'), use=FS)])]

# ---------------------------------------------------------------- 5
OCT = SH(dict(t='octagon', c='l', sides=1), z=150)
D['g2-calculate-perimeter'] = [Q('A 7 cm by 4 cm rectangle: 22 cm', '22 cm', [
    W('11', 'Added only 2 sides', 'Added only 2 sides: **7 + 4 = 11**. A rectangle has 4 sides.', 'Write a number on all 4 sides. Then add.', [
        S('Go round the shape', rect(7, 4, 80, 2), '“Move your finger all the way round. How many sides?” (4)'), S('Write all 4 sides', rect(7, 4, 80, 4), '“Opposite sides are equal: 7 and 7, 4 and 4.”'),
        S('Add all 4 sides', round_(7, 4), '“7 + 4 + 7 + 4 = 22. The perimeter is **22 cm**.”')], ('A 5 cm by 3 cm rectangle. Perimeter?', '16 cm', '8 cm'), use='string'),
    W('28', 'Found the space inside', 'Multiplied: **7 × 4 = 28**. That counts the squares inside, not the way round.', 'Perimeter is the way round. Add the 4 sides.', [
        S('Show the inside', A(4, 7, sq=1), '“28 squares are inside. That is not the perimeter.”'), S('Go round the edge', rect(7, 4, 80, 4), '“Perimeter is the way **round** the shape.”'),
        S('Add all 4 sides', round_(7, 4), '“7 + 4 + 7 + 4 = 22. The perimeter is **22 cm**.”')], ('A 5 cm by 3 cm rectangle. Perimeter?', '16 cm', '15 cm'), use='string')], short='Rectangle'),
    Q('An octagon with 8 sides of 5 inches: 40 inches', '40 inches', [
    W('13', 'Added 8 and 5', 'Added the 2 numbers in the question: **8 + 5 = 13**. But 8 is how many sides.', '8 sides, 5 inches on each: 8 fives.', [
        S('Count the sides', OCT, '“How many sides?” (8)'), S('Write 5 on each side', SH(dict(t='octagon', c='l', sides=['5'] * 8), z=150), '“**Each** side is 5 inches.”'),
        S('Add 8 fives', bar(8, '5', '40 inches', 8), '“8 × 5 = 40. The perimeter is **40 inches**.”')], ('5 equal sides of 3 inches. Perimeter?', '15 inches', '8 inches')),
    W('20', 'Used only 4 sides', 'Used 4 sides, like a square: **4 × 5 = 20**. An octagon has 8 sides.', 'An octagon has 8 sides. Count 8 fives.', [
        S('Compare the shapes', SH(dict(t='square', l='4 sides'), dict(t='octagon', l='8 sides', c='y')), '“A square has 4 sides. An octagon has 8.”'), S('Number the sides', OCT, '“Touch and count: 1, 2, 3 ... **8** sides.”'),
        S('Count in 5s, 8 times', HC(5, 40, by=5, c=4, hi=[40]), '“5, 10, 15 ... 40. The perimeter is **40 inches**.”')], ('5 equal sides of 3 inches. Perimeter?', '15 inches', '12 inches'))], short='Octagon')]

# ---------------------------------------------------------------- 6
_t = lambda x, y, s, z=18: f'<text x="{x}" y="{y}" font-size="{z}" fill="#1A1614" text-anchor="middle" font-family="Andika,Lexend,sans-serif" font-weight="700">{s}</text>'
WEDGE = SV(160, 160, '<circle cx="80" cy="80" r="74" fill="#fff" stroke="#1A1614" stroke-width="3.5"/><path d="M80 80L22.8 47A66 66 0 0 1 80 14Z" fill="#F6C96A"/>'
           '<path d="M80 80V22" stroke="#1F4E8C" stroke-width="6" stroke-linecap="round"/><path d="M80 80L44.5 59.5" stroke="#1A1614" stroke-width="8" stroke-linecap="round"/><circle cx="80" cy="80" r="5" fill="#1A1614"/>'
           + _t(97, 27, 12) + _t(25, 66, 10) + _t(141, 86, 3) + _t(80, 147, 6) + _t(18, 88, 9))
PC = 'a paper clock'
D['g2-compare-angles'] = [Q('The angle at 10:00 is acute', 'acute', [
    W('obtuse', 'Looked at the long hands', 'Thinks long hands make a big angle. The size of an angle is the turn, not the length of the lines.', 'Look at the turn, not at how long the hands are.', [
        S('Show 2 angles', LN((30, 125, 30, 85), (30, 125, 64.6, 105), (125, 125, 125, 15), (125, 125, 220.3, 70), w=[(120, 147, 'same turn')]), '“Short lines and long lines. The **turn** is the same.”'),
        S('Look at the turn', CK((10, 0, '10:00')), '“From 10 to 12. Is it a big turn?” (No, a small turn)'),
        S('Compare with a square corner', AN((60, 'acute'), (90, 'right')), '“It is smaller than a square corner. It is **acute**.”')], ('Show 11:00 on a clock. Is the angle acute or obtuse?', 'acute', 'obtuse'), use=PC),
    W('very big', 'Looked at the big space', 'Looked at the big space, from 12 past 3, 6 and 9 to 10. We use the small space between the hands.', 'Use the small space between the hands.', [
        S('Show 10:00', CK((10, 0, '10:00')), '“There are 2 spaces between the hands. Which one is small?”'), S('Color the small space', WEDGE, '“The angle is **here**, from 10 to 12.”'),
        S('Compare with a square corner', AN((60, 'acute'), (90, 'right')), '“It is smaller than a square corner. It is **acute**.”')], ('Show 2:00 on a clock. Is the angle acute or obtuse?', 'acute', 'obtuse'), use=PC),
    W('right', 'Saw one hand point up', 'One hand points straight up, so thought it is a right angle. A right angle needs a square corner.', 'A right angle fits the corner of a paper.', [
        S('Show a square corner', AN((90, 'right')), '“The corner of a paper is a **right** angle.”'), S('Compare 9:00 and 10:00', CK((9, 0, '9:00'), (10, 0, '10:00')), '“9:00 is a square corner. At 10:00 the hands are closer.”'),
        S('Name the angle', AN((60, 'acute')), '“Smaller than a square corner: **acute**.”')], ('Show 1:00 on a clock. Is the angle acute, right or obtuse?', 'acute', 'right'), use='a paper clock and a paper corner')])]

# ---------------------------------------------------------------- 7
D['g2-compare-capacity-and-volume'] = [Q('5 L > 200 mL', '>', [
    W('<', 'Looked only at the numbers', 'Saw that **5 < 200** and did not look at L and mL.', '1 L is 1,000 mL. Use the same unit.', [
        S('Show 1 L and 200 mL', full(1, (200, 1000, '200 mL')), '“Even 1 liter is more than 200 mL.”'), S('Write both in mL', E('5 L = **5,000** mL', '5,000 > 200'), '“1 L is 1,000 mL. So 5 L is 5,000 mL.”'),
        S('Look at both', LB(('5 L', 5000, 'b', '5,000 mL'), ('200 mL', 200, 'y')), '“5 L is much more. **5 L > 200 mL**”')], ('Write <, > or =. 2 L and 900 mL', '>', '<'), show=2, use='jugs')], short='5 L and 200 mL'),
    Q('Half a liter (500 mL) is more than 400 mL', 'half a liter', [
    W('400 mL', 'Thinks half is a small amount', 'Saw a big number in 400 mL and only the word “half”. Half a liter is 500 mL.', 'Half of 1,000 mL is 500 mL.', [
        S('Fill 1 liter', JG((1000, 1000, '1 L', 100)), '“1 liter is **1,000 mL**.”'), S('Find half', JG((500, 1000, 'half a liter', 100)), '“Half of 1,000 is **500**.”'),
        S('Compare', JG((500, 1000, '500 mL', 100), (400, 1000, '400 mL', 100)), '“500 is more than 400. **Half a liter** is more.”')], ('Which is more: half a liter or 300 mL?', 'half a liter', '300 mL'), use='jugs'),
    W('250 mL', 'Halved two times', 'Found half of 500, not half of 1,000. Or thinks that 1 liter is 500 mL.', 'Start with 1,000 mL. Halve it one time.', [
        S('Show 1 liter', BM([(1, '1,000 mL', 'b')], top='1 liter'), '“1 liter is **1,000 mL**, not 500.”'), S('Cut it in half one time', BM([(1, '500', 'b'), (1, '500', 'y')], top='1,000 mL'), '“2 equal parts. 500 + 500 = 1,000.”'),
        S('Compare', JG((500, 1000, 'half a liter', 100), (400, 1000, '400 mL', 100)), '“Half a liter is 500 mL. **Half a liter** is more.”')], ('Half of 2 liters is how many mL?', '1,000 mL', '500 mL'), use='jugs')], short='Which is more?')]

# ---------------------------------------------------------------- 8
KG = BM([(10, '1 kg', 'b'), (3, '', 'y')], [(10, '1 kg', 'b'), (10, '1 kg', 'b'), (10, '1 kg', 'b'), (3, '', 'y')])
D['g2-compare-mass'] = [Q('900 g < 1 kg', '<', [
    W('>', 'Looked only at the numbers', 'Saw that **900 > 1** and did not look at g and kg.', '1 kg is 1,000 g. Use the same unit.', [
        S('Say what 1 kg is', E('1 kg = **1,000 g**'), '“1 kilogram is 1,000 grams.”'), S('Compare in grams', LB(('900 g', 900, 'y', '900 g'), ('1 kg', 1000, 'b', '1,000 g')), '“900 is less than 1,000.”'),
        S('Put them on a balance', BS('900 g', '1 kg', 'r'), '“1 kg is heavier. **900 g < 1 kg**”')], ('Write <, > or =. 700 g and 1 kg', '<', '>'), use='a balance')], short='900 g and 1 kg'),
    Q('1 kg 300 g < 3 kg 300 g', '<', [
    W('=', 'Looked only at the grams', 'Saw 300 g and 300 g and stopped. The kilograms are not the same.', 'Compare the kilograms first: 1 kg and 3 kg.', [
        S('Start with the kilograms', TB(['kg', 'g'], ['1', '300'], ['3', '300'], h=1, hi=[(None, 0)]), '“Look at the kg first. 1 or 3: which is more?” (3)'), S('Show both', KG, '“The yellow 300 g is the same. The second one has **2 kg more**.”'),
        S('Put them on a balance', BS('1 kg 300 g', '3 kg 300 g', 'r'), '“**1 kg 300 g < 3 kg 300 g**”')], ('Write <, > or =. 2 kg 400 g and 5 kg 400 g', '<', '='), use='a balance'),
    W('>', 'Turned the sign round', 'Knows that 3 kg is more, but wrote the sign the wrong way round.', 'The open side goes to the bigger one.', [
        S('Find the heavier one', KG, '“Which one is heavier?” (3 kg 300 g)'), S('Open side to the bigger one', E('small **<** big', '1 kg **<** 3 kg'), '“The open side looks at the **bigger** one.”'),
        S('Read it out loud', BS('1 kg 300 g', '3 kg 300 g', 'r'), '“1 kg 300 g is less than 3 kg 300 g. I write **<**.”')], ('Write <, > or =. 2 kg 400 g and 5 kg 400 g', '<', '>'))], short='1 kg 300 g and 3 kg 300 g')]

# ---------------------------------------------------------------- 9
def eighths(to, **o): return NL(0, 1, .125, W=200, t=[(0, '0')] + [(k / 8, f'{k}/8') for k in range(1, to + 1)] + [(1, '1')], **o)
COUNT = 'Count on in sixths. What comes next: 2/6, 3/6, ?, ?'
D['g2-count-in-fractions-on-a-number-line'] = [Q('After 5/8 come 6/8 and 7/8', '6/8 and 7/8', [
    W('6/9 and 7/10', 'Changed the bottom number', 'Added 1 to the top and 1 to the bottom each time. But the line is still cut into eighths.', 'The bottom number stays 8.', [
        S('Show 5/8', FR((5, 8, '5/8')), '“8 equal parts. 5 are blue.”'), S('Color 1 more part', FR((6, 8, '6/8')), '“Now 6 are blue. Still **8** equal parts: 6/8.”'),
        S('Count on the line', eighths(7), '“Only the top number changes: **6/8**, **7/8**, 1.”')], (COUNT, '4/6 and 5/6', '4/7 and 5/8'), use=FS),
    W('6 and 7', 'Wrote whole numbers', 'Counted 5, 6, 7 and forgot the 8 under each number. These numbers are between 0 and 1.', 'Between 0 and 1 we count in eighths.', [
        S('Look at the ends', eighths(5), '“The line goes from 0 to 1. Is 6 on this line?” (No)'), S('Count parts', FR((6, 8, '6/8'), (7, 8, '7/8', 'y')), '“6 eighths, 7 eighths. I write the 8 too.”'),
        S('Write the fractions', eighths(7), '“5/8, **6/8**, **7/8**, 1.”')], (COUNT, '4/6 and 5/6', '4 and 5'), use=FS),
    W('7/8 and 8/8', 'Missed 1 jump', 'Went from 5/8 to 7/8. That is 2 jumps, so 6/8 is missing.', 'Jump 1 eighth each time.', [
        S('Add 1 part', FR((5, 8, '5/8'), (6, 8, '6/8', 'y')), '“5 parts and 1 more part is 6 parts.”'), S('Make 1 jump', eighths(6, j=[(5 / 8, 6 / 8, '+ 1/8')]), '“1 jump from 5/8 lands on **6/8**.”'),
        S('Jump again', eighths(7, j=[(5 / 8, 6 / 8, ''), (6 / 8, 7 / 8, '')]), '“**6/8**, **7/8**. The next mark is 1.”')], (COUNT, '4/6 and 5/6', '5/6 and 6/6'), use=FS)])]

# ---------------------------------------------------------------- 10
PARTS27 = GM([20, 7], [3], [[60, 21]])
D['g2-divide-a-2-digit-number-by-a-1-digit-number-flexible-partitioning'] = [Q('81 ÷ 3 = 27', '27', [
    W('80 and 1', 'Broke 81 into tens and ones', 'Broke 81 into 80 and 1. We cannot make equal groups of 3 from 80 or from 1.', 'Choose 2 parts that are multiples of 3: 60 and 21.', [
        S('Count in 3s', HC(60, 81, by=3, c=4, hi=[60, 81]), '“Is 80 here?” (No) “80 is not a multiple of 3.”'), S('Choose 60 and 21', PW(81, 60, 21), '“3 × 20 = 60 and 3 × 7 = 21. Both work.”'),
        S('Divide each part', same(27, 3), '“60 ÷ 3 = 20 and 21 ÷ 3 = 7. **81 ÷ 3 = 27**”')], ('Find 72 ÷ 3. How do you break apart 72?', '60 and 12', '70 and 2'), use=BLOCKS),
    W('20', 'Divided only the 60', 'Found **60 ÷ 3 = 20** and forgot the other part, 21.', 'Divide both parts. Then add.', [
        S('Break apart 81', PW(81, 60, 21), '“60 and 21. I divide **both** parts.”'), S('Divide the 21 too', shared(21, 3), '“21 ÷ 3 = **7**. We need this part too.”'),
        S('Add the 2 answers', PARTS27, '“20 + 7 = 27. **81 ÷ 3 = 27**”')], ('72 ÷ 3 =', '24', '20'), use=BLOCKS),
    W('41', 'Did not divide the 21', 'Divided the 60, then added all of the 21: **20 + 21 = 41**.', '21 ÷ 3 = 7. Add 7, not 21.', [
        S('Break apart 81', PW(81, 60, 21), '“60 and 21. I divide **both** parts.”'), S('Divide each part', E('60 ÷ 3 = 20', '21 ÷ 3 = **7**'), '“21 is shared too. Each group gets 7.”'),
        S('Show 3 equal groups', same(27, 3), '“20 + 7 = 27. **81 ÷ 3 = 27**”')], ('72 ÷ 3 =', '24', '32'), use=BLOCKS)])]

# ---------------------------------------------------------------- 11
D['g2-divide-a-2-digit-number-by-a-1-digit-number-no-exchange'] = [Q('64 ÷ 2 = 32', '32', [
    W('30', 'Forgot the 4 ones', 'Shared the tens, **60 ÷ 2 = 30**, and forgot the 4 ones.', 'Share the ones too: 4 ÷ 2 = 2.', [
        S('Make 64', B(64), '“6 tens and 4 ones. I share all of it.”'), S('Share the tens', same(30, 2), '“3 tens each. Are we finished?” (No, 4 ones are left)'),
        S('Share the 4 ones', same(32, 2), '“2 ones each. 30 + 2 = 32. **64 ÷ 2 = 32**”')], ('48 ÷ 2 =', '24', '20'), show=2, use=BLOCKS),
    W('34', 'Did not divide the 4', 'Divided the 60, then added all 4 ones: **30 + 4 = 34**.', 'Share the 4 ones: 2 each, not 4 each.', [
        S('Make 64', B(64), '“6 tens and 4 ones. I make 2 equal groups.”'), S('Share the 4 ones', G(2, 2, t='sq', c='o', w='2'), '“4 ones for 2 groups. Each group gets **2**.”'),
        S('Put tens and ones together', same(32, 2), '“3 tens and 2 ones each. **64 ÷ 2 = 32**”')], ('48 ÷ 2 =', '24', '28'), use=BLOCKS),
    W('5', 'Forgot that 6 is 6 tens', 'Worked with 6, not 60: 6 ÷ 2 = 3 and 4 ÷ 2 = 2. Then **3 + 2 = 5**.', 'The 6 is 6 tens. 60 ÷ 2 = 30.', [
        S('Say what the 6 is', B(64), '“The 6 is **6 tens**. That is 60, not 6.”'), S('Share the tens', same(30, 2), '“6 tens shared by 2 is 3 tens. That is **30**.”'),
        S('Share the ones', same(32, 2), '“4 ÷ 2 = 2. 30 + 2 = 32. **64 ÷ 2 = 32**”')], ('48 ÷ 2 =', '24', '6'), use=BLOCKS)])]

# ---------------------------------------------------------------- 12
D8 = OB((8, 'c', 'b'), (8, 'c', 'y')); TF = 'ten frames and counters'
D['g2-doubling-and-halving'] = [Q('Double 8 is 16', '16', [
    W('10', 'Added 2', 'Thinks double means 2 more: **8 + 2 = 10**.', 'Double means 8 and 8 again.', [
        S('Make 8', OB((8, 'c', 'b')), '“This is 8.”'), S('Make 8 again', D8, '“Double means **the same again**: 8 and 8.”'),
        S('Count them all', F(8, 8), '“8 + 8 = 16. Double 8 is **16**.”')], ('Double 6.', '12', '8'), use=TF),
    W('4', 'Found half', 'Found half of 8: **8 ÷ 2 = 4**. Double makes the number bigger.', 'Double makes it bigger. Put 8 more.', [
        S('Read the word', E('double ((8))'), '“Double: will I have more or less than 8?” (More)'), S('Make 8 again', D8, '“8 and the same again.”'),
        S('Count them all', F(8, 8), '“8 + 8 = 16. Double 8 is **16**.”')], ('Double 6.', '12', '3'), use=TF),
    W('88', 'Wrote 8 two times', 'Wrote the digit 8 next to the 8. 88 is 8 tens and 8 ones.', 'Double is 8 + 8. Add them.', [
        S('Show what 88 is', B(88), '“88 is 8 **tens** and 8 ones. That is too many.”'), S('Show 8 and 8', D8, '“Double 8 is 8 ones and 8 ones.”'),
        S('Make a ten', F(8, 8), '“10 and 6 more. 8 + 8 = 16. Double 8 is **16**.”')], ('Double 6.', '12', '66'), use=TF)])]

# ---------------------------------------------------------------- 13
UP650 = L(1000, (350, 400, '+ 50'), (400, 1000, '+ 600'))
D['g2-equivalent-capacities-and-volumes-litres-and-millilitres'] = [Q('350 mL and 650 mL make 1 L', '650 mL', [
    W('750', 'Made 10 two times', 'Made 10 hundreds, **3 + 7 = 10**, and 10 tens, **5 + 5 = 10**. 100 too many.', 'Go to 400, then to 1,000.', [
        S('Show 350 mL', JG((350, 1000, '350 mL', 100)), '“1 liter is 1,000 mL. How much more do we need?”'), S('Jump to 400', L(400, (350, 400, '+ 50')), '“50 more makes 400.”'),
        S('Jump to 1,000', UP650, '“50 + 600 = 650. We need **650 mL** more.”')], ('250 mL + ? = 1 L', '750 mL', '850 mL'), show=2, use='jugs'),
    W('1,350', 'Added', 'Added: **1,000 + 350 = 1,350**. That is more than 1 L.', '1,000 is the whole. Find the missing part.', [
        S('Show 350 mL', JG((350, 1000, '350 mL', 100)), '“Can the empty part be more than 1 liter?” (No)'), S('Show the whole', BM([(1000, '1,000 mL', 'b')], [(350, '350', 'y'), (650, '?', 'w')]), '“The whole is 1,000. 350 is one part.”'),
        S('Count up', UP650, '“50 + 600 = 650. We need **650 mL** more.”')], ('250 mL + ? = 1 L', '750 mL', '1,250 mL'), use='jugs')], short='How many more mL?'),
    Q('300 + 700 and 100 + 900 make 1 L: a) and c)', 'a) and c)', [
    W('b)', 'Saw 5 + 5 = 10', 'Saw **5 + 5 = 10** in 550 + 550 and forgot the two 50s. **550 + 550 = 1,100**.', 'Add the tens too: 1,100 mL.', [
        S('Break apart 550', PW(550, 500, 50), '“550 is 500 and 50.”'), S('Add both parts', E('500 + 500 = 1,000', '50 + 50 = **100**'), '“That is 1,100. It is too much.”'),
        S('Compare with 1 L', BM([(1000, '1 L', 'b'), (100, '', 'x')], [(550, '550', 'y'), (550, '550', 'y')], [(300, '300', 'g'), (700, '700', 'g')], [(100, '', 'g'), (900, '900', 'g')]), '“550 + 550 goes past 1 L. Circle **a) and c)**.”')],
        ('350 + 750: is it 1 L?', 'No, 1,100 mL', 'Yes'), show=2),
    W('only a)', 'Stopped at the first one', 'a) is right, but did not check c). The question says “all”.', 'Check every one: a), b) and c).', [
        S('Check a)', BM([(300, '300', 'b'), (700, '700', 'y')], top='1,000 mL'), '“300 + 700 = 1,000. Yes. Do not stop. Check b) and c).”'), S('Check b)', E('550 + 550 = 1,100'), '“1,100 is more than 1,000. No.”'),
        S('Check c)', BM([(100, '100', 'b'), (900, '900', 'y')], top='1,000 mL'), '“100 + 900 = 1,000. Yes. Circle **a) and c)**.”')],
        ('Which make 1 L? 200 + 800, 400 + 600', 'both', 'only the first'), show=2)], short='Circle all that make 1 L')]

# ---------------------------------------------------------------- 14
HALVES = FR((1, 2, '1/2'), (2, 4, '2/4', 'y'), (3, 6, '3/6', 'g'), (4, 8, '4/8', 'p'))
THIRD = 'Use strips. 1/3 = ?/6 = ?/9'
D['g2-equivalent-fractions-on-a-number-line'] = [Q('1/2 = 2/4 = 3/6 = 4/8', '2/4, 3/6, 4/8', [
    W('1/4, 1/6, 1/8', 'Kept 1 on the top', 'Wrote 1 on the top each time. But 1/4, 1/6 and 1/8 are smaller than 1/2.', 'Count the parts that are as long as 1/2.', [
        S('Compare 1/2 and 1/4', FR((1, 2, '1/2'), (1, 4, '1/4', 'y')), '“Are they the same length?” (No, 1/4 is shorter)'), S('Add parts to reach 1/2', FR((1, 2, '1/2'), (2, 4, '2/4', 'y')), '“How many fourths are as long as 1/2?” (2)'),
        S('Do sixths and eighths', HALVES, '“All the same length: 1/2 = **2/4 = 3/6 = 4/8**.”')], (THIRD, '2/6 and 3/9', '1/6 and 1/9'), use=FS),
    W('3/4, 5/6, 7/8', 'Added the same number', 'Added the same number to the top and the bottom: 1 + 2 = 3 and 2 + 2 = 4. These are longer than 1/2.', 'Do not add. Find the same place on the line.', [
        S('Compare 1/2 and 3/4', FR((1, 2, '1/2'), (3, 4, '3/4', 'y')), '“Are they the same length?” (No, 3/4 is longer)'), S('Find 1/2 on the line of fourths', NL(0, 1, .25, W=200, t=[(0, '0'), (.25, '1/4'), (.5, '2/4'), (.75, '3/4'), (1, '1')], m=[(.5, 'half', 'r')]), '“1/2 is at the same place as **2/4**.”'),
        S('Do sixths and eighths', HALVES, '“All the same length: 1/2 = **2/4 = 3/6 = 4/8**.”')], (THIRD, '2/6 and 3/9', '4/6 and 7/9'), use=FS),
    W('2/4, 4/6, 6/8', 'Counted in 2s on the top', 'Found 2/4, then added 2 to the top each time because the bottom goes up by 2.', 'Find each one with the strips.', [
        S('Test 4/6', FR((1, 2, '1/2'), (4, 6, '4/6', 'y')), '“2/4 is right. Is 4/6 as long as 1/2?” (No)'), S('Find the right number', FR((1, 2, '1/2'), (3, 6, '3/6', 'g')), '“How many sixths are as long as 1/2?” (**3**)'),
        S('Check them all', HALVES, '“The same length each time: 1/2 = **2/4 = 3/6 = 4/8**.”')], ('Use strips. 1/2 = ?/6 = ?/8', '3/6 and 4/8', '3/6 and 5/8'), use=FS)])]

# ---------------------------------------------------------------- 15
MMR = RL(7, (0, 6.4), sub=10, w='64 mm')
CM7 = HC(10, 70, by=10, c=7, hi=[70])
D['g2-equivalent-lengths-centimetres-and-millimetres'] = [Q('7 cm = 70 mm', '70 mm', [
    W('700', 'Used 100, not 10', 'Used 100 mm for each cm: **7 × 100 = 700**. 1 cm is only 10 mm.', '1 cm is 10 mm. Count in 10s, 7 times.', [
        S('Look at 1 cm', RL(2, (0, 1), sub=10), '“Count the small spaces in 1 cm.” (10) “1 cm is **10 mm**.”'), S('Count in 10s, 7 times', CM7, '“10 for each centimeter: 10, 20, 30 ... **70**.”'),
        S('Check on the ruler', RL(8, (0, 7), sub=10, w='70 mm'), '“**7 cm = 70 mm**”')], ('4 cm = ? mm', '40', '400'), show=0, use='a ruler'),
    W('17', 'Added 10', 'Added 10: **7 + 10 = 17**. Every one of the 7 cm has 10 mm.', 'Each cm has 10 mm: 7 tens.', [
        S('Look at 1 cm', RL(2, (0, 1), sub=10), '“1 cm is **10 mm**.”'), S('Write 10 on each cm', bar(7, '10', '7 cm', 7), '“**Each** centimeter is 10 mm. That is 7 tens.”'),
        S('Count the tens', CM7, '“10, 20, 30 ... 70. **7 cm = 70 mm**”')], ('4 cm = ? mm', '40', '14'), use='a ruler')], short='7 cm'),
    Q('64 mm = 6 cm 4 mm', '6 cm 4 mm', [
    W('4 cm 6 mm', 'Swapped the numbers', 'Put the 6 and the 4 in the wrong boxes. The 6 is 6 tens, and 10 mm is 1 cm.', 'The tens are the cm. The ones are the mm.', [
        S('Show 64', B(64), '“64 is **6 tens** and 4 ones.”'), S('Find 64 mm', MMR, '“6 whole centimeters, then 4 small spaces.”'),
        S('Write the numbers', TB(['cm', 'mm'], ['6', '4'], h=1, z=40), '“10 mm is 1 cm, so 6 tens is 6 cm. **6 cm 4 mm**”')], ('38 mm = ? cm ? mm', '3 cm 8 mm', '8 cm 3 mm'), use='a ruler'),
    W('60 cm 4 mm', 'Did not change 60 mm to cm', 'Broke 64 into 60 and 4, but wrote cm after the 60. 60 mm is 6 cm.', '60 mm is 6 cm.', [
        S('Break apart 64', PW('64', '60', '4'), '“60 mm and 4 mm.”'), S('Change 60 mm', E('10 mm = 1 cm', '60 mm = **6 cm**'), '“6 tens of mm is 6 cm.”'),
        S('Check on the ruler', MMR, '“6 cm and 4 more mm. **6 cm 4 mm**”')], ('38 mm = ? cm ? mm', '3 cm 8 mm', '30 cm 8 mm'), use='a ruler')], short='64 mm')]

# ---------------------------------------------------------------- 16
M100 = NL(0, 100, 10, W=260, t=[(0, '0'), (50, '50'), (100, '100')], j=[(0, 100, '1 meter')])
M9 = HC(100, 900, by=100, c=3, hi=[900])
BM265 = BM([(100, '100', 'b'), (100, '100', 'b'), (65, '65', 'y')], top='265 cm')
MS_ = 'a meter stick'
D['g2-equivalent-lengths-metres-and-centimetres'] = [Q('9 m = 900 cm', '900 cm', [
    W('90', 'Used 10, not 100', 'Used 10 cm for each meter: **9 × 10 = 90**. 1 meter is 100 cm.', '1 m is 100 cm. Count in 100s, 9 times.', [
        S('Show 1 meter', M100, '“How many centimeters are in 1 meter?” (100)'), S('Count in 100s, 9 times', M9, '“100 for each meter: 100, 200, 300 ... **900**.”'),
        S('Write it', E('9 × 100 = 900', '9 m = **900 cm**'), '“9 hundreds is 900. **9 m = 900 cm**”')], ('6 m = ? cm', '600', '60'), show=0, use=MS_),
    W('109', 'Added 100', 'Added: **9 + 100 = 109**. Every one of the 9 meters has 100 cm.', 'Each meter has 100 cm: 9 hundreds.', [
        S('Show 1 meter', M100, '“1 meter is **100 cm**.”'), S('Write 100 for each meter', TB(*[['100'] * 3] * 3), '“**Each** meter is 100 cm. That is 9 hundreds.”'),
        S('Count the hundreds', M9, '“100, 200, 300 ... 900. **9 m = 900 cm**”')], ('6 m = ? cm', '600', '106'), use=MS_)], short='9 m'),
    Q('265 cm = 2 m 65 cm', '2 m 65 cm', [
    W('26 m 5 cm', 'Made meters from tens', 'Used 10 cm for each meter: 26 tens and 5. 1 meter is 100 cm.', 'Take out the hundreds: 2 meters.', [
        S('Show 265', B(265), '“How many hundreds?” (2)'), S('Take out the meters', BM265, '“100 cm is 1 meter. I have **2** meters and 65 cm.”'),
        S('Write the numbers', TB(['m', 'cm'], ['2', '65'], h=1, z=40), '“265 cm is **2 m 65 cm**.”')], ('348 cm = ? m ? cm', '3 m 48 cm', '34 m 8 cm'), use=MS_),
    W('200 m 65 cm', 'Did not change 200 cm to m', 'Broke 265 into 200 and 65, but wrote m after the 200. 200 cm is 2 m.', '200 cm is 2 m.', [
        S('Break apart 265', PW(265, 200, 65), '“200 cm and 65 cm.”'), S('Change 200 cm', E('100 cm = 1 m', '200 cm = **2 m**'), '“2 hundreds of cm is 2 meters.”'),
        S('Put it together', BM([(100, '1 m', 'b'), (100, '1 m', 'b'), (65, '65', 'y')], top='265 cm'), '“2 meters and 65 cm. **2 m 65 cm**”')], ('348 cm = ? m ? cm', '3 m 48 cm', '300 m 48 cm'), use=MS_)], short='265 cm')]

# ---------------------------------------------------------------- 17
D['g2-equivalent-masses-kilograms-and-grams'] = [Q('400 g + 600 g = 1 kg', '600', [
    W('1,400', 'Added 1,000', 'Added the 2 numbers: **400 + 1,000 = 1,400**. But 1 kg is the total.', '1,000 g is the total. Count up from 400.', [
        S('Read the = sign', BS('400 g + ?', '1 kg'), '“Both sides weigh the same: 1 kg, 1,000 g.”'), S('Show the total', BM([(10, '1,000 g', 'b')], [(4, '400 g', 'y'), (6, '?', 'w')]), '“1,000 is the total. 400 is one part.”'),
        S('Count up from 400', L(1000, (400, 1000, '+ 600')), '“400 and **600** more is 1,000.”')], ('700 g + ? g = 1 kg', '300', '1,700'), use='a balance'),
    W('6', 'Forgot the hundreds', 'Used **4 + 6 = 10** and wrote 6. But the 4 is 4 hundreds, so the 6 is 6 hundreds.', '4 hundreds and 6 hundreds make 1,000.', [
        S('Say what the 4 is', B(400), '“400 is **4 hundreds**.”'), S('Make 10 hundreds', B((10, 0, 0), n={'h': 6}), '“4 hundreds and **6 hundreds** make 10 hundreds. That is 1,000.”'),
        S('Write the number', E('4 + 6 = 10', '400 + **600** = 1,000'), '“6 hundreds is **600**. 400 g + 600 g = 1 kg.”')], ('700 g + ? g = 1 kg', '300', '3'), use=BLOCKS)])]

# ---------------------------------------------------------------- 18
def thirds(t, **o): return NL(0, 1, 1 / 3, W=220, t=[(0, '0'), *t, (1, '1 kg')], **o)
T3 = [(1 / 3, '1/3'), (2 / 3, '2/3')]
SCALE = '0 to 1 kg scale, 4 equal parts. Arrow on mark 3. Mass?'
D['g2-fractions-and-scales'] = [Q('The bag is 2/3 kg', '2/3 kg', [
    W('2 kg', 'Counted the parts as kg', 'The arrow is at part 2, so wrote 2 kg. But the whole scale is only 1 kg.', 'The whole is 1 kg. Each part is 1/3 kg.', [
        S('Look at the ends', XT(0), '“The scale ends at 1 kg. Is the bag more than 1 kg?” (No, less)'), S('Name each part', thirds(T3, j=[(0, 1 / 3, '1'), (1 / 3, 2 / 3, '2'), (2 / 3, 1, '3')]), '“3 equal parts make 1 kg. Each part is **1/3**.”'),
        S('Count to the arrow', FR((2, 3, '2/3')), '“2 of the 3 parts. The bag is **2/3 kg**.”')], (SCALE, '3/4 kg', '3 kg'), use='a scale'),
    W('2/4', 'Counted the marks', 'Counted 4 marks: 0, the 2 small marks and 1 kg. The bottom number is how many spaces.', 'Count the spaces between the marks: 3.', [
        S('Look at the scale', XT(0), '“Point to the **spaces** between the marks.”'), S('Count the spaces', thirds([], j=[(0, 1 / 3, '1'), (1 / 3, 2 / 3, '2'), (2 / 3, 1, '3')]), '“1, 2, 3. There are **3** equal spaces.”'),
        S('Read the arrow', thirds(T3, m=[(2 / 3, 'bag', 'r')]), '“The arrow is 2 spaces from 0. The bag is **2/3 kg**.”')], (SCALE, '3/4 kg', '3/5 kg'), use='a scale'),
    W('1/3', 'Read the part that is left', 'Counted the 1 part that is left, from the arrow to 1 kg. We always count from 0 to the arrow.', 'Start at 0 and count to the arrow.', [
        S('Look at the scale', XT(0), '“Where do we start?” (At 0)'), S('Jump from 0 to the arrow', thirds([], m=[], j=[(0, 1 / 3, '1'), (1 / 3, 2 / 3, '2')]), '“1 part, **2** parts. Stop at the arrow.”'),
        S('Write the fraction', FR((2, 3, '2/3')), '“2 of the 3 equal parts. The bag is **2/3 kg**.”')], (SCALE, '3/4 kg', '1/4 kg'), use='a scale')])]

# ---------------------------------------------------------------- 19
HO = (20, 75, 220, 75); VE = (120, 12, 120, 138)
SUN = SV(240, 150, '<rect width="240" height="90" fill="#FFF1C9"/><circle cx="120" cy="90" r="34" fill="#F6C96A" stroke="#1A1614" stroke-width="2.5"/><rect y="90" width="240" height="60" fill="#7A9AC2"/><path d="M0 90H240" stroke="#C62828" stroke-width="6"/>')
TREE = SV(200, 160, '<circle cx="100" cy="42" r="38" fill="#8DBB8F" stroke="#1A1614" stroke-width="2.5"/><rect x="90" y="78" width="20" height="70" fill="#F2C8A0" stroke="#1A1614" stroke-width="2.5"/><path d="M20 148H180" stroke="#1A1614" stroke-width="3"/><path d="M100 78V148" stroke="#C62828" stroke-width="6"/>')
BOTH = LN((10, 60, 130, 60), (200, 8, 200, 112), w=[(70, 90, 'horizontal'), (200, 136, 'vertical')], W=250)
D['g2-horizontal-and-vertical'] = [Q('Across is horizontal, down is vertical', 'horizontal, vertical', [
    W('Swapped the words', 'Mixed up the 2 words', 'Wrote vertical for the line across and horizontal for the line down.', 'Horizontal goes across, like the horizon.', [
        S('Show the horizon', SUN, '“The **horizon** goes across. Horizontal lines go across too.”'), S('Show a tree', TREE, '“The tree goes up and down. Up and down is **vertical**.”'),
        S('Say both words', BOTH, '“Across: **horizontal**. Down: **vertical**.”')], ('Hold a pencil flat, from left to right. Which word?', 'horizontal', 'vertical'), show=2, use='a pencil'),
    W('Used 1 word', 'Used 1 word for both lines', 'Circled horizontal for both lines, or vertical for both. The 2 lines go different ways.', 'Across and down are 2 ways, so 2 words.', [
        S('Show the line across', LN((*HO, 'k', 'a')), '“Move your arm across. Say **horizontal**.”'), S('Show the line down', LN((*VE, 'k', 'a')), '“Move your arm up and down. Say **vertical**.”'),
        S('Look at both', BOTH, '“2 different ways, 2 words. Across: **horizontal**. Down: **vertical**.”')], ('Hold a pencil up and down. Which word?', 'vertical', 'horizontal'), show=2, use='your arm or a pencil')])]

# ---------------------------------------------------------------- 20
def mins(end, t, j): return NL(0, end, 5, W=250, t=t, j=j)
GO4 = mins(45, [(0, '3:40'), (20, '4:00')], [(0, 20, '+ 20')])
GO425 = mins(45, [(0, '3:40'), (20, '4:00'), (45, '4:25')], [(0, 20, '+ 20'), (20, 45, '+ 25')])
H1 = NL(0, 80, 10, W=250, t=[(20, '4:50'), (80, '5:50')], j=[(80, 20, '− 1 hour')])
H2 = NL(0, 80, 10, W=250, t=[(0, '4:30'), (20, '4:50'), (80, '5:50')], j=[(80, 20, '− 1 hour'), (20, 0, '− 20')])
D['g2-hours-and-minutes-use-durations'] = [Q('3:40 and 45 minutes more is 4:25', '4:25', [
    W('3:85', 'Went past 60 minutes', 'Added **40 + 45 = 85**. An hour has only 60 minutes, so the clock starts a new hour at 4:00.', 'Stop at 4:00. Then add the 25 that are left.', [
        S('Show 3:40', CK((3, 40, '3:40'), five=2), '“How many minutes to 4:00?” (20)'), S('Stop at 4:00', GO4, '“20 minutes are used. **25** are left.”'),
        S('Add what is left', GO425, '“20 + 25 = 45. It ends at **4:25**.”')], ('Start 2:50. Add 30 minutes.', '3:20', '2:80'), show=2, use=PC),
    W('4:45', 'Added all 45 after 4:00', 'Went to 4:00, then added all 45 minutes. But 20 of them were used to get to 4:00.', 'Break 45 into 20 and 25.', [
        S('Break apart 45', PW(45, 20, 25), '“20 takes me to 4:00. 25 are left.”'), S('Jump to 4:00', GO4, '“20 minutes are used now.”'),
        S('Jump 25 more', GO425, '“20 + 25 = 45. It ends at **4:25**.”')], ('Start 2:50. Add 30 minutes.', '3:20', '3:30'), use=PC)], short='End time'),
    Q('1 hour 20 minutes before 5:50 is 4:30', '4:30', [
    W('7:10', 'Went forward', 'Added 1 hour and 20 minutes to 5:50. But 5:50 is the end, and the start is earlier.', '5:50 is the end. Go back.', [
        S('Show the end time', CK((5, 50, '5:50')), '“5:50 is the **end**. Is the start before or after?” (Before)'), S('Go back 1 hour', H1, '“1 hour before 5:50 is 4:50.”'),
        S('Go back 20 minutes', H2, '“20 minutes before 4:50 is 4:30. It started at **4:30**.”')], ('End 3:40. It lasts 1 hour 10 minutes. Start?', '2:30', '4:50'), show=2, use=PC),
    W('4:50', 'Forgot the 20 minutes', 'Went back 1 hour to 4:50 and stopped. The 20 minutes are not used yet.', 'Go back 1 hour, then 20 minutes more.', [
        S('Break apart the time', BM([(3, '1 hour', 'b'), (2, '20 min', 'y')], top='1 hour 20 min'), '“2 parts: 1 hour **and** 20 minutes.”'), S('Go back 1 hour', H1, '“Now I am at 4:50. Am I finished?” (No)'),
        S('Go back 20 minutes', H2, '“20 minutes before 4:50 is 4:30. It started at **4:30**.”')], ('End 3:40. It lasts 1 hour 10 minutes. Start?', '2:30', '2:40'), show=2, use=PC)], short='Start time')]

# ---------------------------------------------------------------- 21
HATS = G(2, 2, 2, 2, 2, 2, w=[f'hat {i}' for i in range(1, 7)], t='heart')
D['g2-how-many-ways'] = [Q('6 hats and 2 scarves: 6 × 2 = 12 ways', '12', [
    W('8', 'Added', 'Added the hats and the scarves: **6 + 2 = 8**. That counts the things, not the ways to wear them.', 'Every hat can go with 2 scarves: 6 × 2.', [
        S('Start with hat 1', G(2, w='hat 1', t='heart'), '“Hat 1 can go with scarf 1 or scarf 2. That is **2 ways**.”'), S('Do it for every hat', HATS, '“6 hats. **2 ways** for each hat.”'),
        S('Multiply', A(6, 2, lb=1), '“6 groups of 2. **6 × 2 = 12** ways.”')], ('4 shirts, 3 pants. How many ways?', '12', '7'), use='paper hats and scarves'),
    W('6', 'Used each hat 1 time', 'Gave 1 scarf to each hat and stopped. Each hat can go with the other scarf too.', 'Each hat has 2 ways, not 1.', [
        S('Hat 1 with scarf 1', G(1, w='hat 1', t='heart'), '“This is 1 way. Can hat 1 go with the other scarf?” (Yes)'), S('Do it for every hat', HATS, '“**2 ways** for each hat.”'),
        S('Count in 2s', HC(2, 12, by=2, c=6, hi=[12]), '“2, 4, 6, 8, 10, 12. **6 × 2 = 12** ways.”')], ('4 shirts, 3 pants. How many ways?', '12', '4'), use='paper hats and scarves')], short='Hats and scarves'),
    Q('5 fruits, 3 drinks: No, 5 × 3 = 15 ways', 'No. 5 × 3 = 15', [
    W('Yes', 'Thinks we add', 'Thinks **5 + 3 = 8** gives the ways. 8 is how many things there are.', 'Every fruit can go with 3 drinks: 5 × 3.', [
        S('Start with fruit 1', G(3, w='fruit 1', t='cup'), '“Fruit 1 can go with drink 1, 2 or 3. That is **3 ways**.”'), S('Do it for every fruit', G(3, 3, 3, 3, 3, w='3 ways', t='cup'), '“5 fruits. 3 ways for each one.”'),
        S('Multiply', A(5, 3, lb=1), '“5 × 3 = 15, not 8. **No**, Ali is not correct.”')], ('4 cakes, 2 drinks. “6 ways.” Is it correct?', 'No, 8 ways', 'Yes'), use='counters')], short='Is Ali correct?')]

# ---------------------------------------------------------------- 22
J4 = JG((400, 1000, '400 mL', 100)); JUG = 'A 1,000 mL jug, 10 equal parts. Water at part 7. How much?'
P10 = TB(*[['100'] * 5] * 2)
D['g2-measure-capacity-and-volume-in-millilitres'] = [Q('The water is at 400 mL', '400 mL', [
    W('4', 'Counted the marks', 'Counted 4 parts and stopped. Each part is 100 mL, not 1 mL.', 'Each part is 100 mL. Count in 100s.', [
        S('Look at the pitcher', XT(0), '“10 equal parts make 1,000 mL.”'), S('Find 1 part', P10, '“10 equal parts: 1,000 ÷ 10 = 100. Each part is **100 mL**.”'),
        S('Count in 100s', J4, '“100, 200, 300, 400. The water is at **400 mL**.”')], (JUG, '700 mL', '7 mL'), use='a jug and water'),
    W('40', 'Counted in 10s', 'Counted 10 for each part: 10, 20, 30, 40. But 10 parts of 10 is only 100, not 1,000.', '10 parts make 1,000, so each part is 100.', [
        S('Test 10 for each part', E('10 × 10 = 100', 'The top is **1,000**'), '“10 parts of 10 is only 100. It is too small.”'), S('Find 1 part', P10, '“10 parts of 100 is 1,000. Each part is **100 mL**.”'),
        S('Count in 100s', J4, '“100, 200, 300, 400. The water is at **400 mL**.”')], (JUG, '700 mL', '70 mL'), use='a jug and water'),
    W('600', 'Counted from the top', 'Counted the 6 empty parts from the top down. That is the empty space, not the water.', 'Start at the bottom, at 0.', [
        S('Point to the water', XT(0), '“Where is 0?” (At the bottom) “We start there.”'), S('Count up from 0', J4, '“100, 200, 300, **400**. Stop at the top of the water.”'),
        S('Check the 2 parts', BM([(4, '400', 'b'), (6, '600 empty', 'w')], top='1,000 mL'), '“600 mL is empty. The water is **400 mL**.”')], (JUG, '700 mL', '300 mL'), use='a jug and water')])]

# ---------------------------------------------------------------- 23
G50 = NL(0, 50, 10, W=250, t=[(0, '0'), (50, '50')], j=[(k, k + 10, '10') for k in range(0, 50, 10)])
G40 = NL(0, 50, 10, W=250, m=[(40, '40 g', 'r')])
DIAL = 'From 0 to 100 there are 5 gaps. The needle is on mark 4. Mass?'
D['g2-measure-mass-in-grams'] = [Q('1 interval is 10 g, the mass is 40 g', '40 g', [
    W('4 g', 'Counted the gaps', 'Counted 4 gaps and stopped. Each gap is 10 g, not 1 g.', 'Each gap is 10 g. Count in 10s.', [
        S('Look at the scale', XT(0), '“The needle is between 0 and 50.”'), S('Find 1 gap', G50, '“5 equal gaps make 50. Each gap is **10 g**.”'),
        S('Count in 10s', G40, '“10, 20, 30, 40. The mass is **40 g**.”')], (DIAL, '80 g', '4 g'), use='a scale'),
    W('50 g', 'Read the closest number', 'Read the printed number next to the needle. The needle is 1 mark before 50.', 'The needle is not on 50. Count from 0.', [
        S('Look at the needle', XT(0), '“Is the needle on 50?” (No, it is before 50)'), S('Find 1 gap', G50, '“From 0 to 50 there are 5 gaps. Each gap is **10 g**.”'),
        S('Count to the needle', G40, '“10, 20, 30, 40. Stop. The mass is **40 g**.”')], (DIAL, '80 g', '100 g'), show=2, use='a scale'),
    W('49 g', 'Thinks each mark is 1 g', 'Saw that the needle is 1 mark before 50 and took away 1: **50 − 1 = 49**. But 1 mark is 10 g.', '1 mark back from 50 is 10 g less.', [
        S('Look at the scale', XT(0), '“The needle is 1 mark before 50.”'), S('Find 1 gap', G50, '“5 gaps make 50, so each gap is **10 g**, not 1 g.”'),
        S('Go back 1 gap', NL(0, 50, 10, W=250, j=[(50, 40, '− 10')]), '“50 − 10 = 40. The mass is **40 g**.”')], (DIAL, '80 g', '99 g'), use='a scale')])]

# ---------------------------------------------------------------- 24
SQ4 = MS([[20, 0], [70, 0], [70, 70], [20, 70]], ['4 cm'] * 4)
D['g2-measure-perimeter'] = [Q('A 5 cm by 2 cm rectangle: 14 cm', '14 cm', [
    W('7', 'Added only 2 sides', 'Added the 2 numbers from the rulers: **5 + 2 = 7**. A rectangle has 4 sides.', 'Write a number on all 4 sides. Then add.', [
        S('Read the rulers', rect(5, 2, 56, 2), '“5 cm long and 2 cm high. How many sides?” (4)'), S('Write all 4 sides', rect(5, 2, 56, 4), '“Opposite sides are equal: 5 and 5, 2 and 2.”'),
        S('Add all 4 sides', round_(5, 2), '“5 + 2 + 5 + 2 = 14. The perimeter is **14 cm**.”')], ('A 6 cm by 2 cm rectangle. Perimeter?', '16 cm', '8 cm'), use='a ruler'),
    W('10', 'Found the space inside', 'Multiplied: **5 × 2 = 10**. That counts the squares inside, not the way round.', 'Perimeter is the way round. Add the 4 sides.', [
        S('Show the inside', A(2, 5, sq=1), '“10 squares are inside. That is not the perimeter.”'), S('Go round the edge', rect(5, 2, 56, 4), '“Perimeter is the way **round** the shape.”'),
        S('Add all 4 sides', round_(5, 2), '“5 + 2 + 5 + 2 = 14. The perimeter is **14 cm**.”')], ('A 6 cm by 2 cm rectangle. Perimeter?', '16 cm', '12 cm'), use='string')], short='Rectangle'),
    Q('A square with perimeter 16 cm: side 4 cm', '4 cm', [
    W('8', 'Shared by 2', 'Shared 16 between 2 sides: **16 ÷ 2 = 8**. A square has 4 equal sides.', '4 equal sides: 16 ÷ 4.', [
        S('Count the sides', SH(dict(t='square', c='l', sides=1), z=130), '“A square has **4** equal sides.”'), S('Share 16 between 4 sides', bar(4, '?', '16 cm', 0), '“16 is all 4 sides. 16 ÷ 4 = **4**.”'),
        S('Check it', SQ4, '“4 + 4 + 4 + 4 = 16. One side is **4 cm**.”')], ('A square. Perimeter 20 cm. One side?', '5 cm', '10 cm'), use='16 cubes'),
    W('12', 'Took away 4', 'Took away 4 because a square has 4 sides: **16 − 4 = 12**.', 'Share 16 between the 4 sides.', [
        S('Read what 16 is', bar(4, '?', '16 cm', 0), '“16 cm is **all 4 sides** together.”'), S('Share 16', G(4, 4, 4, 4, w=['side 1', 'side 2', 'side 3', 'side 4'], t='sq'), '“16 shared by 4 sides. Each side gets **4**.”'),
        S('Check it', SQ4, '“4 + 4 + 4 + 4 = 16. One side is **4 cm**.”')], ('A square. Perimeter 20 cm. One side?', '5 cm', '16 cm'), use='16 cubes')], short='Square')]

# ---------------------------------------------------------------- 25
T24 = B((0, 24, 0))
D['g2-multiples-of-10'] = [Q('24 × 10 = 240', '240', [
    W('48', 'Added 24 and 24', 'Added: **24 + 24 = 48**. 24 × 10 is 24 tens, not 2 times 24.', '24 × 10 is 24 tens.', [
        S('Show 24 tens', T24, '“24 × 10 means **24 tens**.”'), S('Exchange 20 tens', B((2, 4, 0), n={'h': 2}), '“10 tens is 100. 20 tens is **200**. 4 tens are left.”'),
        S('Read the number', V(['2', '4', '0']), '“2 hundreds and 4 tens. **24 × 10 = 240**”')], ('16 × 10 =', '160', '32'), use=BLOCKS),
    W('34', 'Added 10', 'Added: **24 + 10 = 34**. The sign is ×.', '× 10 means 24 tens, not 10 more.', [
        S('Circle the sign', times(24, 10), '“Times. 24 groups of 10.”'), S('Show 24 tens', T24, '“Count in 10s: 10, 20, 30 ... There are **24 tens**.”'),
        S('Exchange 20 tens', B((2, 4, 0), n={'h': 2}), '“200 and 40. **24 × 10 = 240**”')], ('16 × 10 =', '160', '26'), use=BLOCKS),
    W('204', 'Thought 4 tens is 4', 'Knew that 20 tens is 200, then added 4 ones: **200 + 4 = 204**. The 4 is 4 tens.', '4 tens is 40, not 4.', [
        S('Show 24 tens', T24, '“20 tens and 4 more **tens**.”'), S('Look at the 4 tens', B((2, 4, 0), n={'t': 4}), '“20 tens is 200. These 4 are tens: **40**.”'),
        S('Read the number', V(['2', '4', '0'], hi=1), '“200 + 40 = 240. **24 × 10 = 240**”')], ('16 × 10 =', '160', '106'), use=BLOCKS)])]

# ---------------------------------------------------------------- 26
TWOS = HC(22, 40, by=2, c=5, hi=[28, 32])
JUMP2 = NL(26, 34, 1, W=250, j=[(30, 32, '+ 2'), (30, 28, '− 2')])
N40 = 'Multiples of 2: next after 40, and before 40?'
D['g2-multiples-of-2'] = [Q('Multiples of 2: 28, 30, 32', '32 and 28', [
    W('31 and 29', 'Counted in 1s', 'Went 1 up and 1 down. 31 and 29 are odd. They are not multiples of 2.', 'Multiples of 2 go up and down in 2s.', [
        S('Make pairs with 31', OB((31, 'c', 'b'), per=16), '“2 rows. 1 is alone. So 31 is not a multiple of 2.”'), S('Jump 2 each way', JUMP2, '“2 more is **32**. 2 less is **28**.”'),
        S('Check in the 2s', TWOS, '“Next is **32**. Before is **28**.”')], (N40, '42 and 38', '41 and 39'), use='counters'),
    W('28 and 32', 'Swapped next and before', 'Found the right numbers, but wrote them in the wrong boxes. Next is bigger, before is smaller.', 'Next is after 30. Before is smaller.', [
        S('Find 30', HC(26, 34, by=2, c=5, hi=[30]), '“I count in 2s. I stop at 30.”'), S('Go forward', L(32, (30, 32, '+ 2')), '“**Next** means after. After 30 comes **32**.”'),
        S('Go back', JUMP2, '“**Before** 30 is 28. Next: **32**. Before: **28**.”')], (N40, '42 and 38', '38 and 42'), use='a number line'),
    W('40 and 20', 'Counted in 10s', 'Went 10 up and 10 down. 40 and 20 are multiples of 2, but not the closest ones.', 'Go 2 up and 2 down, not 10.', [
        S('Count in 2s from 20', HC(20, 40, by=2, c=6, hi=[30]), '“Many multiples of 2 are between 30 and 40.”'), S('Jump 2 each way', JUMP2, '“The very next one is **32**. The one before is **28**.”'),
        S('Check in the 2s', TWOS, '“Next is **32**. Before is **28**.”')], (N40, '42 and 38', '50 and 30'), use='a number line')])]

# ---------------------------------------------------------------- 27
D['g2-multiples-of-5-and-10'] = [Q('90 is a multiple of 5 and of 10', 'Yes and yes', [
    W('5: No', 'Thinks 5s end only in 5', 'Thinks that multiples of 5 must end in 5. They end in 5 or in 0.', 'Multiples of 5 end in 5 or 0.', [
        S('Count in 5s', HC(5, 50, by=5, c=2), '“Look at the ones digits: 5, 0, 5, 0. They end in **5 or 0**.”'), S('Find 90', HC(55, 100, by=5, c=2, hi=[90]), '“Is 90 here?” (Yes) “It ends in 0.”'),
        S('Answer both', TB(['', '5', '10'], ['90', 'Yes', 'Yes'], h=1, z=34), '“90 is a multiple of 5: **yes**. Of 10: **yes**.”')], ('Is 70 a multiple of 5?', 'Yes', 'No'), show=0),
    W('10: No', 'Thinks only 1 answer is yes', 'Said yes for 5, so said no for 10. A number can be a multiple of 5 and also of 10.', 'A number can be a multiple of both.', [
        S('Make 90', B(90), '“9 tens and no ones. So it is a multiple of 10.”'), S('Compare 5s and 10s', MM(HC(55, 100, by=5, c=2, hi=[90]), HC(60, 100, by=10, c=1, hi=[90])), '“90 is in the 5s **and** in the 10s.”'),
        S('Answer both', TB(['', '5', '10'], ['90', 'Yes', 'Yes'], h=1, z=34), '“Multiple of 5: **yes**. Multiple of 10: **yes**.”')], ('Is 60 a multiple of 5, of 10, or both?', 'both', 'only 5'), use=BLOCKS),
    W('ones digit 9', 'Read the tens digit', 'Read the 9. The 9 is the tens digit. The ones digit is the last one, 0.', 'The ones digit is the last digit.', [
        S('Make 90', B(90), '“9 tens. How many ones?” (0)'), S('Find the ones', V(['9', '0'], hi=1), '“The ones digit is the last digit: **0**.”'),
        S('Use the 0', E('90 ends in **0**', '5: yes', '10: yes'), '“It ends in 0. So it is a multiple of 5, **yes**, and of 10, **yes**.”')], ('What is the ones digit of 70?', '0', '7'), use=BLOCKS)])]

# ---------------------------------------------------------------- 28
D['g2-multiply-a-2-digit-number-by-a-1-digit-number-no-exchange'] = [Q('23 × 2: 40, 6 and 46', '40, 6, 46', [
    W('4, 6, 10', 'Wrote 4 for 2 × 20', 'Used 2 × 2, not 2 × 20. The 2 in 23 is 2 tens. Then **4 + 6 = 10**.', '2 × 20 is 4 tens. That is 40.', [
        S('Say what the 2 is', B(23), '“The 2 in 23 is **2 tens**. That is 20.”'), S('Double the tens', same(20, 2), '“2 tens and 2 tens is 4 tens. 2 × 20 = **40**.”'),
        S('Put it together', same(23, 2), '“40 and 6. **23 × 2 = 46**”')], ('32 × 2 =', '64', '10'), use=BLOCKS),
    W('43', 'Did not double the 3', 'Doubled the 20, then added only 3: **40 + 3 = 43**.', 'Double the ones too: 2 × 3 = 6.', [
        S('Make 23 two times', same(23, 2), '“2 groups of 23. How many ones in all?” (6)'), S('Multiply each part', GM([20, 3], [2], [[40, 6]]), '“2 × 20 = 40 and 2 × 3 = **6**.”'),
        S('Add the parts', B(46), '“40 + 6 = 46. **23 × 2 = 46**”')], ('32 × 2 =', '64', '62'), use=BLOCKS)], short='23 × 2'),
    Q('14 × 2 = 28', '28', [
    W('16', 'Added 2', 'Added: **14 + 2 = 16**.', 'Circle the sign. Make 2 groups of 14.', [
        S('Circle the sign', times(14, 2), '“Times. 14 × 2 is the same as 2 × 14: 2 groups of 14.”'), S('Make 2 groups', same(14, 2), '“14 and 14 again.”'),
        S('Count them all', B(28), '“2 tens and 8 ones. **14 × 2 = 28**”')], ('12 × 4 =', '48', '16'), use=BLOCKS),
    W('18', 'Did not double the 10', 'Doubled only the 4: **10 + 8 = 18**. The ten must be doubled too.', 'Double the ten too: 2 × 10 = 20.', [
        S('Make 14 two times', same(14, 2), '“How many tens?” (2) “How many ones?” (8)'), S('Multiply each part', GM([10, 4], [2], [[20, 8]]), '“2 × 10 = **20** and 2 × 4 = 8.”'),
        S('Add the parts', B(28), '“20 + 8 = 28. **14 × 2 = 28**”')], ('12 × 4 =', '48', '18'), use=BLOCKS)], short='14 × 2')]

# ---------------------------------------------------------------- 29
D['g2-multiply-a-2-digit-number-by-a-1-digit-number-with-exchange'] = [Q('27 × 3: 21 + 60 = 81', '81', [
    W('621', 'Put 6 next to 21', 'Wrote the 6 tens next to the 21. The 2 in 21 is 2 tens, so the tens must be added.', 'Add the parts: 60 + 21.', [
        S('Multiply each part', GM([20, 7], [3], [[60, 21]]), '“20 × 3 = 60 and 7 × 3 = 21.”'), S('Show 60 and 21', {'k': 'b2', 'a': B(60), 'b': B(21)}, '“6 tens and 2 tens. That is **8 tens** and 1 one.”'),
        S('Add the parts', C('60', '21', '+', ans='81'), '“60 + 21 = 81. **27 × 3 = 81**”')], ('26 × 3 =', '78', '618'), use=BLOCKS),
    W('67', 'Did not multiply the 7', 'Found **20 × 3 = 60**, then added only one 7: **60 + 7 = 67**.', '3 groups have 3 sevens: 21.', [
        S('Make 3 groups of 27', same(27, 3), '“Each group has 2 tens and 7 ones.”'), S('Count the ones', A(3, 7), '“There are 3 sevens. 7 × 3 = **21**.”'),
        S('Add the parts', GM([20, 7], [3], [[60, 21]]), '“60 + 21 = 81. **27 × 3 = 81**”')], ('26 × 3 =', '78', '66'), use=BLOCKS)], short='27 × 3'),
    Q('45 × 3 = 135', '135', [
    W('125', 'Lost the new ten', 'Found 5 × 3 = 15, wrote the 5 and forgot the 1 ten. 4 × 3 is 12 tens, so wrote 125.', '15 is 1 ten and 5 ones. Add the ten.', [
        S('Multiply each part', GM([40, 5], [3], [[120, 15]]), '“40 × 3 = 120 and 5 × 3 = 15.”'), S('Show 120 and 15', {'k': 'b2', 'a': B(120), 'b': B(15, n={'t': 1})}, '“Look: 15 has **1 more ten**.”'),
        S('Add the parts', C('120', ' 15', '+', ans='135'), '“2 tens + 1 ten = 3 tens. **45 × 3 = 135**”')], ('36 × 3 =', '108', '98'), use=BLOCKS),
    W('48', 'Added 3', 'Added: **45 + 3 = 48**.', 'Circle the sign. Make 3 groups of 45.', [
        S('Circle the sign', times(45, 3), '“Times. 45 × 3 is the same as 3 × 45: 3 groups of 45.”'), S('Make 3 groups', same(45, 3), '“45 and 45 and 45. The answer is more than 100.”'),
        S('Multiply each part', GM([40, 5], [3], [[120, 15]]), '“120 + 15 = 135. **45 × 3 = 135**”')], ('36 × 3 =', '108', '39'), use=BLOCKS)], short='45 × 3')]

# ---------------------------------------------------------------- 30
G43 = G(3, 3, 3, 3, c='b')
D['g2-multiply-by-3'] = [Q('4 groups of 3: 4 × 3 = 12', '12', [
    W('7', 'Added 4 and 3', 'Added: **4 + 3 = 7**. The 4 is how many groups, not how many counters.', '4 groups of 3: 3 + 3 + 3 + 3.', [
        S('Look at the groups', G43, '“How many groups?” (4) “How many in each?” (3)'), S('Jump in 3s, 4 times', NL(0, 12, 3, W=250, j=[(k, k + 3, '+ 3') for k in range(0, 12, 3)]), '“3, 6, 9, **12**. That is 4 threes.”'),
        S('Write the multiplication', A(4, 3, lb=1), '“4 rows of 3. **4 × 3 = 12**”')], ('5 equal groups of 3. How many?', '15', '8'), use='counters'),
    W('9', 'Counted only 3 groups', 'Saw the number 3 and used 3 groups: **3 × 3 = 9**. There are 4 groups.', 'Count the groups first: 4.', [
        S('Number the groups', G(3, 3, 3, 3, c='b', w=['1', '2', '3', '4']), '“Touch each group: 1, 2, 3, **4**.”'), S('Add 3 for each group', E('3 + 3 + 3 + 3', '= **12**'), '“4 groups, so I write 3 **four** times.”'),
        S('Write the multiplication', A(4, 3, lb=1), '“4 groups of 3. **4 × 3 = 12**”')], ('5 equal groups of 3. How many?', '15', '9'), show=0, use='counters')])]

# ---------------------------------------------------------------- 31
TURN = MM((A(4, 5), '4 × 5'), (A(5, 4), '5 × 4'))
D['g2-multiply-by-4'] = [Q('4 rows of 5: 4 × 5 = 20 and 5 × 4 = 20', '4 × 5, 5 × 4', [
    W('4 × 5, 4 × 5', 'Wrote the same fact 2 times', 'The first fact is right. The second one is the same fact again.', 'Turn the array: 4 rows of 5, then 5 rows of 4.', [
        S('Read the rows', A(4, 5, lb=1), '“4 rows of 5. **4 × 5 = 20**”'), S('Turn the paper', A(5, 4, lb=1), '“Now it is 5 rows of 4. **5 × 4 = 20**”'),
        S('Write both facts', TURN, '“The same 20 dots, 2 facts: **4 × 5** and **5 × 4**.”')], ('Draw 3 rows of 6. Write 2 facts.', '3 × 6 and 6 × 3', '3 × 6 and 3 × 6'), use='an array card'),
    W('9', 'Added 4 and 5', 'Added the 2 numbers: **4 + 5 = 9**. There are many more than 9 dots.', '4 rows of 5: count in 5s.', [
        S('Look at 1 row', A(4, 5, s=1), '“1 row has 5. How many rows?” (4)'), S('Count in 5s', HC(5, 20, by=5, c=4, hi=[20]), '“4 rows: 5, 10, 15, **20**.”'),
        S('Write both facts', TURN, '“**4 × 5 = 20** and **5 × 4 = 20**.”')], ('Draw 3 rows of 6. How many in all?', '18', '9'), use='an array card'),
    W('4 × 5, 10 × 2', 'Did not use the array', '**10 × 2 = 20** is true, but this array does not have 10 rows of 2.', 'Use the numbers in the array: 4 and 5.', [
        S('Count rows and columns', A(4, 5, lb=1), '“I see 4 rows and 5 columns. No 10, no 2.”'), S('Turn the paper', A(5, 4, lb=1), '“The numbers are still **5** and **4**.”'),
        S('Write both facts', TURN, '“**4 × 5 = 20** and **5 × 4 = 20**.”')], ('Draw 3 rows of 6. Write 2 facts.', '3 × 6 and 6 × 3', '3 × 6 and 9 × 2'), use='an array card')])]

# ---------------------------------------------------------------- 32
BAGS = G(*[8] * 7, t='oval', c='o', w=[str(i) for i in range(1, 8)])
D['g2-multiply-by-8'] = [Q('7 bags of 8 dates: 7 × 8 = 56', '56', [
    W('15', 'Added 7 and 8', 'Added: **7 + 8 = 15**. The 7 is how many bags, not dates.', '7 bags with 8 in each: 7 eights.', [
        S('Look at 1 bag', G(8, c='o'), '“1 bag has 8 dates. 2 bags have 16. That is already more than 15.”'), S('Show all 7 bags', BAGS, '“7 bags. **8 dates in each one**.”'),
        S('Count 7 eights', HC(8, 56, by=8, c=7, hi=[56]), '“8, 16, 24 ... 56. **7 × 8 = 56** dates.”')], ('6 bags. 8 dates in each. How many?', '48', '14'), use='counters'),
    W('48', 'Missed 1 bag', 'Counted only 6 eights: **6 × 8 = 48**. There are 7 bags.', '5 eights and 2 eights make 7 eights.', [
        S('Count the bags', BAGS, '“Touch each bag: 1, 2, 3 ... **7**.”'), S('Break 7 rows into 5 and 2', A(7, 8, s=5), '“5 × 8 = 40 and 2 × 8 = 16. That is **7** eights.”'),
        S('Add the parts', E('40 + 16 = 56', '7 × 8 = **56**'), '“**7 × 8 = 56** dates.”')], ('6 bags. 8 dates in each. How many?', '48', '40'), use='counters')])]

# ---------------------------------------------------------------- 33
CUT4 = bar(4, '?', '16'); ONE4 = bar(4, '4', '16', 1); THREE4 = bar(4, '4', '16', 3)
F12 = '2/3 of 12 = ?'
D['g2-non-unit-fractions-of-a-set-of-objects'] = [Q('3/4 of 16 = 12', '12', [
    W('4', 'Found only 1 part', 'Found 1 of the 4 parts: **16 ÷ 4 = 4**, and stopped. That is 1/4. We need 3 parts.', '1 part is 4. We need 3 parts.', [
        S('Cut 16 into 4 parts', ONE4, '“16 ÷ 4 = 4. The blue part is **1/4**.”'), S('Color 3 parts', THREE4, '“3/4 means **3** of the 4 parts.”'),
        S('Add the 3 parts', OB((4, 'c', 'b'), (4, 'c', 'b'), (4, 'c', 'b')), '“4 + 4 + 4 = 12. 3/4 of 16 is **12**.”')], (F12, '8', '4'), use='counters and a bar'),
    W('13', 'Took away 3', 'Took away the 3: **16 − 3 = 13**.', 'Make 4 equal parts. Take 3 of the parts.', [
        S('Read the 4', CUT4, '“The 4 says: make **4 equal parts**.”'), S('Share 16', G(4, 4, 4, 4, c='b'), '“16 ÷ 4 = 4. Each part has 4.”'),
        S('Take 3 parts', THREE4, '“3 parts: 3 × 4 = 12. 3/4 of 16 is **12**.”')], (F12, '8', '10'), use='counters and a bar'),
    W('48', 'Did not divide by 4', 'Multiplied **3 × 16 = 48** and did not share by 4. 3/4 is less than all of the 16.', 'Divide by 4 first. Then multiply by 3.', [
        S('Show the whole', BM([(1, '16', 'b')]), '“This is all of it. Can 3/4 of it be more than 16?” (No)'), S('Divide by 4', ONE4, '“4 equal parts. 16 ÷ 4 = **4**.”'),
        S('Take 3 parts', THREE4, '“3 × 4 = 12. 3/4 of 16 is **12**.”')], (F12, '8', '24'), use='counters and a bar')])]

# ---------------------------------------------------------------- 34
NINE = BM([(1, '', 'b')] * 5 + [(1, '', 'y')] * 4, top='1')
D['g2-partition-the-whole'] = [Q('5/9 + 4/9 = 1', '4/9', [
    W('5/9', 'Wrote the same part again', 'Copied the part that is there. But 5 parts and 5 more parts is 10 parts, and the whole has only 9 parts.', 'The whole is 9 ninths. 4 parts are missing.', [
        S('Show 5/9', FR((5, 9, '5/9')), '“9 equal parts. 5 are blue. How many are white?” (4)'), S('Fill the whole', NINE, '“I need **4 more parts** to make 1 whole.”'),
        S('Write the fraction', E('5/9 + **4/9** = 1'), '“5 ninths and 4 ninths make 9 ninths. That is 1. **4/9**”')], ('3/8 + ? = 1', '5/8', '3/8'), use=FS),
    W('4', 'Forgot the bottom number', 'Saw that 4 parts are missing, but wrote 4. That is 4 wholes, not 4 ninths.', '4 what? 4 ninths.', [
        S('Name 1 part', FR((1, 9, '1/9')), '“1 of 9 equal parts. Its name is **1 ninth**.”'), S('Count the missing parts', NINE, '“4 yellow parts. 4 what?” (4 **ninths**)'),
        S('Write both numbers', FR((5, 9, '5/9'), (4, 9, '4/9', 'y')), '“The missing part is **4/9**.”')], ('3/8 + ? = 1', '5/8', '5'), use=FS)], short='5/9 + ? = 1'),
    Q('Top and bottom the same: the fraction is 1', 'True', [
    W('False', 'Thinks fractions are less than 1', 'Thinks that a fraction is always smaller than 1. When all the parts are there, it is 1 whole.', 'All the parts make 1 whole.', [
        S('Color some parts', FR((3, 4, '3/4')), '“3 of 4 parts. Is it the whole bar?” (No)'), S('Color all the parts', FR((4, 4, '4/4')), '“4 of 4 parts. Now it is the **whole** bar.”'),
        S('Try other fractions', FR((1, 1, '1'), (2, 2, '2/2', 'y'), (4, 4, '4/4', 'g')), '“All the parts is always 1 whole. It is **true**.”')], ('Is 6/6 equal to 1?', 'Yes', 'No'), use=FS)], short='True or false?')]

# ---------------------------------------------------------------- 35
D['g2-reasoning-about-multiplication'] = [Q('4 × 5 = 5 × 4', '=', [
    W('>', 'Thinks a longer row is more', 'One array looks longer, so thought it has more. Both arrays have 20.', 'Count both arrays, or turn one of them.', [
        S('Count 4 rows of 5', A(4, 5, num=1), '“4 rows of 5. That is **20**.”'), S('Count 5 rows of 4', A(5, 4, num=1), '“5 rows of 4. That is **20** too.”'),
        S('Look at both', TURN, '“20 and 20. I write **=**. 4 × 5 = 5 × 4”')], ('Write <, > or =. 3 × 6 and 6 × 3', '=', '>'), use='2 array cards'),
    W('<', 'Looked at the first number', 'Saw that **4 < 5** and stopped. We compare the answers, not the first numbers.', 'The same 2 numbers, swapped: the same answer.', [
        S('Show 4 rows of 5', A(4, 5, lb=1), '“4 rows, 5 in each. This is 20.”'), S('Turn the array', A(5, 4, lb=1), '“I turned it. Did I add any dots?” (No)'),
        S('Compare the answers', E('20 **=** 20', '4 × 5 **=** 5 × 4'), '“The numbers are swapped. The answer is the same: **=**.”')], ('Write <, > or =. 3 × 6 and 6 × 3', '=', '<'), use='2 array cards')])]

# ---------------------------------------------------------------- 36
def cakes(w, c1='b', c2='l'): return BM([(1, w, c1)] * 2 + [(1, w, c2)] * 3, top='15')
C20 = '20 cakes. 2/5 have icing. How many are plain?'
D['g2-reasoning-with-fractions-of-an-amount'] = [Q('15 cakes, 2/5 have icing: 9 are plain', '9', [
    W('6', 'Found the cakes with icing', 'Found **2 × 3 = 6**. These cakes have icing. The question asks for the plain cakes.', '2 parts have icing. 3 parts are plain.', [
        S('Read the question', cakes('?'), '“Blue has icing. White is plain. Which part do we want?” (Plain)'), S('Find 1 part', cakes('3'), '“15 ÷ 5 = 3. Each part is 3 cakes.”'),
        S('Count the plain parts', cakes('3', 'l', 'y'), '“3 plain parts: 3 × 3 = 9. **9** cakes are plain.”')], (C20, '12', '8'), show=2, use='counters and a bar'),
    W('3', 'Found only 1 part', 'Found 1 part, **15 ÷ 5 = 3**, and stopped. 3 of the parts are plain.', '1 part is 3. There are 3 plain parts.', [
        S('Share 15 into 5 parts', G(3, 3, 3, 3, 3), '“15 ÷ 5 = 3. This is **1 part**.”'), S('Find the plain parts', cakes('3', 'l', 'y'), '“2 parts have icing. How many parts are plain?” (3)'),
        S('Add the plain parts', OB((3, 'c', 'y'), (3, 'c', 'y'), (3, 'c', 'y')), '“3 + 3 + 3 = 9. **9** cakes are plain.”')], (C20, '12', '4'), use='counters and a bar'),
    W('13', 'Took away 2', 'Took away 2 cakes: **15 − 2 = 13**. The 2 is 2 parts, not 2 cakes.', '2/5 is 2 parts. Each part is 3 cakes.', [
        S('Show 5 equal parts', cakes('?'), '“2/5 is 2 **parts** of the bar, not 2 cakes.”'), S('Find 1 part', cakes('3'), '“15 ÷ 5 = 3. 2 parts is 6 cakes with icing.”'),
        S('Take away the 6', OB((15, 'c', 'y', '', 6), per=5), '“15 − 6 = 9. **9** cakes are plain.”')], (C20, '12', '18'), use='counters and a bar')])]

# ---------------------------------------------------------------- 37
FOURTY3 = same(40, 3)
D['g2-related-calculations'] = [Q('4 × 2 = 8, so 4 × 20 = 80', '8 and 80', [
    W('8 and 24', 'Added 4 and 20', 'Found 8, then added: **4 + 20 = 24**. The sign is ×.', '4 × 2 tens is 8 tens.', [
        S('Circle the sign', times(4, 20), '“Times. That means 4 groups of 20.”'), S('Make 4 groups of 20', same(20, 4), '“2 tens, 4 times. That is **8 tens**.”'),
        S('Write both facts', E('4 × 2 = **8**', '4 × 20 = **80**'), '“4 × 2 ones is 8 ones. 4 × 2 tens is 8 tens: **80**.”')], ('3 × 20 =', '60', '23'), use=BLOCKS)], short='4 × 2 and 4 × 20'),
    Q('12 ÷ 3 = 4, so 120 ÷ 3 = 40', '40', [
    W('4', 'Forgot the tens', 'Copied **12 ÷ 3 = 4**. But 120 is 12 tens, so the answer is 4 tens.', '12 tens ÷ 3 = 4 tens.', [
        S('Show 120 as tens', B((0, 12, 0)), '“120 is **12 tens**.”'), S('Share by 3', FOURTY3, '“12 tens shared by 3. Each group has **4 tens**.”'),
        S('Write both facts', E('12 ÷ 3 = 4', '120 ÷ 3 = **40**'), '“4 tens is 40. **120 ÷ 3 = 40**”')], ('150 ÷ 3 =', '50', '5'), use=BLOCKS),
    W('400', 'Wrote 1 zero too many', 'Knew the 4, but wrote 2 zeros. 400 is more than the 120 that we share.', '4 tens is 40. It has 1 zero.', [
        S('Show 120', B(120), '“I share 120. Can each group get 400?” (No)'), S('Share 12 tens', FOURTY3, '“Each group has **4 tens**.”'),
        S('Write 4 tens', V(['4', '0'], hi=0), '“4 tens and 0 ones is 40. **120 ÷ 3 = 40**”')], ('150 ÷ 3 =', '50', '500'), use=BLOCKS)], short='120 ÷ 3')]

# ---------------------------------------------------------------- 38
KEY = TB(['I', 'V', 'X'], ['1', '5', '10'], h=1, z=34)
def roman(j): return NL(8, 12, 1, W=250, t=[(8, 'VIII'), (9, 'IX'), (10, 'X'), (11, 'XI'), (12, 'XII')], j=j)
ROM = roman(j=[(10, 9, '− 1'), (10, 11, '+ 1')])
D['g2-roman-numerals-to-12'] = [Q('IX = 9 and XI = 11', '9 and 11', [
    W('IX = 11', 'Added the I', 'Added 1 to 10. But the I is **before** the X, so we take 1 away.', 'I before X: take away 1.', [
        S('Read the letters', KEY, '“I is 1. X is 10.”'), S('Look where the I is', E('((I)) X'), '“The I is **before** the X. Take away 1.”'),
        S('Go 1 back from 10', ROM, '“10 − 1 = 9. **IX is 9**. XI is 11.”')], ('What number is IV?', '4', '6'), show=2, use='letter cards I, V, X'),
    W('XI = 9', 'Took away the I', 'Took 1 from 10. But the I is **after** the X, so we add 1.', 'I after X: add 1.', [
        S('Read the letters', KEY, '“X is 10. I is 1.”'), S('Look where the I is', E('X ((I))'), '“The I is **after** the X. Add 1.”'),
        S('Go 1 up from 10', ROM, '“10 + 1 = 11. **XI is 11**. IX is 9.”')], ('What number is VI?', '6', '4'), show=2, use='letter cards I, V, X'),
    W('4 and 6', 'Thought X is 5', 'Used 5 for X: **5 − 1 = 4** and **5 + 1 = 6**. V is 5. X is 10.', 'V is 5. X is 10.', [
        S('Read the letters', TB(['I', 'V', 'X'], ['1', '5', '10'], h=1, z=34, hi=[(1, 2)]), '“V is 5. X is **10**.”'), S('Make 10', F(10, n=1), '“X is all 10. V is only 5.”'),
        S('Go 1 back and 1 up', ROM, '“10 − 1 = 9 and 10 + 1 = 11. **IX is 9. XI is 11.**”')], ('What number is XII?', '12', '7'), show=0, use='letter cards I, V, X')])]

# ---------------------------------------------------------------- 39
SIX5 = BM([(5, '5', 'p'), (25, '', 'x')], [(5, '5', 'r')] * 6)
PENS = 'A small box has 4 pens. A big box has 3 times as many. How many?'
D['g2-scaling'] = [Q('6 times as many as 5 is 30', '30', [
    W('11', 'Added 6', 'Added: **5 + 6 = 11**. “6 times as many” is not “6 more”.', '6 times as many means 6 groups of 5.', [
        S('Show 5', OB((5, 'c', 'p')), '“This is what Rashid has: 5 bananas.”'), S('Show 5, 6 times', SIX5, '“6 times as many: **6 groups of 5**.”'),
        S('Count the 5s', HC(5, 30, by=5, c=6, hi=[30]), '“6 × 5 = 30. Ebtisam has **30** bananas.”')], (PENS, '12', '7'), use='cubes'),
    W('35', 'Counted Rashid’s 5 too', 'Added the 5 bananas of Rashid to 30: **30 + 5 = 35**. The question asks only about Ebtisam.', 'Count only the 6 boxes of Ebtisam.', [
        S('Look at both bars', SIX5, '“The top bar is Rashid. The long bar is Ebtisam.”'), S('Look only at Ebtisam', BM([(5, '5', 'r')] * 6, top='?'), '“How many fives does Ebtisam have?” (**6**)'),
        S('Count the 5s', A(6, 5, lb=1), '“6 × 5 = 30. Ebtisam has **30** bananas.”')], (PENS, '12', '16'), use='cubes')])]

# ---------------------------------------------------------------- 40
CROSS = FR((6, 8, '6/8', 'y', 2))
D['g2-subtract-fractions'] = [Q('6/8 − 2/8 = 4/8', '4/8', [
    W('4/0', 'Subtracted the bottom too', 'Subtracted the tops and the bottoms: 6 − 2 = 4 and 8 − 8 = 0. The parts are still eighths.', 'The parts stay eighths. Subtract only the tops.', [
        S('Show 6/8', FR((6, 8, '6/8', 'y')), '“8 equal parts. 6 are yellow.”'), S('Cross out 2 parts', CROSS, '“I take 2 parts. Is the bar still cut into 8?” (Yes)'),
        S('Count what is left', FR((4, 8, '4/8', 'y')), '“4 parts of 8. **6/8 − 2/8 = 4/8**”')], ('5/6 − 1/6 =', '4/6', '4/0'), use=FS),
    W('8/8', 'Added', 'Added the tops: **6 + 2 = 8**. The sign is −, so the answer must be less than the 6 parts we had at the start.', 'Circle the sign. Take 2 parts away.', [
        S('Circle the sign', E('6/8 ((−)) 2/8'), '“Take away. The answer is less than 6/8.”'), S('Cross out 2 parts', CROSS, '“I start with 6 parts. I take 2 away.”'),
        S('Count what is left', FR((4, 8, '4/8', 'y')), '“4 eighths. **6/8 − 2/8 = 4/8**”')], ('5/6 − 1/6 =', '4/6', '6/6'), use=FS),
    W('4', 'Forgot the bottom number', 'Subtracted the tops, **6 − 2 = 4**, and wrote no 8. 4 is 4 wholes, not 4 parts.', '4 what? 4 eighths.', [
        S('Name 1 part', FR((1, 8, '1/8', 'y')), '“1 of 8 equal parts. Its name is **1 eighth**.”'), S('Cross out 2 parts', CROSS, '“4 parts are left. 4 what?” (4 eighths)'),
        S('Write both numbers', E('6/8 − 2/8 = **4/8**'), '“4 says how many. 8 says what kind. **4/8**”')], ('5/6 − 1/6 =', '4/6', '4'), use=FS)])]

# ---------------------------------------------------------------- 41
FIFTHS = bar(5, '4', '20', 1); T12 = '1/4 of 12 = ?'
D['g2-unit-fractions-of-a-set-of-objects'] = [Q('1/5 of 20 = 4', '4', [
    W('15', 'Took away 5', 'Took away: **20 − 5 = 15**. 1/5 means 1 of 5 equal parts.', 'Make 5 equal parts. Look at 1 part.', [
        S('Read the 5', bar(5, '?', '20'), '“The 5 says: make **5 equal parts**.”'), S('Share 20', G(4, 4, 4, 4, 4), '“20 ÷ 5 = 4. Each part has 4.”'),
        S('Look at 1 part', FIFTHS, '“1 part is 4. 1/5 of 20 is **4**.”')], (T12, '3', '8'), use='20 counters'),
    W('5', 'Wrote how many parts', 'Wrote the 5 from the fraction. 5 is how many parts, not how many in 1 part.', '5 parts. How many are in 1 part?', [
        S('Count the parts', bar(5, '?', '20'), '“5 is how many **parts**. How many are in each?”'), S('Share 20', G(4, 4, 4, 4, 4), '“Put 1 in each group until 20 are used. Each has **4**.”'),
        S('Look at 1 part', FIFTHS, '“20 ÷ 5 = 4. 1/5 of 20 is **4**.”')], (T12, '3', '4'), use='20 counters'),
    W('100', 'Multiplied', 'Multiplied: **20 × 5 = 100**. A part of 20 cannot be more than 20.', '1/5 is a part of 20. Divide by 5.', [
        S('Show 20', OB((20, 'c', 'y'), per=5), '“This is all of it. Can a part be more than 20?” (No)'), S('Make 5 equal parts', G(4, 4, 4, 4, 4), '“I divide: 20 ÷ 5 = **4**.”'),
        S('Look at 1 part', FIFTHS, '“1 of the 5 parts is 4. 1/5 of 20 is **4**.”')], (T12, '3', '48'), use='20 counters')])]

# ---------------------------------------------------------------- 42
BIG2 = E('4 × 10 = **40**', '10 × 4 = **40**')
D['g2-use-arrays'] = [Q('4 rows of 10: 4 × 10 = 40 and 10 × 4 = 40', '4 × 10, 10 × 4', [
    W('4 × 10 twice', 'Wrote the same fact 2 times', 'The first fact is right. The second one is the same fact again.', 'Turn the array: now it is 10 rows of 4.', [
        S('Read the rows', A(4, 10, lb=1), '“4 rows of 10. **4 × 10 = 40**”'), S('Turn the paper', A(10, 4, lb=1), '“Now it is 10 rows of 4. **10 × 4 = 40**”'),
        S('Write both facts', BIG2, '“The same 40 dots, 2 facts: **4 × 10** and **10 × 4**.”')], ('Draw 3 rows of 5. Write 2 facts.', '3 × 5 and 5 × 3', '3 × 5 and 3 × 5'), use='an array card'),
    W('14', 'Added 4 and 10', 'Added the 2 numbers: **4 + 10 = 14**. There are many more than 14 dots.', '4 rows of 10: count in 10s.', [
        S('Look at 1 row', A(4, 10, s=1), '“1 row has 10. How many rows?” (4)'), S('Count in 10s', HC(10, 40, by=10, c=4, hi=[40]), '“4 rows: 10, 20, 30, **40**.”'),
        S('Write both facts', BIG2, '“**4 × 10 = 40** and **10 × 4 = 40**.”')], ('Draw 3 rows of 5. How many in all?', '15', '8'), use='an array card'),
    W('4 × 9 = 36', 'Missed 1 in each row', 'Counted 9 in each row, not 10: **4 × 9 = 36**.', 'Count 5 and 5 in each row.', [
        S('Count 1 row slowly', OB((10, 'c', 'b'), num=1, gap=5), '“Touch each dot one time: 1, 2, 3 ... **10**.”'), S('See 5 and 5', A(4, 10, s=5, by='c'), '“5 and 5 is 10. Each row has **10**.”'),
        S('Write both facts', BIG2, '“**4 × 10 = 40** and **10 × 4 = 40**.”')], ('Draw 3 rows of 5. How many in all?', '15', '12'), use='counters')])]
