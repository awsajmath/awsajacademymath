"""Grade 1 mass, volume and temperature: the wrong answers of the exits that goal_match changed."""
from kit import *
import g1_2, g1_3
from g1_3 import dial, beaker, jumps

D = {}

# ================================================================ mass
D['g1-compare-mass'] = [Q('The cup is lighter. Its side is up', 'lighter; its side is up', [
    W('Circled heavier', 'Thought up means heavy', 'Thought the side that is **up** is heavier. On a scale the heavy side goes **down**.', 'Heavy goes down. Light goes up.', [
        S('Hold 2 things', E('heavy: **down**', 'light: **up**'), '“Hold a book and a paper. Which hand goes **down**? The heavy one.”'),
        S('Look at the scale', BS('cup', 'book', 'r'), '“The cup is **up**. The book is **down**.”'),
        S('Say the word and why', E('The cup is **lighter**.', 'Its side is **up**.'), '“The cup is **lighter**. I know because its side is **up**.”')],
        ('On a scale a pen is up and a box is down. Which is heavier?', 'the box', 'the pen'), use='a scale, a cup, a book'),
    W('Because it is small', 'Looked at the size', 'Used the size, not the scale. A small thing can be heavy and a big thing can be light.', 'Look at the scale, not at the size.', [
        S('Show small and heavy', BS('small rock', 'big sponge', 'l'), '“The rock is small. But its side is **down**. It is heavier.”'),
        S('Look at the scale', BS('cup', 'book', 'r'), '“Which side is up? The **cup** side.”'),
        S('Say why', E('I know because', 'its side is **up**.'), '“The cup is **lighter**. I know because its side is **up**.”')],
        ('A big sponge is up. A small rock is down. Which is lighter?', 'the sponge', 'the rock'), show=0, use='a scale, a sponge, a rock'),
    W('Gave no reason', 'Did not say why', 'Circled a word but left “I know because” empty. The reason is what you **see** on the scale.', 'Say what you see: up or down.', [
        S('Point to the cup side', BS('cup', 'book', 'r'), '“What do you see? Is the cup side up or down?” (up)'),
        S('Match what we see', TB(['side is up', 'lighter'], ['side is down', 'heavier'], z=24, hi=[(0, None)]), '“Up means **lighter**. Down means **heavier**.”'),
        S('Say all of it', E('The cup is **lighter**.', 'Its side is **up**.'), '“The cup is **lighter**. I know because its side is **up**.”')],
        ('A key is up. A shoe is down. Why is the shoe heavier?', 'its side is down', 'no reason'), use='a scale, a cup, a book')])]

K13 = lambda **o: dial(13, 20, 2, 1, 'kg', **o)
def step13(**o): return NL(10, 16, 1, t=[(10, '10'), (12, '12'), (14, '14'), (16, '16')], **o)
_kg = 'A scale has a mark for each kg. The pointer is 1 mark after 6. Mass?'
D['g1-measure-in-kilograms'] = [Q('The pointer is 1 mark after 12: 13 kg', '13 kg', [
    W('12 kg', 'Read the number before', 'Read **12**, the number before the pointer. The pointer is 1 mark after 12.', 'Start at 12. Count on 1 mark.', [
        S('Look at the pointer', K13(), '“Is the pointer right on 12?” (No) “It is after 12.”'),
        S('Count on 1 mark', step13(j=[(12, 13, '+ 1')]), '“Start at **12**. 1 more mark.”'),
        S('Say the mass', step13(m=[(13, '13 kg', 'r')]), '“12 and 1 more is 13. The mass is **13 kg**.”')], (_kg, '7 kg', '6 kg'), use='a scale, a number line'),
    W('14 kg', 'Read the next number', 'Read **14**, the next number. The pointer has not reached 14 yet.', 'It is between 12 and 14: 13.', [
        S('Follow the numbers', K13(), '“Start at 0: 2, 4, 6, 8, 10, 12 ... stop at the pointer.”'),
        S('Find it between 2 numbers', step13(m=[(13, '?', 'r')]), '“It is after 12 and before 14.”'),
        S('Say the number between', TB(['12', '13', '14'], hi=[(0, 1)]), '“12, **13**, 14. The mass is **13 kg**.”')], (_kg, '7 kg', '8 kg'), use='a scale, a number line'),
    W('15 kg', 'Counted the wrong way', 'Started at 14 and counted on 1: **15**. But the pointer is **before** 14.', 'The numbers go up from 0. 13 comes before 14.', [
        S('Follow the numbers', K13(), '“Go from 0 the way the numbers go up. Stop at the pointer.”'),
        S('Start at the number before', step13(j=[(12, 13, '+ 1')]), '“The pointer has passed **12**. Count on from 12.”'),
        S('Say the mass', step13(m=[(13, '13 kg', 'r')]), '“1 mark after 12 is 13. The mass is **13 kg**.”')], ('A mark for each kg. The pointer is 1 mark before 8. Mass?', '7 kg', '9 kg'), use='a scale, a number line')])]

