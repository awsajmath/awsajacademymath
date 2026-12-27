"""Grade 4: exits that changed so that they ask the whole goal (goal_match, batch g4b)."""
from kit import *
import g4_1, g4_4

D = {}
P = g4_1.P
CARDS = 'digit cards on a place value chart'

_d = g4_1.D['g4-divide-by-10-100-and-1000'][0]['wrong']
D['g4-divide-by-10-100-and-1000'] = [Q('4,700 ÷ 100 = 47 and 29,000 ÷ 1,000 = 29', '47 and 29', [
    _d[0],
    W('290', 'Moved only 2 places', 'Moved the digits 2 places: **29,000 ÷ 100 = 290**. ÷ 1,000 is 3 places.', '÷ 1,000: every digit moves 3 places right.', [
        S('Write 29,000', P('29000'), '“2 ten thousands and 9 thousands. ÷ 1,000: how many places?” (3)'),
        S('Move 1 place, 3 times', P('29000', ' 2900', '  290', '   29'), '“÷ 10: 2,900. ÷ 10: 290. ÷ 10: 29. That is **3** places.”'),
        S('Count the thousands', TB(['1,000', '1 thousand'], ['20,000', '20 thousands'], ['29,000', '29 thousands'], hi=[(2, None)]), '“There are 29 thousands in 29,000. **29,000 ÷ 1,000 = 29**”')],
        ('36,000 ÷ 1,000 =', '36', '360'), use=CARDS),
    _d[2]])]

_s = g4_4.D['g4-square-numbers']
D['g4-square-numbers'] = [Q('81 is the square number: 9 × 9 = 9²', '81 = 9 × 9 = 9²', [
    W('72', 'Used 2 different numbers', '72 is in the times tables: **8 × 9 = 72**. But 8 and 9 are not the same number.', 'A square number: the same number 2 times.', [
        S('Make 8 rows of 9', A(8, 9, sq=1, lb=1), '“This is 72. Are the 2 sides the same?” (No: 8 and 9)'),
        S('Add 1 more row', A(9, 9, sq=1, lb=1), '“Now it is 9 rows of 9. The sides are the **same**. It is a square.”'),
        S('Write it', E('81 = 9 × 9', '81 = **9²**'), '“9 times itself is 81. **81 is a square number.**”')],
        ('Which is a square number, 42 or 49?', '49 = 7 × 7', '42'), use='squared paper'),
    _s[0]['wrong'][0]], short='72 or 81?'), _s[1]]
