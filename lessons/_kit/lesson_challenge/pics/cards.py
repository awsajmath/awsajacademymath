"""Card problems with no answer line: the right cards are ringed or colored (see ../lc_draw.py)"""
from lc_draw import *
P = {}
for key, a, right, how in [
    ('k-find-a-quarter-of-a-quantity.e', ['8', '10', '12', '14', '16'], ['8', '12', '16'], pick),
    ('k-make-doubles.e', ['4', '5', '7', '10', '14'], ['4', '10', '14'], pick),
    ('k-make-equal-groups-grouping.e', ['6', '7', '8', '9', '10'], ['6', '8', '10'], pick),
    ('k-recognise-numbers-as-words.e', ['two', 'eight', 'five', 'ten', 'four'], ['two', 'five', 'four'], pick),
    ('pk-bonds-to-10-2-parts.y', ['3', '9', '4', '7', '1', '6'], ['3', '7'], color),
    ('pk-build-numbers-beyond-10-10-13.y', ['12', '3', '10', '13', '8', '11'], ['12', '13'], color),
    ('pk-build-numbers-beyond-10-14-20.e', ['17', '14', '18', '15', '19', '16'], ['17', '18'], color),
    ('pk-continue-patterns-beyond-10-10-13.y', ['12', '9', '13', '11', '10'], ['10', '11', '12'], color),
    ('pk-continue-patterns-beyond-10-14-20.e', ['18', '15', '20', '17', '16', '19'], ['17', '18', '19'], color),
    ('pk-double-to-8-make-a-double.e', ['3', '4', '2', '7', '8', '5', '6'], ['2', '4', '6', '8'], color),
    ('pk-doubles-to-10-find-a-double.e', ['5', '8', '3', '10', '6', '4'], ['4', '8'], color),
    ('pk-even-and-odd-sharing.e', ['7', '4', '9', '6', '5', '8'], ['4', '6', '8'], color),
]: P[key] = lambda a=a, r=right, how=how: how(a, *r)

