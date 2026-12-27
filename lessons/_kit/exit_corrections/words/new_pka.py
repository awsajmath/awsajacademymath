"""PK4: the wrong answers of the exit questions changed by goal_match (batch pka)."""
from kit import *
import pk_1
from pk_1 import T, row, grp, two, f5, track, hand, tri, chair, box, duo, pool, item, at, tx, bu, BU, N5, NEW, GR, PU, UP, DOWN, TURN, INK, ln, rect, ball

D = {}
APP = lambda n, num=0: SV(170, 150, ball(75, 72, 66, '#fff', 2.4) + ball(75, 72, 52, '#FFFEF8', 1.2, '#BBB') + ''.join(at(x - 18, y - 18, item('apple'), .45) + (tx(x, y + 8, i + 1, 19, '#fff') if num else '') for i, (x, y) in enumerate([(75, 46), (50, 92), (100, 92), (75, 72)][:n])))


def seat(t='', c='', w=''):
    """The chair with teddy (t) and the cat (c) on it or under it, w = a word under the picture."""
    b = '#3F7AD6'; s = ln(2, 178, 238, 178, '#9AA3AD', 3) + rect(40, 30, 18, 148, b) + rect(40, 92, 160, 14, b, 2, INK, 3) + rect(182, 92, 18, 86, b)
    for p, i in ((t, 'bear'), (c, 'cat')):
        if p: s += at(84, (100 if i == 'bear' else 110) if p == 'under' else 16 if i == 'bear' else 28, item(i), .96 if i == 'bear' else .9)
    return SV(240, 216 if w else 184, s + (tx(120, 210, w, 24, INK) if w else ''))


# the same question as before, and now students say the sentence with no word printed
_m = pk_1.D['pk-match-pictures-and-objects'][0]
D['pk-match-pictures-and-objects'] = [Q('Find the ball card. The ball matches the picture.', 'the ball card', _m['wrong'])]

TOY = ['car:b', 'ball:r', 'bear', 'car:r']
CARS = grp((['car:b', 'car:r'], 'cars'), (['ball:r', 'bear'], 'not cars'))
D['pk-sort-objects-to-a-type'] = [Q('Sort: 2 cars, and 2 toys that are not cars', '2 cars, 2 not cars', [
    W('Ball with the red car', 'Matched the color', 'The ball is red and 1 car is red. But the rule is not color. The rule is: is it a car?', 'Not the color. Is it a car?', [
        S('Hold up the 2 red toys', row(T('ball:r', 'red'), T('car:r', 'red')), '“Red and red. Is a ball a car? **No**.”'), S('Ask for every toy', row(T('car:b', 'yes'), T('ball:r', 'no', x=1), T('bear', 'no', x=1), T('car:r', 'yes'), per=2), '“Is it a car? Yes. **No**. **No**. Yes.”'),
        S('Put the ball in its hoop', CARS, '“These are **cars**. These are **not cars**.”')], ('Give a red cup, a red spoon and a blue cup. Sort: cups and not cups.', '2 cups, 1 not a cup', '2 red, 1 blue'), show=2, use='2 toy cars, a ball, a teddy, 2 hoops'),
    W('Sorted only the cars', 'Left out the ball and teddy', 'Put the cars in a hoop and stopped. The ball and teddy need a hoop too.', 'Every toy goes in a hoop.', [
        S('Look at the first hoop', grp((['car:b', 'car:r'], 'cars')), '“2 cars in this hoop. **Good**.”'), S('Point to what is left', row(T('ball:r', 'a car? no'), T('bear', 'a car? no')), '“Where do these go? The **other** hoop.”'),
        S('Say the 2 groups', CARS, '“These are cars. These are **not** cars.”')], ('Give 2 spoons, a cup and a ball. Sort: spoons and not spoons.', '2 spoons, 2 not spoons', '2 spoons, no more'), show=2, use='2 toy cars, a ball, a teddy, 2 hoops'),
    W('Said no rule', NEW, 'Sorted all 4 toys. But they did not say how they sorted.', 'Say: “These are cars. These are not cars.”', [
        S('Point to the first group', row(T('car:b', ring=1), T('car:r', ring=1)), '“What are these? **Cars**.”'), S('Point to the rest', row(T('ball:r'), T('bear')), '“Are these cars? No. **Not cars**.”'),
        S('Say it all', CARS, '“These are cars. These are **not** cars.”')], ('Sort 3 blocks and 2 balls. Ask: What is in each group?', 'blocks and not blocks', 'no words'), use='2 toy cars, a ball, a teddy, 2 hoops')])]

