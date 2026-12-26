#!/usr/bin/env python3
"""Writes lessons/exit-corrections/<grade>.json: the "Exit ticket corrections" page of each exit ticket (lessons/player/exitcorrections.js).

Run:   python3 lessons/_kit/exit_corrections/build.py           write the files
       python3 lessons/_kit/exit_corrections/build.py --check   only check (also that the files are up to date)

Edit the words here, never in the json. One lesson = a list of exit questions:
  Q(question with its answer, right answer, [wrong answers], short = the name used when a lesson has 2 questions)
  W(wrong answer, name on the button, what it means, one line for the printed page, 3 steps, (new problem, answer, same mistake),
    show = the step whose picture is printed, use = what is on the table)
**bold blue** in any sentence; ((x)) circles a sign in a big number sentence. The checks: every number sentence is true, the
wrong answer is not the right one, 3 steps each, and the question's right answer is in the lesson's own exit slide.
"""
import json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
OUT = os.path.join(ROOT, 'lessons', 'exit-corrections')
M = '−'
BLOCKS = 'base-ten blocks'
f = lambda n: f'{n:,}'


# ---------------------------------------------------------------- small helpers
def S(h, p, say): return {'h': h, 'p': p, 'say': say}
def W(w, name, means, short, steps, check, show=1, use=''):
    return {'w': w, 'name': name, 'means': means, 'short': short, 'steps': steps,
            'check': dict(zip(('q', 'a', 'same'), check)), 'show': show, 'use': use}
def Q(q, a, wrong, short=''): return {'q': q, 'a': a, 'wrong': wrong, 'short': short}
def pv(n): return n // 100, n // 10 % 10, n % 10
def B(num, **k):
    h, t, o = pv(num) if isinstance(num, int) else num
    return {'k': 'b', 'h': h, 't': t, 'o': o, **k}
def E(*l): return {'k': 'e', 'l': list(l)}
def L(end, *j): return {'k': 'l', 'j': [list(x) for x in j], 'end': end}
def F(a, b=0, **k): return {'k': 'f', 'a': a, 'b': b, **k}
def V(*d, hi=None): return {'k': 'v', 'd': [list(x) for x in d], 'hi': hi}
def C(a, b, op, **k): return {'k': 'c', 'a': str(a), 'b': str(b), 'op': op, **k}
def R(w, a, b, hi='', v=None): return {'k': 'r', 'w': str(w), 'p': [str(a), str(b)], 'hi': hi, **({'v': v} if v else {})}
def ones(n): return f'{n} one' + ('' if n == 1 else 's')
def tens(n): return f'{n} ten' + ('' if n == 1 else 's')
def hund(n): return f'{n} hundred' + ('' if n == 1 else 's')
def parts(n):
    h, t, o = pv(n)
    return ', '.join(x for x in (hund(h) if h else '', tens(t) if t or h else '', ones(o)) if x)


# ---------------------------------------------------------------- reteaches used by more than one lesson
def sub_exchange(a, b):
    """a - b with one exchange of a ten for 10 ones, in blocks."""
    (h, t, o), (H, T, O) = pv(a), pv(b)
    return [S(f'Make {a}', B(a), f'“I have {ones(o)}. Can I take away {ones(O)}?” (No)'),
            S('Exchange 1 ten', B((h, t - 1, o + 10), n={'o': 10}, g={'t': 1}), f'“1 ten is 10 ones. Now I have {ones(o + 10)}.”'),
            S(f'Take away {b}', B((h, t - 1, o + 10), n={'o': 10}, x={'h': H, 't': T, 'o': O}), f'“{parts(a - b)} are left. **{a} {M} {b} = {a - b}**”')]


def sub_exchange_100(a, b):
    """a - b with one exchange of a hundred for 10 tens."""
    (h, t, o), (H, T, O) = pv(a), pv(b)
    return [S(f'Make {a}', B(a), f'“I have {tens(t)}. Can I take away {tens(T)}?” (No)'),
            S('Exchange 1 hundred', B((h - 1, t + 10, o), n={'t': 10}, g={'h': 1}), f'“1 hundred is 10 tens. Now I have {tens(t + 10)}.”'),
            S(f'Take away {b}', B((h - 1, t + 10, o), n={'t': 10}, x={'h': H, 't': T, 'o': O}), f'“{parts(a - b)} are left. **{a} {M} {b} = {a - b}**”')]


def cross_out(a, b, i):
    """The written method: column i gives 1 to the column on its right; the crossed-out digit is what students forget."""
    A, Bs = str(a), str(b).rjust(len(str(a))); d, e = int(A[i]), int(A[i + 1])
    big, small = ('ten', 'ones') if i == len(A) - 2 else ('hundred', 'tens')
    top = {i: str(d - 1), i + 1: str(e + 10)}; ans = str(a - b).rjust(len(A)); bd = lambda k: int(Bs[k]) if Bs[k] != ' ' else 0
    after = ' ' * i + ans[i] + ans[i + 1:]
    return [S(f'Exchange 1 {big}', C(a, Bs, M, top={i + 1: str(e + 10)}, cr=[i + 1], hi=i + 1), f'“1 {big} moves. Now I have {e + 10} {small}.”'),
            S(f'Cross out the {d}. Write {d - 1}', C(a, Bs, M, top=top, cr=[i, i + 1], hi=i), f'“I gave 1 {big} away. {d} is now **{d - 1}**.”'),
            S('Subtract each column', C(a, Bs, M, top=top, cr=[i, i + 1], ans=ans), f'“{d - 1} {M} {bd(i)} = {d - 1 - bd(i)}. The answer is **{a - b}**.”')]


