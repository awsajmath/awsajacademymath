"""Shared loaders for the strand scripts (coverage_check.py, build_strand_map.py, build_prereq.py).

Sources, all read from the repo (nothing typed by hand here):
  strands/units.json               Units tab of the record template (Sheet = source of truth): unit -> strand
  index.html <script id="__data">  PACING (calendar: week of every step, all three pacings) and CURRICULUM (site units)
  handoff/team/tests/unit_map.json site unit ids (grade.domain.num), supplements -> test_with, comes_from/flows_into
  lessons.py LESSONS               the published lessons (enrichment skipped)
"""
import base64, gzip, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)
ROOT = os.path.abspath(os.path.join(KIT, '..', '..'))
GRADES = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']
GN = {g: i for i, g in enumerate(GRADES)}
GID = {'PK4': 'PK', 'Kindergarten': 'K', 'Grade 1': 'G1', 'Grade 2': 'G2', 'Grade 3': 'G3', 'Grade 4': 'G4', 'Grade 5': 'G5'}
TRACKS = ('standard', 'priority', 'essential')
OLD_TRACK = {'essential': 'intervention'}   # old data key for Essential pacing, still read for one release


def track(w, tr):
    """A pacing week's track data, reading the old key 'intervention' as 'essential'."""
    t = w.get('t') or {}
    return t.get(tr) or t.get(OLD_TRACK.get(tr, tr)) or {}


def jload(p):
    with open(p, encoding='utf-8') as f: return json.load(f)


def norm(t):
    t = re.sub(r'[^a-z0-9]+', ' ', (t or '').lower()).strip()
    t = re.sub(r'([a-z])i[sz](e|es|ed|ing|ation)\b', r'\1is\2', t)
    t = re.sub(r'\b(centi|milli|kilo|)met(er|re)(s?)\b', r'\1metre\3', t)
    return t.replace('colour', 'color')


def code_grade(c):
    m = re.match(r'(K|\d+)\.', c)
    if not m: return None
    return 'K' if m.group(1) == 'K' else 'G' + m.group(1)


def canon(c):
    """'3.NF.A.3b' / '3.NF.3b' -> '3.NF.A.3.B'; keeps unknown shapes (e.g. 6.NS.C.7) upper-cased."""
    c = re.sub(r'\(.*?\)', '', c).strip().replace(' ', '').rstrip('.')   # '1.MD.A.1 (readiness)' -> '1.MD.A.1'
    if re.match(r'^(K|\d+)\.[A-Za-z]{1,3}$', c): return None              # domain only (K.MD): no code
    m = re.match(r'^(K|\d+)\.([A-Za-z]{1,3})\.(?:([A-Da-d])\.)?(\d+)(?:\.?([a-dA-D]))?$', c)
    if not m: return c.upper() if c else None
    g, d, cl, n, sub = m.groups()
    out = f'{g}.{d.upper()}.{(cl or "?").upper()}.{n}'
    return out + (f'.{sub.upper()}' if sub else '')


def split_codes(s):
    if isinstance(s, list): s = ','.join(s)
    return [x for x in (canon(p) for p in re.split(r'[,;/]\s*|\s+and\s+', s or '')) if x]


_DATA = None


def std_of(c):
    """'3.NF.A.3.B' -> '3.NF.A.3' (standard level)."""
    p = c.split('.')
    return '.'.join(p[:4]) if len(p) > 4 else c


def site_data():
    global _DATA
    if _DATA is None:
        s = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
        m = re.search(r'<script id="__data"[^>]*>(.*?)</script>', s, re.S)
        _DATA = json.loads(gzip.decompress(base64.b64decode(m.group(1).strip())))
    return _DATA


def units():
    return jload(os.path.join(HERE, 'units.json'))


def unit_map():
    return jload(os.path.join(KIT, 'handoff', 'team', 'tests', 'unit_map.json'))


def wk(w):
    m = re.match(r'W(\d+)', w or '')
    return int(m.group(1)) if m else None


def calendar():
    """{grade: {norm title: set(week numbers)}}: the grade's own steps on any of the three pacings."""
    P = site_data()['PACING']
    cal = {}
    for g, G in P['grades'].items():
        gg = GID.get(g, g)
        for w in G['weeks']:
            for tr in TRACKS:
                for st in track(w, tr).get('st', []):
                    if st.get('f') in ('exam', 'map', 'test') or (st.get('g') and st.get('g') != gg): continue
                    cal.setdefault(gg, {}).setdefault(norm(st.get('n')), set()).add(wk(w['wk']))
    return cal


def calendar_tracks():
    """{grade: {norm title: set(tracks)}}: which pacings (standard, priority, essential) teach each of the grade's own steps."""
    P = site_data()['PACING']
    out = {}
    for g, G in P['grades'].items():
        gg = GID.get(g, g)
        for w in G['weeks']:
            for tr in TRACKS:
                for st in track(w, tr).get('st', []):
                    if st.get('f') in ('exam', 'map', 'test') or (st.get('g') and st.get('g') != gg): continue
                    out.setdefault(gg, {}).setdefault(norm(st.get('n')), set()).add(tr)
    return out


