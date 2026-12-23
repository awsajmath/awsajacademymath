"""The order Mastery Practice is made in, and what is left. python3 order.py [batch number] lists the lessons of a batch."""
import re, json, os, sys
D = os.path.dirname(os.path.abspath(__file__)); L = os.path.join(D, '..', '..')
S = sorted(d for d in os.listdir(L) if re.match(r'(pk|k|g[1-5])-', d))
done = set(json.load(open(os.path.join(L, 'mastery', 'list.json'))))
PIC = (r'shape|[23]-?d-(?!ecimal)|angle(?!d)|symmetr|coordinate|quadrant|translat|reflect|rotat|turn|position|polygon|quadrilateral|triangle|circle|parallel|horizontal|nets|cuboid|volume-count|cubic'
       r'|chart|graph|plot|pictogram|diagram|table(?!s)|tally|timetable|line-segments|squares$|recognise-a|find-a-(half|quarter|third)|equal-part|equal-area|unequal|subitis|sort|pattern(?!s-on)|compare-(mass|cap|len|vol|obj|area|size|height|group|circ)|measure-(?!ment-w)'
       r'|o-clock|tell-the?-?t|tell-time|quarter-past|read-time|clock|coins|notes|count-money|describe|draw|scale|map|temperature|perimeter-on|what-is|count-sq|understand-the-whole|find-the-whole|three-quarters|parts-and-whole|arrays|time-to|day|month|estimate-(area|cap|vol)|heavier|full-and')
B = [(3, 'Grades 3 to 5: times tables, multiply and divide', r'^g[345].*(times-table|multipl|divi|factor|prime|square-num|cube-num|square-and-cube|power|related-facts|consolid)(?!.*fraction)(?!.*decimal)'),
     (2, 'Grades 3 to 5: fractions, decimals and percentages', r'^g[345].*(fraction|mixed-num|decimal|tenth|hundredth|thousandth|percent|complements|numerator|denominator|within-1|beyond-1|integer-by|whole-amounts)'),
     (4, 'Grades 3 to 5: place value, rounding, money, measures, ratio and algebra', r'^g[345]'),
     (5, 'Grades 1 and 2: number, add, subtract, multiply, divide, fractions, money, measures', r'^g[12]'),
     (6, 'Kindergarten number', r'^k-')]
G = {1: [s for s in S if s in done]}
for s in S:
    if s in done: continue
    if s.startswith('pk-'): n = 8
    elif re.search(PIC, s) and not re.search(r'times-table|patterns-on|multiplicative|fraction-of|adding|add-|multiply-a|percentages$|scaling|decimal-seq', s): n = 7
    else: n = next(b[0] for b in B if re.search(b[2], s))
    G.setdefault(n, []).append(s)
N = {1: 'Made: 6 samples and Grade 3 and 4 columns', 7: 'Pictures are the question: shapes, graphs, clocks, coins, measuring', 8: 'Pre-K', **{b[0]: b[1] for b in B}}
if len(sys.argv) > 1: print('\n'.join(G[int(sys.argv[1])]))
else:
    for n in sorted(G): print(n, len(G[n]), N[n])
