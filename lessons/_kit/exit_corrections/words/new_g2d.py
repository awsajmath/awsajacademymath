"""Exits changed to ask the whole goal (batch g2d): mass, capacity, fractions of an amount, money, Roman numerals and time."""
import copy
from kit import *
import g2_1, g2_2, g2_3

D = {}
CLOCK, COINS = 'a paper clock', 'play money'
old = lambda m, s, q, i, **k: {**copy.deepcopy(m.D[s][q]['wrong'][i]), **k}

# ---------------------------------------------------------------- mass
D['g2-compare-mass'] = [Q('1 kg > 600 g', '>', [
    W('<', 'Looked only at the numbers', 'Saw that **1 < 600** and did not look at kg and g.', '1 kg is 1,000 g. Use the same unit.', [
        S('Say what 1 kg is', BM([(1, '100', 'b')] * 10, top='1 kg = 1,000 g', W=260), '“1 kilogram is 1,000 grams. That is 10 hundreds.”'),
        S('Compare in grams', LB(('1 kg', 1000, 'b', '1,000 g'), ('600 g', 600, 'y', '600 g')), '“1,000 is more than 600.”'),
        S('Put them on a balance', BS('1 kg', '600 g', 'l'), '“1 kg is heavier. **1 kg > 600 g**”')], ('Write <, > or =. 2 kg and 800 g', '>', '<'), use='a balance')], short='1 kg and 600 g'),
    g2_3.D['g2-compare-mass'][1]]

# ---------------------------------------------------------------- capacity
_m = 'g2-measure-capacity-and-volume-in-millilitres'
D[_m] = [Q('1 interval is 100 mL. The volume is 400 mL', '100 mL, 400 mL', [
    old(g2_3, _m, 0, 0, w='4 mL'), old(g2_3, _m, 0, 1, w='10 mL, 40 mL'), old(g2_3, _m, 0, 2, w='600 mL')])]

_c = 'A 2 L jug has 10 equal parts. Water is 1 part above 1 L. Volume?'
P8 = BM([(1, '250', 'b')] * 4 + [(1, '250', 'y')] * 4, top='2 L = 2,000 mL')
UP = NL(0, 2000, 250, W=250, t=[(0, '0'), (1000, '1 L'), (2000, '2 L')], j=[(0, 1000, '1 L'), (1000, 1250, '250')])
D['g2-measure-capacity-and-volume-in-litres-and-millilitres'] = [Q('1 interval is 250 mL. The volume is 1 L 250 mL', '250 mL, 1 L 250 mL', [
    W('1 L 100 mL', 'Thinks each part is 100', 'Used 100 mL for 1 interval. But 4 intervals make 1 L, and 4 hundreds is only 400 mL.', '4 intervals make 1,000 mL: 250 each.', [
        S('Count the intervals in 1 L', XT(0), '“From 0 to 1 L. How many intervals?” (4)'), S('Share 1,000 mL', BM([(1, '250', 'b')] * 4, top='1 L = 1,000 mL'), '“1,000 ÷ 4 = 250. Each interval is **250 mL**.”'),
        S('Go 1 interval past 1 L', UP, '“1 L and 250 mL more. The volume is **1 L 250 mL**.”')], (_c, '1 L 200 mL', '1 L 100 mL'), use='a jug and water'),
    W('1 L 125 mL', 'Shared 1 L by 8', 'Shared 1,000 mL into 8 intervals: **1,000 ÷ 8 = 125**. But all 8 intervals make 2 L.', '8 intervals make 2 L. 4 make 1 L.', [
        S('Look at the top', XT(0), '“8 intervals. Do they make 1 L or 2 L?” (2 L)'), S('Share 2 L into 8 parts', P8, '“4 intervals make 1 L. Each one is **250 mL**.”'),
        S('Go 1 interval past 1 L', UP, '“1 L and 250 mL more. The volume is **1 L 250 mL**.”')], (_c, '1 L 200 mL', '1 L 100 mL'), use='a jug and water'),
    W('0 L 250 mL', 'Forgot the 1 liter', 'Read only the interval above 1 L. The 1 L under it is water too.', 'Start at 1 L. Then count on.', [
        S('Find the liter mark', XT(0), '“Is the water above 1 L?” (Yes) “So we have 1 full liter.”'), S('Show the 2 parts', JG((1000, 1000, '1 L', 250), (250, 1000, '250 mL', 250)), '“1 full liter, and **250 mL** more.”'),
        S('Put them together', UP, '“1 L and 250 mL. The volume is **1 L 250 mL**.”')], (_c, '1 L 200 mL', '0 L 200 mL'), use='a jug and water')])]