BIG, COL = grp((bu('ade'), 'big'), (bu('bcf'), 'small')), grp((bu('ace'), 'red'), (bu('bf'), 'blue'), (bu('d'), 'yellow'), per=2)
D['pk-explore-sorting-techniques'] = [Q('Sort the buttons in 2 ways: by size, then by color', 'size, then color', [
    W('Color 2 times', NEW, 'Sorted by color, and that is right. But then they sorted by color again. They need a new way.', 'Mix them up. Look at big and small now.', [
        S('Look at the first way', COL, '“I sorted by **color**.”'), S('Mix them. Pick up 2 red.', row(T(BU['a'], 'big'), T(BU['c'], 'small')), '“Both are red. What is **not** the same?”'),
        S('Sort by size', BIG, '“That is a new way: by **size**. Size and color: 2 ways!”')], ('4 blocks: big, small red; big, small blue. Sort by color. Another way?', 'by size', 'by color again'), show=2, use='6 buttons, 2 hoops'),
    W('Mixed 2 rules', 'Changed the rule', 'Made a big group and a red group. The big red button fits in both!', '1 rule for all the buttons.', [
        S('Look at a big red button', row(T(BU['a'], 'big? red?')), '“Is it big? Yes. Is it red? Yes. Oh no!”'), S('Pick 1 rule: size', BIG, '“1 rule for all: **size**. Big here. Small here.”'),
        S('Now a new rule: color', COL, '“I sorted by **size**. Then I sorted by **color**.”')], ('Give a red ball, a red block and a blue block. Sort by color.', 'red group, blue group', 'red group, block group'), show=2, use='6 buttons, 2 hoops'),
    W('Did not say the way', 'Sorted 2 ways, no words', 'Made the groups 2 times. But they did not say how they sorted.', 'Say: “I sorted by ...”', [
        S('Touch the big ones', BIG, '“Big ones. Small ones. I sorted by **size**.”'), S('Touch the red ones', COL, '“Red, blue, yellow. I sorted by **color**.”'),
        S('Say both ways', duo(row(BU['a'], BU['c']), 'size', row(BU['a'], BU['f']), 'color'), '“I sorted by **size**. Then by **color**.”')], ('Sort 2 big cups and 2 small cups. Ask: How did you sort?', 'by size', 'no words'), use='6 buttons, 2 hoops')])]

D['pk-represent-1-2-and-3'] = [Q('Show 3 in 2 ways: 3 counters and 3 apples', '3 counters, 3 apples', [
    W('Filled all 5 boxes', 'Thinks it must be full', 'Put a counter in every box. A box can stay empty.', 'Say 3. Stop. Empty boxes are OK.', [
        S('Show 3 fingers', hand(3, 1), '“How many do I want? **3**.”'), S('1 counter, 1 number', f5('rrr..', 1), '“1, 2, 3. **Stop!** These 2 boxes stay empty.”'),
        S('Draw 3 apples', duo(f5('rrr..'), '3', APP(3, 1), '3'), '“1, 2, 3. **3** counters and **3** apples.”')], ('Put out 5 cups. Say: Put 1 block in each of 2 cups.', '2 blocks', '5 blocks'), show=2, use='a five frame, counters, a paper plate'),
    W('Drew 4 apples', 'Did not stop at 3', 'Drew apples and did not stop at 3. The counters and the apples must be the same number.', 'Count each apple. Stop at 3.', [
        S('Count the counters', f5('rrr..', 1), '“1, 2, 3. I need **3** apples too.”'), S('Draw and count', APP(3, 1), '“1, 2, 3. **Stop!** Hands up!”'),
        S('Match them', row('dot:r', 'dot:r', 'dot:r', 'apple', 'apple', 'apple', per=3), '“1 counter, 1 apple. **3** and **3**. The same!”')], ('Put 2 cubes on a table. Ask the child to draw 2 dots.', '2 dots', '3 dots'), show=2, use='a five frame, counters, a paper plate'),
    W('Showed only counters', NEW, 'Put 3 counters, and that is right. But the plate is empty.', '1 more way: draw 3 apples.', [
        S('Look at the 2 pictures', duo(f5('rrr..'), '3', APP(0), '0'), '“3 counters. How many apples? **None yet**.”'), S('Draw 3 apples', APP(3, 1), '“1, 2, **3** apples.”'),
        S('Say both ways', duo(f5('rrr..'), '3', APP(3), '3'), '“3 counters. 3 apples. Both are **3**.”')], ('Show 2 with fingers. Now show 2 with cubes.', '2 fingers and 2 cubes', '2 fingers, no cubes'), use='a five frame, counters, a paper plate')])]

