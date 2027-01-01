"""Grade 5, second batch: multiply and divide fractions, units, volume, the mean, graphs, order of operations, rules and pairs, big numbers."""
from kit import *

D = {}
INK, RED, BLUE, FILL, YEL = '#1A1614', '#C62828', '#0D47A1', '#7A9AC2', '#F6C96A'
CUBES, BARS, NLT = 'centimeter cubes', 'fraction strips', 'a number line'
s = lambda h, p, t: S(h, p, f'“{t}”')


# ---------------------------------------------------------------- my own drawings
def tx(x, y, t, z=20, c=BLUE): return f"<text x='{x:g}' y='{y:g}' font-size='{z}' fill='{c}' text-anchor='middle' font-family='Andika,Lexend,sans-serif' font-weight='700'>{t}</text>"
def ln(x, y, u, v, c=INK, w=3, d=''): return f"<path d='M{x:g} {y:g}L{u:g} {v:g}' fill='none' stroke='{c}' stroke-width='{w}' stroke-linecap='round'" + (f" stroke-dasharray='{d}'" if d else '') + '/>'
def frac(x, y, a, b): return tx(x, y - 5, a, 20) + ln(x - 13, y, x + 13, y, BLUE, 2.4) + tx(x, y + 19, b, 20)


def UN(cols, rows=1, a=0, c=None, num=0, lab=True, flat=0):
    """1 square unit cut into cols columns and rows rows. The first a columns are colored (light), and where they meet the lowest c rows it is dark blue.
    c = None: a columns in dark blue. num = 1 counts the dark boxes, 2 counts all boxes. lab writes a/cols under it and c/rows beside it. flat = 1 (or no lab): only the dark boxes are colored."""
    Z = 176; x0 = 40 if lab and c is not None else 6; w, h = Z / cols, Z / rows; t = ''; k = 0; n = 0
    for i in range(rows):
        for j in range(cols):
            low = i >= rows - (rows if c is None else c); dark = j < a and low; col = FILL if dark else '#DCE8F5' if j < a and lab and not flat else '#fff'
            t += f"<rect x='{x0 + j * w:.1f}' y='{4 + i * h:.1f}' width='{w:.1f}' height='{h:.1f}' fill='{col}' stroke='{INK}' stroke-width='1.6'/>"; n += 1; k += dark
            if num == 2 or num == 1 and dark: t += tx(x0 + (j + .5) * w, 4 + (i + .5) * h + 7, n if num == 2 else k, 19, INK)
    t += f"<rect x='{x0}' y='4' width='{Z}' height='{Z}' fill='none' stroke='{INK}' stroke-width='4'/>"
    if lab and a: t += ln(x0, 188, x0 + a * w, 188, BLUE, 3) + frac(x0 + a * w / 2, 214, a, cols)
    if lab and c is not None: t += ln(x0 - 9, 4 + Z, x0 - 9, 4 + Z - c * h, BLUE, 3) + frac(16, 4 + Z - c * h / 2, c, rows)
    return SV(x0 + Z + 6, 238 if lab and a else Z + 10, t)


SHADE = {'b': (FILL, '#DCE8F5', '#5F82AF'), 'y': (YEL, '#FBE6B8', '#D9A441'), 'w': ('#fff', '#fff', '#fff')}
def VX(*blocks, c=30, words=(), pad=0):
    """Unit cubes: blocks = (x, y, z, long, deep, high, color) on a grid (y goes back). Drawn from the back to the front. words = [(x, y, word)] in the drawing."""
    P = {(x + i, y + j, z + k): col for x, y, z, l, d, h, col in blocks for i in range(l) for j in range(d) for k in range(h)}
    q = c * .45; H = max(z * c + c + (y + 1) * q for x, y, z in P); W = max(x * c + c + (y + 1) * q for x, y, z in P); Y0 = 6 + H; t = ''
    f = lambda pts, k: "<path d='M" + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in pts) + f"Z' fill='{k}' stroke='{INK}' stroke-width='1.6' stroke-linejoin='round'/>"
    for x, y, z in sorted(P, key=lambda p: (-p[1], p[2], p[0])):
        a, b = 6 + x * c + y * q, Y0 - z * c - y * q; F_, T_, S_ = SHADE[P[x, y, z]]
        t += f([(a, b), (a + c, b), (a + c, b - c), (a, b - c)], F_) + f([(a, b - c), (a + c, b - c), (a + c + q, b - c - q), (a + q, b - c - q)], T_) + f([(a + c, b), (a + c + q, b - q), (a + c + q, b - q - c), (a + c, b - c)], S_)
    return SV(W + 12 + pad, Y0 + 6, t + ''.join(tx(x, y, w, 24, INK) for x, y, w in words))


def MC(inp, *rules, out='?', mid=''):
    """A function machine: MC(3, '× 5', '+ 4', out='19', mid='15')."""
    t = ''; x = 4; L_ = [(inp, '#EAF1FB', 'in')] + [(r, '#FFF1C9', '') for r in rules] + [(out, '#fff', 'out')]
    for i, (v, col, w) in enumerate(L_):
        t += f"<rect x='{x}' y='34' width='74' height='58' rx='6' fill='{col}' stroke='{RED if w == 'out' else INK}' stroke-width='3'/>" + tx(x + 37, 72, v, 26, RED if v == '?' else BLUE if w == 'out' else INK) + (tx(x + 37, 114, w, 18, INK) if w else '')
        if i < len(L_) - 1:
            t += ln(x + 80, 63, x + 100, 63, BLUE, 4) + f"<path d='M{x + 109} 63l-13 -8v16Z' fill='{BLUE}'/>"
            if mid and i == 1: t += tx(x + 94, 24, mid, 26, RED if mid == '?' else BLUE) + ln(x + 94, 30, x + 94, 52, BLUE, 2.4, '3 4')
        x += 112
    return SV(x - 34, 120, t)


def parts(n, on, w='', top=None, c='b'): return BM([(1, w, c)] * on + [(1, w)] * (n - on), **({'top': top} if top else {}))


# ================================================================ multiply fractions
D['g5-multiply-fractions-by-fractions'] = [Q('1/5 × 1/2 = 1/10', '1/10', [
    W('2/7', 'Added, did not multiply', 'Added the tops and the bottoms: **1 + 1 = 2** and **5 + 2 = 7**.', 'Half of 1/5 is smaller than 1/5.', [
        s('Color 1/5', UN(5, 1, 1), 'The square is 1. I color 1 of 5 columns: **1/5**.'),
        s('Take half of it', UN(5, 2, 1, 1), 'I cut it in 2 rows. Half of the 1/5 is **1** small box.'),
        s('Count all the boxes', E('1 × 1 = **1**', '5 × 2 = **10**'), '1 box out of 10. **1/5 × 1/2 = 1/10**')],
        ('1/4 × 1/3 =', '1/12', '2/7'), use='a square of paper to fold')], short='1/5 × 1/2'),
    Q('3/4 × 2/9 = 6/36 = 1/6', '1/6', [
    W('6/36', 'Not in simplest form', 'The product is right. But 6 and 36 can both be divided by **6**.', 'Divide the top and the bottom by 6.', [
        s('Look at 6/36', UN(4, 9, 3, 2), '**6** dark boxes out of 36. The product is right.'),
        s('Divide both by 6', TB(['6', '÷ 6', '1'], ['36', '÷ 6', '6'], z=30, hi=[(None, 2)]), 'What number goes into 6 **and** 36? 6 does.'),
        s('Say it in simplest form', SQ('bbbbbb', *['......'] * 5), '36 boxes make 6 rows. 6 boxes are **1 row of 6**. It is **1/6**.')],
        ('2/5 × 3/4 = ? In simplest form.', '3/10', '6/20'), use='squared paper'),
    W('6/13', 'Added the bottoms', 'Multiplied the tops, **3 × 2 = 6**, but added the bottoms: **4 + 9 = 13**.', '4 columns × 9 rows = 36 boxes.', [
        s('Cut 4 columns', UN(4, 1, 3), 'I color 3 of 4 columns: 3/4.'),
        s('Cut 9 rows', UN(4, 9, 3, 2), '4 columns and 9 rows. How many boxes? **4 × 9 = 36**, not 13.'),
        s('Write and simplify', E('6/36 = **1/6**'), '6 dark boxes out of 36. **3/4 × 2/9 = 1/6**')],
        ('2/3 × 2/5 =', '4/15', '4/8'), use='squared paper')], short='3/4 × 2/9')]

SC = BM([(5, '40', 'y')], [(3, '3/5', 'b'), (2, '', 'd')])
D['g5-multiplication-as-scaling'] = [Q('3/5 × 40 < 40', '<', [
    W('>', 'Thinks × makes it bigger', 'Saw × and thought that the answer is always bigger. But 3/5 is **less than 1**.', '3/5 is less than 1, so the answer is less than 40.', [
        s('Look at the 3/5', FR((5, 5, '1', 'y'), (3, 5, '3/5')), 'Is 3/5 more or less than 1 whole? (**Less**)'),
        s('Take 3/5 of 40', parts(5, 3, '', '40'), 'The bar is 40. I color 3 of 5 parts. Do I have all of the 40? (No)'),
        s('Compare the bars', SC, 'The blue bar is shorter. **3/5 × 40 < 40**')],
        ('Compare. Do not multiply. 2/3 × 60 ? 60', '<', '>'), show=2, use='a strip of paper'),
    W('=', 'Looked at the 40s only', 'Saw 40 on both sides and wrote =. Did not look at the **3/5**.', 'Only 1 × 40 is the same as 40.', [
        s('Look at both sides', E('**3/5** × 40', '40'), 'Both have 40. What is different? (There is a **3/5** here.)'),
        s('Say when it is equal', BM([(5, '40', 'y')], [(5, '1 × 40', 'b')]), 'Only **1** × 40 is equal to 40. Is 3/5 equal to 1? (No)'),
        s('Compare the bars', SC, '3/5 of the bar is shorter. **3/5 × 40 < 40**')],
        ('Compare. Do not multiply. 5/6 × 30 ? 30', '<', '='), show=2, use='a strip of paper')])]

D['g5-find-the-area-of-a-rectangle-with-fractional-side-lengths'] = [Q('2/3 × 3/4 = 6/12 square units', '6/12 square units', [
    W('5/7', 'Added, did not multiply', 'Added the tops and the bottoms: **2 + 3 = 5** and **3 + 4 = 7**.', 'Count boxes: 6 shaded out of 12.', [
        s('Look at the 2 sides', UN(3, 4, 2, 3, flat=1), 'The blue part is 2/3 wide and 3/4 high. Area is length × width.'),
        s('Count the blue boxes', UN(3, 4, 2, 3, num=1, lab=False), '2 columns and 3 rows are blue. **2 × 3 = 6** boxes.'),
        s('Count all the boxes', UN(3, 4, 2, 3, num=2, lab=False), '**3 × 4 = 12** boxes. The area is **6/12** square units.')],
        ('2/5 unit by 1/3 unit. Area?', '2/15', '3/8'), use='squared paper'),
    W('6', 'Counted boxes, not units', 'Counted 6 boxes. But 1 box is only **1/12** of a square unit.', 'The whole square is 1 square unit.', [
        s('Show 1 square unit', UN(1, 1, 0), 'The **whole** square is 1 square unit. Can the blue part be 6 square units? (No)'),
        s('Cut it into boxes', UN(3, 4, 0, num=2), '12 equal boxes make 1. Each box is **1/12**.'),
        s('Count the blue twelfths', UN(3, 4, 2, 3, num=1, lab=False), '6 boxes are blue. The area is **6/12** square units.')],
        ('1 square unit: 15 equal boxes, 8 shaded. Area?', '8/15', '8'), use='squared paper'),
    W('6/6', 'Compared blue with white', '6 blue over 6 white. The bottom must count **all** the boxes.', 'The bottom counts all 12 boxes.', [
        s('Count the blue boxes', UN(3, 4, 2, 3, num=1, lab=False), '6 boxes are blue. This is the top number.'),
        s('Count all the boxes', UN(3, 4, 2, 3, num=2, lab=False), 'Now blue **and** white: **12**. This is the bottom number.'),
        s('Look: is it full?', UN(3, 4, 2, 3, lab=False), '6/6 is a **full** square. The area is **6/12** square units.')],
        ('1 square unit: 10 equal boxes, 3 shaded. Area?', '3/10', '3/7'), use='squared paper')])]

