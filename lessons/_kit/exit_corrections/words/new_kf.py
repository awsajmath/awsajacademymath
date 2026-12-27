"""Kindergarten: the wrong answers of the exit questions changed by goal_match (batch kf)."""
from kit import *
import k_2, k_3
from k_3 import tx, ln, rect, circ, path, at, item, cards, story, scene, big, coin, coins, cmpr, nums, clk, jump, brush, UNITS, INK, RED, BLUE, YEL, CLOCK, STR
from k_2 import P

D = {}

# ================================================================ compare
D['k-compare-any-two-numbers'] = [Q('38 < 71 and 90 > 84', '<, >', [
    W('> and <', 'Looked at the ones', 'Compared 8 and 1, then 0 and 4. But tens come first. Or turned both signs around.', 'Look at the tens first.', [
        S('Look at the tens', V(['3', '8'], ['7', '1'], hi=0), '“**3** tens. **7** tens. 71 is greater.”'), S('Open the sign to 71', cmpr(38, 71, '<'), '“38 is **less than** 71.”'),
        S('Do the next line', cmpr(90, 84, '>'), '“9 tens. 8 tens. 90 is **greater than** 84.”')], ('First 29 ? 53. Then 60 ? 57.', '<, then >', '>, then <'), use=STR),
    W('< and <', 'Copied the first sign', 'Wrote < again. But now the greater number is first.', 'Look at both numbers each time.', [
        S('Read the first line', cmpr(38, 71, '<'), '“38 is less than 71. **Yes**.”'), S('Look at the next line', cmpr(90, 84), '“New numbers. Which is greater? **90**.”'),
        S('Open the sign to 90', cmpr(90, 84, '>'), '“The **open** side is next to 90.”')], ('First 25 ? 61. Then 80 ? 47.', '<, then >', '<, then <'), show=2, use=STR)])]

# ================================================================ notes
NC = {50: '#F6D5D8', 10: '#D5EBD0', 5: '#F9DEC5', 1: '#EFE6D2'}
def notes(*v): return SV(112, 6 + len(v) * 56, ''.join(rect(4, 4 + i * 56, 104, 50, NC[n], 2.6, INK, 5) + tx(56, 38 + i * 56, f'QR {n}', 25, INK) for i, n in enumerate(v)))
AB = lambda a='A', b='B': MM((notes(50), a), (notes(1, 1, 1), b))
D['k-recognise-notes-us-dollars-cents'] = [Q('A is a QR 50 note. A is worth more', '50, A', [
    W('Circled B', 'Counted the notes', 'B has 3 notes and A has 1. But the 50 riyal note is worth more.', 'Read the number on the note.', [
        S('Read each note', AB(), '“A says **50**. B says 1, 1, 1.”'), S('Show the riyals', cmpr(50, 3, w=('A: 50', 'B: 3')), '“A is **5 tens**. B is only 3.”'),
        S('Say which is more', cmpr(50, 3, '>', w=('A: 50', 'B: 3')), '“50 riyals is more than 3 riyals. **A**.”')], ('1 note of 5 riyals, or 2 notes of 1 riyal. Which is more?', 'the 5 riyal note', 'the 2 notes'), use='play money and base-ten blocks'),
    W('A is QR 5', 'Read 50 as 5', 'Saw the 5 and not the 0.', '5 and 0 together is fifty.', [
        S('Compare the 2 numbers', nums('5', '50'), '“This is five. A 5 **and a 0** is fifty.”'), S('Compare the 2 notes', MM((notes(5), 'five'), (notes(50), 'fifty')), '“5 riyals. **50** riyals.”'),
        S('Read note A', big(at(-4, 22, notes(50)['s'], .95)), '“A is a QR **50** note. A is worth more.”')], ('Show a 10 riyal note. How much is it?', '10 riyals', '1 riyal'), use='play money')])]

# ================================================================ coins
T5, T10 = [5, 10, 15, 20, 25], [10, 20, 30, 40, 50]
def both(a=(), b=()):
    """The 2 rows of the exit slide with the counts under the coins."""
    p, q = coins(5, a, 5), coins(5, b, 10); h = 92
    return SV(p['w'], h * 2, at(0, 0, p['s']) + at(0, h, q['s']))
