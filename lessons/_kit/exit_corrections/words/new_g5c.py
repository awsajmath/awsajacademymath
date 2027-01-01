"""Grade 5: the exit questions that changed in the goal check, batch g5c."""
from kit import *
import g5_2

D = {}
BARS, STRIP, CUBES = 'fraction strips', 'a strip of paper', 'cubes in 2 colors'
s = lambda h, p, t: S(h, p, f'“{t}”')

# ---- 1/5 ÷ 4
D['g5-divide-a-fraction-by-an-integer'] = [g5_2.D['g5-divide-a-fraction-by-an-integer'][0], Q('1/5 ÷ 4 = 1/20', '1/20', [
    W('1/9', 'Added 5 and 4', 'Did **5 + 4 = 9** for the bottom number. But each of the 5 parts is cut in 4, so we multiply.', '5 parts, 4 small parts in each: 5 × 4.', [
        s('Show 1/5', FR((1, 5, '1/5')), 'The bar has 5 equal parts. 1 part is blue.'),
        s('Cut each fifth in 4', FR((1, 5, '1/5'), (4, 20, '4/20', 'y')), 'Each fifth has 4 small parts. The whole has **5 × 4 = 20**.'),
        s('Take 1 small part', FR((1, 5, '1/5'), (1, 20, '1/20', 'y')), 'One share is 1 small part of 20. **1/5 ÷ 4 = 1/20**')],
        ('1/6 ÷ 2 =', '1/12', '1/8'), use=BARS)], short='1/5 ÷ 4')]

# ---- half of 1 3/4 cups
D['g5-mixed-questions-with-fractions'] = [g5_2.D['g5-mixed-questions-with-fractions'][0], Q('1/2 of 1 3/4 cups = 7/8 cup', '7/8 cup', [
    W('1 1/4 cups', 'Took away 1/2 cup', 'Did **1 3/4 − 1/2 = 1 1/4**. That takes away half a **cup**, not half of the recipe.', 'Half **of** the recipe: × 1/2.', [
        s('Read the story again', E('1/2 **of** the recipe'), 'Is it 1/2 of a cup, or 1/2 **of** all the milk? (All the milk)'),
        s('Share the milk in 2', BM([(7, '1 3/4')], [(3.5, '?', 'b'), (3.5, '?')]), '2 equal parts. Mona needs **1** part. That is 1/2 × 1 3/4.'),
        s('Find the half', FR((7, 4, '7/4'), (7, 8, '7/8', 'y'), w=2), '1 3/4 is 7/4. Half of each fourth is 1 eighth: **7/8 cup**.')],
        ('Oil: 1 1/4 cups. Make 1/2 of the recipe. How much oil?', '5/8 cup', '3/4 cup'), use='fraction strips')], short='Half of the recipe')]

# ---- 3/7 of an amount is 36
def SEV(a, b='', top='?'): return BM([(1, a, 'b')] * 3 + [(1, b)] * 4, top=top)
D['g5-fraction-of-an-amount-find-the-whole'] = [Q('3/7 of an amount is 36. The whole is 84', '12; 84', [
    W('252', 'Multiplied 36 by 7', 'Did **36 × 7 = 252**. But 36 is **3** parts, not 1 part.', '36 is 3 parts. Find 1 part first.', [
        s('Look at the 36', BM([(3, '36', 'b')] + [(1, '')] * 4, top='?'), 'How many parts make 36? (**3**)'),
        s('Find 1 part', SEV('12'), 'Share 36 in 3 parts: **36 ÷ 3 = 12**.'),
        s('Find all 7 parts', SEV('12', '12', '84'), 'All 7 parts are 12. 7 × 12 = 84. The whole is **84**.')],
        ('2/5 of an amount is 20. Find the whole.', '50', '100'), use=STRIP),
    W('48', 'Counted the empty parts', 'Found 1 part, 12. Then counted only the 4 empty parts: **4 × 12 = 48**.', 'Count all 7 parts, with the blue ones.', [
        s('Look at the ?', SEV('12'), 'The ? is over the **whole** bar: the blue parts and the empty parts.'),
        s('Fill and count', BM([(1, '12', 'b')] * 3 + [(1, '12', 'y')] * 4, top='?'), 'How many parts of 12? 3 blue and 4 yellow: **7**.'),
        s('Find all 7 parts', BM([(7, '84', 'b')], [(1, '12')] * 7), '7 × 12 = 84. The whole is **84**.')],
        ('2/5 of an amount is 20. Find the whole.', '50', '30'), use=STRIP),
    W('One part is 9', 'Counted 4 parts for 36', 'Did **36 ÷ 4 = 9**. The 4 empty parts are not in the 36.', '36 is the 3 blue parts.', [
        s('Read the fraction', FR((3, 7, '3/7')), 'The top number is **3**. So 3 parts are 36.'),
        s('Share 36 in the 3 parts', SEV('12'), 'Only the blue parts make 36. **36 ÷ 3 = 12**'),
        s('Find all 7 parts', SEV('12', '12', '84'), 'One part is **12**. 7 × 12 = 84, so the whole is **84**.')],
        ('2/5 of an amount is 30. Find 1 part.', '15', '10'), use=STRIP)])]