# ================================================================ divide fractions
def sev(*c, w='1/7'): return BM([(1, w, k) for k in c], top='1 whole')
D['g5-divide-a-fraction-by-an-integer'] = [Q('6/7 ÷ 3 = 2/7', '2/7', [
    W('6/21', 'Right, not simplest', 'The math is right: **6/21 = 2/7**. But 6 parts share easily by 3, so we can go straight to 2/7.', 'Share the 6 parts: 6 ÷ 3 = 2.', [
        s('Show 6/7', sev(*'bbbbbbw'), '6 parts are blue. Each part is **1/7**.'),
        s('Share the 6 parts by 3', sev(*'bbyyggw'), '**6 ÷ 3 = 2**. Each group gets 2 parts. The parts stay sevenths.'),
        s('Check 6/21', FR((2, 7, '2/7'), (6, 21, '6/21', 'y')), 'The same size. In simplest form: **6/7 ÷ 3 = 2/7**')],
        ('8/9 ÷ 4 = ? In simplest form.', '2/9', '8/36'), use=BARS),
    W('18/7', 'Multiplied by 3', 'Multiplied the top: **6 × 3 = 18**. But ÷ 3 is sharing, so the answer is smaller than 6/7.', 'Share the 6 parts. Do not multiply.', [
        s('Show 6/7', sev(*'bbbbbbw'), 'We share this by 3. Will one share be bigger or smaller? (**Smaller**)'),
        s('Share the 6 parts by 3', sev(*'bbyyggw'), '3 colors, 3 equal shares. How many parts in 1 share? **2**'),
        s('Write one share', FR((2, 7, '2/7')), '2 parts, and each is 1/7. **6/7 ÷ 3 = 2/7**')],
        ('4/5 ÷ 2 =', '2/5', '8/5'), use=BARS)], short='6/7 ÷ 3'),
    Q('1/9 ÷ 3 = 1/27', '1/27', [
    W('1/3', 'Divided the bottom', 'Divided the bottom: **9 ÷ 3 = 3**. But 1/3 is bigger than 1/9. Sharing makes it smaller.', 'Cut each ninth in 3: 27 small parts.', [
        s('Compare 1/9 and 1/3', FR((1, 9, '1/9'), (1, 3, '1/3', 'r')), 'We share 1/9. Can the answer be **bigger** than 1/9? (No)'),
        s('Cut each ninth in 3', FR((1, 9, '1/9'), (3, 27, '', 'y')), 'Each ninth has 3 small parts. The whole has **9 × 3 = 27**.'),
        s('Take 1 small part', FR((1, 9, '1/9'), (1, 27, '1/27', 'y')), 'One share is 1 small part of 27. **1/9 ÷ 3 = 1/27**')],
        ('1/8 ÷ 2 =', '1/16', '1/4'), use=BARS)], short='1/9 ÷ 3')]

D['g5-divide-any-fraction-by-an-integer'] = [Q('5/6 ÷ 3 = 5/18', '5/18', [
    W('15/18', 'Multiplied top and bottom', 'Did **5 × 3 = 15** and **6 × 3 = 18**. 15/18 is still 5/6. Nothing is shared yet.', 'Cut in 3 rows. Take only 1 row.', [
        s('Show 5/6', UN(6, 1, 5), '5 of 6 columns are blue: 5/6.'),
        s('Cut it in 3 rows', UN(6, 3, 5), 'Now 15 of 18 boxes are blue. That is **still 5/6**. Not shared yet.'),
        s('Take 1 of the 3 rows', UN(6, 3, 5, 1), 'One share is 1 row: **5** boxes of 18. **5/6 ÷ 3 = 5/18**')],
        ('3/4 ÷ 2 =', '3/8', '6/8'), show=2, use='a square of paper to fold'),
    W('5/2', 'Divided the bottom', 'Divided the bottom: **6 ÷ 3 = 2**. But 5/2 is more than 2 wholes. We only had 5/6.', 'Smaller parts: 6 × 3 = 18.', [
        s('Compare 5/6 and 5/2', FR((5, 6, '5/6'), (5, 2, '5/2', 'r')), 'We share 5/6. Can one share be **more** than 2 wholes? (No)'),
        s('Cut it in 3 rows', UN(6, 3, 5), 'I cut each sixth in 3. The whole has **6 × 3 = 18** boxes, not 2.'),
        s('Take 1 of the 3 rows', UN(6, 3, 5, 1), '5 boxes of 18 is one share. **5/6 ÷ 3 = 5/18**')],
        ('3/4 ÷ 2 =', '3/8', '3/2'), use='a square of paper to fold'),
    W('15/6', 'Multiplied the top', 'Did **5 × 3 = 15** and kept the 6. That is 5/6 × 3, three times as much.', '÷ 3 is sharing. The answer is smaller.', [
        s('Circle the sign', E('5/6 ((÷)) 3'), 'Divide. We **share** 5/6 by 3. The answer is smaller than 5/6.'),
        s('Cut it in 3 rows', UN(6, 3, 5), '3 rows for 3 shares. The whole now has 18 boxes.'),
        s('Take 1 of the 3 rows', UN(6, 3, 5, 1), 'One share is **5** boxes of 18. **5/6 ÷ 3 = 5/18**')],
        ('2/5 ÷ 3 =', '2/15', '6/5'), show=2, use='a square of paper to fold')])]

REC = lambda *w: MS([(0, 15), (100, 15), (100, 75), (0, 75)], w, sq=[0, 1, 2, 3])
D['g5-mixed-questions-with-fractions'] = [Q('Perimeter: 1 1/2 m by 3/4 m is 4 1/2 m', '4 1/2 m', [
    W('2 1/4 m', 'Added only 2 sides', 'Added one length and one width: **1 1/2 + 3/4 = 2 1/4**. A rectangle has 4 sides.', 'Go all the way around: 4 sides.', [
        s('Trace all the way around', REC('1 1/2', '3/4', '?', '?'), 'Perimeter is **all the way around**. How many sides? (4)'),
        s('Write all 4 sides', REC('1 1/2', '3/4', '1 1/2', '3/4'), 'Opposite sides are the same length. Now every side has a number.'),
        s('Add the 4 sides', BM([(2, '1 1/2', 'b'), (1, '3/4', 'y'), (2, '1 1/2', 'b'), (1, '3/4', 'y')], [(6, '4 1/2', 'w')]), '2 1/4 for one half, 2 1/4 for the other. **4 1/2 m**')],
        ('A rectangle is 2 1/2 m long, 1/2 m wide. Find the perimeter.', '6 m', '3 m'), use='string and a paper rectangle'),
    W('1 1/8 m', 'Found the area', 'Multiplied: **1 1/2 × 3/4 = 1 1/8**. That is the area, the space inside.', 'Perimeter goes around. Add the sides.', [
        s('Color the inside', MS([(0, 15), (100, 15), (100, 75), (0, 75)], ('1 1/2', '3/4', '1 1/2', '3/4'), c='y', in_='area'), 'Length × width is the **inside**. Did we want the inside? (No)'),
        s('Trace the outside', REC('1 1/2', '3/4', '1 1/2', '3/4'), 'Perimeter is the walk around the **outside**. We add the sides.'),
        s('Add the 4 sides', BM([(2, '1 1/2', 'b'), (1, '3/4', 'y'), (2, '1 1/2', 'b'), (1, '3/4', 'y')], [(6, '4 1/2', 'w')]), '1 1/2 + 3/4 + 1 1/2 + 3/4 = 4 1/2. The perimeter is **4 1/2 m**.')],
        ('A rectangle is 1/2 m by 1/4 m. Find the perimeter.', '1 1/2 m', '1/8 m'), use='string and a paper rectangle')], short='The perimeter'),
    Q('3/4 + 3/4 × 4 = 3 3/4', '3 3/4', [
    W('6', 'Added first', 'Added first: 3/4 + 3/4 is 1 1/2. Then **1 1/2 × 4 = 6**. But × comes before +.', 'Do 3/4 × 4 first. Then add 3/4.', [
        s('Find the ×', E('3/4 + **3/4 × 4**'), 'There is no ( ). × comes before +. We do the **blue** part first.'),
        s('Work out 3/4 × 4', FC((3, 4), (3, 4), (3, 4), (3, 4)), 'It has the same answer as 4 × 3/4: 12 fourths. 12/4 = **3**'),
        s('Now add the 3/4', BM([(4, '3', 'b'), (1, '3/4', 'y')], [(5, '3 3/4', 'w')]), '3 and 3/4 more. The answer is **3 3/4**.')],
        ('1/2 + 1/2 × 6 =', '3 1/2', '6'), use='fraction circles')], short='3/4 + 3/4 × 4')]

D['g5-fraction-of-an-amount'] = [Q('3/5 of 200 = 120', '120', [
    W('40', 'Found only 1 part', 'Did **200 ÷ 5 = 40** and stopped. 40 is 1/5. We need **3** parts.', '1 part is 40. Take 3 parts.', [
        s('Cut 200 into 5 parts', parts(5, 0, '', '200'), 'The bottom number is 5: **5 equal parts**.'),
        s('Find 1 part', BM([(1, '40', 'b')] + [(1, '')] * 4, top='200'), '200 ÷ 5 = 40. This is **1/5**. Are we finished? (No)'),
        s('Take 3 parts', parts(5, 3, '40', '200'), 'The top number is 3. **3 × 40 = 120**. 3/5 of 200 is **120**.')],
        ('2/5 of 100 =', '40', '20'), show=2, use='a strip of paper'),
    W('600', 'Did not divide by 5', 'Did **200 × 3 = 600** and forgot to divide by 5. A part of 200 cannot be 600.', 'Divide by 5 first. Then take 3 parts.', [
        s('Draw the whole', parts(5, 3, '?', '200'), 'The whole bar is 200. Can 3 of the 5 parts be 600? (No)'),
        s('Divide by the bottom', BM([(1, '40', 'b')] + [(1, '40')] * 4, top='200'), '**200 ÷ 5 = 40**. Each part is 40.'),
        s('Take 3 parts', parts(5, 3, '40', '200'), '3 × 40 = 120. 3/5 of 200 is **120**.')],
        ('2/3 of 90 =', '60', '180'), use='a strip of paper')], short='3/5 of 200'),
    Q('5/6 of 240 m = 200 m', '200', [
    W('48', 'Divided by the top', 'Divided by the top number: **240 ÷ 5 = 48**. The bottom number, 6, says how many parts.', 'Divide by the bottom, 6. Take 5 parts.', [
        s('Count the parts', parts(6, 0, '', '240 m'), 'How many equal parts are in the whole bar? **6**'),
        s('Divide by 6', BM([(1, '40', 'b')] + [(1, '40')] * 5, top='240 m'), '**240 ÷ 6 = 40**. Each part is 40 m.'),
        s('Take 5 parts', parts(6, 5, '40', '240 m'), '5 × 40 = 200. 5/6 of 240 m is **200 m**.')],
        ('3/4 of 120 =', '90', '40'), use='a strip of paper')], short='5/6 of 240 m')]

D['g5-fraction-of-an-amount-find-the-whole'] = [Q('1/3 of an amount is 20. The whole is 60', '60', [
    W('about 7', 'Divided 20 by 3', 'Did 20 ÷ 3, about 7. But 20 is only **1 part**. The whole is bigger than 20.', '20 is 1 part. Make 3 parts.', [
        s('Point to the 20', BM([(1, '20', 'b'), (1, ''), (1, '')], top='?'), 'Is 20 the whole bar or 1 part? (**1 part**)'),
        s('Fill the other parts', BM([(1, '20', 'b'), (1, '20'), (1, '20')], top='?'), 'The parts are equal. Each part is **20**.'),
        s('Find the whole', L(60, (0, 20, '+ 20'), (20, 40, '+ 20'), (40, 60, '+ 20')), '3 parts of 20. **3 × 20 = 60**. The whole is **60**.')],
        ('1/4 of an amount is 12. Find the whole.', '48', '3'), use='a strip of paper'),
    W('40', 'Counted the empty parts', 'Counted only the 2 empty parts: **2 × 20 = 40**. The colored part is in the whole too.', 'Count all 3 parts, with the blue one.', [
        s('Look at the ?', BM([(1, '20', 'b'), (1, ''), (1, '')], top='?'), 'The ? is over the **whole** bar: the blue part and the empty parts.'),
        s('Fill and count', BM([(1, '20', 'b'), (1, '20', 'y'), (1, '20', 'y')], top='?'), 'How many parts of 20? 1, 2, **3**. The blue part counts too.'),
        s('Add all 3 parts', BM([(1, '20', 'b'), (1, '20', 'y'), (1, '20', 'y')], top='60'), '20 + 20 + 20 = 60. The whole is **60**.')],
        ('1/5 of an amount is 6. Find the whole.', '30', '24'), use='a strip of paper'),
    W('23', 'Added 3', 'Added the 3: **20 + 3 = 23**. The 3 means 3 equal parts, not 3 more.', '3 means 3 equal parts of 20.', [
        s('Say what 1/3 is', FR((1, 3, '1/3')), 'The bottom number says: the whole has **3 equal parts**.'),
        s('Put 20 in each part', BM([(1, '20', 'b'), (1, '20'), (1, '20')], top='?'), '1 part is 20, so every part is 20.'),
        s('Multiply', BM([(1, '20', 'b'), (1, '20'), (1, '20')], top='60'), '3 parts of 20. **3 × 20 = 60**. The whole is **60**.')],
        ('1/5 of an amount is 10. Find the whole.', '50', '15'), use='a strip of paper')])]

