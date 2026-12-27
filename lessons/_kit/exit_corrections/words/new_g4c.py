"""Grade 4, batch g4c of goal_match: the wrong answers of the changed exit tickets."""
from kit import *
import g4_2, g4_3
from g4_2 import s, bar2, FB, STR

D = {}

# ---------------------------------------------------------------- compare and order
_c = g4_2.D['g4-compare-and-order-fractions-greater-than-1'][0]
D['g4-compare-and-order-fractions-greater-than-1'] = [Q('5/2 > 9/4. In order: 1 5/6, 2 3/8, 3 1/4', '> ; 1 5/6, 2 3/8, 3 1/4', [
    _c['wrong'][0],
    W('3 1/4 first', 'Ordered by the fractions', 'Looked only at 1/4, 3/8 and 5/6. The wholes come first: 3, 2 and 1.', 'Compare the wholes first.', [
        s('Draw the 3 numbers', FR((13, 4, '3 1/4'), (11, 6, '1 5/6', 'y'), (19, 8, '2 3/8', 'g')), 'Count the full bars in each: 3, 1 and 2.'),
        s('Look at the wholes', TB(['3 1/4', '3 wholes'], ['1 5/6', '1 whole'], ['2 3/8', '2 wholes'], hi=[(None, 1)]), 'Which has the fewest wholes? **1 5/6**.'),
        s('Put them in order', FR((11, 6, '1 5/6', 'y'), (19, 8, '2 3/8', 'g'), (13, 4, '3 1/4')), 'Smallest first: **1 5/6, 2 3/8, 3 1/4**')],
        ('Order 4 1/8, 2 3/4, 3 1/2. Smallest first.', '2 3/4, 3 1/2, 4 1/8', '4 1/8, 3 1/2, 2 3/4'), use=STR),
    W('3 1/4, 2 3/8, 1 5/6', 'Started with the greatest', 'The order is from greatest to smallest. The words say smallest first.', 'Read the arrow: smallest to greatest.', [
        s('Read the words', E('smallest → greatest'), 'Where do we start? With the **smallest**.'),
        s('Find them on a line', NL(0, 4, 1, m=[(11 / 6, '1 5/6', 'r'), (2.375, '2 3/8', 'b'), (3.25, '3 1/4', 'b')]), 'The smallest is nearest to 0: **1 5/6**.'),
        s('Read from left to right', FR((11, 6, '1 5/6', 'y'), (19, 8, '2 3/8', 'g'), (13, 4, '3 1/4')), 'The bars get longer: **1 5/6, 2 3/8, 3 1/4**')],
        ('Order 2 3/4, 4 1/8, 3 1/2. Smallest first.', '2 3/4, 3 1/2, 4 1/8', '4 1/8, 3 1/2, 2 3/4'), use=STR)])]

# ---------------------------------------------------------------- add a whole number
D['g4-add-to-a-mixed-number'] = [Q('3 4/7 + 5 = 8 4/7', '8 4/7', [
    W('3 9/7', 'Added 5 to the top', 'Added the 5 to the 4 sevenths: 4 + 5 = 9. But 5 is 5 wholes, not 5 sevenths.', '5 is wholes. Add it to the 3 wholes.', [
        s('Show 3 4/7', FB(7, (25, 'b')), '**3** full bars and 4 sevenths.'),
        s('What is 5?', FR((5, 1, '5'), (5, 7, '5/7', 'y')), 'Is 5 the same as 5 sevenths?|No. 5 is **5 wholes**'),
        s('Add the wholes', PW('8 4/7', 8, '4/7', hi=0), '3 + 5 = 8 wholes. The 4 sevenths stay. **3 4/7 + 5 = 8 4/7**')],
        ('2 1/5 + 3 =', '5 1/5', '2 4/5'), use=STR),
    W('8', 'Forgot the 4/7', 'Added the wholes, 3 + 5 = 8, and left out the 4 sevenths.', 'Write the 4/7 next to the 8.', [
        s('Show 3 4/7', FB(7, (25, 'b')), 'Is it only 3 full bars?|No. There are **4 sevenths** too'),
        s('Break it apart', PW('3 4/7', 3, '4/7', hi=1), '3 4/7 is 3 and **4/7**. Keep both parts.'),
        s('Put the parts together', PW('8 4/7', 8, '4/7', hi=1), '3 + 5 = 8, and the 4 sevenths stay. **3 4/7 + 5 = 8 4/7**')],
        ('2 1/5 + 3 =', '5 1/5', '5'), use=STR)], short='3 4/7 + 5'),
    g4_2.D['g4-add-to-a-mixed-number'][1]]