def add_blocks(a, b):
    """a + b with one exchange (10 ones for 1 ten, or 10 tens for 1 hundred), in blocks."""
    (h, t, o), (H, T, O) = pv(a), pv(b); s = a + b
    if o + O > 9:
        mid = B((h + H, t + T, o + O), r=1); say = f'“{o} + {O} = {o + O}. That is more than 9 ones.”'; end = B(s, n={'t': 1}); new = '10 ones for 1 ten'
    else:
        mid = B((h + H, t + T, o + O)); say = f'“{t} + {T} = {t + T} tens. That is more than 9 tens.”'; end = B(s, n={'h': 1}); new = '10 tens for 1 hundred'
    return [S('Make both numbers', {'k': 'b2', 'a': B(a), 'b': B(b)}, f'“{a} and {b}.”'), S('Put them together', mid, say),
            S(f'Exchange {new}', end, f'“Now I have {parts(s)}. **{a} + {b} = {s}**”')]


def carry(a, b, i):
    """The written method for a + b: the new ten or hundred is written over column i."""
    n = len(str(a)); Bs = str(b).rjust(n); A = str(a); g = lambda s, k: int(s[k]) if s[k] != ' ' else 0; s = str(a + b)
    low = i + 1; tot = g(A, low) + g(Bs, low); big, small = ('ten', 'ones') if low == n - 1 else ('hundred', 'tens')
    return [S(f'Add the {small}', C(a, Bs, '+', hi=low, ans=' ' * low + s[low:]), f'“{g(A, low)} + {g(Bs, low)} = {tot}. I write {tot - 10} and keep 1 {big}.”'),
            S(f'Write the new {big}', C(a, Bs, '+', top={i: '1'}, hi=i, ans=' ' * low + s[low:]), f'“{tot} {small} is 1 {big} and {tot - 10} {small}. I write the **1** here.”'),
            S('Add the new ' + big, C(a, Bs, '+', top={i: '1'}, ans=s), f'“{g(A, i)} + {g(Bs, i)} + 1 = {g(A, i) + g(Bs, i) + 1}. The answer is **{a + b}**.”')]


def sign(a, b, op, words, blocks):
    """Used the wrong sign."""
    r = a - b if op == M else a + b
    return [S('Circle the sign', E(f'{a} (({op})) {b}'), f'“What is this sign?” ({"minus" if op == M else "plus"})'),
            S('Say what it means', E('take away' if op == M else 'put together'), '“The answer gets smaller.”' if op == M else '“The answer gets bigger.”'),
            S(words, blocks, f'“**{a} {op} {b} = {r}**”')]


def line_up(a, b, op):
    A = str(a); bad = str(b) + ' '; good = str(b).rjust(len(A)); s = a - b if op == M else a + b
    t, o = pv(b)[1:]
    return [S(f'Say the parts of {b}', B(b), f'“{b} is {tens(t)} and {ones(o)}. It has no hundreds.”'),
            S('Line up the ones', C(A, good, op, hi=len(A) - 1), f'“The {o} goes under the {A[-1]}. Ones under ones.”'),
            S('Now work it out', C(A, good, op, ans=str(s).rjust(len(A)) if op == '+' else str(s)), f'“**{a} {op} {b} = {s}**”')]


def place(a, b, op, col):
    """a op b changes one place only: b is col hundreds, tens or ones."""
    d = [str(x) for x in pv(a)]; k = {'hundreds': 0, 'tens': 1, 'ones': 2}[col]; n = pv(b)[k]; r = a - b if op == M else a + b
    e = [''] * 3; e[k] = f'{op} {n}'; w = {0: hund, 1: tens, 2: ones}[k](n); v = [str(x) for x in pv(r)]
    return [S(f'Say what {b} is', B(b), f'“{b} is **{w}**.”'), S(f'Find the {col}', V(d, e, hi=k), f'“Only the {col} change: {d[k]} {op} {n} = {v[k]}.”'),
            S('Read the new number', V(v, hi=k), f'“**{a} {op} {b} = {r}**”')]


# ---------------------------------------------------------------- Grade 2, Addition and Subtraction
D = {}

D['k-find-and-make-number-bonds-to-20'] = [Q('11 and 9 make 20', '9', [
    W('10', 'Counted 1 too many', 'Counted 1 empty box too many: 11 and 9 make 20, not 11 and 10.', 'Touch each empty box one time.', [
        S('Make 11', F(11), '“10 and 1 more is 11.”'), S('Count the empty boxes', F(11, num=1), '“1, 2, 3 ... **9**.” Touch each box one time.'),
        S('Fill them', F(11, 9), '“11 and 9 make 20.”')], ('14 and ? make 20:', '6', '7'), use='2 ten frames and counters'),
    W('31', 'Added 11 and 20', 'Added the two numbers: **11 + 20 = 31**. 20 is the whole, not a part.', '20 is the whole. Find the other part.', [
        S('Show the whole', R(20, 11, '?', 'w'), '“20 is all of it.”'), S('Show the part', R(20, 11, '?', 'a'), '“11 is one part. What is the other part?”'),
        S('Find the other part', F(11, 9), '“11 and 9 make 20.”')], ('14 and ? make 20:', '6', '34'), show=0, use='2 ten frames and counters')])]

D['k-near-doubles'] = [Q('7 + 7 = 14, so 7 + 8 = 15', '15', [
    W('14', 'Forgot 1 more', 'Wrote the double, **7 + 7 = 14**, and forgot the 1 more.', '8 is 7 and 1 more. Add the 1.', [
        S('Make the double', F(7, 7), '“7 + 7 = 14.”'), S('Look at the 8', E('8 = 7 + **1**'), '“8 is 7 and **1 more**.”'),
        S('Add 1 more', F(7, 8), '“14 and 1 more is 15. **7 + 8 = 15**”')], ('6 + 7 =', '13', '12'), use='2 ten frames and counters'),
    W('16', 'Doubled the 8', 'Used the wrong double: **8 + 8 = 16**. That is 1 too many.', 'Start with the smaller double, 7 + 7.', [
        S('Find the smaller number', E('((7)) + 8'), '“7 is smaller than 8. I double **7**.”'), S('Make the double', F(7, 7), '“7 + 7 = 14.”'),
        S('Add 1 more', F(7, 8), '“14 and 1 more is 15. **7 + 8 = 15**”')], ('6 + 7 =', '13', '14'), use='2 ten frames and counters')])]

