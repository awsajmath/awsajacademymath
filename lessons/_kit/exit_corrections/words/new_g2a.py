"""Grade 2: exits that now ask the whole goal (goal_match g2a)."""
from kit import *
import g2_1, g2_add_subtract as G2AS

D = {}
TF = 'ten frames and counters'
D8 = OB((8, 'c', 'b'), (8, 'c', 'y'))

D['g2-doubling-and-halving'] = [Q('Double 8 is 16. Half of 20 is 10', '16 and 10', [
    W('10 for double 8', 'Added 2', 'Thinks double means 2 more: **8 + 2 = 10**.', 'Double means 8 and 8 again.', [
        S('Make 8', OB((8, 'c', 'b')), '“This is 8.”'), S('Make 8 again', D8, '“Double means **the same again**: 8 and 8.”'),
        S('Count them all', E('8 × 2 = **16**', '20 ÷ 2 = **10**'), '“8 + 8 = 16. Double 8 is **16**.”')], ('Double 6.', '12', '8'), use=TF),
    W('18 for half of 20', 'Took away 2', 'Took 2 away: **20 − 2 = 18**. Half means 2 equal parts.', 'Half means 2 equal parts.', [
        S('Make 20', OB((10, 'c', 'b'), (10, 'c', 'b')), '“This is 20.”'), S('Share it into 2 parts', G(10, 10, w='10'), '“1 here, 1 there. The 2 parts are **equal**.”'),
        S('Count 1 part', E('8 × 2 = **16**', '20 ÷ 2 = **10**'), '“10 in each part. Half of 20 is **10**.”')], ('Halve 12.', '6', '10'), use=TF),
    W('40 for half of 20', 'Doubled, not halved', 'Doubled 20: **20 + 20 = 40**. Half makes the number smaller.', 'Half makes it smaller. Share 20.', [
        S('Read the word', E('halve ((20))'), '“Half: will I have more or less than 20?” (Less)'), S('Share it into 2 parts', G(10, 10, w='10'), '“20 shared into 2 equal parts.”'),
        S('Count 1 part', E('8 × 2 = **16**', '20 ÷ 2 = **10**'), '“10 in each part. Half of 20 is **10**.”')], ('Halve 12.', '6', '24'), use=TF)])]

_ends = [(0, '0'), (50, '50')]
_five = [(i * 10, i * 10 + 10, str(i + 1)) for i in range(5)]
_c5 = 'A line goes from 0 to 100 with 5 intervals. What is each worth?'
_c3 = 'A line goes from 0 to 100 with 5 intervals. Jump 2. What number?'
D['g2-number-line-to-100'] = [Q('Each interval is 10. The arrow is at 30', '10 and 30', [
    W('5', 'Counted the intervals', 'Wrote how many intervals there are. The question asks how much **each** one is worth.', 'Share 50 into 5 equal jumps.', [
        S('Count the intervals', NL(0, 50, 10, t=_ends, j=_five), '“There are **5** jumps. How big is each jump?”'), S('Try jumps of 5', E('5, 10, 15, 20, **25**'), '“5 jumps of 5 stop at 25. I need 50. Try 10.”'),
        S('Jump in 10s', NL(0, 50, 10, j=[(0, 10, '10'), (10, 20, '10'), (20, 30, '10')], m=[(30, '30', 'r')]), '“Each interval is **10**. 10, 20, 30. The arrow is at **30**.”')], (_c5, '20', '5'), show=2),
    W('3 at the arrow', 'Counted the marks in 1s', 'Counted 1, 2, 3 to the arrow. But each jump is worth 10, not 1.', 'Count the jumps in 10s, not in 1s.', [
        S('Read both ends', NL(0, 50, 10, t=_ends, m=[(30, '?', 'r')]), '“It ends at 50, not at 5. One jump is more than 1.”'), S('Find what each is worth', BM([(50, '50')], [(10, '10'), (10, '10'), (10, '10'), (10, '10'), (10, '10')]), '“50 shared into 5 parts. Each interval is **10**.”'),
        S('Count in 10s', NL(0, 50, 10, j=[(0, 10, '10'), (10, 20, '10'), (20, 30, '10')], m=[(30, '30', 'r')]), '“10, 20, 30. The arrow is at **30**.”')], (_c3, '40', '2'), show=2)])]