# ---- the length of a book, the capacity of a fish tank
JOB = lambda i: TB(['how long', 'cm, m'], ['how heavy', 'g, kg'], ['how much it holds', 'mL, L'], hi=[(i, None)])
D['g5-metric-measures'] = [Q('Length of a book: cm. A fish tank holds: L', 'cm; L', [
    W('kg for the tank', 'Thought of how heavy it is', 'kg tells how **heavy** the tank is. Capacity is how much it **holds**.', 'Capacity = how much it holds.', [
        s('Show the capacity', JG((750, 1000, 'a tank')), 'We fill it with water. Capacity is how much it can **hold**.'),
        s('Match the unit to the job', JOB(2), 'Which units tell how much it holds? **mL and L**'),
        s('Pick the big one', TB(['a spoon', '5 mL'], ['a big bottle', '1 L'], ['a fish tank', 'many L'], hi=[(2, None)]), 'A fish tank holds many bottles of water. The unit is **L**.')],
        ('Best unit for the capacity of a bathtub: L, kg or m?', 'L', 'kg'), use='a 1 liter bottle and water'),
    W('mL for the tank', 'Picked a unit too small', 'Knows mL is for capacity. But 1 mL is a few drops. A tank holds much more.', 'Big things that hold water: L.', [
        s('Show 5 mL', TB(['a spoon', '5 mL']), 'A small spoon holds **5 mL**. Is a fish tank like a spoon? (No)'),
        s('Show 1 liter', JG((1000, 1000, '1 liter', 250)), 'This holds 1,000 mL. That is **1 liter**.'),
        s('Think of the tank', JG((1000, 1000, '1 L'), (1000, 1000, '1 L'), (1000, 1000, '1 L'), (1000, 1000, '1 L')), 'We pour in many of these to fill the tank. The unit is **L**.')],
        ('Best unit for the capacity of a bucket: mL or L?', 'L', 'mL'), use='a spoon and a 1 liter bottle'),
    W('m for the book', 'Picked a unit too big', 'Knows m is for length. But 1 meter is about 1 big step. A book is much shorter.', 'A book is shorter than 1 m: cm.', [
        s('Show 1 meter', LB(('1 m', 100, 'y', '100 cm'), ('book', 30, 'b')), '1 m is 100 cm. Is the book as long as 1 m? (No)'),
        s('Measure a book', NL(0, 30, 5, j=[(0, 30, 'book')]), 'This book is about 30 cm long.'),
        s('Pick the unit', TB(['a big step', '1 m'], ['a book', '30 cm'], hi=[(1, None)]), 'A book is shorter than 1 m. The best unit is **cm**.')],
        ('Best unit for the length of a spoon: cm or m?', 'cm', 'm'), use='a ruler, a meter stick and a book')])]

