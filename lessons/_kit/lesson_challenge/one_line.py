"""Keep each line of a challenge problem on one line on the slide (the slide then makes it a little smaller).
  python3 one_line.py LIST     LIST has one "slug y" or "slug e" on each line (more words after it are ignored)
Marks the problem in data/ ("one_line": true, used by build.slide_body) and changes the built slide."""
import glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); LES = os.path.dirname(os.path.dirname(HERE)); OPEN = '<span style="white-space:nowrap">'
want = {tuple(l.split()[:2]) for l in open(sys.argv[1]) if re.match(r'\S+ [ye]\b', l)}
import build as B
for f in glob.glob(os.path.join(HERE, 'data', '*.json')):
    t = open(f).read(); J = json.loads(t); n = 0
    if not isinstance(J, dict): continue
    for s, k in sorted(want):
        d = (J.get(s) or {}).get(k)
        if not isinstance(d, dict) or 'lines' not in d: continue
        n += 1; d['one_line'] = True; page = os.path.join(LES, s, 'index.html'); h = open(page).read(); p = B.esc(d['p'])
        m = re.search(r'<div class="prompt">[★ ]*' + re.escape(p) + r'</div>(?:(?!<div class="prompt">).)*?<div class="frame(?: huge)?">((?:(?!</div>).)*)</div>', h, re.S)
        if not m: print('not found on the slide:', s, k); continue
        new = B.one_line(d, m[1])
        if new != m[1]: open(page, 'w').write(h[:m.start(1)] + new + h[m.end(1):])
    if n: open(f, 'w').write(json.dumps(J, ensure_ascii=False, indent=1) + ('\n' if t.endswith('\n') else ''))
print(len(want), 'problems')