D['g2-add-within-20-pick-a-fast-way'] = [Q('9 + 6 = 15', '15', [
    W('16', 'Added all of the 6', 'Made 10, then added all 6: **10 + 6 = 16**. But 1 of the 6 was used to make 10.', 'Move 1 to the 9. Only 5 are left.', [
        S('Make 9 and 6', F(9, 6), '“9 needs **1** more to make 10.”'), S('Break apart the 6', E('6 = **1** + 5'), '“1 goes to the 9. **5** are left.”'),
        S('Add what is left', E('9 + 1 = 10', '10 + 5 = **15**'), '“**9 + 6 = 15**”')], ('9 + 5 =', '14', '15'), use='2 ten frames and counters'),
    W('14', 'Counted the 9 again', 'Counted on but said 9 first: 9, 10, 11, 12, 13, 14.', 'Start at 9. The first jump lands on 10.', [
        S('Start at 9', F(9), '“I have 9 already. I do not count it again.”'), S('The first one is 10', F(9, 1), '“Put 1 more. Now I say **10**.”'),
        S('Put the other 5', F(9, 6), '“11, 12, 13, 14, **15**.”')], ('9 + 5 =', '14', '13'), use='2 ten frames and counters')])]

D['g2-subtract-within-20-think-of-the-add-fact'] = [Q('13 − 9 = 4', '4', [
    W('5', 'Counted the 9', 'Counted up from 9 but counted 9 too: 9, 10, 11, 12, 13 is 5 numbers.', 'Count the jumps, not the numbers.', [
        S('Start at 9', F(9), '“I have 9. I want 13.”'), S('Add until 13', F(9, 4), '“10, 11, 12, 13. That is **4** more.”'),
        S('Write both facts', E('9 + 4 = 13', '13 − 9 = **4**'), '“9 and 4 make 13, so 13 − 9 is 4.”')], ('14 − 9 =', '5', '6'), use='2 ten frames and counters'),
    W('22', 'Added', 'Added: **13 + 9 = 22**.', 'Circle the sign. 13 is the whole.', [
        S('Circle the sign', E('13 ((−)) 9'), '“Take away. The answer is smaller than 13.”'), S('Show the whole', R(13, 9, '?', 'w'), '“13 is all of it. 9 is one part.”'),
        S('Think of the add fact', E('9 + **4** = 13', '13 − 9 = **4**'), '“9 and what make 13? 4.”')], ('14 − 9 =', '5', '23'), show=0)])]

D['g2-add-and-subtract-1s'] = [Q('632 + 4 = 636', '636', [
    W('672', 'Added 4 tens', 'Put the 4 in the tens: **632 + 40 = 672**.', '4 is 4 ones. Change the ones only.', place(632, 4, '+', 'ones'), ('521 + 6 =', '527', '581'), use=BLOCKS)]),
    Q('857 − 5 = 852', '852', [
    W('357', 'Took 5 hundreds', 'Took the 5 from the hundreds: **857 − 500 = 357**.', '5 is 5 ones. Change the ones only.', place(857, 5, M, 'ones'), ('748 − 3 =', '745', '448'), use=BLOCKS),
    W('862', 'Added', 'Added: **857 + 5 = 862**.', 'Circle the sign. Take away.', sign(857, 5, M, 'Take away 5 ones', B(857, x={'o': 5})), ('748 − 3 =', '745', '751'), show=0, use=BLOCKS)])]

D['g2-add-and-subtract-10s'] = [Q('523 + 40 = 563', '563', [
    W('527', 'Added 4 ones', 'Added 4 ones, not 4 tens: **523 + 4 = 527**.', '40 is 4 tens. Change the tens only.', place(523, 40, '+', 'tens'), ('431 + 20 =', '451', '433'), use=BLOCKS)]),
    Q('368 − 50 = 318', '318', [
    W('363', 'Took 5 ones', 'Took 5 ones, not 5 tens: **368 − 5 = 363**.', '50 is 5 tens. Change the tens only.', place(368, 50, M, 'tens'), ('274 − 60 =', '214', '268'), use=BLOCKS),
    W('418', 'Added', 'Added: **368 + 50 = 418**.', 'Circle the sign. Take away.', sign(368, 50, M, 'Take away 5 tens', B(368, x={'t': 5})), ('274 − 60 =', '214', '334'), show=0, use=BLOCKS)])]

D['g2-add-and-subtract-100s'] = [Q('462 + 300 = 762', '762', [
    W('465', 'Added 3 ones', 'Added 3 ones, not 3 hundreds: **462 + 3 = 465**.', '300 is 3 hundreds. Change the hundreds only.', place(462, 300, '+', 'hundreds'), ('251 + 400 =', '651', '255'), use=BLOCKS)]),
    Q('845 − 800 = 45', '45', [
    W('045', 'Wrote a 0 in front', 'The math is right. No hundreds are left, so we do not write the 0 in front.', 'No hundreds left: write 45, not 045.', [
        S('Take away 8 hundreds', V(['8', '4', '5'], ['− 8', '', ''], hi=0), '“8 − 8 = 0. No hundreds are left.”'), S('Show what is left', B(45), '“I have 4 tens and 5 ones.”'),
        S('Read it, then write it', E('**45**'), '“Forty-five. We do not say zero hundreds, so we do not write the 0.”')], ('736 − 700 =', '36', '036'), use=BLOCKS),
    W('837', 'Took 8 ones', 'Took 8 ones, not 8 hundreds: **845 − 8 = 837**.', '800 is 8 hundreds. Change the hundreds only.', [
        S('Say what 800 is', B(800), '“800 is **8 hundreds**.”'), S('Find the hundreds', V(['8', '4', '5'], ['− 8', '', ''], hi=0), '“Only the hundreds change: 8 − 8 = 0.”'),
        S('Read what is left', B(45), '“4 tens and 5 ones. **845 − 800 = 45**”')], ('629 − 600 =', '29', '623'), use=BLOCKS)])]