D['g5-divide-a-whole-number-by-a-unit-fraction'] = [Q('3 ÷ 1/5 = 15', '15', [
    W('3/5', 'Multiplied 3 by 1/5', 'Did **3 × 1/5 = 3/5**. But we ask: how many fifths are in 3?', 'Count the fifths in 3 wholes.', [
        s('Show 3 wholes', FR((1, 1, '1'), (1, 1, '1'), (1, 1, '1')), 'How many fifths fit in 3? More than 3 or less than 3? (**More**)'),
        s('Cut 1 whole in fifths', FR((5, 5, '1', 'y'), (1, 1, '1'), (1, 1, '1')), '1 whole has **5** fifths.'),
        s('Cut all 3 wholes', FR((5, 5, '5', 'y'), (5, 5, '10', 'y'), (5, 5, '15', 'y')), 'Count: 5, 10, **15**. **3 ÷ 1/5 = 15**')],
        ('2 ÷ 1/4 =', '8', '2/4'), show=2, use=BARS),
    W('5', 'Counted 1 whole only', 'Counted the fifths in 1 whole. There are 3 wholes.', '5 fifths in each whole. 3 wholes.', [
        s('Count 1 whole', FR((5, 5, '1', 'y')), '1 whole has 5 fifths. Do we have 1 whole? (No, **3**)'),
        s('Put all 3 wholes', FR((5, 5, '1', 'y'), (5, 5, '1', 'y'), (5, 5, '1', 'y')), 'Each whole has 5 fifths. 3 wholes: **3 × 5**.'),
        s('Count in fives', FR((5, 5, '5', 'y'), (5, 5, '10', 'y'), (5, 5, '15', 'y')), '5, 10, 15. **3 ÷ 1/5 = 15**')],
        ('How many fourths are in 3?', '12', '4'), use=BARS)], short='3 ÷ 1/5'),
    Q('4 m of rope, 1/3 m pieces: 12 pieces', '12', [
    W('7', 'Added 4 and 3', 'Added: **4 + 3 = 7**. But each meter gives 3 pieces.', '3 pieces in each meter. 4 meters.', [
        s('Draw 4 meters', NL(0, 4, 1, u='m'), 'This is the rope: 4 meters.'),
        s('Cut 1 meter', NL(0, 4, 1 / 3, t=[(0, '0'), (1, '1'), (2, '2'), (3, '3'), (4, '4')], j=[(0, 1 / 3, '1'), (1 / 3, 2 / 3, '2'), (2 / 3, 1, '3')]), 'A piece is 1/3 m. 1 meter gives **3** pieces.'),
        s('Cut all 4 meters', NL(0, 4, 1 / 3, t=[(0, '0'), (1, '1'), (2, '2'), (3, '3'), (4, '4')], j=[(i / 3, (i + 1) / 3, str(i + 1)) for i in range(12)]), '3, 6, 9, 12. **4 × 3 = 12** pieces.')],
        ('5 m of rope. Each piece is 1/2 m. How many pieces?', '10', '7'), show=2, use='string and scissors')], short='The rope')]

D['g5-decimal-and-fraction-equivalents'] = [Q('17/20 = 85/100 = 0.85', '0.85', [
    W('0.17', 'Did not make hundredths', 'Read 17 as 17 hundredths. But it is 17 **twentieths**.', 'Make the bottom 100 first: × 5.', [
        s('Is it big or small?', BM([(85, '17/20', 'b'), (15, '', 'w')], [(17, '0.17', 'r'), (83, '', 'w')]), '17/20 is nearly 1 whole. Is 0.17 nearly 1? (No)'),
        s('Make the bottom 100', TB(['17', '× 5', '85'], ['20', '× 5', '100'], z=30, hi=[(None, 2)]), '20 × 5 = 100, so 17 × 5 = **85**.'),
        s('Write the decimal', DG((85, '0.85')), '85 hundredths. **17/20 = 0.85**')],
        ('Write 13/20 as a decimal.', '0.65', '0.13'), use='a hundred grid'),
    W('0.97', 'Added 80 to both', 'Did **20 + 80 = 100** and **17 + 80 = 97**. Adding changes the size of a fraction.', 'Multiply both by 5. Do not add.', [
        s('Cut 100 into 20 parts', SQ('bbbbb', 'yyyyy', 'bbbbb', 'yyyyy'), '100 squares in 20 parts: 5 squares in each. Here are 4 of the parts.'),
        s('Multiply both by 5', TB(['17', '× 5', '85'], ['20', '× 5', '100'], z=30, hi=[(None, 1)]), '17 parts of **5** squares: 17 × 5 = 85 squares.'),
        s('Write the decimal', DG((85, '0.85')), '85 of 100 squares. **17/20 = 0.85**')],
        ('Write 13/20 as a decimal.', '0.65', '0.93'), use='a hundred grid')], short='17/20'),
    Q('137/500 = 274/1000 = 0.274', '0.274', [
    W('2.74', 'Point in the wrong place', 'Found 274, but read it as hundredths. 274 **thousandths** is less than 1.', 'Thousandths: 3 places after the point.', [
        s('Is it more than 1?', BM([(137, '137', 'b'), (363, '', 'w')], top='500'), '137 out of 500 is less than 1 whole. Can it be 2.74? (No)'),
        s('Use the place value chart', TB(['Ones', 'Tenths', 'Hundredths', 'Thousandths'], ['0.', '2', '7', '4'], h=1, z=30, hi=[(None, 3)]), '274 thousandths ends in the **thousandths** place. 0 ones.'),
        s('Find it on the line', NL(0, 1, .1, t=[(0, '0'), (1, '1')], m=[(.274, '0.274', 'r')]), 'It is between 0 and 1. **137/500 = 0.274**')],
        ('Write 121/500 as a decimal.', '0.242', '2.42'), use='a place value chart')], short='137/500')]

DATES = lambda *g, **o: G(*g, c='o', **o)
D['g5-fractions-as-division'] = [Q('1/8 = 1 ÷ 8 = 0.125', '0.125', [
    W('8', 'Divided the wrong way', 'Did **8 ÷ 1 = 8**. The top number comes first: 1 ÷ 8.', 'Top ÷ bottom: 1 ÷ 8. Less than 1.', [
        s('Share 1 cake by 8', FC((1, 8, '1/8')), '1 cake, 8 people. Does each person get 8 cakes? (No)'),
        s('Read top to bottom', E('1/8 = **1 ÷ 8**'), 'The line means divided by: **1 ÷ 8**.'),
        s('Find it on the line', NL(0, 1, .125, t=[(0, '0'), (.5, '0.5'), (1, '1')], m=[(.125, '0.125', 'r')]), '8 equal steps from 0 to 1. One step is **0.125**.')],
        ('Write 1/4 as a decimal.', '0.25', '4'), show=2, use='a calculator to check'),
    W('1.8', 'Wrote a point for the line', 'Put a point between 1 and 8. But 1/8 is a small part of 1.', 'The line means ÷, not a point.', [
        s('Show 1/8', FR((1, 8, '1/8')), 'Is 1/8 more or less than 1? (**Less**) 1.8 is more than 1.'),
        s('Divide', LD(8, '1.000', '0.125'), 'The line means ÷. I do **1 ÷ 8**. I write zeros and share.'),
        s('Find it on the line', NL(0, 1, .125, t=[(0, '0'), (.5, '0.5'), (1, '1')], m=[(.125, '0.125', 'r')]), '0.125 is a small part of 1. **1/8 = 0.125**')],
        ('Write 1/5 as a decimal.', '0.2', '1.5'), show=2, use='a calculator to check')], short='1/8 as a decimal'),
    Q('7 dates ÷ 3 children = 2 1/3 dates', '2 1/3', [
    W('3/7', 'Divided the wrong way', 'Wrote 3 ÷ 7. We share the **dates**, so it is 7 ÷ 3.', 'Dates ÷ children: 7 ÷ 3.', [
        s('What do we share?', OB((7, 'c', 'o', 'dates'), (3, 'cube', 'b', 'children')), 'We share 7 **dates**. Will each child get more than 1? (Yes)'),
        s('Share the dates', DATES(2, 2, 2, 1, w=['child 1', 'child 2', 'child 3', 'left']), '2 dates for each child. **1** date is left.'),
        s('Cut the last date in 3', FC((1, 1), (1, 1), (1, 3, '1/3')), 'Each child gets 2 dates and 1/3 of a date: **2 1/3** dates.')],
        ('4 children share 9 cookies. How many each?', '2 1/4', '4/9'), use='7 counters and paper circles'),
    W('2 R 1', 'Did not share the last 1', '**7 ÷ 3 = 2 R 1** is true, but we can cut the last date.', 'Cut the last date in 3.', [
        s('Share the dates', DATES(2, 2, 2, 1, w=['child 1', 'child 2', 'child 3', 'left']), '2 for each child. 1 is left. Can we share it? (Yes, cut it.)'),
        s('Cut it in 3 parts', FC((1, 3, '1/3')), '1 date for 3 children. Each child gets **1/3**.'),
        s('Put the parts together', FC((1, 1), (1, 1), (1, 3, '1/3')), '2 whole dates and 1/3. **7 ÷ 3 = 2 1/3** dates')],
        ('2 children share 5 cookies. How many each?', '2 1/2', '2 R 1'), use='7 counters and paper circles')], short='Sharing 7 dates')]

D['g5-add-or-multiply'] = [Q('9 is 6 more than 3, and 3 times 3', '6 and 3', [
    W('3 and 6', 'Swapped the 2 answers', 'Wrote 3 more and 6 times. But 3 more than 3 is **6**, and 6 times 3 is **18**.', 'More: add. Times: count the 3s.', [
        s('Put 3 next to 9', BM([(3, '3', 'b'), (6, '', 'x')], [(9, '9', 'y')]), 'Here is 3. Here is 9.'),
        s('Find how many more', BM([(3, '3', 'b'), (6, '6 more', 'd')], [(9, '9', 'y')]), '**More than** means add. 3 + 6 = 9. It is **6** more.'),
        s('Count the 3s', BM([(3, '3', 'b'), (6, '', 'x')], [(3, '3', 'y')] * 3), '**Times** means groups. 1, 2, 3 threes. 9 is **3** times the size of 3.')],
        ('10 is ? more than 2. 10 is ? times the size of 2.', '8 and 5', '5 and 8'), show=2, use='cubes in 2 towers')], short='Link 3 and 9'),
    Q('7, 21: add 14 is 35, multiply by 3 is 63', '35 and 63', [
    W('28', 'Added the 2 numbers', 'Added the two numbers: **7 + 21 = 28**. The step from 7 to 21 is 14, not 7.', 'Make the same jump again: + 14.', [
        s('Look at the jump', L(21, (7, 21, '+ ?')), 'How far is it from 7 to 21?'),
        s('Write the jump', L(21, (7, 21, '+ 14')), '7 + **14** = 21. The rule is add 14.'),
        s('Make the same jump', L(35, (7, 21, '+ 14'), (21, 35, '+ 14')), 'The rule stays the same. 21 + 14 = **35**. (Or × 3: **63**)')],
        ('5, 15, ? The rule is add 10.', '25', '20'), show=2, use=NLT),
    W('24', 'Added 3', 'Added 3: **21 + 3 = 24**. The rule is **multiply** by 3.', '× 3 is 3 groups of 21.', [
        s('Check the rule', BM([(1, '7', 'b'), (2, '', 'x')], [(1, '7', 'y')] * 3), '7, 7 and 7 make 21. The rule is **× 3**.'),
        s('Make 3 groups of 21', BM([(1, '21', 'b'), (1, '21', 'b'), (1, '21', 'b')], top='63'), '3 groups of 21: 21, 42, **63**.'),
        s('Write the next number', L(63, (7, 21, '× 3'), (21, 63, '× 3')), '7 × 3 = 21. 21 × 3 = **63**. (With add 14: **35**)')],
        ('4, 20, ? The rule is multiply by 5.', '100', '25'), use='cubes in groups')], short='The next number')]


