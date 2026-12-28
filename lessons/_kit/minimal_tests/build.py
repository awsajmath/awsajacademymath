"""Minimal help domain tests (Tim, 25 Dec): a second choice next to every K to G5 domain test, Versions A and B, with answer keys.
Our own questions, by standard: quick facts together, a quarter page and an answer line for each problem that needs work, few pictures.

    python3 lessons/_kit/minimal_tests/build.py [slug ...]          # lessons/tests/minimal/<slug>-a.pdf, -a-key.pdf, -b.pdf, -b-key.pdf + minimal.json
    python3 lessons/_kit/minimal_tests/build.py --scores [slug ...] # no browser: only the last page of the keys (how to score, the level of each standard)
    python3 lessons/_kit/minimal_tests/build.py --check             # only the checks: sums, standards, fit, A and B not the same
"""
import json, os, re, subprocess, sys, tempfile
from fractions import Fraction as Fr
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); R = os.path.abspath(os.path.join(H, '../../..')); OUT = os.path.join(R, 'lessons/tests/minimal')
import draw, early, late
D = {**early.D, **late.D}; GN = {'k': 'Kindergarten', **{f'g{i}': f'Grade {i}' for i in range(1, 6)}}
GC = {'k': '#F6C96A', 'g1': '#F3A683', 'g2': '#8FC79A', 'g3': '#7A9AC2', 'g4': '#6FB7B7', 'g5': '#8B7FC0'}
NAME = {'cc': 'Counting and Cardinality', 'oa': 'Operations and Algebraic Thinking', 'nbt': 'Number and Operations in Base Ten', 'nf': 'Number and Operations: Fractions', 'md': 'Measurement and Data', 'g': 'Geometry'}
FONT = lambda f: 'file://' + os.path.join(R, 'lessons/player/fonts', f)
CSS = f"""@font-face{{font-family:Andika;src:url('{FONT('andika-latin-400-normal.woff')}')}}@font-face{{font-family:Andika;src:url('{FONT('andika-latin-700-normal.woff')}');font-weight:700}}
@font-face{{font-family:Lexend;src:url('{FONT('lexend-latin-400-normal.woff')}')}}@font-face{{font-family:Lexend;src:url('{FONT('lexend-latin-700-normal.woff')}');font-weight:700}}
""" + open(os.path.join(H, 'style.css')).read()


def scoring(g, d, V, code, qs):
    """the last page of the key: 1 point a question, and the level of each standard (the same rule as every other assessment, 27 Dec)"""
    import math
    def row(name, ks, cls=''):
        of = len(ks); at, ap = math.ceil(of * .8 - 1e-9), math.ceil(of * .6 - 1e-9); rg = lambda a, b: '–' if a > b else f'{a}' if a == b else f'{a} to {b}'
        return f'<tr class="{cls}"><td>{name}</td><td>{", ".join(map(str, ks)) if not cls else "all"}</td><td>___ / {of}</td><td class="at">{rg(at, of)}</td><td class="ap">{rg(ap, at - 1)}</td><td class="em">{rg(0, ap - 1)}</td></tr>'
    st = {}
    for q in qs: st.setdefault(q[1], []).append(q[0])
    return (f'<div class="page {g}"><div class="hd"><i style="background:{GC[g]}">{GN[g]}</i>{NAME[d]}<br><i class="o">Version {V}</i><i class="m">Minimal help</i><i class=ky>Answer key</i></div><h2 class="sh">How to score</h2>'
            '<ul class="su"><li><b>1 point for each question.</b> A question with 2 or more boxes scores 1 only when every box is right.</li><li><b>Give a level for each standard:</b> At Target 80% or more. Approaching 60 to 79%. Emerging 59% or less.</li>' + ('<li>Explain questions: any right reason scores 1 point. The key shows one.</li>' if any(q[2] == 'Explain.' for q in qs) else '') + '</ul>'
            '<table class="st"><tr><th>Standard</th><th>Questions</th><th>Points</th><th>At Target</th><th>Approaching</th><th>Emerging</th></tr>' + ''.join(row(k, v) for k, v in st.items()) + row('Whole assessment', [q[0] for q in qs], 'all') +
            f'</table><div style="flex:1"></div><div class="ft">{GN[g]} · {code} {NAME[d]} · Domain assessment · Version {V} · Minimal help · Answer key · scoring<div>© 2027 Cultivating the Digital</div></div></div>')