D['g2-spot-the-pattern'] = [Q('452 + 30 = 482: the tens changed', 'tens', [
    W('ones', 'Thinks ones always change', 'Thinks that adding always changes the ones. But 30 is 3 tens and 0 ones.', 'Write one number under the other. Find the new digit.', [
        S('Say what 30 is', B(30), '“30 is **3 tens** and 0 ones.”'), S('Compare the digits', V(['4', '5', '2'], ['4', '8', '2'], hi=1), '“4 and 4: same. 5 and 8: **changed**. 2 and 2: same.”'),
        S('Name the place', E('5 tens + 3 tens', '= **8 tens**'), '“The **tens** changed.”')], ('316 + 40 = 356. Which digit changed?', 'tens', 'ones'), use=BLOCKS)], short='Which digit changed?'),
    Q('445 went in (+ 50, out 495)', '445', [
    W('545', 'Added 50 again', 'Added 50 to the number that came out: **495 + 50 = 545**.', 'Go back. Do the opposite of + 50.', [
        S('Follow the machine', E('? **+ 50** = 495'), '“A number goes in. It adds 50. 495 comes out.”'), S('Go back', L(445, (495, 445, '− 50')), '“To go back, I take away 50.”'),
        S('Test it', E('445 + 50 = **495**'), '“I put 445 in. 495 comes out. **445** is right.”')], ('Machine + 50. Out: 275. In:', '225', '325')),
    W('490', 'Took 5 ones', 'Took away 5 ones, not 5 tens: **495 − 5 = 490**.', '50 is 5 tens. Change the tens only.', place(495, 50, M, 'tens'), ('Machine + 50. Out: 275. In:', '225', '270'), use=BLOCKS)], short='What went in?')]

D['g2-add-1s-across-a-10'] = [Q('348 + 7 = 355', '355', [
    W('357', 'Added all of the 7', 'Jumped 2 to 350, then added all 7: **350 + 7 = 357**. But 2 of the 7 were used.', 'Break the 7 into 2 and 5.', [
        S('Break apart the 7', E('7 = **2** + 5'), '“348 needs **2** to get to 350.”'), S('Jump to 350', L(350, (348, 350, '+ 2')), '“2 are used. **5** are left.”'),
        S('Jump the rest', L(355, (348, 350, '+ 2'), (350, 355, '+ 5')), '“350 + 5 = 355. **348 + 7 = 355**”')], ('436 + 8 =', '444', '448'), show=2),
    W('345', 'Lost the new ten', 'Added the ones, **8 + 7 = 15**, wrote the 5 and forgot the new ten.', 'Exchange 10 ones for 1 ten.', add_blocks(348, 7), ('436 + 8 =', '444', '434'), use=BLOCKS),
    W('3,415', 'Wrote 15 in the ones', 'Wrote all of 15 in the ones place. One place holds only one digit.', '15 ones is 1 ten and 5 ones.', add_blocks(348, 7), ('436 + 8 =', '444', '4,314'), show=2, use=BLOCKS)])]

D['g2-add-10s-across-a-100'] = [Q('376 + 50 = 426', '426', [
    W('326', 'Lost the new hundred', 'Added the tens, **7 + 5 = 12**, wrote the 2 and forgot the new hundred.', '12 tens is 1 hundred and 2 tens.', [
        S('Add the tens', B((3, 12, 6)), '“7 tens + 5 tens = **12 tens**.”'), S('Exchange 10 tens', B(426, n={'h': 1}), '“10 tens make 1 new hundred. Now I have 4 hundreds.”'),
        S('Check with jumps', L(426, (376, 406, '+ 30'), (406, 426, '+ 20')), '“We pass 400. **376 + 50 = 426**”')], ('284 + 40 =', '324', '224'), use=BLOCKS),
    W('381', 'Added 5 ones', 'Added 5 ones, not 5 tens: **376 + 5 = 381**.', '50 is 5 tens. Jump in tens.', [
        S('Say what 50 is', B(50), '“50 is **5 tens**.”'), S('Break apart 50', E('50 = **30** + 20'), '“30 takes me past 400. 20 are left.”'),
        S('Jump in tens', L(426, (376, 406, '+ 30'), (406, 426, '+ 20')), '“**376 + 50 = 426**”')], ('284 + 40 =', '324', '288'), show=2, use=BLOCKS)])]

D['g2-subtract-1s-across-a-10'] = [Q('452 − 6 = 446', '446', [
    W('454', 'No exchange', 'Took the small digit from the big digit: **6 − 2 = 4**.', 'Jump back to 450, then 4 more.', [
        S('Can I take 6 from 2 ones?', B(452), '“I have 2 ones. I need to take away 6. Not enough.”'), S('Jump back to 450', L(450, (452, 450, '− 2')), '“2 are used. **4** are left to take away.”'),
        S('Jump back 4 more', L(446, (452, 450, '− 2'), (450, 446, '− 4')), '“**452 − 6 = 446**”')], ('573 − 7 =', '566', '574'), show=2),
    W('444', 'Took away 6 again', 'Jumped back 2 to 450, then took all 6: **450 − 6 = 444**.', 'Break the 6 into 2 and 4.', [
        S('Break apart the 6', E('6 = **2** + 4'), '“2 takes me to 450.”'), S('Jump back to 450', L(450, (452, 450, '− 2')), '“2 are used. **4** are left.”'),
        S('Jump back 4 more', L(446, (452, 450, '− 2'), (450, 446, '− 4')), '“**452 − 6 = 446**”')], ('573 − 7 =', '566', '563'), show=2),
    W('456', 'Counted on 4', 'Counted on, not back: **452 + 4 = 456**.', 'Take away: jump back.', [
        S('Circle the sign', E('452 ((−)) 6'), '“Take away. The answer is smaller than 452.”'), S('Point back', L(450, (452, 450, '− 2')), '“I go **back** to 450. That is 2.”'),
        S('Jump back 4 more', L(446, (452, 450, '− 2'), (450, 446, '− 4')), '“**452 − 6 = 446**”')], ('573 − 7 =', '566', '577'), show=2)])]