D['k-count-in-coins'] = [Q('Top 25 dirhams, bottom 50 dirhams', '25 dh, 50 dh', [
    W('5 and 5', 'Counted the coins', 'There are 5 coins in each row. But the coins are worth 5 and 10 dirhams.', 'Read the coin. Then count.', [
        S('Look at 1 coin', MM((SV(64, 64, coin(32, 32, 5, 28)), '5 dirhams'), (SV(64, 64, coin(32, 32, 10, 28)), '10 dirhams')), '“How much is this coin? **5**. And this one? **10**.”'),
        S('Count the top row in 5s', coins(5, T5, 5), '“5, 10, 15, 20, **25**.”'), S('Count the bottom row in 10s', both(T5, T10), '“10, 20, 30, 40, **50**. Top 25, bottom 50.”')], ('Draw 4 coins of 5 dh. What is the total?', '20 dirhams', '4'), use='5 and 10 dirham coins'),
    W('25 and 25', 'Counted both rows in 5s', 'The top row is right. But the bottom coins are 10 dirhams each.', '10 dh coins: count in 10s.', [
        S('Read both coins', MM((SV(64, 64, coin(32, 32, 5, 28)), 'in 5s'), (SV(64, 64, coin(32, 32, 10, 28)), 'in 10s')), '“This says 5. This says **10**.”'), S('Count in 10s', coins(5, T10), '“10, 20, 30, 40, **50**.”'),
        S('Look at both rows', both(T5, T10), '“Top 25. Bottom **50**.”')], ('Draw 3 coins of 10 dh. What is the total?', '30 dirhams', '15'), use='5 and 10 dirham coins'),
    W('20 and 40', 'Missed the last coin', 'Counted in 5s and 10s, but 1 coin in each row got no number.', 'Touch every coin.', [
        S('Count 4 coins', coins(5, T5[:4], 5), '“5, 10, 15, 20. Is a coin left?” (Yes)'), S('Count the last coin', coins(5, T5, 5), '“20 ... **25**.”'),
        S('Do the bottom row', both(T5, T10), '“10, 20, 30, 40, **50**. Top 25, bottom 50.”')], ('Draw 6 coins of 5 dh. What is the total?', '30 dirhams', '25'), use='5 and 10 dirham coins')])]

# ================================================================ before and after
def mixed(words=(), hi=()):
    """The 3 cards in the order of the exit slide, with no arrows."""
    return SV(372, 138 if words else 104, ''.join((f"<rect x='{i * 128}' y='0' width='112' height='104' rx='12' fill='{YEL}'/>" if i in hi else '') + at(4 + i * 128, 4, scene(k)) + (tx(56 + i * 128, 130, words[i], 26) if words else '') for i, k in enumerate(('school', 'bed', 'wake'))))
D['k-before-and-after'] = [Q('Wake up 1, school 2, bed 3', '2, 3, 1. Go to bed', [
    W('Circled wake up', 'Mixed up before and after', 'I wake up before school. After means later.', 'Before is first. After is later.', [
        S('Point to school', big(scene('school')), '“This is **school**.”'), S('What comes before?', story('wake', 'school', words=['before', 'school']), '“I wake up **before** school.”'),
        S('What comes after?', story('wake', 'school', 'bed', words=['before', 'school', 'after'], hi=(2,)), '“**After** school I **go to bed**.”')], ('I wash my hands, eat, then brush my teeth. What is after eat?', 'brush my teeth', 'wash my hands'), show=2, use='3 picture cards'),
    W('1, 2, 3', 'Did not look at the pictures', 'Wrote 1, 2, 3 from left to right. But school is not first in the day.', 'What do I do first?', [
        S('Find the first one', mixed(hi=(2,)), '“The day starts. **Wake up** is 1.”'), S('Put the cards in order', story('wake', 'school', 'bed', words=['1', '2', '3']), '“Wake up, school, bed.”'),
        S('Write the numbers', mixed(['2', '3', '1']), '“School **2**, bed **3**, wake up **1**. After school: bed.”')], ('Cards: eat, wash hands, brush teeth. Which card is 1?', 'wash hands', 'eat'), show=1, use='3 picture cards')])]