D['g2-hundreds'] = [Q('700, 800, 900. 600 = 60 tens', '900 and 60', [
    W('810', 'Added 10', 'Added 1 ten, not 1 hundred: **800 + 10 = 810**.', 'Count in 100s: add 1 hundred.', [
        S('Show 800', B(800), '“This is 8 hundreds.”'), S('Put 1 more hundred', B(900, n={'h': 1}), '“100 more. Now I have **9 hundreds**.”'),
        S('Say the count', E('700, 800, **900**', '600 = **60** tens'), '“700, 800, **900**.”')], ('Count in 100s: 300, 400, ?', '500', '410'), use=BLOCKS),
    ] + g2_1.D['g2-hundreds'][1]['wrong'])]

D['g2-flexible-partitioning-of-numbers-to-1000'] = [Q('345 = 200 + 140 + 5', '140', [
    W('40', 'Forgot the other hundred', 'Wrote only the 4 tens. **200 + 40 + 5 = 245**, not 345.', '2 hundreds stay. 1 hundred must move.', [
        S('Make 345', B(345), '“345 has **3** hundreds. I see only 200.”'), S('Keep 2 hundreds', B(345, n={'h': 1}), '“2 blue hundreds stay. The yellow one goes with the 4 tens.”'),
        S('Write the part', E('100 + 40 = **140**', '345 = 200 + **140** + 5'), '“1 hundred and 4 tens is **140**.”')], ('463 = 300 + ? + 3', '160', '60'), use=BLOCKS),
    W('145', 'Counted the 5 two times', 'Took 200 away: **345 − 200 = 145**. But the 5 is there already.', 'The 5 has its own place. Do not count it again.', [
        S('Take 200 from 345', B(345, x={'h': 2}), '“145 is left. But look at the question.”'), S('Put the 5 in its place', PW(345, 200, '?', 5, hi=2), '“The 5 ones have their own place.”'),
        S('Write the part', E('200 + **140** + 5 = 345'), '“1 hundred and 4 tens is **140**.”')], ('463 = 300 + ? + 3', '160', '163'), use=BLOCKS)], short='345 = 200 + ? + 5'),
    g2_1.D['g2-flexible-partitioning-of-numbers-to-1000'][1]]

_t9 = [(900, '900'), (925, ' ' * 22), (950, '950'), (1000, '1,000')]
D['g2-estimate-on-a-number-line-to-1000'] = [Q('Halfway is 950. 934 is a little before it', '950, arrow just before it', [
    W('Drew it near 1,000', 'Thinks big means the end', 'Put 934 close to 1,000 because it is a big number. But 934 is less than halfway, 950.', '934 is less than 950, so it goes before it.', [
        S('Find halfway', NL(900, 1000, 10, t=_t9, m=[(950, 'halfway', 'r')]), '“Halfway from 900 to 1,000 is **950**.”'), S('More or less?', E('934 < **950**'), '“934 is **less** than 950. It goes before halfway.”'),
        S('Draw the arrow', NL(900, 1000, 10, t=_t9, m=[(934, '934')]), '“934 is a little before 950.”')], ('Draw a line from 700 to 800. Where does 728 go?', 'before halfway, 750', 'near 800'), show=2),
    W('Halfway is 500', 'Took half of 1,000', 'Halved 1,000: **1,000 ÷ 2 = 500**. But this line starts at 900, not at 0.', 'Look at both ends: 900 and 1,000.', [
        S('Read both ends', NL(900, 1000, 100, t=[(900, '900'), (1000, '1,000')]), '“It starts at **900**. 500 is not on this line.”'), S('Find how long it is', L(1000, (900, 950, '+ 50'), (950, 1000, '+ 50')), '“From 900 to 1,000 is 100. Half of 100 is **50**.”'),
        S('Write halfway, draw 934', NL(900, 1000, 10, t=_t9, m=[(934, '934')]), '“Halfway is **950**. 934 goes a little before it.”')], ('What is halfway from 700 to 800?', '750', '400'))])]

