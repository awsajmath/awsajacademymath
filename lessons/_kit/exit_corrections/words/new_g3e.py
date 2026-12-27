"""Grade 3, batch g3e of goal_match: the wrong answers of the changed exit tickets."""
from kit import *
import g3_1, g3_2
from g3_1 import count

D = {}
TILES = 'square tiles'

# ---------------------------------------------------------------- graphs
SP = lambda **o: BG(('Chess', 4), ('Tennis', 7), ('Judo', 10), step=2, max=10, **o)
D['g3-interpret-charts'] = [Q('The tennis bar is halfway from 6 to 8: 7', '7', [
    W('6', 'Read the line below', 'Read the line under the top of the bar, **6**. The bar goes past 6.', 'Past 6, not up to 8: it is 7.', [
        S('Look at the top of the bar', SP(hi=1), '“Is the top on a line, or between 2 lines?” (Between)'),
        S('Find halfway', NL(6, 8, 1, j=[(6, 7, '+ 1'), (7, 8, '+ 1')]), '“The scale goes up in 2s. Halfway from 6 to 8 is **7**.”'),
        S('Say the answer', LB(('Tennis', 7, 'o', '7')), '“**7** children chose tennis.”')],
        ('A scale goes up in 2s. A bar ends halfway from 2 to 4. Read it.', '3', '2'), use='a ruler to go across'),
    W('3 and a half', 'Counted the spaces', 'Counted each space on the scale as 1. Each space is **2** children.', 'Read the scale: it goes up in 2s.', [
        S('Read the scale', NL(0, 10, 2), '“0, 2, 4, 6, 8, 10. How much is each jump?” (2)'),
        S('Count up to the bar', NL(0, 8, 1, t=[(k, str(k)) for k in range(0, 9, 2)], j=[(0, 2, '2'), (2, 4, '2'), (4, 6, '2'), (6, 7, '1')]), '“2, 4, 6 and 1 more is **7**.”'),
        S('Say the answer', LB(('Tennis', 7, 'o', '7')), '“**7** children chose tennis.”')],
        ('A scale goes up in 2s. A bar is 2 and a half spaces high. Read it.', '5', '2 and a half'), use='a ruler to go across')], short='The bar graph'),
    g3_2.D['g3-interpret-charts'][1]]

PG = lambda: BG(('Red', 12), ('Blue', 9), g='pic', key=4)
D['g3-comparison-sum-and-difference'] = [g3_2.D['g3-comparison-sum-and-difference'][0], Q('Red 12 and Blue 9: 21 points', '21', [
    W('24', 'Counted a quarter as 4', 'Counted the quarter circle as a whole circle: Blue 12, so **12 + 12 = 24**.', 'A quarter of 4 points is 1 point.', [
        S('Look at 1 whole circle', FC((4, 4, '4 points')), '“1 whole circle is **4** points.”'),
        S('Look at a quarter', FC((1, 4, '1 point')), '“1 of 4 equal parts. That is only **1** point.”'),
        S('Add the 2 rows', BM([(12, 'Red 12', 'r'), (9, 'Blue 9', 'b')], top='21'), '“Blue is 4 + 4 + 1 = 9. 12 + 9 = **21** points.”')],
        ('1 star = 4 books. How many books are 2 stars and a quarter?', '9', '12'), use='a paper circle cut in 4'),
    W('3', 'Subtracted', 'Subtracted: **12 − 9 = 3**. “In all” means put together.', '“In all”: put together and add.', [
        S('Read the 2 rows', PG(), '“Red is 12. Blue is 9.”'),
        S('Put them together', BM([(12, '12', 'r'), (9, '9', 'b')], top='?'), '“**In all** means both rows together.”'),
        S('Add', E('12 + 9 = **21**'), '“There are **21** points in all.”')],
        ('Red has 8 points. Blue has 5 points. How many in all?', '13', '3'), use='counters')], short='In all')]

