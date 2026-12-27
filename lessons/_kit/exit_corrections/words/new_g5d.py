"""Grade 5: the exit questions that changed in the goal check, batch g5d."""
from kit import *
import g5_2, g5_3, g5_4
from g5_2 import MC
from g5_3 import pairs_table
from g5_4 import sizes

D = {}
CNT, STRIP = 'counters', 'paper strips'

# ---- scale drawing: read wall A, draw wall B
KEY = TB(['squares', 'm'], ['1', '3'], ['2', '6'], ['3', '9'], ['4', '12'], ['5', '15'], ['6', '18'], h=1, z=24, hi=[(6, None)])
KEYB = TB(['squares', 'm'], ['1', '3'], ['2', '6'], ['3', '9'], h=1, z=28, hi=[(3, None)])
JA = NL(0, 18, 3, j=[(3 * i, 3 * i + 3, str(i + 1)) for i in range(6)])
D['g5-scale-drawing'] = [Q('A is 6 squares: 18 m. B is 9 m: 3 squares', '18 m; 3 squares', [
    W('A = 6 m', 'Used 1 m for 1 square', 'Counted 6 squares and wrote 6 m. Did not read that each square is **3 m**.', 'Read the key: 1 square is 3 m.', [
        S('Count wall A', SQ('bbbbbb'), '“How many squares? **6**. How long is 1 square? **3 m**.”'),
        S('Count in 3s', JA, '“6 jumps of 3 m: 3, 6, 9, 12, 15, **18**.”'),
        S('Write the length', E('6 × 3 = **18**'), '“Wall A is **18 m**.”')], ('1 square is 5 m. A wall is 4 squares. How long is it?', '20 m', '4 m'), use='squared paper'),
    W('A = 9 m', 'Added 3', 'Did **6 + 3 = 9**. But every one of the 6 squares is 3 m.', '6 squares of 3 m: multiply.', [
        S('Write 3 in each square', BM([(1, '3')] * 6, top='?'), '“Each square is 3 m. How many 3s? **6**”'),
        S('Fill the table', KEY, '“6 squares are **18 m**.”'),
        S('Write the length', E('6 × 3 = **18**'), '“Wall A is **18 m**, not 9 m.”')], ('1 square is 5 m. A wall is 4 squares. How long is it?', '20 m', '9 m'), use='squared paper'),
    W('Drew 9 squares', 'Drew 1 square for 1 m', 'Drew 9 squares for 9 m. But 1 square is 3 m, so we need fewer squares.', 'How many 3s make 9? Divide.', [
        S('Read the key', BM([(1, '3 m')]), '“This 1 square is **3 m**.”'),
        S('Count to 9 m', KEYB, '“3, 6, 9. I stop at 9 m. How many squares? **3**”'),
        S('Draw wall B', SQ('yyy'), '“9 ÷ 3 = 3. Wall B is **3 squares** long.”')], ('1 square is 5 m. Draw a wall 15 m long. How many squares?', '3', '15'), use='squared paper')], short='Wall A and wall B'),
    g5_4.D['g5-scale-drawing'][1]]

# ---- find the scale factor
AB = sizes(8, ('r', 4, 3, 'b', '4', '3', ''), ('r', 20, 15, 'y', '20', '15', ''))
D['g5-use-scale-factors'] = [g5_4.D['g5-use-scale-factors'][0], Q('4 by 3 to 20 by 15: scale factor 5', '5', [
    W('16', 'Found how much longer', 'Did **20 − 4 = 16**. That is how much longer B is, not how many **times** as long.', 'How many 4s make 20?', [
        S('Match the sides', AB, '“4 goes with 20. 3 goes with 15.”'),
        S('Fit 4 into 20', BM([(4, '4', 'b'), (16, '', 'x')], [(4, '4', 'y')] * 5, l=['A', 'B']), '“How many 4s make 20? **5**”'),
        S('Check the other side', TB(['A', '4', '3'], ['× 5', '20', '15'], z=28, hi=[(1, None)]), '“4 × 5 = 20 and 3 × 5 = 15. The scale factor is **5**.”')],
        ('A is 3 cm by 2 cm. B is 18 cm by 12 cm. Scale factor?', '6', '15'), use=STRIP)], short='Scale factor')]