D['pk-composition-of-1-2-and-3'] = [Q('Make 2: 1 and 1. Make 3: 2 and 1.', '1 and 1, 2 and 1', [
    W('Drew 3 in each hoop', 'Used 3 two times', 'Thinks each hoop needs 3. We have only 3 dots for both hoops.', '3 for both hoops together.', [
        S('Take only 3 counters', row('dot:r', 'dot:r', 'dot:r', num=1), '“I have **3**. No more!”'), S('Put 2 here', two(2, 0), '“2 go here. I still have **1**.”'),
        S('Put the last one here', two(2, 1, w=(2, 1)), '“3 is made up of **2 and 1**.”')], ('Give 2 cubes and 2 cups. Put the 2 cubes in the 2 cups.', '1 and 1', 'wants 2 for each cup'), show=2, use='2 hoops, 3 counters'),
    W('Drew 1 in every hoop', 'Made 2 two times', '1 and 1 is right for 2. But for 3 they put 1 and 1 again. That is only 2 dots.', 'Count both hoops: is it 3?', [
        S('Count the dots for 3', two(1, 1, w=(1, 1)), '“1, 2. Is it 3? **Not yet**.”'), S('Put 1 more', two(2, 1, c=('ry', 'r')), '“1 more dot. Put it here.”'),
        S('Count again', two(2, 1, w=(2, 1)), '“1, 2, 3. 3 is made up of **2 and 1**.”')], ('Put 1 cube in this cup. Make 3 cubes in the 2 cups.', '1 and 2', '1 and 1'), use='2 hoops, 3 counters'),
    W('Stopped after 2', NEW, 'Made 2 with 1 and 1. They did not look at the card with 3.', 'Look at the next card: 3.', [
        S('Say the parts of 2', two(1, 1, w=(1, 1)), '“2 is made up of **1 and 1**. Good!”'), S('Take 1 more counter', row('dot:r', 'dot:r', 'dot:r', num=1), '“The next card says 3. Now I have **3**.”'),
        S('Put them in the 2 hoops', two(2, 1, w=(2, 1)), '“3 is made up of **2 and 1**.”')], ('Hold up 2 cubes. Break them. Say the parts. Now do it with 3.', '1 and 1, then 2 and 1', '1 and 1, then stops'), use='2 hoops, 3 counters')])]

D['pk-identify-and-name-circles-and-triangles'] = [Q('Name the shapes: circle, triangle, circle', 'circle, triangle, circle', [
    W('Said the 3 colors', 'Color, not shape', 'Said the color of each shape. The name is about the sides and corners.', 'Not the color. What shape is it?', [
        S('Show 2 green shapes', SH(dict(t='circle', c='g'), dict(t='triangle', c='g')), '“Green and green. Are they the same shape? **No**.”'), S('Touch the corners', tri(DOWN, GR, dots=1), '“1, 2, 3 **corners**. It is a **triangle**.”'),
        S('Say each name', SH(dict(t='circle', c='b', l='circle'), dict(t='triangle', c='g', rot=180, l='triangle'), dict(t='circle', c='y', l='circle')), '“**Circle**. **Triangle**. **Circle**.”')], ('Hold up a red paper triangle. Ask: What shape is it?', 'a triangle', 'red'), show=2, use='2 paper circles, a paper triangle'),
    W('Not sure: a triangle?', 'Thinks it must point up', 'This triangle points down, so it looks new to them.', 'Turn it. It is still a triangle.', [
        S('Show it pointing up', tri(UP, GR), '“What shape is it? A **triangle**.”'), S('Turn it slowly', tri(DOWN, GR), '“I turn it. Did it change? **No**.”'),
        S('Count the sides', tri(DOWN, GR, 1), '“1, 2, 3 straight sides. It is a **triangle**.”')], ('Hold up a paper triangle. It points to the side. What is it?', 'a triangle', 'not a triangle'), use='a paper triangle and circle'),
    W('Did not say why', NEW, 'Said the 3 names. Now they need to say how they know.', 'Round, or 3 sides and 3 corners?', [
        S('Trace the circle', SH(dict(t='circle', c='b', l='round')), '“Round and round. No corners. A **circle**.”'), S('Count on the triangle', tri(DOWN, GR, 1), '“1, 2, 3 straight sides. A **triangle**.”'),
        S('Say the name and why', SH(dict(t='circle', c='b', l='circle'), dict(t='triangle', c='g', rot=180, l='triangle'), dict(t='circle', c='y', l='circle')), '“A circle is **round**. A triangle has **3 sides and 3 corners**.”')], ('Hold up a plate. Say: It is a circle. How do you know?', 'it is round', 'no reason'), use='2 paper circles, a paper triangle')])]