LGR = lambda *d: BG(*[(f'Hour {i}', v) for i, v in d], g='line', step=10, max=60)
OKL = LGR((1, 20), (2, 50), (3, 40), (4, 60))
PT = lambda *p, **o: CO(5, 7, nonum=1, pt=[(x, y, w, c) for x, y, w, c in p], **o)
CARS = lambda *hi: TB(['Hour', '1', '2', '3', '4'], ['Cars', '20', '50', '40', '60'], hi=[(None, h) for h in hi])
D['g3-draw-line-graphs'] = [Q('Points (1, 20), (2, 50), (3, 40), (4, 60)', '4 points, joined', [
    W('Put hour 2 at 40', 'Stopped at the wrong line', 'Went up from hour 2 but stopped 1 line too low, at 40. The table says 50.', 'Go up to 50. Read the number at the side.', [
        S('Read the table', CARS(2), '“Hour 2. How many cars?” (50)'),
        S('Go across, then up', PT((2, 5, '50', 'r'), ar=[(0, 0, 2, 0), (2, 0, 2, 5)]), '“Across to hour 2. Up: 10, 20, 30, 40, **50**.”'),
        S('Join the 4 points', OKL, '“20, **50**, 40, 60. Join them with a ruler.”')],
        ('Hour 3 has 30 cars. The lines go up in 10s. How many lines up?', '3 lines', '2 lines'), use='squared paper, a ruler'),
    W('Drew bars', 'Made a bar graph', 'Drew a bar for each hour. A line graph has 1 point for each hour and a line to join them.', 'Mark points. Then join them.', [
        S('Mark 1 point', PT((1, 2, '20', 'r'), ar=[(0, 0, 1, 0), (1, 0, 1, 2)]), '“Hour 1 is 20 cars. I mark only **1 point**.”'),
        S('Mark all 4 points', PT((1, 2, '20', 'b'), (2, 5, '50', 'b'), (3, 4, '40', 'b'), (4, 6, '60', 'b')), '“1 point for each hour. **4** points.”'),
        S('Join them with a ruler', OKL, '“Now I join them in order. It is a **line** graph.”')],
        ('A table has 5 days. How many points are on the line graph?', '5 points', '5 bars'), use='squared paper, a ruler'),
    W('Did not join', 'Points but no line', 'Marked the 4 points in the right places, but did not join them.', 'Join the points in order with a ruler.', [
        S('Check the points', PT((1, 2, '20', 'b'), (2, 5, '50', 'b'), (3, 4, '40', 'b'), (4, 6, '60', 'b')), '“The 4 points are right. What is missing?” (The line)'),
        S('Join the first 2', LGR((1, 20), (2, 50)), '“Put the ruler on hour 1 and hour 2. Draw a line.”'),
        S('Join all 4 in order', OKL, '“Hour 2 to hour 3. Hour 3 to hour 4. Now it is a **line** graph.”')],
        ('A graph has 3 points. What do you draw next?', 'lines to join them', 'nothing'), use='a ruler')])]

AB = lambda *ar: CO(6, 6, pt=[(5, 5, 'A'), (3, 1, 'B')], ar=list(ar))
D['g3-describe-translation-on-a-grid'] = [Q('A to B is 2 squares left, 4 squares down', '2 left, 4 down', [
    W('3 left, 5 down', 'Counted the lines', 'Counted the line where A is as 1. The first jump **lands** on 1.', 'Start at A. Count the jumps.', [
        S('Put a finger on A', AB(), '“This is the start. I have not moved: **0**.”'),
        S('Jump left', AB((5, 5, 4, 5), (4, 5, 3, 5)), '“Jump: 1. Jump: **2**. Now I am above B.”'),
        S('Jump down', AB((5, 5, 3, 5), (3, 5, 3, 4), (3, 4, 3, 3), (3, 3, 3, 2), (3, 2, 3, 1)), '“1, 2, 3, **4**. It is **2 squares left, 4 squares down**.”')],
        ('C is at (4, 4). D is at (1, 2). Describe C to D.', '3 left, 2 down', '4 left, 3 down'), use='squared paper, a counter'),
    W('2 right, 4 up', 'Went from B to A', 'Counted well, but started at B. The question says from A **to** B.', 'Start at the first letter.', [
        S('Circle the start', E('from ((A)) to B'), '“Where do we start? At **A**. Where do we end? At B.”'),
        S('Move from A to B', AB((5, 5, 3, 5), (3, 5, 3, 1)), '“Which way do the arrows go? **Left**, then **down**.”'),
        S('Say both parts', TB(['across', 'then'], ['2 left', '4 down'], h=1, z=26), '“**2 squares left, 4 squares down**.”')],
        ('C is at (4, 4). D is at (1, 2). Describe C to D.', '3 left, 2 down', '3 right, 2 up'), use='squared paper, a counter'),
    W('2 squares left', 'Forgot to go down', 'Described only the move across. B is also 4 squares **below** A.', 'Two parts: across, then up or down.', [
        S('Move 2 left', AB((5, 5, 3, 5)), '“2 squares left. Am I at B?” (No)'),
        S('Now go down', AB((5, 5, 3, 5), (3, 5, 3, 1)), '“Count down to B: 1, 2, 3, **4**.”'),
        S('Say both parts', TB(['across', 'then'], ['2 left', '4 down'], h=1, z=26), '“**2 squares left, 4 squares down**.”')],
        ('C is at (4, 4). D is at (1, 2). Describe C to D.', '3 left, 2 down', '3 left'), use='squared paper, a counter')])]

