"""Grade 2, goal match batch g2f: the exit questions that changed, so that the exit asks the whole goal."""
from kit import *
import g2_1, g2_2, g2_add_subtract
from g2_2 import pairs, PIC

D = {}
TRI = lambda **o: dict(t='tri-prism', **o)
D['g2-make-3d-shapes'] = [g2_2.D['g2-make-3d-shapes'][0], Q('A triangular prism has 5 faces', '5 faces', [
    W('2', 'Counted only what we see', 'Counted the **2** faces in front. 3 more faces are hidden.', 'Count the hidden faces too.', [
        S('Look at the front', SH(TRI(), z=150), '“I see **2** faces. Are there more at the back?” (Yes)'),
        S('Turn it. Show each face', SH(*[dict(t='triangle', l=str(i)) for i in (1, 2)], *[dict(t='rectangle', c='y', l=str(i)) for i in (3, 4, 5)], per=3), '“2 triangles and 3 rectangles. Touch each one.”'),
        S('Count them all', TB(['triangles', '2'], ['rectangles', '3'], ['faces', '5'], hi=[(2, None)], z=24), '“2 + 3 = 5. It has **5 faces**.”')],
        ('Hold a box. How many faces?', '6', '3'), use='a triangular prism, a box'),
    W('3', 'Counted only rectangles', 'Counted the **3** rectangles. The 2 triangle ends are faces too.', 'Count the 2 ends too.', [
        S('Find the rectangles', SH(*[dict(t='rectangle', c='y', l=str(i)) for i in (1, 2, 3)]), '“1, 2, **3** rectangles go around it.”'),
        S('Find the 2 ends', SH(*[dict(t='triangle', l=str(i)) for i in (4, 5)]), '“The ends are flat too. **4**, **5**.”'),
        S('Say the number', PW('5', '3', '2', hi='w'), '“3 rectangles and 2 triangles. **5 faces**.”')],
        ('A square pyramid: how many faces?', '5', '4'), use='a triangular prism')], short='The triangular prism')]

SHELL = lambda *r: PIC(*r, key=10)
OM, AL, MO_ = ('Omar', 45), ('Ali', 35), ('Mona', 20)
_ck = '1 circle = 10. Red: 3 and a half circles. Blue: 1. How many more red?'
D['g2-interpret-pictograms'] = [Q('Omar has 25 more than Mona. Ali and Mona: 55 in all', '25 more and 55 in all', [
    W('2 and a half more', 'Counted circles, not shells', 'Omar has 2 and a half more **circles**. But each circle is **10** shells.', 'Read the key. 1 circle is 10 shells.', [
        S('Read the key', TB(['1 circle', '10'], ['half a circle', '5'], z=24, hi=[(None, 1)]), '“1 circle is **10** shells, not 1.”'),
        S('Count each row in 10s', SHELL(OM, MO_), '“Omar: 10, 20, 30, 40, **45**. Mona: 10, **20**.”'),
        S('Compare. Then add', E('45 − 20 = **25** more', '35 + 20 = **55** in all'), '“Omar has **25** more. Ali and Mona have **55**.”')],
        (_ck, '25', '2 and a half'), use='paper circles to fold'),
    W('21 more and 51', 'Counted half a circle as 1', 'Counted the half circle as **1**: Omar 41 and Ali 31. Half of 10 is **5**.', 'Half a circle is half of 10: 5.', [
        S('Cut 10 in half', BM([(5, '5', 'y'), (5, '5', 'w')], top='1 circle = 10'), '“Half a circle is **5** shells.”'),
        S('Read Omar and Ali again', SHELL(OM, AL), '“Omar: 40 and 5 more is **45**. Ali: 30 and 5 more is **35**.”'),
        S('Compare. Then add', E('45 − 20 = **25** more', '35 + 20 = **55** in all'), '“Omar has **25** more. Ali and Mona have **55**.”')],
        (_ck, '25', '21'), use='paper circles to fold'),
    W('65 more', 'Added to find how many more', 'Added Omar and Mona: **45 + 20 = 65**. “How many more” asks for the difference.', '“How many more” means subtract.', [
        S('Circle the words', E('How many ((more))', 'has Omar?'), '“How many **more**? We compare 2 numbers.”'),
        S('Find the gap', LB(('Omar', 45, 'b', '45'), ('Mona', 20, 'y', '20')), '“Omar is longer. How much longer? 45 − 20 is **25**.”'),
        S('“In all” means add', E('45 − 20 = **25** more', '35 + 20 = **55** in all'), '“**25** more. For “in all” we add: **55**.”')],
        (_ck, '25', '45'), use='linking cubes')])]