# ================================================================ days
W5 = ['Sun', 'Mon', 'Tue', '?', 'Thu']; W5R = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu']
D['k-days-of-the-week'] = [Q('Sun, Mon, Tue, Wed, Thu', 'Wednesday', [
    W('Circled Friday', 'Said the day after Thursday', 'Friday comes after Thursday. The gap is before Thursday.', 'Stop at the gap.', [
        S('Point to the gap', cards(W5), '“The gap is after Tuesday.”'), S('Say the days to the gap', cards(W5, (3,), arr=[(2, 3, 'next')]), '“Sunday, Monday, Tuesday ... **what is next?**”'),
        S('Say all the days', cards(W5R, (3,)), '“Tuesday, **Wednesday**, Thursday.”')], ('Say it: Sunday, Monday, ?, Wednesday. Which day is missing?', 'Tuesday', 'Thursday'), use='day cards'),
    W('Circled Saturday', 'Does not know the order yet', 'Picked a day but did not say the days from Sunday.', 'Start at Sunday. Say each day.', [
        S('Start at Sunday', cards(W5, (0,)), '“Say it with me: **Sunday**.”'), S('Touch and say', cards(W5, (0, 1, 2)), '“Sunday, Monday, Tuesday.”'),
        S('Say the next day', cards(W5R, (3,), arr=[(2, 3, 'next')]), '“After Tuesday comes **Wednesday**.”')], ('Say it: Tuesday, Wednesday, ?, Friday. Which day is missing?', 'Thursday', 'Saturday'), show=2, use='day cards')])]

# ================================================================ months
M3 = ['August', 'September', 'October']
D['k-months-of-the-year'] = [Q('August, September, October', 'August, October', [
    W('Circled only October', 'Found only the month after', 'October is after September. The month before is missing.', 'Before: go back 1. After: go on 1.', [
        S('Find September', cards(['?', 'September', '?'], (1,), {0: 'before', 2: 'after'}, W=142), '“**2** boxes: before and after.”'), S('Go back 1 month', cards(['August', 'September', '?'], (0,), arr=[(1, 0, 'back')], W=142), '“Before September is **August**.”'),
        S('Go on 1 month', cards(M3, (0, 2), arr=[(1, 2, 'next')], W=142), '“After it is **October**. Circle August and October.”')], ('Which months are before and after June?', 'May and July', 'only July'), use='month cards'),
    W('Circled December', 'Skipped 2 months', 'December is after September, but not the very next month.', 'After: go on only 1 month.', [
        S('Say the months', cards(['Sep', 'Oct', 'Nov', 'Dec']), '“September, October, November, December.”'), S('Go on 1 month', cards(['Sep', 'Oct', 'Nov', 'Dec'], (1,), arr=[(0, 1, 'next')]), '“1 step. **October**. Stop.”'),
        S('Fill both boxes', cards(M3, (0, 2), {0: 'before', 2: 'after'}, W=142), '“**August**, September, **October**.”')], ('Which month is just after March?', 'April', 'June'), use='month cards')])]

# ================================================================ seconds, minutes, hours
def tub():
    """A bath with bubbles."""
    s = ''.join(circ(x, y, r, '#CFE8F7', 1.8) for x, y, r in ((36, 52, 12), (58, 46, 15), (84, 48, 14), (104, 54, 10)))
    return SV(140, 120, s + path('M14 58H126Q124 98 100 100H40Q16 98 14 58Z', '#fff', 3) + ln(42, 101, 38, 112, INK, 4) + ln(98, 101, 102, 112, INK, 4) + ln(22, 56, 22, 26, '#6B7580', 6) + ln(22, 26, 40, 26, '#6B7580', 6))