D['g2-subtract-10s-across-a-100'] = [Q('436 − 70 = 366', '366', [
    W('360', 'Lost the 6 ones', 'Jumped to 400 and lost the 6 ones, then took 40: **400 − 40 = 360**.', 'Keep the 6 ones: jump to 406.', [
        S('Break apart 70', E('70 = **30** + 40'), '“436 has 3 tens. I take those first.”'), S('Jump back 30', L(406, (436, 406, '− 30')), '“The 6 ones stay. I land on **406**.”'),
        S('Jump back 40', L(366, (436, 406, '− 30'), (406, 366, '− 40')), '“**436 − 70 = 366**”')], ('325 − 50 =', '275', '270'), show=2),
    W('446', 'No exchange', 'Took the small digit from the big digit: **7 − 3 = 4** tens.', 'Exchange 1 hundred for 10 tens.', sub_exchange_100(436, 70), ('325 − 50 =', '275', '335'), use=BLOCKS),
    W('506', 'Added', 'Added: **436 + 70 = 506**.', 'Take away: jump back.', [
        S('Circle the sign', E('436 ((−)) 70'), '“Take away. The answer is smaller than 436.”'), S('Jump back 30', L(406, (436, 406, '− 30')), '“I go **back**. I land on 406.”'),
        S('Jump back 40', L(366, (436, 406, '− 30'), (406, 366, '− 40')), '“**436 − 70 = 366**”')], ('325 − 50 =', '275', '375'), show=0)])]

D['g2-make-connections'] = [Q('60 + 40 = 100', '100', [
    W('1,000', 'Mixed up tens and hundreds', '60 + 40 is 6 tens + 4 tens. Wrote the answer for 6 hundreds + 4 hundreds.', 'Say the unit: 6 tens + 4 tens = 10 tens.', [
        S('Say the tens', {'k': 'b2', 'a': B(60), 'b': B(40)}, '“6 **tens** and 4 **tens**.”'), S('Put them together', B((0, 10, 0)), '“6 + 4 = 10, so I have **10 tens**.”'),
        S('Exchange 10 tens', B(100, n={'h': 1}), '“10 tens is 1 hundred. **60 + 40 = 100**”')], ('70 + 30 =', '100', '1,000'), use=BLOCKS),
    W('10', 'Forgot the tens', 'Used **6 + 4 = 10** but forgot these are tens.', 'It is 10 tens, not 10 ones.', [
        S('Show 6 + 4', B((0, 0, 10)), '“6 ones and 4 ones make 10 ones.”'), S('Show 60 + 40', B((0, 10, 0)), '“6 tens and 4 tens make 10 **tens**.”'),
        S('Exchange 10 tens', B(100, n={'h': 1}), '“10 tens is 1 hundred. **60 + 40 = 100**”')], ('70 + 30 =', '100', '10'), use=BLOCKS)]),
    Q('600 + 400 = 1,000', '1,000', [
    W('100', 'Mixed up hundreds and tens', '600 + 400 is 6 hundreds + 4 hundreds. Wrote the answer for 6 tens + 4 tens.', 'Say the unit: 10 hundreds = 1,000.', [
        S('Say the hundreds', {'k': 'b2', 'a': B(600), 'b': B(400)}, '“6 **hundreds** and 4 **hundreds**.”'), S('Put them together', {'k': 'b', 'h': 10, 't': 0, 'o': 0}, '“6 + 4 = 10, so I have **10 hundreds**.”'),
        S('Name it', E('10 hundreds', '= **1,000**'), '“10 hundreds is 1 thousand. **600 + 400 = 1,000**”')], ('700 + 300 =', '1,000', '100'), use=BLOCKS)])]

D['g2-add-two-numbers-no-exchange'] = [Q('345 + 432 = 777', '777', [
    W('776', 'Counted the 5 again', 'Counted on from 5 and said 5 first, so 5 + 2 came out as 6.', 'Start at 5. Say 6, 7.', [
        S('Make 5 ones', B(5), '“I have 5 already. I do not count it again.”'), S('Add 2 ones', B(7, n={'o': 2}), '“6, **7**. 5 + 2 = 7.”'),
        S('Write it in the ones', C(345, 432, '+', hi=2, ans='777'), '“**345 + 432 = 777**”')], ('253 + 324 =', '577', '576'), use=BLOCKS),
    W('113', 'Subtracted', 'Subtracted in each column: 5 − 2 = 3, 4 − 3 = 1, 4 − 3 = 1.', 'Circle the sign. Put together.', sign(345, 432, '+', 'Add each column', C(345, 432, '+', ans='777')), ('253 + 324 =', '577', '131'), show=0)])]

D['g2-subtract-two-numbers-no-exchange'] = [Q('678 − 345 = 333', '333', [
    W('1,023', 'Added', 'Added: **678 + 345 = 1,023**.', 'Circle the sign. Take away.', sign(678, 345, M, 'Take away in each column', C(678, 345, M, ans='333')), ('586 − 243 =', '343', '829'), show=0),
    W('334', 'Counted the 8 again', 'Counted back 5 but said 8 first: 8, 7, 6, 5, 4.', 'Start at 8. Say 7, 6, 5, 4, 3.', [
        S('Make 8 ones', B(8), '“I have 8. I need to take away 5.”'), S('Take away 5 ones', B(8, x={'o': 5}), '“7, 6, 5, 4, **3**. 8 − 5 = 3.”'),
        S('Write it in the ones', C(678, 345, M, hi=2, ans='333'), '“**678 − 345 = 333**”')], ('586 − 243 =', '343', '344'), use=BLOCKS)])]

D['g2-add-two-numbers-across-a-10'] = [Q('136 + 457 = 593', '593', [
    W('583', 'Forgot the new ten', 'Added the ones, **6 + 7 = 13**, wrote the 3 and forgot the new ten.', 'Write the new ten. Then add it.', carry(136, 457, 1), ('248 + 326 =', '574', '564')),
    W('5,813', 'Wrote 13 in the ones', 'Wrote all of 13 in the ones place. One place holds only one digit.', '13 ones is 1 ten and 3 ones.', add_blocks(136, 457), ('248 + 326 =', '574', '5,614'), show=2, use=BLOCKS)])]