_r = 'Rice 60 kg, sugar 10 kg. How much heavier?'
D['g1-four-operations-with-mass'] = [g1_3.D['g1-four-operations-with-mass'][0], Q('70 kg is 40 kg heavier than 30 kg', '40 kg', [
    W('100 kg', 'Added', 'Added: **70 + 30 = 100**. That is the total, not how much heavier.', 'How much heavier: find the gap.', [
        S('Compare the 2 bags', BS('70 kg', '30 kg', 'l'), '“The rice is heavier. How much **more** is it?”'),
        S('Draw 2 bars', BM([(7, '70 kg', 'b')], [(3, '30 kg', 'y'), (4, '?', 'd')], l=['rice', 'flour']), '“Point to the gap. That is how much heavier.”'),
        S('Subtract', BM([(7, '70 kg', 'b')], [(3, '30 kg', 'y'), (4, '40 kg', 'r')], l=['rice', 'flour']), '“70 − 30 = 40. The rice is **40 kg** heavier.”')], (_r, '50 kg', '70 kg'), use='7 cubes and 3 cubes'),
    W('4 kg', 'Forgot the tens', 'Took away **7 − 3 = 4** and wrote 4. But it is 4 **tens**.', '7 tens − 3 tens is 4 tens.', [
        S('Make 70', B(70), '“70 is 7 **tens**.”'),
        S('Take away 30', B(70, x={'t': 3}), '“30 is 3 tens. Take them away. **4 tens** are left.”'),
        S('Write tens and ones', V(['4', '0'], hi=0), '“4 tens and 0 ones is 40. It is **40 kg** heavier.”')], (_r, '50 kg', '5 kg'), use=BLOCKS)], short='70 kg and 30 kg')]


# ================================================================ volume and capacity
AB = lambda: JG((8, 10, 'A'), (4, 10, 'B'))
D['g1-compare-volume-and-capacity'] = [Q('A has more water: A > B. The pot holds more', '>; pot', [
    W('A < B', 'Turned the sign round', 'The sign opens to B. But A has **more** water. It must open to A.', 'The open side goes to the one with more.', [
        S('Find the one with more', AB(), '“Which one has **more** water? A.”'),
        S('Look at the sign', E('more **>** less'), '“The **open** side looks at the one with more.”'),
        S('Write the sign', E('A ((>)) B'), '“A has more than B. The sign opens to **A**.”')],
        ('Cup A is almost empty. Cup B is full. Write <, > or =.', 'A < B', 'A > B'), use='2 cups with water'),
    W('A = B', 'Compared the glasses', 'Saw 2 glasses of the **same size**. We compare the water inside.', 'Look at how high the water is.', [
        S('Look at the empty glasses', JG((0, 10, 'A'), (0, 10, 'B')), '“When they are empty, they are the same.”'),
        S('Look at the water', AB(), '“Is the water the same?” (No) “A is **higher**.”'),
        S('Write the sign', E('A ((>)) B'), '“A has more water. The sign opens to **A**.”')],
        ('2 cups are the same size. A is full, B has a little water. Sign?', 'A > B', 'A = B'), use='2 cups with water'),
    W('mug', 'Thought of a drink', 'Chose the mug because we drink from it. Capacity is the **most** it can hold.', 'Pour the mug into the pot. The pot is not full.', [
        S('Say what capacity means', E('capacity:', 'the **most** it can hold'), '“Capacity is the most it can hold.”'),
        S('Pour 1 mug into the pot', JG((2, 10, 'pot')), '“1 mug of water. Is the pot full?” (No)'),
        S('Fill the pot', JG((10, 10, 'pot')), '“It needs many mugs. The **pot** has the greater capacity.”')],
        ('A spoon and a bucket. Which has the greater capacity?', 'the bucket', 'the spoon'), use='a mug, a pot, water')])]