def fly():
    """A plane that flies to the right."""
    s = path('M22 44L10 18H26L44 40Z', '#8A1538') + path('M12 62Q12 42 34 42H104Q134 44 138 60Q130 72 106 72H34Q14 72 12 62Z', '#fff', 3) + path('M62 60H88L64 98H50Z', '#C9D3DC') + ''.join(circ(x, 54, 3.5, '#5F9BD6', 0) for x in (44, 58, 72, 86, 100))
    return SV(148, 106, s)
D['k-hours-minutes-and-seconds'] = [Q('Take a bath: minutes', 'minutes', [
    W('Circled seconds', 'Thinks short is seconds', 'A bath is short. But seconds are very short, like 1 clap.', '1 clap is seconds. A bath is minutes.', [
        S('Jump and count', jump('1 ... done!'), '“Jump 1 time. **Done!** That is seconds.”'), S('Think about a bath', MM((jump(), 'seconds'), (tub(), 'minutes')), '“Get in, wash, get out. That is **longer**.”'),
        S('Match the words', UNITS((1, 0), (1, 1)), '“A bath takes **minutes**, like brushing teeth.”')], ('Eat an apple. Seconds, minutes or hours?', 'minutes', 'seconds'), use='3 picture cards'),
    W('Circled hours', 'Thinks a bath is very long', 'An hour is long. We sleep for hours.', 'Hours are long. A bath is short.', [
        S('Show something long', MM((big(scene('bed')), 'hours')), '“We sleep all night. That is **hours**.”'), S('Is a bath that long?', MM((tub(), 'minutes'), (big(scene('bed')), 'hours')), '“Do we stay in the bath all night?” (No)'),
        S('Match the words', UNITS((1, 0), (1, 1)), '“A bath takes **minutes**.”')], ('Brush your hair. Seconds, minutes or hours?', 'minutes', 'hours'), use='3 picture cards')], short='Take a bath'),
    Q('Fly to London: hours', 'hours', [
    W('Circled minutes', 'Thinks a plane is very fast', 'A plane is fast, but London is far. The trip is about 7 hours.', 'Far away: it takes hours.', [
        S('Look at the trip', MM((fly(), 'Qatar to London')), '“London is **far**.”'), S('Compare', MM((brush(), 'minutes'), (fly(), 'hours')), '“Is it as short as brushing your teeth?” (No)'),
        S('Match the words', UNITS((2, 0), (2, 1)), '“It is long, like sleep. **Hours**.”')], ('Sleep at night. Seconds, minutes or hours?', 'hours', 'minutes'), use='a map and 3 picture cards')], short='Fly to London')]

# ================================================================ time to the hour
def blank(): return clk(11, 0, '')
D['k-tell-the-time-to-the-hour'] = [Q('It is 7 o’clock. Draw 11 o’clock', '7, hands at 12 and 11', [
    W('Drew long 11, short 12', 'Mixed up the 2 hands', 'Drew the long hand to 11 and the short hand to 12.', 'Long hand to 12. Short hand to 11.', [
        S('Draw the long hand', clk(11, 0, 'm', w='o’clock'), '“O’clock: the **long** hand goes to 12.”'), S('Draw the short hand', clk(11, 0, 'h', w='11'), '“The **short** hand tells the hour. It goes to 11.”'),
        S('Look at both hands', MM((clk(7, 0), '7 o’clock'), (clk(11, 0), '11 o’clock')), '“Long hand up. Short hand at 7, short hand at **11**.”')], ('Draw a clock. Make it show 3 o’clock.', 'long 12, short 3', 'long 3, short 12'), use=CLOCK),
    W('Said 12 o’clock', 'Read the long hand', 'The long hand at 12 tells us “o’clock”, not the hour.', 'The short hand tells the hour.', [
        S('Look at the long hand', clk(7, 0, 'm', w='o’clock'), '“Long hand at 12. We say **o’clock**.”'), S('Look at the short hand', clk(7, 0, 'h', w='7'), '“The short hand is at **7**.”'),
        S('Say it all', clk(7, 0, w='7 o’clock'), '“It is **7** o’clock.”')], ('Make a clock show 4:00. What time is it?', '4 o’clock', '12 o’clock'), use=CLOCK),
    W('Drew only 1 hand', 'Forgot a hand', 'Drew the short hand to 11. The long hand is missing.', 'A clock has 2 hands.', [
        S('Count the hands', clk(7, 0, w='2 hands'), '“1 long, 1 short. **2** hands.”'), S('Look at our clock', clk(11, 0, 'h', w='1 hand'), '“Only 1 hand. What is missing?” (The long hand)'),
        S('Draw the long hand', clk(11, 0, w='11 o’clock'), '“Long hand to **12**. Now it is 11 o’clock.”')], ('Draw a clock. Make it show 5 o’clock.', 'long 12, short 5', 'only short 5'), show=2, use=CLOCK)])]