D['g2-add-two-numbers-across-a-100'] = [Q('284 + 135 = 419', '419', [
    W('319', 'Forgot the new hundred', 'Added the tens, **8 + 3 = 11**, wrote the 1 and forgot the new hundred.', 'Write the new hundred. Then add it.', carry(284, 135, 0), ('371 + 256 =', '627', '527')),
    W('3,119', 'Wrote 11 in the tens', 'Wrote all of 11 in the tens place. One place holds only one digit.', '11 tens is 1 hundred and 1 ten.', add_blocks(284, 135), ('371 + 256 =', '627', '5,127'), show=2, use=BLOCKS)])]

D['g1-subtract-two-2-digit-numbers-across-a-10'] = [Q('43 − 25 = 18', '18', [
    W('22', 'No exchange', 'Took the small digit from the big digit: **5 − 3 = 2**.', 'Exchange 1 ten for 10 ones.', sub_exchange(43, 25), ('61 − 34 =', '27', '33'), use=BLOCKS),
    W('28', 'Forgot to give away the ten', 'Exchanged a ten, but still used 4 tens: **4 − 2 = 2**.', 'Cross out the 4. Write 3.', cross_out(43, 25, 0), ('61 − 34 =', '27', '37')),
    W('68', 'Added', 'Added: **43 + 25 = 68**.', 'Circle the sign. Take away.', sign(43, 25, M, 'Take away with blocks', B((0, 3, 13), n={'o': 10}, x={'t': 2, 'o': 5})), ('61 − 34 =', '27', '95'), show=0, use=BLOCKS)])]

D['g2-subtract-two-numbers-across-a-10'] = [Q('62 − 18 = 44', '44', [
    W('56', 'No exchange', 'Took the small digit from the big digit: **8 − 2 = 6**.', 'Exchange 1 ten for 10 ones.', sub_exchange(62, 18), ('53 − 27 =', '26', '34'), use=BLOCKS),
    W('54', 'Forgot to cross out the ten', 'Exchanged a ten, but still used 6 tens: **6 − 1 = 5**.', 'Cross out the 6. Write 5.', cross_out(62, 18, 0), ('53 − 27 =', '26', '36')),
    W('80', 'Added', 'Added: **62 + 18 = 80**.', 'Circle the sign. Take away.', sign(62, 18, M, 'Take away with blocks', B((0, 5, 12), n={'o': 10}, x={'t': 1, 'o': 8})), ('71 − 25 =', '46', '96'), show=0, use=BLOCKS)])]

D['g2-subtract-two-numbers-across-a-100'] = [Q('418 − 153 = 265', '265', [
    W('365', 'Forgot to cross out the hundred', 'Exchanged a hundred, but still used 4 hundreds: **4 − 1 = 3**.', 'Cross out the 4. Write 3.', cross_out(418, 153, 0), ('329 − 164 =', '165', '265')),
    W('345', 'No exchange', 'Took the small digit from the big digit: **5 − 1 = 4** tens.', 'Exchange 1 hundred for 10 tens.', sub_exchange_100(418, 153), ('329 − 164 =', '165', '245'), use=BLOCKS),
    W('571', 'Added', 'Added: **418 + 153 = 571**.', 'Circle the sign. Take away.', sign(418, 153, M, 'Take away with blocks', B((3, 11, 8), n={'t': 10}, x={'h': 1, 't': 5, 'o': 3})), ('329 − 164 =', '165', '493'), show=0, use=BLOCKS)])]

D['g2-add-2-digit-and-3-digit-numbers'] = [Q('156 + 63 = 219', '219', [
    W('1,119', 'Wrote 11 in the tens', 'Wrote all of 11 in the tens place. One place holds only one digit.', '11 tens is 1 hundred and 1 ten.', add_blocks(156, 63), ('275 + 52 =', '327', '2,127'), show=2, use=BLOCKS),
    W('119', 'Forgot the new hundred', 'Added the tens, **5 + 6 = 11**, wrote the 1 and forgot the new hundred.', 'Write the new hundred. Then add it.', carry(156, 63, 0), ('275 + 52 =', '327', '227')),
    W('786', 'Lined up the wrong digits', 'Put 63 under the hundreds and tens: **156 + 630 = 786**.', 'Ones go under ones.', line_up(156, 63, '+'), ('275 + 52 =', '327', '795'), use=BLOCKS)])]

D['g2-subtract-a-2-digit-number-from-a-3-digit-number'] = [Q('463 − 38 = 425', '425', [
    W('435', 'Problem with the exchange', 'Two ways to get this: no exchange (**8 − 3 = 5**), or exchanged but still used 6 tens (**6 − 3 = 3**).', 'Exchange 1 ten. Now there are 5 tens.', sub_exchange(463, 38), ('574 − 46 =', '528', '532 or 538'), use=BLOCKS),
    W('83', 'Lined up the wrong digits', 'Put 38 under the hundreds and tens: **463 − 380 = 83**.', 'Ones go under ones.', line_up(463, 38, M), ('574 − 46 =', '528', '114'), use=BLOCKS),
    W('501', 'Added', 'Added: **463 + 38 = 501**.', 'Circle the sign. Take away.', sign(463, 38, M, 'Take away with blocks', B((4, 5, 13), n={'o': 10}, x={'t': 3, 'o': 8})), ('574 − 46 =', '528', '620'), show=0, use=BLOCKS)])]