import json
D['g2-draw-pictograms'] = [json.loads(json.dumps(g2_2.D['g2-draw-pictograms'][0]).replace('dogs', 'birds')), Q('40, 70, 90: best key is 1 circle = 10, 40 is 4 circles', '10 and 4 circles', [
    W('1 circle = 1', 'Too many circles', '90 needs **90** circles. That is too many to draw.', 'Pick a key that needs few circles.', [
        S('Try 1 circle = 1', OB((90, 'c', 'y'), per=15), '“90 circles for 90. Is that quick to draw?” (No)'),
        S('Try 1 circle = 10', OB((9, 'c', 'y')), '“Count in 10s to 90. Only **9** circles.”'),
        S('Draw 40', PIC(('40', 40), key=10), '“10, 20, 30, 40. 1 circle is **10**. 40 is **4** circles.”')],
        ('Data: 20, 50, 80. Is 1 circle = 1 or 10 best?', '10', '1'), use='counters'),
    W('40 circles', 'Did not use the key', 'Drew 1 circle for each. 1 circle is **10**, so 40 circles is 400.', 'Count in 10s: 1 circle each time.', [
        S('Read the key', TB(['1 circle', '10'], ['2 circles', '20'], z=26, hi=[(0, None)]), '“1 circle is **10**, not 1.”'),
        S('Count in 10s', L(40, *[(i * 10, i * 10 + 10, '+ 10') for i in range(4)]), '“10, 20, 30, 40. How many jumps? **4**.”'),
        S('Draw 1 for each jump', PIC(('40', 40), key=10), '“The key is **10**. 40 is **4** circles.”')],
        ('1 circle = 10. How many circles for 60?', '6', '60'), use='counters')], short='The best key')]

PT = lambda **o: BG(('Saad', 8), ('Ali', 11), ('Talal', 6), step=2, max=12, **o)
_cb = 'A scale goes 0, 2, 4, 6, 8. A bar stops halfway from 6 to 8. How many?'
D['g2-interpret-bar-charts'] = [Q('The scale goes up in 2s. Ali got 11 points', '2 and 11', [
    W('10', 'Went to a number they saw', 'Read **10**, the number just under the top. But the bar stops higher, halfway to 12.', 'Halfway from 10 to 12 is 11.', [
        S('Read the scale', NL(0, 12, 2), '“0, 2, 4, 6, 8, 10, 12. It goes up in **2s**.”'),
        S('Look at the top of the bar', PT(hi=1), '“Is the top at 10? No. At 12? No. It is **halfway**.”'),
        S('Find the number halfway', NL(8, 12, 1, m=[(11, 'Ali', 'r')]), '“10, **11**, 12. Ali got **11** points.”')],
        (_cb, '7', '6'), use='a ruler to go across'),
    W('12', 'Went up to the next number', 'Read **12**, the next number up. The bar does not reach 12. It stops halfway.', 'It stops before 12. Halfway is 11.', [
        S('Put a ruler on the top', PT(hi=1), '“Go across from the top of the bar. Does it touch 12?” (No)'),
        S('Look between 10 and 12', NL(8, 12, 1, m=[(11, 'halfway', 'r')]), '“The scale goes up in 2s. Halfway is 1 more than 10.”'),
        S('Say it in a sentence', TB(['Saad', 'Ali', 'Talal'], ['8', '11', '6'], h=1, hi=[(1, 1)]), '“The scale goes up in 2s. Ali got **11** points.”')],
        (_cb, '7', '8'), show=0, use='a ruler to go across'),
    W('Goes up in 1s', 'Did not read the scale', 'Thought each line is 1 more. But the numbers are 0, 2, 4, 6: each line is **2** more.', 'Read 2 numbers next to each other.', [
        S('Read the numbers', TB(['0', '2', '4', '6', '8', '10', '12'], z=22), '“Point and read: 0, 2, 4 ... What do we count in?”'),
        S('Find 1 jump', NL(0, 12, 2, j=[(0, 2, '+ 2'), (2, 4, '+ 2'), (4, 6, '+ 2')]), '“From 0 to 2 is 2 more. It goes up in **2s**.”'),
        S('Now read Ali', PT(hi=1), '“Halfway from 10 to 12. Ali got **11** points.”')],
        ('A scale goes 0, 5, 10, 15. What does it go up in?', '5s', '1s'), use='a ruler to go across')])]