# ================================================================ add and subtract in columns
add, sub = (lambda a, b, r='': C(a, b, '+', ans=r)), (lambda a, b, r='': C(a, b, '−', ans=r))
D['k-add-and-subtract-within-5-written-vertically-column-form'] = [Q('4 + 1 = 5 and 3 − 2 = 1', '5 and 1', [
    W('5 and 5', 'Added two times', 'Did not see the minus. Added 3 and 2.', 'Look at the sign first.', [
        S('Circle the sign', E('3 ((−)) 2'), '“This is **minus**. We take away.”'), S('Take 2 away', P('bbb', x=2), '“3 marbles. 2 go away. **1** is left.”'),
        S('Write it', sub(3, 2, '1'), '“3 take away 2 is **1**.”')], ('Write 4 and 1, one under the other, with −. Subtract.', '3', '5'), use=k_2.COUNT),
    W('5 and 2', 'Counted the crossed ones', 'Wrote how many go away. We want how many are left.', 'Count the ones with no cross.', [
        S('Look at the crosses', P('bbb', x=2), '“These **2** go away.”'), S('Find what is left', P('bbb', x=2, w={0: '1'}), '“No cross: **1**.”'),
        S('Write it', sub(3, 2, '1'), '“3 take away 2 is **1**.”')], ('Draw 5 balls. Cross out 3. How many are left?', '2', '3'), use=k_2.COUNT),
    W('4 and 1', 'Forgot the 1 more', 'Counted the 4 cookies and stopped. The cookie at the side counts too.', 'Look at both numbers: 4 and 1.', [
        S('Point to the 4', P('oooo o', hi=(0, 4)), '“These are the **4**. Is that all?” (No)'), S('Count on', P('oooo o', w={3: '4', 4: '5'}, hi=(4, 5)), '“4 ... **5**.”'),
        S('Write it', add(4, 1, '5'), '“4 and 1 make **5**.”')], ('Draw 2 balls, then 1 more ball. How many?', '3', '2'), use=k_2.COUNT)])]

# ================================================================ build and draw
def rec(num=0, k=4, balls=1, w=150, h=100):
    """The rectangle of the exit slide made of sticks. num = 1 counts the sticks, k = only the first k sticks."""
    p = [(24, 24), (24 + w, 24), (24 + w, 24 + h), (24, 24 + h)]; s = t = ''
    for i in range(4):
        (a, b), (c, d) = p[i], p[(i + 1) % 4]
        if i < k:
            s += ln(a, b, c, d, INK, 13) + ln(a, b, c, d, '#D9A05B', 8)
            if num: t += tx((a + c) / 2 + (0, -24, 0, 24)[i], (b + d) / 2 + (32, 9, -16, 9)[i], i + 1, 26)
        if balls: t += circ(a, b, 13, '#F08A24')
    return SV(w + 48, h + 48, s + t)
def dots(d='', c=RED, w=5, h=4):
    """Dots with a shape on them: d = corners as (column, row)."""
    q = 34; X = lambda i: 12 + i * q; s = ''.join(circ(X(x), X(y), 3.6, '#555', 0) for x in range(w + 1) for y in range(h + 1))
    if d: s += "<path d='M" + 'L'.join(f'{X(x)} {X(y)}' for x, y in d) + f"' fill='none' stroke='{c}' stroke-width='5' stroke-linecap='round' stroke-linejoin='round'/>"
    return SV(24 + w * q, 24 + h * q, s)