# ---- similar shapes: the same question, Yes without the printed "every side is x"
_q = g5_4.D['g5-similar-shapes'][0]
D['g5-similar-shapes'] = [{**_q, 'a': 'Yes'}, g5_4.D['g5-similar-shapes'][1]]

# ---- 1-step machines
_q = g5_2.D['g5-1-step-function-machines'][0]
D['g5-1-step-function-machines'] = [Q('A: 50 × 2 = 100. B: 42 − 8 = 34', '100; 42', [
    W('B: 26', 'Did not work backward', 'Did **34 − 8 = 26**. But 34 is what came **out**. The 8 is already taken away.', 'Go back: undo − 8 with + 8.', [
        S('Read machine B', MC('?', '− 8', out='34'), '“34 came out. Did more go in, or less?” (**More**)'),
        S('Put the 8 back', L(42, (0, 34, '34'), (34, 42, '+ 8')), '“The machine took 8 away. I put 8 back. 34 + 8 = **42**”'),
        S('Check', MC('42', '− 8', out='34'), '“42 − 8 = 34. It works. The input is **42**.”')], ('Rule − 5, output 20. Input?', '25', '15'), use='base-ten blocks and a box'),
    {**_q['wrong'][0], 'w': 'A: 52'}, {**_q['wrong'][1], 'w': 'A: 25'}])]

# ---- 2-step machines
_q = g5_2.D['g5-2-step-function-machines'][0]
BK = ('× 4', '+ 3')
D['g5-2-step-function-machines'] = [Q('A: 3 in, 19 out. B: 7 in, 31 out', '19; 7', [
    W('B: 28', 'Undid 1 box only', 'Did **31 − 3 = 28** and stopped. The × 4 box must be undone too.', '2 boxes, so undo 2 times.', [
        S('Undo the last box', MC('?', *BK, mid='28', out='31'), '“31 − 3 = 28. Is 28 the input?” (No, there is 1 more box.)'),
        S('Undo × 4', BM([(7, '7', 'b')] * 4, top='28'), '“I share 28 into 4 equal parts. 28 ÷ 4 = **7**”'),
        S('Check', MC('7', *BK, mid='28', out='31'), '“7 × 4 = 28 and 28 + 3 = 31. The input is **7**.”')], ('× 3, then + 2, output 17. Input?', '5', '15'), use='a finger on the arrows'),
    W('B: 127', 'Went forward again', 'Did **31 × 4 = 124**, then **124 + 3 = 127**. But 31 is the output. We must go back.', 'Start at the output. Undo each box.', [
        S('Find 31', MC('?', *BK, out='31'), '“Is 31 going in, or coming out?” (**Coming out**)'),
        S('Undo the last box', L(31, (0, 28, '28'), (28, 31, '3')), '“Undo + 3: 31 − 3 = **28**.”'),
        S('Undo the first box', MC('7', *BK, mid='28', out='31'), '“Undo × 4: 28 ÷ 4 = 7. The input is **7**.”')], ('× 3, then + 2, output 17. Input?', '5', '53'), use='a finger on the arrows'),
    {**_q['wrong'][0], 'w': 'A: 27'}])]

# ---- substitution: they write the 6 too
_q = g5_4.D['g5-substitution'][0]
D['g5-substitution'] = [{**_q, 'a': '6; 30; 32'}, g5_4.D['g5-substitution'][1]]

