"""Strand coverage check (HANDOFF_STREAMS section 2.3).

    python3 lessons/_kit/strands/coverage_check.py        # writes coverage.md; exit 1 if a Leftover has no exception

Inputs: ccss_k5.json (every CCSS K-5 cluster, standard and sub-standard with its strand), units.json (Sheet Units tab),
the site's published small steps (lessons.py, enrichment skipped) mapped to a Sheet unit by strandlib.map_steps()
(pacing calendar week window + the site's own unit lists), and coverage_exceptions.json (reasons Tim has approved).

Leftovers (each must be fixed or listed in coverage_exceptions.json with a reason):
  - step-no-unit       a step that is on no unit (not on the calendar and not in a site unit): no strand
  - step-two-strands   a step whose calendar weeks sit in Sheet units of two strands and CCSS does not decide
  - step-off-grade     a step carrying a code above Grade 5 (6.RP, 6.NS, ...)
  - code-unknown       a code on a step or unit that is not in ccss_k5.json (typo or off-grade)
  - unit-off-grade     a Sheet unit listing a code above Grade 5
Information only (not Leftovers): standards no step teaches on grade, standards whose steps sit in another strand.
"""
import json, os, sys
from collections import Counter, defaultdict
import strandlib as S

OFFMOVE = (' (it carries a next-grade CCSS code: probably taken off the calendar in the 27 Nov off-grade move)')
STRAND_ORDER = [s['name'] for s in S.units()['strands']]


def gnum(c):
    """Grade number of a code (K = 0), None if it has no grade prefix."""
    g = S.code_grade(c)
    return None if not g else 0 if g == 'K' else int(g[1:])


def ccss():
    d = S.jload(os.path.join(S.HERE, 'ccss_k5.json'))
    return d, {s['code']: s for s in d['standards']}


def proposed_strand(r, C):
    """For a step with no unit: the strand most of its CCSS codes point to (on-grade codes first)."""
    t = S.norm(r['title'])
    if 'decimal' in t or 'percent' in t: return 'Fractions, Decimals and Percentages'
    codes = [S.std_of(c) for c in r['ccss']]
    pick = [c for c in codes if S.code_grade(c) == r['grade']] or codes
    votes = Counter(C[c]['strand'] for c in pick if c in C)
    if not votes and any(c.startswith('6.RP') for c in codes): return 'Fractions, Decimals and Percentages'
    if not votes: return None
    return votes.most_common(1)[0][0]


def analyse():
    d, C = ccss()
    U = S.units()['units']
    steps = S.map_steps()
    left = []      # (key, kind, what, proposed reason)
    for r in steps.values():
        if r['unit'] is None and not r['tie']: r['proposed_strand'] = proposed_strand(r, C)
    for r in steps.values():     # no CCSS and no keyword: the proposal of its WRM block siblings
        if r['unit'] is None and not r['tie'] and not r['proposed_strand'] and r['block']:
            v = Counter(x['proposed_strand'] for x in steps.values() if x['block'] == r['block'] and x['grade'] == r['grade'] and x.get('proposed_strand'))
            r['proposed_strand'] = v.most_common(1)[0][0] if v else None
    for r in steps.values():
        if r['unit'] is None and not r['tie']:
            left.append((r['slug'], 'step-no-unit', f"{r['grade']} {r['title']} ({r['wrm'] or 'no WRM step'}); CCSS {', '.join(r['ccss']) or 'none'}",
                         f"On no pacing and in no site unit{OFFMOVE if r['ccss'] and max(gnum(c) or 0 for c in r['ccss']) > S.GN[r['grade']] - 1 and S.GN[r['grade']] > 1 else ''}. "
                         f"Proposed: keep as an extra lesson in {r['proposed_strand'] or 'no strand'} (for the Intervention stream), or add it to a unit."))
        if r['tie']:
            left.append((r['slug'], 'step-two-strands', f"{r['grade']} {r['title']}: calendar weeks {r['weeks']} sit in {', '.join(r['tie'])}",
                         'Pick the unit; the calendar week sits in two Sheet unit windows.'))
        hi = [c for c in r['ccss'] if (gnum(c) or 0) > 5]
        if hi:
            why = ('Percentages: CCSS puts percent in 6.RP, but the strand is named Fractions, Decimals and Percentages and WRM teaches it. '
                   'Proposed: keep as an off-grade extension; no percentages in strand-test items before G6 (handoff 14, A8).'
                   if any(c.startswith('6.RP') for c in hi) else
                   'Common factors and multiples: 6.NS.B.4 (GCF, LCM) sits beside the on-grade factor work. '
                   'Proposed: keep as an extension; strand tests use only the on-grade codes.')
            left.append((r['slug'] + ' (off-grade)', 'step-off-grade', f"{r['grade']} {r['title']}: {', '.join(hi)}", why))
        for c in r['ccss']:
            if c not in C and gnum(c) is not None and gnum(c) <= 5:
                left.append((f"{r['slug']} {c}", 'code-unknown', f"{r['grade']} {r['title']}: {c} is not a CCSS K-5 code", 'Fix the code in the lesson def.'))
    for u in U:
        for c in u['ccss']:
            if (gnum(c) or 0) > 5:
                left.append((f"{u['unit']} {c}", 'unit-off-grade', f"{u['unit']} {u['name']}: {c}", 'Sheet unit lists an off-grade code.'))
            elif c not in C:
                left.append((f"{u['unit']} {c}", 'code-unknown', f"{u['unit']} {u['name']}: {c} is not a CCSS K-5 code", 'Fix the code in the Sheet.'))
    return d, C, U, steps, left