TWO = SH(dict(t='right-triangle', c='g', rot=90, l='same'), dict(t='circle', c='p', l='different'))
D['pk-compare-circles-and-triangles'] = [Q('The triangle is the same. The circle is different.', 'the triangle is the same', [
    W('Said: circle, same', 'Matched the color', 'My shape is purple and the circle is purple. That is the same color, not the same shape.', 'Not the color. Count the corners.', [
        S('Look at the 2 purple shapes', SH(dict(t='triangle', c='p'), dict(t='circle', c='p')), '“Purple and purple. Is it the same **shape**?”'), S('Count my corners', tri(UP, PU, dots=1), '“1, 2, 3 corners. The circle has **no** corners.”'),
        S('Say same and different', TWO, '“The circle is **different**. The triangle is the **same**.”')], ('Hold up a red block and a red ball. Is it the same shape?', 'No, the ball is round', 'the same, both red'), show=2, use='2 paper triangles, a paper circle'),
    W('Said: both different', 'The triangle is turned', 'The green triangle is turned, so it looks new to them. Turning does not change a shape.', 'Turn the paper. Count the corners.', [
        S('Count my corners', tri(UP, PU, dots=1), '“My shape has 1, 2, 3 **corners**.”'), S('Count on the green one', tri(TURN, GR, dots=1), '“1, 2, 3 corners too! 3 straight sides too.”'),
        S('Say same and different', TWO, '“The triangle is the **same** shape. The circle is **different**.”')], ('Hold up 2 paper triangles. Turn 1. Same shape or different?', 'the same', 'different'), show=2, use='2 paper triangles, a paper circle'),
    W('Did not say why', NEW, 'Same and different are right. Now they need to say why.', 'Say: 3 corners, or round.', [
        S('Count the corners', tri(TURN, GR, dots=1), '“The same. Why? It has **3 sides and 3 corners**.”'), S('Trace the circle', SH(dict(t='circle', c='p', l='round')), '“Different. Why? It is **round**.”'),
        S('Say it all', TWO, '“Same: **3 corners**. Different: **round**.”')], ('Hold up a paper triangle and a plate. Different? Why?', 'the plate is round', 'no reason'), use='2 paper triangles, a paper circle')])]

D['pk-describe-position'] = [Q('Teddy is under the chair. The cat is on the chair.', 'teddy under, cat on', [
    W('Said teddy is on', 'Mixed up on and under', 'On is on top of the seat. Teddy is below the seat.', 'On: on top. Under: below.', [
        S('Put your hand on the seat', seat('', 'on', 'on'), '“The cat is on top. The cat is **on** the chair.”'), S('Put your hand below', seat('under', '', 'under'), '“Teddy is below. Teddy is **under** the chair.”'),
        S('Say both', seat('under', 'on'), '“Teddy is **under** the chair. The cat is **on** the chair.”')], ('Put a ball under the table. Where is the ball?', 'under the table', 'on the table'), show=2, use='a teddy, a toy cat, a chair'),
    W('Said there', 'No position word', 'Points and says “there”. The word tells us where: on, under, in, behind.', 'Say the word: on or under.', [
        S('Play 2 places', duo(seat('on'), 'on', box('behind'), 'behind'), '“**On**. **Behind**. The word tells us where.”'), S('Ask for each one', seat('under', 'on'), '“Is teddy on or under? **Under**. The cat? **On**.”'),
        S('Say the 2 words', duo(seat('under'), 'under', seat('', 'on'), 'on'), '“Teddy is **under** the chair. The cat is **on** the chair.”')], ('Put a book on a chair. Ask: Where is the book?', 'on the chair', 'there'), use='a teddy, a toy cat, a chair'),
    W('Said both are on', 'Used 1 word for both', 'On is right for the cat. Teddy is in a new place, so we need a new word.', '2 places, 2 words.', [
        S('Look at the cat', seat('', 'on', 'on'), '“The cat is **on** the chair.”'), S('Is teddy on top too?', seat('under', 'on'), '“Is teddy on top? **No**. Teddy is below.”'),
        S('Say teddy’s word', seat('under', '', 'under'), '“Teddy is **under** the chair. The cat is **on** the chair.”')], ('Put a cup on a table and a shoe under it. Where are they?', 'cup on, shoe under', 'both on'), use='a teddy, a toy cat, a chair')])]