JM = lambda **o: beaker(75, 100, 5, 20, 'mL', **o)
def ml(**o): return NL(60, 80, 5, t=[(60, '60'), (80, '80')], **o)
_ml = 'A beaker has a line for each 5 mL. The water is 2 lines above 20. Volume?'
D['g1-measure-in-millilitres'] = [Q('The water is 3 lines above 60: 75 mL', '75 mL', [
    W('63 mL', 'Counted each line as 1', 'Counted 3 lines after 60 as 61, 62, **63**. Each line is worth 5 mL.', '4 steps make 20 mL, so each step is 5.', [
        S('Count the steps', ml(j=[(60 + 5 * i, 65 + 5 * i, str(i + 1)) for i in range(4)]), '“How many steps from 60 to 80? **4**.”'),
        S('Find 1 step', ml(j=[(60 + 5 * i, 65 + 5 * i, '+ 5') for i in range(4)]), '“5, 10, 15, 20. Each step is **5** mL.”'),
        S('Count on from 60', JM(num=[(75, '75 mL')]), '“60 ... 65, 70, **75**. The volume is **75 mL**.”')], (_ml, '30 mL', '22 mL'), use='a beaker and water'),
    W('80 mL', 'Read the nearest number', 'Read **80**, the number near the water. The water is 1 line below 80.', 'Look at the top of the water, then count.', [
        S('Find the top of the water', JM(num=[(75, '?')]), '“Is the water right on 80?” (No) “It is below 80.”'),
        S('Start at 60', ml(j=[(60, 65, '+ 5'), (65, 70, '+ 5'), (70, 75, '+ 5')]), '“The water has passed 60. Count on in 5s.”'),
        S('Read the line', JM(num=[(75, '75 mL')]), '“65, 70, 75. The volume is **75 mL**.”')], ('A line for each 5 mL. The water is 1 line below 40. Volume?', '35 mL', '40 mL'), use='a beaker and water'),
    W('90 mL', 'Counted each line as 10', 'Counted 3 lines after 60 and said 10 for each one: 70, 80, **90**. But 80 is above the water.', 'From 60 to 80 is 4 steps of 5, not 10.', [
        S('Check with 80', JM(num=[(75, '?')]), '“The water is below 80. So it cannot be 90.”'),
        S('Find 1 step', ml(j=[(60 + 5 * i, 65 + 5 * i, '+ 5') for i in range(4)]), '“4 steps make 20. Each step is **5**.”'),
        S('Count on from 60', JM(num=[(75, '75 mL')]), '“65, 70, **75**. The volume is **75 mL**.”')], (_ml, '30 mL', '40 mL'), use='a beaker and water')])]

JL = lambda **o: beaker(25, 30, 5, 10, 'L', **o)
D['g1-measure-in-litres'] = [Q('Each line is 5 L. The volume is 25 L', '5 L; 25 L', [
    W('1 L; 21 L', 'Counted each line as 1', 'Said each line is 1 L. Then 1 line after 20 is **21**. But 2 lines make 10 L.', '2 lines from 0 to 10: each line is 5 L.', [
        S('Count the lines to 10', JL(num=[(5, '1'), (10, '2')]), '“How many lines from 0 to 10? **2**.”'),
        S('Share 10 into 2', PW(10, 5, 5), '“5 and 5 make 10. Each line is **5 L**.”'),
        S('Count on from 20', JL(num=[(20, '20'), (25, '25 L')]), '“20 and 5 more is 25. The volume is **25 L**.”')],
        ('2 lines from 0 to 10 L. The water is 1 line above 10. How much?', '15 L', '11 L'), use='a pitcher, 10 cubes'),
    W('30 L', 'Read the top number', 'Read **30**, the top number. That is a full pitcher. The water stops 1 line below it.', 'Read where the water stops.', [
        S('Compare full and not full', JG((30, 30, 'full'), (25, 30, 'this one')), '“Is this pitcher full?” (No)'),
        S('Find the top of the water', JL(num=[(25, '?')]), '“Put a finger on the top of the **water**. It is above 20.”'),
        S('Read the line', JL(num=[(20, '20'), (25, '25 L')]), '“Each line is 5 L. 20, 25. The volume is **25 L**.”')],
        ('A pitcher goes up to 20 L. The water is level with 10. How much?', '10 L', '20 L'), use='a pitcher and water')], short='Read the volume'),
    g1_3.D['g1-measure-in-litres'][1]]

_t = '8 bottles of 10 L. Share into 2 tanks. Each?'
D['g1-four-operations-with-volume-and-capacity'] = [g1_2.D['g1-four-operations-with-volume-and-capacity'][0], Q('6 × 10 L = 60 L. Each of 2 tanks: 30 L', '60 L; 30 L', [
    W('16 L; 8 L', 'Added 6 and 10', 'Added: **6 + 10 = 16**. But 6 is how many bottles.', 'Count 10 for each bottle.', [
        S('Draw the 6 bottles', G(1, 1, 1, 1, 1, 1, t='sq', w='10 L'), '“6 bottles. **10 L** in each one.”'),
        S('Count in 10s', NL(0, 60, 10, j=[(10 * i, 10 * i + 10, str(i + 1)) for i in range(6)]), '“10, 20, 30, 40, 50, **60**. The total is 60 L.”'),
        S('Share into 2 tanks', BM([(3, '30 L', 'b'), (3, '30 L', 'y')], top='60 L'), '“2 equal parts. The total is **60 L**. Each tank: **30 L**.”')],
        (_t, '40 L', '9 L'), use='6 ten rods'),
    W('60 L; 58 L', 'Took away 2', 'Subtracted: **60 − 2 = 58**. But 2 is how many tanks.', 'Share: the same in each tank.', [
        S('Make 60', B(60), '“60 L is 6 tens.”'),
        S('Share into 2 tanks', G(3, 3, t='sq', w=['tank 1', 'tank 2']), '“1 square is 1 ten. **3 tens** in each tank.”'),
        S('Check', BM([(3, '30 L', 'b'), (3, '30 L', 'y')], top='60 L'), '“30 + 30 = 60. Each tank has **30 L**.”')],
        (_t, '40 L', '78 L'), use='6 ten rods, 2 cups')], short='6 bottles, 2 tanks')]
