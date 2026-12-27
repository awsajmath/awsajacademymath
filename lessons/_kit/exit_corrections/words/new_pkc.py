"""Pre-K: the wrong answers of the exit questions changed by goal_match (batch pkc)."""
from kit import *
import pk_2, pk_3
from pk_2 import week, SO, stack, roll, prints, CUBES, COUNT, TF, tx, rect, path, INK, GRAY, RED, BLUE
from pk_3 import towers, track, TRK

D = {}

# ================================================================ time
WK = 'day cards'
D['pk-talk-about-time'] = [Q('Today is Thursday. Yesterday: Wednesday', 'Wednesday', [
    W('Circled Friday', 'Mixed up with tomorrow', 'Friday is tomorrow, the day after today. Yesterday is the day before.', 'Yesterday: 1 day back.', [
        S('Point to today', week(3, 5, 4, [(4, 'today')]), '“**Today** is Thursday.”'), S('Go 1 day back', week(3, 5, 4, [(3, 'yesterday'), (4, 'today')], jump=(4, 3)), '“**Yesterday** is before today.”'),
        S('Circle yesterday', week(3, 5, 4, [(3, 'yesterday'), (4, 'today'), (5, 'tomorrow')], ring=3), '“Yesterday was **Wednesday**.”')], ('Today is Tuesday. Which day was yesterday?', 'Monday', 'Wednesday'), use=WK),
    W('Circled Thursday', 'Circled today', 'Thursday is today. It is the yellow day. Yesterday is over.', 'Today is now. Yesterday is over.', [
        S('Point to now', week(2, 5, 4), '“The yellow day is **today**.”'), S('Step back 1 day', week(2, 5, 4, jump=(4, 3)), '“Yesterday we slept. Then came today.”'),
        S('Circle yesterday', week(2, 5, 4, ring=3), '“Yesterday was **Wednesday**.”')], ('Today is Saturday. Which day was yesterday?', 'Friday', 'Saturday'), use=WK)], short='Yesterday'),
    Q('Today is Thursday. Tomorrow: Friday', 'Friday', [
    W('X on Saturday', 'Went 2 days on', 'Saturday is 2 days after today. Tomorrow is the very next day.', 'Tomorrow: 1 day on.', [
        S('Point to today', week(4, 6, 4, [(4, 'today')]), '“**Today** is Thursday.”'), S('Go 1 day on', week(4, 6, 4, [(4, 'today'), (5, 'tomorrow')], jump=(4, 5)), '“1 step. Stop. That is **tomorrow**.”'),
        S('Say the day', week(4, 6, 4, [(4, 'today'), (5, 'tomorrow')], ring=5), '“Tomorrow is **Friday**.”')], ('Today is Sunday. Which day is tomorrow?', 'Monday', 'Tuesday'), use=WK)], short='Tomorrow')]

AP3 = dict(w="<path d='M50 26Q36 16 22 26Q8 40 16 62Q24 88 38 90Q46 90 50 87Q54 90 62 90Q76 88 84 62Q92 40 78 26Q64 16 50 26Z' fill='#d9362f' stroke='#222' stroke-width='2.4'/><path d='M50 24Q50 14 56 8' fill='none' stroke='#5a3a1a' stroke-width='4' stroke-linecap='round'/><path d='M54 16Q66 4 76 12Q66 22 54 16Z' fill='#3f9b3a' stroke='#222' stroke-width='1.6'/>", b="<path d='M50 26Q36 16 22 26Q8 40 16 62Q24 88 38 90Q46 90 50 87Q54 90 62 90Q70 88 76 78Q62 76 64 64Q52 58 60 48Q58 36 74 34Q80 32 80 28Q64 16 50 26Z' fill='#d9362f' stroke='#222' stroke-width='2.4' stroke-linejoin='round'/><path d='M76 78Q62 76 64 64Q52 58 60 48Q58 36 74 34L80 29' fill='none' stroke='#fff3c4' stroke-width='7' stroke-linejoin='round'/><path d='M50 24Q50 14 56 8' fill='none' stroke='#5a3a1a' stroke-width='4' stroke-linecap='round'/><path d='M54 16Q66 4 76 12Q66 22 54 16Z' fill='#3f9b3a' stroke='#222' stroke-width='1.6'/>", c="<path d='M30 26Q50 20 70 26Q66 36 58 42Q54 56 58 72Q66 80 70 88Q50 94 30 88Q34 80 42 72Q46 56 42 42Q34 36 30 26Z' fill='#fff3c4' stroke='#222' stroke-width='2.4' stroke-linejoin='round'/><path d='M30 26Q50 20 70 26L67 33Q50 27 33 33ZM33 81Q50 88 67 81L70 88Q50 94 30 88Z' fill='#d9362f'/><ellipse cx='47' cy='55' rx='2.6' ry='5' fill='#5a3a1a'/><ellipse cx='53' cy='62' rx='2.6' ry='5' fill='#5a3a1a'/><path d='M50 24Q50 14 56 8' fill='none' stroke='#5a3a1a' stroke-width='4' stroke-linecap='round'/><path d='M54 16Q66 4 76 12Q66 22 54 16Z' fill='#3f9b3a' stroke='#222' stroke-width='1.6'/>")
def eat(s, words=('First', 'Then', 'Finally')):
    """Cards in a row: w whole apple, b bitten apple, c core, ? an empty card, and an arrow between them."""
    o = ''
    for i, k in enumerate(s):
        u = 4 + i * 128; o += rect(u, 4, 110, 110, '#fff', 3, 12, GRAY if k != '?' else RED) + (f"<g transform='translate({u + 5} 9)'>{AP3[k]}</g>" if k != '?' else tx(u + 55, 78, '?', 50, RED)) + (tx(u + 55, 144, words[i], 26, INK) if words else '')
        if i < len(s) - 1 and words: o += path(f'M{u + 113} 52l11 7l-11 7Z', INK, 1)
    return SV(len(s) * 128 - 10, 154 if words else 118, o)