# ---------------------------------------------------------------- 4 digits by 2 digits
D['g4-multiply-a-4-digit-number-by-a-2-digit-number'] = [Q('1,243 × 23 = 28,589', '28,589', [
    W('6,215', 'Forgot the 0', 'Multiplied by 2, not by 20: **1,243 × 2 = 2,486**. Then **3,729 + 2,486 = 6,215**.', 'The 2 in 23 is 20. Write the 0 first.', [
        S('Break apart 23', PW(23, 20, 3, hi=0), '“The 2 in 23 is in the tens. It is **20**, not 2.”'),
        S('Multiply by 3 and by 20', TB(['1,243 × 3', '3,729'], ['1,243 × 20', '24,860'], z=26, hi=[(1, None)]), '“For × 20, I write a **0** first. Then 1,243 × 2.”'),
        S('Add the 2 rows', C(' 3729', '24860', '+', ans='28589'), '“3,729 + 24,860 = 28,589. The answer is **28,589**.”')],
        ('1,213 × 31 =', '37,603', '4,852'), use='squared paper'),
    W('24,860', 'Multiplied only by 20', 'Did **1,243 × 20 = 24,860** and stopped. 3 more groups of 1,243 are missing.', '23 groups is 20 groups and 3 more groups.', [
        S('Break apart 23', PW(23, 20, 3, hi=1), '“23 groups: 20 groups and **3** more groups.”'),
        S('Multiply every part', GM(['1,000', 200, 40, 3], [20, 3], [['20,000', '4,000', '800', '60'], ['3,000', '600', '120', '9']]), '“Top row: 24,860. Bottom row: **3,729**. I need both.”'),
        S('Add the 2 rows', C(' 3729', '24860', '+', ans='28589'), '“3,729 + 24,860 = 28,589. The answer is **28,589**.”')],
        ('1,213 × 31 =', '37,603', '36,390'), use='squared paper'),
    W('28,489', 'Forgot the new hundred', 'In the ones row, 4 tens × 3 = 12 tens. They wrote 2 and forgot the 1 hundred: 3,629.', '12 tens is 1 hundred and 2 tens.', [
        S('Multiply the tens', C('1243', '   3', '×', hi=2, ans='  29'), '“4 tens × 3 = **12 tens**. I write 2.”'),
        S('Write the new hundred', C('1243', '   3', '×', top={1: '1'}, hi=1, ans=' 729'), '“2 hundreds × 3 = 6 hundreds. Add the new one: **7** hundreds.”'),
        S('Add the 2 rows', C(' 3729', '24860', '+', ans='28589'), '“The ones row is 3,729. 3,729 + 24,860 = **28,589**.”')],
        ('1,232 × 14 =', '17,248', '17,148'), use='squared paper')])]

# ---------------------------------------------------------------- a word problem in a quick way
D['g4-solve-problems-with-multiplication'] = [Q('99 tickets, QR 52 each: 5,200 − 52 = QR 5,148', 'QR 5,148', [
    W('5,199', 'Took away 1', 'Did 52 × 100, then **5,200 − 1 = 5,199**. 99 is 1 ticket less, not 1 riyal less.', 'Take away 1 ticket: QR 52.', [
        S('Show 100 tickets', BM([(6, '99 tickets', 'b'), (1, '52', 'y')], top='100 tickets: 5,200'), '“1 ticket costs QR 52. 100 tickets cost 52 × 100 = 5,200.”'),
        S('Take away 1 ticket', BM([(6, '99 tickets', 'b'), (1, '52', 'd')], top='100 tickets: 5,200'), '“I want 99 tickets. I take away **1 ticket: QR 52**.”'),
        S('Subtract 52', L(5148, (5200, 5148, '− 52')), '“5,200 − 52 = 5,148. 99 tickets cost **QR 5,148**.”')],
        ('1 book costs QR 34. Find the cost of 99 books.', 'QR 3,366', 'QR 3,399')),
    W('5,252', 'Added 52', 'Did **5,200 + 52 = 5,252**. That is the cost of 101 tickets.', '99 is less than 100. Take away.', [
        S('More or less than 100?', NL(98, 101, 1, m=[(99, '99', 'r'), (100, '100', 'b')]), '“99 is 1 **less** than 100.”'),
        S('Take away 1 ticket', BM([(6, '99 tickets', 'b'), (1, '52', 'd')], top='100 tickets: 5,200'), '“So the cost is less than 5,200. I take 1 ticket away.”'),
        S('Subtract 52', L(5148, (5200, 5148, '− 52')), '“5,200 − 52 = 5,148. 99 tickets cost **QR 5,148**.”')],
        ('1 bag costs QR 42. Find the cost of 99 bags.', 'QR 4,158', 'QR 4,242'))], short='99 tickets'),
    g4_3.D['g4-solve-problems-with-multiplication'][1]]
