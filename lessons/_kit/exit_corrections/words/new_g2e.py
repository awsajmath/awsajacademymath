from kit import *
import g2_1, g2_2, g2_3
from g2_1 import day
from g2_2 import turn, tl, box3, net
from g2_3 import BOTH, SUN, TREE, HO, VE, PAR, PER, CORNER

D = {}
T5 = [(24 * i, 24 * i + 24, '+ 24') for i in range(5)]
D['g2-days-and-hours'] = [Q('1 day = 24 hours, 120 hours = 5 days', '24 and 5', [
    W('12', 'Counted one turn of the clock', 'The clock shows 12 hours. But the short hand goes around **2 times** in one day.', '12 hours a.m. and 12 hours p.m.', [
        S('Look at the clock', CK((12, 0), hi='h'), '“One time around is **12** hours. Is that the whole day?” (No)'), S('Show the whole day', day((6, 'round 1'), (18, 'round 2')), '“a.m. is 12 hours. p.m. is 12 hours.”'),
        S('Add them', BM([(12, '12', 'y'), (12, '12', 'b')], top='24 hours'), '“12 + 12 = 24. 1 day is **24 hours**. 120 hours is **5 days**.”')], ('From noon today to noon tomorrow: how many hours?', '24', '12'), use='a clock with hands'),
    W('10 days', 'Used 12 hours for a day', 'Made groups of 12: **12 × 10 = 120**. But 1 day is 24 hours.', 'Make groups of 24, not 12.', [
        S('Show 1 day', BM([(24, '24')], top='1 day'), '“1 day is **24** hours.”'), S('Count in 24s', L(120, *T5), '“24, 48, 72, 96, **120**. Stop.”'),
        S('Count the jumps', TB(['days', 1, 2, 3, 4, 5], ['hours', 24, 48, 72, 96, 120], hi=[(None, 5)]), '“5 jumps. 120 hours is **5 days**.”')], ('48 hours = ? days', '2', '4'), use=BLOCKS)], short='1 day, 120 hours'),
    g2_1.D['g2-days-and-hours'][1]]

old = g2_1.D['g2-units-of-time'][0]['wrong']
D['g2-units-of-time'] = [Q('5 star jumps: 10 seconds. 1 minute < 70 seconds', 'seconds and <', [
    W('>', 'Did not change the minute', 'Did not change the minute to seconds. **1 minute** is 60 seconds, and 60 is less than 70.', 'Change 1 minute to 60 seconds. Then compare.', [
        S('Show 1 minute', CK((None, 0, '1 minute'), five=2), '“One time around is **60** seconds.”'), S('Compare', LB(('1 minute', 60, 'b', '60 seconds'), ('70 seconds', 70, 'y', '70 seconds')), '“Now both are seconds. Which bar is shorter?”'),
        S('Write the sign', E('60 ((<)) 70'), '“60 is less than 70. **1 minute < 70 seconds**.”')], ('Write <, > or =.  1 minute ? 80 seconds', '<', '>'), use='a timer'),
    old[0], old[1]])]

D['g2-solve-problems-with-time'] = [Q('9:45 to 10:15, and 2:40 to 3:10', '10:15 and 2:40', [
    {**g2_2.D['g2-solve-problems-with-time'][0]['wrong'][0]},
    W('3:40', 'Went on, not back', 'Added 30 minutes to the end time. But the start is **before** the end.', 'We know the end: go back.', [
        S('Find the end time', tl([(0, 'start ?'), (30, '3:10')], []), '“3:10 is the **end**. Is the start before or after it?” (Before)'),
        S('Go back to 3:00', tl([(0, ''), (20, '3:00'), (30, '3:10')], [(30, 20, '10 min')]), '“30 is 10 and 20. Go **back** 10 minutes to 3:00.”'),
        S('Go back 20 more', tl([(0, '2:40'), (20, '3:00'), (30, '3:10')], [(30, 20, '10 min'), (20, 0, '20 min')]), '“20 more minutes back. The start time is **2:40**.”')],
        ('A class ends at 1:20. It lasts 30 minutes. When does it start?', '12:50', '1:50'), show=2, use='a paper clock')], short='End and start'),
    g2_2.D['g2-solve-problems-with-time'][1]]