def power_steps():
    """{grade: set(norm title)}: the grade's own steps marked as power standards on the pacing guide (the yellow highlight, st.p)."""
    P = site_data()['PACING']
    out = {}
    for g, G in P['grades'].items():
        gg = GID.get(g, g)
        for w in G['weeks']:
            for tr in TRACKS:
                for st in track(w, tr).get('st', []):
                    if st.get('f') in ('exam', 'map', 'test') or (st.get('g') and st.get('g') != gg) or not st.get('p'): continue
                    out.setdefault(gg, set()).add(norm(st.get('n')))
    return out


def site_lessons():
    """Published, non-enrichment lessons: [{slug, id, title, grade, ccss[], wrm, block}] in lessons.py order."""
    sys.path.insert(0, KIT)
    cwd = os.getcwd(); os.chdir(KIT)
    try:
        import lessons
        from render_site import slug
    finally:
        os.chdir(cwd)
    out = []
    for L in lessons.LESSONS:
        if L.get('enrichment'): continue
        w = L.get('wrm') or ''
        m = re.match(r'WRM (Year \d|Reception) · (\w+) Block (\d+) · Step (\d+)', w)
        out.append(dict(slug=slug(L), id=L['id'], title=L['title'], grade=GID.get(L['grade'], L['grade']),
                        ccss=split_codes(L.get('ccss') or ''), wrm=w,
                        block=(m.group(1), m.group(2), int(m.group(3))) if m else None,
                        wstep=int(m.group(4)) if m else None))
    return out


def map_steps():
    """Map every published small step to a Sheet unit (units.json) and so a strand.

    Rule, in order:
      1. Calendar: the weeks the step is on (PACING, any pacing). Candidate units = the grade's Sheet units whose
         week window holds one of those weeks.
      2. Site unit (CURRICULUM via unit_map.json step_titles; a supplement unit uses its test_with unit). If that
         unit is a candidate (or the step is not on the calendar), it decides.
      3. Otherwise: the candidate sharing most CCSS codes with the step; a tie across two strands is a leftover.
      4. Not on the calendar and in no site unit: the unit of its WRM block siblings, if they all share one.
    Returns {slug: {...lesson, unit, strand, how, candidates}}.
    """
    U = units()['units']
    byg = {}
    for u in U: byg.setdefault(u['grade'], []).append(u)
    uid = {u['unit']: u for u in U}
    um = unit_map()['units']
    umd = {x['id']: x for x in um}
    site_unit = {}
    for x in um:
        tgt = x.get('test_with') or x['id']
        for t in x.get('step_titles') or []:
            site_unit.setdefault((x['grade'], norm(t)), tgt)
    cal = calendar()
    out = {}
    for L in site_lessons():
        g, nt = L['grade'], norm(L['title'])
        weeks = sorted(cal.get(g, {}).get(nt, set()) - {None})
        cands = [u for u in byg.get(g, []) if any(wk(u['start']) <= w <= wk(u['end']) for w in weeks)]
        su = site_unit.get((g, nt))
        su = su if su in uid else None
        how, unit, tie = None, None, []
        cset = [c['unit'] for c in cands]
        if su:
            unit = su
            how = ('site unit, calendar agrees' if su in cset else
                   'site unit, calendar week outside its Sheet window' if weeks else 'site unit (not on calendar)')
        elif len(cands) == 1:
            unit, how = cands[0]['unit'], 'calendar'
        elif cands:
            own = {std_of(c) for c in L['ccss']}
            sc = sorted(((len(own & {std_of(cc) for cc in c['ccss']}), c) for c in cands), key=lambda t: -t[0])
            best = [c for s, c in sc if s == sc[0][0]]
            if len({c['strand'] for c in best}) == 1:
                unit, how = best[0]['unit'], 'calendar + CCSS'
            else:
                tie = [c['unit'] for c in best]; how = 'tie'
        r = dict(L, weeks=weeks, candidates=[c['unit'] for c in cands], site_unit=su, how=how, tie=tie,
                 unit=unit, strand=uid[unit]['strand'] if unit else None)
        out[L['slug']] = r
    # 4. A step with no unit and no calendar week, whose WRM block siblings all sit in one Sheet unit: that unit (inferred)
    blk = {}
    for r in out.values():
        if r['unit'] and r['block']: blk.setdefault((r['grade'], r['block']), set()).add(r['unit'])
    for r in out.values():
        if r['unit'] is None and not r['tie'] and r['block'] and len(blk.get((r['grade'], r['block']), ())) == 1:
            r['unit'] = next(iter(blk[(r['grade'], r['block'])])); r['strand'] = uid[r['unit']]['strand']
            r['how'] = 'WRM block sibling (inferred; not on any pacing)'
    return out