def scores(names):
    """no browser: the scoring page alone (WeasyPrint), as the last page of the keys that are there now"""
    import io, pymupdf
    from weasyprint import HTML
    for s in names:
        for v in 0, 1:
            h, qs, log, np = sheet(s, v, 1); one = h[:h.index('<body>') + 6] + h[h.rindex('<div class="page '):]; f = f'{OUT}/{s}-{"ab"[v]}-key.pdf'
            add = pymupdf.open(stream=HTML(string=one, base_url=H).write_pdf()); assert len(add) == 1, f; d = pymupdf.open(f)
            while len(d) > np: d.delete_page(-1)
            d.insert_pdf(add); assert len(d) == np + 1, f; b = d.tobytes(garbage=3, deflate=True); d.close(); open(f, 'wb').write(b)
    print(len(names) * 2, 'keys have the scoring page')


def sheet(slug, v, key):
    """the pages of one test (a key has one page more, how to score): (html, [the standard, the words and the answer of every question])"""
    draw.S.v, draw.S.key, draw.S.log = v, key, []; g, d = slug.split('-'); pages = D[slug](); V, k, out, qs = 'AB'[v], 0, [], []
    tot = sum(len(b['qs']) for p in pages for b in p['boxes']); code = (g[1:] if g != 'k' else 'K') + '.' + d.upper()
    for i, p in enumerate(pages):
        bs = ''
        for b in p['boxes']:
            q = ''
            for x in b['qs']: k += 1; qs.append((k, b['std'], b['head'], b['art'] + x['h'], b['wk'])); q += f'<div class="q"><span class="num">{k}</span><div class="t{" w" if x["w"] else ""}">{x["h"]}</div></div>'
            bs += f'<div class="bx{" wkb" if b["wk"] else ""}{" full" if b["full"] else ""}"{f""" style="--fs:{b["fs"]}pt" """ if b["fs"] else ""}><div class="bh"><span>{b["head"]}</span><span class="chip">{b["std"]}</span></div><div class="{"side" if b["side"] else "ov"}">{f"""<div class="art">{b["art"]}</div>""" if b["art"] else ""}<div class="qs" style="grid-template-columns:repeat({b["c"]},minmax(0,1fr))">{q}</div></div>{f"""<div class="wk">{b["wk"]}</div>""" if b["wk"] else ""}</div>'
        rows = ' '.join(f'minmax(0,{r}fr)' for r in p['rows']) if p['rows'] else ''
        out.append(f'<div class="page {g}"><div class="nd"><span>Name: <u style="width:92mm"></u></span><span>Date: <u style="width:36mm"></u></span></div><div class="hd"><i style="background:{GC[g]}">{GN[g]}</i>{NAME[d]}<br><i class="o">Version {V}</i><i class="m">Minimal help</i>{"<i class=ky>Answer key</i>" if key else ""}</div>'
                   + ('' if i else f'<div class="sc"><span>Score <b></b> / {tot}</span><span>You may ask for any question to be read aloud.</span></div>') + f'<div class="bs" style="{f"grid-template-rows:{rows}" if rows else ""}">{bs}</div><div class="ft">{GN[g]} · {code} {NAME[d]} · Domain assessment · Version {V} · Minimal help{" · Answer key" if key else ""} · page {i + 1} of {len(pages)}<div>© 2027 Cultivating the Digital</div></div></div>')
    if key: out.append(scoring(g, d, V, code, qs))
    return f'<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>{GN[g]} {NAME[d]}, Version {V}, Minimal help{", Answer key" if key else ""}</title><style>{CSS}</style><body>{"".join(out)}', qs, list(draw.S.log), len(pages)


def val(s):          # the value of one side of a number sentence
    s = s.replace(',', '').replace('−', '-'); s = re.sub(r'(\d+) (\d+)/(\d+)', r'(\1+\2/\3)', s); s = re.sub(r'(\d+\.\d+)', r'Fr("\1")', s); s = re.sub(r'(?<!")\b(\d+)\b(?!")', r'Fr(\1)', re.sub(r'(\d+)/(\d+)', r'(Fr(\1,1)/\2)', s)) if 0 else s
    t = re.sub(r'Fr\("[\d.]+"\)|\d+', lambda m: m[0] if m[0].startswith('Fr') else f'Fr({m[0]})', s); return eval(t.replace('×', '*').replace('÷', '/').replace('[', '(').replace(']', ')'), {'Fr': Fr})