RE = [(1, 1), (4, 1), (4, 3), (1, 3), (1, 1)]
D['k-build-and-draw-shapes'] = [Q('4 sides. A rectangle on the dots', '4 sides, a rectangle', [
    W('8', 'Counted sticks and balls', 'Counted 4 sticks and 4 balls. The sticks are the sides.', 'A side is a stick. Do not count balls.', [
        S('Look at the shape', rec(), '“The sticks are the **sides**. The balls are the corners.”'), S('Take the balls away', rec(balls=0), '“Now I see only sides.”'),
        S('Count the sticks', rec(1), '“1, 2, 3, **4** sides. Now draw them on the dots.”')], ('Make a triangle with sticks and balls. How many sides?', '3', '6'), show=2, use='sticks and clay balls'),
    W('Drew a square', 'Made all the sides the same', '4 sides is right. But this shape has 2 long sides and 2 short sides.', 'Look: long, short, long, short.', [
        S('Touch a long side', MM((rec(k=1), 'long')), '“This side is **long**. The next side is short.”'), S('Draw a long side', dots(RE[:2]), '“Go dot to dot: 1, 2, **3** steps.”'),
        S('Draw the other sides', dots(RE), '“Short, long, short. A **rectangle**.”')], ('Draw a rectangle on dots. Are the 4 sides the same length?', 'No: 2 long, 2 short', 'Yes, all the same'), show=2, use='dot paper'),
    W('Drew only 3 sides', 'Left the shape open', 'Stopped too soon. There is a gap in the shape.', 'Close the shape: no gaps.', [
        S('Find the gap', dots(RE[:4]), '“1, 2, 3 sides. Is it closed?” (No)'), S('Count the sticks', rec(1), '“Our shape has **4** sides.”'),
        S('Draw the last side', dots(RE), '“Go back to the first dot. **4** sides, no gaps.”')], ('Draw a triangle on dots. How many sides do you draw?', '3', '2'), show=2, use='dot paper')])]

# ================================================================ sort and count
T3 = lambda *h: TB(['Balls', '6'], ['Bears', '3'], ['Total', '9'], hi=list(h))
D['k-sort-into-categories-count-each-group-and-find-the-total'] = [Q('Balls 6, bears 3, total 9', 'Total 9', [
    W('Total 6', 'Copied 1 group', 'Counted the balls and wrote 6 again. The bears are not in it.', 'Total means all of them.', [
        S('Count the balls', P('llllll', 1), '“1, 2, 3, 4, 5, **6** balls. Is that all?” (No)'), S('Put the bears with them', P('llllll|eee'), '“Total is **all** of them. Balls **and** bears.”'),
        S('Count them all', P('llllll|eee', 1), '“6 ... 7, 8, 9. The total is **9**.”')], ('5 cups and 2 spoons. What is the total?', '7', '5'), use='toys'),
    W('Total 8', 'Missed 1', 'Counted all the toys but missed 1. They are mixed, so it is easy to miss one.', 'Put them in a line. Touch each one.', [
        S('Put them in lines', P('llllll|eee'), '“Balls in a line. Bears in a line.”'), S('Touch and count', P('llllll|eee', 1), '“1 touch, 1 number: 1, 2, 3 ... **9**.”'),
        S('Fill in the table', T3((2, 1)), '“6 balls. 3 bears. **9** in total.”')], ('Drop 7 counters on the table. How many?', '7', '6'), use='toys'),
    W('3 balls, 6 bears', 'Wrote in the wrong row', 'The counts are right, but they are in the wrong rows.', 'Look at the picture in the row first.', [
        S('Touch the first row', SV(100, 100, at(6, 6, k_2.item('l'), 2.2)), '“What is in this row? **Balls**.”'), S('Count only the balls', P('llllll|eee', w={i: str(i + 1) for i in range(6)}, hi=(0, 6)), '“**6** balls. I write 6 in the ball row.”'),
        S('Then the bear row', T3((0, 1), (1, 1)), '“6 balls. 3 bears. The total is **9**.”')], ('2 cups, 5 spoons. How many in each row?', 'cups 2, spoons 5', 'cups 5, spoons 2'), use='toys')])]