# ---------------------------------------------------------------- area
D['g3-area-as-multiplication'] = [g3_2.D['g3-area-as-multiplication'][0], Q('Room 6 m by 8 m: 6 × 8 = 48 square m', '48', [
    W('14', 'Added the 2 sides', 'Added the sides: **6 + 8 = 14**.', '6 rows of 8 squares. Multiply.', [
        S('Look at the room', g3_2.rec(8, 6, ['8 m', '6 m'], k=18), '“One side is 8 m. The other side is 6 m.”'),
        S('Put squares on it', A(6, 8, sq=1, lb=1), '“6 rows. 8 squares in each row. 14 squares do not fill it.”'),
        S('Multiply', E('6 × 8 = **48**'), '“6 rows of 8. The area is **48** square m.”')],
        ('A mat is 3 m by 6 m. Find its area.', '18', '9'), use='squared paper'),
    W('40', '1 row short', 'Counted 8 only 5 times: **5 × 8 = 40**. The room needs 6 rows of 8.', 'Count in 8s. Stop after 6 jumps.', [
        S('Show 6 rows of 8', A(6, 8, sq=1, lb=1), '“6 rows. Each row has 8.”'),
        S('Count in 8s', HC(8, 48, by=8, c=3, hi=[48]), '“Touch 1 box for each row. **6** boxes. The last one is **48**.”'),
        S('Write the fact', E('6 × 8 = **48**'), '“The area is **48** square m.”')],
        ('A mat is 4 m by 8 m. Find its area.', '32', '24'), use='squared paper')], short='The room')]

# ---------------------------------------------------------------- line plot
LPL = lambda *v, **o: BG(('1', v[0]), ('1 1/2', v[1]), ('2', v[2]), ('2 1/2', v[3]), ('3', v[4]), g='dots', **o)
CRA = lambda n, w: RL(3, at=(0, n), u='in', sub=2, w=w)
OKP = LPL(0, 2, 0, 1, 0)
D['g3-build-a-line-plot-from-inch-measurements'] = [Q('A 2 1/2, B 1 1/2, C 1 1/2 inches: 3 X marks', '2 X at 1 1/2, 1 X at 2 1/2', [
    W('Put X at 1, 1 and 2', 'Read only whole inches', 'Read 1 1/2 as 1 and 2 1/2 as 2. The crayons end at a **half** mark.', 'Look at the mark: is it a half?', [
        S('Measure crayon A', CRA(2.5, 'A'), '“It goes past 2, but not to 3. It is **2 1/2** inches.”'),
        S('Measure crayon B', CRA(1.5, 'B'), '“It goes past 1, but not to 2. It is **1 1/2** inches. C is the same.”'),
        S('Draw the X marks', OKP, '“**2 X** above 1 1/2 and **1 X** above 2 1/2.”')],
        ('A pen ends halfway from 3 to 4 inches. How long is it?', '3 1/2 inches', '3 inches'), use='an inch ruler, crayons'),
    W('Drew 1 X at 1 1/2', 'Missed crayon C', 'Drew 1 X for each number, not for each crayon. B and C are both 1 1/2 inches.', '3 crayons, so 3 X marks.', [
        S('Count the crayons', LB(('A', 2.5, 'r', '2 1/2'), ('B', 1.5, 'r', '1 1/2'), ('C', 1.5, 'r', '1 1/2')), '“3 crayons. B and C are the **same** length.”'),
        S('Draw X for A and B', LPL(0, 1, 0, 1, 0), '“1 X for A. 1 X for B. Where does C go?”'),
        S('Put C on top', OKP, '“C is 1 1/2 too. Its X goes **on top**. 3 X marks.”')],
        ('Lengths: 2, 3, 3, 3 inches. How many X marks?', '4', '2'), use='crayons, sticky notes')])]