D['pk-1-more'] = [Q('1 more than 4 is 5', '5', [
    W('Pointed to 4', 'Did not count the new one', 'Put the new counter. But they still said the old number.', 'Count the new counter too.', [
        S('Count the old ones', f5('rrrr.', 1), '“1, 2, 3, 4. I have 4.”'), S('Put 1 more. Touch it.', f5('rrrry', 1, hi=(4,)), '“1 more! 4 ... **5**.”'),
        S('Point on the track', track(N5, ring=4, arr=(3, 4, '1 more')), '“1 more than 4 is **5**.”')], ('Put 2 cubes in a cup. Add 1 more. How many now?', '3', '2'), show=2, use='a five frame, a number track'),
    W('Pointed to 3', 'Took 1 away', 'Mixed up 1 more and 1 less. They went 1 box back.', '1 more: go on, not back.', [
        S('Look at the empty box', f5('rrrr.', hi=(4,)), '“1 more. I **put** 1 here.”'), S('Count them all', f5('rrrry', 1), '“1, 2, 3, 4, **5**.”'),
        S('Hop on 1 time', track(N5, ring=4, arr=(3, 4, '1 more')), '“1 hop on. 1 more than 4 is **5**.”')], ('Put 3 blocks on the table. Say: Put 1 more. How many now?', '4', '2'), use='a five frame, a number track'),
    W('Pointed to 1', 'Heard only the 1', 'Heard “1 more” and pointed to the number 1.', '1 more, then how many in all?', [
        S('Put the new counter', f5('rrrry'), '“This is the 1 more. Now, how many **in all**?”'), S('Count them all', f5('rrrry', 1), '“1, 2, 3, 4, **5**.”'),
        S('Find 5 on the track', track(N5, ring=4), '“There are **5**. 1 more than 4 is 5.”')], ('1 child stands up. 1 more child stands up. How many children?', '2', '1'), use='a five frame, a number track')])]

D['pk-composition-of-4-and-5'] = [Q('5 frogs. 3 on the log. 2 in the pool.', '2', [
    W('Said 3', 'Said the part on the log', 'Said the 3 frogs we can see. The question is about the pool.', 'Where? In the pool.', [
        S('Point to the log', pool(3), '“**3** on the log. How many in the **pool**?”'), S('Look at the 5 boxes', f5('rrr..', hi=(3, 4)), '“3 are here. **2** boxes are empty.”'),
        S('Put frogs in the pool', pool(3, 2, 1), '“1, 2. **2** in the pool.”')], ('4 toy cars. 1 on the table, the rest in a box. How many in the box?', '3', '1'), show=2, use='5 toy frogs or counters'),
    W('Said 5', 'Said the whole', '5 is all the frogs. 3 are on the log, so not all 5 are in the pool.', '5 is all. 3 are not in the pool.', [
        S('Show all 5', row(*['frog'] * 5, gap=2, num=1), '“**5** frogs in all.”'), S('Put 3 on the log', row(*[T('frog', 'log')] * 3, *['frog'] * 2, gap=2), '“3 sit on the log. Now look at the rest.”'),
        S('Count the rest', pool(3, 2, 1), '“1, 2. **2** in the pool. The whole is 5.”')], ('4 cubes. 3 in my hand, the rest in a cup. How many in the cup?', '1', '4'), use='5 toy frogs or counters'),
    W('Circled 4', 'Said the next number', 'Counted on from 3 and stopped at 4. We count on to 5: 4, 5. Then we count how many we put.', 'Go on to 5. How many did I put?', [
        S('Say 3 for the log', f5('rrr..', 1), '“1, 2, **3**. They are on the log.”'), S('Put the new counters', f5('rrryy', 1), '“4, 5. How many did I put? 1, **2**.”'),
        S('Look at the pool', pool(3, 2, 1), '“**2** in the pool. 3 and 2 is 5.”')], ('5 cubes. 1 in my hand, the rest in a cup. How many in the cup?', '4', '2'), use='5 toy frogs or counters')])]
