"""Operations and Algebra to the end of each grade (Tim, 4 Dec; handoff/ops-algebra-strand/REPORT.md). Safe to run again.

    python3 lessons/_kit/patch_site_ops_algebra.py            # patches index.html and handoff/scripts/pacing.json
    python3 lessons/_kit/patch_site_ops_algebra.py --dry      # prints what would change, writes nothing

For Grades 2 to 5, the lessons in MOVE leave the Operations & Algebraic Thinking (OA) domain block and become a new
last block, "Operations and Algebra" (a domain block, dom "OA", part 2), after the last CCSS domain and before the
Enrichment weeks, in the order given: the old site's order, with the CCSS builds where the prerequisite chains put them (prereq.json). On every pacing:
  - the OA block keeps its other lessons, packed into its first weeks with the week sizes it had; it ends s weeks
    earlier (s = the moved Standard lessons / the OA block's Standard lessons per week, rounded);
  - every later domain moves up exactly s whole weeks, so the domain assessments stay in the same week on all three
    pacings (Standard, Priority, Essential finish each domain together);
  - the moved lessons fill the freed weeks after the last domain assessment (the old last week stays the last week),
    each in the same week on every pacing (its place in MOVE);
  - MAP, Enrichment lessons (st.e) and week-level MAP flags stay in their own weeks; a lesson's first teaching copy is
    moved, its review copies (st.rv) stay.
Only the first copy that is not a review moves; a title not on a pacing is skipped on that pacing.
Same edits to handoff/scripts/pacing.json (the kit's copy); schedule.json is rebuilt from it (spaced.build_schedule).
PK4 (Patterns and relationships, W39) and Grade 5 Projects & Taskmaster (W38) are already last: no week changes; their
strand changes in lessons/_kit/strands/units.json.
Question 8 (Tim, 4 Dec): every review copy (st.rv) goes last in its week (order_reviews) and the lesson list never
pulls one into a unit's run (APP). The site's app code gets the 8-strand labels, icon and the new block's end note (APP).
The site's Units tab (CURRICULUM) gets the same change: a core unit "Operations and Algebra" in each grade's OA domain
(see patch_curriculum). The run log goes to handoff/ops-algebra-strand/pacing_moves.json.
"""
import base64, gzip, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SITE = os.path.join(ROOT, 'index.html')
PJ = os.path.join(HERE, 'handoff', 'scripts', 'pacing.json')
LOG = os.path.join(ROOT, 'handoff', 'ops-algebra-strand', 'pacing_moves.json')
TRACKS = ('standard', 'priority', 'essential')
NAME = 'Operations and Algebra'

MOVE = {
    'G2': ['Solve one-step word problems using bar models',
           'Solve two-step word problems identifying both operations'],
    'G3': ['Patterns on the multiplication table',
           'Find the rule in an input-output table',
           'Properties of multiplication: commutative, identity and distributive',
           'Two-step word problems with the four operations'],
    'G4': ['Extend growing shape patterns',
           'Find emergent features (e.g., units digit cycle)',
           'Follow a given rule to extend a number pattern',
           'Multi-step word problems: divide and interpret the remainder'],
    'G5': ['Solve multi-step problems',
           'Order of operations',
           'Evaluate expressions with parentheses, brackets and braces',
           'Write and interpret numerical expressions (words to expressions, expressions to words)',
           'Add or multiply?',
           '1-step function machines',
           '2-step function machines',
           'Form ordered pairs from corresponding terms',
           'Generate two sequences using two different rules'],
}


def norm(t):
    return re.sub(r'[^a-z0-9]+', ' ', str(t or '').lower()).strip()


def wn(w):
    return int(str(w)[1:])


def W(n):
    return 'W%02d' % n


def T(week, tr):
    t = week['t'].get(tr)
    if t is None and tr == 'essential':
        t = week['t'].get('intervention')
    return t


def core(st):
    """a lesson or domain assessment of the domain weeks (not MAP, not an Enrichment lesson)"""
    return st.get('e') is None and st.get('f') != 'map'


def is_exam(st, dom=None):
    return (st.get('f') == 'exam' or re.match(r'domain exam', st.get('n') or '', re.I)) and (dom is None or st.get('d') == dom)