D['g2-turns-and-angles'] = [Q('E to N: a quarter turn counterclockwise', 'b', [
    W('a', 'Mixed up the 2 directions', 'Saw a quarter turn but chose **clockwise**. From E to N goes the other way from a clock.', 'Clockwise is the way clock hands go.', [
        S('Watch the clock', CK((None, 0, 'start'), (None, 15, 'clockwise')), '“The hand goes from 12 to 3. This way is **clockwise**.”'), S('Turn clockwise from E', turn(1, start=1), '“Clockwise from E ends at **S**. That is not N.”'),
        S('Turn the other way', turn(1, start=1, way=-1), '“The other way ends at N. A quarter turn **counterclockwise**.”')],
        ('An arrow turns the short way from N to W. Which direction?', 'counterclockwise', 'clockwise'), show=2, use='a clock, N E S W cards'),
    W('d', 'Got the size wrong', 'The direction is right, but a **half** turn goes to the opposite letter. E to N is only 1 quarter.', 'Count the quarters: E to N is 1.', [
        S('See a half turn', turn(2, start=1, way=-1), '“2 quarters is a half turn. From E it ends at **W**.”'), S('See a quarter turn', turn(1, start=1, way=-1), '“1 quarter turn stops at the **next** letter: N.”'),
        S('Say size and direction', TB(['size', 'quarter turn'], ['direction', 'counterclockwise'], z=20), '“**Quarter turn counterclockwise**.”')],
        ('An arrow turns the short way from S to E. How big is the turn?', 'a quarter turn', 'a half turn'), use='N E S W cards on the walls'),
    W('c', 'Got both parts wrong', 'Chose a half turn clockwise. Check 2 things: how many quarters, and which way.', 'First the size, then the direction.', [
        S('Count the quarters', turn(1, start=1, way=-1), '“From E to N. How many quarters? **1**.”'), S('Check the direction', CK((None, 0, 'start'), (None, 15, 'clockwise')), '“Clock hands go this way. Does the arrow?” (No)'),
        S('Say both', TB(['size', 'quarter turn'], ['direction', 'counterclockwise'], z=20), '“**Quarter turn counterclockwise**.”')],
        ('An arrow turns the short way from W to S. Name the turn.', 'quarter, not clockwise', 'half, clockwise'), show=0, use='N E S W cards on the walls')])]

D['g2-right-angles'] = [Q('B and D are right angles. Three-quarter turn: 3', 'B, D and 3', [
    W('Only D', 'Thinks a turned one is not right', 'Left out **B** because it is turned. A turned square corner is still a right angle.', 'Turn the paper corner too. It fits B.', [
        S('Show a right angle', AN((90, 'right angle')), '“This is a square corner. It is a right angle.”'), S('Turn the paper', LN((85, 125, 184.7, 78.5), (85, 125, 38.5, 25.3), sq=[(85, 125, -25)]), '“I turned it. Did the corner change?” (No)'),
        S('Circle both', XT(), '“The paper corner fits **B and D**. A three-quarter turn is **3**.”')], ('Hold a book. Turn it a little. Is its corner a right angle?', 'yes', 'no'), use='a paper right angle'),
    W('B, C and D', 'Did not check C', 'C is wider than a square corner, so it is not a right angle.', 'Check each angle with the paper corner.', [
        S('Show a right angle', AN((90, 'right angle')), '“The paper corner fits. No space is left.”'), S('Check C', AN((120, 'C'), (90, 'right')), '“C opens **wider**. It is not a right angle.”'),
        S('Circle the right ones', XT(), '“The paper corner fits **B and D**. A three-quarter turn is **3**.”')], ('Show 4:00 on a clock. Is the angle a right angle?', 'no', 'yes'), use='a paper right angle'),
    W('4', 'Counted a full turn', 'Wrote 4 for the three-quarter turn. **4** right angles is a full turn.', 'Three quarters: count 3 of the 4 parts.', [
        S('Count a full turn', turn(4, letters=False, num=True), '“All the way around is **4** right angles. That is a full turn.”'), S('Stop after 3 quarters', turn(3, letters=False, num=True), '“Three-quarter turn: 1, 2, **3**. One part is empty.”'),
        S('Write the number', TB(['Turn', 'Right angles'], ['three-quarter', '3'], ['full', '4'], h=1, z=20, hi=[(1, 1)]), '“A three-quarter turn is **3** right angles.”')], ('Clockwise from 12 to 9 on a clock. How many right angles?', '3', '4'), use='a paper right angle')])]