J8 = JG((800, 1000, '800 mL', 100))
D['g2-compare-capacity-and-volume'] = [Q('The volume is 800 mL. 800 mL < 2 L', '800 mL, <', [
    W('>', 'Looked only at the numbers', 'Saw that **800 > 2** and did not look at mL and L.', '2 L is 2,000 mL. Use the same unit.', [
        S('Show 2 liters', JG((800, 1000, '800 mL', 100), (1000, 1000, '1 L', 100), (1000, 1000, '1 L', 100)), '“The first jug has 800 mL. The other 2 jugs make 2 L.”'), S('Compare in milliliters', LB(('jug', 800, 'y', '800 mL'), ('2 L', 2000, 'b', '2,000 mL')), '“2 L is 2,000 mL. 800 is less than 2,000.”'),
        S('Write the sign', E('800 mL ((<)) 2 L'), '“The open side goes to 2 L. **800 mL < 2 L**”')], ('Write <, > or =. 600 mL and 3 L', '<', '>'), use='jugs'),
    W('8 mL', 'Counted the marks', 'Counted 8 marks and stopped. Each mark is 100 mL more, not 1 mL.', 'Each interval is 100 mL. Count in 100s.', [
        S('Look at the pitcher', XT(0), '“10 intervals make 1,000 mL. So 1 interval is 100 mL.”'), S('Count in 100s', HC(100, 1000, by=100, c=5, hi=[800]), '“100, 200, 300 ... **800**. Stop at the top of the water.”'),
        S('Read the pitcher', J8, '“The volume is **800 mL**. That is less than 2 L: **<**.”')], ('A 1,000 mL jug, 10 equal parts. Water at part 6. How much?', '600 mL', '6 mL'), use='a jug and water')], short='The pitcher and 2 L'),
    g2_3.D['g2-compare-capacity-and-volume'][1]]

# ---------------------------------------------------------------- fractions of an amount
def cakes(a, b, top='?'): return BM([(1, a, 'b')] * 2 + [(1, b, 'l')] * 3, top=top)
TEN = BM([(2, '10 cakes', 'b'), (3, '', 'x')], [(1, '5', 'b')] * 2 + [(1, '', 'l')] * 3)
_p = '2/5 of the pens are blue. That is 8 pens. How many pens in all?'
D['g2-reasoning-with-fractions-of-an-amount'] = [Q('2/5 is 10 cakes: 15 are plain, 25 in all', '15 and 25', [
    W('6 and 10', 'Thinks 10 is all the cakes', 'Shared 10 into 5 parts, **10 ÷ 5 = 2**, then **3 × 2 = 6**. But 10 is only 2 of the parts.', '10 cakes fill 2 parts, not 5.', [
        S('Find the 10', BM([(2, '10 cakes', 'b'), (3, 'plain', 'l')]), '“Is 10 the whole bar?” (No) “10 is the 2 parts with icing.”'), S('Find 1 part', TEN, '“2 parts are 10. 10 ÷ 2 = 5. Each part is **5**.”'),
        S('Fill all the parts', cakes('5', '5', '25'), '“3 × 5 = 15 and 5 × 5 = 25. **15** plain, **25** in all.”')], (_p, '20', '8'), use='counters and a bar'),
    W('30 and 40', 'Put 10 in each part', 'Put 10 in each plain part: **3 × 10 = 30**. But 10 is for 2 parts together.', '2 parts share the 10: 5 in each.', [
        S('Share the 10', G(5, 5, w='1 part'), '“10 cakes in 2 parts. Each part has **5**.”'), S('Write 5 in each part', cakes('5', '5'), '“All 5 parts are equal. Each one is 5.”'),
        S('Count the parts', OB((10, 'c', 'b', 'icing'), (15, 'c', 'y', 'plain'), per=5), '“3 × 5 = 15 plain. 10 + 15 = 25. **15 and 25**”')], (_p, '20', '32'), use='counters and a bar'),
    W('5 and 15', 'Found only 1 plain part', 'Found 1 part, **10 ÷ 2 = 5**, and stopped. 3 parts are plain.', '1 part is 5. There are 3 plain parts.', [
        S('Find 1 part', TEN, '“10 ÷ 2 = 5. This is **1 part**.”'), S('Count the plain parts', cakes('', '5'), '“How many parts are plain?” (3) “5, 10, **15**.”'),
        S('Add the icing part', BM([(10, '10', 'b'), (15, '15', 'l')], top='25'), '“10 + 15 = 25. **15** plain, **25** in all.”')], (_p, '20', '12'), use='counters and a bar')])]

