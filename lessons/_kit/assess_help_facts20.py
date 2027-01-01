#!/usr/bin/env python3
"""Help on assessments (build_assess_help.py) for the questions that come from a lesson written with defs/_facts20.py.

Such a question is the lesson's own problem made again with new numbers (rec["remake"]), so its Guide card, Best tools and
written Steps are made here from the same record: the numbers always match. Run it after a unit test or a quiz with new
questions is printed, then build_assess_help.py.

  python3 lessons/_kit/assess_help_facts20.py            add the missing entries to assess_help/own-g1.json, own-g2.json
  python3 lessons/_kit/assess_help_facts20.py --check    only list them"""
import html as H, json, os, random, re, subprocess, sys
B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, B)
import build_assess_help as A
KEY = {'You Do': 'youdo', 'Exit ticket': 'exit'}
num = lambda s: [int(x) for x in re.findall(r'\d+', s)]
svgtxt = lambda h: re.findall(r'<text[^>]*>([^<]*)</text>', ''.join(re.findall(r'<svg.*?</svg>', h or '', re.S)))


def boxes(work, a):
    """the number of each empty box of the answer line, in order, from the answer sentence."""
    out = []
    for p in re.findall(r'<p class="frame">(.*?)</p>', work, re.S):
        t = A.plain(re.sub(r'<span class="box"></span>', ' □ ', p))
        for part in t.split(', so '):
            if '□' not in part: continue
            if part.replace(' ', '') == '?=□':
                out.append(num(a.split('(')[0].split('=')[-1])[0]); continue
            rx = re.escape(part.replace(' ', '')).replace('□', r'(\d+)')
            m = re.search(r'(?<![\d+−])' + rx + r'(?!\d)', a.replace(' ', '')); assert m, (part, a)
            out += [int(x) for x in m.groups()]
    return out


def jbox(n):
    return f'<span class="jbox" data-an="{n}">' + ''.join(f'<span class="jd"><span class="kd ans">{d}</span></span>' for d in str(n)) + '</span>'


def entry(r, a, slug, key, title):
    p, n, sup, st = r['prob'], r['note'], r['sup'], dict(r['steps'])
    work = r.get('test_work') or p['work']; vals = iter(boxes(work, a))
    lines = [re.sub(r'<span class="box"></span>', lambda m: jbox(next(vals)), x) for x in re.findall(r'<p class="frame">(.*?)</p>', work, re.S)]
    frame = '<div class="frame">' + ', so '.join(lines) + '</div>'      # the paper has 2 lines, the lesson 1: 8 + 5 = 13, so 13 − 8 = 5
    ask = (f'<section data-sec="You Do"><div class="bar"><span>You Do</span><small>{H.escape(title, quote=False)}</small></div><b class="badge pb">1</b>'
           f'<div class="prompt">{p["prompt"]}</div>' + (f'<div class="pvis">{p["svg"]}</div>' if p.get('svg') else '') + frame + f'<div class="answer" hidden="">Answer: {p["a"]}</div></section>')
    pics = st.pop('pics', None)
    ol = lambda L: '<ol>' + ''.join(f'<li>{x}</li>' for x in L) + '</ol>'
    how = st['steps'] if 'Read it' in st['steps'][0] else n['steps']
    best = H.escape(json.dumps(r['best'], ensure_ascii=False))
    card = (f'<h4>Introduce</h4><p>{n["intro"]}</p><h4>Teaching point</h4><p>{n["point"]}</p><h4>How to do it</h4>{ol(how)}'
            f'<h4>Teacher words</h4><p>{n["say"]}</p><h4>ELL access</h4><p>Students say: “{r["echo"]}”</p><h4>Tier 2-3 access</h4><p>{r["tier"]}</p><h4>Watch for</h4><p>{n["watch"]}</p>'
            f'<details class="gsupport"><summary>Concrete/visual access</summary><h5>Concrete (hands-on)</h5>{ol(sup["concrete"])}<h5>Visual</h5>{ol(sup["visual"])}'
            f'<h5>Teacher words</h5><p>{sup["say"]}</p></details><div class="gbest" data-src="best" data-best="{best}"></div>')
    if pics:
        st['pic'] = {'first': True, **({'make': pics['make']} if pics.get('make') else {}), 'see': pics['see'], **({'w': pics['w']} if 'w' in pics else {})}
        if 'keep' in pics: st['keep'] = pics['keep']
    return dict(ask=ask, card=card, l=slug, q=key, write=st)


def missing():
    T = A.table(); out = {}
    for folder, form, o, c, fp, g in A.questions():
        if fp not in T and fp not in out: out[fp] = (f'{folder} {form}', o, c, g)
    return out


def one(slug, did, jobs):
    """jobs: [fingerprint, section, place, prompt, numbers of the picture and answer line] of 1 lesson."""
    from new_lesson_parts import load
    L = load(did); out = {}
    for fp, sec, i, prompt, nums in jobs:
        r0 = L['_recs'][sec][i]; rs = [(r0, r0.get('test_a') or r0['prob']['a'])]
        if r0.get('remake'):
            for s in range(400):
                rng = random.Random(s)
                rs += [r0['remake'](rng) for _ in range(5)]
        for r, a in rs:
            p = r['prob']; w = r.get('test_work') or p['work']
            if A.plain(p['prompt']) == prompt and svgtxt(p.get('svg')) + num(A.plain(w)) == nums:
                out[fp] = entry(r, a, slug, f'{sec}-{i}', L['title']); break
        else: print('  not found:', slug, sec, i, prompt, nums)
    print(json.dumps(out, ensure_ascii=False))


def main():
    by, n = {}, 0
    ids = {f[:-3].lower() for f in os.listdir(os.path.join(B, 'defs')) if f.endswith('.py') and '_facts20' in open(os.path.join(B, 'defs', f), encoding='utf-8').read()}
    M = missing()
    for fp, (at, o, c, g) in M.items():
        S = o['source_lesson']
        if S['id'].lower() not in ids or S['id'].startswith('_'): continue
        sec, i = re.match(r'(You Do|Exit ticket) (\d+)', S['problem']).groups()
        ans = re.search(r'<p class="ans\b.*', c, re.S); line = A.plain(re.sub(r'<span class="(?:k|key)[^"]*">[^<]*</span>', '', ans.group(0))) if ans else ''
        by.setdefault(S['id'], (A.lesson(o), []))[1].append([fp, KEY[sec], int(i) - 1, A.plain(o['prompt']), svgtxt(c) + num(line)])
    for did, (slug, jobs) in by.items():
        r = subprocess.run([sys.executable, __file__, '--one', slug, did], input=json.dumps(jobs), capture_output=True, text=True, cwd=B)
        if r.returncode: sys.exit(r.stderr[-2000:])
        *notes, last = r.stdout.strip().split('\n'); E = json.loads(last); print(did, f'{len(E)} of {len(jobs)}', *notes, sep='\n' if notes else ' ')
        n += len(E)
        if '--check' in sys.argv: continue
        f = os.path.join(B, 'assess_help', f'own-{did[:2].lower()}.json'); T = json.load(open(f, encoding='utf-8')); T.update(E)
        raw = open(f, encoding='utf-8').read(); ind = re.match(r'\{\n( *)"', raw)
        open(f, 'w', encoding='utf-8').write(json.dumps(T, ensure_ascii=False, indent=len(ind.group(1)) if ind else None) + ('\n' if raw.endswith('\n') else ''))
    print(f'{n} entries')


if __name__ == '__main__':
    if sys.argv[1:2] == ['--one']: one(sys.argv[2], sys.argv[3], json.load(sys.stdin))
    else: main()
