"""Grade 5, fourth batch: percentages, ratio and proportion, scale, equations, coordinates, negative numbers, angles, nets, primes and powers."""
import kit
from kit import *

D = {}
INK, RED, BLUE, FILL, YEL = '#1A1614', '#C62828', '#0D47A1', '#7A9AC2', '#F6C96A'
GRID, CNT, STRIP, CGRID, NLT = 'a hundred grid', 'counters', 'a paper strip', 'a coordinate grid', 'a number line'


def S(h, p, say): return kit.S(h, p, say if '“' in say else f'“{say}”')


# ---------------------------------------------------------------- my own drawings
def tx(x, y, s, z=20, c=BLUE): return f"<text x='{x:g}' y='{y:g}' font-size='{z}' fill='{c}' text-anchor='middle' font-family='Andika,Lexend,sans-serif' font-weight='700'>{s}</text>"
def rc(x, y, w, h, f, k=2.5): return f"<rect x='{x:g}' y='{y:g}' width='{w:g}' height='{h:g}' fill='{f}' stroke='{INK}' stroke-width='{k}'/>"


def PB(n, sh=0, w='', top='', at=None):
    """Percent bar: n equal parts, the first sh blue, w = the word in every part (or a list), top = the whole amount, percents under it (at = only after these parts)."""
    if n == 10 and at is None: at = (sh or 1, 10)
    W, y0 = 310, 38 if top else 4; c = W / n; s = ''; w = w if isinstance(w, list) else [w] * n
    for i in range(n):
        z = min(25, 25 * (c - 6) / max(1, len(str(w[i])) * 14)); s += rc(6 + i * c, y0, c, 52, '#A9C3E3' if i < sh else '#fff') + (tx(6 + (i + .5) * c, y0 + 26 + z * .36, w[i], round(z, 1), RED if w[i] == '?' else INK) if w[i] != '' else '')
    if top: s += f"<path d='M6 {y0 - 4}v-7h{W}v7' fill='none' stroke='{INK}' stroke-width='2.4'/>" + tx(6 + W / 2, 21, top, 22, RED if top == '?' else BLUE)
    for i in range(1, n + 1):
        if at is None or i in at: s += f"<path d='M{6 + i * c:g} {y0 + 52}v8' stroke='{INK}' stroke-width='2.4'/>" + tx(6 + i * c, y0 + 77, f'{100 * i // n}%', 14 if n > 5 and at is None else 18)
    return SV(W + 32, y0 + 84, s)


def trinet(num=False):
    """The net of a triangular prism: 3 rectangles in a row, 2 triangles on the middle one."""
    s = ''.join(rc(6 + i * 64, 60, 64, 76, '#A9C3E3', 3) + (tx(38 + i * 64, 108, i + 1, 26, INK) if num else '') for i in range(3))
    for d, y, n in ((f'M70 60L102 5L134 60Z', 48, 4), (f'M70 136L102 191L134 136Z', 160, 5)): s += f"<path d='{d}' fill='{YEL}' stroke='{INK}' stroke-width='3' stroke-linejoin='round'/>" + (tx(102, y, n, 24, INK) if num else '')
    return SV(204, 196, s)


def quad(hi=None, ar=None):
    """The 4 quadrants with their names; hi = the one to look at (1 to 4), ar = [(x, y)] a walk from 0 right or left, then up or down (in small steps)."""
    P = {1: (112, 6), 2: (6, 6), 3: (6, 86), 4: (112, 86)}; s = ''
    for k, (x, y) in P.items(): s += f"<rect x='{x}' y='{y}' width='106' height='80' fill='{'#FFF1C9' if k == hi else '#fff'}' stroke='#B9AF9F' stroke-width='1.5'/>" + tx(x + (74 if k in (1, 4) else 32), y + 46, ('1st', '2nd', '3rd', '4th')[k - 1], 25, RED if k == hi else INK)
    s += f"<path d='M4 86H220M112 4V168' stroke='{INK}' stroke-width='3.5'/>"
    if ar: x, y = 112 + ar[0], 86 - ar[1]; s += f"<path d='M112 86H{x}V{y}' fill='none' stroke='{RED}' stroke-width='5'/><circle cx='{x}' cy='{y}' r='7' fill='{RED}'/>"
    return SV(224, 172, s)


