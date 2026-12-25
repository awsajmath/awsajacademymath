"""Text faults found by reading 35 lessons from start to finish (final audit, 23 Dec), fixed in the published pages.

    python3 lessons/_kit/final_audit_fixes.py [--check]
Each line: lesson ('*' = every lesson), what was written (regex), what it says now. Runs again after a merge without harm.
"""
import glob, os, re, sys
from multiprocessing import Pool
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CNT = 'pk-verbal-counting-beyond-20'
FIX = [
 # Grade 1
 ('g1-compose-and-recompose-shapes', r'Show 2 trapezoids joined at the short sides\. “Is it a hexagon\? How do you know\?” \(No: join the long sides\.\)', 'Show 2 squares joined side by side. “Is it a square? How do you know?” (No: 2 sides are long and 2 are short. It is a rectangle.)'),
 ('g1-mixed-addition-and-subtraction', r'“More than: add\.”', '“Green has the 34 and 17 more. The green bar is longer, so add.”'),
 ('g1-mixed-addition-and-subtraction', r'Less than: subtract\. More than: add\. One clue at a time\.', 'One clue at a time. Who has less? Who has more?'),
 ('g1-mixed-addition-and-subtraction', r'\*Less\* subtract, \*more\* add\.', '*Noor* has less than Sara. *Huda* has more than Noor.'),
 ('g1-equal-and-unequal-parts', r'The last part has 2 squares\. The others have 1\. Not the same size\.', 'The last part is bigger than the others. Not the same size.'),
 ('g1-equal-and-unequal-parts', r'Each part has the same number of squares: equal\.', 'Fold it on the line. The 2 parts fit: equal.'),
 ('g1-equal-and-unequal-parts', r'1, 3 and 2 squares: not the same size\.', 'One part is small and one is big: not the same size.'),
 ('g1-equal-and-unequal-parts', r'3, 1 and 2 squares are not the same size\.', 'One part is big and one is small. They are not the same size.'),
 # Grade 2
 ('g2-solve-two-step-word-problems-identifying-both-operations', r'Step 2 starts from that new number', 'Step 2 uses that new number'),
 ('g2-solve-two-step-word-problems-identifying-both-operations', r'Step 2 starts from that number', 'Step 2 uses that number'),
 ('g2-solve-two-step-word-problems-identifying-both-operations', r'Step 2 starts / from that number', 'Step 2 uses / that number'),
 ('g2-solve-two-step-word-problems-identifying-both-operations', r'[Ss]tep 2 starts with the step 1 answer', 'Step 2 uses the step 1 answer'),
 ('g2-solve-two-step-word-problems-identifying-both-operations', r'The step 1 answer goes in the first box of step 2', 'Write the step 1 answer in the empty box of step 2'),
 # Grade 3
 ('g3-draw-scaled-picture-and-bar-graphs', r'Stops at the fourth square from 1 in 1s', 'Counts lines, not the numbers, and stops at 4'),
 ('g3-multiply-by-1-and-0', r'1 lot of 8 = 8', '1 group of 8 = 8'),
 # Grade 4
 ('g4-follow-a-given-rule-to-extend-a-number-pattern', r'Check: the jump is the same every time\.', 'Check: each number follows the rule.'),
 ('g4-add-whole-numbers-with-more-than-four-digits', r'In total means add\.', 'We join 2 parts to find the total, so we add.'),
 ('g4-add-whole-numbers-with-more-than-four-digits', r'Total means add: ', 'We join 2 parts, so we add: '),
 ('g4-follow-a-given-rule-to-extend-a-number-pattern', r'Put QR 6 in coins down each week', 'Put down QR 6 in notes each week'),
 # Grade 5
 ('g5-line-graphs', r'Put the ruler flat across from 11 on the side axis', 'Put the ruler flat across from 15 on the side axis'),
 ('g5-line-graphs', r'Draw a dashed line across from 11 to the blue line', 'Draw a dashed line across from 15 to the blue line'),
 # Kindergarten, PK4
 ('k-before-and-after', r'Point to brush teeth\. It has the sun\.</li><li>Point to bed\. It has the moon\.', 'Point to brush teeth. Point to bed. Both have the moon.</li><li>Ask: which do you do first?'),
 ('k-add-by-counting-on-within-20', r'cars park in a parking lot', 'cars park in a parking lot'),
 ('pk-take-away', r'so the empty boxes show what went\.', 'so the counters that are left show how many are left.'),
 ('pk-take-away', r'“The empty boxes show what went\. First 9', '“Count the counters that are left. First 9'),
 ('pk-take-away', r'“The \*empty boxes\* / show what went\.', '“Count the counters / that *are left*.'),
 ('pk-take-away', r'9 real counters \(or counters\)', '9 counters'),
 (CNT, r'\beach (crab|shell|star|fish|car|bee|ball|duck|boat|leaf|bird)s\b', r'each \1'),
 ('pk-explore-sharing', r'Compare the plates\. Circle yes if it is fair\.', 'Compare the plates. Is it fair? Circle yes or no.'),
 ('g5-convert-metric-measures', r'Hold walk 1 km on the school track \(about 2 laps\) and a meter stick\.', 'Walk 1 km on the school track (about 2 laps). Then look at a meter stick.'),
 ('g5-convert-metric-measures', r'1 km holds 1,000 m: count along or fill to see it\.', '1 km is 1,000 m: 1,000 meter sticks end to end.'),
 # every lesson
 ('*', r'(\d+ tens? and|\d+ tens?,|\bis\b|\band\b) 1 ones(?=[\s.,;:<”’&])', r'\1 1 one'),
 ('*', r'“1 ones\b|(?<=[.!?] )1 ones is\b', '1 one is'),
 ('*', r'\bTrace round\b', 'Trace around'), ('*', r'\btrace round\b', 'trace around'),
 ('*', r'\bRub out\b', 'Erase'), ('*', r'\brub out\b', 'erase'),
 ('*', r'\b(\d+ lot|\d+ lots) of (?=\d)', lambda m: m[1].replace('lot', 'group') + ' of '),
 # lots of / lot of -> groups of / group of (Tim, 11 Dec: swap 'lots of' everywhere); "a lot of" is plain English and stays
 ('*', r'(?<![Aa] )\b(L|l)ot(s?)((?:</?\w+[^>]*>)*) of\b', lambda m: ('G' if m[1] == 'L' else 'g') + 'roup' + m[2] + m[3] + ' of'),
 ('*', r'\b(\d+) lots\b(?! of)', r'\1 groups'), ('*', r'\b(1|one)( more)? lot\b(?! of)', r'\1\2 group'),
 ('*', r'\b(the same|one) colour\b', r'\1 color'), ('*', r'\bcoloured\b', 'colored'),
 ('*', r' The site lists no EE for this standard(?:; it refers to [^<.]*(?:\.[A-Z0-9]+[^<.]*)*)?\.', ''),
 ('*', r'<h5>More ideas</h5><p>Use only after the exit ticket, to reteach\.</p>', ''),
]
# "keep counting past 20" on a picture with 20 or fewer (PK4 counting)
PAST = re.compile(r'<li>Keep counting past 20: twenty-one, twenty-two \.\.\.</li>(<li>Stop at the last one: (\d+)\.</li>)')
EQ = re.compile(r'(\d+) is equal to \1\.” Say it, then write =\.</p><h5>More ideas</h5><p>Make the sign with 2 straws: open it toward the taller tower\.')
# "run the instructional assistant pre-teach (...)": no such page: teachers cannot find it, and may have no assistant
PRE = re.compile(r'(?:[Rr]un|[Dd]o|[Uu]se) the (?:WR )?(?:instructional assistant|TA) pre-teach(?: first)?(?P<x> \([^)<]{3,160}\)| (?:with|on) (?:[^.<]|\.(?=\d)){3,120}?(?=\.|<| first| before)| table games)?(?P<b> first)?')
IA = r'(?:the )?(?:WRM? )?(?:[Ii]nstructional assistant|TA) pre-teach'
PRE2 = [
 (r' \((?:WRM )?' + IA + r'\)', ''),
 (r'\((?:WRM )?' + IA + r': ', '(for example: '),
 (r'Run the WRM ' + r'(?:[Ii]nstructional assistant|TA) pre-teach: ', 'Teach this first: '),
 (r'run the whole TA pre-teach first: ', 'stop and teach this first: '),
 (r'stay on ' + IA + r': ', 'stay with real objects: '),
 (r'Play ' + IA + r' game', 'Play this game'),
 (r', as in ' + IA + r'\)', ')'), (r' \(as ' + IA + r' does\)', ''), (r'\(' + IA + r' eggs: ', '(the eggs story: '),
 (r'recap with ' + IA + r' and a shaded', 'recap with a shaded'),
 (r're-teach with ' + IA + r' first', 're-teach with real objects first'),
 (r'This is ' + IA + r' picture: use', 'Use'),
 (r'The WR ' + r'(?:[Ii]nstructional assistant|TA) pre-teach' + r' is essential: give', 'Do this first: give'),
 (r'need ' + IA + r'(?: page)?(?= tomorrow|\.)', 'need more practice with real objects'),
 (r'(?<=[.!?] )' + IA + r': ', 'Teach this first: '),
 (r'on ' + IA + r' number line', 'on a number line'),
 (r'(?i)\bstop(?::|\.) stop and ', lambda m: m[0][0] + 'top and '),
 (r'practice it with real objects first part-whole model', 'practice it with a part-whole model first'),
 (r'practice it with real objects first (“[^”<]+”)', r'play \1 first'),
]