D['g2-compare-angles'] = [Q('A (10:00) is acute, B (5:00) is obtuse', 'acute, obtuse', [
    W('A obtuse, B acute', 'Mixed up the 2 words', 'Can see which angle is smaller, but the 2 words changed places.', 'Acute is smaller. Obtuse is greater.', [
        S('Show the 3 angles', AN((60, 'acute'), (90, 'right'), (150, 'obtuse')), '“Acute is **smaller** than right. Obtuse is **greater**.”'), S('Look at both clocks', CK((10, 0, 'A'), (5, 0, 'B')), '“Which hands are close? Which are far apart?”'),
        S('Match the words', TB(['A', 'smaller', 'acute'], ['B', 'greater', 'obtuse'], z=22), '“A is **acute**. B is **obtuse**.”')], ('Show 1:00 on a clock. Is the angle acute or obtuse?', 'acute', 'obtuse'), show=0, use='a paper clock'),
    W('A obtuse', 'Looked at the big space', 'Looked at the big space, from 12 past 3, 6 and 9 to 10. We use the small space.', 'Use the small space between the hands.', [
        S('Show 10:00', CK((10, 0, '10:00')), '“There are 2 spaces between the hands. Which one is small?”'), S('Color the small space', g2_3.WEDGE, '“The angle is **here**, from 10 to 12.”'),
        S('Compare with a square corner', AN((60, 'acute'), (90, 'right')), '“Smaller than a square corner. A is **acute**, B is **obtuse**.”')], ('Show 11:00 on a clock. Is the angle acute or obtuse?', 'acute', 'obtuse'), use='a paper clock'),
    W('B right', 'Did not use the paper corner', 'Thought the angle in B is a right angle. At 5:00 the hands open wider than a square corner.', 'Put a paper corner on the hands.', [
        S('Show a square corner', AN((90, 'right')), '“The corner of a paper is a **right** angle.”'), S('Compare 3:00 and 5:00', CK((3, 0, '3:00'), (5, 0, '5:00')), '“3:00 is a square corner. At 5:00 the hands are wider.”'),
        S('Name the angle', AN((150, 'obtuse')), '“Greater than a square corner: B is **obtuse**. A is **acute**.”')], ('Show 4:00 on a clock. Is the angle acute, right or obtuse?', 'obtuse', 'right'), use='a paper clock and a paper corner')])]

om = g2_2.D['g2-measure-and-draw-accurately'][0]['wrong']
D['g2-measure-and-draw-accurately'] = [Q('The line is 7 cm. The new line is 10 cm', '7 cm and a 10 cm line', [
    W('Drew a 9 cm line', 'Started at 1, not at 0', 'Put the first dot at **1** and stopped at 10. That line is only 9 cm long.', 'Start at 0. Stop at 10.', [
        S('Look at the wrong line', RL(11, (1, 10), w='9 cm'), '“From 1 to 10. Count the spaces: only **9**.”'), S('Put a dot at 0', NL(0, 11, 1, m=[(0, 'start', 'b'), (10, 'stop', 'r')]), '“The first dot is at **0**. The next dot is at **10**.”'),
        S('Join the dots', RL(11, (0, 10), w='10 cm'), '“From 0 to 10. My line is **10 cm** long.”')], ('Draw a line 6 cm long. Where do you start and stop?', '0 and 6', '1 and 6'), use='a ruler'),
    om[0], om[1]])]