APPLE = 'an apple, or the pictures'
D['pk-order-and-sequence-time'] = [Q('First whole, then a bite, finally the core', '3, 1, 2', [
    W('1, 2, 3', 'Wrote from left to right', 'Did not look at the pictures. The core is not first.', 'What do we have first?', [
        S('Look at the pictures', eat('cwb', None), '“Can we eat the core **first**? No.”'), S('Find the first one', eat('w??'), '“**First** we have the whole apple. Write 1.”'),
        S('Put in the others', eat('wbc'), '“**First** whole, **then** a bite, **finally** the core.”')], ('Act: shoe, bare foot, sock. What is the order?', 'foot, sock, shoe', 'shoe, foot, sock'), use=APPLE),
    W('1, 3, 2', 'Went from end to start', 'Said core, bite, whole apple. The core is the end.', 'Start with the whole apple.', [
        S('Find the end', eat('c', ('Finally',)), '“No more to eat! This is **finally**.”'), S('Find the start', eat('w?c'), '“What do we have **first**? The whole apple.”'),
        S('Say it in order', eat('wbc'), '“**First** whole, **then** a bite, **finally** the core.”')], ('Act: open the door, go in, close it. Say the order.', 'open, go in, close', 'close, go in, open'), show=1, use=APPLE)])]

# ================================================================ more and fewer
SC = lambda **k: pk_2.P('ssssssss|ooooooo.', **k)
D['pk-compare-numbers-to-10'] = [Q('More: 8 strawberries', '8 strawberries', [
    W('Circled the cookies', 'Mixed up more and fewer', '7 is fewer than 8. More means some are left over.', 'More: 1 is left over.', [
        S('Look at the 2 rows', SC(), '“Strawberries on top. Cookies below.”'), S('Match them 1 to 1', SC(hi=(7, 8)), '“This strawberry has no partner.”'),
        S('Count both rows', SC(n=1, w={i: i - 7 for i in range(8, 15)}), '“8 and 7. **8 strawberries** is more.”')], ('Put out 5 cups and 7 spoons. Which is more?', 'the spoons', 'the cups'), use=COUNT)], short='More'),
    Q('Fewer: 7 cookies', '7 cookies', [
    W('X on strawberries', 'Thinks fewer means more', 'Fewer means not as many. The strawberries have 1 left over.', 'Fewer: not as many.', [
        S('Match them 1 to 1', SC(hi=(7, 8)), '“Which row stops first?”'), S('Point to the short row', SC(hi=(8, 15)), '“The cookies stop first. **Fewer** cookies.”'),
        S('Say both words', SC(lab=['more', 'fewer']), '“8 is more. **7 cookies** is fewer.”')], ('Put out 9 red cubes and 6 blue. Which is fewer?', 'the blue cubes', 'the red cubes'), use=COUNT),
    W('X on 1 cookie', 'Did not see a group', 'Marked 1 thing. The question is about all the cookies.', 'A group is all of them.', [
        S('Point to 1 cookie', pk_2.P('o'), '“This is **1** cookie.”'), S('Show the group', pk_2.P('ooooooo', ring=[(0, 6)]), '“All of them: a **group** of cookies.”'),
        S('Compare the 2 groups', SC(lab=['more', 'fewer']), '“The group with fewer: **7 cookies**.”')], ('Make groups of 4 and 6 cubes. Show the group with fewer.', 'all 4 cubes', '1 cube'), use=COUNT)], short='Fewer')]

