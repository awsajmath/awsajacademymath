"""Warm-up wording templates across all Kindergarten lessons (pictures, choice values, digits and number words masked)."""
import sys, os, re, collections, io, contextlib
sys.path.insert(0, '/home/claude/awsajacademymath/lessons/_kit'); os.chdir('/home/claude/awsajacademymath/lessons/_kit')
with contextlib.redirect_stdout(io.StringIO()): import lessons
NEW = {"K_Compare_numbers_to_20","K_Order_numbers_to_20","K_Count_from_20_to_50","K_20_30_40_and_50","K_The_number_line_to_50","K_Estimate_on_a_number_line_to_50"}
W = r'\b(zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty)\b'
def tmpl(q):
    q = re.sub(r'<svg.*</svg>', ' [pic] ', q, flags=re.S)
    q = re.sub(r'<span class="ch">[^<]*</span>', '', q)
    q = re.sub(r'<[^>]+>', ' ', q); q = re.sub(r'\d+', '#', q); q = re.sub(W, 'N', q, flags=re.I)
    return re.sub(r'\s+', ' ', q).strip()
c = collections.defaultdict(list)
for L in lessons.LESSONS:
    if L.get('grade') != 'Kindergarten': continue
    for i, r in enumerate(L['warm']):
        for s in ('low', 'high'):
            c[tmpl(r[s]['q'])].append(('*' if L['id'] in NEW else '') + L['id'][2:] + f' W{i+1}{s[0]}')
bad = 0
for k, v in sorted(c.items(), key=lambda x: -len(x[1])):
    flag = len(v) > 3 and any(x.startswith('*') for x in v)
    bad += flag
    if 'all' in sys.argv or flag: print(('!! ' if flag else '   ') + f'{len(v)} {k!r}', v)
print('templates over 3 that include a new lesson:', bad)