PET = lambda c, f, b, **o: BG(('Cat', c), ('Fish', f), ('Bird', b), max=8, **o)
PTB = lambda **o: TB(['Pet', 'Children'], ['Cat', '7'], ['Fish', '3'], ['Bird', '5'], h=1, **o)
D['g2-draw-bar-charts'] = [Q('Cat 7, Fish 3, Bird 5: 3 bars', 'bars to 7, 3 and 5', [
    W('Drew 6, 2 and 4', 'Counted 0 as 1', 'Counted the 0 line as 1, so each bar stops **1 too low**.', '0 is the start. Count the jumps up.', [
        S('Start at 0', PET(0, 0, 0), '“Each bar starts at **0**. Nobody is counted yet.”'),
        S('Go up 7 jumps for Cat', NL(0, 8, 1, j=[(i, i + 1, str(i + 1)) for i in range(7)]), '“1, 2, 3, 4, 5, 6, **7**. The top is at 7.”'),
        S('Draw all 3 bars', PET(7, 3, 5), '“Cat **7**, Fish **3**, Bird **5**. Check each top.”')],
        ('Draw a bar for 4 children. Where is the top?', 'at 4', 'at 3'), use='squared paper, a ruler'),
    W('Drew Fish 5, Bird 3', 'Bars in the wrong order', 'The bars are the right size, but they stand on the wrong names.', 'Read the name. Then draw its bar.', [
        S('Read 1 row', PTB(hi=[(2, None)]), '“This row says **Fish 3**. Find Fish on the graph.”'),
        S('Draw the bar on its name', PET(7, 3, 0, hi=1), '“Put your finger on Fish. Go up to **3**.”'),
        S('Do the next row', PET(7, 3, 5, hi=2), '“Bird goes up to **5**. The bars are 7, 3 and 5.”')],
        ('Red 2, Blue 6. Which bar is taller?', 'Blue', 'Red'), use='squared paper, a ruler'),
    W('Drew only 1 bar', 'Stopped after 1 row', 'Drew the bar for Cat and stopped. The table has 3 rows, so we need **3** bars.', '1 row is 1 bar. 3 rows, 3 bars.', [
        S('Count the rows', PTB(hi=[(1, None), (2, None), (3, None)]), '“Cat, Fish, Bird. How many bars do we need? **3**.”'),
        S('Tick a row, draw a bar', PET(7, 3, 0, hi=1), '“Cat is done. Now Fish: **3**. What is next?”'),
        S('Draw the last bar', PET(7, 3, 5, hi=2), '“Bird: **5**. Now the bars are 7, 3 and 5.”')],
        ('A table has Red 4, Blue 2, Green 6. How many bars?', '3', '1'), use='squared paper, a ruler')])]

