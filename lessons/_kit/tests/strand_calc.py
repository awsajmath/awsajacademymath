"""Recompute every strand-test answer from the item's own numbers (strand_check.py compares the result with the key).

CALC[key] is a Python expression on the numbers the child sees (prompt, read-aloud line or the picture's numbers).
strand_check.py also checks that every number in the expression is in the prompt, the read-aloud line or the picture
expression, so a calculation cannot drift from the item. None = nothing to compute (a shape, a word, a picture match):
the key is checked by eye on the rendered key and listed as such in STRAND_ITEMS_REVIEW.md. An expression
that starts 'pic:' is evaluated in the source lesson's def module, on the picture's own data (a shape's corners, a
row of cubes).
Helpers: half(n), mean(*v), frac_add(a, b, c, d) -> 'n/d' (lowest terms), simp(n, d), rnd(n, to), r(a, b) -> 'q r m',
hm(minutes) -> 'h hour m minutes', clock_add('h:mm', minutes) -> 'h:mm', cmp(a, b) -> '<' '>' '='.
"""
from fractions import Fraction


def half(n): return n // 2
def mean(*v): return sum(v) // len(v) if sum(v) % len(v) == 0 else sum(v) / len(v)
def simp(n, d):
    f = Fraction(n, d); return f'{f.numerator}/{f.denominator}'
def frac_add(a, b, c, d):
    f = Fraction(a, b) + Fraction(c, d); return f'{f.numerator}/{f.denominator}'