# ---- ratio to fraction, fraction to ratio
def TW(a, b, x, y, t='', num=0): return BM([(1, str(i + 1) if num else '', x if i < a else y) for i in range(a + b)], **({'top': t} if t else {}))
RW = lambda t='': TW(5, 3, 'r', 'w', t)
D['g5-ratio-and-fractions'] = [Q('Blue is 3/10. red : white = 5 : 3', '3/10; 5 : 3', [
    W('3/7', 'Used green as the whole', 'Wrote blue over green. The 7 is only the green parts, not all the parts.', 'The bottom is all the parts: 3 + 7.', [
        s('Draw the parts', TW(3, 7, 'b', 'g'), '3 blue parts and 7 green parts.'),
        s('Count all the parts', TW(3, 7, 'b', 'g', '10 parts', 1), '3 + 7 = **10** parts. This is the bottom number.'),
        s('Shade the blue', FR((3, 10, '3/10')), '3 of the 10 parts are blue: **3/10**. And red : white = **5 : 3**.')],
        ('red : blue = 1 : 5. What fraction is red?', '1/6', '1/5'), use=CUBES),
    W('5 : 8', 'Used the whole for white', 'Wrote 5 : 8. The 8 is **all** the cars. The ratio asks for red and white.', 'White is the rest: 8 − 5 = 3.', [
        s('Draw the 8 parts', RW('8 parts'), '5/8 are red. The 8 is **all** the parts.'),
        s('Count the white parts', RW(), 'How many parts are white? **8 − 5 = 3**'),
        s('Write red, then white', TB(['red', 'white'], ['5', '3'], h=1, z=30), 'red : white = **5 : 3**. And blue is **3/10**.')],
        ('2/5 of the cars are red. The rest are white. red : white = ?', '2 : 3', '2 : 5'), use=CUBES),
    W('3 : 5', 'Wrote white first', 'Found 5 red and 3 white, but wrote white first. The question says **red** first.', 'Red is named first, so 5 is first.', [
        s('Look at the parts', RW(), '5 parts are red. 3 parts are white.'),
        s('Match the words and numbers', TB(['red', 'white'], ['5', '3'], h=1, z=30, hi=[(1, 0)]), 'Which color is named first? Red. So **5** goes first.'),
        s('Write the ratio', E('red : white', '**5 : 3**'), 'red to white is **5 : 3**. And blue is **3/10**.')],
        ('1/4 of the cars are red. The rest are white. red : white = ?', '1 : 3', '3 : 1'), use=CUBES)])]

# ---- 35 miles in km
MK = lambda n, **o: BM([(1, '5', 'b')] * n, [(1, '8', 'y')] * n, l=['miles', 'km'], **o)
D['g5-miles-and-kilometres'] = [Q('35 miles ≈ 56 km', '56', [
    W('38', 'Added 3', '5 and 8 are 3 apart, so they added 3: **35 + 3 = 38**. But **every** 5 miles gives 8 km.', 'Count the 5s in 35. Take as many 8s.', [
        s('Show 5 miles and 8 km', MK(1), '5 miles is about 8 km. Same distance, 2 names.'),
        s('Make 35 miles', MK(7), 'How many 5s make 35? (**7**) So I need 7 eights too.'),
        s('Multiply', E('7 × 5 = 35 miles', '7 × 8 = **56** km'), '7 × 8 = 56. 35 miles ≈ **56** km.')],
        ('Convert 10 miles to km.', '16 km', '13 km'), use='cubes in 2 colors'),
    W('280', 'Did not divide by 5', 'Did **35 × 8 = 280**. But 8 km is for **5** miles, not for 1 mile.', 'First 35 ÷ 5. Then × 8.', [
        s('Is 1 mile 8 km?', MK(1), '8 km is for **5** miles. It is not for 1 mile.'),
        s('Divide by 5', BM([(1, '5', 'b')] * 7, top='35 miles'), '35 ÷ 5 = **7** groups of 5 miles.'),
        s('Multiply by 8', MK(7), '7 groups of 8 km. 7 × 8 = 56. 35 miles ≈ **56** km.')],
        ('Convert 30 miles to km.', '48 km', '240 km'), use='cubes in 2 colors')], short='35 miles in km'), g5_2.D['g5-miles-and-kilometres'][1]]