def main():
    d, C, U, steps, left = analyse()
    exc = S.jload(os.path.join(S.HERE, 'coverage_exceptions.json'))
    approved = {e['key']: e for e in exc.get('exceptions', []) if e.get('reason')}
    open_left = [l for l in left if l[0] not in approved]
    # who teaches each standard (on-grade codes on steps, at standard level)
    taught = defaultdict(list)
    for r in steps.values():
        for c in r['ccss']:
            taught[S.std_of(c)].append(r)
    unit_codes = defaultdict(list)
    for u in U:
        for c in u['ccss']: unit_codes[S.std_of(c)].append(u['unit'])
    o = ['# Strand coverage', '',
         'Built by `lessons/_kit/strands/coverage_check.py` from `ccss_k5.json`, `units.json` (the record template\'s Units tab) and the '
         'published small steps on the site (enrichment lessons skipped). Each step is placed in a Sheet unit by its pacing calendar week '
         'and the site\'s own unit lists (`strandlib.map_steps()`), and takes that unit\'s strand.', '']
    std = [s for s in d['standards'] if s['level'] == 'standard']
    o += ['## Summary', '', f"- CCSS K-5: {d['counts']['clusters']} clusters, {d['counts']['standards']} standards, {d['counts']['sub_standards']} sub-standards.",
          f"- Sheet units: {len(U)} (the handoff says 96; the Sheet has {len(U)}, and the Sheet is the source of truth).",
          f"- Published small steps (not enrichment): {len(steps)}.",
          f"- Leftovers: {len(left)} ({len(left) - len(open_left)} with an approved exception, {len(open_left)} open).", '',
          '| Strand | Standards | Sub-standards | Steps | Steps by grade (PK K G1 G2 G3 G4 G5) |', '|---|---|---|---|---|']
    for sn in STRAND_ORDER:
        ss = [r for r in steps.values() if (r['strand'] or r.get('proposed_strand')) == sn]
        bg = Counter(r['grade'] for r in ss)
        o.append(f"| {sn} | {sum(1 for s in std if s['strand'] == sn)} | {sum(1 for s in d['standards'] if s['level'] == 'sub' and s['strand'] == sn)} | "
                 f"{len(ss)} | {' '.join(str(bg.get(g, 0)) for g in S.GRADES)} |")
    o += ['', 'Step counts include steps with no unit at their proposed strand (see Leftovers).', '']
    # standards
    o += ['## Standards', '', '| Code | Level | Strand | Short wording | Sheet units | Steps (on any grade) |', '|---|---|---|---|---|---|']
    for cl in d['clusters']:
        ss = sorted({s['strand'] for s in d['standards'] if s['cluster'] == cl['code']}, key=STRAND_ORDER.index)
        o.append(f"| **{cl['code']}** | cluster | {'; '.join(ss)} | {cl['heading']} | | |")
        for s in d['standards']:
            if s['cluster'] != cl['code']: continue
            if s['level'] == 'sub':
                n = sum(1 for r in steps.values() if s['code'] in r['ccss'])
                o.append(f"| {s['code']} | sub | {s['strand']} | (part of {s['parent']}) | | {n or ''} |")
                continue
            n = len(taught.get(s['code'], []))
            o.append(f"| {s['code']} | standard | {s['strand']} | {s['text']} | {', '.join(sorted(set(unit_codes.get(s['code'], []))))} | {n or ''} |")
    # info: gaps and cross-strand
    gaps = [s for s in std if not any(S.code_grade(s['code']) == r['grade'] or (r['grade'] == 'PK' and s['grade'] == 'K') for r in taught.get(s['code'], []))]
    o += ['', '## Information: standards with no on-grade step', '',
          'Not a Leftover (each still has a strand). These standards are not tagged on any published step of their own grade:', '']
    o += [f"- {s['code']} ({s['strand']}): {s['text']}" for s in gaps] or ['- none']
    sib = [r for r in steps.values() if (r['how'] or '').startswith('WRM block sibling')]
    o += ['', '## Information: steps placed by their WRM block (not on any pacing)', '',
          'Published lessons that are on no pacing calendar and in no site unit. They take the unit of the other lessons from the same WRM block. '
          'Not Leftovers, but Tim may want them on a pacing or marked as extra lessons:', '']
    o += [f"- {r['slug']} -> {r['unit']} ({r['strand']})" for r in sib] or ['- none']
    cross = []
    for s in std:
        rs = [r for r in taught.get(s['code'], []) if r['strand']]
        if rs and not any(r['strand'] == s['strand'] for r in rs):
            cross.append(f"- {s['code']} (home strand {s['strand']}): taught only in {', '.join(sorted(Counter(r['strand'] for r in rs)))}")
    o += ['', '## Information: standards taught only in another strand', '',
          'The standard\'s home strand (ccss_k5.json) differs from the strand of every step that carries it. Worth a look when strand tests are written:', '']
    o += cross or ['- none']
    # steps
    o += ['', '## Small steps', '', 'How: "site unit" = the site\'s own unit list (the Units tab on the site); "calendar" = the step\'s week on the pacing '
          'calendar sits in that Sheet unit\'s window.', '']
    for g in S.GRADES:
        rs = [r for r in steps.values() if r['grade'] == g]
        o += [f'### {g} ({len(rs)} steps)', '', '| Step (slug) | Title | Unit | Strand | CCSS | How |', '|---|---|---|---|---|---|']
        for r in sorted(rs, key=lambda r: (r['unit'] or 'zz', r['weeks'][:1] or [99], r['slug'])):
            st = r['strand'] or (f"(proposed) {r.get('proposed_strand')}" if r.get('proposed_strand') else 'none')
            o.append(f"| {r['slug']} | {r['title']} | {r['unit'] or ('tie: ' + ', '.join(r['tie']) if r['tie'] else 'none')} | {st} | {', '.join(r['ccss'])} | {r['how'] or 'not on calendar, no site unit'} |")
        o.append('')
    # leftovers
    o += ['## Leftovers', '', 'Each item needs a fix or an exception in `coverage_exceptions.json` with a reason Tim has approved. '
          'The file is empty: the reasons below are proposals only.', '']
    by = defaultdict(list)
    for l in left: by[l[1]].append(l)
    for k, rows in by.items():
        o += [f'### {k} ({len(rows)})', '', '| Key | Item | Proposed exception reason | Approved |', '|---|---|---|---|']
        o += [f"| {key} | {what} | {why} | {'yes' if key in approved else 'no'} |" for key, _, what, why in rows]
        o.append('')
    if not left: o.append('None.')
    txt = '\n'.join(o).replace('\u2014', ',') + '\n'
    open(os.path.join(S.HERE, 'coverage.md'), 'w', encoding='utf-8').write(txt)
    print(f"coverage.md: {len(std)} standards, {len(steps)} steps, {len(left)} leftovers, {len(open_left)} without an approved exception")
    for k, rows in by.items(): print(f'  {k}: {len(rows)}')
    return 1 if open_left else 0


if __name__ == '__main__':
    sys.exit(main())