# ---- formulas
D['g5-formulae'] = [g5_3.D['g5-formulae'][0], Q('c is the cost. h = 6, so c = 53', 'the cost; 53', [
    W('a) the hours', 'Mixed up c and h', 'Circled the hours. The hours are **h**. The formula works out **c**, the cost.', 'c is the cost. h is the hours.', [
        S('Read the words again', E('**h** hours', '**c** riyals'), '“The boat costs c riyals for h hours.”'),
        S('Match each letter', TB(['h', 'the hours'], ['c', 'the cost'], z=28, hi=[(1, None)]), '“What do we pay? **The cost**. That is c.”'),
        S('Use it', TB(['h', '1', '2', '6'], ['c', '13', '21', '53'], z=28), '“6 hours cost 53 riyals. **c is the cost.**”')], ('w = 4c gives the wheels for c cars. What is w?', 'the wheels', 'the cars'), use='2 word cards'),
    W('88', 'Added before multiplying', 'Did 6 + 5 = 11 first, then **8 × 11 = 88**. The 5 is added only one time.', '8h first: 8 × 6. Then + 5.', [
        S('Read 8h', E('((8h)) + 5', '((8 × 6)) + 5'), '“8h means 8 × h. The 8 goes with the **h** only.”'),
        S('Draw it', BM([(8, '8', 'b')] * 6 + [(5, '5', 'y')], top='?'), '“6 hours at 8 riyals, and **one** 5.”'),
        S('Multiply, then add', E('8 × 6 = 48', '48 + 5 = **53**'), '“Multiply first, then add 5. **c is 53**.”')], ('c = 6h + 2. Find c when h = 4.', '26', '36'), use=CNT),
    W('91', 'Put 6 next to the 8', 'Read 8h as 86: **86 + 5 = 91**. But 8h means 8 × h.', '8h is 8 times h, not 86.', [
        S('Say what 8h means', TB(['8h', '8 × h'], ['h = 6', '8 × 6'], z=30, hi=[(1, None)]), '“No sign between 8 and h means **times**.”'),
        S('Make 6 groups of 8', A(6, 8, lb=1), '“6 rows of 8. That is **48**, not 86.”'),
        S('Add 5', L(53, (0, 48, '48'), (48, 53, '5')), '“48 + 5 = 53. **c is 53**.”')], ('c = 6h + 2. Find c when h = 4.', '26', '66'), use=CNT)], short='The boat')]

# ---- 2-step equations
_q = g5_4.D['g5-solve-2-step-equations'][0]
D['g5-solve-2-step-equations'] = [Q('3b + 4 = 19: b = 5. 5c − 3 = 32: c = 7', '15; 5 and 35; 7', [
    _q['wrong'][0], _q['wrong'][1],
    W('5c = 29', 'Took 3 away again', 'Did **32 − 3 = 29**. But 3 is already taken away. To undo − 3 we add 3.', 'Undo − 3 with + 3.', [
        S('Draw the equation', BM([(32, '32', 'b'), (3, '3', 'r')], top='5c'), '“5c is the whole. 3 was taken away and 32 is left.”'),
        S('Put the 3 back', L(35, (0, 32, '32'), (32, 35, '+ 3')), '“32 + 3 = 35. So **5c = 35**.”'),
        S('Share into 5', BM([(7, '7', 'b')] * 5, top='35'), '“35 ÷ 5 = 7. So **c is 7**. Check: 5 × 7 − 3 = 32.”')], ('Solve 4n − 2 = 18.', 'n = 5', 'n = 4'), use=STRIP)])]

# ---- pairs of values
_q = g5_3.D['g5-find-pairs-of-values'][0]
D['g5-find-pairs-of-values'] = [{**_q, 'wrong': _q['wrong'][:1]}, Q('ab = 14: 1 × 14, 2 × 7, 7 × 2, 14 × 1', '1 × 14, 2 × 7, turned too', [
    W('1 × 14, 2 × 7', 'Did not turn them around', 'Found 2 pairs and stopped. But a can also be **7** or **14**.', 'Turn each pair around.', [
        S('Make 2 rows of 7', A(2, 7, lb=['a', 'b']), '“a is 2 and b is 7. 2 × 7 = 14”'),
        S('Turn it around', A(7, 2, lb=['a', 'b']), '“Now a is **7** and b is **2**. It is a new pair.”'),
        S('Write every pair', pairs_table(14, (1, 2, 7, 14)), '“**1 × 14, 2 × 7, 7 × 2, 14 × 1**. That is 4 pairs.”')], ('ab = 10. How many pairs of whole numbers are there?', '4 pairs', '2 pairs'), use='14 counters'),
    W('10 and 4', 'Added to make 14', 'Found **10 + 4 = 14**. But ab means a × b.', 'ab means a × b. Multiply to make 14.', [
        S('Read ab', E('ab = a **×** b'), '“Two letters side by side means **times**.”'),
        S('Make equal rows', A(2, 7, lb=['a', 'b']), '“14 counters in 2 equal rows of 7. 2 × 7 = 14”'),
        S('Write every pair', pairs_table(14, (1, 2, 7, 14)), '“**1 × 14, 2 × 7, 7 × 2, 14 × 1**”')], ('ab = 21. Write 1 pair.', '3 and 7, or 1 and 21', '20 and 1'), use='14 counters')], short='ab = 14')]