LET = LN((20, 100, 80, 40), (110, 70, 180, 70), (220, 30, 220, 110), w=[(50, 138, 'A'), (145, 138, 'B'), (220, 138, 'C')])
D['g2-horizontal-and-vertical'] = [Q('C is vertical. The new line goes across', 'C, a line across', [
    W('B, a line down', 'Mixed up the 2 words', 'Chose the line across for vertical, and drew a line down for horizontal.', 'Horizontal goes across, like the horizon.', [
        S('Show the horizon', SUN, '“The **horizon** goes across. Horizontal lines go across too.”'), S('Show a tree', TREE, '“The tree goes up and down. Up and down is **vertical**.”'),
        S('Say both words', BOTH, '“C is **vertical**. My new line goes across: **horizontal**.”')], ('Hold a pencil flat, from left to right. Which word?', 'horizontal', 'vertical'), show=2, use='a pencil'),
    W('A', 'Thinks a slanted line is vertical', 'A goes up, but it also leans to the side. A vertical line does not lean.', 'Vertical: the top is right above the bottom.', [
        S('Show 2 lines', LN((40, 125, 100, 25), (180, 25, 180, 125)), '“Both go up. Which one leans?” (The first one)'), S('Hang a string', LN((*VE, 'k')), '“A string hangs straight down. This is **vertical**.”'),
        S('Look at A, B and C', LET, '“A leans. B goes across. **C** is vertical.”')], ('Lean a pencil on a book. Is the pencil vertical?', 'no', 'yes'), use='a string with a weight'),
    W('Drew a slanted line', 'Did not follow the grid line', 'The new line goes across, but one end is higher. A horizontal line is flat.', 'Follow 1 grid line from start to end.', [
        S('Look at both ends', LN((30, 110, 210, 50)), '“Is one end higher?” (Yes) “Then it is not horizontal.”'), S('Follow a grid line', LN((20, 30, 220, 30, 'b'), (20, 75, 220, 75), (20, 120, 220, 120, 'b')), '“Put the ruler on a grid line. Stay on it.”'),
        S('Check the new line', LN((*HO, 'k', 'a')), '“Both ends are the same height. It is **horizontal**.”')], ('Lay a ruler flat on the desk edge. Horizontal: yes or no?', 'yes', 'no'), use='a ruler and grid paper')])]

D['g2-parallel-and-perpendicular'] = [Q('Pair C is perpendicular. D has a parallel line', 'C, a line like D', [
    W('A', 'Thinks all crossing lines are', 'The lines in A cross, but they do not make a square corner.', 'Check the corner with paper.', [
        S('Look at A', LN((30, 125, 210, 25), (30, 75, 210, 75)), '“They cross. Put a paper corner here. Does it fit?” (No)'), S('Look at C', LN(*PER, sq=CORNER), '“The paper corner fits. It is a right angle.”'),
        S('Say the word', LN((120, 15, 120, 135), (40, 75, 200, 75), sq=[(120, 75, 0)]), '“Square corner: **perpendicular**. The answer is **C**.”')], ('Draw a letter X. Do its lines always make square corners?', 'no', 'yes'), use='a paper corner'),
    W('B', 'Mixed up the 2 words', 'The lines in B never meet. They are **parallel**, not perpendicular.', 'Parallel: never meet. Perpendicular: a square corner.', [
        S('Look at B', LN(*PAR), '“Do these lines ever meet?” (No) “They are **parallel**.”'), S('Look at C', LN(*PER, sq=CORNER), '“These lines make a square corner. They are **perpendicular**.”'),
        S('Say both words', LN((15, 105, 65, 15), (55, 105, 105, 15), (150, 95, 246, 40), (177.3, 31.5, 218.7, 103.5), sq=[(198, 67.5, -30)], w=[(55, 138, 'parallel'), (195, 138, 'perpendicular')], W=275), '“B is parallel. **C** is perpendicular.”')],
        ('Draw a plus sign (+). Are its 2 lines parallel or perpendicular?', 'perpendicular', 'parallel'), show=2, use='2 pencils'),
    W('Drew it across', 'Made a square corner', 'The new line goes across and makes a square corner with D. A parallel line goes the **same way** as D.', 'Same way, same space.', [
        S('Look at line D', LN((90, 15, 90, 135)), '“Which way does D go?” (Up and down)'), S('Put 2 dots', LN((90, 15, 90, 135), (92, 15, 170, 15, 'b'), (92, 135, 170, 135, 'b')), '“Go the **same space** to the side, at the top and at the bottom.”'),
        S('Join the ends', LN((90, 15, 90, 135), (170, 15, 170, 135, 'r')), '“My line goes up and down too. It is **parallel** to D.”')], ('Draw a line across. How does a line parallel to it go?', 'across', 'up and down'), show=2, use='a ruler and grid paper')])]