# ---------------------------------------------------------------- money
_s = 'QR 6 and 20 dh − QR 3 and 50 dh = ?'
RD = lambda *r, **k: TB(['riyals', 'dirhams'], *r, h=1, **k)
OPEN = MM((MO(*['1r'] * 6), '6 riyals'), (MO('50d', '50d'), '100 dirhams'))
D['g2-subtract-money-us-dollars-cents'] = [Q('QR 7 and 30 dh − QR 2 and 70 dh = QR 4 and 60 dh', 'QR 4 and 60 dh', [
    W('QR 5 and 40 dh', 'Took 30 from 70', 'Took the small number from the big one: **70 − 30 = 40**. But we have 30 dh and take away 70 dh.', '30 dh is not enough. Exchange 1 riyal.', [
        S('Look at the dirhams', RD([7, 30], ['− 2', '− 70'], hi=[(None, 1)]), '“I have 30. Can I take away 70?” (No)'), S('Exchange 1 riyal', OPEN, '“1 riyal is 100 dirhams. 100 and my 30 make **130** dirhams.”'),
        S('Take away', RD([6, 130], ['− 2', '− 70'], [4, 60], hi=[(3, None)]), '“130 − 70 = 60 and 6 − 2 = 4. **QR 4 and 60 dh**”')], (_s, 'QR 2 and 70 dh', 'QR 3 and 30 dh'), use=COINS),
    W('QR 5 and 60 dh', 'Forgot the opened riyal', 'Exchanged 1 riyal, but still used 7 riyals: **7 − 2 = 5**.', '1 riyal is now coins. 6 riyals are left.', [
        S('Exchange 1 riyal', OPEN, '“How many riyals are left?” (**6**)'), S('Write the new numbers', RD([6, 130], ['− 2', '− 70'], hi=[(1, None)]), '“6 riyals and 130 dirhams. This is still QR 7 and 30 dh.”'),
        S('Take away 2 riyals', MO(*['1r'] * 6, x=2), '“6 − 2 = 4 riyals. 130 − 70 = 60. **QR 4 and 60 dh**”')], (_s, 'QR 2 and 70 dh', 'QR 3 and 70 dh'), use=COINS),
    W('QR 9 and 100 dh', 'Added', 'Added: **7 + 2 = 9** riyals and **30 + 70 = 100** dirhams.', 'Circle the sign. Take away.', [
        S('Circle the sign', E('QR 7 and 30 dh', '((−)) QR 2 and 70 dh'), '“Take away. I will have **less** than QR 7.”'), S('Exchange 1 riyal', OPEN, '“30 dh is not enough. 100 and my 30 make **130** dirhams.”'),
        S('Take away', RD([6, 130], ['− 2', '− 70'], [4, 60], hi=[(3, None)]), '“130 − 70 = 60 and 6 − 2 = 4. **QR 4 and 60 dh**”')], (_s, 'QR 2 and 70 dh', 'QR 9 and 70 dh'), use=COINS)])]