def sums(log):
    bad = []
    for s, a in log:
        if a and a[0] in ('T', 'F'):
            l, r = s.split('='); (val(l) == val(r)) == (a[0] == 'T') or bad.append(s); continue
        t = s
        for x in a: t = t.replace('_', re.sub(r' \(or.*', '', re.sub(r'<[^>]+>', '', str(x))), 1)
        if '=' in t:
            if len({val(x) for x in re.sub(r'[a-zA-Z?°²³]+', '', t).split('=')}) != 1: bad.append(t)
        elif re.fullmatch(r'[\d,./ ]+', t):          # a count: the same step each time
            z = [Fr(x.replace(',', '')) for x in t.split(', ')]; len({b - a_ for a_, b in zip(z, z[1:])}) == 1 or len({b / a_ for a_, b in zip(z, z[1:])}) == 1 or bad.append(t)
        else: bad.append('cannot read: ' + t)
    return bad


def main(names, check=0):
    T = {e['slug'].replace('domain-', ''): e for e in json.load(open(os.path.join(R, 'lessons/tests/domain-exams.json')))['exams']}; bad, info = [], []
    tmp = tempfile.mkdtemp(); jobs = []
    for s in names:
        w = {}
        for v in 0, 1:
            for key in 0, 1:
                h, qs, log, np = sheet(s, v, key); f = f'{s}-{"ab"[v]}{"-key" if key else ""}'; open(f'{tmp}/{f}.html', 'w').write(h); jobs.append(f)
                bad += [f'{f}: {b}' for b in sums(log)]
                if key: w[v] = [re.sub(r'<b class="k">.*?</b>|<[^>]+>', ' ', q[3]) if not '<svg' in q[3] else q[3] for q in qs]
                else:
                    if 'class="k"' in h or 'fill="#C81E1E"' in h or 'stroke="#C81E1E"' in h: bad.append(f'{f}: an answer shows on the student page')
        same = [x for x in w[0] if x in w[1] and re.search(r'[1-9]', re.sub('&[^;]+;', '', x)) and ('<svg' not in x)]; bad += [f'{s}: the same in A and B: {re.sub("<[^>]+>", " ", x)[:90]}' for x in same]
        st = {q[1] for q in qs}; miss = [x for x in T[s]['standards_taught'] if not any(y.startswith(x) for y in st)]
        if miss: bad.append(f'{s}: no question for {miss}')
        extra = [y for y in st if not any(y.startswith(x) for x in T[s]['standards_taught'])]
        if extra: bad.append(f'{s}: a standard the domain does not teach: {extra}')
        info.append(dict(slug='domain-' + s, items=len(qs), pages=np, files={k: f'minimal/{s}-{f}.pdf' for k, f in (('pre', 'a'), ('pre_key', 'a-key'), ('post', 'b'), ('post_key', 'b-key'))}))
    os.makedirs(OUT, exist_ok=True); r = subprocess.run(['node', os.path.join(H, 'print.js'), tmp, '' if check else OUT, *jobs], capture_output=True, text=True); bad += [x for x in r.stdout.splitlines() if x]; r.returncode and bad.append(r.stderr[-600:])
    if not check:
        p = os.path.join(OUT, 'minimal.json'); old = {e['slug']: e for e in json.load(open(p))['tests']} if os.path.isfile(p) else {}; old.update({e['slug']: e for e in info})
        json.dump(dict(about='Minimal help domain tests, built by lessons/_kit/minimal_tests/build.py', tests=[old[k] for k in sorted(old)]), open(p, 'w'), indent=1)
    print('\n'.join(bad)); print(len(names), 'tests,', sum(e['items'] for e in info) * 2, 'questions,', len(bad), 'faults', tmp); return bad


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if x[0] != '-']; sys.exit(scores(a or list(D)) if '--scores' in sys.argv else 1 if main(a or list(D), '--check' in sys.argv) else 0)