# ================================================================ units
UNIT = lambda big, small, *r, hi=1: TB([big, small], *r, h=1, z=30, hi=[(len(r), None)] if hi else [])
D['g5-convert-metric-measures'] = [Q('4 km = 4,000 m', '4,000 m', [
    W('400 m', 'Used 100, not 1,000', 'Did **4 × 100 = 400**. 100 is for cm in a meter. 1 km is **1,000** m.', '1 km = 1,000 m. Take 4 of them.', [
        s('Say what 1 km is', BM([(1, '1,000 m', 'b')], top='1 km'), '**Kilo** means 1,000. 1 kilometer is 1,000 meters.'),
        s('Draw 4 km', BM(*[[(1, '1,000 m', 'b')] * 2] * 2), 'Count in thousands: 1,000, 2,000, 3,000, **4,000**.'),
        s('Write it in a table', UNIT('km', 'm', ['1', '1,000'], ['4', '4,000']), '4 × 1,000 = 4,000. **4 km = 4,000 m**')],
        ('7 km = ? m', '7,000 m', '700 m'), use='a table and a map')], short='4 km in m'),
    Q('900 cm = 9 m', '9 m', [
    W('90 m', 'Divided by 10', 'Did **900 ÷ 10 = 90**. But 1 m is **100** cm, not 10 cm.', '100 cm make 1 m. Count the hundreds.', [
        s('Look at 1 m', BM([(1, '100 cm', 'b')], top='1 m'), 'Hold up a meter stick. It is **100** cm long.'),
        s('Make groups of 100 cm', BM(*[[(1, '100', 'b')] * 3] * 3), 'How many hundreds are in 900? Count: **9**.'),
        s('Write it in a table', UNIT('m', 'cm', ['1', '100'], ['9', '900']), '900 ÷ 100 = 9. **900 cm = 9 m**')],
        ('600 cm = ? m', '6 m', '60 m'), use='a meter stick')], short='900 cm in m'),
    Q('1.5 m is greater than 15 cm', '1.5 m', [
    W('15 cm', 'Did not look at the units', 'Compared 15 and 1.5 only. The units are not the same.', 'Change 1.5 m to cm first: 150 cm.', [
        s('Circle the units', E('15 ((cm))', '1.5 ((m))'), 'Are the units the same? (No) We cannot compare yet.'),
        s('Change 1.5 m to cm', BM([(2, '100 cm', 'b'), (1, '50 cm', 'y')], top='1.5 m'), '1 m is 100 cm. Half a meter is 50 cm. 1.5 m is **150 cm**.'),
        s('Compare in cm', LB(('15 cm', 15, 'y'), ('150 cm', 150, 'b')), '150 cm is greater than 15 cm. **1.5 m** is greater.')],
        ('Which is longer: 12 cm or 1.2 m?', '1.2 m', '12 cm'), use='a ruler and a meter stick')], short='15 cm or 1.5 m?')]

D['g5-calculate-with-metric-measures'] = [Q('3 packages of 440 g: 1.32 kg', '1.32 kg', [
    W('13.2 kg', 'Divided by 100', '**3 × 440 = 1,320** g is right. Then divided by 100. 1 kg is **1,000** g.', '1 kg = 1,000 g. 1,320 g is a little over 1 kg.', [
        s('Find all the grams', BM([(1, '440 g', 'b')] * 3, top='1,320 g'), '3 × 440 = 1,320 g. This part is right.'),
        s('Take out 1 kg', BM([(1000, '1,000 g', 'b'), (320, '320', 'y')], top='1,320 g'), '1,000 g is **1 kg**. How many full kg? Only 1.'),
        s('Write the kg', TB(['Ones', 'Tenths', 'Hundredths'], ['1.', '3', '2'], h=1, z=32, hi=[(1, None)]), '1,320 ÷ 1,000 = 1.32. The mass is **1.32 kg**.')],
        ('A box is 450 g. Find the mass of 3 boxes in kg.', '1.35 kg', '13.5 kg'), use='a 1 kg bag and a table'),
    W('1,320 kg', 'Did not change to kg', '**3 × 440 = 1,320** is in grams. The question asks for **kg**.', 'Change grams to kg: ÷ 1,000.', [
        s('Look at the unit', E('1,320 ((g))', '? ((kg))'), 'We have grams. We want kilograms. 1,320 kg is as heavy as a car!'),
        s('Find 1 kg in it', NL(0, 2000, 500, t=[(0, '0'), (1000, '1 kg'), (2000, '2 kg')], m=[(1320, '1,320 g', 'r')]), '1,000 g is **1 kg**. 1,320 g is between 1 kg and 2 kg.'),
        s('Divide by 1,000', UNIT('g', 'kg', ['1,000', '1'], ['1,320', '1.32']), '1,320 ÷ 1,000 = 1.32. The mass is **1.32 kg**.')],
        ('A bag is 620 g. Find the mass of 2 bags in kg.', '1.24 kg', '1,240 kg'), use='a 1 kg bag and a table')], short='The mass'),
    Q('296 cm − 1.75 m = 121 cm', '121 cm', [
    W('294.25 cm', 'Did not change m to cm', 'Took 1.75 from 296: **296 − 1.75 = 294.25**. But 1.75 is in **meters**.', 'Change 1.75 m to 175 cm first.', [
        s('Circle the units', E('296 ((cm))', '1.75 ((m))'), 'One is in cm and one is in m. Make them the same first.'),
        s('Change 1.75 m to cm', BM([(100, '100 cm', 'b'), (75, '75 cm', 'y')], top='1.75 m'), '1 m is 100 cm. 1.75 × 100 = **175** cm.'),
        s('Take away 175 cm', BM([(175, '175', 'n'), (121, '121', 'b')], top='296 cm'), '296 − 175 = 121. The piece is **121 cm** long.')],
        ('A rope is 384 cm. Cut off 1.5 m. How many cm are left?', '234 cm', '382.5 cm'), use='a meter stick and a ribbon')], short='The ribbon')]

MK = lambda n, **o: BM([(1, '5', 'b')] * n, [(1, '8', 'y')] * n, l=['miles', 'km'], **o)
D['g5-miles-and-kilometres'] = [Q('20 miles ≈ 32 km', '32', [
    W('23', 'Added 3', '5 and 8 are 3 apart, so they added 3: **20 + 3 = 23**. But **every** 5 miles gives 8 km.', 'Count the 5s in 20. Take as many 8s.', [
        s('Show 5 miles and 8 km', MK(1), '5 miles is about 8 km. Same distance, 2 names.'),
        s('Make 20 miles', MK(4), 'How many 5s make 20? **4**. So I need 4 eights too.'),
        s('Fill the table', TB(['miles', '5', '10', '15', '20'], ['km', '8', '16', '24', '32'], hi=[(None, 4)]), '4 × 8 = 32. 20 miles ≈ **32** km.')],
        ('Convert 10 miles to km.', '16 km', '13 km'), use='cubes in 2 colors'),
    W('160', 'Did not divide by 5', 'Did **20 × 8 = 160**. But 8 km is for **5** miles, not for 1 mile.', 'First 20 ÷ 5. Then × 8.', [
        s('Is 1 mile 8 km?', MK(1), '8 km is for **5** miles. It is not for 1 mile.'),
        s('Divide by 5', BM([(1, '5', 'b')] * 4, top='20 miles'), '20 ÷ 5 = **4** groups of 5 miles.'),
        s('Multiply by 8', MK(4), '4 groups of 8 km. 4 × 8 = 32. 20 miles ≈ **32** km.')],
        ('Convert 30 miles to km.', '48 km', '240 km'), use='cubes in 2 colors')], short='20 miles in km'),
    Q('72 km ≈ 45 miles', '45', [
    W('9', 'Stopped after dividing', 'Did **72 ÷ 8 = 9** and stopped. 9 is the number of groups, not the miles.', '9 groups. Each group is 5 miles.', [
        s('Count the groups of 8', BM([(1, '8', 'y')] * 9, top='72 km'), '72 ÷ 8 = 9. There are **9 groups** of 8 km.'),
        s('Say what 1 group is', MK(1), 'Each group of 8 km is **5 miles**, not 1 mile.'),
        s('Take 9 groups of 5', BM([(1, '5', 'b')] * 9, top='45 miles'), '9 × 5 = 45. 72 km ≈ **45** miles.')],
        ('Convert 40 km to miles.', '25 miles', '5 miles'), show=2, use='cubes in 2 colors')], short='72 km in miles')]