# ---------------------------------------------------------------- Roman numerals
KEY, ROM, CARDS = g2_3.KEY, g2_3.ROM, 'letter cards I, V, X'
D['g2-roman-numerals-to-12'] = [Q('XI = 11 and 9 = IX', '11 and IX', [
    W('9 = XI', 'Put the I after the X', 'Used the right letters, but the I is after the X. That is 11.', '9 is 10 − 1. Put the I before the X.', [
        S('Read the letters', KEY, '“X is 10. 9 is 1 less than 10.”'), S('Go 1 back from 10', ROM, '“1 back is IX. 1 more is XI.”'),
        S('Put the I before the X', E('9 = ((I)) X'), '“Before takes away: 10 − 1. **9 = IX**. XI is 11.”')], ('Write 4 as a Roman numeral.', 'IV', 'VI'), use=CARDS),
    W('9 = VIIII', 'Added 4 to V', 'Made 5 and 4 more. The number is right, but we never write 4 I’s.', '9 is 1 less than X: IX.', [
        S('Count the I’s', BM([(5, 'V', 'b')] + [(1, 'I', 'y')] * 4, top='9'), '“5 and 4 is 9. But we stop at 3 I’s.”'), S('Start at 10', ROM, '“9 is next to 10. Go 1 back.”'),
        S('Write 1 less than 10', E('10 − 1', '**IX**'), '“I before X. **9 = IX**, and XI is 11.”')], ('Write 4 as a Roman numeral.', 'IV', 'IIII'), use=CARDS),
    W('XI = 9', 'Took away the I', 'Took 1 from 10. But the I is **after** the X, so we add 1.', 'I after X: add 1.', [
        S('Read the letters', KEY, '“X is 10. I is 1.”'), S('Look where the I is', E('X ((I))'), '“The I is **after** the X. Add 1.”'),
        S('Go 1 up from 10', ROM, '“10 + 1 = 11. **XI = 11**, and 9 = IX.”')], ('What number is VI?', '6', '4'), show=2, use=CARDS)])]

# ---------------------------------------------------------------- time
_a = 'Draw the hands for 7:35. How many minutes to which hour?'
D['g2-tell-the-time-to-5-minutes'] = [Q('4:40 on the clock: 20 minutes to 5', '20 minutes to 5', [
    W('20 minutes to 4', 'Named the hour just gone', 'The 20 is right. But 4:00 is over. “To” names the next hour, 5.', '“To” means the next hour.', [
        S('Show 4:40', CK((4, 40, '4:40'), hi='h'), '“The short hand is between 4 and 5.”'), S('Compare 4:00, 4:40, 5:00', CK((4, 0, '4:00'), (4, 40, '4:40'), (5, 0, '5:00'), hi='h'), '“4:00 is over. Which hour comes next?” (**5**)'),
        S('Count to the next hour', NL(0, 60, 5, W=250, t=[(0, '4:00'), (40, '4:40'), (60, '5:00')], j=[(40, 60, '20 min')]), '“20 more minutes. It is **20 minutes to 5**.”')], (_a, '25 minutes to 8', '25 minutes to 7'), use=CLOCK),
    W('40 minutes to 5', 'Counted from the 12', 'Counted 40 minutes **past** 4. For “to”, we count the minutes that are left.', 'Count from the long hand up to 12.', [
        S('Look at 1 hour', BM([(40, '40 past', 'b'), (20, '20 left', 'y')], top='60 minutes'), '“1 hour is 60 minutes. 40 are over. **20** are left.”'), S('Start at the long hand', CK((4, 40, '4:40'), hi='m'), '“The long hand is on 8. Count in 5s up to 12: 5, 10, 15, **20**.”'),
        S('Count to 5:00', NL(0, 60, 5, W=250, t=[(0, '4:00'), (40, '4:40'), (60, '5:00')], j=[(40, 60, '20 min')]), '“It is **20 minutes to 5**.”')], (_a, '25 minutes to 8', '35 minutes to 8'), use=CLOCK),
    W('Long hand on 4', 'Put 40 on the 4', 'Thinks 40 minutes is the number 4. The 4 is 20 minutes, so this clock shows 4:20.', 'Count in 5s from 12: 40 is on the 8.', [
        S('Count in 5s', CK((None, 40), five=1, hi='m'), '“5, 10, 15 ... **40**. I stop at the **8**.”'), S('Compare 4 and 8', CK((4, 20, '4:20'), (4, 40, '4:40'), hi='m'), '“Long hand on 4: 20 minutes. Long hand on **8**: 40 minutes.”'),
        S('Show 4:40', CK((4, 40, '4:40')), '“Long hand on 8, short hand past 4. It is **20 minutes to 5**.”')], ('Draw the hands for 7:30. Where is the long hand?', 'on 6', 'on 3'), show=0, use=CLOCK)])]