# ---------------------------------------------------------------- multiply or divide
D['g3-one-step-multiplication-and-division-word-problems'] = [Q('3 × 8 = 24 pencils; 35 ÷ 5 = 7 cards each', '24 and 7', [
    W('11 pencils', 'Added 3 and 8', 'Added: **3 + 8 = 11**. But 3 is the number of boxes, and **each** box has 8 pencils.', '“8 each” means groups of 8.', [
        S('Draw the 3 boxes', G(8, 8, 8, t='pencil', w='box'), '“**Each** box has 8 pencils. Can 3 boxes have only 11?” (No)'), S('Count in 8s', count(8, 3), '“1 box: 8. 2 boxes: 16. 3 boxes: **24**.”'),
        S('Write it with ×', A(3, 8, lb=1), '“3 groups of 8. **3 × 8 = 24** pencils.”')], ('4 bags have 6 dates each. How many dates?', '24', '10'), use='counters'),
    W('30 cards each', 'Subtracted 5', 'Took away 5 one time: **35 − 5 = 30**. Sharing means 5 **equal** groups.', 'Share: divide by the number of friends.', [
        S('Draw the bar', BM([(7, '?'), (7, '?'), (7, '?'), (7, '?'), (7, '?')], top='35'), '“35 is the total. 5 friends: 5 **equal** parts.”'), S('Share the cards', G(7, 7, 7, 7, 7), '“1 card for each friend, again and again. Each friend gets **7**.”'),
        S('Write it with ÷', E('35 ÷ 5 = **7**'), '“Check: 5 × 7 = 35. Each friend gets **7** cards.”')], ('Share 20 dates between 4 friends. How many each?', '5', '16'), use='35 counters'),
    W('40 cards each', 'Added 35 and 5', 'Added: **35 + 5 = 40**. The cards are shared, so each friend gets **fewer** than 35.', 'We know the total. We share it.', [
        S('Find the total', E('((35)) cards', '5 friends share'), '“35 is **all** the cards. Can 1 friend get 40?” (No)'), S('Share the cards', G(7, 7, 7, 7, 7), '“5 equal groups. Each group has **7**.”'),
        S('Write it with ÷', E('35 ÷ 5 = **7**'), '“Check: 5 × 7 = 35. Each friend gets **7** cards.”')], ('Share 20 dates between 4 friends. How many each?', '5', '24'), use='35 counters')])]

# ---------------------------------------------------------------- equal parts
D['g3-partition-shapes-into-equal-areas'] = [Q('12 squares in 6 equal parts: 1 part is 1/6', '1/6', [
    W('6', 'Wrote how many parts', 'Wrote the number of parts, 6. The question asks for the fraction of **1** part.', '1 part out of 6 equal parts is 1/6.', [
        S('Count the parts', FR((0, 6)), '“The rectangle has **6** equal parts.”'),
        S('Color 1 part', FR((1, 6)), '“We look at only **1** part.”'),
        S('Write the fraction', FR((1, 6, '1/6')), '“1 part out of 6 parts. Each part is **1/6**.”')],
        ('A bar has 4 equal parts. What fraction is 1 part?', '1/4', '4'), use=TILES),
    W('1/12', 'Counted the squares', 'Counted all 12 small squares as parts. We split into 6 parts, and each part has 2 squares.', 'Count the parts, not the squares.', [
        S('Count the squares', A(2, 6, sq=1, num=1), '“12 squares. We need only **6** equal parts.”'),
        S('Put 2 squares in each part', SQ('bygrpo', 'bygrpo'), '“6 parts. Each part has **2** squares.”'),
        S('Name 1 part', FR((1, 6, '1/6')), '“1 of the 6 equal parts is **1/6**.”')],
        ('8 squares are split into 4 equal parts. What fraction is 1 part?', '1/4', '1/8'), use=TILES)], short='Split and name'),
    g3_2.D['g3-partition-shapes-into-equal-areas'][1]]