FT = lambda n, w, top: BM(*[[(1, w, 'b')] * (n // 2)] * 2, **({'top': top} if top else {}))
D['g5-convert-customary-units-of-length-inches-feet-yards-miles'] = [Q('8 feet = 96 inches', '96', [
    W('80', 'Used 10 inches', 'Did **8 × 10 = 80**. But 1 foot is **12** inches, not 10.', '1 foot = 12 inches.', [
        s('Look at 1 foot', RL(12, u='in'), 'Count on the ruler. 1 foot is **12** inches.'),
        s('Draw 8 feet', FT(8, '12', ''), '8 feet: 8 groups of 12 inches.'),
        s('Multiply', GM([10, 2], [8], [['80', '16']]), '80 + 16 = 96. 8 feet = **96** inches.')],
        ('5 feet = ? inches', '60', '50'), use='a 12-inch ruler'),
    W('20', 'Added 12', 'Added: **8 + 12 = 20**. But **every** foot has 12 inches.', 'Each foot is 12 inches. Take 8 of them.', [
        s('Put 2 rulers in a line', BM([(1, '12', 'b')] * 2, top='2 feet'), '1 foot is 12 inches. 2 feet is already **24** inches.'),
        s('Draw all 8 feet', FT(8, '12', ''), 'Every foot is 12 inches. That is **8 × 12**, not 8 + 12.'),
        s('Multiply', GM([10, 2], [8], [['80', '16']]), '80 + 16 = 96. 8 feet = **96** inches.')],
        ('6 feet = ? inches', '72', '18'), use='12-inch rulers')], short='8 feet in inches'),
    Q('24 feet = 8 yards', '8', [
    W('72', 'Multiplied by 3', 'Did **24 × 3 = 72**. A yard is longer than a foot, so we need **fewer** yards.', '3 feet make 1 yard. Divide by 3.', [
        s('Show 1 yard', BM([(3, '1 yard', 'y')], [(1, '1 foot', 'b')] * 3), '**3 feet** make 1 yard. A yard is longer.'),
        s('Make groups of 3 feet', A(4, 6, s=3, by='c', t='sq'), '24 feet. 3 feet in each group. How many groups? **8**'),
        s('Divide', UNIT('yards', 'feet', ['1', '3'], ['8', '24']), '24 ÷ 3 = 8. 24 feet = **8** yards.')],
        ('15 feet = ? yards', '5', '45'), use='24 cubes and a yardstick')], short='24 feet in yards')]

D['g5-convert-customary-units-of-weight-and-capacity'] = [Q('5 pounds = 80 ounces', '80', [
    W('35', 'Lost the ten in 16', 'Did 5 × 6 = 30, **5 × 1 = 5** and 30 + 5. But the 1 in 16 is 1 **ten**: 5 × 10 = 50.', '16 is 10 and 6. Multiply both by 5.', [
        s('Break apart 16', B(16), '16 is **1 ten** and 6 ones. The 1 means 10.'),
        s('Multiply both parts', GM([10, 6], [5], [['50', '30']]), '5 × 10 = **50**, not 5. And 5 × 6 = 30.'),
        s('Add the parts', BM([(1, '16', 'b')] * 5, top='80'), '50 + 30 = 80. 5 pounds = **80** ounces.')],
        ('4 pounds = ? ounces', '64', '28'), use=BLOCKS),
    W('21', 'Added 5 and 16', 'Added: **5 + 16 = 21**. But **every** pound has 16 ounces.', '5 pounds is 5 groups of 16.', [
        s('Draw 1 pound', BM([(1, '16 ounces', 'b')], top='1 pound'), '1 pound is 16 ounces. 2 pounds is already 32 ounces.'),
        s('Draw all 5 pounds', BM([(1, '16', 'b')] * 5, top='5 pounds'), '5 groups of 16. That is **5 × 16**, not 5 + 16.'),
        s('Multiply', GM([10, 6], [5], [['50', '30']]), '50 + 30 = 80. 5 pounds = **80** ounces.')],
        ('3 pounds = ? ounces', '48', '19'), use='a scale and food cans')], short='5 pounds in ounces'),
    Q('8 pints = 4 quarts', '4', [
    W('16', 'Multiplied by 2', 'Did **8 × 2 = 16**. A quart is bigger than a pint, so we need **fewer** quarts.', '2 pints fill 1 quart. Divide by 2.', [
        s('Show 1 quart', G(2, t='cup', w='1 quart'), '**2 pints** fill 1 quart.'),
        s('Make groups of 2 pints', G(2, 2, 2, 2, t='cup'), '8 pints in groups of 2. How many quarts? **4**'),
        s('Divide', UNIT('quarts', 'pints', ['1', '2'], ['4', '8']), '8 ÷ 2 = 4. 8 pints = **4** quarts.')],
        ('12 pints = ? quarts', '6', '24'), use='8 cups')], short='8 pints in quarts')]

# ================================================================ volume
SEVEN = VX((0, 0, 0, 2, 2, 1, 'y'), (0, 0, 1, 1, 1, 1, 'y'), (0, 1, 1, 2, 1, 1, 'y'), c=48)
D['g5-volume-counting-cubes'] = [Q('9 cubes in each layer, 2 layers: 18 cm³', '18', [
    W('11', 'Added 9 and 2', 'Added: **9 + 2 = 11**. 2 is how many **layers**, not 2 more cubes.', '2 layers of 9 cubes: 2 × 9.', [
        s('Build 1 layer', CU(3, 3, 1), 'This is 1 layer. How many cubes? **9**'),
        s('Put 1 more layer on it', CU(3, 3, 2, top=1), 'The new layer has **9** cubes too, not 2.'),
        s('Multiply', TB(['layers', 'in each', 'volume'], ['2', '9', '18 cm³'], h=1, z=28), '9 + 9 = 18. The volume is **18 cm³**.')],
        ('8 cubes in each layer. 3 layers. Volume?', '24 cm³', '11 cm³'), use=CUBES)], short='2 layers of 9'),
    Q('The solid with 1 hidden cube: 7 cm³', '7', [
    W('6', 'Missed the hidden cube', 'Counted only the 6 cubes we can see. 1 cube is **behind and under** the others.', 'Count each layer. Think of the hidden cube.', [
        s('Look at the solid', SEVEN, 'I can see 6 cubes. What holds up the cube at the back? (A **hidden** cube)'),
        s('Count each layer', MM((VX((0, 0, 0, 2, 2, 1, 'b')), 'bottom: 4'), (VX((0, 0, 0, 1, 1, 1, 'y'), (0, 1, 0, 2, 1, 1, 'y')), 'top: 3')), 'Take off the top layer. The bottom layer has **4** cubes.'),
        s('Add the layers', TB(['bottom', 'top', 'volume'], ['4', '3', '7 cm³'], h=1, z=28), '4 + 3 = 7. The volume is **7 cm³**.')],
        ('Build 2 layers of 2 by 2 cubes. Volume?', '8 cm³', '7 cm³'), use=CUBES),
    W('8', 'Counted the gap too', 'Did **2 × 2 × 2 = 8**, a full box. But 1 cube is **missing** on top.', 'The top layer has only 3 cubes.', [
        s('Find the gap', SEVEN, 'Is the top layer full? (No) Point to the gap.'),
        s('Compare with a full box', MM((CU(2, 2, 2), '8'), (VX((0, 0, 0, 2, 2, 1, 'y'), (0, 0, 1, 1, 1, 1, 'y'), (0, 1, 1, 2, 1, 1, 'y')), '1 less')), 'The full box has 8 cubes. Our solid has **1 less**.'),
        s('Write the volume', TB(['bottom', 'top', 'volume'], ['4', '3', '7 cm³'], h=1, z=28), '4 + 3 = 7. The volume is **7 cm³**.')],
        ('Build 2 layers of 4 cubes. Take 2 off the top. Volume?', '6 cm³', '8 cm³'), use=CUBES)], short='1 hidden cube')]

BOX6 = CU(5, 4, 6, lb=['5', '4', '6'])
D['g5-volume-of-a-cuboid'] = [Q('5 × 4 × 6 = 120 cm³', '120', [
    W('20', 'Used only 2 numbers', 'Did **5 × 4 = 20**. That is only the bottom layer.', 'Bottom layer 20. There are 6 layers.', [
        s('Build the bottom layer', CU(5, 4, 1, lb=['5', '4', '1']), '5 × 4 = 20 cubes in 1 layer.'),
        s('Count the layers', BOX6, 'The prism is 6 cm tall. That is **6 layers**.'),
        s('Multiply by the height', BM(*[[(1, '20', 'b')] * 3] * 2), '6 layers of 20. 20 × 6 = 120. The volume is **120 cm³**.')],
        ('A prism is 3 cm by 2 cm by 5 cm. Volume?', '30 cm³', '6 cm³'), use=CUBES),
    W('26', 'Added the height', 'Did **5 × 4 = 20**, then **20 + 6 = 26**. But 6 is 6 **layers**, not 6 more cubes.', '6 layers of 20: multiply, do not add.', [
        s('Build the bottom layer', CU(5, 4, 1, lb=['5', '4', '1']), '20 cubes in 1 layer.'),
        s('Put on 1 more layer', CU(5, 4, 2, top=1), 'How many more cubes? **20** more, not 1 more.'),
        s('Make 6 layers', BOX6, '6 layers of 20. 20 × 6 = 120. The volume is **120 cm³**.')],
        ('A prism is 4 cm by 3 cm by 5 cm. Volume?', '60 cm³', '17 cm³'), use=CUBES)], short='5 × 4 × 6'),
    Q('Classroom: 9 × 8 × 7 = 504 m³', '504', [
    W('24', 'Added the 3 numbers', 'Added: **7 + 8 + 9 = 24**. Volume is how many cubes **fill** the room.', 'Fill the floor. Then stack the layers.', [
        s('Fill the floor', CU(9, 8, 1, lb=['9', '8', '1']), '9 rows of 8 cubes: **72** cubes on the floor. More than 24 already.'),
        s('Stack 7 layers', CU(9, 8, 7, lb=['9', '8', '7']), 'The room is 7 m tall. That is **7** layers of 72.'),
        s('Multiply all 3', GM([70, 2], [7], [['490', '14']]), '72 × 7 = 490 + 14 = 504. The volume is **504 m³**.')],
        ('A room is 3 m tall, 4 m wide, 5 m long. Volume?', '60 m³', '12 m³'), use=CUBES)], short='The classroom')]

SA, SB = (0, 0, 0, 3, 2, 4, 'b'), (3, 0, 0, 2, 2, 2, 'y')
LOW, UP2 = (0, 0, 0, 5, 3, 2, 'b'), (0, 0, 2, 3, 3, 2, 'y')
ABT = lambda a, b, t: TB(['A', 'B', 'Total'], [a, b, t], h=1, z=30, hi=[(1, 2)])
D['g5-volume-of-composite-solids'] = [Q('A 24 + B 8 = 32 cm³', '32', [
    W('24', 'Found only A', 'Did **3 × 2 × 4 = 24** and stopped. B is part of the solid too.', 'Find A and B. Then add.', [
        s('Point to the 2 prisms', VX(SA, SB), 'A is blue. B is yellow. The solid is **both**.'),
        s('Find B', VX((0, 0, 0, 2, 2, 2, 'y'), c=44), 'B is 2 by 2 by 2. **2 × 2 × 2 = 8** cm³'),
        s('Add A and B', ABT('24', '8', '32'), '24 + 8 = 32. The volume is **32 cm³**.')],
        ('A is 20 cm³. B is 6 cm³. We join them. Total?', '26 cm³', '20 cm³'), use=CUBES),
    W('192', 'Multiplied A and B', 'A and B are right, but then did **24 × 8 = 192**. We put the 2 parts **together**.', 'Join means add: 24 + 8.', [
        s('Build A and B', MM((VX((0, 0, 0, 3, 2, 4, 'b')), 'A: 24'), (VX((0, 0, 0, 2, 2, 2, 'y')), 'B: 8')), '24 cubes here. 8 cubes here.'),
        s('Join them', VX(SA, SB), 'We push them together. Do we get new cubes? (No) We **add**.'),
        s('Write the total', ABT('24', '8', '32'), '24 + 8 = 32. The volume is **32 cm³**.')],
        ('A is 10 cm³. B is 4 cm³. We join them. Total?', '14 cm³', '40 cm³'), use=CUBES)], short='A and B'),
    Q('30 + 18 = 48 cm³', '48', [
    W('60', 'Found a full box', 'Did **5 × 3 × 4 = 60**. That fills the empty corner on top too.', 'Cut it in 2 prisms. Add them.', [
        s('Find the empty corner', VX(LOW, UP2), 'Is it a full box? (No) The top part is only **3** cm long, not 5.'),
        s('Cut it in 2 prisms', VX((0, 0, 0, 5, 3, 2, 'b'), (0, 0, 3, 3, 3, 2, 'y'), words=[(165, 56, '18'), (222, 150, '30')], pad=42), 'The bottom is **30** cm³. The top is **18** cm³.'),
        s('Add the 2 prisms', ABT('30', '18', '48'), '30 + 18 = 48. The volume is **48 cm³**.')],
        ('Build 4 by 2 by 1. Put 2 by 2 by 1 on one end. Volume?', '12 cm³', '16 cm³'), use=CUBES)], short='Split the solid')]


# ================================================================ the mean and graphs
MEAN = [4, 8, 9, 3]
TOW = lambda v, c='b': OB(*[(n, 'cube', c, '') for n in v], z=26)
D['g5-the-mean'] = [Q('The mean of 4, 8, 9 and 3 is 6', '6', [
    W('24', 'Did not divide', 'Added **4 + 8 + 9 + 3 = 24** and stopped. 24 is the total, not the mean.', 'Share the total: 24 ÷ 4.', [
        s('Build the 4 rows', TOW(MEAN), '4, 8, 9 and 3 cubes. 24 cubes in all.'),
        s('Make the rows equal', TOW([6] * 4, 'y'), 'Move cubes until all 4 rows are the same. How many in each? **6**'),
        s('Divide the total', BM([(1, '6', 'y')] * 4, top='24'), '**24 ÷ 4 = 6**. The mean is **6**.')],
        ('Find the mean of 2, 5 and 8.', '5', '15'), use='cubes'),
    W('12', 'Divided by 2', 'Did **24 ÷ 2 = 12**, always half. There are **4** numbers, so divide by 4.', 'Count the numbers. There are 4.', [
        s('Look at the rows', TOW(MEAN), 'The longest row is 9. Can the equal rows be 12? (No)'),
        s('Count the numbers', E('((4)) ((8)) ((9)) ((3))'), 'How many numbers? 1, 2, 3, **4**. We divide by 4.'),
        s('Share by 4', BM([(1, '6', 'y')] * 4, top='24'), '**24 ÷ 4 = 6**. The mean is **6**.')],
        ('Find the mean of 6, 1, 4 and 5.', '4', '8'), use='cubes')], short='4, 8, 9 and 3'),
    Q('4 numbers, mean 11: total 44', '44', [
    W('15', 'Added 4 and 11', 'Added: **4 + 11 = 15**. The mean 11 is the size of **each** equal share.', '4 equal shares of 11: 4 × 11.', [
        s('Draw 4 equal shares', BM([(1, '?', 'y')] * 4, top='total'), '4 numbers. The mean makes 4 equal shares.'),
        s('Put 11 in each share', BM([(1, '11', 'y')] * 4, top='total'), 'The mean is 11, so each share is **11**.'),
        s('Find the total', L(44, (0, 11, '11'), (11, 22, '11'), (22, 33, '11'), (33, 44, '11')), '4 × 11 = 44. The total is **44**.')],
        ('The mean of 5 numbers is 6. What is their total?', '30', '11'), use='cubes')], short='Find the total')]

XS = [('0', 0), ('1/4', 0), ('1/2', 1), ('3/4', 3), ('1', 1), ('1 1/4', 1), ('1 1/2', 1), ('1 3/4', 0), ('2', 0)]
D['g5-fraction-line-plots'] = [Q('3 bead strings are 3/4 inch long', '3', [
    W('7', "Counted all the X's", "Counted every X: 1 + 3 + 1 + 1 + 1. We want only the X's over **3/4**.", "Count only the X's over 3/4.", [
        s('Say what 1 X is', BG(*XS, g='dots'), "Each X is **1 bead string**. All 7 X's are all the strings."),
        s('Find 3/4 on the line', BG(*XS, g='dots', hi=3), 'Put your finger on **3/4**. Go straight up.'),
        s('Count that column', BG(*XS[2:5], g='dots', hi=1), "1, 2, 3 X's over 3/4. **3** strings are 3/4 inch long.")],
        ("X's: 1/4 has 2, 1/2 has 5, 1 has 1. How many are 1/2 inch?", '5', '8'), use='string cut to size'),
    W('4', 'Counted up to 3/4', "Counted the X's at 1/2 and 3/4: **1 + 3 = 4**. A string of 1/2 inch is shorter.", '1/2 is another length. Do not count it.', [
        s('Look at the 2 lengths', FR((2, 4, '1/2', 'y'), (3, 4, '3/4')), 'Is 1/2 inch the same as 3/4 inch? (No, it is shorter)'),
        s('Look at 1 column only', BG(*XS, g='dots', hi=3), "Cover the other X's with your hand. Look at **3/4** only."),
        s('Count that column', BG(*XS[2:5], g='dots', hi=1), "3 X's over 3/4. **3** strings are 3/4 inch long.")],
        ("X's: 1/4 has 2, 1/2 has 5, 1 has 1. How many are 1/2 inch?", '5', '7'), use='string cut to size'),
    W('1', 'Looked at another column', 'Read the column at 1/2 or at 1. Each of them has only 1 X.', 'Find 3/4: 3 small steps after 0.', [
        s('Count the fourths', NL(0, 1, .25, t=[(0, '0'), (.25, '1/4'), (.5, '1/2'), (.75, '3/4'), (1, '1')], j=[(0, .25, '1'), (.25, .5, '2'), (.5, .75, '3')]), '3 fourths from 0. This is **3/4**. It comes after 1/2.'),
        s('Go straight up', BG(*XS, g='dots', hi=3), 'Keep your finger on 3/4. Go straight up from there.'),
        s('Count that column', BG(*XS[2:5], g='dots', hi=1), "3 X's over 3/4. **3** strings are 3/4 inch long.")],
        ("X's: 1/4 has 2, 1/2 has 4, 3/4 has 6. How many are 3/4 inch?", '6', '4'), use='a ruler with fourths')])]

D['g5-the-first-quadrant'] = [Q('3 across and 5 up is (3, 5)', '(3, 5)', [
    W('(5, 3)', 'Swapped the 2 numbers', 'Wrote up first, then across. (5, 3) is 5 across and 3 up, another point.', 'Across first, then up.', [
        s('Go across 3', CO(6, 6, ar=[(0, 0, 3, 0)]), 'Start at 0. Go **across** 3. Write 3 first.'),
        s('Go up 5', CO(6, 6, ar=[(0, 0, 3, 0), (3, 0, 3, 5)], pt=[(3, 5, '', 'b')]), 'Now go **up** 5. Write 5 second.'),
        s('Compare the 2 points', CO(6, 6, pt=[(3, 5, '(3, 5)', 'b'), (5, 3, '(5, 3)', 'r')]), 'Two different points. 3 across and 5 up is **(3, 5)**.')],
        ('Write the coordinates: 2 across and 7 up.', '(2, 7)', '(7, 2)'), use='squared paper')], short='3 across, 5 up'),
    Q('On the y-axis, 6 up is (0, 6)', '(0, 6)', [
    W('(6, 0)', 'Put the 6 first', 'Put 6 in the **across** place. (6, 0) is on the x-axis, 6 across.', '0 across, then 6 up.', [
        s('Start at 0', CO(7, 7, pt=[(0, 0, '', 'y')]), 'The y-axis goes **up**. Do we go across? (No, 0 across)'),
        s('Go up 6', CO(7, 7, ar=[(0, 0, 0, 6)], pt=[(0, 6, '', 'b')]), '0 across, then **6 up**.'),
        s('Compare the 2 points', CO(7, 7, pt=[(0, 6, '(0, 6)', 'b'), (6, 0, '(6, 0)', 'r')]), 'The red point is on the x-axis. Ours is **(0, 6)**.')],
        ('A point is on the y-axis, 4 up. Write its coordinates.', '(0, 4)', '(4, 0)'), use='squared paper'),
    W('6', 'Wrote only 1 number', 'Wrote only how far up. A point needs **2** numbers: across and up.', 'Across is 0. Write the 0 too.', [
        s('Many points are 6 up', CO(7, 7, pt=[(0, 6, '', 'b'), (3, 6, '', 'y'), (5, 6, '', 'y')]), 'All these points are 6 up. 1 number is not enough.'),
        s('How far across?', CO(7, 7, pt=[(0, 6, '', 'b')], ar=[(0, 0, 0, 6)]), 'Our point is on the y-axis. It is **0** across.'),
        s('Write both numbers', TB(['across', 'up'], ['0', '6'], h=1, z=36), '0 across, 6 up. We write **(0, 6)**.')],
        ('A point is on the x-axis, 3 across. Write its coordinates.', '(3, 0)', '3'), use='squared paper')], short='On the y-axis')]

RIDE = [('0', 0), ('1', 4), ('2', 8), ('3', 8), ('4', 12), ('5', 16)]
BIKE = lambda **o: BG(*RIDE, g='line', step=4, max=20, **o)
D['g5-line-graphs'] = [Q('After 5 hours the bike has gone 16 km', '16', [
    W('4', 'Counted the squares', 'Counted 4 squares up. But 1 square is worth **4 km**, not 1 km.', 'Read the number on the scale: 16.', [
        s('Look at the scale', NL(0, 20, 4, j=[(0, 4, '+ 4'), (4, 8, '+ 4'), (8, 12, '+ 4'), (12, 16, '+ 4')]), 'The numbers go 0, 4, 8, 12, 16. Each square is **4 km**.'),
        s('Go up from 5', BIKE(hi=5), 'Find 5 hours. Go up to the line. Go left to the numbers.'),
        s('Read the number', TB(['squares', '1', '2', '3', '4'], ['km', '4', '8', '12', '16'], hi=[(None, 4)]), '4 squares of 4 km is 16. The bike has gone **16 km**.')],
        ('A graph goes up in 5s. A point is 3 squares up. What number?', '15', '3'), use='the graph and a ruler'),
    W('12', 'Read the wrong hour', 'Read the point at **4** hours. The question says after **5** hours.', 'Start at 5 on the bottom line.', [
        s('Find 5 on the bottom', NL(0, 5, 1, m=[(5, '5 hours', 'r')]), 'The bottom numbers are hours. Put your finger on **5**.'),
        s('Go straight up', BIKE(hi=5), 'Go straight up from 5 to the line. Then go left.'),
        s('Read the table', TB(['hours', '3', '4', '5'], ['km', '8', '12', '16'], hi=[(None, 3)]), '12 is for 4 hours. After 5 hours it is **16 km**.')],
        ('Hours 1, 2, 3 have 5, 9, 14 km. How far after 3 hours?', '14 km', '9 km'), use='the graph and a ruler'),
    W('20', 'Read the top number', 'Read **20**, the top of the scale. The line stops lower than 20.', 'Go left from the point, not to the top.', [
        s('Find the last point', BIKE(), 'Is the last point at the top of the graph? (No)'),
        s('Go left from the point', BIKE(hi=5), 'Hold a ruler flat at the point. What number is at the left? **16**'),
        s('Check on the scale', NL(0, 20, 4, m=[(16, 'bike', 'r')]), '16 is 1 step below 20. The bike has gone **16 km**.')],
        ('A scale goes up to 50. A point is level with 30. Its value?', '30', '50'), use='the graph and a ruler')])]

RH = dict(t='rhombus', c='y'); SQR = dict(t='square', sq=1)
D['g5-classify-two-dimensional-figures-in-a-hierarchy'] = [Q('All rhombuses are squares: False', 'False', [
    W('True', 'Looked at the sides only', 'Saw 4 equal sides on both and forgot the **angles**. A square needs 4 right angles too.', 'Check the angles: no right angles here.', [
        s('Check the sides', SH(dict(RH, l='4 equal sides'), dict(t='square', l='4 equal sides'), z=100), 'Both have 4 equal sides. Is that enough for a square? (No)'),
        s('Check the angles', SH(dict(RH, l='no right angles'), dict(SQR, l='4 right angles'), z=100), 'Put a paper corner on each angle. Does it fit?'),
        s('Say True or False', SH(dict(RH, l='not a square', ring=1), z=120), 'This is a rhombus, but not a square. So it is **False**.')],
        ('True or False? Every shape with 4 equal sides is a square.', 'False', 'True'), use='paper shapes and a paper corner'),
    W('Never a square', 'Said no rhombus is a square', 'False is right, but not for this reason. A square has 4 equal sides, so it **is** a rhombus too.', 'Some rhombuses are squares, not all.', [
        s('Say what a rhombus is', SH(dict(RH, l='rhombus')), 'A rhombus has **4 equal sides**.'),
        s('Check the square', SH(dict(SQR, l='4 equal sides')), 'Does a square have 4 equal sides? (Yes) So it is a rhombus too.'),
        s('Say it with some and all', SH(dict(RH, l='not a square'), dict(SQR, l='a square'), z=100), '**Some** rhombuses are squares. Not all. The answer is **False**.')],
        ('True or False? No rectangle is a square.', 'False', 'True'), use='paper shapes and a paper corner')], short='True or False?'),
    Q('A square must have 4 right angles', 'right', [
    W('acute', 'Mixed up the angle words', 'An acute angle is **smaller** than 90°. The corners of a square are exactly 90°.', 'Square corner = right angle = 90°.', [
        s('Look at the words', AN((45, 'acute'), (90, 'right')), 'Acute is small. A **right** angle is like the corner of a page.'),
        s('Check a square corner', SH(SQR), 'Put a paper corner on it. It fits at all 4 corners.'),
        s('Say the sentence', E('4 **right** angles'), 'A square must have 4 **right** angles.')],
        ('Look at a door. What kind of angles are at its corners?', 'right angles', 'acute angles'), show=0, use='a paper corner')], short='4 ____ angles')]

# ================================================================ expressions
D['g5-mental-calculations-and-estimation'] = [Q('57 + 35 = 92', '92', [
    W('82', 'Lost the new ten', 'Did **7 + 5 = 12** and 50 + 30 = 80, but added only the 2.', '12 ones is 1 ten and 2 ones.', [
        s('Add the tens', B((0, 8, 0)), '50 + 30 = **80**. Keep 80 in your head.'),
        s('Add the ones', F(7, 5), '7 + 5 = **12**. That is 1 full ten and 2 more.'),
        s('Put them together', L(92, (80, 90, '+ 10'), (90, 92, '+ 2')), '80 + 12 = 92. **57 + 35 = 92**')],
        ('46 + 38 =', '84', '74'), use=BLOCKS),
    W('812', 'Wrote 8 and 12', 'Did 5 + 3 = 8 and **7 + 5 = 12**, and wrote them side by side. But the 8 is 8 **tens**.', '80 and 12 more is 92, not 812.', [
        s('About how big is it?', NL(0, 100, 10, m=[(57, '57', 'b')]), '57 is about 60. 35 is about 40. The answer is about **100**, not 800.'),
        s('Make 80 and 12', B((0, 8, 12), r=1), '8 **tens** and 12 ones. 10 ones make 1 more ten.'),
        s('Exchange 10 ones', B(92, n={'t': 1}), '9 tens and 2 ones. **57 + 35 = 92**')],
        ('46 + 38 =', '84', '714'), use=BLOCKS),
    W('98', 'Went the wrong way', 'Did **60 + 35 = 95**. That added 3 too many. Then added 3 more, not took 3 away.', 'I added 3 too many. Take 3 away.', [
        s('Change 57 to 60', L(60, (57, 60, '+ 3')), '60 is easy. But it is **3 more** than 57.'),
        s('Add 35 to 60', L(95, (60, 90, '+ 30'), (90, 95, '+ 5')), '60 + 35 = 95. Is this too big or too small? (**Too big** by 3)'),
        s('Take the 3 away', L(92, (95, 92, '− 3')), '95 − 3 = 92. **57 + 35 = 92**')],
        ('48 + 26 =', '74', '78'), show=2, use='an empty number line')])]

D['g5-order-of-operations'] = [Q('25 + 9 × 13 = 142', '142', [
    W('442', 'Added first', 'Did **25 + 9 = 34**, then **34 × 13 = 442**. But × comes before +.', 'Do 9 × 13 first. Then add 25.', [
        s('Find the ×', E('25 + **9 × 13**'), 'There is no ( ). × comes before +. The **blue** part is first.'),
        s('Work out 9 × 13', GM([10, 3], [9], [['90', '27']]), '9 rows of 13. 90 + 27 = **117**'),
        s('Now add 25', BM([(25, '25', 'y'), (117, '117', 'b')], top='142'), '25 + 117 = 142. **25 + 9 × 13 = 142**')],
        ('20 + 5 × 4 =', '40', '100'), use='squared paper'),
    W('117', 'Forgot to add the 25', 'Did **9 × 13 = 117**, which is right, and stopped. The 25 is still there.', 'Circle both signs. Do both jobs.', [
        s('Count the jobs', E('25 ((+)) 9 ((×)) 13'), 'How many signs? **2** signs, so 2 jobs.'),
        s('Do the first job', GM([10, 3], [9], [['90', '27']]), '9 × 13 = 117. Is that the end? (No) There is still + 25.'),
        s('Do the second job', BM([(25, '25', 'y'), (117, '117', 'b')], top='142'), '25 + 117 = 142. The answer is **142**.')],
        ('30 + 6 × 7 =', '72', '42'), show=2, use='squared paper')], short='25 + 9 × 13'),
    Q('(5 + 5) × 5 = 50', '(5 + 5) × 5', [
    W('5 + (5 × 5)', 'Put ( ) around the ×', '× already comes first, so nothing changes: **5 + 25 = 30**. We need 50.', 'Put ( ) around what we do first: 5 + 5.', [
        s('Work it out with no ( )', BM([(5, '5', 'y'), (25, '25', 'b')], top='30'), '5 × 5 = 25 and 5 more is **30**. We need 50.'),
        s('Think of 50', A(5, 10, s=5, by='c'), '50 is 5 rows of **10**. And 10 is 5 + 5.'),
        s('Put ( ) around the 5 + 5', E('**(5 + 5)** × 5', '10 × 5 = **50**'), 'Now the + is first. **(5 + 5) × 5 = 50**')],
        ('Put ( ) in 2 + 3 × 4 to make 20.', '(2 + 3) × 4', '2 + (3 × 4)'), use='counters in rows')], short='Put ( ) to make 50')]

D['g5-evaluate-expressions-with-parentheses-brackets-and-braces'] = [Q('[(8 + 2) × 3] − 4 makes 26', '26', [
    W('10', 'Did 2 × 3 first', 'Did **2 × 3 = 6**, then 8 + 6 = 14 and **14 − 4 = 10**. But ( ) is first.', 'Start inside ( ): 8 + 2 = 10.', [
        s('Work in ( ) first', A(1, 10, s=8, by='c'), '8 blue and 2 yellow. 8 + 2 = **10**'),
        s('Now work in [ ]', A(3, 10, s=8, by='c'), 'All 10 are in each row. 3 rows: 10 × 3 = **30**'),
        s('Last, take away 4', A(3, 10, s=8, by='c', x=4), '30 − 4 = 26. The answer is **26**.')],
        ('[(4 + 3) × 2] − 5 = ?', '9', '5'), use='counters in 2 colors'),
    W('30', 'Forgot to take away 4', 'Did 8 + 2 = 10 and **10 × 3 = 30**, which is right. The − 4 is outside [ ] and still there.', 'After [ ], do what is outside: − 4.', [
        s('Work in ( ) and [ ]', A(3, 10, s=8, by='c'), '8 + 2 = 10. 10 × 3 = 30. This part is right.'),
        s('Look outside the [ ]', E('[30] ((−)) 4'), 'What is still there? **− 4**'),
        s('Take away 4', A(3, 10, s=8, by='c', x=4), '30 − 4 = 26. The answer is **26**.')],
        ('[(5 + 1) × 4] − 3 = ?', '21', '24'), use='counters in 2 colors')], short='[(8 + 2) × 3] − 4'),
    Q('{24 ÷ [2 × (1 + 2)]} + 5 makes 9', '9', [
    W('41', 'Divided by 2 first', 'Did 24 ÷ 2 = 12, then **12 × 3 = 36** and 36 + 5. But 2 × 3 is in [ ], so it is first.', 'Work out all of [ ] before you divide.', [
        s('Work in ( ) and [ ]', A(2, 3, s=1, by='c'), '1 + 2 = 3 in a row. 2 rows: 2 × 3 = **6**'),
        s('Now divide in { }', G(6, 6, 6, 6), '24 in groups of **6**. 24 ÷ 6 = **4** groups.'),
        s('Last, add 5', OB((4, 'c', 'b'), (5, 'c', 'y')), '4 + 5 = 9. The answer is **9**.')],
        ('{36 ÷ [3 × (1 + 2)]} + 2 = ?', '6', '38'), use='24 counters')], short='{24 ÷ [2 × (1 + 2)]} + 5')]

D['g5-write-and-interpret-numerical-expressions-words-to-expressions-expressions-to-words'] = [Q('Add 9 and 6, then multiply by 5', '5 × (9 + 6)', [
    W('5 × 9 + 6', 'Forgot the ( )', 'With no ( ), × is first: 45 + 6. Only the 9 is multiplied by 5, not the 6.', 'Put ( ) around what we do first: 9 + 6.', [
        s('Draw 9 and 6', A(1, 15, s=9, by='c'), 'First, add: 9 blue **and** 6 yellow.'),
        s('Make 5 rows of all of it', A(5, 15, s=9, by='c'), 'Multiply by 5: blue **and** yellow, 5 times.'),
        s('Write the ( )', E('5 × **(9 + 6)**'), '( ) says: do this first. **5 × (9 + 6)**')],
        ('Write it: add 4 and 3, then multiply by 2.', '2 × (4 + 3)', '2 × 4 + 3'), use='counters in 2 colors'),
    W('9 × 6 + 5', 'Swapped + and ×', 'Used × for add and + for multiply. **Add** is +. **Multiply** is ×.', 'Add 9 and 6 is 9 + 6. Then × 5.', [
        s('Match words and signs', TB(['add', '+'], ['multiply', '×'], z=30), 'Read the words. Point to the sign for each.'),
        s('Do the first job', A(1, 15, s=9, by='c'), '**Add** 9 and 6: 9 + 6. Put ( ) around it.'),
        s('Do the second job', E('5 × (9 + 6)'), 'Then **multiply** by 5: × 5. **5 × (9 + 6)**')],
        ('Write it: add 7 and 2, then multiply by 4.', '4 × (7 + 2)', '7 × 2 + 4'), use='counters in 2 colors')], short='Write an expression'),
    Q('2 × (3,456 + 128) is 2 times as large', '2 times', [
    W('2 more', 'Read × 2 as + 2', '2 × means **2 of the same**, not 2 more.', '2 × is the same amount 2 times.', [
        s('Draw 3,456 + 128', BM([(1, '3,456 + 128', 'b')]), 'This bar is 3,456 + 128. We do not work it out.'),
        s('Draw 2 × the bar', BM([(1, '3,456 + 128', 'b')], [(1, '3,456 + 128', 'b')]), '2 × means **2 bars** like this one.'),
        s('Compare', BM([(1, '1 bar', 'y'), (1, '', 'x')], [(1, '1 bar', 'b'), (1, '1 bar', 'b')]), '2 bars and 1 bar. It is **2 times** as large.')],
        ('How does 3 × (250 + 40) compare with 250 + 40?', '3 times as large', '3 more'), use='2 strips of paper')], short='Compare, do not work out')]

# ================================================================ rules and pairs
D['g5-1-step-function-machines'] = [Q('50 in, × 2, 100 out', '100', [
    W('52', 'Added 2', 'Added: **50 + 2 = 52**. The machine says **× 2**.', 'Read the sign: 50 × 2 is 50 + 50.', [
        s('Read the machine', MC('50', '× 2'), '50 goes in. What does the machine do? (**Times 2**)'),
        s('Make 2 groups of 50', BM([(1, '50', 'b')] * 2, top='?'), '50 × 2 has the same answer as 2 groups of 50.'),
        s('Write the output', MC('50', '× 2', out='100'), '50 + 50 = 100. The output is **100**.')],
        ('Input 30, rule × 3. Output?', '90', '33'), use='base-ten blocks and a box'),
    W('25', 'Divided by 2', 'Did **50 ÷ 2 = 25**, half of 50. × 2 makes it double.', '× 2 is double, not half.', [
        s('Circle the sign', E('50 ((×)) 2'), 'Times 2. Will the output be bigger or smaller than 50? (**Bigger**)'),
        s('Double 50', L(100, (0, 50, '50'), (50, 100, '50')), 'Jump 50, then 50 more.'),
        s('Write the output', MC('50', '× 2', out='100'), '50 × 2 = 100. The output is **100**.')],
        ('Input 40, rule × 2. Output?', '80', '20'), use='base-ten blocks and a box'),
    W('10', 'Lost the zero', 'Did **5 × 2 = 10**. But the 5 in 50 is 5 **tens**.', '5 tens × 2 is 10 tens. That is 100.', [
        s('Show 50', B(50), '50 is **5 tens**, not 5 ones.'),
        s('Double the tens', B((0, 10, 0)), '5 tens × 2 = **10 tens**. That is 1 hundred.'),
        s('Write the output', MC('50', '× 2', out='100'), '10 tens is 100. The output is **100**.')],
        ('Input 60, rule × 3. Output?', '180', '18'), use='base-ten blocks and a box')])]

M35 = ('3', '× 5', '+ 4')
D['g5-2-step-function-machines'] = [Q('3 in, × 5, + 4, 19 out', '19', [
    W('27', 'Did 5 + 4 first', 'Added **5 + 4 = 9**, then **3 × 9 = 27**. The 3 goes in the × 5 box first.', 'Follow the arrows, 1 box at a time.', [
        s('Go to the first box', MC(*M35, mid='?'), 'Put your finger on 3. Which box is next? (**× 5**)'),
        s('Do × 5', A(3, 5), '3 × 5 = **15**. Write 15 over the arrow.'),
        s('Go to the next box', MC(*M35, mid='15', out='19'), '15 + 4 = 19. The output is **19**.')],
        ('Input 2, then × 6, then + 3. Output?', '15', '18'), use='a finger on the arrows'),
    W('15', 'Stopped after 1 box', 'Did **3 × 5 = 15** and stopped. The + 4 box comes next.', '15 goes in the + 4 box too.', [
        s('Count the boxes', MC(*M35), 'How many yellow boxes? **2** boxes, so 2 jobs.'),
        s('Write the middle number', MC(*M35, mid='15'), '3 × 5 = 15. Is it out of the machine? (No, not yet)'),
        s('Do the last box', OB((15, 'c', 'b'), (4, 'c', 'y'), per=10), '15 + 4 = 19. The output is **19**.')],
        ('Input 4, then × 3, then + 5. Output?', '17', '12'), use='a finger on the arrows'),
    W('12', 'Added all the numbers', 'Added: **3 + 5 + 4 = 12**. The first box says **× 5**, not + 5.', 'Read the sign in each box.', [
        s('Read the signs', MC(*M35), 'The first box is **times** 5. The second box is **plus** 4.'),
        s('Do × 5', G(5, 5, 5), '3 groups of 5 is **15**, not 8.'),
        s('Do + 4', MC(*M35, mid='15', out='19'), '15 + 4 = 19. The output is **19**.')],
        ('Input 2, then × 7, then + 1. Output?', '15', '10'), use='counters')])]

XY = lambda j=None: TB(['x', '0', '2', '4', '6'], ['y', '0', '6', '12', '18'], z=30, hi=[(None, j)] if j else [])
D['g5-form-ordered-pairs-from-corresponding-terms'] = [Q('The second pair: x is 2, y is 6', '(2, 6)', [
    W('(6, 2)', 'Put y first', 'Wrote the y term first. In a pair, **x** comes first, then y.', 'x first, then y: (x, y).', [
        s('Put x over y', XY(), 'The x terms are on top. The y terms are below.'),
        s('Look at 1 column', XY(2), 'Read down: x is **2**, y is **6**.'),
        s('Write x, then y', CO(7, 7, ar=[(0, 0, 2, 0), (2, 0, 2, 6)], pt=[(2, 6, '(2, 6)', 'b')]), '2 across, then 6 up. The pair is **(2, 6)**.')],
        ('x: 0, 3, 6. y: 0, 9, 18. Write the second pair.', '(3, 9)', '(9, 3)'), use='a table and squared paper'),
    W('(0, 2)', 'Paired x with x', 'Took 0 and 2 from the same row. A pair needs 1 number from **x** and 1 from **y**.', 'Read down the column, not across.', [
        s('Look at the top row', TB(['x', '0', '2', '4', '6'], ['y', '0', '6', '12', '18'], z=30, hi=[(0, None)]), 'These are all x numbers. Can x and x make a pair? (No)'),
        s('Read down the columns', XY(2), 'Go **down**: 2 and 6 are in the same column.'),
        s('Write all the pairs', TB(['(0, 0)', '(2, 6)'], ['(4, 12)', '(6, 18)'], z=26), '1 pair for each column. The second pair is **(2, 6)**.')],
        ('x: 0, 5, 10. y: 0, 10, 20. Write the first pair.', '(0, 0)', '(0, 5)'), use='a table')], short='Write the pairs'),
    Q('(1, 3) (2, 6) (3, 9): y is 3 times x', '3 times', [
    W('2 times', 'Found how many more', 'Did **3 − 1 = 2** in the first pair. That is 2 **more**, not 2 times.', 'Times: how many x in y? Check all pairs.', [
        s('Look at (1, 3)', BM([(1, '1', 'b'), (2, '', 'x')], [(1, '1', 'y')] * 3), 'How many 1s make 3? **3**'),
        s('Look at (2, 6)', BM([(2, '2', 'b'), (4, '', 'x')], [(2, '2', 'y')] * 3), 'How many 2s make 6? **3** again.'),
        s('Check all the pairs', TB(['x', '1', '2', '3'], ['× 3', '3', '6', '9'], z=30), '3 × 3 = 9 too. Each y is **3 times** x.')],
        ('(1, 4) (2, 8) (3, 12). Each y is ? times x.', '4', '3'), use='cubes in 2 colors')], short='Each y is ? times x')]

SEQ = lambda hi=None: TB(['Add 4', '0', '4', '8', '12'], ['Add 8', '0', '8', '16', '24'], z=26, hi=[(None, hi)] if hi else [])
D['g5-generate-two-sequences-using-two-different-rules'] = [Q('Add 8 from 0: 0, 8, 16, 24', '0, 8, 16, 24', [
    W('8, 16, 24, 32', 'Did not start at 0', 'Started at 8. The first term is the **start**, 0. Then we add 8.', 'Write the 0 first. Then add 8.', [
        s('Write the start', TB(['1', '2', '3', '4'], ['0', '?', '?', '?'], h=1, z=30, hi=[(1, 0)]), 'It starts at 0. So term 1 is **0**.'),
        s('Jump 8 three times', L(24, (0, 8, '+ 8'), (8, 16, '+ 8'), (16, 24, '+ 8')), '4 terms need only **3** jumps.'),
        s('Write the 4 terms', TB(['1', '2', '3', '4'], ['0', '8', '16', '24'], h=1, z=30), 'The terms are **0, 8, 16, 24**.')],
        ('Add 5. Start at 0. Write 4 terms.', '0, 5, 10, 15', '5, 10, 15, 20'), use=NLT),
    W('0, 8, 12, 16', 'Changed to the other rule', 'Added 8 once, then added 4. Each row keeps its **own** rule.', 'The rule is + 8 every time.', [
        s('Look at the jumps', L(12, (0, 8, '+ 8'), (8, 12, '+ 4')), 'Are the 2 jumps the same? (No) The rule is add **8**.'),
        s('Make every jump 8', L(24, (0, 8, '+ 8'), (8, 16, '+ 8'), (16, 24, '+ 8')), 'Say it each time: add 8, add 8, add 8.'),
        s('Write the 4 terms', TB(['1', '2', '3', '4'], ['0', '8', '16', '24'], h=1, z=30), 'The terms are **0, 8, 16, 24**.')],
        ('A adds 3. B adds 6. Both start at 0. Write 4 terms of B.', '0, 6, 12, 18', '0, 6, 9, 12'), use=NLT)], short='Write the terms'),
    Q('Each Add 8 term is 2 times the Add 4 term', '2 times', [
    W('4 more', 'Checked only 1 column', 'Saw 4 and 8 and said 4 more. That is true only in that column.', 'Check every column: always 2 times.', [
        s('Look at column 2', SEQ(2), '8 is 4 more than 4. It is also 2 times 4. Which one is the rule?'),
        s('Look at column 3', SEQ(3), '16 is **8** more than 8, not 4 more. But 16 is **2 times** 8.'),
        s('Check column 4', BM([(1, '12', 'b'), (1, '', 'x')], [(1, '12', 'y'), (1, '12', 'y')]), '2 × 12 = 24. Each Add 8 term is **2 times** the Add 4 term.')],
        ('A: 0, 3, 6, 9. B: 0, 9, 18, 27. Each B term is ? the A term.', '3 times', '6 more'), use='the table')], short='Compare the terms')]

# ================================================================ big numbers
PVH = ['M', 'HTh', 'TTh', 'Th', 'H', 'T', 'O']
def BIG(*n, hi=None, z=26):
    """Whole numbers in one place value table, places from the left."""
    w = max(len(x) for x in n); return TB(PVH[7 - w:], *[list(x.rjust(w)) for x in n], h=1, z=z, hi=[(None, hi)] if hi is not None else [])
D['g5-compare-and-order-any-integers'] = [Q('3,218,000 < 3,281,000', '<', [
    W('>', 'Looked at the 8 in 3,218,000', 'Compared the **thousands**, 8 and 1. But the ten thousands come first: 1 and 8.', 'Start at the left. Stop at the first difference.', [
        s('Line up the digits', BIG('3218000', '3281000'), 'Start at the left. 3 and 3: same. 2 and 2: same.'),
        s('Find the first difference', BIG('3218000', '3281000', hi=2), 'Ten thousands: **1** and **8**. 1 is less. Stop here.'),
        s('Check on the line', NL(3200000, 3300000, 10000, t=[(3200000, '3,200,000'), (3300000, '3,300,000')], m=[(3218000, 'first', 'b'), (3281000, 'second', 'r')]), 'The first is on the left. **3,218,000 < 3,281,000**')],
        ('Write <, > or =. 5,316,000 ? 5,361,000', '<', '>'), use='a place value chart')], short='< or >?'),
    Q('Smallest to greatest: B, D, A, C', 'B, D, A, C', [
    W('B, A, C, D', 'Looked at first digits', 'Compared the first digits, 3, 3, 3 and 4. But 432,110 has only **6** digits.', 'Count the digits first.', [
        s('Count the digits', TB(['A', '7 digits'], ['B', '6 digits'], ['C', '7 digits'], ['D', '6 digits'], z=26), 'More digits is a bigger number. B and D are smaller.'),
        s('Order the 6-digit ones', BIG('342110', '432110', hi=0), 'B starts with 3. D starts with 4. **B**, then **D**.'),
        s('Order the 7-digit ones', BIG('3402110', '3420011', hi=2), 'Ten thousands: 0 and 2. A, then C. The order is **B, D, A, C**.')],
        ('Smallest first: A 52,000  B 510,000  C 6,100', 'C, A, B', 'A, B, C'), show=0, use='a place value chart'),
    W('C, A, D, B', 'Greatest number first', 'The comparing is right, but the order is from greatest to smallest.', 'Read the question: smallest first.', [
        s('Circle the first word', E('((smallest)) to greatest'), 'Which number do we write first? (The **smallest**)'),
        s('Put them on a line', NL(0, 4000000, 1000000, t=[(0, '0'), (2000000, '2 million'), (4000000, '4 million')], m=[(342110, 'B, D', 'b'), (3410000, 'A, C', 'r')]), 'B and D are small. A and C are more than 3 million.'),
        s('Start with the smallest', TB(['B', '342,110'], ['D', '432,110'], ['A', '3,402,110'], ['C', '3,420,011'], z=26), 'Read from the top. **B, D, A, C**')],
        ('Smallest first: A 4,500  B 5,400  C 4,050', 'C, A, B', 'B, A, C'), show=2, use='number cards')], short='Put them in order')]

def RD(a, b, x, w):
    """x on a line from a to b with the midpoint."""
    m = (a + b) // 2; return NL(a, b, (b - a) // 10, t=[(a, f(a)), (m, f(m)), (b, f(b))], m=[(x, w, 'r')])
R34 = RD(34000, 35000, 34682, '34,682')
D['g5-round-any-integer'] = [Q('34,682 to nearest 1,000: 35,000', '35,000', [
    W('34,000', 'Always rounded down', 'Kept the 34. But 682 is **more than half** of 1,000.', 'Hundreds digit 6: round up.', [
        s('Find the 2 thousands', L(35000, (34000, 35000, '+ 1,000')), '34,682 is between **34,000** and **35,000**.'),
        s('Find the midpoint', R34, 'The midpoint is 34,500. 34,682 is past it.'),
        s('Look at the hundreds', BIG('34682', hi=2, z=34), '6 is 5 or more, so round up. **35,000**')],
        ('27,814 to the nearest 1,000?', '28,000', '27,000'), use=NLT)], short='To the nearest 1,000'),
    Q('To nearest 10,000: 30,000', '30,000', [
    W('35,000', 'Rounded to 1,000 again', 'Rounded to the nearest 1,000. Here we need the nearest **10,000**.', 'Count in 10,000s: 30,000 or 40,000.', [
        s('Count in 10,000s', NL(0, 50000, 10000, m=[(34682, '34,682', 'r')]), '10,000, 20,000, 30,000 ... Is 35,000 in this count? (No)'),
        s('Find the midpoint', RD(30000, 40000, 34682, '34,682'), 'The midpoint is 35,000. 34,682 is **before** it.'),
        s('Look at the thousands', BIG('34682', hi=1, z=34), '4 is less than 5, so round down. **30,000**')],
        ('62,913 to the nearest 10,000?', '60,000', '63,000'), use=NLT),
    W('40,000', 'Rounded 2 times', 'Rounded to 35,000 first. Then rounded 35,000 up to 40,000.', 'Go back to 34,682. Round 1 time.', [
        s('Start from 34,682', E('((34,682))', '35,000'), 'Always start from the **first** number, not from 35,000.'),
        s('Find the midpoint', RD(30000, 40000, 34682, '34,682'), '34,682 is **before** 35,000. It is nearer to 30,000.'),
        s('Look at the thousands', BIG('34682', hi=1, z=34), '4 is less than 5, so round down. **30,000**')],
        ('74,806 to the nearest 10,000?', '70,000', '80,000'), use=NLT)], short='To the nearest 10,000'),
    Q('4,712,300: 5,000,000', '5,000,000', [
    W('4,000,000', 'Kept the 4', 'Kept the 4 and wrote zeros. But 4,712,300 is past the midpoint.', 'Hundred thousands digit 7: round up.', [
        s('Find the 2 millions', L(5000000, (4000000, 5000000, '+ 1 million')), 'It is between 4 million and 5 million.'),
        s('Find the midpoint', NL(4000000, 5000000, 100000, t=[(4000000, '4,000,000'), (4500000, '4,500,000'), (5000000, '5,000,000')], m=[(4712300, '4,712,300', 'r')]), 'The midpoint is 4,500,000. Our number is **past** it.'),
        s('Look at the next digit', BIG('4712300', hi=1), 'Hundred thousands: 7. Round up. **5,000,000**')],
        ('6,830,000 to the nearest million?', '7,000,000', '6,000,000'), use=NLT)], short='To the nearest million')]