FT = lambda tot='39', hi=(), **o: TB(['', 'Class 3', 'Class 4', 'Total'], ['Football', '25', '14', tot], ['Rugby', '12', '6', '18'], h=1, z=20, hi=list(hi), **o)
D['g2-two-way-tables'] = [Q('Football total 39. 39 − 18 = 21 more than Rugby', '39 and 21 more', [
    W('13 more', 'Used only Class 3', 'Used Class 3 only: **25 − 12 = 13**. We need all the children.', 'Compare the 2 totals.', [
        S('Find the total', FT('?', [(1, None)]), '“Go across: 25 + 14 = 39. The total is **39**.”'),
        S('Look at both totals', FT(hi=[(None, 3)]), '“The totals are **39** and **18**. That is both classes.”'),
        S('Subtract', BM([(18, '18', 'y'), (21, '21', 'd')], top='39'), '“39 − 18 = 21. **21** more chose Football.”')],
        ('Cats: 14 and 11. Birds: 5 and 2. How many more cats?', '18', '9'), use='linking cubes'),
    W('57 more', 'Added the totals', 'Added: **39 + 18 = 57**. “How many more” asks for the difference.', '“How many more” means subtract.', [
        S('Circle the words', E('How many ((more))', 'chose Football?'), '“How many **more**? We compare 2 numbers.”'),
        S('Put the bars side by side', LB(('Football', 39, 'b', '39'), ('Rugby', 18, 'y', '18')), '“Football is longer. How much longer?”'),
        S('Find the gap', BM([(18, '18', 'y'), (21, '21', 'd')], top='39'), '“39 − 18 = 21. The total is 39. It is **21** more.”')],
        ('30 like cats. 20 like birds. How many more cats?', '10', '50'), use='linking cubes')], short='Football and Rugby'),
    Q('Class 3: 25 + 12 = 37', '37', [
    W('39', 'Went across, not down', 'Added the Football row: **25 + 14 = 39**. Class 3 is a **column**.', 'Class 3 is a column. Go down.', [
        S('Find Class 3', FT(hi=[(0, 1)]), '“Point to **Class 3** at the top.”'),
        S('Go down', FT(hi=[(None, 1)]), '“Slide your finger down: **25** and **12**.”'),
        S('Add the 2 parts', BM([(25, '25', 'b'), (12, '12', 'y')], top='37'), '“25 + 12 = 37. **37** children are in Class 3.”')],
        ('Red: 10 in Class A, 20 in B. Blue: 30, 5. Class A?', '40', '30'), use='a strip of paper'),
    W('25', 'Read only 1 number', 'Read the Football number and stopped. The **12** for Rugby is missing.', 'Add both numbers in the column.', [
        S('Look down the column', FT(hi=[(None, 1)]), '“Class 3 has 2 numbers. What are they?” (25 and 12)'),
        S('Make both', MM((B(25), 'Football'), (B(12), 'Rugby')), '“25 chose Football. **12** chose Rugby.”'),
        S('Put them together', B(37), '“25 + 12 = 37. **37** children are in Class 3.”')],
        ('Class A: 20 chose red, 14 chose blue. How many?', '34', '20'), use=BLOCKS)], short='Class 3')]

_o = g2_add_subtract.D['g2-add-within-20-pick-a-fast-way'][0]['wrong']
D['g2-add-within-20-pick-a-fast-way'] = [Q('9 + 6 = 15. One fast way: make 10', '15', [*_o,
    W('Circled use a double', 'Picked a way that is slow here', 'A double is fast when the numbers are close, like 6 + 7. 9 and 6 are not close.', '9 is close to 10, so make 10.', [
        S('Look at both numbers', NL(0, 10, 1, m=[(6, '6', 'b'), (9, '9', 'r')]), '“Which number is close to 10? **9**.”'),
        S('Make 10', F(9, 1), '“9 needs 1 more. Take **1** from the 6. Now 5 are left.”'),
        S('Add what is left', F(9, 6), '“10 and 5 more is 15. **9 + 6 = 15**”')],
        ('9 + 4: use a double or make 10?', 'make 10', 'use a double'), use='2 ten frames and counters')])]