# ================================================================ make 10
FR10 = 'a ten frame and 10 counters'
D['pk-make-arrangements-of-10'] = [Q('4 here, draw 6: 10 in all', '6 dots', [
    W('Drew 10 dots', 'Did not count the 4', 'There are 4 already. 4 and 10 is more than 10.', 'Start at 4. Stop at 10.', [
        S('Count what we have', TF('gggg', n=1), '“1, 2, 3, **4**. We have 4 already.”'), S('Count on to 10', TF('ggggrrrrrr', n=(4, 5)), '“5, 6, 7, 8, 9, 10. **Stop**.”'),
        S('Count the new ones', pk_2.P('rrrrrr', n=1), '“I drew **6**. 4 and 6. 10 in all.”')], ('Put 6 cubes on the table. Make 10. How many more?', '4', '10'), use=FR10),
    W('Drew 5 dots', 'Stopped at 9', 'Counted on to 9 and stopped. 1 place is still empty.', 'Is the ten frame full?', [
        S('Put 4 and 5 on a frame', TF('ggggrrrrr'), '“Is it full? No. 1 box is empty.”'), S('Add 1 more', TF('ggggrrrrrr', n=(4, 5)), '“5, 6, 7, 8, 9, **10**. Now it is full.”'),
        S('Say the 2 parts', pk_2.P('gggg|rrrrrr', lab=['4', '6']), '“**4 and 6**. 10 in all.”')], ('Put 8 on a ten frame. Make 10. How many more?', '2', '1'), use=FR10),
    W('Drew 4 dots', 'Made the 2 trays the same', '4 and 4 is 8. We want 10.', '4 and 4 is 8. Go on to 10.', [
        S('Put 4 and 4 on a frame', TF('ggggrrrr', n=1), '“4 and 4. That is **8**.”'), S('Fill the frame', TF('ggggrrrrrr', n=(8, 9)), '“2 boxes are empty. 9, **10**.”'),
        S('Say the 2 parts', pk_2.P('gggg|rrrrrr', lab=['4', '6']), '“**4 and 6**. 10 in all.”')], ('Put 3 cubes on the table. Make 10. How many more?', '7', '3'), use=FR10)])]

# ================================================================ 3-D shapes
D['pk-recognise-and-name-3-d-shapes'] = [Q('The names: cylinder and cube', 'cylinder, cube', [
    W('Said square', 'Used the flat word', 'A square is flat, like a drawing. A cube is a shape we can hold.', 'Flat: square. Block: cube.', [
        S('Draw a square', SO(('square', 'square: flat'), z=130), '“This is flat. It is a **square**.”'), S('Look at a cube', prints('cube', 'square', ('cube', 'square')), '“The **face** is a square. The block is a **cube**.”'),
        S('Point and say', SO(('cylinder', 'cylinder'), ('cube', 'cube', 'o')), '“**Cylinder**. **Cube**.”')], ('Hold up a number cube. What shape is it?', 'a cube', 'a square'), use='a cube block and paper'),
    W('Said circle', 'Named only the top', 'The top is a circle. The whole shape is a cylinder.', 'Circle on top. Shape: cylinder.', [
        S('Touch the top', prints('cylinder', 'circle', ('cylinder', 'circle')), '“This face is a **circle**.”'), S('Touch the side', SO(('cylinder', 'curved side'), z=130), '“The side is curved. This is a **cylinder**.”'),
        S('Point and say', SO(('cylinder', 'cylinder', 'o'), ('cube', 'cube')), '“**Cylinder**. **Cube**.”')], ('Hold up a glue stick. What shape is it?', 'a cylinder', 'a circle'), use='a can')], short='The names'),
    Q('The cylinder rolls. The cube stacks.', 'rolls, stacks', [
    W('Said the cube rolls', 'Mixed up roll and slide', 'A cube slides when we push it. It has no curved part.', 'Curved: rolls. Flat: stacks.', [
        S('Push the cube', SO(('cube', 'flat'), z=130), '“It slides. It does not turn over and over.”'), S('Push the cylinder', roll('cylinder'), '“It is curved. It **rolls**.”'),
        S('Stack the cubes', stack('cube', 'cube', w='stacks'), '“Flat on flat. The cube **stacks**.”')], ('Hold up a box. Does it roll or stack?', 'It stacks', 'It rolls'), use='a can and 2 cube blocks')], short='Roll or stack')]