def rings(n, *k):
    """n rings with the same things in each: rings(3, ('r', 2), ('y', 1)) = 3 rings of 2 red and 1 yellow."""
    C = {'r': '#E58A84', 'y': YEL, 'g': '#8DBB8F', 'b': FILL}; m = max(c for _, c in k); w = m * 28 + 16; h = len(k) * 28 + 14; s = ''; per = 3 if n > 4 else n
    for i in range(n):
        x, y = 4 + i % per * (w + 10), 4 + i // per * (h + 10); s += f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='16' fill='#EAF1FB' stroke='{BLUE}' stroke-width='3'/>"
        for q, (col, c) in enumerate(k): s += ''.join(f"<circle cx='{x + w / 2 + (j - (c - 1) / 2) * 28:g}' cy='{y + 21 + q * 28}' r='11' fill='{C[col]}' stroke='{INK}' stroke-width='1.6'/>" for j in range(c))
    return SV(per * (w + 10) - 2, -(-n // per) * (h + 10) - 2, s)


def sizes(u, *l):
    """Shapes drawn to one scale, u for 1 cm: ('r' rectangle or 't' right triangle, across, up, color, word across, word up, word on the long side)."""
    H = max(b for _, _, b, *_ in l) * u; x = 6; s = ''; C = {'b': '#A9C3E3', 'y': YEL}
    for kind, a, b, col, wa, wb, wl in l:
        w, h = a * u, b * u; y = 10 + H - h; lab = len(wb) * 11 + 10 if wb else 6; x += lab
        s += rc(x, y, w, h, C[col], 3) if kind == 'r' else f"<path d='M{x} {y}V{y + h}H{x + w}Z' fill='{C[col]}' stroke='{INK}' stroke-width='3' stroke-linejoin='round'/>"
        s += tx(x - lab / 2 + 1, y + h / 2 + 7, wb, 19) + tx(x + w / 2, y + h + 24, wa, 19)
        if wl: s += tx(x + w / 2 + len(wl) * 6 + 6, y + h / 2 - 4, wl, 19)
        x += max(w, w / 2 + len(wa) * 6) + (16 if wl else 12)
    return SV(round(x), round(H + 44), s)


# ---------------------------------------------------------------- part 1: percentages, measures, negative numbers, nets
D['g5-fractions-to-percentages'] = [Q('9/10 = 90/100 = 90%', '90%', [
    W('9%', 'Changed only the bottom', 'Multiplied the bottom by 10 but not the top, so the 9 stayed: 9 hundredths is 9%.', 'Multiply the top and the bottom by 10.', [
        S('Shade 9 tenths', DG((90, '9/10'), t=1), '9 of the 10 columns are blue.'),
        S('Cut into 100 squares', DG((90, '90/100')), 'Each column is 10 squares. 9 columns are **90** squares.'),
        S('Multiply the top and the bottom', E('9/10 = 90/100', '= **90%**'), '10 × 10 = 100 and 9 × 10 = 90. It is **90%**.')], ('Change 3/10 to a percentage.', '30%', '3%'), use=GRID),
    W('99%', 'Added 90 to both', 'Added 90 to the bottom and to the top: 10 + 90 = 100 and 9 + 90 = 99.', 'Multiply by 10. Do not add 90.', [
        S('Shade 9 tenths', DG((90, '9/10'), t=1), 'One whole column is white.'),
        S('Count the white squares', DG((90, '90/100')), '10 squares are white, not 1. **90** are blue.'),
        S('Multiply by 10', E('9 × 10 = **90**', '10 × 10 = 100', '9/10 = **90%**'), 'We multiply both numbers by 10. **90%**')], ('Change 3/10 to a percentage.', '30%', '93%'), use=GRID),
    W('0.9%', 'Wrote the decimal with %', 'Changed 9 tenths to 0.9 and put a % sign after it. 0.9 is out of 1. Percent is out of 100.', 'Percent means out of 100.', [
        S('Show 0.9', DG((90, '0.9'), t=1), '0.9 is 9 columns out of 10. That is most of it.'),
        S('Compare 1% and 90%', DG((1, '1%'), (90, '90%')), '1% is one small square. 0.9% is even less than that.'),
        S('Write it out of 100', E('0.9 = 90/100', '= **90%**'), '90 out of 100 is **90%**.')], ('Change 3/10 to a percentage.', '30%', '0.3%'), use=GRID)])]

D['g5-imperial-measures'] = [Q('7 feet = 84 inches', '84', [
    W('19', 'Added 12 and 7', 'Added: **12 + 7 = 19**. But each of the 7 feet has 12 inches.', '7 feet is 7 groups of 12 inches.', [
        S('Show 1 foot', RL(12, u='in'), '1 foot is **12** inches.'),
        S('Show 7 feet', BM([(1, '12')] * 7, top='7 feet'), '7 feet is 12 inches, 7 times. We multiply.'),
        S('Multiply', E('7 × 12', '= 70 + 14', '= **84**'), '**7 × 12 = 84** inches.')], ('Convert 4 feet to inches.', '48', '16'), use='a 12-inch ruler'),
    W('70', 'Used 10 inches in 1 foot', 'Thought that 1 foot is 10 inches: **7 × 10 = 70**.', '1 foot is 12 inches, not 10.', [
        S('Read the ruler', RL(12, u='in'), 'Read the last number. 1 foot is **12** inches.'),
        S('Break apart the 12', GM([10, 2], [7], [[70, 14]]), '7 × 10 is 70. Each foot has **2 more** inches: 14.'),
        S('Add the 2 parts', E('70 + 14 = **84**'), '**7 feet = 84 inches**')], ('Convert 4 feet to inches.', '48', '40'), use='a 12-inch ruler')], short='7 feet to inches'),
    Q('160 ounces = 10 pounds', '10', [
    W('2,560', 'Multiplied', 'Multiplied: **160 × 16 = 2,560**. But a pound is bigger than an ounce, so we need fewer pounds.', 'Ounces to pounds: divide by 16.', [
        S('Show 1 pound', G(16, w='1 pound'), 'It takes **16** ounces to make 1 pound.'),
        S('Make groups of 16', BM([(1, '16')] * 10, top='160 ounces'), 'How many groups of 16 are in 160? (10)'),
        S('Divide', E('160 ÷ 16 = **10**'), '**160 ounces = 10 pounds.** There are fewer pounds than ounces.')], ('Convert 48 ounces to pounds.', '3', '768'))], short='160 ounces to pounds')]

RY = lambda a, b, **k: OB((a, 'c', 'r', 'red'), (b, 'c', 'y', 'yellow'), **k)
D['g5-introduction-to-the-ratio-symbol'] = [Q('red : yellow = 4 : 5, yellow : red = 5 : 4', '4 : 5 and 5 : 4', [
    W('4 : 5 twice', 'Did not change the order', 'Wrote 4 : 5 for yellow : red too. Yellow comes first there, so its number comes first.', 'Read the first word. Write its number first.', [
        S('Show 4 red and 5 yellow', RY(4, 5), '4 red. 5 yellow.'),
        S('Put yellow first', TB(['yellow', ':', 'red'], ['5', ':', '4'], h=1, z=30, hi=[(1, 0)]), 'Which word is first? Yellow. I write **5** first.'),
        S('Say both ratios', E('red : yellow = 4 : 5', 'yellow : red = **5 : 4**'), 'The words change places, so the numbers change places too.')], ('3 blue for every 7 green. Write green : blue.', '7 : 3', '3 : 7'), use=CNT),
    W('4 : 9', 'Used all of them', 'Compared red with all the counters: **4 + 5 = 9**. The question asks for red to yellow.', 'Red : yellow uses the red and the yellow.', [
        S('Point to the red', RY(4, 5), 'How many red? **4**'),
        S('Point to the yellow', RY(4, 5, num=1), 'The second word is yellow, not all. How many yellow? **5**'),
        S('Write it with the symbol', TB(['red', ':', 'yellow'], ['4', ':', '5'], h=1, z=30), 'Red to yellow is **4 : 5**.')], ('3 blue and 7 green. Write blue : green.', '3 : 7', '3 : 10'), use=CNT)], short='Write the 2 ratios'),
    Q('4 : 1 is the same as 1 : 4: False', 'False', [
    W('True', 'Thinks order does not matter', 'Saw the same numbers, 4 and 1. But the first number belongs to the first word.', 'The order tells us which one there is more of.', [
        S('Make red : blue = 4 : 1', OB((4, 'c', 'r', 'red'), (1, 'c', 'b', 'blue')), '4 red for every 1 blue. More red.'),
        S('Make red : blue = 1 : 4', OB((1, 'c', 'r', 'red'), (4, 'c', 'b', 'blue')), '1 red for every 4 blue. More blue.'),
        S('Compare', TB(['red', ':', 'blue'], ['4', ':', '1'], ['1', ':', '4'], h=1, z=28), 'The amounts are different. The answer is **False**.')], ('True or false: 2 : 3 is the same as 3 : 2.', 'False', 'True'), use=CNT)], short='4 : 1 and 1 : 4')]

D['g5-measure-and-classify-angles'] = [Q('An angle of 122° is obtuse', 'obtuse', [
    W('acute', 'Mixed up 2 words', 'Mixed up **acute** and **obtuse**. Acute is less than 90°. 122° is more than 90°.', 'Acute: less than 90°. Obtuse: more than 90°.', [
        S('Show a right angle', AN((90, '90°')), 'Hold up the corner of a paper. This is 90°.'),
        S('Compare with 90°', AN((50, 'acute'), (122, 'obtuse')), 'Smaller than the corner: **acute**. Wider: **obtuse**.'),
        S('Look at 122°', AN((122, '122°'), pro=1), '122 is more than 90 and less than 180. It is **obtuse**.')], ('An angle measures 40°. What type is it?', 'acute', 'obtuse'), use='the corner of a paper'),
    W('reflex', 'Thinks reflex is over 90°', 'Knows that 122° is wider than a right angle, but reflex starts after 180°.', 'Reflex is more than 180°.', [
        S('Show 180°', AN((180, '180°')), 'A straight line is 180°.'),
        S('Go past the straight line', AN((230, 'reflex')), '**Reflex** is more than 180°. It goes past the line.'),
        S('Look at 122°', AN((122, 'obtuse'), pro=1), '122° does not get to 180°. It is **obtuse**.')], ('An angle measures 150°. What type is it?', 'obtuse', 'reflex'), use='2 paper strips'),
    W('right', 'Read "right" as a side', 'Thinks a right angle is one that opens to the right side. In math a right angle is a square corner, 90°.', 'A right angle is exactly 90°.', [
        S('Show a right angle', AN((90, 'right')), 'Right angle means a square corner: exactly **90°**.'),
        S('Turn it', MM((AN((90, '90°')), ''), (AN((90, '90°', 45)), '')), 'It opens another way now. It is still 90°, so still a right angle.'),
        S('Look at 122°', AN((122, '122°'), pro=1), '122° is more than 90°. It is **obtuse**.')], ('A 70° angle opens to the right. What type is it?', 'acute', 'right'), use='the corner of a paper')])]

D['g5-negative-numbers'] = [Q('2 − 6 = −4 and −5 + 8 = 3', '−4 and 3', [
    W('4', 'Turned the numbers around', 'Did **6 − 2 = 4** and did not go past 0.', 'Start at 2. Jump back 6, past 0.', [
        S('Start at 2', NL(-5, 3, 1, m=[(2, 'start', 'r')]), 'The first number is 2. I start at 2.'),
        S('Jump to 0, then go on', NL(-5, 3, 1, j=[(2, 0, '− 2'), (0, -4, '− 4')]), '6 is 2 and 4. Back 2 to 0. Then **4 more**.'),
        S('Read the number', NL(-5, 3, 1, m=[(-4, '−4', 'r')]), 'I am 4 below 0. **2 − 6 = −4**')], ('3 − 8 =', '−5', '5'), use=NLT),
    W('−13', 'Added 5 and 8, kept the −', 'For −5 + 8 added 5 and 8, then wrote the minus sign.', 'Start at −5. Jump up 8, past 0.', [
        S('Start at −5', NL(-6, 4, 1, m=[(-5, 'start', 'r')]), '−5 is 5 below 0. Add means go up, to the right.'),
        S('Jump to 0, then go on', NL(-6, 4, 1, j=[(-5, 0, '+ 5'), (0, 3, '+ 3')]), '8 is 5 and 3. Up 5 to 0. Then **3 more**.'),
        S('Read the number', NL(-6, 4, 1, m=[(3, '3', 'r')]), 'I am above 0. **−5 + 8 = 3**')], ('−4 + 6 =', '2', '−10'), use=NLT)], short='2 − 6 and −5 + 8'),
    Q('From 7 °C to −3 °C is 10 degrees', '10', [
    W('4', 'Did not see the minus', 'Did **7 − 3 = 4**. But −3 is on the other side of 0.', 'Count to 0, then past 0.', [
        S('Find both numbers', NL(-4, 8, 1, m=[(-3, 'night', 'b'), (7, 'day', 'r')]), '7 is above 0. −3 is **below** 0.'),
        S('Stop at 0', NL(-4, 8, 1, j=[(7, 0, '7'), (0, -3, '3')]), '7 to 0 is 7. 0 to −3 is 3.'),
        S('Add the 2 jumps', E('7 + 3 = **10**'), 'The difference is **10 degrees**.')], ('Day 5 °C, night −2 °C. Find the difference.', '7', '3'), use=NLT),
    W('11', 'Counted the numbers', 'Counted the numbers from −3 to 7, with both ends: 11 numbers.', 'Count the jumps, not the numbers.', [
        S('Start at −3', NL(-4, 8, 1, m=[(-3, 'start', 'r')]), 'I am on −3. I have not jumped yet, so I say 0.'),
        S('Count the jumps', NL(-4, 8, 1, j=[(i, i + 1, '') for i in range(-3, 7)]), '1, 2, 3 ... **10** jumps to 7.'),
        S('Check with 0', NL(-4, 8, 1, j=[(-3, 0, '3'), (0, 7, '7')]), '3 + 7 = 10. It is **10 degrees**.')], ('Day 5 °C, night −2 °C. Find the difference.', '7', '8'), use=NLT)], short='7 °C and −3 °C')]

CN = lambda **k: SQ(' b  ', 'bbbb', ' b  ', **k)
D['g5-nets-of-3d-shapes'] = [Q('The net of a cube has 6 squares', '6', [
    W('4', 'Forgot the top and bottom', 'Counted the 4 squares around the sides. Forgot the top and the bottom.', 'Count the top and the bottom too.', [
        S('Touch the sides', SQ('bbbb', num=1), 'Turn the box around. 1, 2, 3, 4 sides.'),
        S('Add the top and the bottom', SQ(' y  ', 'bbbb', ' y  '), 'Touch the top. Touch the bottom. That is **2 more**.'),
        S('Count all the squares', CN(num=1), '4 and 2 more is **6 squares**.')], ('How many faces are in the net of a cereal box?', '6', '4'), use='a box'),
    W('12', 'Counted the edges', 'Counted the 12 edges (lines) of the cube. A net shows the faces, the flat parts.', 'A net shows the flat faces.', [
        S('Touch a face', SH('cube'), 'A face is flat. My hand can lie on it. An edge is only a line.'),
        S('Unfold the box', CN(), 'Open the box. Each square was one **face**.'),
        S('Count the faces', CN(num=1), 'Front, back, 2 sides, top, bottom: **6 squares**.')], ('How many faces are in the net of a cereal box?', '6', '12'), use='a box to unfold')], short='Net of a cube'),
    Q('3 rectangles and 2 triangles: triangular prism', 'c) triangular prism', [
    W('b', 'Saw only the rectangles', 'Chose **rectangular prism** because of the 3 rectangles. A box has 6 faces and no triangles.', 'Look at the 2 end faces. They name the prism.', [
        S('Look at the net', trinet(), 'What shapes do you see?'),
        S('Count each shape', trinet(num=True), '1, 2, 3 rectangles. 4 and 5 are **triangles**.'),
        S('Fold it', SH('tri-prism'), 'The 2 triangles are the ends. It is a **triangular prism**, c.')], ('A net has 5 rectangles and 2 pentagons. Name the 3D shape.', 'pentagonal prism', 'rectangular prism'), use='a paper net')], short='Which 3D shape?')]

D['g5-order-fractions-decimals-and-percentages'] = [Q('4/5 < 85%', '<', [
    W('>', 'Thinks 4/5 looks big', 'Did not change 4/5 to a percentage. 4 of 5 parts looks like a lot, but it is only 80%.', 'Change 4/5 to a percentage first.', [
        S('Cut a bar into 5 parts', PB(5), '100% cut into 5 equal parts. Each part is **20%**.'),
        S('Shade 4 parts', PB(5, 4, '20%'), '20, 40, 60, 80. 4/5 is **80%**.'),
        S('Compare', E('80% (<) 85%', '4/5 **<** 85%'), '80 is less than 85. The sign is **<**.')], ('Write <, > or = between 3/5 and 70%.', '<', '>'), use=STRIP)], short='4/5 and 85%'),
    Q('Smallest first: 13/100, 21%, 7/10, 0.9', '13/100, 21%, 7/10, 0.9', [
    W('7/10 first', 'Looked at the digits only', 'Used the digits 7, 9, 13, 21 and wrote 7/10, 0.9, 13/100, 21%. The numbers are not all out of 100 yet.', 'Change them all to percentages first.', [
        S('Show 7/10 and 13/100', DG((70, '7/10'), (13, '13/100')), 'Which one has more blue? 7/10 is bigger.'),
        S('Change all to percentages', TB(['21%', '0.9', '7/10', '13/100'], ['21%', '90%', '70%', '13%'], z=22, hi=[(1, None)]), '0.9 is 90%. 7/10 is 70%. 13/100 is 13%.'),
        S('Put them in order', DG((13, '13/100'), (21, '21%'), (70, '7/10'), (90, '0.9')), '13, 21, 70, 90. So **13/100, 21%, 7/10, 0.9**.')], ('Smallest first: 0.6, 15%, 3/10', '15%, 3/10, 0.6', '3/10, 0.6, 15%'), use=GRID),
    W('0.9 first', 'Started with the greatest', 'The math is right, but the order goes from greatest to smallest: 0.9, 7/10, 21%, 13/100.', 'Smallest first. Read the words again.', [
        S('Read the question', E('from **smallest**', 'to greatest'), 'Which word comes first? Smallest.'),
        S('Find the smallest', TB(['13/100', '21%', '7/10', '0.9'], ['13%', '21%', '70%', '90%'], z=22, hi=[(None, 0)]), 'Which is the smallest? 13%. **13/100** goes first.'),
        S('Go up', DG((13, '13/100'), (21, '21%'), (70, '7/10'), (90, '0.9')), 'More blue each time: **13/100, 21%, 7/10, 0.9**.')], ('Smallest first: 0.6, 15%, 3/10', '15%, 3/10, 0.6', '0.6, 3/10, 15%'), use=GRID)], short='Put 4 numbers in order')]

D['g5-percentage-of-an-amount-multi-step'] = [Q('30% of 600 = 180, 75% of 320 = 240', '180; 240', [
    W('20', 'Divided by 30', 'For 30% of 600 did **600 ÷ 30 = 20**.', 'Find 10% first, then × 3.', [
        S('Cut 600 into 10 parts', PB(10, 0, '60', '600'), '10% is 600 ÷ 10 = **60**.'),
        S('Take 3 parts', PB(10, 3, '60', '600'), '30% is **3** parts of 60.'),
        S('Multiply', E('3 × 60 = **180**'), '**30% of 600 = 180**')], ('Find 20% of 500.', '100', '25'), use=STRIP),
    W('80', 'Stopped at 25%', 'For 75% of 320 found 25%, **320 ÷ 4 = 80**, and stopped.', '75% is 3 parts of 25%.', [
        S('Cut 320 into 4 parts', PB(4, 1, '80', '320'), '25% is 320 ÷ 4 = 80. This is only 1 part.'),
        S('Take 3 parts', PB(4, 3, '80', '320'), '75% is **3** parts of 80.'),
        S('Multiply', E('3 × 80 = **240**'), '**75% of 320 = 240**')], ('Find 75% of 200.', '150', '50'), use=STRIP)], short='30% of 600, 75% of 320'),
    Q('99% of 6,000 = 5,940', '60; 5,940', [
    W('5,400', 'Took away 10%', 'Took away 10%, which is 600. We need to take away 1%.', '1% is 6,000 ÷ 100 = 60.', [
        S('Show 99%', DG((99, '99%', 1)), 'The whole is 100%. Only **1%** is missing.'),
        S('Find 1%', E('10%: 6,000 ÷ 10 = 600', '**1%**: 6,000 ÷ 100 = **60**'), '1% is one of 100 parts. It is 60, not 600.'),
        S('Take away 1%', BM([(9, '99%'), (1.5, '60', 'y')], top='6,000'), '6,000 − 60 = 5,940. **99% of 6,000 = 5,940**')], ('Find 99% of 3,000.', '2,970', '2,700'), use=GRID),
    W('5,999', 'Took away 1', 'Took away 1, not 1%: **6,000 − 1 = 5,999**.', '1% of 6,000 is 60, not 1.', [
        S('Show 1%', DG((99, '99%', 1)), 'All the squares together are worth 6,000. The yellow one is 1%.'),
        S('Find what 1 square is worth', E('6,000 ÷ 100 = **60**'), '100 squares share 6,000. Each one is worth **60**.'),
        S('Take away 1%', BM([(9, '99%'), (1.5, '60', 'y')], top='6,000'), '6,000 − 60 = 5,940. **99% of 6,000 = 5,940**')], ('Find 99% of 3,000.', '2,970', '2,999'), use=GRID)], short='99% of 6,000')]

D['g5-percentage-of-an-amount-one-step'] = [Q('25% of 240 = 60, 10% of 240 = 24', '60; 24', [
    W('24', 'Divided by 10 for 25%', 'For 25% of 240 did **240 ÷ 10 = 24**. That is 10%, not 25%.', '25% is 1 of 4 parts: ÷ 4.', [
        S('Show 25%', PB(4, 1), 'How many 25% parts make 100%? **4** parts.'),
        S('Share 240 into 4 parts', PB(4, 1, '60', '240'), '240 ÷ 4 = **60**.'),
        S('Compare with 10%', PB(10, 1, '24', '240'), '10% is ÷ 10: 24. 25% is ÷ 4. **25% of 240 = 60**')], ('Find 25% of 80.', '20', '8'), use=STRIP)], short='25% and 10% of 240'),
    Q('20% of 380 = 76', '38; 76', [
    W('19', 'Divided by 20', 'Did **380 ÷ 20 = 19**. We divide by 10 for 10%, but 20% is not ÷ 20.', 'Find 10%, then double it.', [
        S('Cut 380 into 10 parts', PB(10, 1, '38', '380'), '10% is 380 ÷ 10 = **38**.'),
        S('Take 2 parts', PB(10, 2, '38', '380'), '20% is more than 10%, so the answer is more than 38.'),
        S('Double it', E('2 × 38 = **76**'), '**20% of 380 = 76**')], ('Find 20% of 60.', '12', '3'), use=STRIP),
    W('38', 'Stopped at 10%', 'Found 10%, **380 ÷ 10 = 38**, and wrote it for 20% too.', '20% is 2 parts of 10%.', [
        S('Show 10%', PB(10, 1, '38', '380'), 'One part is 10%. It is 38.'),
        S('Shade up to 20%', PB(10, 2, '38', '380'), 'How many parts make 20%? **2**'),
        S('Add the 2 parts', E('38 + 38 = **76**'), '**20% of 380 = 76**')], ('Find 20% of 60.', '12', '6'), use=STRIP)], short='20% of 380')]

D['g5-percentages-missing-values'] = [Q('25% of 180 is 45', '180', [
    W('11.25', 'Divided 45 by 4', 'Found 25% **of 45**: 45 ÷ 4 = 11.25. But 45 is already the 25%.', '45 is 1 part. Find all 4 parts.', [
        S('Show what we know', PB(4, 1, ['45', '?', '?', '?'], '?'), '45 is the **part**. We need the whole.'),
        S('Fill the other parts', PB(4, 1, '45', '?'), 'The parts are equal. Each 25% is 45.'),
        S('Multiply by 4', E('4 × 45 = **180**'), 'The number is **180**. It is bigger than 45.')], ('25% of a number is 8. What is the number?', '32', '2'), use=STRIP),
    W('135', 'Found only the other 75%', 'Did **3 × 45 = 135**. That is the other 3 parts, without the first one.', '100% is 4 parts of 25%.', [
        S('Count the parts', PB(4, 1, ['1', '2', '3', '4']), '25, 50, 75, 100. There are **4** parts in 100%.'),
        S('Put 45 in every part', PB(4, 4, '45', '?'), 'Count the first part too.'),
        S('Multiply by 4', E('4 × 45 = **180**'), 'The number is **180**.')], ('25% of a number is 8. What is the number?', '32', '24'), use=STRIP)], short='25% is 45'),
    Q('15% of 600 is 90', '6; 600', [
    W('13.5', 'Found 15% of 90', 'Took 90 as the whole: 15% of 90 is 13.5. But 90 is the 15%.', '90 is the part. Find 1%, then 100%.', [
        S('Show what we know', BM([(15, '90', 'b'), (85, '')], top='100% = ?'), 'The blue part is 15%. It is worth **90**. The whole is bigger.'),
        S('Find 1%', E('15% is 90', '1% is 90 ÷ 15 = **6**'), '15 parts share 90. Each 1% is 6.'),
        S('Find 100%', TB(['15%', '1%', '100%'], ['90', '6', '600'], h=1, z=28, hi=[(1, 2)]), '100 × 6 = 600. The number is **600**.')], ('20% of a number is 30. What is the number?', '150', '6'))], short='15% is 90')]

D['g5-pie-charts-with-percentages'] = [Q('20% of 200 children = 40', '40', [
    W('20', 'Read the percent as children', 'Wrote the 20 from 20%. That is the answer only when there are 100 children.', '20% means 20 for every 100.', [
        S('Show 20%', FC((1, 5, '20%')), 'Football is 20% of the circle. The whole circle is **200** children.'),
        S('Show 2 hundreds', DG((20, '20 of 100'), (20, '20 of 100')), '20 in each hundred. We have 2 hundreds.'),
        S('Add them', E('20 + 20 = **40**'), '20% of 200 is **40 children**.')], ('A pie chart shows 300 children. Tea is 10%. How many?', '30', '10'), use=GRID),
    W('10', 'Divided by 20', 'Did **200 ÷ 20 = 10**. But 20% is not ÷ 20.', '20% is 1 of 5 equal parts.', [
        S('Cut the circle into 20% parts', FC((1, 5, '20%')), '20, 40, 60, 80, 100. There are **5** parts.'),
        S('Share 200 children', PB(5, 1, '40', '200'), '200 ÷ 5 = **40** in each part.'),
        S('Read the football part', FC((1, 5, '20% is 40')), 'Football is 1 part: **40 children**.')], ('A pie chart shows 500 children. Tea is 20%. How many?', '100', '25'), use='a paper circle')], short='20% of 200 children'),
    Q('10% is worth 12, so the total is 120', '120', [
    W('1.2', 'Found 10% of 12', 'Did **12 ÷ 10 = 1.2**. But 12 is already the 10% part.', '12 is 1 part. The total is 10 parts.', [
        S('Show the part', FC((1, 10, '10% is 12')), '12 is one **part**. The total must be bigger.'),
        S('Fill all 10 parts', PB(10, 1, '12', '?'), '10 parts of 10% make 100%. Each one is 12.'),
        S('Multiply by 10', E('10 × 12 = **120**'), 'The total is **120**.')], ('A 10% part is worth 7. Find the total.', '70', '0.7'), use=STRIP)], short='10% is worth 12')]


# ---------------------------------------------------------------- part 2: primes, proportion, ratio, pie charts, coordinates, recipes, reflections, divisibility
D['g5-primes-to-100'] = [Q('Is 31 prime? Yes: 1 and 31', 'Yes', [
    W('No', 'Did not check the factors', 'Said no because 31 looks big. Did not try ÷ 2, ÷ 3 and ÷ 5.', 'Try ÷ 2, ÷ 3 and ÷ 5.', [
        S('Make equal rows', OB((30, 'c', 'b'), (1, 'c', 'y')), '3 equal rows of 10 and 1 left over. So 3 does not go into 31.'),
        S('Try 2, 3 and 5', TB(['÷ 2', '÷ 3', '÷ 5'], ['15 r 1', '10 r 1', '6 r 1'], h=1), 'There is always 1 left. 2, 3 and 5 are **not** factors.'),
        S('Name the factors', E('1 × 31 = 31', 'factors: **1** and **31**'), 'Only 1 × 31 makes 31. It has 2 factors. **Yes, 31 is prime.**')], ('Is 37 prime? Say how you know.', 'Yes', 'No'), use=CNT),
    W('No, it has a 3', 'Thinks 3 goes into 31', 'Saw the digit 3 in 31 and thought that 3 is a factor. But the 3 means 3 tens.', 'Divide by 3. Do not look at the digit 3.', [
        S('Say what the 3 is', B(31), 'The 3 in 31 is **3 tens**. It is not a factor.'),
        S('Count in 3s', NL(24, 33, 1, j=[(24, 27, '+ 3'), (27, 30, '+ 3'), (30, 33, '+ 3')]), '24, 27, 30, 33. We jump **over** 31.'),
        S('Name the factors', E('1 × 31 = 31', 'factors: **1** and **31**'), '÷ 2, ÷ 3 and ÷ 5 leave 1. Only 1 and 31 work. **Yes, prime.**')], ('Is 37 prime? Say how you know.', 'Yes', 'No, it has a 3'), use=BLOCKS),
    W('Yes, it is odd', 'Right answer, wrong reason', 'Thinks that every odd number is prime. But 9 is odd, and 9 = 3 × 3.', 'Prime means exactly 2 factors.', [
        S('Make 9', A(3, 3), '9 is odd. It makes 3 equal rows of 3. 9 is **not** prime.'),
        S('Try to make 31', OB((30, 'c', 'b'), (1, 'c', 'y')), '3 rows leave 1 over. 2 rows and 5 rows leave 1 too. Only 1 row of 31 works.'),
        S('Say the reason', E('1 × 31 = 31', 'factors: **1** and **31**'), '**Yes.** 31 is prime because it has exactly 2 factors: 1 and 31.')], ('Is 33 prime? Say how you know.', 'No, 3 × 11 = 33', 'Yes, it is odd'), show=0, use=CNT)])]

D['g5-proportion-problems'] = [Q('3 juices QR 2.40, so 5 juices QR 4.00', 'QR 4.00', [
    W('QR 4.40', 'Added 2', '5 is 2 more than 3, so added 2 to the price too. But 2 more juices do not cost QR 2.', 'Find the cost of 1 juice first.', [
        S('Show 3 juices', BM([(1, '?')] * 3, top='QR 2.40'), '3 juices share QR 2.40.'),
        S('Find 1 juice', BM([(1, '0.80')] * 3, top='QR 2.40'), '2.40 ÷ 3 = 0.80. **1 juice is QR 0.80.**'),
        S('Find 5 juices', PB(5, 0, '0.80', 'QR 4.00', at=()), '5 × 0.80 = 4. **5 juices cost QR 4.00.**')], ('2 pens cost QR 6. Find the cost of 5 pens.', 'QR 15', 'QR 9'), use=STRIP),
    W('QR 0.80', 'Stopped at 1 juice', 'Found 1 juice, **2.40 ÷ 3 = 0.80**, and stopped.', '1 juice first, then × 5.', [
        S('Find 1 juice', BM([(1, '0.80')] * 3, top='QR 2.40'), 'QR 0.80 is right for **1** juice.'),
        S('Read the question again', PB(5, 0, '0.80', '?', at=()), 'How many juices do we need? **5**'),
        S('Multiply by 5', E('5 × 0.80 = **4.00**'), '**5 juices cost QR 4.00.**')], ('2 pens cost QR 6. Find the cost of 5 pens.', 'QR 15', 'QR 3'), use=STRIP)], short='5 juices'),
    Q('5 pencils QR 3.50, so 15 pencils QR 10.50', 'QR 10.50', [
    W('QR 52.50', 'Used 3.50 for 1 pencil', 'Did **15 × 3.50 = 52.50**. But QR 3.50 is the price of 5 pencils, not of 1.', 'How many groups of 5 are in 15?', [
        S('Show 5 pencils', OB((5, 'pencil', 'y')), 'All 5 together cost QR 3.50.'),
        S('Make 15 pencils', OB((15, 'pencil', 'y'), per=5), '15 is **3** groups of 5.'),
        S('Multiply by 3', BM([(1, '3.50')] * 3, top='QR 10.50'), '3 × 3.50 = 10.50. **15 pencils cost QR 10.50.**')], ('4 cakes cost QR 5. Find the cost of 12 cakes.', 'QR 15', 'QR 60'), use='pencils')], short='15 pencils')]

BG5 = lambda c=1: BM([(1, '', 'b')] * 2 + [(1, '', 'g' if c else '')] * 3)
D['g5-ratio-and-fractions'] = [Q('blue : green = 2 : 3, so 2/5 is blue', '5; 2/5', [
    W('2/3', 'Used green as the whole', 'Wrote blue over green. The 3 is only the green part, not all the parts.', 'The bottom is all the parts: 2 + 3.', [
        S('Draw the parts', BG5(), '2 blue parts and 3 green parts.'),
        S('Count all the parts', BM([(1, str(i), 'b' if i < 3 else 'g') for i in range(1, 6)], top='5 parts'), '1, 2, 3, 4, 5. 2 + 3 = **5** parts. This is the bottom number.'),
        S('Shade the blue', FR((2, 5)), '2 of the 5 parts are blue: **2/5**.')], ('red : blue = 1 : 4. What fraction is red?', '1/5', '1/4'), use='cubes in 2 colors'),
    W('3/5', 'Gave the green part', 'Found 5 parts, but wrote the fraction that is green.', 'Which color does the question ask for?', [
        S('Read the question', E('the fraction', 'that is **blue**'), 'Which color? Blue.'),
        S('Match the words and numbers', TB(['blue', 'green'], ['2', '3'], h=1, z=30, hi=[(1, 0)]), 'Blue comes first, so blue is **2**.'),
        S('Shade the blue', FR((2, 5)), '5 parts, 2 are blue. **2/5** is blue.')], ('red : blue = 1 : 4. What fraction is red?', '1/5', '4/5'), use='cubes in 2 colors'),
    W('2/6', 'Multiplied 2 and 3', 'Did **2 × 3 = 6** for the number of parts. We add the parts.', 'Put the parts together: 2 + 3 = 5.', [
        S('Make the ratio', OB((2, 'cube', 'b', 'blue'), (3, 'cube', 'g', 'green')), '2 blue cubes and 3 green cubes.'),
        S('Join and count', BM([(1, str(i), 'b' if i < 3 else 'g') for i in range(1, 6)]), 'Put them in one line. 2 + 3 = **5** parts.'),
        S('Write the fraction', FR((2, 5, '2/5')), '2 of the 5 parts are blue: **2/5**.')], ('red : blue = 3 : 4. What fraction is red?', '3/7', '3/12'), use='cubes in 2 colors')])]

COW = lambda w, **k: BM([(1, w, 'b')] * 2, [(1, w, 'y')] * 5, l=['cows', 'sheep'], **k)
D['g5-ratio-problems'] = [Q('1 apple for 4 oranges, 10 apples: 40', '40', [
    W('13', 'Added 9 to both', 'From 1 apple to 10 apples added 9, so added 9 to the oranges: **4 + 9 = 13**.', 'Each apple brings 4 oranges: × 10.', [
        S('Show 1 apple', OB((1, 'apple', 'r'), (4, 'c', 'o')), 'For 1 apple there are 4 oranges.'),
        S('Add 1 more apple', OB((2, 'apple', 'r'), (8, 'c', 'o'), gap=4), '1 more apple brings **4** more oranges, not 1.'),
        S('Go to 10 apples', TB(['apples', 'oranges'], ['1', '4'], ['2', '8'], ['10', '40'], h=1, hi=[(3, None)]), '1 × 10 = 10 and 4 × 10 = 40. **40 oranges**')], ('5 cups. For every 1 cup there are 3 plates. How many plates?', '15', '7'), use=CNT)], short='10 apples'),
    Q('Cows : sheep = 2 : 5, 35 animals: 10 cows', '10', [
    W('14', 'Shared by 5, not by 7', 'Did 35 ÷ 5 = 7, then **2 × 7 = 14**. The 5 is only the sheep. There are 7 parts in all.', 'All the parts: 2 + 5 = 7.', [
        S('Draw the parts', COW(''), 'Cows have 2 parts. Sheep have 5 parts.'),
        S('Count all the parts', BM([(1, '5', 'b')] * 2 + [(1, '5', 'y')] * 5, top='35'), '2 + 5 = **7** parts. 35 ÷ 7 = 5 in each part.'),
        S('Find the cows', COW('5'), 'Cows are 2 parts: 2 × 5 = **10 cows**.')], ('Cats : dogs = 1 : 3. 12 animals. Find the cats.', '3', '4'), use=STRIP),
    W('25', 'Found the sheep', 'Found **5 × 5 = 25**. That is the sheep. The question asks for the cows.', 'Cows come first, so cows have 2 parts.', [
        S('Match the words and numbers', TB(['cows', 'sheep'], ['2', '5'], h=1, z=30, hi=[(1, 0)]), 'Cows is the first word. Cows have **2** parts.'),
        S('Point to the cows', COW('5'), 'Each part is 5 animals. Which row is the cows?'),
        S('Find the cows', E('2 × 5 = **10**'), '**10 cows.** Check: 10 cows + 25 sheep = 35 animals.')], ('Cats : dogs = 1 : 3. 12 animals. Find the cats.', '3', '9'), use=STRIP)], short='35 animals')]

D['g5-read-and-interpret-pie-charts'] = [Q('1 TV is 3/5 of 100 = 60', '60', [
    W('20', 'Counted only 1 part', 'Did **100 ÷ 5 = 20** and stopped. That is only 1 of the blue parts.', 'Blue has 3 parts: 3 × 20.', [
        S('Look at the pie chart', XT(0), 'Blue is 1 TV. How many blue parts? **3**'),
        S('Find 1 part', PB(5, 3, '20', '100', at=()), '5 equal parts share 100. Each part is 20 children.'),
        S('Take the 3 blue parts', E('3 × 20 = **60**'), '3/5 of 100 is **60 children**.')], ('80 children. 3 of 4 equal parts chose cats. How many children?', '60', '20'), use='a paper circle'),
    W('3', 'Counted parts, not children', 'Counted the 3 blue parts. Each part stands for many children.', 'Find how many children 1 part is.', [
        S('Count the blue parts', FC((3, 5, '3/5')), '3 blue **parts**. But the circle is 100 children.'),
        S('Put children in each part', PB(5, 3, '20', '100', at=()), '100 ÷ 5 = 20. Each part is **20 children**.'),
        S('Add the blue parts', E('20 + 20 + 20 = **60**'), '**60 children** have 1 TV.')], ('80 children. 3 of 4 equal parts chose cats. How many children?', '60', '3'), use='a paper circle'),
    W('33', 'Divided by 3 colors', 'Saw 3 colors in the key and did 100 ÷ 3, about 33. But the colors are not equal in size.', 'Count the equal parts: 5, not 3.', [
        S('Look at the colors', XT(0), 'Is each color the same size? No. Blue is bigger.'),
        S('Count the equal parts', FC((3, 5, '3/5')), 'Count the parts, not the colors: **5** equal parts, 3 are blue.'),
        S('Find 3 parts', PB(5, 3, '20', '100', at=()), '3 × 20 = **60 children**')], ('60 children. 4 equal parts: 2 red, 1 blue, 1 green. How many red?', '30', '20'), use='a paper circle')])]

T = (-3, -4, 'T', 'r')
D['g5-read-and-plot-points-in-four-quadrants'] = [Q('T is (−3, −4)', '(−3, −4)', [
    W('(−4, −3)', 'Read down first', 'Read down 4 first, then left 3. The first number is for left or right.', 'Across first, then up or down.', [
        S('Start at (0, 0)', CO(5, neg=1, pt=[T]), 'Put your finger where the 2 dark lines cross.'),
        S('Go across first', CO(5, neg=1, pt=[T], ar=[(0, 0, -3, 0)]), 'Left 3. The first number is **−3**.'),
        S('Then go down', CO(5, neg=1, pt=[T], ar=[(0, 0, -3, 0), (-3, 0, -3, -4)]), 'Down 4. The second number is −4. T is **(−3, −4)**.')], ('Start at (0, 0). Go 2 left and 5 down. Write the point.', '(−2, −5)', '(−5, −2)'), use=CGRID),
    W('(3, 4)', 'Forgot the minus signs', 'Counted 3 and 4 correctly, but did not show left and down with minus signs.', 'Left is minus. Down is minus.', [
        S('Find (3, 4)', CO(5, neg=1, pt=[(3, 4, '(3, 4)', 'b'), T]), '(3, 4) is right and up. T is not there.'),
        S('Read the numbers on the lines', CO(5, neg=1, pt=[T], ar=[(0, 0, -3, 0), (-3, 0, -3, -4)]), 'Left of 0 the numbers have a minus. Below 0 too.'),
        S('Write both signs', TB(['left 3', 'down 4'], ['−3', '−4'], h=1, z=30), 'T is **(−3, −4)**.')], ('Start at (0, 0). Go 2 left and 5 down. Write the point.', '(−2, −5)', '(2, 5)'), use=CGRID)], short='Point T'),
    Q('(2, −6) is in the 4th quadrant', 'd) 4th', [
    W('2nd', 'Changed x and y, or the turn', 'Went 6 left and 2 up, or counted the quadrants the wrong way. Both give 2nd.', 'Right 2, down 6. Count from top right to top left.', [
        S('Name the quadrants', quad(), '1st is top right. Then top left, bottom left, bottom right.'),
        S('Walk to the point', CO(6, neg=1, pt=[(2, -6, '', 'r')], ar=[(0, 0, 2, 0), (2, 0, 2, -6)]), '2 is right. −6 is **down**.'),
        S('Name the place', quad(4, ar=(30, -60)), 'Right and down is the **4th** quadrant, d.')], ('Which quadrant is (3, −5) in?', '4th', '2nd'), use=CGRID)], short='Quadrant of (2, −6)')]

OAT = lambda a='100', b='180', **k: TB(['', 'butter', 'oats'], ['10 bars', '200 g', '360 g'], ['5 bars', a, b], h=1, z=22, **k)
D['g5-recipes'] = [Q('5 oat bars: 100 g butter and 180 g oats', '100 g; 180 g', [
    W('100 g and 360 g', 'Halved only the butter', 'Halved the butter, **200 ÷ 2 = 100**, but left the oats at 360 g.', 'Halve every ingredient.', [
        S('Compare the bars', OB((5, 'sq', 'o'), (5, 'sq', 'w')), '10 bars. We make only 5. That is **half**.'),
        S('Halve both', OAT('÷ 2', '÷ 2', hi=[(2, 1), (2, 2)]), 'Half the bars need half the butter **and** half the oats.'),
        S('Work out both', OAT('100 g', '180 g', hi=[(2, 1), (2, 2)]), '200 ÷ 2 = 100 and 360 ÷ 2 = 180. **100 g and 180 g**')], ('6 drinks use 60 g sugar and 90 g lemon. How much for 3 drinks?', '30 g and 45 g', '30 g and 90 g'), use=STRIP),
    W('195 g and 355 g', 'Took away 5', 'From 10 bars to 5 bars is 5 less, so took 5 from the butter and the oats too.', 'Half the bars: divide by 2.', [
        S('Compare the bars', OB((5, 'sq', 'o'), (5, 'sq', 'w')), '5 is half of 10. So we need **half** of everything.'),
        S('Halve the butter', BM([(1, '100', 'y'), (1, '100')], top='200 g'), 'Half of 200 is **100**. Taking away 5 g is too small a change.'),
        S('Halve the oats', BM([(1, '180', 'y'), (1, '180')], top='360 g'), 'Half of 360 is **180**. We need **100 g and 180 g**.')], ('6 drinks use 60 g sugar and 90 g lemon. How much for 3 drinks?', '30 g and 45 g', '57 g and 87 g'), use=STRIP),
    W('20 g and 36 g', 'Stopped at 1 bar', 'Divided by 10: 200 ÷ 10 = 20 and 360 ÷ 10 = 36. That is enough for 1 oat bar.', '1 bar first, then × 5.', [
        S('Find 1 bar', TB(['', 'butter', 'oats'], ['1 bar', '20 g', '36 g'], h=1, z=22), '20 g and 36 g make only **1** bar.'),
        S('Make 5 bars', BM([(1, '20')] * 5, [(1, '36')] * 5), 'We need 5 bars. So 5 times the butter and 5 times the oats.'),
        S('Multiply by 5', E('5 × 20 = **100**', '5 × 36 = **180**'), 'We need **100 g and 180 g**.')], ('6 drinks use 60 g sugar and 90 g lemon. How much for 3 drinks?', '30 g and 45 g', '10 g and 15 g'), use=STRIP)])]

TRI, TRO, XM = [(1, 1), (3, 1), (1, 4)], [(1, -1), (3, -1), (1, -4)], (-4, 0, 4, 0)
D['g5-reflections'] = [Q('In the x-axis: (1, −1) (3, −1) (1, −4)', '(1, −1) (3, −1) (1, −4)', [
    W('(−1, 1)', 'Used the wrong mirror', 'Changed x, not y: (−1, 1) (−3, 1) (−1, 4). That is a reflection in the **y-axis**.', 'The x-axis goes across. Flip down over it.', [
        S('Trace the mirror line', CO(4, neg=1, pg=[(TRI, 'n')], mir=XM), 'The x-axis goes **across**. This is our mirror.'),
        S('Flip one corner', CO(4, neg=1, pg=[(TRI, 'n')], mir=XM, ar=[(1, 4, 1, -4)]), '4 above the mirror goes to **4 below**. x stays 1.'),
        S('Flip all the corners', CO(4, neg=1, pg=[(TRI, 'n'), (TRO, 'b')], mir=XM), 'Only y changes sign: **(1, −1) (3, −1) (1, −4)**.')], ('Reflect the point (2, 3) in the x-axis.', '(2, −3)', '(−2, 3)'), show=2, use='a mirror and a grid'),
    W('(−1, −1)', 'Changed both numbers', 'Put a minus on x and on y: (−1, −1) (−3, −1) (−1, −4). That flips it 2 times.', 'One mirror line: only y changes.', [
        S('Trace the mirror line', CO(4, neg=1, pg=[(TRI, 'n')], mir=XM), 'We have only **one** mirror, the x-axis.'),
        S('Flip one corner', CO(4, neg=1, pg=[(TRI, 'n')], mir=XM, ar=[(3, 1, 3, -1)]), '(3, 1) goes straight down. It does not go left. x stays **3**.'),
        S('Flip all the corners', CO(4, neg=1, pg=[(TRI, 'n'), (TRO, 'b')], mir=XM), '**(1, −1) (3, −1) (1, −4)**')], ('Reflect the point (2, 3) in the x-axis.', '(2, −3)', '(−2, −3)'), show=2, use='a mirror and a grid'),
    W('Moved it down', 'Slid it, did not flip it', 'Moved the triangle 5 down: (1, −4) (3, −4) (1, −1). It must turn upside down.', 'Fold on the mirror line. It flips over.', [
        S('Trace the mirror line', CO(4, neg=1, pg=[(TRI, 'n')], mir=XM), 'The flat side is close to the mirror. The point is far.'),
        S('Fold on the mirror', CO(4, neg=1, pg=[(TRI, 'n')], mir=XM, ar=[(1, 4, 1, -4), (3, 1, 3, -1)]), 'Close stays close: 1 above to 1 below. Far stays far: 4 to 4.'),
        S('Draw the flipped triangle', CO(4, neg=1, pg=[(TRI, 'n'), (TRO, 'b')], mir=XM), 'It is upside down: **(1, −1) (3, −1) (1, −4)**.')], ('Reflect triangle (1, 1) (4, 1) (1, 2) in the x-axis.', '(1, −1) (4, −1) (1, −2)', '(1, −2) (4, −2) (1, −1)'), show=2, use='a grid to fold')])]

D['g5-rules-of-divisibility'] = [Q('702 is divisible by 3, 6 and 9', 'Yes to all', [
    W('÷ 6? No', 'Forgot the rule for 6', 'Knows that 702 is even and divisible by 3, but did not use both together.', 'Even **and** ÷ 3 means ÷ 6.', [
        S('Is it even?', V(['7', '0', '2'], hi=2), 'The last digit is 2. 702 is **even**, so ÷ 2 works.'),
        S('Does ÷ 3 work?', E('7 + 0 + 2 = **9**'), '9 is divisible by 3, so 702 is too.'),
        S('Put both together', TB(['÷ 2', '÷ 3', '÷ 6'], ['Yes', 'Yes', 'Yes'], h=1, hi=[(1, 2)]), 'Yes and yes, so ÷ 6 is **Yes**. 702 ÷ 6 = 117.')], ('Is 504 divisible by 6?', 'Yes', 'No')),
    W('÷ 3? No', 'Looked at the last digit', 'Saw that 702 ends in 2 and 2 is not divisible by 3. The last digit does not tell us about 3.', 'For 3, add all the digits.', [
        S('Look at 12', G(3, 3, 3, 3), '12 ends in 2 too, but 12 is 4 groups of 3. The last digit does not help.'),
        S('Add all the digits', E('7 + 0 + 2 = **9**'), 'For ÷ 3 we add **all** the digits.'),
        S('Check the sum', G(3, 3, 3), '9 is 3 groups of 3. So 702 is divisible by 3: **Yes**.')], ('Is 411 divisible by 3?', 'Yes', 'No'), use=CNT)], short='702: ÷ 3, ÷ 6, ÷ 9'),
    Q('Ends in 4, so ÷ 4 works: False', 'False', [
    W('True', 'Looked only at the 4', 'Thought of 4, 24 and 44. They work, but 14 and 34 do not.', 'Try 14. One example is enough.', [
        S('Try 24', G(4, 4, 4, 4, 4, 4), '24 is 6 groups of 4. It works. Do they all work?'),
        S('Try 14', G(4, 4, 4, 2), '14 is 3 groups of 4 and **2 left over**. It does not work.'),
        S('Say the answer', E('14 ÷ 4 = 3 r 2'), '14 ends in 4 but is not divisible by 4. The answer is **False**.')], ('True or false: every number ending in 6 is divisible by 6.', 'False', 'True'), use=CNT)], short='Numbers ending in 4')]


# ---------------------------------------------------------------- part 3: scale, area, similar shapes, equations, problems, coordinates
AB = SQ('bb..yy', 'bb..yy', '....yy', '....yy')
D['g5-scale-drawing'] = [Q('8 cm at 2 cm a square = 4 squares', '4', [
    W('16', 'Multiplied', 'Did **8 × 2 = 16**. But each square already stands for 2 cm, so we need fewer squares.', 'How many 2 cm are in 8 cm? Divide.', [
        S('Show 1 square', SQ('b'), 'This 1 square stands for **2 cm**.'),
        S('Count to 8 cm', NL(0, 8, 2, j=[(0, 2, '1'), (2, 4, '2'), (4, 6, '3'), (6, 8, '4')]), '2, 4, 6, 8. That is **4** squares.'),
        S('Draw the square', SQ('bbbb', 'bbbb', 'bbbb', 'bbbb'), '8 ÷ 2 = 4. Each side is **4 squares**.')], ('1 square is 5 cm. A side is 20 cm. How many squares?', '4', '100'), use='squared paper'),
    W('8', 'Used 1 cm for 1 square', 'Drew 8 squares for 8 cm. Did not read that each square is 2 cm.', 'Read the scale: 1 square is 2 cm.', [
        S('Read the scale', TB(['squares', 'cm'], ['1', '2'], h=1, z=28), '1 square is not 1 cm. It is **2 cm**.'),
        S('Fill the table', TB(['squares', 'cm'], ['1', '2'], ['2', '4'], ['3', '6'], ['4', '8'], h=1, hi=[(4, None)]), 'Stop at 8 cm. How many squares? **4**'),
        S('Draw the square', SQ('bbbb', 'bbbb', 'bbbb', 'bbbb'), 'Each side is **4 squares**.')], ('1 square is 5 cm. A side is 20 cm. How many squares?', '4', '20'), use='squared paper')], short='How many squares?'),
    Q('Is B a scale drawing of A? No', 'No', [
    W('Yes', 'Looked at one side only', 'Saw that B is 2 times as tall. But the width did not change, so the shape is not the same.', 'Every side must change in the same way.', [
        S('Measure A and B', AB, 'A (blue) is 2 wide and 2 tall. B (yellow) is 2 wide and 4 tall.'),
        S('Compare the sides', TB(['', 'A', 'B', ''], ['wide', '2', '2', '× 1'], ['tall', '2', '4', '× 2'], h=1, z=22, hi=[(1, 3), (2, 3)]), 'The height is × 2. The width is **not** × 2.'),
        S('Show a real scale drawing', SQ('bb..yyyy', 'bb..yyyy', '....yyyy', '....yyyy'), 'This one is right: both sides × 2. B is not like this, so **No**.')], ('A is 3 by 2. B is 6 by 2. Is B a scale drawing of A?', 'No', 'Yes'), use='squared paper')], short='Is B a scale drawing?')]

D['g5-shapes-same-area'] = [Q('7 cm by 3 cm = 21 cm²', '21 cm²', [
    W('10', 'Added the sides', 'Added: **7 + 3 = 10**. Area is all the squares inside.', '3 rows of 7 squares: multiply.', [
        S('Draw 1 row', A(1, 7, sq=1, num=1), '7 cm long. 7 squares fit in 1 row.'),
        S('Fill the rectangle', A(3, 7, sq=1, lb=1), '3 cm tall, so **3** rows of 7 squares.'),
        S('Count all the squares', A(3, 7, sq=1, num=1), '7, 14, 21. 3 × 7 = 21. The area is **21 cm²**.')], ('A rectangle is 6 cm by 4 cm. Find its area.', '24 cm²', '10 cm²'), use='square tiles')], short='Area of 7 cm by 3 cm'),
    Q('Area 12 cm²: 1 by 12, 2 by 6, 3 by 4', '2 of: 2 by 6, 3 by 4', [
    W('Drew 2 by 4', 'Made 12 around the edge', 'The distance around it is 12 cm: 2 + 4 + 2 + 4. The area is only 8 cm².', 'Area is the squares inside.', [
        S('Count inside 2 by 4', A(2, 4, sq=1, num=1), 'Count the squares **inside**. Only 8.'),
        S('Find 2 numbers for 12', E('? × ? = 12', '2 × 6 = **12**'), 'Rows × squares in a row must make 12.'),
        S('Draw and count', MM((A(2, 6, sq=1, num=1), '2 by 6'), (A(3, 4, sq=1, num=1), '3 by 4'), v=1), '**2 by 6** and **3 by 4** both have 12 squares inside.')], ('Draw a rectangle with an area of 10 cm².', '2 by 5 or 1 by 10', '2 by 3'), use='12 square tiles'),
    W('Drew 3 by 4 twice', 'Turned the same rectangle', 'Drew 3 by 4 and 4 by 3. Both are 12 cm², but it is the same rectangle, turned.', 'Different means different side lengths.', [
        S('Compare 3 by 4 and 4 by 3', MM((A(3, 4, sq=1), ''), (A(4, 3, sq=1), '')), 'Turn one of them. They match. It is 1 rectangle, not 2.'),
        S('List the pairs for 12', E('1 × 12', '**2 × 6**', '3 × 4'), 'Which pairs make 12? There are 3 different pairs.'),
        S('Draw 2 different pairs', MM((A(2, 6, sq=1), '2 by 6'), (A(3, 4, sq=1), '3 by 4'), v=1), '**2 by 6** and **3 by 4**: same area, different sides.')], ('Draw 2 different rectangles with an area of 18 cm².', '2 by 9 and 3 by 6', '3 by 6 and 6 by 3'), use='12 square tiles')], short='Draw an area of 12 cm²')]

TT = sizes(8.5, ('t', 8, 6, 'b', '8', '6', '10'), ('t', 16, 12, 'y', '16', '12', '20'))
D['g5-similar-shapes'] = [Q('6, 8, 10 and 12, 16, 20: similar, × 2', 'Yes; 2', [
    W('No', 'Guessed from the size', 'Thinks that similar shapes must be the same size. Did not compare the sides.', 'Similar: every side × the same number.', [
        S('Look at both triangles', TT, 'Same shape. One is bigger. That is allowed.'),
        S('Match the sides', TB(['A', '6', '8', '10'], ['B', '12', '16', '20'], ['', '× 2', '× 2', '× 2'], hi=[(2, None)]), '6 to 12, 8 to 16, 10 to 20. What do we multiply by?'),
        S('Say the answer', E('6 × 2 = 12', '8 × 2 = 16', '10 × 2 = 20'), 'It is × 2 every time. **Yes**, they are similar.')], ('Sides 3, 4, 5 cm and 9, 12, 15 cm. Similar?', 'Yes, × 3', 'No')),
    W('Yes, × 6', 'Found how much more', 'Did **12 − 6 = 6** and wrote × 6. But 6 is how much **more**, not how many times.', '6 times what is 12? × 2.', [
        S('Compare 6 and 12', LB(('A', 6, 'b', '6'), ('B', 12, 'y', '12')), 'How many times does 6 fit in 12? **2** times.'),
        S('Check × 2 on each side', TB(['A', '6', '8', '10'], ['B', '12', '16', '20'], ['', '× 2', '× 2', '× 2'], hi=[(2, None)]), '6 × 2 = 12. 8 × 2 = 16. 10 × 2 = 20.'),
        S('Look at the triangles', TT, '**Yes.** Every side is **× 2**.')], ('Sides 3, 4, 5 cm and 9, 12, 15 cm. Similar?', 'Yes, × 3', 'Yes, × 6'), use=STRIP)], short='2 triangles'),
    Q('4 by 6 and 12 by 18 are similar', '18 cm', [
    W('14', 'Added 8 to both sides', '4 to 12 is 8 more, so added 8 to the length: **6 + 8 = 14**. Similar shapes multiply.', 'Find × what, then use it on both sides.', [
        S('Match the sides', sizes(8, ('r', 6, 4, 'b', '6', '4', ''), ('r', 18, 12, 'y', '?', '12', '')), 'The widths match: 4 and 12. The lengths match: 6 and ?.'),
        S('Find the scale factor', LB(('small', 4, 'b', '4'), ('big', 12, 'y', '12')), '4 × what is 12? **× 3**'),
        S('Use it on the length', TB(['', 'wide', 'long'], ['small', '4', '6'], ['big', '12', '18'], h=1, hi=[(2, 2)]), '6 × 3 = 18. The length is **18 cm**.')], ('Similar: 2 cm by 5 cm, and 6 cm by ? cm.', '15', '9'), use=STRIP)], short='2 rectangles')]

D['g5-solve-1-step-equations'] = [Q('y + 5 = 11, so y = 6', '6', [
    W('16', 'Added 5', 'Did **11 + 5 = 16**. To undo + 5 we take away 5.', 'Undo + 5 with − 5.', [
        S('Show the balance', BS('y + 5', '11'), 'Both sides are equal. What number and 5 make 11?'),
        S('Take 5 from both sides', BM([(6, 'y', 'b'), (5, '5', 'y')], top='11'), '11 is y and 5. Take away the 5: 11 − 5.'),
        S('Read y, then check', BS('y', '6'), '**y = 6.** Check: 6 + 5 = 11.')], ('Solve y + 3 = 10.', '7', '13'), use='counters and a balance')], short='y + 5 = 11'),
    Q('3x = 21, so x = 7', '7', [
    W('18', 'Took away 3', 'Did **21 − 3 = 18**. But 3x means 3 × x, not 3 + x.', '3x means 3 × x. Undo it with ÷ 3.', [
        S('Say what 3x means', BM([(1, 'x')] * 3, top='21'), '3x is x and x and x. 3 of them make 21.'),
        S('Share 21 into 3', BM([(1, '7')] * 3, top='21'), '21 ÷ 3 = **7**. Each x is 7.'),
        S('Check', E('3 × 7 = 21', '**x = 7**'), 'Put 7 in for x. 3 × 7 = 21. **x = 7**')], ('Solve 4x = 20.', '5', '16'), use=CNT),
    W('63', 'Multiplied', 'Did **21 × 3 = 63**. The 21 is already 3 times x.', 'Undo × 3 with ÷ 3.', [
        S('Compare x and 3x', BM([(1, 'x', 'b'), (2, '', 'x')], [(1, 'x')] * 3), 'x is **less** than 3x. So x is less than 21.'),
        S('Go back', TB(['x', '× 3', '21'], ['21', '÷ 3', 'x'], hi=[(1, 1)], z=30), '× 3 takes x to 21. **÷ 3** takes 21 back to x.'),
        S('Divide', BM([(1, '7')] * 3, top='21'), '21 ÷ 3 = 7. **x = 7**')], ('Solve 4x = 20.', '5', '80'), use=CNT)], short='3x = 21')]

BB = lambda w, e='4', **k: BM([(5, w, 'b')] * 3 + [(4, e, 'y')], top='19', **k)
D['g5-solve-2-step-equations'] = [Q('3b + 4 = 19: 3b = 15, b = 5', '15; 5', [
    W('3b = 23', 'Added 4', 'Did **19 + 4 = 23**. To undo + 4 we take away 4.', 'Undo + 4 with − 4.', [
        S('Draw the equation', BB('b'), '3 b and 4 more make 19.'),
        S('Take away the 4', BM([(5, 'b', 'b')] * 3, top='15'), 'Cover the 4. 19 − 4 = 15. So **3b = 15**.'),
        S('Share into 3', BM([(5, '5', 'b')] * 3, top='15'), '15 ÷ 3 = 5. **b = 5.** Check: 3 × 5 + 4 = 19.')], ('Solve 2b + 3 = 11.', 'b = 4', 'b = 7'), use=STRIP),
    W('b = 15', 'Stopped after 1 step', 'Did 19 − 4 = 15 and wrote it for b. But 15 is **3** b.', '3b = 15 is not the end. Divide by 3.', [
        S('Look at 3b = 15', BM([(5, 'b', 'b')] * 3, top='15'), 'How many b are in this bar? **3**'),
        S('Share 15 into 3', BM([(5, '5', 'b')] * 3, top='15'), '15 ÷ 3 = 5. Each b is **5**.'),
        S('Check', BB('5'), '5 + 5 + 5 + 4 = 19. **b = 5**')], ('Solve 2b + 3 = 11.', 'b = 4', 'b = 8'), use=STRIP),
    W('b = 12', 'Took away 3 at the end', 'Found 3b = 15, then did **15 − 3 = 12**. But 3b means 3 × b.', '3b means 3 × b. Undo it with ÷ 3.', [
        S('Say what 3b means', BM([(5, 'b', 'b')] * 3, top='15'), '3b is b + b + b. It is not 3 + b.'),
        S('Share 15 into 3', BM([(5, '5', 'b')] * 3, top='15'), 'The parts are equal. 15 ÷ 3 = **5**.'),
        S('Check', E('3 × 5 + 4', '= 15 + 4', '= **19**'), 'It makes 19. **b = 5** is right.')], ('Solve 2b + 3 = 11.', 'b = 4', 'b = 6'), use=STRIP)])]

D['g5-solve-multi-step-problems'] = [Q('16 bags of 12, 9 eaten: 183 candies', '183', [
    W('84', 'Took away 9 bags', 'Did 16 − 9 = 7, then **7 × 12 = 84**. They ate 9 candies, not 9 bags.', 'Find all the candies first.', [
        S('Underline the words', E('eat 9 **candies**', 'not 9 bags'), '9 what? 9 candies. That is less than 1 bag.'),
        S('Find all the candies', GM([10, 6], [12], [[120, 72]]), '16 bags of 12: 120 + 72 = **192** candies.'),
        S('Take away 9 candies', BM([(10, '183'), (1.6, '9', 'r')], top='192'), '192 − 9 = 183. **183 candies** are left.')], ('8 boxes of 10 pens. 3 pens are lost. How many left?', '77', '50')),
    W('192', 'Stopped after 1 step', 'Did **12 × 16 = 192** and stopped. They ate 9 of these.', 'Read again: they eat 9.', [
        S('Say what 192 is', GM([10, 6], [12], [[120, 72]]), '192 is all the candies **before** they eat.'),
        S('Read the next sentence', E('They **eat 9** candies.'), 'Are there more or fewer candies now? Fewer.'),
        S('Take away 9', BM([(10, '183'), (1.6, '9', 'r')], top='192'), '192 − 9 = 183. **183 candies** are left.')], ('8 boxes of 10 pens. 3 pens are lost. How many left?', '77', '80'), show=2)], short='Candies left'),
    Q('561 − 45 = 516, 516 ÷ 24: 21 full boxes', '21', [
    W('22', 'Counted the box not full', '516 ÷ 24 = 21 r 12. Added a box for the 12 left. That box is not full.', 'Full boxes only: leave out the 12.', [
        S('Divide', LD(24, 516, ' 21', ['−48', ' 36', '−24', ' 12'], rem='R 12'), '21 boxes, and 12 books are left.'),
        S('Look at the last box', JG((24, 24, 'full'), (12, 24, '12 of 24')), 'A full box has 24 books. This one has only 12. It is **not** full.'),
        S('Answer the question', E('**21** full boxes', '12 books left'), 'The question says FULL. **21 full boxes.**')], ('50 eggs go in boxes of 8. How many FULL boxes?', '6', '7')),
    W('23', 'Forgot the 45 books', 'Did 561 ÷ 24 = 23 r 9. The 45 books were given out, so they do not go in boxes.', 'Take away the 45 first.', [
        S('Take away the 45', BM([(9, '516'), (1.6, '45', 'r')], top='561'), '45 books are gone. 561 − 45 = **516** go in boxes.'),
        S('Divide 516', LD(24, 516, ' 21', ['−48', ' 36', '−24', ' 12'], rem='R 12'), 'Now divide **516**, not 561.'),
        S('Answer the question', E('516 ÷ 24 = 21 r 12', '**21** full boxes'), '**21 full boxes** and 12 books left.')], ('70 books, 20 given out. Boxes of 8. FULL boxes?', '6', '8'), show=0)], short='Full boxes')]

XL = [([(-3, -5), (-3, 5)], 'b'), ([(-5, 2), (5, 2)], 'r')]
RECT = [([(-4, 6), (5, 6), (5, -3), (-4, -3)], 'l')]
D['g5-solve-problems-with-coordinates'] = [Q('K is (−3, 2)', '(−3, 2)', [
    W('(2, −3)', 'Changed x and y', 'Read up 2 first, then left 3. The first number is for left or right.', 'Across first, then up or down.', [
        S('Find K', CO(5, neg=1, pg=XL, pt=[(-3, 2, 'K', 'r')]), 'K is where the 2 lines cross.'),
        S('Go across first', CO(5, neg=1, pg=XL, pt=[(-3, 2, 'K', 'r')], ar=[(0, 0, -3, 0)]), 'Start at 0. Left 3. The first number is **−3**.'),
        S('Then go up', CO(5, neg=1, pg=XL, pt=[(-3, 2, 'K', 'r')], ar=[(0, 0, -3, 0), (-3, 0, -3, 2)]), 'Up 2. K is **(−3, 2)**.')], ('Start at (0, 0). Go 4 left and 1 up. Write the point.', '(−4, 1)', '(1, −4)'), use=CGRID),
    W('(3, 2)', 'Forgot the minus sign', 'Counted 3 across, but did not write the minus sign for left.', 'Left of 0 is minus.', [
        S('Compare (3, 2) and K', CO(5, neg=1, pt=[(3, 2, '(3, 2)', 'b'), (-3, 2, 'K', 'r')]), '(3, 2) is on the right. K is on the **left**.'),
        S('Read the number under K', NL(-5, 5, 1, m=[(-3, 'K', 'r')]), 'Left of 0 the numbers have a minus. K is at **−3**.'),
        S('Write the point', CO(5, neg=1, pg=XL, pt=[(-3, 2, 'K', 'r')], ar=[(0, 0, -3, 0), (-3, 0, -3, 2)]), 'Left 3, up 2. K is **(−3, 2)**.')], ('Start at (0, 0). Go 4 left and 1 up. Write the point.', '(−4, 1)', '(4, 1)'), use=CGRID)], short='Point K'),
    Q('Corner D is (−4, −3)', '(−4, −3)', [
    W('(−5, −3)', 'Changed the sign of C', 'Took C (5, −3) and changed 5 to −5. But D is under A, and A is at x = −4.', 'D is under A and level with C.', [
        S('Draw A, B and C', CO(6, 7, neg=1, pt=[(-4, 6, 'A', 'b'), (5, 6, 'B', 'b'), (5, -3, 'C', 'b')]), '3 corners. Where is the last one?'),
        S('Go down from A', CO(6, 7, neg=1, pt=[(-4, 6, 'A', 'b'), (5, 6, 'B', 'b'), (5, -3, 'C', 'b')], ar=[(-4, 6, -4, -3)]), 'D is straight under A. Its x is the same: **−4**.'),
        S('Go across from C', CO(6, 7, neg=1, pg=RECT, pt=[(-4, 6, 'A', 'b'), (5, 6, 'B', 'b'), (5, -3, 'C', 'b'), (-4, -3, 'D', 'r')]), 'D is level with C. Its y is the same: −3. D is **(−4, −3)**.')], ('Rectangle: A (−2, 5), B (3, 5), C (3, −1). Find D.', '(−2, −1)', '(−3, −1)'), use=CGRID)], short='Corner D')]

D['g5-solve-problems-with-two-unknowns'] = [Q('a + b = 13, a is 5 more: a = 9, b = 4', 'b = 4; a = 9', [
    W('6.5 and 6.5', 'Halved 13', 'Did **13 ÷ 2 = 6.5**. That makes a and b equal, but a is 5 more than b.', 'Take away the extra 5, then halve.', [
        S('Draw a and b', XT(0), 'a is longer. The extra part is **5**.'),
        S('Take away the extra 5', BM([(4, 'b', 'b'), (4, 'b', 'b')], top='8'), '13 − 5 = 8. Now the 2 parts are equal.'),
        S('Halve, then add 5', BM([(4, '4', 'b'), (5, '5', 'y')], [(4, '4', 'b')], l=['a', 'b']), '8 ÷ 2 = 4, so **b = 4**. 4 + 5 = 9, so **a = 9**.')], ('a + b = 11. a is 3 more than b. Find a and b.', 'a = 7, b = 4', '5.5 and 5.5'), use=STRIP),
    W('a = 5, b = 8', 'Used 5 for a', 'Wrote a = 5, then 13 − 5 = 8 for b. But 5 is how much **more** a is.', '5 is only the extra part of a.', [
        S('Point to the 5', XT(0), 'The 5 is not all of a. It is the **extra** part.'),
        S('Take away the extra 5', BM([(4, 'b', 'b'), (4, 'b', 'b')], top='8'), '13 − 5 = 8. This 8 is **2** b, not 1.'),
        S('Halve, then add 5', BM([(4, '4', 'b'), (5, '5', 'y')], [(4, '4', 'b')], l=['a', 'b']), '**b = 4** and **a = 9**. Check: 9 + 4 = 13.')], ('a + b = 11. a is 3 more than b. Find a and b.', 'a = 7, b = 4', 'a = 3, b = 8'), use=STRIP),
    W('a = 11.5, b = 6.5', 'Halved 13, then added 5', 'Did 13 ÷ 2 = 6.5 for b and 6.5 + 5 = 11.5 for a. Together they make 18, not 13.', 'Take away the 5 before you halve.', [
        S('Check the total', E('11.5 + 6.5 = 18', 'We need **13**.'), 'The total is too big. The 5 was added after sharing.'),
        S('Take away the 5 first', BM([(8, '8', 'b'), (5, '5', 'y')], top='13'), '13 − 5 = **8**. Share this 8 between 2 equal parts.'),
        S('Halve, then add 5', BM([(4, '4', 'b'), (5, '5', 'y')], [(4, '4', 'b')], l=['a', 'b']), '8 ÷ 2 = 4. **b = 4** and **a = 9**. Total 13.')], ('a + b = 11. a is 3 more than b. Find a and b.', 'a = 7, b = 4', 'a = 8.5, b = 5.5'), use=STRIP)])]


# ---------------------------------------------------------------- part 4: powers, substitution, translations, percentages, ratio language, scale factors, angles
D['g5-square-and-cube-numbers'] = [Q('8² = 64 and 6³ = 216', '64 and 216', [
    W('16', 'Did 8 × 2', 'Read the small 2 as × 2: **8 × 2 = 16**. 8² means 8 × 8.', '8² is 8 rows of 8.', [
        S('Show 8 × 2', A(8, 2, sq=1), '8 rows of 2 is 16. Is this a square? No.'),
        S('Make the square', A(8, 8, sq=1, lb=1), '8² is "8 squared": **8** rows of **8**.'),
        S('Multiply', E('8² = 8 × 8', '= **64**'), 'The small 2 says: write 8 two times, then multiply. **64**')], ('5² =', '25', '10'), use='squared paper'),
    W('36', 'Did 6², not 6³', 'For 6³ did **6 × 6 = 36** and stopped. The small 3 means three 6s.', '6³ = 6 × 6 × 6.', [
        S('Make 1 layer', CU(6, 6, 1), '6 × 6 = 36 cubes. This is only the bottom layer.'),
        S('Build the cube', CU(6, 6, 6, lb=['6', '6', '6']), 'A cube is 6 long, 6 wide and **6 tall**. We need 6 layers.'),
        S('Multiply again', E('6 × 6 = 36', '36 × 6 = **216**'), '**6³ = 216**')], ('3³ =', '27', '9'), use='centimeter cubes')], short='8² and 6³'),
    Q('True or false: 4² = 8. False: 4 × 4 = 16', 'False', [
    W('True', 'Thinks ² means × 2', 'Did **4 × 2 = 8**. But 4² is 4 × 4.', '4² is a square with 4 rows of 4.', [
        S('Show 4 × 2', A(4, 2, sq=1, num=1), '4 × 2 is only 4 rows of 2. That is 8.'),
        S('Make the square', A(4, 4, sq=1, num=1), '4² is **4** rows of 4. Count: 16.'),
        S('Say the answer', E('4² = 4 × 4 = **16**'), '16 is not 8. The answer is **False**.')], ('True or false: 3² = 6', 'False', 'True'), use='square tiles')], short='Is 4² = 8?')]

D['g5-substitution'] = [Q('a = 6: 5a + 2 = 32', '30; 32', [
    W('58', 'Wrote 6 next to 5', 'Put 6 in the place of a and read 56, then **56 + 2 = 58**. 5a means 5 × a.', '5a means 5 × a.', [
        S('Say what 5a means', BM([(1, 'a')] * 5), '5a is 5 groups of a. There is a hidden × sign.'),
        S('Put 6 in for a', BM([(1, '6')] * 5, top='30'), 'Each a is 6. 5 × 6 = **30**, not 56.'),
        S('Add 2', E('5 × 6 + 2', '= 30 + 2', '= **32**'), '**5a + 2 = 32**')], ('a = 3. Find 4a + 1.', '13', '44'), use=CNT),
    W('13', 'Added all the numbers', 'Did **5 + 6 + 2 = 13**. 5a is 5 × a, not 5 + a.', 'Multiply 5 × 6 first.', [
        S('Draw 5a + 2', BM([(3, 'a', 'b')] * 5 + [(1.6, '2', 'y')]), '5 of a, and 2 more.'),
        S('Put 6 in every a', BM([(3, '6', 'b')] * 5 + [(1.6, '2', 'y')], top='32'), 'There are 5 sixes: 5 × 6 = **30**.'),
        S('Add 2', E('30 + 2 = **32**'), '**5a + 2 = 32**')], ('a = 3. Find 4a + 1.', '13', '8'), use=CNT)], short='5a + 2'),
    Q('a = 5, b = 12: 2b − a = 19', '24; 19', [
    W('7', 'Forgot the 2', 'Did b − a: **12 − 5 = 7**. The question has 2b, so we need two 12s.', '2b is 2 × 12 = 24.', [
        S('Point to 2b', E('((2b)) − a'), 'How many b? **2**'),
        S('Put 12 in for b', BM([(1, '12')] * 2, top='24'), '2b = 2 × 12 = **24**.'),
        S('Take away a', BM([(19, '19'), (5, '5', 'r')], top='24'), 'a is 5. 24 − 5 = 19. **2b − a = 19**')], ('a = 4 and b = 10. Find 3b − a.', '26', '6'), use=STRIP)], short='2b − a')]

PT = lambda *ar, **k: CO(7, 5, neg=1, pt=[(1, 4, '(1, 4)', 'b')] + k.get('pt', []), ar=ar)
MV = lambda *ar: CO(5, neg=1, pt=[(-1, 2, '', 'b'), (3, -1, '', 'r')], ar=ar)
D['g5-translations'] = [Q('(1, 4) goes to (4, −2)', '(4, −2)', [
    W('(4, 2)', 'Did not count past 0', 'Did 6 − 4 = 2. The point starts at 4 and goes down 6, so it goes below 0.', '4 down 6: go to 0, then 2 more.', [
        S('Go 3 right', PT((1, 4, 4, 4)), 'x changes: 1 + 3 = **4**.'),
        S('Go 6 down', PT((1, 4, 4, 4), (4, 4, 4, -2)), 'Down 4 gets to 0. **2 more** gets to −2.'),
        S('Read the new point', PT(pt=[(4, -2, '(4, −2)', 'r')]), '4 − 6 = −2. The new point is **(4, −2)**.')], ('(2, 3) goes 1 right and 5 down. Write the new point.', '(3, −2)', '(3, 2)'), use=CGRID),
    W('(4, 10)', 'Added for down', 'Did **4 + 6 = 10**. Down makes y smaller, so we subtract.', 'Up: add. Down: subtract.', [
        S('Go 3 right', PT((1, 4, 4, 4)), 'Right 3: x gets bigger. 1 + 3 = **4**.'),
        S('Look at the y numbers', TB(['up', 'down'], ['y + ', 'y −'], h=1, z=30, hi=[(1, 1)]), 'Down the grid the y numbers get smaller. **Subtract.**'),
        S('Go 6 down', PT((1, 4, 4, 4), (4, 4, 4, -2)), '4 − 6 = −2. The new point is **(4, −2)**.')], ('(2, 3) goes 1 right and 5 down. Write the new point.', '(3, −2)', '(3, 8)'), show=2, use=CGRID)], short='Move (1, 4)'),
    Q('(−1, 2) to (3, −1): 4 right, 3 down', '4 right, 3 down', [
    W('2 right, 1 down', 'Did not see the minus signs', 'Did 3 − 1 = 2 and 2 − 1 = 1. But −1 is on the other side of 0.', 'Count the jumps across 0.', [
        S('Mark both points', MV(), 'Start at (−1, 2). End at (3, −1).'),
        S('Count to the right', MV((-1, 2, 3, 2)), 'From −1 to 3: 1 jump to 0, then 3 more. **4 right**.'),
        S('Count down', MV((-1, 2, 3, 2), (3, 2, 3, -1)), 'From 2 to −1: 2 jumps to 0, then 1 more. **4 right and 3 down**.')], ('Go from (−2, 3) to (4, −1). How many right and down?', '6 right, 4 down', '2 right, 2 down'), use=CGRID)], short='From (−1, 2) to (3, −1)')]

D['g5-understand-percentages'] = [Q('54% shaded, 46% not shaded', '54%; 46%', [
    W('56%', 'Forgot the exchange', 'For 100 − 54 did 10 − 4 = 6 ones and 10 − 5 = 5 tens. 54 and 56 make 110, not 100.', 'Shaded and not shaded make 100.', [
        S('Shade 54 squares', DG((54, '54%')), 'All the squares are 100. 54 are blue.'),
        S('Count the other squares', DG((54, '', 46)), '6 more makes 60. Then 4 columns: 40. 6 + 40 = **46**.'),
        S('Check the total', PW('100%', '54%', '46%'), '54 + 46 = 100. **46%** is not shaded.')], ('37% is shaded. What percent is not shaded?', '63%', '73%'), use=GRID)], short='54 squares shaded'),
    Q('2 of 5 parts = 40%', '40%', [
    W('2%', 'Counted the parts', 'Counted 2 parts and wrote 2%. But 2% is 2 out of **100**, and here we have 2 out of 5.', '5 parts share 100%.', [
        S('Compare', DG((2, '2%'), (40, '40%')), '2% is only 2 small squares. Our bar has much more blue.'),
        S('Share 100% into 5 parts', PB(5, 0, '20%', '100%', at=()), '100 ÷ 5 = 20. Each part is **20%**.'),
        S('Add the shaded parts', PB(5, 2, '20%'), '20% and 20% is **40%**.')], ('A bar has 4 equal parts. 3 are shaded. What percent?', '75%', '3%'), use=STRIP),
    W('20%', 'Found 1 part only', 'Did **100 ÷ 5 = 20** for one part and stopped. 2 parts are shaded.', '2 parts are shaded: 2 × 20%.', [
        S('Label 1 part', PB(5, 1, ['20%', '', '', '', ''], at=()), 'One part is 20%. That is right.'),
        S('Look at the bar again', PB(5, 2, ['20%', '20%', '', '', ''], at=()), 'How many parts are shaded? **2**'),
        S('Add the 2 parts', E('20 + 20 = **40**'), '**40%** is shaded.')], ('A bar has 4 equal parts. 3 are shaded. What percent?', '75%', '25%'), use=STRIP)], short='A bar with 5 parts')]

D['g5-use-ratio-language'] = [Q('6 red and 3 yellow: 2 red for 1 yellow', '2 red, 1 yellow', [
    W('6 and 3', 'Did not simplify', '"For every 6 red, there are 3 yellow" is true, but it is not the simplest sentence.', 'Make 3 equal groups.', [
        S('Make the counters', RY(6, 3), '6 red and 3 yellow.'),
        S('Make equal groups', rings(3, ('r', 2), ('y', 1)), 'Put 1 yellow in each group. Share the red. **3** groups.'),
        S('Look at 1 group', rings(1, ('r', 2), ('y', 1)), '**For every 2 red, there is 1 yellow.**')], ('8 blue and 2 green. Write the simplest sentence.', '4 blue, 1 green', '8 blue, 2 green'), use=CNT),
    W('1 red, 2 yellow', 'Changed the order', 'Made the right groups, but put the numbers with the wrong colors.', 'Look at 1 group. Say each color.', [
        S('Compare the colors', RY(6, 3), 'Are there more red or more yellow? More **red**.'),
        S('Make equal groups', rings(3, ('r', 2), ('y', 1)), 'What is in each group? **2 red** and 1 yellow.'),
        S('Match the words', TB(['red', 'yellow'], ['2', '1'], h=1, z=30), '**For every 2 red, there is 1 yellow.**')], ('8 blue and 2 green. Write the simplest sentence.', '4 blue, 1 green', '1 blue, 4 green'), use=CNT)], short='6 red and 3 yellow'),
    Q('1 red for 5 green, 30 green: 6 red', '6', [
    W('150', 'Multiplied by 5', 'Did **30 × 5 = 150**. There are fewer red cubes than green cubes.', 'How many groups of 5 are in 30?', [
        S('Make 1 group', OB((1, 'cube', 'r', 'red'), (5, 'cube', 'g', 'green')), '1 red goes with 5 green. There is **less** red.'),
        S('Make groups until 30 green', rings(6, ('r', 1), ('g', 5)), 'Count the green in 5s: 5, 10, 15, 20, 25, 30.'),
        S('Count the red', E('30 ÷ 5 = **6**'), '6 groups, 1 red in each. **6 red cubes**')], ('For every 1 cat there are 3 dogs. 12 dogs. How many cats?', '4', '36'), use='cubes in 2 colors')], short='30 green cubes')]

D['g5-use-scale-factors'] = [Q('5 cm by 3 cm, × 4: 20 cm by 12 cm', '20 cm by 12 cm', [
    W('9 cm by 7 cm', 'Added 4', 'Did 5 + 4 = 9 and 3 + 4 = 7. Scale factor 4 means × 4.', 'Scale factor 4: every side × 4.', [
        S('Show × 4', BM([(1, '5')], [(1, '5')] * 4), 'The new side is **4 times** as long: 5, 5, 5, 5.'),
        S('Multiply both sides', TB(['old', '5', '3'], ['× 4', '20', '12'], z=28, hi=[(1, None)]), '5 × 4 = 20 and 3 × 4 = 12.'),
        S('Draw the new rectangle', sizes(8, ('r', 5, 3, 'b', '5', '3', ''), ('r', 20, 12, 'y', '20', '12', '')), 'Same shape, but bigger: **20 cm by 12 cm**.')], ('Enlarge 2 cm by 6 cm by scale factor 3.', '6 cm by 18 cm', '5 cm by 9 cm'), use='squared paper'),
    W('20 cm by 3 cm', 'Changed only 1 side', 'Multiplied the length, 5 × 4 = 20, but left the width at 3 cm.', 'Multiply every side by 4.', [
        S('Look at 20 by 3', sizes(8, ('r', 5, 3, 'b', '5', '3', ''), ('r', 20, 3, 'y', '20', '3', '')), 'Is this the same shape? No. It is long and thin.'),
        S('Multiply both sides', TB(['old', '5', '3'], ['× 4', '20', '12'], z=28, hi=[(1, None)]), '5 × 4 = 20. Then the other side: 3 × 4 = **12**.'),
        S('Draw the new rectangle', sizes(8, ('r', 5, 3, 'b', '5', '3', ''), ('r', 20, 12, 'y', '20', '12', '')), 'Now it is the same shape: **20 cm by 12 cm**.')], ('Enlarge 2 cm by 6 cm by scale factor 3.', '6 cm by 18 cm', '6 cm by 6 cm'), use='squared paper')], short='5 cm by 3 cm'),
    Q('J is 9 cm after × 3: it was 3 cm', '3 cm', [
    W('27 cm', 'Multiplied, did not go back', 'Did **9 × 3 = 27**. But 9 cm is the side **after** it was enlarged.', 'Go back: undo × 3 with ÷ 3.', [
        S('Which one is 9 cm?', BM([(1, '?', 'b'), (2, '', 'x')], [(3, '9', 'y')], l=['before', 'after']), '9 cm is the big one. The side before is **shorter**.'),
        S('Cut it into 3', BM([(1, '3', 'b'), (2, '', 'x')], [(1, '3', 'y')] * 3, l=['before', 'after']), 'It got 3 times as long. So 9 ÷ 3.'),
        S('Check', E('9 ÷ 3 = **3**', '3 × 3 = 9'), 'The side was **3 cm**.')], ('Scale factor 2 made a side 10 cm. How long was it?', '5 cm', '20 cm'), use=STRIP)], short='Shape J')]

XY = lambda *w: AP(132, 48, 132, 48, w=list(w))
D['g5-vertically-opposite-angles'] = [Q('x = 48° and y = 132°', 'x = 48°; y = 132°', [
    W('x = 132°', 'Thinks x is opposite', 'Made x equal to 132°. But x is **next to** 132°. The opposite angle is y.', 'Next to: make 180°. Opposite: equal.', [
        S('Look at all 4 angles', XY('132°', 'x', 'y', ''), 'Put a finger on 132°. Which angle is across from it? **y**'),
        S('Look at the straight line', AP(132, 48, w=['132°', 'x']), '132° and x are side by side on a line. Together: **180°**.'),
        S('Subtract', E('180 − 132 = **48**'), '**x = 48°**, and y is opposite, so y = 132°.')], ('2 lines cross. One angle is 110°. Find the one next to it.', '70°', '110°'), use='2 crossed strips'),
    W('y = 48°', 'Thinks y is next to 132°', 'Did 180 − 132 = 48 for y. But y is **opposite** 132°, so they are equal.', 'Opposite angles are equal.', [
        S('Find the opposite angle', XY('132°', '', 'y', ''), 'y is across the point from 132°. They touch only at the point.'),
        S('Open the strips', XY('132°', '48°', '132°', '48°'), 'Open 2 crossed strips. The 2 opposite angles open the **same**.'),
        S('Write y', XY('132°', 'x', '132°', ''), '**y = 132°.** x is next to 132°: x = 48°.')], ('2 lines cross. One angle is 110°. Find the opposite one.', '110°', '70°'), use='2 crossed strips'),
    W('x = 228°', 'Used 360°', 'Did **360 − 132 = 228**. All 4 angles make 360°, not only these 2.', 'On a straight line: 180°.', [
        S('Look at x', XY('132°', 'x', 'y', ''), 'Is x bigger or smaller than 132°? Smaller.'),
        S('Look at the straight line', AP(132, 48, w=['132°', 'x']), 'Half a turn is **180°**. 132° and x fill it.'),
        S('Subtract from 180', E('180 − 132 = **48**'), '**x = 48°**. y is opposite 132°, so y = 132°.')], ('2 lines cross. One angle is 110°. Find the one next to it.', '70°', '250°'), use='2 crossed strips')])]