_cu2 = 'A line ends at 4 on a 6-inch ruler and at 10 on a cm ruler. How long?'
_both = TB(['inches', 'cm'], [5, 13], h=1, hi=[(1, 1)])
D['g2-compare-units-inches-feet-yards-and-centimetres'] = [Q('5 inches, about 13 cm: bigger number is centimeters', '5, 13, centimeters', [
    W('Circled inches', 'Bigger unit, bigger number?', 'Thought the longer unit gives the bigger number. We need **fewer** long units.', 'Small unit, bigger number.', [
        S('Compare 1 inch and 1 cm', LB(('1 inch', 2.54, 'y'), ('1 cm', 1, 'b')), '“Which one is shorter? **1 cm**. So we need more of them.”'),
        S('Read both rulers', MM((RL(6, (0, 5), u='inches'), ' '), (RL(15, (0, 12.7), u='cm'), ' '), v=1), '“The same brush: **5** inches and about **13** cm.”'),
        S('Circle the bigger number', _both, '“13 is more than 5. Circle **centimeters**.”')],
        ('A ribbon is 2 feet, or 24 inches. Which unit has the bigger number?', 'inches', 'feet'), show=0, use='an inch and cm ruler'),
    W('12 cm', 'Stopped too early', 'Read **12**. The brush ends past 12, and it is nearer to 13.', 'Is the end nearer to 12 or 13?', [
        S('Look at the end', RL(15, (0, 12.7), u='cm'), '“The brush ends between 12 and 13.”'),
        S('Which one is nearer?', NL(11, 14, .5, t=[(11, '11'), (12, '12'), (13, '13'), (14, '14')], m=[(12.7, 'end', 'r')]), '“It is past halfway. It is nearer to **13**.”'),
        S('Write both lengths', _both, '“5 inches and about 13 cm. The bigger number is **centimeters**.”')],
        ('A line ends a little before 9 on a cm ruler. About how long?', '9 cm', '8 cm'), use='an inch and cm ruler'),
    W('13 inches', 'Read the wrong ruler', 'Read 13 on the cm ruler and wrote it for inches.', 'Read the unit on the ruler first.', [
        S('Point to the unit', RL(6, (0, 5), u='inches'), '“This ruler says **inches**. The brush ends at **5**.”'),
        S('Now read the other ruler', RL(15, (0, 12.7), u='cm'), '“This ruler says **cm**. The brush ends near **13**.”'),
        S('Write each number', _both, '“5 inches, about 13 cm. Circle **centimeters**.”')],
        (_cu2, '4 inches, 10 cm', '10 inches'), use='an inch and cm ruler')])]

_m = g2_1.D['g2-measure-and-estimate-in-inches-and-feet'][0]['wrong']
D['g2-measure-and-estimate-in-inches-and-feet'] = [Q('The spoon is 7 inches. A bed is about 6 feet', '7 inches and 6 feet', [
    next(w for w in _m if w['w'] == '6 inches'),
    W('8 inches', 'Read the end of the ruler', 'Read the last number on the ruler. The spoon stops at **7**.', 'Look where the spoon ends.', [
        S('Trace the spoon', RL(8, (0, 7), u='inches', w='spoon'), '“Start at 0. Stop when the spoon stops.”'),
        S('Read the number there', NL(0, 8, 1, m=[(7, 'spoon ends', 'r')]), '“The spoon ends at **7**. The ruler goes on to 8.”'),
        S('Write the length', TB(['spoon', '7 inches'], ['bed', '6 feet'], z=24, hi=[(0, 1)]), '“The spoon is **7 inches**. A bed is about 6 feet.”')],
        ('A pen starts at 0 and ends at 5 on a 6-inch ruler. How long?', '5 inches', '6 inches'), use='a ruler, a spoon'),
    next(w for w in _m if w['w'] == '6 meters')])]