def rnd(n, to): return (n + to // 2) // to * to
def r(a, b): return f'{a // b:,} r {a % b}'
def hm(m): return f'{m // 60} hour {m % 60} minutes'
def mins(t): h, m = t.split(':'); return int(h) * 60 + int(m)
def clock_add(t, m):
    x = mins(t) + m; h = (x // 60 - 1) % 12 + 1; return f'{h}:{x % 60:02d}'
def cmp(a, b): return '<' if a < b else '>' if a > b else '='
def more(a, b, wa, wb): return wa if a > b else wb       # which of two named sets has more
def odd_even(n): return 'Even' if n % 2 == 0 else 'Odd'
def mult3(*ns): return [n for n in ns if n % 3 == 0]
def rounds_to(target, *ns): return [n for n in ns if rnd(n, 10) == target]


CALC = {
    # Multiplication, Division, Operations
    'MDOPKA1': '4', 'MDOPKA2': '6 // 2', 'MDOPKA3': '2 + 2', 'MDOPKB1': '6', 'MDOPKB2': '4 // 2', 'MDOPKB3': '4 + 4',
    'MDOKA1': '40 + 10', 'MDOKA2': '4 * 10', 'MDOKA3': '6 + 6', 'MDOKB1': '20 + 10', 'MDOKB2': '5 * 10', 'MDOKB3': '3 + 3',
    'MDOG1A1': "'Yes' if 5 == 2 else 'No'", 'MDOG1A2': '8 + 8', 'MDOG1A3': 'half(12)',
    'MDOG1B1': "'Yes' if 3 == 3 else 'No'", 'MDOG1B2': '7 + 7', 'MDOG1B3': 'half(18)',
    'MDOG2A1': 'odd_even(14)', 'MDOG2A2': '3 * 4', 'MDOG2A3': '13 * 10', 'MDOG2B1': 'odd_even(13)', 'MDOG2B2': '5 * 4', 'MDOG2B3': '21 * 10',
    'MDOG3A1': 'mult3(10, 24, 28)[0]', 'MDOG3A2': '49 // 7', 'MDOG3A3': '4 * 7 - 5',
    'MDOG3B1': 'mult3(16, 21, 25)[0]', 'MDOG3B2': '54 // 9', 'MDOG3B3': '3 * 8 - 6',
    'MDOG4A1': '4 * 3 * 10', 'MDOG4A2': '2316 * 3', 'MDOG4A3': 'r(437, 3)',
    'MDOG4B1': '6 * 5 * 10', 'MDOG4B2': '1427 * 4', 'MDOG4B3': 'r(586, 4)',
    'MDOG5A1': '24 * 15', 'MDOG5A2': '864 // 12', 'MDOG5A3': '3 + 4 * (6 - 2)',
    'MDOG5B1': '32 * 14', 'MDOG5B2': '756 // 18', 'MDOG5B3': '(5 + 3) * 2 - 4',
    # Counting and Place Value
    'CPVPKA1': "more(2, 5, 'top', 'bottom')", 'CPVPKB1': "more(5, 1, 'top', 'bottom')", 'CPVPKA2': '7', 'CPVPKB2': '8',
    'CPVPKA3': '4 + 1', 'CPVPKB3': '3 + 1',
    'CPVKA1': '7 - 1', 'CPVKB1': '6 - 1', 'CPVKA2': '10 + 5', 'CPVKB2': '10 + 3', 'CPVKA3': 'min(14, 19)', 'CPVKB3': 'min(17, 12)',
    'CPVG1A1': '40 + 10', 'CPVG1B1': '70 + 10', 'CPVG1A2': '5 * 10 + 6', 'CPVG1B2': '6 * 10 + 2', 'CPVG1A3': 'cmp(63, 36)', 'CPVG1B3': 'cmp(29, 41)',
    'CPVG2A1': '36 - 30', 'CPVG2B1': '54 - 50', 'CPVG2A2': '7 * 100 + 0 * 10 + 4', 'CPVG2B2': '6 * 100 + 4 * 10 + 0',
    'CPVG2A3': '452 + 100', 'CPVG2B3': '627 + 100',
    'CPVG3A1': '3 * 100 + 5 * 10 + 2', 'CPVG3B1': '6 * 100 + 2 * 10 + 8', 'CPVG3A2': 'rnd(640, 100)', 'CPVG3B2': 'rnd(370, 100)',
    'CPVG3A3': 'rounds_to(560, 554, 555, 566)[0]', 'CPVG3B3': 'rounds_to(430, 424, 425, 436)[0]',
    'CPVG4A1': '73000', 'CPVG4B1': '26000', 'CPVG4A2': 'rnd(6712, 1000)', 'CPVG4B2': 'rnd(3481, 1000)',
    'CPVG4A3': '53742 + 10000', 'CPVG4B3': '46219 + 10000',
    'CPVG5A1': '7 * 10000', 'CPVG5B1': '6 * 10000', 'CPVG5A2': 'cmp(385214, 385124)', 'CPVG5B2': 'cmp(602731, 620371)',
    'CPVG5A3': '163 * 100', 'CPVG5B3': '52 * 1000',
    # Addition and Subtraction
    'ADDPKA1': '5', 'ADDPKA2': '6 + 2', 'ADDPKA3': '7 - 2', 'ADDPKB1': '8', 'ADDPKB2': '3 + 4', 'ADDPKB3': '9 - 3',
    'ADDKA1': '3 + 2', 'ADDKA2': '10 - 3', 'ADDKA3': '8 - 6', 'ADDKB1': '5 + 2', 'ADDKB2': '10 - 6', 'ADDKB3': '9 - 6',
    'ADDG1A1': '9 - 4', 'ADDG1A2': '39 + 25', 'ADDG1A3': '16 - 9', 'ADDG1B1': '10 - 6', 'ADDG1B2': '47 + 36', 'ADDG1B3': '14 - 6',
    'ADDG2A1': '20 + 50 + 10', 'ADDG2A2': '256 + 137', 'ADDG2A3': '374 - 46', 'ADDG2B1': '60 + 10 + 20', 'ADDG2B2': '418 + 265', 'ADDG2B3': '471 - 38',
    'ADDG3A1': '50 + 30', 'ADDG3A2': '704 - 358', 'ADDG3A3': "'makes sense' if rnd(487, 100) + rnd(312, 100) == rnd(699, 100) else 'does not make sense'",
    'ADDG3B1': '40 + 50', 'ADDG3B2': '803 - 476', 'ADDG3B3': "'makes sense' if rnd(296, 100) + rnd(405, 100) == rnd(601, 100) else 'does not make sense'",
    'ADDG4A1': '476 + 358', 'ADDG4A2': '6203 - 2748', 'ADDG4A3': '1250 - 380 - 415',
    'ADDG4B1': '587 + 265', 'ADDG4B2': '7042 - 3586', 'ADDG4B3': '2340 - 1125 - 460',
    'ADDG5A1': '3648 + 2795', 'ADDG5A2': '14375 + 8650 - 16000', 'ADDG5A3': "f'{4.5 - 1.275:.3f}'",
    'ADDG5B1': '5476 + 1858', 'ADDG5B2': '11860 + 9540 - 13500', 'ADDG5B3': "f'{7.3 - 2.648:.3f}'",
    # Fractions, Decimals and Percentages
    'FDPPKA1': '6', 'FDPPKA2': '12 // 2', 'FDPPKA3': "'Yes' if 4 == 1 else 'No'", 'FDPPKB1': '7', 'FDPPKB2': '12 // 3', 'FDPPKB3': "'Yes' if 4 == 4 else 'No'",
    'FDPKA1': None, 'FDPKA2': 'half(10)', 'FDPKA3': None, 'FDPKB1': None, 'FDPKB2': 'half(8)', 'FDPKB3': None,
    'FDPG1A1': "'Yes' if len({3, 1, 2, 1}) == 1 else 'No'", 'FDPG1A2': "simp(1, 4)", 'FDPG1A3': '4 * 4',
    'FDPG1B1': "'Yes' if len({1, 1, 1, 1}) == 1 else 'No'", 'FDPG1B2': "simp(1, 3)", 'FDPG1B3': '4 * 6',
    'FDPG2A1': None, 'FDPG2A2': '3 - 2', 'FDPG2A3': '4 * 5', 'FDPG2B1': None, 'FDPG2B2': '4 - 3', 'FDPG2B3': '3 * 6',
    'FDPG3A1': '5', 'FDPG3A2': '1 * 10 // 2', 'FDPG3A3': "simp(5, 3)", 'FDPG3B1': '8', 'FDPG3B2': '2 * 15 // 3', 'FDPG3B3': "simp(7, 4)",
    'FDPG4A1': '4 * 15 // 5', 'FDPG4A2': 'frac_add(5, 8, 6, 8)', 'FDPG4A3': 'max(0.6, 0.58)',
    'FDPG4B1': '3 * 21 // 7', 'FDPG4B2': 'frac_add(5, 7, 6, 7)', 'FDPG4B3': 'max(0.73, 0.7)',
    'FDPG5A1': 'simp(6, 8)', 'FDPG5A2': 'frac_add(1, 3, 1, 5)', 'FDPG5A3': "f'{36.5 / 10 ** 2:.3f}'",
    'FDPG5B1': 'simp(4, 6)', 'FDPG5B2': 'frac_add(2, 3, 1, 4)', 'FDPG5B3': "f'{82.4 / 10 ** 2:.3f}'",
    # Measurement
    'MEAPKA1': "more(140, 60, 'B', 'A')", 'MEAPKA2': None, 'MEAPKA3': "'ABC'[[280, 360, 200].index(max(280, 360, 200))]",
    'MEAPKB1': "'AB'[[140, 60].index(min(140, 60))]", 'MEAPKB2': None, 'MEAPKB3': "'ABC'[[5, 3, 8].index(max(5, 3, 8))]",
    'MEAKA1': '4', 'MEAKA2': "more(8, 5, 'B', 'A')", 'MEAKA3': "more(6, 3, 'B', 'A')",
    'MEAKB1': '9', 'MEAKB2': "more(9, 6, 'A', 'B')", 'MEAKB3': "more(5, 2, 'A', 'B')",
    'MEAG1A1': '9', 'MEAG1A2': "'4:30'", 'MEAG1A3': "', '.join(sorted('ABC', key=lambda c: -[5, 9, 7]['ABC'.index(c)]))",
    'MEAG1B1': '8', 'MEAG1B2': "'7:30'", 'MEAG1B3': "', '.join(sorted('ABC', key=lambda c: -[8, 4, 6]['ABC'.index(c)]))",
    'MEAG2A1': 'round(5.8)', 'MEAG2A2': '63 - 38', 'MEAG2A3': "f'{5 + 1} QR {50 + 25 + 10} dh'",
    'MEAG2B1': 'round(8.3)', 'MEAG2B2': '82 - 45', 'MEAG2B3': "f'{10 + 1 + 1} QR {25 + 25 + 5} dh'",
    'MEAG3A1': "'8:35'", 'MEAG3A2': "clock_add('2:45', 35) + ' p.m.'", 'MEAG3A3': '2 * (8 + 5)',
    'MEAG3B1': "'11:50'", 'MEAG3B2': "clock_add('4:35', 40) + ' p.m.'", 'MEAG3B3': '2 * (12 + 5)',
    'MEAG4A1': '5 * 4', 'MEAG4A2': '3 * 1000 + 450', 'MEAG4A3': '3 * 7 + 6 * 3',
    'MEAG4B1': '7 * 3', 'MEAG4B2': '2 * 1000 + 650', 'MEAG4B3': '4 * 6 + 5 * 4',
    'MEAG5A1': '4 * 2 * 2', 'MEAG5A2': '7 * 2 * 3', 'MEAG5A3': '3600 / 1000',
    'MEAG5B1': '4 * 2 * 3', 'MEAG5B2': '6 * 2 * 4', 'MEAG5B3': '5200 / 1000',
    # Geometry
    'GEOPKA1': None, 'GEOPKA2': None, 'GEOPKA3': None, 'GEOPKB1': None, 'GEOPKB2': None, 'GEOPKB3': None,
    'GEOKA1': None, 'GEOKA2': None, 'GEOKA3': None, 'GEOKB1': None, 'GEOKB2': None, 'GEOKB3': None,
    'GEOG1A1': 'pic:len(HOUSE)', 'GEOG1A2': None, 'GEOG1A3': None, 'GEOG1B1': 'pic:len(C_HEX)', 'GEOG1B2': None, 'GEOG1B3': None,
    'GEOG2A1': None, 'GEOG2A2': '3 * 1 * 3', 'GEOG2A3': "'greater than a right angle' if 120 > 90 else 'smaller than a right angle'",
    'GEOG2B1': None, 'GEOG2B2': '5 * 1 * 2', 'GEOG2B3': "'greater than a right angle' if 45 > 90 else 'smaller than a right angle'",
    'GEOG3A1': None, 'GEOG3A2': None, 'GEOG3A3': "'scalene' if len({8, 6, 5}) == len([8, 6, 5]) else 'isosceles'",
    'GEOG3B1': None, 'GEOG3B2': None, 'GEOG3B3': "'scalene' if len({9, 6, 4}) == len([9, 6, 4]) else 'isosceles'",
    'GEOG4A1': "'obtuse' if 115 > 90 else 'acute'", 'GEOG4A2': '120 - 45', 'GEOG4A3': None,
    'GEOG4B1': "'obtuse' if 65 > 90 else 'acute'", 'GEOG4B2': '135 - 50', 'GEOG4B3': None,
    'GEOG5A1': None, 'GEOG5A2': '180 - 48 - 72', 'GEOG5A3': "f'({1}, {4})'",
    'GEOG5B1': None, 'GEOG5B2': '180 - 35 - 80', 'GEOG5B3': "f'({2}, {5})'",
    # Statistics and Data
    'STAPKA1': None, 'STAPKA2': None, 'STAPKA3': "more(3, 5, 'balls', 'beanbags')",
    'STAPKB1': None, 'STAPKB2': None, 'STAPKB3': "more(5, 3, 'mugs', 'spoons')",
    'STAKA1': None, 'STAKA2': 'pic:[R, Y, R, R, Y, R, Y, R, R, Y].count(R)', 'STAKA3': "more(7, 4, 'A', 'B')", 'STAKB1': None, 'STAKB2': 'pic:[Y, R, Y, Y, Y, R, Y, Y, R, Y].count(Y)', 'STAKB3': "more(3, 6, 'A', 'B')",
    'STAG1A1': '6', 'STAG1A2': '8', 'STAG1A3': '7 - 4', 'STAG1B1': '8', 'STAG1B2': '12', 'STAG1B3': '9 - 4',
    'STAG2A1': '17', 'STAG2A2': '11', 'STAG2A3': '9 + 5', 'STAG2B1': '14', 'STAG2B2': '7', 'STAG2B3': '6 + 9',
    'STAG3A1': '10', 'STAG3A2': '11', 'STAG3A3': '18 - 7', 'STAG3B1': '8', 'STAG3B2': '5', 'STAG3B3': '16 - 9',
    'STAG4A1': '13', 'STAG4A2': '3 * 8 + 2 * 5', 'STAG4A3': "hm(mins('09:20') - mins('07:45'))",
    'STAG4B1': '8', 'STAG4B2': '2 * 7 + 3 * 6', 'STAG4B3': "hm(mins('11:15') - mins('09:50'))",
    'STAG5A1': "f'({4}, {3})'", 'STAG5A2': '15 - 6', 'STAG5A3': 'mean(8, 3, 7)',
    'STAG5B1': "f'({5}, {4})'", 'STAG5B2': '10 - 3', 'STAG5B3': 'mean(5, 9, 7)',
}
