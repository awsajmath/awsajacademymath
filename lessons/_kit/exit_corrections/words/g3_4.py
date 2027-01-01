"""Grade 3, fourth batch: numbers to 10,000, estimating, number lines, km and m, decimals, fractions, money, coordinates, Roman numerals."""
import math
from kit import *

D = {}
INK, RED, BLUE, FILL, YEL = '#1A1614', '#C62828', '#0D47A1', '#7A9AC2', '#F6C96A'
CTRS, GRID, NLT = 'place value counters', 'a hundred grid', 'a number line'


# ---------------------------------------------------------------- my own drawings
def tx(x, y, s, z=20, c=BLUE): return f"<text x='{x:g}' y='{y:g}' font-size='{z}' fill='{c}' text-anchor='middle' font-family='Andika,Lexend,sans-serif' font-weight='700'>{s}</text>"
def ln(x, y, u, v, c=INK, w=3): return f"<path d='M{x:g} {y:g}L{u:g} {v:g}' fill='none' stroke='{c}' stroke-width='{w}' stroke-linecap='round'/>"


def PC(*d, new=None, hi=None):
    """Place value counters, thousands to ones: PC(3, 9, 0, 4). new = the column whose last counter is new (red ring), hi = the column to look at."""
    W, r, s = 80, 16, ''; rows = max(3, *((n + 1) // 2 for n in d)); H = 34 + rows * 33 + 6
    for i, n in enumerate(d):
        x = 3 + i * W; big = (1000, 100, 10, 1)[i]; col = ('#A9C3E3', '#A8D3AA', YEL, '#EDA9A4')[i]
        s += f"<rect x='{x}' y='3' width='{W}' height='{H}' fill='{'#FFF1C9' if hi == i else '#fff'}' stroke='{INK}' stroke-width='2.5'/>" + tx(x + W / 2, 25, ('Th', 'H', 'T', 'O')[i], 20, INK)
        for k in range(n):
            cx, cy = x + 22 + k % 2 * 36, 52 + k // 2 * 33; on = new == i and k == n - 1
            s += f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='{col}' stroke='{RED if on else INK}' stroke-width='{4 if on else 1.6}'/>" + tx(cx, cy + 5, f(big), 10 if big == 1000 else 13 if big == 100 else 16, INK)
    return SV(4 * W + 6, H + 6, s + ln(3, 34, 4 * W + 3, 34, INK, 2))


def PIE(w, n, d, xw=0, xn=0):
    """w whole circles and n/d of one more. xw = whole circles crossed out, xn = parts crossed out."""
    R, s, N = 40, '', w + 1; per = 3 if N > 3 else N; rows = -(-N // per)
    for i in range(N):
        cx, cy = 46 + i % per * 92, 46 + i // per * 90; p = lambda a, r=R: (cx + r * math.sin(a * 2 * math.pi), cy - r * math.cos(a * 2 * math.pi))
        if i < w:
            s += f"<circle cx='{cx}' cy='{cy}' r='{R}' fill='{FILL}' stroke='{INK}' stroke-width='3'/>"
            if i >= w - xw: s += ln(cx - 30, cy - 30, cx + 30, cy + 30, RED, 5) + ln(cx + 30, cy - 30, cx - 30, cy + 30, RED, 5)
        else:
            for k in range(d):
                a, b, m = p(k / d), p((k + 1) / d), p((k + .5) / d, R * .64)
                s += f"<path d='M{cx} {cy}L{a[0]:.1f} {a[1]:.1f}A{R} {R} 0 0 1 {b[0]:.1f} {b[1]:.1f}Z' fill='{YEL if k < n else '#fff'}' stroke='{INK}' stroke-width='2.4'/>"
                if n - xn <= k < n: s += ln(m[0] - 7, m[1] - 7, m[0] + 7, m[1] + 7, RED, 4) + ln(m[0] + 7, m[1] - 7, m[0] - 7, m[1] + 7, RED, 4)
    return SV(per * 92, rows * 90 + 4, s)


def PV4(*rows, hi=None): return TB(['Th', 'H', 'T', 'O'], *[[c for c in r] for r in rows], h=1, z=30, **({'hi': [(None, hi)]} if hi is not None else {}))
def PVD(*rows, hi=None): return TB(['Ones', 'Tenths', 'Hundredths'], *rows, h=1, z=30, **({'hi': [(None, hi)]} if hi is not None else {}))
def hops(k, n, a=0, **o): return dict(j=[(a + i * k, a + (i + 1) * k, str(i + 1)) for i in range(n)], **o)
def ends(*v): return [(x, f(x)) for x in v]
def BN(a, b, st, big, **o): return NL(a, b, st, big=big, t=ends(*range(a, b + 1, big)), **o)
def gaps(lo, x, hi, end):
    """Two jumps from x, back to lo and on to hi (to scale, but the short one is wide enough for its numbers)."""
    k = min(.66, max(.34, (x - lo) / (hi - lo))); at = {lo: 34, x: 34 + k * 232, hi: 266}; s = ln(6, 92, 294, 92)
    for v in (lo, hi):
        a, b = at[x], at[v]; d = 1 if b > a else -1
        s += f"<path d='M{a:.1f} 88Q{(a + b) / 2:.1f} 19 {b - 5 * d:.1f} 78' fill='none' stroke='#1F4E8C' stroke-width='3.5'/><path d='M{b:.1f} 90L{b - 13 * d:.1f} 80L{b - d:.1f} 73Z' fill='#1F4E8C'/>" + tx((a + b) / 2, 36, f(abs(v - x)), 23)
    return SV(300, 128, s + ''.join(ln(at[v], 85, at[v], 99) + tx(at[v], 122, f(v), 22, BLUE if v == end else INK) for v in (lo, x, hi)))
Z = ''
def tenbar(a): return BM([(1, '', 'b')] * a + [(1, str(i + 1), 'y') for i in range(10 - a)])


# ================================================================ subtract, km and m, estimate
D['g3-efficient-subtraction'] = [Q('2,907 − 1,999 = 908', '908', [
    W('906', 'Took 1 more away', 'Took away 2,000 to get 907, then took 1 more: **907 − 1 = 906**.', '2,000 is 1 too many. Give 1 back.', [
        S('Look at 1,999', L(2000, (1999, 2000, '+ 1')), '“1,999 is 1 less than 2,000.”'),
        S('Take away 2,000', L(907, (2907, 907, '− 2,000')), '“I need to take 1,999. I took 2,000. That is **1 too many**.”'),
        S('Give 1 back', L(908, (907, 908, '+ 1')), '“907 + 1 = 908. **2,907 − 1,999 = 908**”')], ('3,605 − 1,999 =', '1,606', '1,604'), show=2, use=NLT),
    W('907', 'Stopped too early', 'Took away 2,000, not 1,999: **2,907 − 2,000 = 907**, and stopped.', 'Add 1 to both numbers. The gap stays the same.', [
        S('Compare 1,999 and 2,000', L(2000, (1999, 2000, '+ 1')), '“2,000 is easy to take away. It is 1 more than 1,999.”'),
        S('Add 1 to both numbers', TB(['2,907', '+ 1', '2,908'], ['1,999', '+ 1', '2,000'], hi=[(None, 2)]), '“If I add 1 here, I add 1 there too. The gap stays the same.”'),
        S('Take away 2,000', L(908, (2908, 908, '− 2,000')), '“2,908 − 2,000 = 908, so **2,907 − 1,999 = 908**.”')], ('4,350 − 1,999 =', '2,351', '2,350'), use=NLT)], short='2,907 − 1,999'),
    Q('5,000 − 3,724 = 4,999 − 3,723 is true', 'True', [
    W('False', 'Thinks the gap changes', 'Thinks that new numbers make a new gap. But both numbers are 1 less, so the gap is the same.', 'Both numbers move 1. The gap stays the same.', [
        S('Try small numbers', NL(0, 6, 1, j=[(3, 5, '2')]), '“5 − 3. From 3 to 5 is a gap of **2**.”'),
        S('Make both 1 less', NL(0, 6, 1, j=[(2, 4, '2')]), '“4 − 2. The jump moved back 1. The gap is still **2**.”'),
        S('Look at the big numbers', TB(['5,000 − 3,724', '1,276'], ['4,999 − 3,723', '1,276'], hi=[(None, 1)]), '“Both numbers are 1 less. The difference is the same. **True**”')],
        ('True or false? 3,000 − 1,486 is the same as 2,999 − 1,485', 'True', 'False'), use=NLT)], short='True or false?')]

KM1 = lambda say: S('Start with 1 km', BM([(1, '1 km', 'b')], [(1, '1,000 m', 'y')]), say)
D['g3-equivalent-lengths-kilometres-and-metres'] = [Q('7 km = 7,000 m and 9,000 m = 9 km', '7,000 m; 9 km', [
    W('700 m', 'Multiplied by 100', 'Used 100 meters for 1 km: **7 × 100 = 700**. But 1 km is 1,000 m.', '1 km is 1,000 m. Count 7 thousands.', [
        KM1('“1 kilometer is **1,000** meters.”'),
        S('Jump 7 kilometers', NL(0, 7000, 1000, **hops(1000, 7, t=ends(0, 7000))), '“Each jump is 1,000 m. 1,000, 2,000, 3,000 ... **7,000**.”'),
        S('Write it in a table', TB(['km', 'm'], ['1', '1,000'], ['2', '2,000'], ['7', '7,000'], h=1, hi=[(3, None)]), '“7 thousands. **7 km = 7,000 m**”')], ('4 km = ? m', '4,000 m', '400 m'), use=NLT)], short='7 km and 9,000 m'),
    Q('6,450 m = 6 km 450 m', '6 km 450 m', [
    W('64 km 50 m', 'Split after 2 digits', 'Cut the number after the 4: 64 and 50. Only the **thousands** are kilometers.', 'Only the thousands are km.', [
        S('Find the thousands', PV4('6450', hi=0), '“How many thousands? **6**. Each thousand is 1 km.”'),
        S('Break apart 6,450', PW('6,450', '6,000', '450'), '“6,000 and 450. The 4 hundreds stay in the meters.”'),
        S('Write km and m', PW('6,450 m', '6 km', '450 m'), '“6,000 m is 6 km. **6,450 m = 6 km 450 m**”')], ('Write 3,270 m in km and m.', '3 km 270 m', '32 km 70 m')),
    W('6 km 45 m', 'Dropped the last 0', 'Wrote 45, not 450. The 6 km is right, but 4 hundreds and 5 tens is **450**.', 'Read all 3 digits after the thousands: 450.', [
        S('Read what comes after the 6', PV4('6450', hi=3), '“4 hundreds, 5 tens, **0 ones**. That is 450.”'),
        S('Compare 45 m and 450 m', LB(('450 m', 450, 'b'), ('45 m', 45, 'y')), '“45 m is much shorter. The 0 matters.”'),
        S('Write km and m', PW('6,450 m', '6 km', '450 m'), '“**6,450 m = 6 km 450 m**”')], ('Write 2,380 m in km and m.', '2 km 380 m', '2 km 38 m'))], short='6,450 m')]

D['g3-estimate-answers'] = [Q('607 + 395 is about 600 + 400 = 1,000', '600 + 400 = 1,000', [
    W('600 + 300 = 900', 'Rounded 395 down', 'Kept the 3 hundreds of 395. But 395 is only 5 away from **400**.', '395 is close to 400. Round it up.', [
        S('Put 395 on a line', BN(300, 400, 10, 50, m=[(395, '395', 'r')]), '“395 is between 300 and 400. Which one is it near?”'),
        S('Measure both gaps', gaps(300, 395, 400, 400), '“95 back to 300. Only **5** to 400. It rounds to **400**.”'),
        S('Add the rounded numbers', E('607 to **600**', '395 to **400**', '600 + 400 = **1,000**'), '“My estimate is **1,000**.”')], ('Estimate 504 + 296. Round to the nearest 100.', '500 + 300 = 800', '500 + 200 = 700'), use=NLT),
    W('610 + 400 = 1,010', 'Rounded to the nearest 10', 'Rounded to the nearest **10**: 607 to 610 and 395 to 400. The question says the nearest 100.', 'Nearest 100: 607 is between 600 and 700.', [
        S('Say the hundreds', HC(100, 1000, by=100, c=5, hi=[600, 700]), '“Nearest 100. 607 is between **600 and 700**.”'),
        S('Measure both gaps', gaps(600, 607, 700, 600), '“Only **7** back to 600. It rounds to **600**.”'),
        S('Add the rounded numbers', E('607 to **600**', '395 to **400**', '600 + 400 = **1,000**'), '“My estimate is **1,000**.”')], ('Estimate 308 + 196. Round to the nearest 100.', '300 + 200 = 500', '310 + 200 = 510'), use=NLT)], short='Estimate 607 + 395'),
    Q('Is the estimate 1,000 sensible for 1,002? Yes', 'Yes', [
    W('No', 'Wants the same number', 'Says no because 1,002 is not equal to 1,000. An estimate is **close**, not equal.', 'Close is enough. The gap is only 2.', [
        S('Put 1,002 on a line', BN(990, 1010, 1, 10, m=[(1002, '1,002', 'r')]), '“Is 1,002 near 1,000?”'),
        S('Find the gap', L(1002, (1000, 1002, '2')), '“The gap is only **2**. That is very small.”'),
        S('Compare the lengths', LB(('Estimate', 1000, 'b', '1,000'), ('Exact', 1002, 'y', '1,002')), '“Almost the same. An estimate is close, not equal. **Yes**, it is sensible.”')],
        ('Estimate: 700. Exact answer: 698. Is the estimate sensible?', 'Yes', 'No'), show=2, use=NLT)], short='Is it sensible?')]

D['g3-estimate-on-a-number-line-to-10000'] = [Q('Midpoint 5,000. The arrow goes to 7,500', '5,000; arrow at 7,500', [
    W('Drew it near 10,000', 'Thinks 7,500 is the end', 'Put 7,500 next to 10,000. But 7,500 is still **2,500** away from 10,000.', '7,500 is halfway from 5,000 to 10,000.', [
        S('Find the middle first', NL(0, 10000, 5000, m=[(5000, 'halfway', 'b')]), '“The middle of the line is **5,000**.”'),
        S('Cut the right half in 2', NL(0, 10000, 2500, t=ends(0, 5000, 10000), j=[(5000, 7500, '2,500'), (7500, 10000, '2,500')]), '“From 5,000 to 7,500 and from 7,500 to 10,000. The same gap.”'),
        S('Draw the arrow', NL(0, 10000, 5000, m=[(7500, '7,500', 'r')]), '“7,500 is **halfway** between 5,000 and 10,000.”')],
        ('Draw a line from 0 to 1,000. Where is 750?', 'Halfway, 500 to 1,000', 'Next to 1,000'), use='a strip of paper to fold'),
    W('Drew it at 2,500', 'Used the wrong half', 'Found the halfway point between 0 and 5,000. That is **2,500**, not 7,500.', '7,500 is more than 5,000. Go to the right.', [
        S('Compare with 5,000', LB(('7,500', 7500, 'b'), ('5,000', 5000, 'y')), '“7,500 is **more** than 5,000.”'),
        S('Go to the right half', NL(5000, 10000, 2500, m=[(7500, 'halfway', 'r')]), '“More than 5,000 is on the **right**. 7,500 is in the middle here.”'),
        S('Draw the arrow', NL(0, 10000, 5000, m=[(7500, '7,500', 'r')]), '“7,500 is halfway between **5,000 and 10,000**.”')],
        ('Draw a line from 0 to 100. Where is 75?', 'Halfway, 50 to 100', 'Halfway, 0 to 50'), use='a strip of paper to fold'),
    W('500', 'Halved 1,000', 'Read 10,000 as 1,000 and wrote half of it: **1,000 ÷ 2 = 500**.', '10,000 is 10 thousands. Half is 5 thousands.', [
        S('Count the thousands', HC(1000, 10000, by=1000, c=5, hi=[10000]), '“10,000 is **10 thousands**. Count them with me.”'),
        S('Share them in 2 halves', NL(0, 10000, 1000, t=ends(0, 10000), j=[(0, 5000, '5 thousands'), (5000, 10000, '5 thousands')]), '“Half of 10 thousands is **5 thousands**.”'),
        S('Write the midpoint', NL(0, 10000, 5000, m=[(5000, '5,000', 'r')]), '“5 thousands. The midpoint is **5,000**.”')],
        ('What is the midpoint of 0 and 8,000?', '4,000', '400'), use=NLT)])]

D['g3-find-1-10-100-1000-more-or-less'] = [Q('100 more than 3,904 = 4,004', '4,004', [
    W('3,004', 'Lost the new thousand', 'Said 9 hundreds and 1 more is 10, wrote 0 hundreds, and forgot the **new thousand**.', '10 hundreds make 1 new thousand.', [
        S('Make 3,904', PC(3, 9, 0, 4, hi=1), '“How many hundreds? **9**.”'), S('Put 1 more hundred', PC(3, 10, 0, 4, new=1), '“Now I have **10 hundreds**. That is 1 thousand.”'),
        S('Exchange 10 hundreds', PC(4, 0, 0, 4, new=0), '“10 hundreds for 1 new thousand. **4,004**”')], ('100 more than 2,936 =', '3,036', '2,036'), show=2, use=CTRS),
    W('3,914', 'Added 10', 'Added 1 ten, not 1 hundred: **3,904 + 10 = 3,914**.', '100 is 1 hundred. Add it to the hundreds.', [
        S('Compare 100 and 10', MM((B(100), '100'), (B(10), '10')), '“100 is 1 **hundred**. 10 is 1 ten.”'), S('Put 1 more hundred', PC(3, 10, 0, 4, new=1), '“It goes with the hundreds. 9 and 1 more is **10 hundreds**.”'),
        S('Exchange 10 hundreds', PV4('3904', '4004', hi=0), '“10 hundreds make 1 thousand. 3,904 changes to **4,004**.”')], ('100 more than 5,921 =', '6,021', '5,931'), use=CTRS)], short='100 more than 3,904'),
    Q("Rashid's number: 1,000 less than 3,942 = 2,942", '2,942', [
    W('4,942', 'Added 1,000', 'Saw the word “more” and added: **3,942 + 1,000 = 4,942**. But 3,942 is already the bigger number.', '3,942 is the bigger number. Go back 1,000.', [
        S('Draw the story', BM([(2942, '?', 'b'), (1000, '1,000', 'y')], [(3942, '3,942')]), "“Rashid's number and 1,000 more make 3,942.”"),
        S('Go back 1,000', L(2942, (3942, 2942, '− 1,000')), "“Rashid's number is **smaller**. I take away 1,000.”"),
        S('Change the thousands', PV4('3942', '2942', hi=0), "“3 thousands to 2 thousands. Rashid's number is **2,942**.”")], ('1,000 more than my number is 6,518. What is my number?', '5,518', '7,518'), use=CTRS)], short="Rashid's number")]

D['g3-flexible-partitioning-of-numbers-to-10000'] = [Q('2,339 = 2,000 + 300 + 20 + 19', '20', [
    W('30', 'Read the tens digit', 'Saw the 3 tens in 2,339 and wrote 30. But 1 of the tens is already in the **19**.', '1 ten is inside the 19. Only 2 tens are left.', [
        S('Make the last part, 39', B(39), '“2,000 and 300 are done. **39** is left: 3 tens and 9 ones.”'), S('Exchange 1 ten', B((0, 2, 19), n={'o': 10}, g={'t': 1}), '“1 ten is 10 ones. Now I have **2 tens** and 19 ones.”'),
        S('Write the 2 parts', PW(39, 20, 19), '“39 is 20 and 19. The missing number is **20**.”')], ('1,458 = 1,000 + 400 + ? + 18', '40', '50'), use=BLOCKS),
    W('39', 'Forgot the 19', 'Found what is left after 2,000 and 300. That is **39**. But 19 of it is already there.', 'Take the 19 away from 39.', [
        S('Take out 2,000 and 300', PW('2,339', '2,000', '300', '39'), '“**39** is left.”'), S('Look for the 19', R(39, '?', '19', 'a', v=[20, 19]), '“39 is the whole. 19 is one part. What is the other part?”'),
        S('Take away 19', B(39, x={'t': 1, 'o': 9}), '“39 − 19 = 20. The missing number is **20**.”')], ('1,547 = 1,000 + 500 + ? + 17', '30', '47'), use=BLOCKS)], short='The missing number'),
    Q('50 tens = 500, so “50 tens = 5,000” is false', 'False', [
    W('True', 'Thinks 10 tens make 1,000', 'Thinks that 10 tens make 1,000. But 10 tens make **100**.', '10 tens are 100. So 50 tens are 500.', [
        S('Count 10 tens', B((0, 10, 0)), '“10, 20, 30 ... 100. 10 tens make **100**.”'), S('Show 50 tens', B(500), '“Each square is 10 tens. 5 squares are **50 tens**.”'),
        S('Write it in a table', TB(['tens', 'number'], ['10', '100'], ['50', '500'], ['500', '5,000'], h=1, hi=[(2, None)]), '“50 tens = **500**, not 5,000. **False**”')], ('True or false? 30 tens = 3,000', 'False', 'True'), use=BLOCKS)], short='True or false?')]


# ================================================================ decimals and fractions
D['g3-flexibly-partition-decimals'] = [Q('0.62 = 0.6 + 0.02 = 0.5 + 0.12', '0.6 + 0.02; 0.5 + 0.12', [
    W('Wrote 1 split twice', 'Same parts again', 'Wrote 0.6 + 0.02 two times, or turned it round: 0.02 + 0.6. The parts are the same.', 'Move 1 tenth to the other part.', [
        S('Show the first way', DG((60, '0.6 + 0.02', 2)), '“Blue is 0.6. Yellow is 0.02.”'), S('Move 1 tenth', DG((50, '0.5 + 0.12', 12)), '“1 blue column is now yellow. The parts are **new**.”'),
        S('Compare the 2 ways', DG((60, '0.6 + 0.02', 2), (50, '0.5 + 0.12', 12)), '“Both make 0.62. **0.6 + 0.02** and **0.5 + 0.12**.”')], ('Break apart 0.35 in 2 different ways.', '0.3 + 0.05; 0.2 + 0.15', '0.3 + 0.05 twice'), use=GRID + ' and 2 colors'),
    W('0.6 + 0.2', 'Wrote 2 tenths for the 2', 'Used 0.2 for the last digit. But **0.6 + 0.2 = 0.8**. The 2 is 2 hundredths, 0.02.', 'The 2 is 2 hundredths: 0.02.', [
        S('Color 0.62', DG((62, '0.62')), '“6 full columns and **2 small squares**.”'), S('Compare 0.2 and 0.02', DG((20, '0.2'), (2, '0.02')), '“0.2 is 2 full columns. 2 small squares are **0.02**.”'),
        S('Write the parts', DG((60, '0.6 + 0.02', 2)), '“**0.62 = 0.6 + 0.02**. Another way is 0.5 + 0.12.”')], ('Break apart 0.47 into tenths and hundredths.', '0.4 + 0.07', '0.4 + 0.7'), use=GRID)], short='Break apart 0.62'),
    Q('0.91 = 0.7 + 0.21', '0.21', [
    W('0.2', 'Left out the hundredth', 'Used only the tenths: 9 tenths − 7 tenths is 2 tenths. The **1 hundredth** is missing.', '2 tenths and 1 hundredth: 0.21.', [
        S('Color 0.91', DG((91, '0.91')), '“9 full columns and **1 small square**.”'), S('Color 7 columns blue', DG((70, '0.7 + ?', 21)), '“How much is yellow? 2 columns and **1 small square**.”'),
        S('Jump from 0.7 to 0.91', L(.91, (.7, .9, '+ 0.2'), (.9, .91, '+ 0.01')), '“0.2 and 0.01 is 0.21. **0.91 = 0.7 + 0.21**”')], ('0.83 = 0.5 + ?', '0.33', '0.3'), use=GRID),
    W('0.84', 'Took 7 hundredths', 'Took away 0.07, not 0.7: **0.91 − 0.07 = 0.84**.', '0.7 is 7 tenths. Take from the tenths.', [
        S('Compare 0.7 and 0.07', DG((70, '0.7'), (7, '0.07')), '“0.7 is 7 full columns. 0.07 is 7 small squares.”'), S('Line up the places', PVD(['0', '9', '1'], ['0', '7', '0'], hi=1), '“7 tenths go under the 9 tenths. 9 − 7 = **2 tenths**.”'),
        S('Fill the grid', DG((70, '0.7 + 0.21', 21)), '“2 tenths and 1 hundredth. **0.91 = 0.7 + 0.21**”')], ('0.65 = 0.4 + ?', '0.25', '0.61'), use=GRID)], short='0.91 = 0.7 + ?')]

SEV = lambda **o: NL(0, 1, 1 / 7, t=[(0, '0'), (1, '1')], **o)
D['g3-fractions-on-a-number-line'] = [Q('7 equal intervals: each one is 1/7', '1/7', [
    W('1/8' + Z, 'Counted the marks', 'Counted all the marks: 8. But there are only **7** spaces.', 'Count the spaces, not the marks.', [
        S('Look at the line', SEV(), '“Marks are the short lines. Intervals are the **spaces**.”'), S('Count the jumps', SEV(**hops(1 / 7, 7)), '“Jump from 0 to 1. 1, 2, 3, 4, 5, 6, **7** jumps.”'),
        S('Name 1 jump', SEV(j=[(0, 1 / 7, '1/7')]), '“7 equal jumps make 1. Each interval is **1/7**.”')], ('A line from 0 to 1 has 5 equal intervals. What is each interval?', '1/5', '1/6'), use='a number line and a pencil'),
    W('1/6' + Z, 'Counted the marks inside', 'Counted only the 6 marks between 0 and 1. But 6 marks make **7** spaces.', 'Count every space, from 0 to 1.', [
        S('Draw a bar over the line', BM([(1, str(i + 1), 'y' if i in (0, 6) else 'b') for i in range(7)]), '“6 cuts make **7** parts. Count them.”'),
        S('Find the first and last jump', SEV(j=[(0, 1 / 7, 'first'), (6 / 7, 1, 'last')]), '“The first jump starts at 0. The last jump ends at 1. Count them **too**.”'),
        S('Name 1 part', FR((1, 7, '1/7')), '“1 of 7 equal parts. Each interval is **1/7**.”')], ('A line from 0 to 1 has 5 equal intervals. What is each interval?', '1/5', '1/4'), use='a number line and a strip of paper'),
    W('7/1' + Z, 'Wrote it upside down', 'Put the 7 on top. The number of equal parts in the whole goes **under** the line.', '7 equal parts: the 7 goes under the line.', [
        S('Show the whole', FR((7, 7)), '“The whole is cut into **7** equal parts.”'), S('Point to 1 part', FR((1, 7)), '“I look at **1** part.”'),
        S('Write the fraction', TB(['1', 'the part we look at'], ['7', 'parts in the whole'], hi=[(None, 0)]), '“1 on top, 7 under it. Each interval is **1/7**.”')], ('A line from 0 to 1 has 4 equal intervals. What is each interval?', '1/4', '4/1'), use='fraction strips')])]

D['g3-informal-written-methods-for-multiplication'] = [Q('28 × 3 = 60 + 24 = 84', '60 + 24 = 84', [
    W('6 + 24 = 30', 'Used 2, not 20', 'Multiplied the 2 as 2 ones: **2 × 3 = 6**. The 2 in 28 is 2 tens, 20.', 'The 2 is 20. 20 × 3 = 60.', [
        S('Make 3 groups of 28', MM(B(28), B(28), B(28)), '“28 × 3 has the same answer as 3 groups of 28.”'), S('Put the tens together', B(60), '“2 tens, 3 times. **6 tens** is 60, not 6.”'),
        S('Fill in the parts', GM([20, 8], [3], [[60, 24]]), '“60 + 24 = 84. **28 × 3 = 84**”')], ('37 × 2 =', '74', '20'), use=BLOCKS),
    W('44', 'Multiplied only the ones', 'Did 8 × 3 = 24 but kept the 20: **20 + 24 = 44**. The 20 must be multiplied too.', 'Multiply both parts by 3.', [
        S('Break apart 28', GM([20, 8], [3], [['?', '?']]), '“3 times the 20 **and** 3 times the 8. There are 2 boxes to fill.”'), S('Make 20, 3 times', MM((B(20), '20'), (B(20), '40'), (B(20), '60')), '“20, 40, **60**.”'),
        S('Fill in the parts', GM([20, 8], [3], [[60, 24]]), '“60 + 24 = 84. **28 × 3 = 84**”')], ('26 × 4 =', '104', '44'), show=2, use=BLOCKS)], short='28 × 3'),
    Q('46 pens in a box: 3 boxes have 138 pens', '138 pens', [
    W('49', 'Added 46 and 3', 'Added: **46 + 3 = 49**. The 3 is 3 boxes, not 3 pens.', '3 boxes of 46. Multiply.', [
        S('Draw the boxes', BM([(1, '46', 'b'), (1, '46', 'b'), (1, '46', 'b')], top='?'), '“3 boxes. **46 pens** in every box.”'), S('Multiply each part', GM([40, 6], [3], [[120, 18]]), '“40 × 3 = 120. 6 × 3 = 18.”'),
        S('Add the parts', BM([(120, '120', 'b'), (60, '18', 'y')], top='138'), '“120 + 18 = 138. There are **138 pens**.”')], ('A box has 34 pens. Find the pens in 2 boxes.', '68', '36'), use=BLOCKS)], short='Pens in 3 boxes')]

TREE = [(str(i + 1), v) for i, v in enumerate((9, 11, 13, 7, 9, 11))]
tree = lambda i: BG(*TREE, g='line', step=2, max=14, hi=i)
D['g3-interpret-line-graphs'] = [Q('In year 2 the tree was 11 m tall', '11 m', [
    W('12 m', 'Read the line above', 'Read the gridline above the dot. The dot is **halfway** between 10 and 12.', 'Halfway between 10 and 12 is 11.', [
        S('Up from year 2, then across', tree(1), '“Start at year 2. Go up to the dot. Go across to the numbers.”'), S('Look between the lines', BN(0, 14, 1, 2, m=[(11, 'the dot', 'r')]), '“The dot is not on 12. It is between **10 and 12**.”'),
        S('Read halfway', NL(10, 12, 1, m=[(11, '11 m', 'r')]), '“Halfway between 10 and 12 is 11. The tree was **11 m** tall.”')], ('Same graph. How tall was the tree in year 5?', '9 m', '10 m'), use='the graph and a ruler'),
    W('10.5 m', 'Half a space is 0.5', 'Saw that the dot is halfway and added 0.5. But 1 space is **2 m**, so half a space is 1 m.', 'The lines go up in 2s. Half of 2 is 1.', [
        S('Find the size of 1 space', NL(0, 14, 2, j=[(i, i + 2, '+ 2') for i in range(0, 14, 2)]), '“0, 2, 4, 6. The lines go up in **2s**.”'), S('Halve the space', BM([(2, '2 m')], [(1, '1 m', 'b'), (1, '1 m', 'y')]), '“Half of 2 m is **1 m**.”'),
        S('Add 1 to 10', L(11, (10, 11, '+ 1'), (11, 12, '+ 1')), '“10 + 1 = 11. The tree was **11 m** tall.”')], ('Same graph. How tall was the tree in year 5?', '9 m', '8.5 m'), use='the graph and a ruler')], short='Height in year 2'),
    Q('The tree was 7 m tall in year 4', 'year 4', [
    W('year 7', 'Wrote the height', 'Wrote the 7 from the question. 7 m is the **height**. The question asks for the year.', 'Find 7 on the side. Read the year at the bottom.', [
        S('Read the 2 sides of the graph', TB(['up the side', 'height in m'], ['along the bottom', 'year']), '“7 m is a height. I find it **up the side**.”'), S('Across from 7, then down', tree(3), '“7 is halfway between 6 and 8. Go across to the dot. Now go **down**.”'),
        S('Read the year', TB(['year', '1', '2', '3', '4', '5', '6'], ['m', '9', '11', '13', '7', '9', '11'], hi=[(None, 4)]), '“Under the dot is 4. The tree was 7 m in **year 4**.”')], ('Same graph. In which year was the tree 13 m?', 'year 3', 'year 13'), use='the graph and a ruler')], short='When was it 7 m?')]

D['g3-make-a-whole-with-hundredths'] = [Q('0.34 + 0.66 = 1', '0.66', [
    W('0.76', 'Made each digit up to 10', 'Did 4 + 6 = 10 and 3 + 7 = 10. But the 10 hundredths make **1 more tenth**.', '6 hundredths fill a column. Then 6 columns are left.', [
        S('Color 0.34', DG((34, '0.34')), '“3 full columns and 4 small squares.”'), S('Fill the next column', DG((34, '0.34 + 0.06', 6)), '“6 more squares. Now **4** columns are full, not 3.”'),
        S('Fill the other 6 columns', DG((34, '0.34 + 0.66', 66)), '“6 squares and 6 columns: 0.66. **0.34 + 0.66 = 1**”')], ('0.27 + ? = 1', '0.73', '0.83'), use=GRID),
    W('66', 'Left out “0.”', 'Counted 66 empty squares and wrote 66. But each square is 1 **hundredth**.', '66 hundredths is 0.66.', [
        S('Count the empty squares', DG((34, '0.34')), '“100 squares. 34 are blue. **66** are empty.”'), S('Say what 1 square is', DG((1, '0.01'), (66, '0.66')), '“1 square is 1 hundredth. 66 squares are **66 hundredths**.”'),
        S('Fill the whole', DG((34, '0.34 + 0.66', 66)), '“66 would be 66 wholes. **0.34 + 0.66 = 1**”')], ('0.58 + ? = 1', '0.42', '42'), use=GRID),
    W('1.34', 'Added 1 and 0.34', 'Added the 2 numbers: **0.34 + 1 = 1.34**. But 1 is the whole, not a part.', '1 is the whole. Find the other part.', [
        S('Show the whole', R(1, '0.34', '?', 'w', v=[34, 66]), '“1 is **all of it**. 0.34 is one part.”'), S('Count the empty squares', DG((34, '0.34')), '“The whole grid is 1. How many squares are empty? **66**.”'),
        S('Fill the whole', DG((34, '0.34 + 0.66', 66)), '“66 hundredths more. **0.34 + 0.66 = 1**”')], ('0.45 + ? = 1', '0.55', '1.45'), show=2, use=GRID)])]

D['g3-make-a-whole-with-tenths'] = [Q('0.1 + 0.9 = 1, and 1/10 + 9/10 = 1', '0.9 and 9/10', [
    W('0.9/10', 'Put 0.9 in the fraction', 'Wrote the decimal 0.9 on top of the 10. The top number counts the parts: **9**.', 'Count the parts: 9 parts of 10.', [
        S('Count the white parts', FR((1, 10)), '“10 equal parts. 1 is blue. How many are white? **9**.”'), S('Write each amount 2 ways', TB(['decimal', 'fraction'], ['0.1', '1/10'], ['0.9', '9/10'], h=1, hi=[(2, None)]), '“0.9 and **9/10** are the same amount. Use one or the other.”'),
        S('Fill the whole', tenbar(1), '“1 part and 9 parts make the whole. **1/10 + 9/10 = 1**”')], ('0.3 + 0.7 = 1. Write it with fractions: 3/10 + ?', '7/10', '0.7/10'), use='fraction strips'),
    W('9', 'Left out “0.”', 'Counted 9 white parts and wrote 9. But each part is 1 **tenth**, so 9 parts are 0.9.', '9 parts are 9 tenths: 0.9.', [
        S('Count the parts', tenbar(1), '“9 more parts. Each part is **1 tenth**.”'), S('Compare 9 and 0.9', LB(('9', 9, 'b'), ('0.9', .9, 'y')), '“9 is 9 wholes. **0.9** is less than 1 whole.”'),
        S('Jump to 1', L(1, (.1, 1, '+ 0.9')), '“**0.1 + 0.9 = 1**”')], ('0.4 + ? = 1', '0.6', '6'), use='fraction strips'),
    W('10/10', 'Wrote the whole', 'Wrote all 10 parts. **10/10** is the whole. The question asks for the part that is missing.', '10 parts in all. 1 is there already.', [
        S('Show the whole', FR((10, 10, '10/10'), (1, 10, '1/10', 'y')), '“10 parts are the whole. **1** part is there already.”'), S('Find the missing part', R(1, '1/10', '?', 'b', v=[3, 7]), '“1 is all of it. What is the **other** part?”'),
        S('Count the parts that are left', tenbar(1), '“1, 2, 3 ... 9. **1/10 + 9/10 = 1**”')], ('3/10 + ? = 1', '7/10', '10/10'), show=2, use='fraction strips')])]

D['g3-measure-in-kilometres-and-metres'] = [Q('There are 1,000 meters in 1 kilometer', '1,000', [
    W('100', 'Mixed up meters and km', 'Used the fact for 1 meter: 1 m = 100 cm. 1 **kilometer** is 1,000 meters.', '1 km is 10 jumps of 100 m.', [
        S('Read the 2 facts', TB(['1 meter', '100 cm'], ['1 kilometer', '1,000 m'], hi=[(1, None)]), '“100 is for meters and centimeters. We need **kilometers**.”'), S('Jump in 100s', NL(0, 1000, 100, **hops(100, 10, t=ends(0, 1000))), '“Each jump is 100 m. We need **10** jumps to make 1 km.”'),
        S('Say the fact', NL(0, 1000, 1000, t=[(0, '0'), (1000, '1,000 m')], j=[(0, 1000, '1 km')]), '“There are **1,000** meters in 1 kilometer.”')], ('How many meters are in 2 kilometers?', '2,000', '200'), use=NLT)], short='Meters in 1 km'),
    Q('5 km 600 m is greater than 5,060 m', 'a) 5 km 600 m', [
    W('b) 5,060 m', 'Looked for a big number', 'Saw 5,060 and chose it because it looks bigger than 5 and 600. Change the **km to m** first.', 'Write both in meters, then compare.', [
        S('Change 5 km to meters', NL(0, 5000, 1000, **hops(1000, 5)), '“5 jumps of 1,000 m. 5 km is **5,000 m**.”'), S('Add the 600 m', PW('5,600 m', '5,000 m', '600 m'), '“5 km 600 m is **5,600 m**.”'),
        S('Compare the hundreds', PV4('5600', '5060', hi=1), '“6 hundreds is more than 0 hundreds. **a) 5 km 600 m** is greater.”')], ('Which is greater? a) 3 km 400 m  b) 3,040 m', 'a) 3 km 400 m', 'b) 3,040 m'), use='a place value chart'),
    W('Said they are equal', 'Read 600 as 60', 'Wrote 5 km 600 m as 5,060 m. But 600 m is **6 hundreds**, not 6 tens.', '600 is 6 hundreds: 5,600 m.', [
        S('Compare 600 and 60', LB(('600 m', 600, 'b'), ('60 m', 60, 'y')), '“600 m is much longer than 60 m.”'), S('Write both in meters', PV4('5600', '5060', hi=1), '“600 goes in the **hundreds**. 60 goes in the tens.”'),
        S('Put both on a line', BN(5000, 6000, 100, 1000, m=[(5060, 'b', 'b'), (5600, 'a', 'r')]), '“5,600 is farther along. **a) 5 km 600 m** is greater.”')], ('Which is greater? a) 2 km 300 m  b) 2,030 m', 'a) 2 km 300 m', 'They are equal'), use='a place value chart')], short='Which is greater?')]

SAME = S('Compare the answers', BS('6,000', '6,000'), '“Both sides are 6,000. The sign is **=**.”')
D['g3-multiply-by-100'] = [Q('27 × 100 = 2,700', '2,700', [
    W('270', 'Multiplied by 10', 'Moved the digits 1 place: **27 × 10 = 270**. For × 100 they move **2** places.', '× 100: each digit moves 2 places.', [
        S('Show 2 × 100', B(200), '“2 hundreds is 200. So 27 × 100 is **27 hundreds**.”'), S('Move each digit 2 places', PV4(['', '', '2', '7'], '2700'), '“2 goes from tens to thousands. 7 goes from ones to hundreds.”'),
        S('Compare × 10 and × 100', TB(['27 × 1', '27'], ['27 × 10', '270'], ['27 × 100', '2,700'], hi=[(2, None)]), '“**27 × 100 = 2,700**”')], ('34 × 100 =', '3,400', '340'), use='a place value chart')], short='27 × 100'),
    Q('60 × 100 = 600 × 10', '=', [
    W('>', 'Looked only at × 100', 'Thinks × 100 is always bigger than × 10. But 60 is smaller than 600. Work out **both sides**.', 'Work out both sides first.', [
        S('Work out 60 × 100', PV4(['', '', '6', '0'], '6000'), '“× 100: the 6 moves **2** places. 6,000.”'), S('Work out 600 × 10', PV4(['', '6', '0', '0'], '6000'), '“× 10: the 6 moves **1** place. 6,000.”'), SAME], ('Write the sign: 40 × 100 ○ 400 × 10', '=', '>'), show=2, use='a place value chart'),
    W('<', 'Looked only at 600', 'Saw that 600 is bigger than 60 and stopped. Look at **× 100 and × 10** too.', 'Look at both numbers on each side.', [
        S('Circle what we multiply by', E('60 × ((100))', '600 × ((10))'), '“60 is 10 times smaller. But 100 is 10 times **bigger** than 10.”'), S('Work out both sides', TB(['60 × 100', '6,000'], ['600 × 10', '6,000'], hi=[(None, 1)]), '“6 tens × 100 is 6,000. 6 hundreds × 10 is **6,000**.”'), SAME], ('Write the sign: 70 × 100 ○ 700 × 10', '=', '<'), use='a place value chart')], short='60 × 100 and 600 × 10')]


# ================================================================ number lines, order, break apart
def marks(end, st, at, unit):
    """Counted the marks (with 0), not the jumps."""
    k = at // st; e = ends(0, end)
    return [S('Put your finger on 0', NL(0, end, st, t=e, m=[(at, '?', 'r')]), '“We start at 0. **0 is not a jump**.”'), S('Count the jumps', NL(0, end, st, t=e, **hops(st, k)), f'“{", ".join(str(i) for i in range(1, k))}, **{k}** jumps. Each jump is {f(st)}.”'),
            S('Write the number', NL(0, end, st, t=ends(0, at, end), m=[(at, f(at), 'r')]), f'“{k} {unit}. The arrow is at **{f(at)}**.”')]


D['g3-number-line-to-1000'] = [Q('The arrow is at 800', '800', [
    W('900', 'Counted the marks', 'Counted 0 as the first mark: 9 marks. But there are only **8** jumps from 0.', 'Count the jumps, not the marks.', marks(1000, 100, 800, 'hundreds'),
        ('A line from 0 to 1,000 has 10 jumps. The arrow is 6 jumps after 0.', '600', '700'), use=NLT),
    W('8', 'Counted in ones', 'Counted the jumps, 8, and wrote 8. But each jump is **100**, not 1.', 'Each jump is 100. Count in hundreds.', [
        S('Find the size of 1 jump', NL(0, 1000, 100, t=ends(0, 1000), j=[(0, 100, '100')]), '“10 equal jumps make 1,000. So 1 jump is **100**.”'), S('Count in hundreds', HC(100, 1000, by=100, c=5, hi=[800]), '“100, 200, 300 ... **800**. Stop after 8 jumps.”'),
        S('Write the number', NL(0, 1000, 100, t=ends(0, 800, 1000), m=[(800, '800', 'r')]), '“8 jumps of 100. The arrow is at **800**.”')], ('A line from 0 to 1,000 has 10 jumps. The arrow is 6 jumps after 0.', '600', '6'), use=NLT)], short='The arrow'),
    Q('The midpoint of 800 and 900 is 850', '850', [
    W('50', 'Forgot to start at 800', 'Found half of the gap, **100 ÷ 2 = 50**, and stopped. The line starts at 800, not 0.', 'Start at 800, then add 50.', [
        S('Find the gap', NL(800, 900, 100, j=[(800, 900, '100')]), '“From 800 to 900 is **100**. Half of 100 is 50.”'), S('Start at 800', NL(800, 900, 50, t=ends(800, 900), j=[(800, 850, '+ 50'), (850, 900, '+ 50')]), '“I do not start at 0. I start at **800** and add 50.”'),
        S('Write the midpoint', NL(800, 900, 50, m=[(850, '850', 'r')]), '“800 + 50 = 850. The midpoint is **850**.”')], ('Find the midpoint of 300 and 400.', '350', '50'), use=NLT)], short='The midpoint')]

D['g3-number-line-to-10000'] = [Q('The arrow is at 3,000', '3,000', [
    W('4,000', 'Counted the marks', 'Counted 0 as the first mark: 4 marks. But there are only **3** jumps from 0.', 'Count the jumps, not the marks.', marks(5000, 1000, 3000, 'thousands'),
        ('A line from 0 to 5,000 has 5 jumps. The arrow is 2 jumps after 0.', '2,000', '3,000'), use=NLT),
    W('300', 'Used jumps of 100', 'Counted 100, 200, 300. But 5 jumps make 5,000, so each jump is **1,000**.', 'Each jump is 1,000. Count in thousands.', [
        S('Find the size of 1 jump', NL(0, 5000, 1000, t=ends(0, 5000), j=[(0, 1000, '1,000')]), '“5 equal jumps make 5,000. 1 jump is **1,000**.”'), S('Count in thousands', HC(1000, 5000, by=1000, c=5, hi=[3000]), '“1,000, 2,000, **3,000**. Stop after 3 jumps.”'),
        S('Write the number', NL(0, 5000, 1000, m=[(3000, '3,000', 'r')]), '“3 jumps of 1,000. The arrow is at **3,000**.”')], ('A line from 0 to 5,000 has 5 jumps. The arrow is 4 jumps after 0.', '4,000', '400'), use=NLT)], short='The arrow'),
    Q('Halfway between 2,000 and 3,000 is 2,500', '2,500', [
    W('2,050', 'Halved 100', 'Used a gap of 100: **100 ÷ 2 = 50**. The gap from 2,000 to 3,000 is **1,000**.', 'The gap is 1,000. Half of it is 500.', [
        S('Find the gap', NL(2000, 3000, 1000, j=[(2000, 3000, '1,000')]), '“From 2,000 to 3,000 is **1,000**, not 100.”'), S('Halve the gap', BM([(2, '1,000', 'b')], [(1, '500', 'y'), (1, '500', 'y')]), '“Half of 1,000 is **500**.”'),
        S('Jump 500 from 2,000', L(2500, (2000, 2500, '+ 500'), (2500, 3000, '+ 500')), '“2,000 + 500 = 2,500. Halfway is **2,500**.”')], ('What is halfway between 6,000 and 7,000?', '6,500', '6,050'), use=NLT)], short='Halfway')]

SIX = lambda **o: NL(2, 3, 1 / 6, t=[(2, '2'), (3, '3')], **o)
D['g3-number-lines-with-mixed-numbers'] = [Q('4 intervals of 1/6 after 2 is 2 4/6', '2 4/6', [
    W('4/6' + Z, 'Forgot the whole number', 'Counted 4 sixths, but forgot that the line starts at **2**. 4/6 is less than 1.', 'Start at 2: 2 and 4 sixths.', [
        S('Say where the line starts', SIX(m=[(2, 'start', 'b')]), '“The line does not start at 0. It starts at **2**.”'), S('Jump from 2', SIX(**hops(1 / 6, 4, 2)), '“1, 2, 3, 4 sixths **after 2**.”'),
        S('Show the number', PIE(2, 4, 6), '“2 wholes and 4 sixths. The arrow is at **2 4/6**.”')], ('A line from 5 to 6 has 4 equal intervals. The arrow is 3 after 5.', '5 3/4', '3/4'), use=NLT + ' and fraction circles'),
    W('2 4/7', 'Counted the marks', 'Counted the 7 marks from 2 to 3 for the bottom number. There are only **6** spaces.', 'Count the spaces: 6 spaces make sixths.', [
        S('Count the spaces from 2 to 3', SIX(**hops(1 / 6, 6, 2)), '“Count the jumps, not the marks. **6** jumps. Each one is a sixth.”'), S('Count to the arrow', SIX(**hops(1 / 6, 4, 2)), '“4 jumps after 2. That is **4 sixths**.”'),
        S('Write the number', SIX(m=[(2 + 4 / 6, '2 4/6', 'r')]), '“The arrow is at **2 4/6**.”')], ('A line from 5 to 6 has 4 equal intervals. The arrow is 3 after 5.', '5 3/4', '5 3/5'), show=0, use=NLT)], short='The arrow'),
    Q('3 1/3 is left of the midpoint of 3 and 4', 'left', [
    W('right', 'Thinks 1/3 is more than 1/2', 'Thinks 1/3 is more than 1/2 because 3 is more than 2. But thirds are **smaller** parts.', '1/3 is less than 1/2, so go left.', [
        S('Compare 1/3 and 1/2', FR((1, 2, '1/2', 'y'), (1, 3, '1/3')), '“More parts means smaller parts. 1/3 is **less** than 1/2.”'), S('Find the midpoint', NL(3, 4, .5, t=[(3, '3'), (3.5, '3 1/2'), (4, '4')]), '“The midpoint between 3 and 4 is **3 1/2**.”'),
        S('Put 3 1/3 on the line', NL(3, 4, .5, t=[(3, '3'), (3.5, '3 1/2'), (4, '4')], m=[(3 + 1 / 3, '3 1/3', 'r')]), '“3 1/3 comes before 3 1/2. It is on the **left**.”')], ('Is 5 1/4 left or right of the midpoint between 5 and 6?', 'left', 'right'), show=2, use='fraction strips')], short='Left or right?')]

LINE3 = lambda say: S('Put them on a number line', BN(4500, 5500, 100, 500, m=[(4750, '4,750', 'b'), (5074, '5,074', 'r'), (5407, '5,407', 'b')]), say)
D['g3-order-numbers-to-10000'] = [Q('4,750 < 5,074 < 5,407', '4,750 < 5,074 < 5,407', [
    W('Put 5,407 before 5,074', 'Did not look at the places', 'Put 5,407 before 5,074. Both have 5 thousands, so the **hundreds** decide: 0 is less than 4.', 'Same thousands? Look at the hundreds.', [
        S('Make 5,074', PC(5, 0, 7, 4, hi=1), '“How many hundreds? **0**. The 7 is only 7 tens.”'), S('Compare the hundreds', PV4('5074', '5407', hi=1), '“The thousands are the same. **0** hundreds is less than **4** hundreds.”'),
        LINE3('“5,074 comes first. **4,750 < 5,074 < 5,407**”')], ('Order 3,605, 3,056 and 2,980 from smallest to greatest.', '2,980, 3,056, 3,605', '2,980, 3,605, 3,056'), use='a place value chart'),
    W('Started with 5,407', 'Greatest number first', 'Wrote 5,407, 5,074, 4,750. The places are right, but the order goes from **smallest**.', 'Start with the smallest number.', [
        S('Read the sign', E('small ((<)) big'), '“This sign says: is less than. The **small** number goes first.”'), S('Find the smallest', PV4('4750', '5074', '5407', hi=0), '“4 thousands is less than 5 thousands. **4,750** goes first.”'),
        LINE3('“From left to right: **4,750 < 5,074 < 5,407**”')], ('Order 4,900, 4,100 and 4,600 from smallest to greatest.', '4,100, 4,600, 4,900', '4,900, 4,600, 4,100'), show=2, use=NLT)], short='Smallest to greatest'),
    Q('Greatest of 9,099, 9,909 and 9,990: 9,990', '9,990', [
    W('9,909', 'Stopped at the hundreds', 'Saw 9 thousands and 9 hundreds and stopped. 9,990 has them too. Look at the **tens**.', 'Same hundreds? Look at the tens.', [
        S('Look at the hundreds', PV4('9099', '9909', '9990', hi=1), '“9,909 and 9,990 both have 9 hundreds. Not finished yet.”'), S('Look at the tens', PV4('9909', '9990', hi=2), '“**0** tens and **9** tens. 9 tens is more.”'),
        S('Put both on a line', BN(9900, 10000, 10, 50, m=[(9909, '9,909', 'b'), (9990, '9,990', 'r')]), '“9,990 is farther to the right. **9,990** is the greatest.”')], ('Which is the greatest: 7,077, 7,707 or 7,770?', '7,770', '7,707'), use='a place value chart')], short='The greatest number')]

FOUR = [(1, 1)] * 4
D['g3-partition-a-mixed-number'] = [Q('4 2/3 is 4 and 2/3', '4 and 2/3', [
    W('4 and 2', 'Dropped the 3', 'Wrote 2 for the fraction part. **2** is 2 wholes. The part is 2 **thirds**.', 'The part is 2 thirds, not 2 wholes.', [
        S('Show 4 2/3', PIE(4, 2, 3), '“4 full circles and a part of a circle.”'), S('Compare 2 and 2/3', FC((1, 1, '1'), (1, 1, '1'), (2, 3, '2/3', 'y')), '“2 is 2 full circles. **2/3** is not even 1 full circle.”'),
        S('Write the 2 parts', PW('4 2/3', '4', '2/3'), '“4 and 2 thirds. **4 and 2/3**”')], ('Break apart 5 3/4 into a whole number and a fraction.', '5 and 3/4', '5 and 3'), use='fraction circles'),
    W('4/3 and 2/3', 'Wrote 4 as thirds', 'Put the 3 under the 4 too. But 4/3 is only 1 whole and 1 third. The 4 is 4 **wholes**.', '4 is 4 wholes. It needs no fraction line.', [
        S('Count the wholes', FC(*FOUR), '“1, 2, 3, **4** full circles. That is the number 4.”'), S('Compare 4 and 4/3', FR((12, 3, '4'), (4, 3, '4/3', 'y')), '“4/3 is much smaller. It is only 4 **parts**.”'),
        S('Write the 2 parts', PW('4 2/3', '4', '2/3'), '“4 wholes and 2 thirds. **4 and 2/3**”')], ('Break apart 2 1/5 into a whole number and a fraction.', '2 and 1/5', '2/5 and 1/5'), use='fraction circles'),
    W('4 and 1/3', 'Used the empty part', 'Counted the part that is **not** colored: 1 third. The number is the colored part: 2 thirds.', 'Count the colored parts.', [
        S('Look at the last circle', FC((2, 3)), '“3 equal parts. How many are colored? **2**.”'), S('Name both parts', FC((2, 3, '2/3'), (1, 3, '1/3', 'y')), '“2/3 is colored. 1/3 is what is missing to make a whole.”'),
        S('Write the 2 parts', PW('4 2/3', '4', '2/3'), '“4 wholes and 2 thirds. **4 and 2/3**”')], ('Break apart 5 3/4 into a whole number and a fraction.', '5 and 3/4', '5 and 1/4'), show=0, use='fraction circles')])]

D345 = PW('3.45', '3', '0.4', '0.05')
D['g3-partition-decimals'] = [Q('3.45 = 3 + 0.4 + 0.05', '3 + 0.4 + 0.05', [
    W('3 + 4 + 5', 'Wrote only the digits', 'Used each digit as ones: **3 + 4 + 5 = 12**. The 4 is 4 tenths and the 5 is 5 hundredths.', 'Say the place, then write the value.', [
        S('Show 3.45', DG((100,), (100,), (100,), (45,)), '“3 full grids, 4 columns and 5 small squares.”'), S('Write the value under each digit', PVD(['3', '4', '5'], ['3', '0.4', '0.05']), '“3 ones, 4 **tenths**, 5 **hundredths**.”'),
        S('Write the 3 parts', D345, '“**3.45 = 3 + 0.4 + 0.05**”')], ('Break apart 2.67 into ones, tenths and hundredths.', '2 + 0.6 + 0.07', '2 + 6 + 7'), use=GRID),
    W('3 + 0.4 + 0.5', 'Wrote 5 tenths', 'Used 0.5 for the 5. But 0.5 is 5 tenths. The 5 is in the **hundredths** place: 0.05.', '5 hundredths is 0.05.', [
        S('Find the place of the 5', PVD(['3', '4', '5'], hi=2), '“The 5 is in the **hundredths**.”'), S('Compare 0.05 and 0.5', DG((5, '0.05'), (50, '0.5')), '“5 small squares are **0.05**. 5 full columns are 0.5.”'),
        S('Write the 3 parts', D345, '“**3.45 = 3 + 0.4 + 0.05**”')], ('Break apart 4.18 into ones, tenths and hundredths.', '4 + 0.1 + 0.08', '4 + 0.1 + 0.8'), use=GRID),
    W('3 + 0.45', 'Made only 2 parts', 'The sum is right, but the tenths and hundredths are still together. We need **3** parts.', 'Break 0.45 into 0.4 and 0.05.', [
        S('Look at the 0.45', DG((45, '0.45')), '“I can see 4 full columns and 5 small squares.”'), S('Break it apart', DG((40, '0.4 + 0.05', 5)), '“4 tenths is **0.4**. 5 hundredths is **0.05**.”'),
        S('Write the 3 parts', D345, '“Ones, tenths, hundredths. **3.45 = 3 + 0.4 + 0.05**”')], ('Break apart 6.29 into ones, tenths and hundredths.', '6 + 0.2 + 0.09', '6 + 0.29'), use=GRID)])]

D['g3-partition-numbers-to-1000'] = [Q('486 = 400 + 80 + 6', '400 + 80 + 6', [
    W('4 + 8 + 6', 'Wrote only the digits', 'Used each digit as ones: **4 + 8 + 6 = 18**. The 4 is 4 hundreds and the 8 is 8 tens.', 'Say the place, then write the value.', [
        S('Make 486', B(486), '“4 hundreds, 8 tens, 6 ones.”'), S('Write the value under each digit', V(['4', '8', '6'], ['400', '80', '6']), '“4 hundreds is **400**. 8 tens is **80**. 6 ones is 6.”'),
        S('Write the 3 parts', PW(486, 400, 80, 6), '“**486 = 400 + 80 + 6**”')], ('Break apart 352 into 3 parts.', '300 + 50 + 2', '3 + 5 + 2'), use=BLOCKS),
    W('400 + 8 + 6', 'Wrote 8 ones for 8 tens', 'The 400 is right. But the 8 is in the tens place, so it is **80**, not 8.', '8 tens is 80.', [
        S('Find the place of the 8', V(['4', '8', '6'], hi=1), '“The 8 is in the **tens**.”'), S('Compare 80 and 8', MM((B(80), '80'), (B(8), '8')), '“8 tens is **80**. 8 ones is 8.”'),
        S('Write the 3 parts', PW(486, 400, 80, 6), '“**486 = 400 + 80 + 6**”')], ('Break apart 674 into 3 parts.', '600 + 70 + 4', '600 + 7 + 4'), use=BLOCKS)], short='486'),
    Q('250 = 200 + 50 and 405 = 400 + 5', '50 and 5', [
    W('50 and 50', 'Wrote 50 for 405', 'Wrote 50 both times. In 250 the 5 is 5 tens. In 405 the 5 is 5 **ones**.', 'In 405 the 5 is in the ones.', [
        S('Make 405', B(405), '“4 hundreds, **0 tens**, 5 ones.”'), S('Compare the 5 in both numbers', V(['2', '5', '0'], ['4', '0', '5']), '“In 250 the 5 is in the tens. In 405 it is in the **ones**.”'),
        S('Write the 2 parts', PW(405, 400, 5), '“5 ones is 5. **405 = 400 + 5**”')], ('308 = 300 + ?', '8', '80'), use=BLOCKS)], short='250 and 405')]

P8294 = PW('8,294', '8,000', '200', '90', '4'); V8294 = [['8', '2', '9', '4'], ['8,000', '200', '90', '4']]
D['g3-partition-numbers-to-10000'] = [Q('8,294 = 8,000 + 200 + 90 + 4', '8,000 + 200 + 90 + 4', [
    W('8 + 2 + 9 + 4', 'Wrote only the digits', 'Used each digit as ones: **8 + 2 + 9 + 4 = 23**. Each digit has a value: 8 is 8 thousands.', 'Say the place, then write the value.', [
        S('Make 8,294', PC(8, 2, 9, 4), '“8 thousands, 2 hundreds, 9 tens, 4 ones.”'), S('Write the value under each digit', PV4(*V8294), '“8 thousands is **8,000**. 2 hundreds is **200**. 9 tens is **90**.”'),
        S('Write the 4 parts', P8294, '“**8,294 = 8,000 + 200 + 90 + 4**”')], ('Write 5,376 in expanded form.', '5,000 + 300 + 70 + 6', '5 + 3 + 7 + 6'), use=CTRS),
    W('800 + 200 + 90 + 4', 'Wrote 800 for the 8', 'Wrote the 8 as 8 hundreds. It is in the thousands place, so it is **8,000**.', '8 thousands is 8,000: 3 zeros.', [
        S('Find the place of the 8', PV4('8294', hi=0), '“The 8 is in the **thousands**.”'), S('Compare 8,000 and 800', LB(('8,000', 8000, 'b'), ('800', 800, 'y')), '“800 is 8 hundreds. **8,000** is 10 times bigger.”'),
        S('Write the 4 parts', P8294, '“**8,294 = 8,000 + 200 + 90 + 4**”')], ('Write 6,512 in expanded form.', '6,000 + 500 + 10 + 2', '600 + 500 + 10 + 2'), use=CTRS),
    W('Wrote 9 for the 9 tens', 'Wrote 9 ones for 9 tens', 'Wrote 8,000 + 200 + 9 + 4. The 9 is in the tens place, so it is **90**.', '9 tens is 90.', [
        S('Find the place of the 9', PC(8, 2, 9, 4, hi=2), '“The 9 is in the **tens**. 10, 20, 30 ... 90.”'), S('Compare 90 and 9', MM((B(90), '90'), (B(9), '9')), '“9 tens is **90**. 9 ones is 9.”'),
        S('Write the 4 parts', P8294, '“**8,294 = 8,000 + 200 + 90 + 4**”')], ('Write 3,785 in expanded form.', '3,000 + 700 + 80 + 5', '3,000 + 700 + 8 + 5'), use=CTRS)])]


# ================================================================ coordinates
D['g3-plot-coordinates'] = [Q('P (5, 2) is 5 across and 2 up', 'P at 5 across, 2 up', [
    W('Put P at (2, 5)', 'Swapped the numbers', 'Went 2 across and 5 up. The first number is **across**, the second number is up.', 'Across first, then up.', [
        S('Go across 5', CO(6, ar=[(0, 0, 5, 0)]), '“Start at 0. The first number is 5. Walk **5 across**.”'), S('Go up 2', CO(6, ar=[(0, 0, 5, 0), (5, 0, 5, 2)]), '“The second number is 2. Climb **2 up**.”'),
        S('Draw P', CO(6, pt=[(5, 2, 'P', 'r')]), '“P is at **5 across, 2 up**.”')], ('Plot (4, 1). Where is it?', '4 across, 1 up', '1 across, 4 up'), use='a grid')], short='Plot P (5, 2)'),
    Q('Q (0, 3) is on the y-axis at 3', 'On the y-axis at 3', [
    W('Put Q at (3, 0)', 'Went across 3', 'Went 3 across and 0 up. In (0, 3) the first number is **0**: do not go across.', '0 across: stay on the y-axis.', [
        S('Go across 0', CO(6, pt=[(0, 0, 'start', 'y')]), '“The first number is 0. Stay at the start. Do **not** go across.”'), S('Go up 3', CO(6, ar=[(0, 0, 0, 3)]), '“The second number is 3. Go **3 up**.”'),
        S('Draw Q', CO(6, pt=[(0, 3, 'Q', 'r')]), '“Q is **on the y-axis at 3**.”')], ('Plot (0, 5). Where is it?', 'On the y-axis at 5', 'On the x-axis at 5'), use='a grid'),
    W('Put Q at (1, 3)', 'Moved 1 across for the 0', 'Thinks every point needs a step across. **0 across** means no step.', '0 across means no step.', [
        S('Read the 2 numbers', TB(['across', '0'], ['up', '3'], z=30, hi=[(0, None)]), '“0 across. How many steps? **None**.”'), S('Compare the 2 points', CO(6, pt=[(0, 3, '0 across', 'g'), (1, 1, '1 across', 'y')]), '“A point with 0 across is **on** the y-axis.”'),
        S('Go up 3 and draw Q', CO(6, ar=[(0, 0, 0, 2.7)], pt=[(0, 3, 'Q', 'r')]), '“3 up. Q is **on the y-axis at 3**.”')], ('Plot (0, 4). Where is it?', '0 across, 4 up', '1 across, 4 up'), show=2, use='a grid')], short='Plot Q (0, 3)')]

T_A = (2, 5, 'A', 'b')
D['g3-translate-on-a-grid'] = [Q('(2, 5) moves 4 right, 2 down to (6, 3)', '(6, 3)', [
    W('(6, 7)', 'Moved up', 'The 4 right is correct. Then went 2 **up**: 5 + 2 = 7. The question says 2 down.', 'Down: the second number gets smaller.', [
        S('Move 4 right', CO(7, 6, ar=[(2, 5, 6, 5)], pt=[T_A]), '“4 squares right. The first number changes from 2 to **6**.”'), S('Move 2 down', CO(7, 6, ar=[(2, 5, 6, 5), (6, 5, 6, 3)], pt=[T_A]), '“Down is toward the x-axis. 5, 4, **3**.”'),
        S('Read the new point', CO(7, 6, pt=[T_A, (6, 3, '(6, 3)', 'r')]), '“6 across, 3 up. The new point is **(6, 3)**.”')], ('Move (3, 6) 2 squares right and 4 squares down.', '(5, 2)', '(5, 10)'), use='a grid and a counter'),
    W('(5, 4)', 'Counted the start', 'Counted the start point as 1, so moved only 3 right and 1 down.', 'The first jump is 1. The start is not 1.', [
        S('Jump 4 right', CO(7, 6, ar=[(i, 5, i + 1, 5) for i in range(2, 6)], pt=[T_A]), '“Do not count A. Count the **jumps**: 1, 2, 3, 4.”'), S('Jump 2 down', CO(7, 6, ar=[(6, 5, 6, 4), (6, 4, 6, 3)], pt=[T_A, (6, 5, '', 'y')]), '“From here jump down: 1, **2**.”'),
        S('Read the new point', CO(7, 6, pt=[T_A, (6, 3, '(6, 3)', 'r')]), '“The new point is **(6, 3)**.”')], ('Move (1, 6) 3 squares right and 2 squares down.', '(4, 4)', '(3, 5)'), show=0, use='a grid and a counter')], short='Translate (2, 5)'),
    Q('From A (1, 1) to B (4, 3): 3 right, 2 up', '3 right, 2 up', [
    W('4 right, 3 up', 'Wrote where B is', 'Copied the numbers of B, (4, 3). They say where B **is**, not how far A moves.', 'Start at A. Count the jumps to B.', [
        S('Put A and B on the grid', CO(7, 6, pt=[(1, 1, 'A', 'b'), (4, 3, 'B', 'r')]), '“We start at A, not at 0. Put a finger on **A**.”'), S('Count right', CO(7, 6, ar=[(i, 1, i + 1, 1) for i in range(1, 4)], pt=[(1, 1, 'A', 'b'), (4, 3, 'B', 'r')]), '“1, 2, **3** squares right. Now I am under B.”'),
        S('Count up', CO(7, 6, ar=[(1, 1, 4, 1), (4, 1, 4, 2), (4, 2, 4, 2.8)], pt=[(1, 1, 'A', 'b'), (4, 3, 'B', 'r')]), '“1, **2** squares up. The translation is **3 right, 2 up**.”')], ('A is at (2, 1). B is at (6, 4). How does A move to B?', '4 right, 3 up', '6 right, 4 up'), show=2, use='a grid and a counter')], short='From A to B')]


# ================================================================ represent numbers, Roman numerals, rounding
D['g3-represent-numbers-to-1000'] = [Q('3 hundreds, 0 tens, 6 ones = 306', '306', [
    W('36', 'Left out the 0', 'Wrote the 3 and the 6 side by side. **36** is 3 tens and 6 ones.', 'Write 0 in the tens place.', [
        S('Make the number', B(306), '“3 hundreds, no tens, 6 ones.”'), S('Compare 36 and 306', MM((B(36), '36'), (B(306), '306')), '“36 is much smaller. We need **3 hundreds**.”'),
        S('Write 0 in the tens', V(['3', '0', '6'], hi=1), '“No tens, so I write **0**. The number is **306**.”')], ('5 hundreds, 0 tens, 2 ones. Write the number.', '502', '52'), show=2, use=BLOCKS)], short='Write the number'),
    Q('634 needs 3 hundreds, 2 tens, 1 one more', '3 hundreds, 2 tens, 1 one', [
    W('6, 3, 4', 'Wrote the whole number', 'Wrote all the counters for 634. Rami already **has** 3 hundreds, 1 ten and 3 ones.', 'Take away what Rami already has.', [
        S('Make 634', B(634), '“This is what Rami **wants**.”'), S('Cross out what he has', B(634, x={'h': 3, 't': 1, 'o': 3}), '“He has 3 hundreds, 1 ten and 3 ones. What is **left**?”'),
        S('Subtract in each place', V(['6', '3', '4'], ['− 3', '− 1', '− 3'], ['3', '2', '1']), '“Missing: **3 hundreds, 2 tens, 1 one**.”')], ('Make 542. You have 2 hundreds, 1 ten, 1 one. What is missing?', '3, 3, 1', '5, 4, 2'), use=BLOCKS),
    W('9, 4, 7', 'Added', 'Added what he wants and what he has: **634 + 313 = 947**.', '634 is the whole. Find the missing part.', [
        S('Show the whole', R(634, 313, '?', 'w'), '“634 is **all of it**. 313 is the part he has.”'), S('Cross out what he has', B(634, x={'h': 3, 't': 1, 'o': 3}), '“Take away 3 hundreds, 1 ten, 3 ones.”'),
        S('Subtract in each place', V(['6', '3', '4'], ['− 3', '− 1', '− 3'], ['3', '2', '1']), '“Missing: **3 hundreds, 2 tens, 1 one**.”')], ('Make 456. You have 1 hundred, 2 tens, 3 ones. What is missing?', '3, 3, 3', '5, 7, 9'), use=BLOCKS)], short='The missing counters')]

D['g3-represent-numbers-to-10000'] = [Q('3 thousands, 0 hundreds, 4 tens, 2 ones = 3,042', '3,042', [
    W('342', 'Left out the 0', 'Left out the 0 hundreds. **342** is 3 hundreds, 4 tens and 2 ones.', 'Write 0 in the hundreds place.', [
        S('Make the number', PC(3, 0, 4, 2, hi=1), '“3 thousands. How many hundreds? **None**.”'), S('Compare 342 and 3,042', PV4(['', '3', '4', '2'], '3042', hi=1), '“Without the 0, the 3 moves to the hundreds.”'),
        S('Write 0 in the hundreds', E('3,((0))42'), '“3 thousands, 0 hundreds, 4 tens, 2 ones. **3,042**”')], ('5 thousands, 0 hundreds, 1 ten, 7 ones. Write the number.', '5,017', '517'), use=CTRS),
    W('3,420', 'Put the 0 at the end', 'Knew that a 0 is needed, but wrote it in the ones. **3,420** has 4 hundreds.', 'The 0 goes in the hundreds place.', [
        S('Make the number', PC(3, 0, 4, 2, hi=1), '“Which place is empty? The **hundreds**.”'), S('Compare 3,420 and 3,042', PV4('3420', '3042', hi=1), '“3,420 has 4 hundreds. We need **0** hundreds.”'),
        S('Write each digit in its place', E('3,((0))42'), '“0 hundreds, 4 tens, 2 ones. **3,042**”')], ('5 thousands, 0 hundreds, 1 ten, 7 ones. Write the number.', '5,017', '5,170'), use=CTRS)], short='Write the number'),
    Q('The 6 in 4,672 is worth 600', '600', [
    W('6', 'Wrote the digit', 'Wrote the digit, not its value. The 6 is in the **hundreds** place.', 'Say the place: 6 hundreds is 600.', [
        S('Make 4,672', PC(4, 6, 7, 2, hi=1), '“Point to the 6. It is in the **hundreds**.”'), S('Compare 6 hundreds and 6 ones', MM((B(600), '600'), (B(6), '6')), '“6 hundreds is **600**. 6 ones is 6.”'),
        S('Write the value', PV4(['4', '6', '7', '2'], ['4,000', '600', '70', '2'], hi=1), '“The 6 is worth **600**.”')], ('What is the value of the 8 in 3,851?', '800', '8'), use=CTRS),
    W('672', 'Used all the digits after it', 'Read from the 6 to the end: 672. The question asks about the **6 only**.', 'Look at 1 digit only.', [
        S('Cover the other digits', E('4,((6))72'), '“Cover the 4, the 7 and the 2. Only the **6** is left.”'), S('Find the 6 hundreds', PC(4, 6, 7, 2, hi=1), '“Count the hundreds: 100, 200 ... **600**.”'),
        S('Break apart the number', PW('4,672', '4,000', '600', '70', '2', hi=1), '“70 and 2 are other parts. The 6 is worth **600**.”')], ('What is the value of the 8 in 3,851?', '800', '851'), show=2, use=CTRS)], short='The value of the 6')]

P64 = S('Join the 2 parts', PW('  LXIV  ', 'LX', 'IV'), '“60 is LX. 4 is IV. **64 = LXIV**”')
D['g3-roman-numerals'] = [Q('64 = LXIV and 99 = XCIX', 'LXIV and XCIX', [
    W('IC', 'Took I from C', 'Used C − I: 100 − 1 = 99. But I goes only before V and X. Write the **90**, then the 9.', 'Write 90, then 9.', [
        S('Break apart 99', PW(99, 90, 9), '“99 is **90** and 9.”'), S('Write each part', TB(['90', 'XC'], ['9', 'IX'], z=30), '“90 is 10 before 100: **XC**. 9 is 1 before 10: **IX**.”'),
        S('Join the 2 parts', PW('  XCIX  ', 'XC', 'IX'), '“XC, then IX. **99 = XCIX**”')], ('Write 49 in Roman numerals.', 'XLIX', 'IL'), use='letter cards I, V, X, L, C'),
    W('LXVI', 'Put I after V', 'Wrote VI for the 4. **VI** is 5 + 1 = 6, so LXVI is 66.', 'I before V is 4. I after V is 6.', [
        S('Break apart 64', PW(64, 60, 4), '“64 is 60 and **4**.”'), S('Compare IV and VI', TB(['IV', '5 − 1', '4'], ['VI', '5 + 1', '6'], z=30, hi=[(0, None)]), '“I **before** V: take 1 away. I after V: add 1.”'), P64], ('Write 54 in Roman numerals.', 'LIV', 'LVI'), use='letter cards I, V, X, L, C'),
    W('LXIIII', 'Wrote 4 letters I', 'Wrote 4 as IIII. We never write the same letter 4 times. 4 is **IV**.', '4 is IV, not IIII.', [
        S('Count from 1 to 5', TB(['1', '2', '3', '4', '5'], ['I', 'II', 'III', 'IV', 'V'], hi=[(None, 3)]), '“After III comes **IV**: 1 before 5.”'), S('Break apart 64', PW(64, 60, 4), '“60 and 4. Write each part.”'), P64], ('Write 24 in Roman numerals.', 'XXIV', 'XXIIII'), show=0, use='letter cards I, V, X, L, C')], short='Write 64 and 99'),
    Q('XCVII = 97', '97', [
    W('117', 'Added all the letters', 'Added every letter: X, C and VII is **10 + 100 + 7 = 117**. But X is before C, so take it away.', 'X before C: 100 − 10 = 90.', [
        S('Look at X and C', TB(['XC', '100 − 10', '90'], ['CX', '100 + 10', '110'], z=30, hi=[(0, None)]), '“The small letter is **before** the big letter. Take it away.”'), S('Break apart XCVII', PW('  XCVII  ', 'XC', 'VII'), '“XC is one part. VII is the other part.”'),
        S('Add the 2 parts', PW(97, 90, 7), '“90 + 7 = 97. **XCVII = 97**”')], ('What number is XCIII?', '93', '113'), show=0, use='letter cards I, V, X, L, C')], short='Read XCVII')]

D['g3-round-to-the-nearest-1000'] = [Q('5,300 rounds to 5,000', '5,000', [
    W('6,000', 'Always rounded up', 'Went up to the next thousand. But 5,300 is only 300 away from **5,000**.', 'Which thousand is closer?', [
        S('Put 5,300 on a line', BN(5000, 6000, 100, 500, m=[(5300, '5,300', 'r')]), '“Is 5,300 before or after halfway, 5,500? **Before**.”'), S('Measure both gaps', gaps(5000, 5300, 6000, 5000), '“300 back to 5,000. 700 up to 6,000. 300 is **closer**.”'),
        S('Write the closer thousand', TB(['5,300 to 5,000', '300'], ['5,300 to 6,000', '700'], hi=[(0, None)]), '“5,300 rounds to **5,000**.”')], ('Round 7,200 to the nearest 1,000.', '7,000', '8,000'), use=NLT)], short='Round 5,300'),
    Q('2,904 rounds to 2,900, 2,900 and 3,000', '2,900; 2,900; 3,000', [
    W('Wrote 2,000 for 1,000', 'Always rounded down', 'Kept the 2 thousands of 2,904. But 2,904 is only 96 away from **3,000**.', '2,904 is close to 3,000. Round it up.', [
        S('Put 2,904 on a line', BN(2000, 3000, 100, 500, m=[(2904, '2,904', 'r')]), '“Is 2,904 before or after halfway, 2,500? **After**.”'), S('Measure both gaps', gaps(2000, 2904, 3000, 3000), '“904 back to 2,000. Only **96** to 3,000.”'),
        S('Write the closer thousand', TB(['2,904 to 2,000', '904'], ['2,904 to 3,000', '96'], hi=[(1, None)]), '“To the nearest 1,000, 2,904 rounds to **3,000**.”')], ('Round 4,870 to the nearest 1,000.', '5,000', '4,000'), use=NLT),
    W('Wrote 3,000 for 100', 'Rounded to the wrong place', 'Rounded to the nearest 1,000 again. For the nearest **100**, look between 2,900 and 3,000.', 'Nearest 100: is it nearer 2,900 or 3,000?', [
        S('Find the 2 hundreds', BN(2900, 3000, 10, 50, m=[(2904, '2,904', 'r')]), '“Nearest 100. 2,904 is between **2,900** and 3,000.”'), S('Measure both gaps', gaps(2900, 2904, 3000, 2900), '“Only **4** back to 2,900. It rounds to 2,900.”'),
        S('Write all 3 answers', TB(['nearest', '2,904'], ['10', '2,900'], ['100', '2,900'], ['1,000', '3,000'], h=1, hi=[(2, None)]), '“Two answers can be the same: **2,900; 2,900; 3,000**.”')], ('Round 5,803 to the nearest 100.', '5,800', '6,000'), use=NLT)], short='Round 2,904')]

TEN = lambda a, m, w, h: NL(a, a + 1, .1, t=[(a, str(a)), (a + .5, f'{a}.5'), (a + 1, str(a + 1))], m=[(m, w, 'r')])
D['g3-round-to-the-nearest-whole-number'] = [Q('4.2 rounds to 4, and 13.7 rounds to 14', '4 and 14', [
    W('4 and 13', 'Dropped the tenths', 'Crossed out the .7 and kept 13. But 13.7 is closer to **14**.', '13.7 is past 13.5. Round it up.', [
        S('Put 13.7 on a line', TEN(13, 13.7, '13.7', 0), '“13.7 is between 13 and 14. It is past halfway, **13.5**.”'), S('Measure both gaps', L(14, (13.7, 13, '0.7'), (13.7, 14, '0.3')), '“0.7 back to 13. Only **0.3** to 14.”'),
        S('Write the closer number', TB(['13.7 to 13', '0.7'], ['13.7 to 14', '0.3'], hi=[(1, None)]), '“14 is closer. 13.7 rounds to **14**. (4.2 still rounds to 4.)”')], ('Round 8.6 to the nearest whole number.', '9', '8'), use=NLT),
    W('5 and 14', 'Always rounded up', 'Went up both times. That works for 13.7, but 4.2 is closer to **4**.', '4.2 is before 4.5. It stays at 4.', [
        S('Put 4.2 on a line', TEN(4, 4.2, '4.2', 0), '“4.2 is between 4 and 5. It is **before** halfway, 4.5.”'), S('Measure both gaps', L(4, (4.2, 4, '0.2'), (4.2, 5, '0.8')), '“Only **0.2** back to 4. 0.8 up to 5.”'),
        S('Write the closer number', TB(['4.2 to 4', '0.2'], ['4.2 to 5', '0.8'], hi=[(0, None)]), '“4 is closer. 4.2 rounds to **4**. (13.7 rounds to 14.)”')], ('Round 7.3 to the nearest whole number.', '7', '8'), use=NLT)], short='Round 4.2 and 13.7'),
    Q('3.5 rounds up to 4', '4; up', [
    W('3', 'Rounded halfway down', 'Saw that 3.5 is as close to 3 as to 4 and chose 3. The rule is: halfway rounds **up**.', 'Halfway? Round up.', [
        S('Put 3.5 on a line', TEN(3, 3.5, '3.5', 0), '“3.5 is exactly **halfway** between 3 and 4.”'), S('Measure both gaps', L(4, (3.5, 3, '0.5'), (3.5, 4, '0.5')), '“0.5 and 0.5. The same. So we need a **rule**.”'),
        S('Use the rule', E('halfway: go **up**', '3.5 to **4**'), '“It is halfway, so it rounds up. 3.5 rounds to **4**.”')], ('Round 6.5 to the nearest whole number.', '7', '6'), use=NLT)], short='Round 3.5')]


# ================================================================ money
RD = lambda *r, **o: TB(['riyals', 'dirhams'], *r, h=1, z=28, **o)
ONE = lambda n: ['1r'] * n
D['g3-pounds-tens-ones-and-pence-us-dollars-cents'] = [Q('3 notes of QR 1, 2 coins of 10 dh: QR 3 and 20 dh', 'QR 3 and 20 dh', [
    W('QR 3 and 2 dh', 'Counted the coins', 'Counted **2 coins** and wrote 2 dh. But each coin is worth 10 dirhams.', 'Count the value: 10, 20.', [
        S('Show the money', MO(*ONE(3), '10d', '10d'), '“3 notes and 2 coins. Read the number **on** the coin.”'), S('Count the coins in tens', MO('10d', '10d'), '“10, **20**. 2 coins are 20 dirhams.”'),
        S('Write the amount', RD(['3', '20']), '“3 riyals and 20 dirhams. **QR 3 and 20 dh**”')], ('2 notes of QR 1 and 3 coins of 10 dh. Write the amount.', 'QR 2 and 30 dh', 'QR 2 and 3 dh'), use='play money'),
    W('QR 3 and 10 dh', 'Counted only 1 coin', 'Read the 10 on the coin and stopped. There are **2** coins of 10 dirhams.', '2 coins of 10 dh: 10, 20.', [
        S('Show the money', MO(*ONE(3), '10d', '10d'), '“How many coins? **2**. Touch each one.”'), S('Jump 10 for each coin', L(20, (0, 10, '+ 10'), (10, 20, '+ 10')), '“2 coins, 2 jumps. 10, **20**.”'),
        S('Write the amount', RD(['3', '20']), '“3 riyals and 20 dirhams. **QR 3 and 20 dh**”')], ('2 notes of QR 1 and 3 coins of 10 dh. Write the amount.', 'QR 2 and 30 dh', 'QR 2 and 10 dh'), use='play money')], short='Notes and 10 dh coins'),
    Q('4 notes of QR 1, one 5 dh coin: QR 4 and 5 dh', 'QR 4 and 5 dh', [
    W('QR 9', 'Added riyals and dirhams', 'Added the 4 and the 5: **4 + 5 = 9**. But the 5 is 5 dirhams, not 5 riyals.', 'Riyals and dirhams stay apart.', [
        S('Show the money', MO(*ONE(4), '5d'), '“4 notes of 1 riyal. 1 coin of 5 **dirhams**.”'), S('Compare 5 riyals and 5 dirhams', MO('5r', '5d'), '“100 dirhams make 1 riyal. 5 dirhams is **much less** than 5 riyals.”'),
        S('Write each in its place', RD(['4', '5']), '“4 riyals and 5 dirhams. **QR 4 and 5 dh**”')], ('2 notes of QR 1 and one 5 dh coin. Write the amount.', 'QR 2 and 5 dh', 'QR 7'), show=2, use='play money')], short='Notes and a 5 dh coin')]

EXR = S('Exchange 1 riyal', RD(['6', '35'], ['5', '135'], hi=[(2, None)]), '“1 riyal is 100 dirhams. Now I have **5** riyals and **135** dirhams.”')
D['g3-solve-problems-with-money-us-dollars-cents'] = [Q('QR 6 and 35 dh − QR 2 and 80 dh = QR 3 and 55 dh', 'QR 3 and 55 dh', [
    W('QR 4 and 45 dh', 'No exchange', 'Took the small number from the big number: **80 − 35 = 45** and 6 − 2 = 4.', '35 dh is not enough. Exchange 1 riyal.', [
        S('Show QR 6 and 35 dh', MO('5r', '1r', '25d', '10d'), '“I have 35 dirhams. Can I take away 80?” (No)'), EXR,
        S('Take away QR 2 and 80 dh', RD(['5', '135'], ['− 2', '− 80'], ['3', '55'], hi=[(3, None)]), '“135 − 80 = 55 and 5 − 2 = 3. **QR 3 and 55 dh**”')], ('QR 5 and 20 dh − QR 1 and 60 dh', 'QR 3 and 60 dh', 'QR 4 and 40 dh'), use='play money')], short='Find the difference'),
    Q('2 drinks and a sandwich cost QR 8 and 75 dh', 'QR 8 and 75 dh', [
    W('QR 6 and 25 dh', 'Counted 1 drink', 'Added 1 drink and the sandwich. **Each** means QR 2 and 50 dh for every drink, and there are 2.', 'Each: pay for the drink 2 times.', [
        S('Draw what Reem buys', BM([(2.5, 'drink', 'b'), (2.5, 'drink', 'b'), (3.75, 'sandwich', 'y')], top='?'), '“How many drinks? **2**. How many sandwiches? 1.”'), S('Pay for 2 drinks', MO('1r', '1r', '50d', '1r', '1r', '50d'), '“QR 2 and 50 dh, 2 times. 50 dh and 50 dh is 1 riyal. **QR 5**”'),
        S('Add the sandwich', TB(['2 drinks', 'QR 5'], ['sandwich', 'QR 3 and 75 dh'], ['total', 'QR 8 and 75 dh'], hi=[(2, None)]), '“She spends **QR 8 and 75 dh**.”')], ('2 pens, QR 1 and 50 dh each. 1 book, QR 4 and 25 dh. Total?', 'QR 7 and 25 dh', 'QR 5 and 75 dh'), use='play money'),
    W('QR 7 and 175 dh', 'Did not exchange', 'Added the riyals, 7, and the dirhams, 175, and stopped. **100 dirhams** make 1 more riyal.', '175 dh is 1 riyal and 75 dh.', [
        S('Add riyals and dirhams', RD(['2', '50'], ['2', '50'], ['3', '75'], ['7', '175'], hi=[(4, None)]), '“7 riyals and 175 dirhams. Is that more than 100 dirhams?” (Yes)'), S('Exchange 100 dirhams', BM([(100, '100 dh', 'y'), (75, '75 dh', 'b')], top='175 dh'), '“100 dirhams is **1 riyal**. 75 dirhams are left.”'),
        S('Show the total', MO('5r', *ONE(3), '50d', '25d'), '“7 + 1 = 8 riyals. **QR 8 and 75 dh**”')], ('QR 2 and 60 dh + QR 3 and 70 dh', 'QR 6 and 30 dh', 'QR 5 and 130 dh'), use='play money')], short='How much in all?')]


# ================================================================ subtract fractions and 4-digit numbers
D['g3-subtract-from-mixed-numbers'] = [Q('4 5/6 − 3 = 1 5/6 and 4 5/6 − 3/6 = 4 2/6', '1 5/6 and 4 2/6', [
    W('Wrote 4 2/6 twice', 'Mixed up 3 and 3/6', 'Took away 3 sixths both times. In the first one, **3** is 3 wholes.', '3 is 3 wholes. 3/6 is 3 small parts.', [
        S('Compare 3 and 3/6', MM((FC((1, 1), (1, 1), (1, 1)), '3'), (FC((3, 6, '', 'y')), '3/6'), v=1), '“**3** is 3 full circles. **3/6** is 3 small parts.”'), S('Take away 3', PIE(4, 5, 6, xw=3), '“Cross out 3 full circles. **4 5/6 − 3 = 1 5/6**”'),
        S('Take away 3/6', PIE(4, 5, 6, xn=3), '“Cross out 3 small parts. **4 5/6 − 3/6 = 4 2/6**”')], ('5 3/4 − 2 =', '3 3/4', '5 1/4'), use='fraction circles'),
    W('1 2/6', 'Took 3 from both parts', 'Took 3 from the 4 **and** 3 from the 5: 4 − 3 = 1 and 5 − 3 = 2. Each problem changes 1 part only.', 'Take from the wholes or from the parts, not both.', [
        S('Show 4 5/6', PIE(4, 5, 6), '“4 full circles and 5 sixths. Look at the first problem: − 3.”'), S('Take away 3 wholes', PIE(4, 5, 6, xw=3), '“Only the wholes change. The 5/6 stays. **1 5/6**”'),
        S('Take away 3 sixths', PIE(4, 5, 6, xn=3), '“Now only the parts change. The 4 stays. **4 2/6**”')], ('5 3/4 − 2 =', '3 3/4', '3 1/4'), use='fraction circles'),
    W('4 2/0', 'Subtracted the bottoms', 'Did 5 − 3 = 2 and also 6 − 6 = 0. The 6 is the **name** of the parts. It stays.', 'The parts stay sixths.', [
        S('Show 5 sixths', FC((5, 6, '5/6', 'y')), '“5 parts. Each part is a **sixth**.”'), S('Take away 3 sixths', PIE(0, 5, 6, xn=3), '“2 parts are left. They are still **sixths**: 2/6.”'),
        S('Look at the whole number', PIE(4, 5, 6, xn=3), '“The 4 stays. **4 5/6 − 3/6 = 4 2/6**”')], ('3 4/5 − 2/5 =', '3 2/5', '3 2/0'), use='fraction circles')])]

TWO = lambda x=0: FR((16, 8, '', 'b', x))
D['g3-subtract-from-whole-amounts'] = [Q('2 − 5/8 = 1 3/8', '1 3/8', [
    W('1 5/8', 'Wrote the part taken', 'Wrote the 5/8 that we took away. The answer is the part that is **left**.', 'Count what is left: 3 eighths.', [
        S('Cut 2 wholes into eighths', TWO(), '“2 bars. Each bar is **8 eighths**.”'), S('Cross out 5 eighths', TWO(5), '“These 5 are gone. How many are left in this bar? **3**.”'),
        S('Count what is left', FR((11, 8)), '“1 full bar and 3 eighths. **2 − 5/8 = 1 3/8**”')], ('3 − 1/4 =', '2 3/4', '2 1/4'), use='fraction strips'),
    W('3/8' + Z, 'Forgot the other whole', 'Took 5/8 from 1 whole and got 3/8. But we started with **2** wholes.', '1 whole is still there.', [
        S('Show 2 wholes', FC((1, 1), (1, 1)), '“We start with **2**, not with 1.”'), S('Take away 5 eighths', TWO(5), '“We cut only 1 bar. The other bar is **still full**.”'),
        S('Put the parts together', PW('1 3/8', '1', '3/8'), '“1 whole and 3 eighths. **2 − 5/8 = 1 3/8**”')], ('2 − 1/3 =', '1 2/3', '2/3'), use='fraction strips'),
    W('2 3/8', 'Kept both wholes', 'Found the 3 eighths that are left, but still wrote 2. One whole was **cut**, so only 1 is full.', '1 whole is cut. Only 1 is left full.', [
        S('Exchange 1 whole', PW('2', '1', '8/8'), '“2 is 1 whole and **8 eighths**.”'), S('Take away 5 eighths', TWO(5), '“5 are gone. Count the full bars: only **1**.”'),
        S('Count what is left', FR((11, 8)), '“1 full bar and 3 eighths. **2 − 5/8 = 1 3/8**”')], ('3 − 2/5 =', '2 3/5', '3 3/5'), use='fraction strips')])]

D['g3-subtract-two-4-digit-numbers-no-exchange'] = [Q('5,624 − 2,301 = 3,323', '3,323', [
    W('3,303', 'Thinks 2 − 0 is 0', 'Wrote 0 in the tens. But 2 − 0 means take **nothing** away: 2 stay.', '2 − 0 = 2. Nothing is taken away.', [
        S('Look at the tens', C(5624, 2301, M, hi=2), '“2 tens. Take away **0** tens.”'), S('Show 2 tens', B(20), '“I take nothing away. How many tens are there? Still **2**.”'),
        S('Write the answer', C(5624, 2301, M, hi=2, ans='3323'), '“2 − 0 = 2. **5,624 − 2,301 = 3,323**”')], ('4,876 − 1,502 =', '3,374', '3,304'), show=2, use=BLOCKS),
    W('7,925', 'Added', 'Added: **5,624 + 2,301 = 7,925**.', 'Circle the sign. Take away.', [
        S('Circle the sign', E('5,624 ((−)) 2,301'), '“Take away. The answer is **smaller** than 5,624.”'), S('Show the whole', R('5,624', '2,301', '?', 'w', v=[2301, 3323]), '“5,624 is all of it. I take away 2,301.”'),
        S('Subtract each column', C(5624, 2301, M, ans='3323'), '“Start with the ones. **5,624 − 2,301 = 3,323**”')], ('3,658 − 1,325 =', '2,333', '4,983'), show=2)], short='5,624 − 2,301'),
    Q('7,405 − 404 = 7,001', '7,001', [
    W('3,365', 'Lined up on the left', 'Put the first 4 of 404 under the 7. That takes away 4,040: **7,405 − 4,040 = 3,365**.', 'Line up the ones: 4 under 5.', [
        S('Make 404', PC(0, 4, 0, 4, hi=0), '“404 has **no thousands**. 4 hundreds, 0 tens, 4 ones.”'), S('Line up the ones first', C(7405, ' 404', M, hi=3), '“4 ones go under the **5 ones**. The thousands stay empty.”'),
        S('Subtract each column', C(7405, ' 404', M, ans='7001'), '“1, 0, 0, 7. **7,405 − 404 = 7,001**”')], ('8,507 − 503 =', '8,004', '3,477'), use='squared paper')], short='7,405 − 404')]


# ================================================================ numerators
def cells(n, d): return BM([(1, str(i + 1), 'b' if i < n else 'w') for i in range(d)])
D['g3-understand-the-numerators-of-non-unit-fractions'] = [Q('7 equal parts, 5 shaded: 5/7', '5/7', [
    W('7/5' + Z, 'Wrote it upside down', 'Put all the parts on top. The **shaded** parts go on top. All the parts go under the line.', 'Shaded parts on top, all parts under.', [
        S('Count all the parts', cells(0, 7), '“**7** equal parts. 7 goes **under** the line.”'), S('Count the shaded parts', cells(5, 7), '“1, 2, 3, 4, **5** are blue. 5 goes on **top**.”'),
        S('Write the fraction', FR((5, 7, '5/7')), '“5 of 7 equal parts. The fraction is **5/7**.”')], ('Draw a bar with 8 equal parts. Shade 3. What fraction is shaded?', '3/8', '8/3'), use='fraction strips'),
    W('5/2' + Z, 'Shaded over white', 'Wrote 5 shaded and 2 white. The bottom number is **all** the parts, shaded and white.', 'The bottom number is all the parts: 7.', [
        S('Touch every part', cells(5, 7), '“Count the blue **and** the white parts. 1, 2, 3 ... **7**.”'), S('Put the parts together', R(7, '5', '2', 'w', v=[5, 2]), '“5 blue and 2 white make 7. The whole has **7** parts.”'),
        S('Write the fraction', FR((5, 7, '5/7')), '“5 shaded parts of 7. The fraction is **5/7**.”')], ('Draw a bar with 5 equal parts. Shade 3. What fraction is shaded?', '3/5', '3/2'), show=0, use='fraction strips')], short='The shaded fraction'),
    Q('5/6 is 5 groups of 1/6', '5', [
    W('6', 'Used the bottom number', 'Wrote the 6 from 5/6. The 6 tells the **size** of the parts. The 5 tells how many.', 'Count the shaded sixths: 5.', [
        S('Show 1 sixth', FR((1, 6, '1/6')), '“The whole has 6 equal parts. 1 part is **1/6**.”'), S('Count the sixths in 5/6', BM([(1, '1/6', 'b')] * 5 + [(1, '', 'w')]), '“How many blue parts? 1, 2, 3, 4, **5**.”'),
        S('Jump in sixths', NL(0, 1, 1 / 6, t=[(0, '0'), (5 / 6, '5/6'), (1, '1')], **hops(1 / 6, 5)), '“5 jumps of 1/6. 5/6 is **5** groups of 1/6.”')], ('3/4 is ? groups of 1/4', '3', '4'), use='fraction strips')], short='Groups of 1/6')]