D['g2-complements-to-100'] = [Q('46 + 54 = 100', '54', [
    W('64', 'Made the tens add to 10', 'Made the ones add to 10 and the tens add to 10. **46 + 64 = 110**.', 'The ones make 1 ten, so the tens need only 9.', [
        S('Make 10 ones', L(50, (46, 50, '+ 4')), '“46 and 4 is 50. The ones made **1 new ten**.”'), S('Go to 100', L(100, (46, 50, '+ 4'), (50, 100, '+ 50')), '“50 and 50 is 100.”'),
        S('Add the jumps', E('4 + 50 = **54**', '46 + 54 = **100**'), '“4 tens and 5 tens is **9 tens**, and 1 new ten is 10 tens.”')], ('37 + ? = 100:', '63', '73')),
    W('146', 'Added 46 and 100', 'Added the two numbers: **46 + 100 = 146**. 100 is the whole, not a part.', '100 is the whole. Find the other part.', [
        S('Show the whole', R(100, 46, '?', 'w', [46, 54]), '“100 is all of it.”'), S('Show the part', R(100, 46, '?', 'a', [46, 54]), '“46 is one part. The other part is smaller than 100.”'),
        S('Jump to 100', L(100, (46, 50, '+ 4'), (50, 100, '+ 50')), '“4 + 50 = 54. **46 + 54 = 100**”')], ('37 + ? = 100:', '63', '137'), show=0)], short='46 + ? = 100'),
    Q('18 and 92? No, 18 + 82 = 100', 'No, 82', [
    W('Yes', 'Did not count the new ten', 'Saw 8 + 2 = 10 and 1 + 9 = 10. But the ones make a new ten: **18 + 92 = 110**.', 'Add it to test it: 110, not 100.', [
        S('Jump to 20', L(20, (18, 20, '+ 2')), '“18 and 2 is 20. The ones made 1 new ten.”'), S('Go to 100', L(100, (18, 20, '+ 2'), (20, 100, '+ 80')), '“20 and 80 is 100.”'),
        S('Test both', E('18 + 82 = **100**', '18 + 92 = 110'), '“18 needs **82**, not 92.”')], ('Do 27 and 83 make 100?', 'No', 'Yes'))], short='18 and 92?')]

D['g2-estimate-answers'] = [Q('800 − 300 = 500', '500', [
    W('600', 'Rounded 291 to 200', 'Looked only at the 2 in 291 and used 200: **800 − 200 = 600**.', '291 is closer to 300.', [
        S('Find 291', L(300, (291, 300, '9')), '“291 is only 9 away from **300**.”'), S('Look the other way', L(200, (291, 200, '91')), '“It is 91 away from 200. That is far.”'),
        S('Use the closer hundred', E('800 − 300', '= **500**'), '“291 is about 300. The estimate is **500**.”')], ('Estimate 703 − 198:', '500', '600'), show=0),
    W('515', 'Found the exact answer', 'Worked it out: **806 − 291 = 515**. The question asks for an estimate.', 'Round both numbers first. Then subtract.', [
        S('Say “about”', E('estimate =', '**about** how many'), '“An estimate is close and quick. It is not exact.”'), S('Round both numbers', E('806 → **800**', '291 → **300**'), '“806 is about 800. 291 is about 300.”'),
        S('Subtract the easy numbers', E('800 − 300', '= **500**'), '“515 is close to 500, so the estimate is good.”')], ('Estimate 703 − 198:', '500', '505'))])]

D['g2-inverse-operations'] = [Q('45 − 32 = 13 and 45 − 13 = 32', '45 − 32, 45 − 13', [
    W('32 − 13', 'Did not start with the whole', 'Took one part from the other part. A subtraction starts with the whole, 45.', 'Start with the whole: 45.', [
        S('Point to the whole', R(45, 32, 13, 'w', [32, 13]), '“45 is the longest bar. It is the **whole**.”'), S('Take away one part', R(45, 32, 13, 'a', [32, 13]), '“45 − 32 = **13**. The other part is left.”'),
        S('Take away the other part', R(45, 32, 13, 'b', [32, 13]), '“45 − 13 = **32**.”')], ('58 is 36 and 22. Subtract 36:', '58 − 36', '36 − 22'), show=0),
    W('13 − 45', 'Wrote the part first', 'Used the right numbers in the wrong order. The whole comes first when we take away.', 'The big bar goes first.', [
        S('Make the whole', B(45), '“I have 45.”'), S('Take a part from it', B(45, x={'t': 1, 'o': 3}), '“I take 13 **from** 45. 32 are left.”'),
        S('Write the whole first', E('((45)) − 13 = 32'), '“45 first, then the part.”')], ('58 is 36 and 22. Subtract 36:', '58 − 36', '22 − 58'), show=2, use=BLOCKS)])]

D['g2-make-decisions'] = [Q('46 + 37 = 83', '83', [
    W('9', 'Subtracted', 'Subtracted: **46 − 37 = 9**. “Then 37 more” puts two parts together.', 'Two parts, no whole yet: add.', [
        S('Act it out', {'k': 'b2', 'a': B(46), 'b': B(37)}, '“46 boxes. Then 37 **more** boxes come.”'), S('Put them in the bar', R('?', 46, 37, 'w', [46, 37]), '“46 and 37 are parts. We do not know the **whole**.”'),
        S('Add the parts', E('46 + 37 = **83**'), '“More than 46. **83** boxes.”')], ('25 cars, then 48 more:', '73', '23'), use=BLOCKS),
    W('73', 'Forgot the new ten', 'Added the ones, **6 + 7 = 13**, wrote the 3 and forgot the new ten.', 'Write the new ten. Then add it.', carry(46, 37, 0), ('25 cars, then 48 more:', '73', '63'))])]