# ---------------------------------------------------------------- patterns, properties, two steps
D['g3-patterns-on-the-multiplication-table'] = [g3_1.D['g3-patterns-on-the-multiplication-table'][0], Q('5 × 8 is even because 8 is even', 'even, 8 is even', [
    g3_1.D['g3-patterns-on-the-multiplication-table'][1]['wrong'][0],
    W('because 5 is even', 'Named the wrong factor', 'Circled even, but gave 5 as the reason. 5 is **odd**: 1 is left alone.', 'Look for the factor that makes pairs.', [
        S('Put 5 in pairs', OB((2, 'c', 'b'), (2, 'c', 'b'), (1, 'c', 'r')), '“2, 2 and 1 alone. 5 is **odd**.”'),
        S('Put 8 in pairs', A(4, 2), '“4 pairs. None is left over. 8 is **even**.”'),
        S('Say the reason', E('5 × ((8)) = 40'), '“5 × 8 is **even** because **8 is even**.”')],
        ('7 × 6 is even. Which factor tells you?', '6', '7'), use='13 counters')], short='5 × 8: why even?')]

D['g3-properties-of-multiplication-commutative-identity-and-distributive'] = [g3_1.D['g3-properties-of-multiplication-commutative-identity-and-distributive'][0], Q('8 × 6 = 48 and 37 × 1 = 37', '48 and 37', [
    W('38', 'Added 1', 'Added: **37 + 1 = 38**. × 1 means 1 group, so the number stays the same.', '× 1 keeps the number.', [
        S('Show 5 × 1', G(1, 1, 1, 1, 1), '“5 groups of 1. How many?” (5) “5 × 1 = 5.”'),
        S('Try more numbers', TB(['5 × 1', '10 × 1', '20 × 1'], ['5', '10', '20'], z=26), '“What does × 1 do?” (It keeps the number.)'),
        S('Write the answer', E('37 × 1 = **37**'), '“37 groups of 1 is **37**.”')],
        ('52 × 1 =', '52', '53'), use='counters'),
    W('14', 'Added 8 and 6', 'Added: **8 + 6 = 14**. 8 × 6 has the same dots as 6 × 8.', 'Turn the array: the dots stay.', [
        S('Show 6 × 8', A(6, 8, lb=1), '“6 rows of 8. We know it is **48**.”'),
        S('Turn it', A(8, 6, lb=1), '“Now 8 rows of 6. Did any dot go away?” (No)'),
        S('Write the answer', E('6 × 8 = 48', '8 × 6 = **48**'), '“The same dots: **48**.”')],
        ('4 × 9 = 36. Find 9 × 4.', '36', '13'), use='counters')], short='8 × 6 and 37 × 1')]

D['g3-two-step-word-problems-with-the-four-operations'] = [g3_1.D['g3-two-step-word-problems-with-the-four-operations'][0], Q('45 pens, 6 used: 51 left does not make sense', 'does not make sense', [
    W('Circled makes sense', 'Added the 6 pens', 'Added the used pens: **45 + 6 = 51**. Used pens are gone, so fewer are left.', 'Used: fewer than at the start.', [
        S('Find the start', BM([(9, '9'), (9, '9'), (9, '9'), (9, '9'), (9, '9')], top='45'), '“5 boxes of 9. **45** pens at the start.”'),
        S('Take some away', BM([(39, '?', 'b'), (6, '6 used', 'd')], top='45'), '“6 are used. Are there more pens now, or fewer?” (Fewer)'),
        S('Compare', LB(('Start', 45, 'o', '45'), ('Ali', 51, 'r', '51')), '“51 is more than 45. It **does not make sense**.”')],
        ('20 dates. 5 are eaten. Someone says 25 are left. Does it make sense?', 'No', 'Yes'), show=2, use='cubes'),
    W('14 pens at the start', 'Added 5 and 9', 'Added: **5 + 9 = 14**. There are 5 boxes with 9 pens in **each** box.', '5 groups of 9: multiply.', [
        S('Draw the boxes', G(9, 9, 9, 9, 9), '“**Each** box has 9 pens. Can 5 boxes have only 14?” (No)'),
        S('Count in 9s', count(9, 5), '“9, 18, 27, 36, **45**.”'),
        S('Compare', E('5 × 9 = **45**', '51 is more than 45'), '“45 at the start. 51 left **does not make sense**.”')],
        ('3 boxes have 6 pens each. How many pens at the start?', '18', '9'), use='counters')], short='Does it make sense?')]
