"""Intervention pathway rung tests (curriculum lead, 28 Nov): for each of the 7 strands and each grade rung on that strand's
ladder (lessons/intervention/pathways.json: strands[].rungs[]), a pre-test and a post-test (parallel forms) built ONLY
from the rung's critical path: the steps with critical=true (power standard steps) or connection=true (a direct
prerequisite of a critical step). Separate from the grade-level unit tests: the items are chosen from the rung's
critical steps' lessons, not copied from a unit test.

    python3 render_rung_test.py --strand geometry       # every rung of one strand (one strand at a time: heavy)
    python3 render_rung_test.py --strand geometry --check-only
    python3 render_rung_test.py --page                  # lessons/tests/rung-tests.html and index.json (rung_tests)

Same item method and rules as render_unit_test.py (tests/lesson_items.py: real lesson problems drawn by the lesson's own
picture helper with new numbers; CCSS next to each problem; large lesson-sheet format; keys with the read-aloud script;
items.json with a PNG picture per item for Google Forms; about 8 minutes).

Output: lessons/tests/rung-<strand slug>-<grade>/rung-pre.pdf, rung-post.pdf (+ -key, .html), img/, items.json.
Gate: every item from a critical or connection step's lesson of that rung (published, on the rung's grade, not
enrichment); codes on or below the grade and in the school's standards list; every on-grade standard of those lessons
on the test; answers checked; language; layout. A rung with no critical lesson that makes a test item gets no test.
"""
import os, re, sys, json, time, glob, html as H

B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
import render_unit_test as RU
import render_test as RT
from tests import tracks as T

PATHWAYS = os.path.join(RT.SITE, 'intervention', 'pathways.json')
OUT = RU.OUT


def pathways():
    return json.load(open(PATHWAYS, encoding='utf-8'))


_LIDS = None


def lesson_by_id(i):
    global _LIDS
    if _LIDS is None:
        import lessons as LS
        _LIDS = {L['id']: L for L in LS.LESSONS}
    return _LIDS.get(i)


def gkey(L):
    return {'PK4': 'PK', 'Kindergarten': 'K'}.get(L['grade'], L['grade'].replace('Grade ', 'G'))


def rung_unit(s, r):
    """register the rung as a pseudo unit; returns (rid, critical steps, lessons, left out)."""
    g = r['grade']
    rid = f'RUNG.{s["id"]}.{g}'
    steps = [st for st in r['steps'] if st.get('critical') or st.get('connection')]
    codes = []
    for st in steps:
        for c in re.split(r'[,;]\s*', st.get('ccss') or ''):
            if c and c not in codes: codes.append(c)
    # Tim, 4 Dec: the title is "Rung assessment: <strand>"; the grade is in the chip, not repeated in the title
    RU.EXTRA_UNITS[rid] = dict(unit=rid, grade=g, strand=s['name'], strand_slug=s['id'], kind='rung', kind_title='Rung assessment',
                               name=s["name"], code='Intervention rung', slug=f'rung-{s["id"]}-{g.lower()}',
                               ccss=codes, weeks='')
    ls, left = [], []
    seen = set()
    for st in steps:
        for lid in st.get('lessons') or []:
            if lid in seen: continue
            seen.add(lid)
            L = lesson_by_id(lid)
            why = None
            if not L: why = 'no lesson def'
            elif L.get('enrichment'): why = 'enrichment'
            elif gkey(L) != g: why = f'a {gkey(L)} lesson'
            elif not os.path.isfile(os.path.join(RT.SITE, T.lesson_slug(L), 'index.html')): why = 'not published'
            if why: left.append((lid, st['step'], why)); continue
            lc = [c.strip() for c in (L.get('ccss') or '').split(',') if c.strip()]
            lc += [c for c in re.split(r'[,;]\s*', st.get('ccss') or '') if c and c not in lc]
            wk = RT.schedule_weeks(g).get(RT._lnorm(L['title'])) or 0
            ls.append(T.Lesson(L['title'], wk, L, True, lc))
    return rid, steps, ls, left