_ord = 'Order 253, 627 and 208, smallest first.'
_two = E('405, 412, 718', '718, 412, 405')
D['g2-order-numbers-to-1000'] = [Q('405, 412, 718 and 718, 412, 405', '405, 412, 718 and back', [
    W('412, 405, 718', 'Ordered by the ones', 'Looked only at the last digit: 2, 5, 8. The hundreds come first, then the tens.', 'Compare hundreds, then tens, then ones.', [
        S('Look at the hundreds', TB(['H', 'T', 'O'], [4, 1, 2], [7, 1, 8], [4, 0, 5], h=1, hi=[(None, 0)]), '“4, 7, 4. **718** has the most hundreds. It is the greatest.”'),
        S('Look at the tens', TB(['H', 'T', 'O'], [4, 1, 2], [4, 0, 5], h=1, hi=[(None, 1)]), '“The hundreds are the same. Tens: 1 and **0**. 405 is the smallest.”'),
        S('Write both orders', _two, '“Smallest first: 405, 412, 718. Greatest first: 718, 412, 405.”')], ('Order 261, 253 and 627, smallest first.', '253, 261, 627', '261, 253, 627'), use=BLOCKS),
    W('405 first again', 'Did not turn it around', 'Wrote 405, 412, 718 for both. Greatest first starts with the biggest number.', 'Greatest first: start with 718.', [
        S('Circle the word', E('((greatest)) first'), '“Which number do I write first? The **greatest**.”'),
        S('Put them on the line', NL(400, 750, 50, t=[(400, '400'), (500, '500'), (600, '600'), (700, '700')], m=[(405, '405'), (718, '718', 'r')]), '“718 is far to the right. It is the greatest.”'),
        S('Write both orders', _two, '“Greatest first: **718**, 412, 405. The numbers get smaller.”')], ('Order 208, 253 and 627, greatest first.', '627, 253, 208', '208, 253, 627'))])]

D['g2-count-in-50s'] = [Q('400, 450, 500, 550, 600. Back: 350 to 150', '500, 550 and 250, 200', [
    W('460 after 450', 'Added 10', 'Added 10, not 50: **450 + 10 = 460**.', '50 is 5 tens. Jump 50 each time.', [
        S('Show one jump of 50', B(50), '“50 is **5 tens**, not 1 ten.”'), S('Jump 50 from 450', L(500, (450, 460, '+ 10'), (460, 500, '+ 40')), '“10 only takes me to 460. I need 40 more. **500**”'),
        S('Fill in both tracks', TB([400, 450, 500, 550, 600], [350, 300, 250, 200, 150], hi=[(0, 2), (0, 3), (1, 2), (1, 3)]), '“400, 450, **500**, **550**, 600.”')], ('Count in 50s: 700, 750, ?', '800', '760'), use=BLOCKS),
    W('350 after 300', 'Did not count back', 'Added 50 on the second track: **300 + 50 = 350**. That track goes down.', 'Look: 350, 300. The numbers go down.', [
        S('Up or down?', TB([350, 300, '?', '?', 150], hi=[(0, 0), (0, 1)]), '“350, then 300. Up or down?” (Down)'), S('Jump back 50', L(350, (350, 300, '− 50'), (300, 250, '− 50'), (250, 200, '− 50')), '“50 **less** each time: 300, **250**, **200**.”'),
        S('Fill in both tracks', TB([400, 450, 500, 550, 600], [350, 300, 250, 200, 150], hi=[(0, 2), (0, 3), (1, 2), (1, 3)]), '“350, 300, **250**, **200**, 150.”')], ('Count back in 50s: 900, 850, ?', '800', '900'), use=BLOCKS)])]

D['g2-add-and-subtract-100s'] = [G2AS.D['g2-add-and-subtract-100s'][0], Q('845 − 600 = 245', '245', [
    W('785', 'Took 6 tens', 'Took 6 tens, not 6 hundreds: **845 − 60 = 785**.', '600 is 6 hundreds. Change the hundreds only.', place(845, 600, M, 'hundreds'), ('738 − 500 =', '238', '688'), use=BLOCKS),
    W('839', 'Took 6 ones', 'Took 6 ones, not 6 hundreds: **845 − 6 = 839**.', '600 is 6 hundreds, not 6 ones.', [
        S('Make 845', B(845), '“8 hundreds, 4 tens, 5 ones.”'), S('Take away 6 hundreds', B(845, x={'h': 6}), '“600 is **6 hundreds**. I cross out 6 flats.”'),
        S('Read what is left', B(245), '“2 hundreds, 4 tens, 5 ones. **845 − 600 = 245**”')], ('738 − 500 =', '238', '733'), use=BLOCKS)])]