_b = 'Show 3:52 on a clock. How many minutes to which hour?'
TO8 = NL(0, 60, 5, W=250, t=[(0, '7:00'), (49, '7:49'), (60, '8:00')], j=[(49, 60, '11 min')])
D['g2-tell-the-time-to-the-minute'] = [Q('A: 18 minutes past 6. B: 11 minutes to 8', '18 past 6, 11 to 8', [
    W('B: 11 to 7', 'Named the hour just gone', 'The 11 is right. But 7:00 is over. “To” names the next hour, 8.', '“To” means the next hour.', [
        S('Look at the short hand', CK((7, 49), hi='h'), '“It is past 7 and close to 8.”'), S('Compare 7:00, 7:49, 8:00', CK((7, 0, '7:00'), (7, 49, '7:49'), (8, 0, '8:00'), hi='h'), '“7:00 is over. Which hour comes next?” (**8**)'),
        S('Count to the next hour', TO8, '“11 more minutes. B is **11 minutes to 8**.”')], (_b, '8 minutes to 4', '8 minutes to 3'), use=CLOCK),
    W('B: 49 to 8', 'Counted from the 12', 'Counted 49 minutes **past** 7. For “to”, we count the minutes that are left.', 'Count from the long hand up to 12.', [
        S('Look at 1 hour', BM([(49, '49 past', 'b'), (11, '11', 'y')], top='60 minutes'), '“60 minutes in 1 hour. 49 are over. **11** are left.”'), S('Start at the long hand', CK((7, 49), hi='m'), '“1 small mark to the 10. Then 5 and 5 more: **11**.”'),
        S('Count to 8:00', TO8, '“B is **11 minutes to 8**.”')], (_b, '8 minutes to 4', '52 minutes to 4'), use=CLOCK),
    old(g2_2, 'g2-tell-the-time-to-the-minute', 0, 0, w='A: 15 or 20')])]

_d = 'g2-read-time-on-a-digital-clock'
D[_d] = [Q('A: 9:45. B: 6:20 has the long hand on 4', '9:45, long hand on 4', [
    old(g2_1, _d, 0, 0, w='A: 10:45'), old(g2_1, _d, 0, 1, w='A: 9:09'),
    W('B: long hand on 2', 'Put 20 on the 2', 'Thinks 20 minutes is the number 2. The 2 is 10 minutes, so this clock shows 6:10.', 'Count in 5s from 12: 20 is on the 4.', [
        S('Count in 5s', CK((None, 20), five=1, hi='m'), '“5, 10, 15, **20**. I stop at the **4**.”'), S('Compare 2 and 4', CK((6, 10, '6:10'), (6, 20, '6:20'), hi='m'), '“Long hand on 2: 10 minutes. Long hand on **4**: 20 minutes.”'),
        S('Show 6:20', CK((6, 20, '6:20')), '“Long hand on **4**. Short hand a little past 6.”')], ('Draw the hands for 3:40.', 'Long hand on 8', 'Long hand on 4'), show=0, use=CLOCK)])]

day = g2_1.day
D['g2-use-am-and-pm'] = [Q('Breakfast at 8:00 a.m. Dinner at 7:00 p.m.', 'a.m., p.m.', [
    W('p.m., a.m.', 'Mixed up a.m. and p.m.', 'Thinks p.m. is the morning. p.m. starts at noon, 12:00 in the day.', 'a.m.: before noon. p.m.: after noon.', [
        S('Show the whole day', day(), '“a.m. is from midnight to noon. p.m. is from noon to midnight.”'), S('Find both meals', day((8, 'breakfast'), (19, 'dinner')), '“Breakfast is before noon. Dinner is after noon.”'),
        S('Write them', E('breakfast 8:00 **a.m.**', 'dinner 7:00 **p.m.**'), '“Morning: **a.m.** Evening: **p.m.**”')], ('You go to bed at 9:00. a.m. or p.m.?', 'p.m.', 'a.m.')),
    W('a.m., a.m.', 'Looked only at the numbers', '7:00 comes 2 times each day. But we eat **dinner** in the evening.', 'Look for the clue: dinner.', [
        S('Find 7:00 two times', day((7, '7:00'), (19, '7:00')), '“7:00 comes 2 times: in the morning and in the evening.”'), S('Circle the clue', E('Eat ((dinner)): 7:00'), '“When do you eat dinner? In the **evening**.”'),
        S('Choose one', day((8, '8:00 a.m.'), (19, '7:00 p.m.')), '“Breakfast is **a.m.** Dinner is after noon: **p.m.**”')], ('School ends at 2:00. a.m. or p.m.?', 'p.m.', 'a.m.'), show=0)])]