o3 = g2_2.D['g2-recognise-and-describe-3d-shapes'][0]['wrong']
D['g2-recognise-and-describe-3d-shapes'] = [Q('Rectangular prism: 6 faces, 12 edges, 8 vertices', 'prism: 6, 12, 8', [
    W('rectangle', 'Named only 1 face', 'A rectangle is flat. It is only **1 face** of this solid shape.', 'Flat: rectangle. Solid: rectangular prism.', [
        S('Trace 1 face', SH('rectangle'), '“This is 1 face. It is flat. It is a **rectangle**.”'), S('Open the box', net(), '“The solid shape has **6** rectangle faces.”'),
        S('Say the name', box3([1, 2, 3, 4], num=False), '“A solid shape with 6 rectangle faces: a **rectangular prism**.”')], ('Hold up a cube. What is the name of the solid shape?', 'cube', 'square'), use='a real box'),
    o3[0], o3[1]])]

_y6 = LB(('6 weeks', 42, 'b', '42 days'), ('1 month', 31, 'y', '31 days'))
D['g2-years-months-and-days'] = [g2_1.D['g2-years-months-and-days'][0], Q('6 weeks > 1 month', '>', [
    W('<', 'Thinks a month is always more', 'Saw “month”, the bigger unit, and did not count the days. There are 6 weeks.', 'Change both to days: 42 and 31.', [
        S('Count the days in 6 weeks', TB(['weeks', 1, 2, 3, 4, 5, 6], ['days', 7, 14, 21, 28, 35, 42], hi=[(1, 6)]), '“7, 14, 21, 28, 35, **42** days.”'), S('Compare with a month', _y6, '“The longest month has 31 days.”'),
        S('Write the sign', E('42 ((>)) 31'), '“42 is more than 31. 6 weeks is **more**.”')], ('Write <, > or =.  13 months ? 1 year', '>', '<'), use='a calendar'),
    W('=', 'Thinks 6 weeks is 1 month', 'Counted the rows on a calendar page. A page can have 6 rows, but not every row is a full week.', 'Most months are 4 weeks and a few days.', [
        S('Show 4 weeks', BM([(7, '7'), (7, '7'), (7, '7'), (7, '7')], top='4 weeks = 28 days'), '“7, 14, 21, 28. A month is 28 to 31 days.”'), S('Compare with 6 weeks', _y6, '“6 full weeks is **42 days**. No month is so long.”'),
        S('Write the sign', E('42 ((>)) 31'), '“42 is more than 31. 6 weeks is **more** than 1 month.”')], ('Write <, > or =.  10 weeks ? 2 months', '>', '='), use='a calendar')], short='6 weeks ? 1 month')]