def pre(m):
    cap = m[0][0].isupper(); x = m['x'] or ''
    if x.startswith(' ('): s = 'stop and teach this first: ' + x[2:-1]
    elif x == ' table games': s = 'stop and play table games first'
    elif x: s = 'stop and practice it' + x + (' first' if m['b'] or not m.string[m.end():m.end() + 7] == ' before' else '')
    else: s = 'stop and practice it with real objects' + ('' if m.string[m.end():m.end() + 7] == ' before' else ' first')
    return s[0].upper() + s[1:] if cap else s


def fix(slug, t):
    if slug == CNT: t = PAST.sub(lambda m: m[0] if int(m[2]) > 20 else '<li>Go to the next row. Keep counting.</li>' + m[1], t)
    if slug == 'k-less-than-greater-than-equal-to':
        t = EQ.sub(lambda m: m[0].replace('open it toward the taller tower', 'the towers are the same, so put the straws side by side: ='), t)
    t = PRE.sub(pre, t)
    for a, b in PRE2: t = re.sub(a, b, t)
    for s, a, b in FIX:
        if s in ('*', slug): t = re.sub(a, b, t)
    return t


def one(f):
    t = open(f, encoding='utf-8', newline='').read()
    n = fix(os.path.basename(os.path.dirname(f)), t)
    return f, n if n != t else None


def main(write=True):
    fs = [f for f in sorted(glob.glob(os.path.join(ROOT, 'lessons', '*', '*.html'))) if os.path.exists(os.path.join(os.path.dirname(f), 'sheet.html'))]
    out = []
    with Pool() as p:
        for f, n in p.imap(one, fs, 20):
            if n is None: continue
            out.append(os.path.relpath(f, ROOT))
            if write: open(f, 'w', encoding='utf-8', newline='').write(n)
    return out


if __name__ == '__main__':
    o = main('--check' not in sys.argv); print(*[x for x in o if not x.endswith('index.html')], sep='\n'); print(len(o), 'pages', file=sys.stderr)
    sys.exit(1 if o and '--check' in sys.argv else 0)