def patch_grade(g, G, log):
    units = G['units']
    if any(u.get('part') == 2 and u.get('n') == NAME for u in units.values()):
        log.append(f'{g}: already done'); return False
    doms = sorted([(k, u) for k, u in units.items() if u.get('kind') == 'domain'], key=lambda x: wn(x[1]['a']))
    oa_i = [i for i, (k, u) in enumerate(doms) if u.get('dom') == 'OA']
    if len(oa_i) != 1:
        raise SystemExit(f'{g}: expected one OA domain block')
    oa_i = oa_i[0]
    oa = doms[oa_i][1]
    prev_dom = doms[oa_i - 1][1]['dom'] if oa_i else None
    last = doms[-1][1]
    A, E, Z = wn(oa['a']), wn(oa['z']), wn(last['z'])
    weeks = {wn(w['wk']): w for w in G['weeks']}
    keys = [norm(t) for t in MOVE[g]]

    def sequence(tr):
        """core items of weeks A..Z in teaching order: [(week, st, part)], part = pre | oa | post"""
        out, part = [], 'pre' if prev_dom else 'oa'
        for n in range(A, Z + 1):
            for st in (T(weeks[n], tr) or {}).get('st', []):
                if not core(st): continue
                out.append([n, st, part])
                if part == 'pre' and is_exam(st, prev_dom): part = 'oa'
                elif part == 'oa' and is_exam(st, 'OA'): part = 'post'
        return out

    # s, from Standard: the moved lessons / the OA block's lessons per week
    seq = sequence('standard')
    oal = [x for x in seq if x[2] == 'oa' and not is_exam(x[1])]
    mv = [x for x in oal if norm(x[1]['n']) in keys and not x[1].get('rv')]
    per_week = max(1.0, len(oal) / max(1, len({x[0] for x in oal})))
    s = min(int(round(len(mv) / per_week)), E - A)
    rec = {'shift_weeks': s, 'tracks': {}}

    for tr in TRACKS:
        if T(weeks[A], tr) is None: continue
        seq = sequence(tr)
        # the moved lessons: first teaching copy anywhere in weeks 1..Z (normally in the OA block)
        taken = {}
        for n in range(1, Z + 1):
            for st in (T(weeks[n], tr) or {}).get('st', []):
                k = norm(st.get('n'))
                if k in keys and k not in taken and core(st) and not st.get('rv'):
                    taken[k] = (n, st)
        moved = [taken[k] for k in keys if k in taken]
        early = [(n, st) for n, st in moved if n < A]
        for n, st in early:                     # (none expected) taken out of an earlier week
            T(weeks[n], tr)['st'].remove(st)
        mids = {id(st) for _, st in moved}
        oa_slots = [x[0] for x in seq if x[2] == 'oa']
        oa_items = [x for x in seq if x[2] == 'oa' and id(x[1]) not in mids]
        new = []                                 # [(week, st)] in teaching order
        for x in seq:
            if x[2] == 'pre': new.append((x[0], x[1]))
        for slot, x in zip(oa_slots, oa_items):
            wk = E - s if is_exam(x[1], 'OA') else min(slot, E - s)
            new.append((wk, x[1]))
        for x in seq:
            if x[2] == 'post' and id(x[1]) not in mids: new.append((x[0] - s, x[1]))
        span = list(range(Z - s, Z + 1))
        per = -(-len(keys) // len(span))         # the week comes from the lesson's place in MOVE, so it is the same
        out_rec = []                             # on every pacing (a lesson missing from a pacing leaves a gap)
        # right after the last domain assessment (before any review lessons that followed it in that week)
        at = max((j for j, (wk, x) in enumerate(new) if is_exam(x, last['dom'])), default=len(new) - 1) + 1
        for n0, st in moved:
            i = keys.index(norm(st['n']))
            wk = span[min(i // per, len(span) - 1)]
            new.insert(at, (wk, st)); at += 1; out_rec.append({'n': st['n'], 'from': W(n0), 'to': W(wk)})
        # rebuild weeks A..Z: core items in teaching order, then the week's own fixed items (MAP, Enrichment lessons)
        fixed = {n: [st for st in (T(weeks[n], tr) or {}).get('st', []) if not core(st)] for n in range(A, Z + 1)}
        pills = {n: list((T(weeks[n], tr) or {}).get('pl') or []) for n in range(A, Z + 1)}
        for n in range(A, Z + 1):
            t = T(weeks[n], tr)
            if t is None: continue
            t['st'] = [st for wk, st in new if wk == n] + fixed[n]
        if s:                                    # support pills move with their week's lessons
            for n in range(E + 1, Z + 1):
                if T(weeks[n - s], tr) is not None: T(weeks[n - s], tr)['pl'] = pills[n]
            for p_ in pills[E]:
                if p_ not in T(weeks[E - s], tr)['pl']: T(weeks[E - s], tr)['pl'].append(p_)
            # the OA weeks that drop out (E - s + 1 .. E - 1) held the moved lessons' support pills: the new block takes them
            dropped = []
            for n in range(E - s + 1, E):
                for p_ in pills[n]:
                    if p_ not in dropped and p_ not in T(weeks[E - s], tr)['pl']: dropped.append(p_)
            for n in range(Z - s + 1, Z + 1):
                if T(weeks[n], tr) is not None: T(weeks[n], tr)['pl'] = dropped if n == Z - s + 1 else []
        rec['tracks'][tr] = {'moved': out_rec, 'not_on_this_pacing': [t for t in MOVE[g] if norm(t) not in taken]}
    if s:                                        # week-level assessment flags move with their domains
        flags = {n: weeks[n].pop('exam') for n in range(E, Z + 1) if 'exam' in weeks[n]}
        for n, ex in flags.items():
            weeks[n - s]['exam'] = ex
    # units: OA ends s weeks earlier, later domains move up s weeks, the new block takes the end
    oa['z'] = W(E - s)
    for k, u in doms[oa_i + 1:]:
        u['a'], u['z'] = W(wn(u['a']) - s), W(wn(u['z']) - s)
    nk = str(max(int(k) for k in units if k.isdigit()) + 1)
    pw = sorted({c for t in TRACKS for w in G['weeks'] for st in (T(w, t) or {}).get('st', [])
                 if norm(st.get('n')) in keys and st.get('p') for c in st.get('c') or []})
    units[nk] = {'n': NAME, 'a': W(Z - s), 'z': W(Z), 'dom': 'OA', 'kind': 'domain', 'part': 2,
                 'strand': 'operations-algebra', 'pw': pw, 'pills': []}
    rec['units'] = {k: f"{u['n']}: {u['a']}-{u['z']}" for k, u in
                    sorted(units.items(), key=lambda x: (wn(x[1]['a']), x[1].get('kind') == 'enrich', x[0]))}
    log.append({g: rec})
    return True


def patch(P, log):
    changed = False
    for g in MOVE:
        changed |= patch_grade(g, P['grades'][g], log)
    return changed


def order_reviews(P, log):
    """Question 8: in every week of every grade and pacing, each review copy (st.rv) goes after the week's new lessons.
    A week is cut at its domain assessments and MAP entries first, so no lesson changes block. Stable, so safe to rerun."""
    changed = 0
    for g, G in P['grades'].items():
        for w in G['weeks']:
            for tr in TRACKS:
                t = T(w, tr)
                if not t or not t.get('st'): continue
                out, seg = [], []
                for st in t['st'] + [None]:
                    if st is None or st.get('f') in ('exam', 'map') or is_exam(st):
                        out += [x for x in seg if not x.get('rv')] + [x for x in seg if x.get('rv')]
                        seg = []
                        if st is not None: out.append(st)
                    else:
                        seg.append(st)
                if [id(x) for x in out] != [id(x) for x in t['st']]:
                    t['st'] = out; changed += 1
    if changed: log.append(f'reviews last in the week: {changed} week lists reordered')
    return bool(changed)


# Units tab (CURRICULUM): a core unit "Operations and Algebra" in each grade's OA domain holds the moved steps, so the
# unit map (handoff/team/tests/build_unit_map.py), the strand mapping and the unit assessments see the new unit.
# Its number is the unit id's last part (grade.domain.num): free numbers, so no id is reused. Grade 5's "Algebra" unit
# (G5.OA.2) is renamed and takes the steps; "Add or multiply?" stays the one step of Ratio (G5.OA.1). Units left with
# no step (supplement units) are removed.
CUR_UNIT = {'G2': 4, 'G3': 4, 'G4': 3, 'G5': 2}
CUR_KEEP = {('G5', norm('Add or multiply?'))}


def patch_curriculum(C, log):
    changed = False
    for g, num in CUR_UNIT.items():
        oa = [d for d in C['grades'][g]['domains'] if d.get('code') == 'OA'][0]
        if any(u['name'] == NAME for u in oa['coreUnits']):
            log.append(f'{g} Units tab: already done'); continue
        keys = [norm(t) for t in MOVE[g] if (g, norm(t)) not in CUR_KEEP]
        found = {}
        for d in C['grades'][g]['domains']:
            for u in d['coreUnits']:
                for s in list(u['steps']):
                    k = norm(s.get('title'))
                    if k in keys and k not in found:
                        found[k] = s; u['steps'].remove(s)
                        log.append(f'{g} Units tab: "{s["title"]}" from {d["code"]} unit {u["num"]} {u["name"]}')
        steps = [found[k] for k in keys if k in found]
        for i, s in enumerate(steps, 1):
            s['num'] = i
        tgt = [u for u in oa['coreUnits'] if u['num'] == num]
        if tgt:
            tgt[0]['name'] = NAME; tgt[0]['steps'] = steps + tgt[0]['steps']
            for i, s in enumerate(tgt[0]['steps'], 1): s['num'] = i
        else:
            oa['coreUnits'].append({'num': num, 'name': NAME, 'steps': steps})
        for d in C['grades'][g]['domains']:
            d['coreUnits'] = [u for u in d['coreUnits'] if u['steps']]
            d['coreUnits'].sort(key=lambda u: u['num'])
        changed = True
    return changed


# the site's app code (index.html <script id="__app">): 8 strands, the strand 8 icon, a part 2 block's end note,
# each CCSS domain once on the Overview. (old, new) pairs; a pair already applied is skipped.
APP = [
    ('// [color, short name, strand number of 7] (Tim: always say "strand", e.g. "Strand 1/7 · Place Value")',
     '// [color, short name, strand number of 8] (Tim: always say "strand", e.g. "Strand 1/8 · Place Value"; strand 8, Operations and Algebra, 4 Dec)'),
    ('"geometry": ["#2C3E50", "Geometry", 6], "statistics-data": ["#117A65", "Statistics", 7] };',
     '"geometry": ["#2C3E50", "Geometry", 6], "statistics-data": ["#117A65", "Statistics", 7],\n  "operations-algebra": ["#9B2C55", "Ops & Algebra", 8] };'),
    ('"Strand " + MA_STR[sl][2] + "/7 · "', '"Strand " + MA_STR[sl][2] + "/" + Object.keys(MA_STR).length + " · "'),
    ('" (one of 7, PK4 to Grade 5)"', '" (one of " + Object.keys(MA_STR).length + ", PK4 to Grade 5)"'),
    ('Intervention pathway: 7 strands from lessons/intervention/pathways.json', 'Intervention pathway: 8 strands from lessons/intervention/pathways.json'),
    ('  times: "<path d=\\"M18 6 6 18\\"/><path d=\\"m6 6 12 12\\"/>",',
     '  times: "<path d=\\"M18 6 6 18\\"/><path d=\\"m6 6 12 12\\"/>",\n  algebra: "<path d=\\"M8 21s-4-3-4-9 4-9 4-9\\"/><path d=\\"M16 3s4 3 4 9-4 9-4 9\\"/><line x1=\\"15\\" x2=\\"9\\" y1=\\"9\\" y2=\\"15\\"/><line x1=\\"9\\" x2=\\"15\\" y1=\\"9\\" y2=\\"15\\"/>",'),
    ('  const ex = exW.find(w => (DOMAINS[u.dom] || {}).name && String(w.exam.n).indexOf((DOMAINS[u.dom] || {}).name) >= 0) || exW[exW.length - 1];',
     '  // a part 2 block (Operations and Algebra, Tim 4 Dec) has no CCSS assessment of its own: the domain\'s is after part 1\n  const part1 = u.part === 2 ? plan.order.map(c => plan.blocks[c]).find(x => x.u.kind === "domain" && x.u.dom === u.dom && x.u.part !== 2) : null;\n  const ex = u.part === 2 ? null : exW.find(w => (DOMAINS[u.dom] || {}).name && String(w.exam.n).indexOf((DOMAINS[u.dom] || {}).name) >= 0) || exW[exW.length - 1];'),
    ('      !enrich && asA ? h("div", { className: "as-stopline", "data-block-stop": b,',
     '      !enrich && asA && u.part === 2 ? h("p", { className: "ll-help", "data-block-note": b }, "This block finishes " + ((DOMAINS[u.dom] || {}).name || "the domain") + ". Its CCSS assessment comes at the end of " + (part1 ? maBlockName(part1) : "the domain") + "; the unit post-assessment checks these lessons.") :\n      !enrich && asA ? h("div", { className: "as-stopline", "data-block-stop": b,'),
    ('const domains=units.filter(u=>u.kind==="domain").sort((a,b)=>a.a.localeCompare(b.a)).map(u=>data.domains.find(d=>d.code===u.dom)).filter(Boolean);',
     'const domains=units.filter(u=>u.kind==="domain").sort((a,b)=>a.a.localeCompare(b.a)).map(u=>data.domains.find(d=>d.code===u.dom)).filter((d,i,all)=>d&&all.indexOf(d)===i);'),
    # Question 8 (Tim, 4 Dec, "review lessons last in the week, labeled Review"): a review copy (st.rv) is never a unit
    # lesson; it keeps its own slot, does not count toward a unit's home block, and is labeled Review.
    ('const raw = maBlockSteps(pg, b, tr).map((st, i) => ({ st, i, id: x.kind === "enrich" ? "" : (LU[maNorm(st.n)] || "") }));\n    const cnt = {}; raw.forEach(r => { if (r.id) cnt[r.id] = (cnt[r.id] || 0) + 1; });',
     'const raw = maBlockSteps(pg, b, tr).map((st, i) => ({ st, i, id: x.kind === "enrich" ? "" : (LU[maNorm(st.n)] || ""), rv: !!st.rv }));\n    const cnt = {}; raw.forEach(r => { if (r.id && !r.rv) cnt[r.id] = (cnt[r.id] || 0) + 1; });   // review copies do not make a home'),
    ('B.raw.forEach(r => { if (r.id && (homes[r.id] || []).includes(b) && !main.includes(r.id)) main.push(r.id); });\n    const queue = main.flatMap(id => B.raw.filter(r => r.id === id));',
     'B.raw.forEach(r => { if (r.id && !r.rv && (homes[r.id] || []).includes(b) && !main.includes(r.id)) main.push(r.id); });\n    const queue = main.flatMap(id => B.raw.filter(r => r.id === id && !r.rv));'),
    ('      if (!(r.id && main.includes(r.id))) return Object.assign({}, r, { wk, other: true });',
     '      if (!(r.id && main.includes(r.id)) || r.rv) return Object.assign({}, r, { wk, other: true });   // a review keeps its slot'),
    ('      const I = r.id ? unitInfo[r.id] : null, nm = r.id ? ((UN[r.id] || {}).name || r.id) : "";\n      if (!r.id) { r.why = "Not in a unit yet";',
     '      const I = r.id ? unitInfo[r.id] : null, nm = r.id ? ((UN[r.id] || {}).name || r.id) : "";\n      if (r.st.rv) { r.why = "Review"; r.whyText = nm ? "Review of Unit: " + nm + (I ? ", taught in " + I.first.wk : "") : "A review lesson"; return; }\n      if (!r.id) { r.why = "Not in a unit yet";'),
]


def patch_app(s, log):
    for old, new in APP:
        if new in s: continue
        if s.count(old) != 1: raise SystemExit(f'app code: expected one copy of {old[:70]!r}')
        s = s.replace(old, new); log.append(f'app: {old[:60]}')
    return s


def main():
    dry = '--dry' in sys.argv
    s = open(SITE, encoding='utf-8').read()
    m = re.search(r'(<script id="__data"[^>]*>)(.*?)(</script>)', s, re.S)
    D = json.loads(gzip.decompress(base64.b64decode(m.group(2).strip())))
    log = []
    site_changed = patch(D['PACING'], log)
    clog = []
    site_changed |= patch_curriculum(D['CURRICULUM'], clog)
    rlog = []
    site_changed |= order_reviews(D['PACING'], rlog)
    P = json.load(open(PJ, encoding='utf-8'))
    log2 = []
    pj_changed = patch(P, log2)
    pj_changed |= order_reviews(P, [])
    print('; '.join(rlog))
    print(json.dumps(log, indent=1, ensure_ascii=False)[:6000])
    if dry:
        return
    if site_changed:
        blob = base64.b64encode(gzip.compress(json.dumps(D, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), 9, mtime=0)).decode()
        s = s[:m.start(2)] + blob + s[m.end(2):]
    alog = []
    s2 = patch_app(s, alog)
    if site_changed or alog:
        open(SITE, 'w', encoding='utf-8').write(s2)
        print(f'app code: {len(alog)} edits')
    if site_changed:
        os.makedirs(os.path.dirname(LOG), exist_ok=True)
        old = json.load(open(LOG, encoding='utf-8')) if os.path.exists(LOG) else {}
        done = lambda L: [x for x in L if not (isinstance(x, str) and x.endswith('already done'))]
        for k, L in (('site', log), ('pacing_json', log2), ('units_tab', clog), ('reviews', rlog)):
            if done(L): old[k] = L
        json.dump(old, open(LOG, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    if pj_changed:
        json.dump(P, open(PJ, 'w', encoding='utf-8'), ensure_ascii=False)
        sys.path.insert(0, HERE)
        import spaced
        json.dump(spaced.build_schedule(PJ), open(spaced.SCHEDULE, 'w', encoding='utf-8'), indent=0, ensure_ascii=False)
    print(f'site: {"patched" if site_changed else "no change"}; pacing.json: {"patched" if pj_changed else "no change"}')


if __name__ == '__main__':
    main()
