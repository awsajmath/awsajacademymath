"""Replace only the How to do it list of named problems (guideSlides blocks + guideProblems[q].html).
Usage: apply_howto.py plan.json out_changed.json [--write]"""
import sys, json, re, html, hashlib
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import students_say as SS
plan = json.load(open(sys.argv[1])); write = '--write' in sys.argv
FR = re.compile(r'(?<![\d,./])(\d+)/(\d+)(?![\d/])')
def li(t):
    t = html.escape(t, quote=False)
    return FR.sub(lambda m: '<span class="sfrac"><span class="fn">%s</span><span class="fd">%s</span></span>' % (m.group(1), m.group(2)), t)
def newlist(steps): return '<ol>' + ''.join('<li>%s</li>' % li(s) for s in steps) + '</ol>'
HOW = re.compile(r'(<h4>How to do it</h4>\s*)(<ol>.*?</ol>|<p>.*?</p>)', re.S)
out = []; bad = []
by = {}
for e in plan: by.setdefault(e['slug'], []).append(e)
for slug, es in by.items():
    p, t, j, n, gs = SS.load(slug)
    gpos = SS.field(t, 'guideProblems'); gp = gpos[2]
    gs = list(gs)
    for e in es:
        g = gp.get(e['q']) or {}
        oldh = g.get('html', '')
        m = HOW.search(oldh)
        if not m: bad.append((slug, e['q'], 'no howto in guideProblems')); continue
        oldkey = SS.key(oldh); nl = newlist(e['new_steps'])
        newh = oldh[:m.start(2)] + nl + oldh[m.end(2):]
        newkey = SS.key(newh)
        slides = []
        for si, s in enumerate(gs):
            if not s: continue
            parts = []; last = 0; changed = False
            for a, b, blk in SS.blocks(s):
                if SS.key(blk) == oldkey:
                    mm = HOW.search(blk)
                    if mm:
                        blk2 = blk[:mm.start(2)] + nl + blk[mm.end(2):]
                        parts.append(s[last:a] + blk2); last = b; changed = True; continue
                parts.append(s[last:b]); last = b
            if changed: gs[si] = ''.join(parts) + s[last:]; slides.append(si + 1)
        if not slides: bad.append((slug, e['q'], 'no slide block with old key'))
        g['html'] = newh
        out.append({'slug': slug, 'q': e['q'], 'slides': slides, 'old_key': oldkey, 'new_key': newkey,
                    'old_steps': e['old_steps'], 'new_steps': e['new_steps']})
    if write:
        # write guideProblems first (later in file?) handle by position order
        _, t2, j2, n2, _ = SS.load(slug)
        f1 = SS.field(t2, 'guideSlides'); f2 = SS.field(t2, 'guideProblems')
        reps = sorted([(f1[0], f1[1], json.dumps(gs, ensure_ascii=False)), (f2[0], f2[1], json.dumps(gp, ensure_ascii=False))], reverse=True)
        for a, b, v in reps: t2 = t2[:a] + v + t2[b:]
        open(p, 'w', encoding='utf-8').write(t2)
json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(out), 'changed;', len(bad), 'problems:', bad)