HAT, DRUM = pk_2.sol('cone', '#9B72CF'), pk_2.sol('cylinder', '#5B8FD0')
CUBE, BOX = pk_2.sol('cube', '#fff'), pk_2.sol('prism', '#F28C28')
D['pk-3-d-shapes-in-the-environment'] = [Q('The white block is a cube', 'the white block', [
    W('Circled the long box', 'Did not look at the faces', 'The box has long faces. A cube has only square faces.', 'A cube: all faces are squares.', [
        S('Look at the long box', prints('prism', 'rectangle', ('long box', 'rectangle')), '“This face is long. **Not** a square.”'), S('Look at the block', prints('cube', 'square', ('cube', 'square')), '“This face is a **square**.”'),
        S('Find the cube', SO((CUBE, 'the block', 'o'), (BOX, 'long box')), '“All squares: **the white block** is a cube.”')], ('Show a cereal box and a number cube. Which is a cube?', 'the number cube', 'the cereal box'), use='a cube block and a long box')], short='The cube'),
    Q('The drum is a cylinder', 'the drum', [
    W('X on the party hat', 'Both have a circle face', 'The hat has 1 circle face and a point. A cylinder has 2 circle faces.', 'A cylinder has no point.', [
        S('Touch the top', SO((HAT, 'a point'), (DRUM, 'flat')), '“A point here. **Flat** here.”'), S('Count the circle faces', SO((HAT, '1 circle'), (DRUM, '2 circles')), '“1 circle. **2** circles.”'),
        S('Find the cylinder', SO((HAT, ''), (DRUM, '', 'o')), '“2 circles, no point: **the drum**.”')], ('Show a party hat and a can. Which is a cylinder?', 'the can', 'the party hat'), use='a can and a party hat'),
    W('X on the long box', 'Mixed up the 2 names', 'The box has flat faces and corners. A cylinder has a curved side.', 'A cylinder has a curved side.', [
        S('Touch the sides', SO((BOX, 'flat'), (DRUM, 'curved')), '“Flat here. **Curved** here.”'), S('Try to roll it', roll('cylinder'), '“A cylinder **rolls**. The box does not.”'),
        S('Find the cylinder', SO((BOX, ''), (DRUM, '', 'o')), '“Curved side, 2 circles: **the drum**.”')], ('Show a book and a paper roll. Which is a cylinder?', 'the paper roll', 'the book'), use='a can and a long box')], short='The cylinder')]

# ================================================================ patterns
def ACT(s, ring=(), hi=None, w=None):
    """Action cards: J jump, C clap, ' ' a gap. ring = [(first, last)], hi = cards with yellow behind."""
    o = r = ''; X = 6; pos = []
    for ch in s:
        if ch == ' ': X += 18; continue
        k = len(pos); o += rect(X, 6, 62, 62, '#FFE79A' if hi and hi[0] <= k < hi[1] else '#fff', 2.4, 9)
        if ch == 'J': o += pk_2.circ(X + 24, 19, 6, '#F2C9A0', 1.6) + path(f'M{X + 24} 25V44M{X + 24} 29L{X + 12} 16M{X + 24} 29L{X + 36} 16M{X + 24} 44L{X + 15} 58M{X + 24} 44L{X + 33} 58', 'none', 4, '#2F6FD1') + path(f'M{X + 49} 56V26M{X + 42} 34L{X + 49} 25L{X + 56} 34', 'none', 4, '#3F9B3A')
        else: o += f"<g transform='translate({X + 11} 17)'>{pk_2.item('C')}</g>"
        if w: o += tx(X + 31, 94, w[k], 24)
        pos.append(X); X += 68
    for a, b in ring: r += rect(pos[a] - 4, 2, pos[b] - pos[a] + 70, 70, 'none', 5, 14, BLUE)
    return SV(X + 2, 102 if w else 76, o + r)