def run_rung(s, r, check_only, fc, report):
    rid, steps, ls, left = rung_unit(s, r)
    RU.SALT = f'rung|{rid}|'
    name = f'{s["id"]} {r["grade"]}'
    if not ls:
        print(f'NO TEST  {name}: no critical or connection lesson ({len(steps)} critical steps; left out: {left})', flush=True)
        return dict(rung=rid, test=False, fail=0, why='no critical or connection lesson on this rung')
    by, tw = {'rung': ls}, {'rung': 99}
    forms, untested = RU.build_items(rid, 'rung', by, tw)
    if not forms['pre']:
        print(f'NO TEST  {name}: no critical lesson problem makes an assessment item', flush=True)
        return dict(rung=rid, test=False, fail=0, why='no critical lesson problem makes an assessment item')
    F = RU.gate(rid, 'rung', forms, by, tw, untested)
    nf = sum(f['level'] == 'FAIL' for f in F)
    nnum = sum(it['how'] == 'numbers changed' for it in forms['pre'])
    print(f"{'FAIL' if nf else 'PASS'}  {name:<42} {len(ls):2d} critical lessons, {len(forms['pre']):2d} items ({nnum} with new numbers)"
          f"  ({nf} FAIL, {len(F) - nf} WARN)", flush=True)
    for f in F:
        if f['level'] == 'FAIL': print(f"    FAIL {f['rule']:<10} {f['where']:<28} {f['msg']}")
    P = dict(by=by, tw=99, twall=tw, lessons=ls, forms=forms, untested=untested, gate=dict(fail=nf, warn=len(F) - nf, findings=F))
    if check_only or nf: return dict(rung=rid, test=not nf, fail=nf)
    P['pages'] = {}
    for form, _n, _x in RU.FORMS:
        P['pages'][form] = RU.build_test(rid, 'rung', form, forms[form], by, tw, untested, fc, report)
    n = RU.add_images(rid, {'rung': P}, fc)
    d = os.path.join(OUT, RU.slug(rid))
    data = RU.forms_json(rid, {'rung': P})
    u = RU.EXTRA_UNITS[rid]
    data.update(kind='rung', unit=rid, strand=s['name'], strand_slug=s['id'], rung=r['grade'],
                about='Intervention pathway rung assessment items for the Forms generator: blank items and keys only, no student data. '
                      'Built only from the rung\'s critical path (critical and connection steps of lessons/intervention/pathways.json).',
                critical_steps=[dict(step=st['step'], title=st['title'], ccss=st.get('ccss'), critical=bool(st.get('critical')),
                                     connection=bool(st.get('connection')), lessons=st.get('lessons') or []) for st in steps],
                left_out=[dict(lesson=a, step=b, why=c) for a, b, c in left])
    v = data['versions']['rung']; v.pop('test_week', None); v['name'] = 'Intervention pathway rung'
    json.dump(data, open(os.path.join(d, 'items.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'  {n} pictures for the Form', flush=True)
    return dict(rung=rid, test=True, fail=0)


def items_only(want):
    """rewrite the Form fields of built rung items.json from the rung plans made again (same seeds; checked item by item)."""
    bad = 0
    for s in pathways()['strands']:
        if want and s['id'] != want: continue
        for r in s['rungs']:
            rid, steps, ls, left = rung_unit(s, r)
            RU.SALT = f'rung|{rid}|'
            p = os.path.join(OUT, RU.slug(rid), 'items.json')
            if not ls or not os.path.isfile(p): continue
            forms, untested = RU.build_items(rid, 'rung', {'rung': ls}, {'rung': 99})
            new = {it['id']: it for f in ('pre', 'post') for it in forms[f]}
            data = json.load(open(p, encoding='utf-8'))
            for x in data['versions']['rung']['forms'].values():
                for it in x['items']:
                    m = new.get(it['id'])
                    if not m or m['answer'] != it['paper_answer']: bad += 1; continue
                    it.update(form_prompt=m['form_prompt'], form=m['form_how'] or 'as on paper', kind=m['form_kind'], answer=m['form_answer'],
                              accept=m['form_accept'], help=m['read_aloud'], read_aloud=m['read_aloud'], prompt=RU.plain(m['prompt']))
            json.dump(data, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
            print(rid, 'rewritten', flush=True)
    print('mismatches:', bad)
    return 1 if bad else 0


def built_rungs():
    out = []
    for p in sorted(glob.glob(os.path.join(OUT, 'rung-*', 'items.json'))):
        d = json.load(open(p, encoding='utf-8'))
        if d.get('kind') == 'rung': out.append(d)
    return out


def write_page():
    P = pathways()
    order = {(s['id'], r['grade']): (i, j) for i, s in enumerate(P['strands']) for j, r in enumerate(s['rungs'])}
    B_ = sorted(built_rungs(), key=lambda d: order.get((d['strand_slug'], d['rung']), (99, 99)))
    rows = []
    for d in B_:
        v = d['versions']['rung']; fp, fq = v['forms']['pre'], v['forms']['post']
        nn = sum(1 for it in fp['items'] if it['how'] == 'numbers changed')
        rows.append(f'<tr><td>{H.escape(d["strand"])}</td><td><span class="g" style="background:{RT.GRADE_COLOR[d["rung"]]}">{d["rung"]}</span></td>'
                    f'<td class="files"><a href="{fp["paper"]}">Pre</a><a href="{fp["key"]}">key</a> <a href="{fq["paper"]}">Post</a><a href="{fq["key"]}">key</a>'
                    f'<br><span class="muted">{len(d["critical_steps"])} critical steps · {len(v["lessons"])} lessons · {len(fp["items"])} questions ({nn} new numbers) · '
                    f'{fp.get("pages")} / {fq.get("pages")} pages · <a href="{d["slug"]}/items.json">items.json</a></span></td></tr>')
    have = {(d['strand_slug'], d['rung']) for d in B_}
    missing = [f'{s["name"]} {r["grade"]}' for s in P['strands'] for r in s['rungs'] if (s['id'], r['grade']) not in have]
    page = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>Rung Assessments Review</title><meta name="robots" content="noindex"><style>{RT.PILOT_CSS}</style></head><body><main>'
            f'<h1>Intervention pathway: rung assessments</h1><p class="sub">One pre-assessment and one post-assessment per strand rung, built only from the '
            f'rung\'s critical path (power standard steps and the steps they need). Every question is a problem from one of those lessons, '
            f'with the lesson\'s own picture and new numbers; CCSS on every question; about 8 minutes. {len(B_)} rungs. '
            f'Built {time.strftime("%Y-%m-%d")}.</p><div class="wrap"><table><tr><th>Strand</th><th>Rung</th><th>Assessments</th></tr>{"".join(rows)}</table></div>'
            f'<h2>Rungs with no test</h2><p>{H.escape(", ".join(missing)) or "None."}</p></main></body></html>')
    open(os.path.join(OUT, 'rung-tests.html'), 'w', encoding='utf-8').write(page)
    p = os.path.join(OUT, 'index.json')
    data = json.load(open(p, encoding='utf-8')) if os.path.isfile(p) else {}
    data['rung_tests'] = dict(
        about='Intervention pathway rung assessments: per strand and grade rung, pre and post, only from the rung\'s critical path. '
              'Built by lessons/_kit/render_rung_test.py.', generated=time.strftime('%Y-%m-%d'),
        rungs=[dict(kind='rung', strand=d['strand_slug'], strand_name=d['strand'], grade=d['rung'], items=f'{d["slug"]}/items.json',
                    critical_steps=[st['step'] for st in d['critical_steps']], lessons=[l['id'] for l in d['versions']['rung']['lessons']],
                    files={f: dict(paper=x['paper'], key=x['key'], items=len(x['items']), pages=x.get('pages'))
                           for f, x in d['versions']['rung']['forms'].items()}) for d in B_],
        no_test=missing)
    json.dump(data, open(p, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    return len(B_), missing


def main(argv):
    if '--page' in argv: print(write_page()); return 0
    check_only = '--check-only' in argv
    if '--items-only' in argv:
        RU.load_lessons()
        r = items_only(argv[argv.index('--strand') + 1] if '--strand' in argv else None); RU.write_form_list(); return r
    want = argv[argv.index('--strand') + 1] if '--strand' in argv else None
    RU.load_lessons()
    fc = None
    if not check_only:
        from weasyprint.text.fonts import FontConfiguration
        fc = FontConfiguration()
    report, res = [], []
    t0 = time.time()
    for s in pathways()['strands']:
        if want and s['id'] != want: continue
        for r in s['rungs']:
            res.append(run_rung(s, r, check_only, fc, report))
    nf = sum(r['fail'] for r in res)
    print(f'Gate: {sum(1 for r in res if r["test"])} rungs with a test, {sum(1 for r in res if not r["test"])} without; {nf} FAIL findings')
    if not check_only:
        import check_test_layout as CL
        print(CL.report_text(report))
        nf += CL.n_fail(report)
        json.dump({r['name']: dict(pages=r['pages'], fail=sum(f['level'] == 'FAIL' for f in r['findings']),
                                   warn=sum(f['level'] == 'WARN' for f in r['findings'])) for r in report},
                  open(os.path.join(OUT, f'layout-rung-{want or "all"}.json'), 'w'), indent=1)
        write_page(); RU.write_form_list()
    print(f'done in {time.time() - t0:.0f}s')
    return 1 if nf else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