D['g2-add-up-to-four-two-digit-numbers'] = [Q('34 + 12 + 21 + 23 = 90', '90', [
    W('810', 'Wrote 8 tens and 10 ones', 'Wrote 8 tens and 10 ones side by side. 10 ones make a new ten.', '10 ones is 1 more ten.', [
        S('Show 8 tens and 10 ones', B((0, 8, 10), r=1), '“I have 10 ones. That is a ten.”'), S('Exchange 10 ones', B(90, n={'t': 1}), '“Now I have **9 tens** and 0 ones.”'),
        S('Write the sum', E('80 + 10 = **90**'), '“**34 + 12 + 21 + 23 = 90**”')], ('23 + 14 + 31 + 12 =', '80', '710'), use=BLOCKS),
    W('80', 'Forgot the ones', 'Added only the tens: **30 + 10 + 20 + 20 = 80**.', 'Add the ones too.', [
        S('Add the tens', E('30 + 10 + 20 + 20', '= **80**'), '“3 + 1 + 2 + 2 = 8 tens.”'), S('Add the ones', E('4 + 2 + 1 + 3', '= **10**'), '“The ones make 10.”'),
        S('Put them together', E('80 + 10 = **90**'), '“**34 + 12 + 21 + 23 = 90**”')], ('23 + 14 + 31 + 12 =', '80', '70')),
    W('67', 'Missed a number', 'Added only 3 numbers: **34 + 12 + 21 = 67**.', 'Tick each number as you add it.', [
        S('Count the numbers', E('34 + 12 + 21 + 23'), '“How many numbers?” (4)'), S('Tick as you go', E('34 ✓  12 ✓  21 ✓', '((23))'), '“34 + 12 + 21 = 67. 23 has no tick.”'),
        S('Add the last one', E('67 + 23 = **90**'), '“4 ticks. Now I am done.”')], ('23 + 14 + 31 + 12 =', '80', '68'))])]

D['g2-apply-number-bonds-within-10'] = [Q('700 + 200 = 900', '900', [
    W('9', 'Forgot the hundreds', 'Used **7 + 2 = 9** but forgot these are hundreds.', '7 hundreds + 2 hundreds = 9 hundreds.', [
        S('Say the fact', B(9, n={'o': 2}), '“7 ones and 2 ones is 9 ones.”'), S('Say it with hundreds', B(900, n={'h': 2}), '“7 **hundreds** and 2 **hundreds** is 9 **hundreds**.”'),
        S('Write it', E('7 + 2 = 9', '700 + 200 = **900**'), '“9 hundreds is **900**.”')], ('500 + 300 =', '800', '8'), use=BLOCKS),
    W('90', 'Used tens', 'Wrote 9 tens: **70 + 20 = 90**. But 700 and 200 are hundreds.', '9 hundreds, not 9 tens.', [
        S('Look at 700', B(700), '“700 is 7 **hundreds**, not 7 tens.”'), S('Add 2 hundreds', B(900, n={'h': 2}), '“7 hundreds and 2 hundreds is **9 hundreds**.”'),
        S('Read all the places', V(['9', '0', '0'], hi=0), '“9 hundreds, 0 tens, 0 ones. **900**”')], ('500 + 300 =', '800', '80'), use=BLOCKS)])]


# ---------------------------------------------------------------- checks
def bad_sums(text):
    """Every a + b (+ c ...) = d or a − b = d in a text must be true."""
    out = []; t = re.sub(r'\*\*|\(\(|\)\)', '', text).replace(',', '')
    for m in re.finditer(r'(?<![\d+−] )(?<![\d])(\d+(?: [+−] \d+)+) = (\d+)', t):
        if eval(m[1].replace('−', '-')) != int(m[2]):
            out.append(m[0])
    return out


def check():
    err = []
    for slug, qs in D.items():
        p = os.path.join(ROOT, 'lessons', slug, 'index.html')
        if not os.path.isfile(p):
            err.append(f'{slug}: no such lesson'); continue
        ex = re.search(r'<section data-sec="Exit".*?</section>', open(p, encoding='utf-8').read(), re.S)
        ans = ' '.join(re.findall(r'class="[^"]*\b(?:answer|cans|ans)\b[^"]*"[^>]*>(.*?)</(?:div|span|p)>', ex[0], re.S)) if ex else ''
        ans = re.sub(r'<[^>]+>', '', ans)
        for q in qs:
            for a in re.findall(r'\d(?:[\d,]*\d)?|tens|No', q['a']):
                if not re.search(rf'(?<![\d,]){a}(?![\d]|,\d)', ans): err.append(f'{slug}: the answer {a} is not on the exit slide ({ans.strip()})')
            if len({w['w'] for w in q['wrong']}) != len(q['wrong']): err.append(f'{slug}: a wrong answer twice')
            for w in q['wrong']:
                if w['w'] == q['a'] or w['check']['a'] == w['check']['same']: err.append(f'{slug} {w["w"]}: wrong answer = right answer')
                if len(w['steps']) != 3: err.append(f'{slug} {w["w"]}: {len(w["steps"])} steps')
                m = re.match(r'^([\d +−]+) =$', w['check']['q'])
                if m and eval(m[1].replace('−', '-')) != int(w['check']['a'].replace(',', '')): err.append(f'{slug}: check {w["check"]}')
                if '—' in json.dumps(w, ensure_ascii=False): err.append(f'{slug}: long dash')
            for s in re.findall(r'"((?:[^"\\]|\\.)*)"', json.dumps(q, ensure_ascii=False)):
                err += [f'{slug}: {x}' for x in bad_sums(s)]
    return err


def files():
    out = {}
    for slug, qs in D.items():
        out.setdefault(slug.split('-')[0], {})[slug] = qs
    return {g + '.json': json.dumps(v, ensure_ascii=False, separators=(',', ':')) + '\n' for g, v in out.items()}


if __name__ == '__main__':
    err = check(); fs = files(); os.makedirs(OUT, exist_ok=True)
    for n, t in fs.items():
        p = os.path.join(OUT, n)
        if '--check' in sys.argv:
            if not os.path.isfile(p) or open(p, encoding='utf-8').read() != t: err.append(f'{n} is out of date: run build.py')
        else:
            open(p, 'w', encoding='utf-8').write(t)
    print('\n'.join(err)); w = sum(len(q['wrong']) for v in D.values() for q in v)
    print(f'{len(D)} lessons, {sum(map(len, D.values()))} questions, {w} wrong answers, {sum(map(len, fs.values()))} bytes, {len(err)} faults')
    sys.exit(bool(err))