_e = g2_2.D['g2-odd-and-even-numbers'][0]['wrong']
_dd = '13 or 14: write the even number as a double.'
D['g2-odd-and-even-numbers'] = [Q('15 is odd. 18 is even: 18 = 9 + 9', 'odd, 18 = 9 + 9', [
    W('17 = 8 + 9', 'The 2 parts are not equal', 'The sum is right, but 8 and 9 are **not equal**. A double has 2 equal parts, so 17 is odd.', 'A double has 2 equal parts.', [
        S('Make 17 in 2 rows', OB((9, 'c', 'b'), (8, 'c', 'y'), match=1), '“Does every counter have a partner? No. **17** is odd.”'),
        S('Make 18 in 2 rows', OB((9, 'c', 'b'), (9, 'c', 'y'), match=1), '“Now every counter has a partner. **18** is even.”'),
        S('Write the double', E('18 = **9 + 9**'), '“2 equal rows of 9. 15 is odd. **18 = 9 + 9**”')],
        (_dd, '14 = 7 + 7', '13 = 6 + 7'), use='18 counters'),
    next(w for w in _e if w['w'] == 'Even'),
    W('18 = 10 + 8', 'Did not write a double', 'Broke 18 into tens and ones. It is true, but a double has the **same** number 2 times.', 'Same number 2 times: 9 and 9.', [
        S('Make 10 and 8', OB((10, 'c', 'b'), (8, 'c', 'y')), '“10 and 8. Are the rows equal?” (No)'),
        S('Move 1 counter', OB((9, 'c', 'b'), (9, 'c', 'y')), '“Move 1 from the long row. Now each row has **9**.”'),
        S('Write the double', E('18 = **9 + 9**'), '“The same number 2 times. **18 = 9 + 9**”')],
        ('Write 14 as a double.', '14 = 7 + 7', '14 = 10 + 4'), use='18 counters')])]

_r = g2_1.D['g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form']
D['g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form'] = [Q('six hundred nine = 609', '609', [
    W('69', 'Left out the 0', 'Wrote 6 and 9. There are no tens, so **0** goes in the tens place.', 'No tens: write 0.', [
        S('Make six hundred nine', B(609), '“6 hundreds, 9 ones. How many tens?” (None)'),
        S('Write a digit in each place', V(['6', '0', '9'], hi=1), '“No tens. Write **0** here.”'),
        S('Read it', E('six hundred nine', '**609**'), '“6 hundreds, 0 tens, 9 ones. **609**”')],
        ('Write four hundred three.', '403', '43'), use=BLOCKS),
    W('6009', 'Wrote 600, then 9', 'Wrote 600 and then 9. There are only 3 places.', '3 places: hundreds, tens, ones.', [
        S('Make the 2 parts', MM((B(600), '600'), (B(9), '9')), '“6 hundreds and 9 ones.”'),
        S('Use 3 places', V(['6', '0', '9'], hi=2), '“1 digit in each place. The **9** goes in the ones.”'),
        S('Write it', E('600 + 9 = **609**'), '“Six hundred nine is **609**.”')],
        ('Write four hundred three.', '403', '4003'), use=BLOCKS)], short='six hundred nine'),
    Q('359 = 300 + 50 + 9, three hundred fifty-nine', '300 + 50 + 9', [
    dict(_r[1]['wrong'][0], means='Wrote the digits, not what they are worth.', short='3 is 300. 5 is 50.'),
    dict(_r[2]['wrong'][0], name='Left out a word', means='Wrote “three fifty-nine”. The 3 is 3 **hundreds**.', short='Say the place: three hundred.')], short='359 in 2 ways')]
