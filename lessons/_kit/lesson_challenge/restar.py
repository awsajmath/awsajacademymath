"""Fewer stars for a problem that is too easy to be a ★★★ (second audit, 27 Dec: 60 of them).
   python3 restar.py            write stars.json into the built pages (safe to run again)
   python3 restar.py --check    say which pages do not have the stars of stars.json
stars.json: {lesson: {problem id: 1, 2 or 3}}. lessons.py gives the def lists the same stars (build.change). Every part of a lesson
that has a problem here still has another ★★★. In a lesson the stars stand on the slide, its label, its Guide (Teaching point), the
answers slide and the paper. The Class echo and Tier 2-3 lines are found by the words of the Guide, so they move to the new words."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); KIT = os.path.dirname(HERE); LES = os.path.dirname(KIT); sys.path[:0] = [KIT, HERE]
import extra_new as XN, exit_match as EM, students_say as SS

STARS = json.load(open(os.path.join(HERE, 'stars.json'), encoding='utf-8'))
one = lambda t, a, b: re.sub(a, b, t, count=1)


def restar(slug, want):
    """({file: new text}, the lines for Class echo and Tier 2-3 that move {old key: new key})"""
    page = os.path.join(LES, slug, 'index.html'); t0 = t = open(page, encoding='utf-8').read(); moved = {}; out = {}
    names = ('guideProblems', 'guideSlides'); gp, gs = (SS.field(t, n)[2] for n in names)
    papers = {f: open(f, encoding='utf-8').read() for f in (os.path.join(LES, slug, x) for x in ('sheet.html', 'extra.html')) if os.path.exists(f)}
    old = dict(papers)
    for q, n in want.items():
        st = '★' * n; v = gp[q]; part, num = re.match(r'(You Do|Extra Practice) (\d+)', v['label']).groups()
        ss = [m[0] for m in XN.SEC.finditer(t)]; at = [i for i, h in enumerate(gs) if h == v['html'] and XN.bar(ss[i]) == part]
        i = at[0] if len(at) == 1 else EM.places(t, gp)[q]; s = ss[i]
        assert f'badge pb">{num}<' in s and XN.bar(s) == part, (slug, q, 'its slide has another number')
        new = one(s, r'(<div class="prompt">)★+ ', rf'\g<1>{st} '); assert f'<div class="prompt">{st} ' in new, (slug, q, 'no stars on the slide')
        t = t.replace(s, new, 1); g = re.sub(r'(<h4>Teaching point</h4><p>)★+ ', rf'\g<1>{st} ', v['html'])
        if g != v['html']: moved[SS.key(v['html'])] = SS.key(g)
        if part == 'You Do':                                          # its line on the answers slide, and its Guide there
            a = next((k for k, x in enumerate(ss) if XN.bar(x) == 'You Do answers'), None)
            if a is not None:
                x = ss[a]; li = list(re.finditer(r'<li\b.*?</li>', x, re.S))[int(num) - 1]
                t = t.replace(x, x[:li.start()] + one(li[0], r'(<span class="st">)★*', rf'\g<1>{st}') + x[li.end():], 1)
                if gs[a]: gs[a] = one(gs[a].replace(v['html'], g, 1), rf'(<div class="gqh">{num} · )★+', rf'\g<1>{st}')
        gs[i] = gs[i].replace(v['html'], g) if gs[i] else gs[i]
        gp[q] = dict(v, label=f'{part} {num} {st}', html=g)
        for f, x in papers.items():
            c = EM.XN.cell_at(x, q)
            if c: papers[f] = x[:c[0]] + one(x[c[0]:c[1]], r'(<span class="stars">)★+', rf'\g<1>{st}') + x[c[1]:]
    for name, v in zip(names, (gp, gs)):
        if v != SS.field(t, name)[2]: t = XN.put(t, name, v)
    if t != t0: out[page] = t
    out.update({f: x for f, x in papers.items() if x != old[f]})
    return out, moved


def main(check):
    bad = 0
    for slug, want in STARS.items():
        out, moved = restar(slug, want); bad += bool(out)
        if out: print(slug, *(os.path.basename(f) for f in out))
        if check: continue
        for f, x in out.items(): open(f, 'w', encoding='utf-8').write(x)
        for folder, name in (('students_say', 'scripts'), ('tier23', 'lines')):
            f = os.path.join(KIT, folder, slug + '.json')
            if moved and os.path.exists(f): XN.edit_json(f, lambda j: [j[name].__setitem__(b, j[name].pop(a)) for a, b in moved.items() if a in j[name] and a != b])
    print(f'{len(STARS)} lessons, {bad} ' + ('do not have their stars' if check else 'changed')); return bad if check else 0


if __name__ == '__main__': sys.exit(1 if main('--check' in sys.argv) else 0)