HF = 'hands and feet'
D['pk-identify-more-complex-patterns'] = [Q('Jump, clap, clap repeats', 'jump, clap, clap', [
    W('Circled jump, clap', 'Left out 1 clap', 'Said jump, clap. But there are 2 claps after each jump.', 'Do it: jump, clap, clap.', [
        S('Count the claps', ACT('JCC', w=['', '1', '2']), '“How many claps? **2**.”'), S('Do it', ACT('JCC JCC'), '“**Jump, clap, clap**. Jump, clap, clap.”'),
        S('Circle the part', ACT('JCC JCC', ring=[(0, 2)]), '“This part repeats: **jump, clap, clap**.”')], ('Do: sit, tap, tap, sit, tap, tap. What repeats?', 'sit, tap, tap', 'sit, tap'), show=2, use=HF),
    W('Circled clap, clap', 'Took the 2 that match', 'Took only the 2 that are the same. The jump is a part of it too.', 'Start with the first card.', [
        S('Say it from the start', ACT('JCC'), '“**Jump**, clap, clap.”'), S('Find where it starts again', ACT('JCC J', hi=(3, 4)), '“Jump! Here it starts **again**.”'),
        S('Circle all before it', ACT('JCC JCC', ring=[(0, 2)]), '“**Jump, clap, clap**. Then again.”')], ('Blue, red, red, blue, red, red cubes. What repeats?', 'blue, red, red', 'red, red'), show=2, use=HF),
    W('Circled all 6 cards', 'Did not see it 2 times', 'The part comes 2 times in the row. We circle it 1 time.', 'Circle it 1 time.', [
        S('Say it slowly', ACT('JCC JCC'), '“Jump, clap, clap. And **again**!”'), S('Find both parts', ACT('JCC JCC', ring=[(0, 2), (3, 5)]), '“1 time. 2 times. The **same** part.”'),
        S('Circle 1 part', ACT('JCC JCC', ring=[(0, 2)]), '“This is the part: **jump, clap, clap**.”')], ('Do: sit, stand, sit, stand. What part repeats?', 'sit, stand', 'all 4'), use=HF)])]

# ================================================================ numbers past 10
TW = 'towers of cubes'
D['pk-continue-patterns-beyond-10-14-20'] = [Q('The missing tower is 17', '17', [
    W('Said 18', 'Said the tower after the gap', '18 is here already. The gap is before 18.', 'What comes after 16?', [
        S('Touch and say', towers(15, 16, 0, 18, 19), '“15, 16, oh! 1 is missing.”'), S('Build 16 and 1 more', towers(16, 17, last=(17,)), '“16 and 1 more is **17**.”'),
        S('Put it in the gap', towers(15, 16, 17, 18, 19, last=(17,)), '“**17** comes after 16.”')], ('Show towers 12, 13, a gap, 15. What is missing?', '14', '15'), use=TW),
    W('Said 16', 'Said the tower before the gap', '16 is here already. The missing tower is 1 taller.', 'The next tower is 1 taller.', [
        S('Touch the 16', towers(15, 16, 0, 18, 19), '“This is 16. It is not missing.”'), S('Make it 1 taller', towers(16, 17, last=(17,)), '“16 ... **17**.”'),
        S('Read all the towers', towers(15, 16, 17, 18, 19, last=(17,)), '“15, 16, **17**, 18, 19.”')], ('Show towers 13, a gap, 15, 16. What is missing?', '14', '13'), use=TW),
    W('Said 17 is after 18', 'Mixed up before and after', 'Found 17, but 17 is **before** 18. It comes after 16.', 'After: 1 step on.', [
        S('Climb the steps', towers(16, 17, 18), '“Up we go: 16, 17, 18.”'), S('Stand on 16. Jump on', track(['16', '17', '18'], [1], [(0, 1, 'after')]), '“After 16 I say **17**.”'),
        S('Say the sentence', towers(15, 16, 17, 18, 19, last=(17,)), '“**17** comes after 16.”')], ('Show towers 13, 14, 15. What does 14 come after?', '13', '15'), use=TW)])]

D['pk-verbal-counting-beyond-20'] = [Q('After 28 comes 29', '29', [
    W('Circled 30', 'Skipped 29', 'Went from 28 to 30. After means the very next number.', 'Jump 1 from 28.', [
        S('Count on', track(['26', '27', '28', '?']), '“Twenty-six, twenty-seven, twenty-eight ...”'), S('Jump 1 from 28', track(['27', '28', '?', '30'], [2], [(1, 2, '1 more')]), '“28, and 1 more. Not 2 more.”'),
        S('Say them all', track(['27', '28', '29', '30'], [2]), '“27, 28, **29**, 30.”')], ('What comes after 23?', '24', '25'), use=TRK),
    W('Circled 27', 'Went back', '27 is before 28. “After” means go on.', 'After: go on, not back.', [
        S('Stand on 28', track(['26', '27', '28', '?'], [2]), '“I am on 28. Where do I go?”'), S('Jump on', track(['26', '27', '28', '?'], [3], [(2, 3, 'after')]), '“After is this way.”'),
        S('Count on from 26', track(['26', '27', '28', '29'], [3]), '“26, 27, 28, **29**.”')], ('What comes after 21?', '22', '20'), use='a number track on the floor')])]
