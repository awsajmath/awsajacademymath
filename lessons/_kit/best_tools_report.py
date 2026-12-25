"""Best-tools report across all lessons: how often each tool is chosen, above all the PLANNED tools (the build-priority
list), plus coverage (problems with 2-3 chosen best tools, support cards with a concrete and a visual tool).

    cd lessons/_kit && python3 best_tools_report.py              # summary + planned build-priority list
    python3 best_tools_report.py --all                           # also every built tool's counts
    python3 best_tools_report.py --missing [IDS...]              # every problem still missing best / support tools
    python3 best_tools_report.py --json out.json                 # the counts as JSON
    python3 best_tools_report.py G3_Fractions_on_a_number_line   # only these lessons

Counts: "best" = chosen in a problem's _gd(best=[...]) (rank 1 counts as first choice); "concrete" / "visual" = chosen as
the support card's concrete_tool / visual_tool. A problem with no best (falls back to its first tools) is not counted.
Spec: handoff/team/BESTTOOLS.md; catalogue: tools_catalog.py.
"""
import sys, json, collections, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import tools_catalog as TC


def gather(ids=None):
    import lessons
    Ls = [L for L in lessons.LESSONS if not ids or L['id'] in ids]
    use = collections.defaultdict(lambda: {'best': 0, 'first': 0, 'concrete': 0, 'visual': 0, 'lessons': set(), 'grades': collections.Counter()})
    cov = {'lessons': len(Ls), 'problems': 0, 'with_best': 0, 'fallback': 0, 'no_tools': 0, 'cards': 0, 'cards_ok': 0, 'lessons_done': 0}
    missing = []
    for L in Ls:
        done = True
        for lab, g in TC.problems(L):
            cov['problems'] += 1
            src, lst = TC.best_in(g)
            if src == 'best' and len(lst) >= 2: cov['with_best'] += 1
            elif src == 'tools': cov['fallback'] += 1
            elif src is None: cov['no_tools'] += 1
            if src == 'best':
                for r, t in enumerate(lst):
                    u = use[t['k']]; u['best'] += 1; u['first'] += r == 0; u['lessons'].add(L['id']); u['grades'][L['grade']] += 1
            if not (src == 'best' and len(lst) >= 2): done = False; missing.append((L['id'], lab, 'best'))
            st, has = TC.support_tools_in(g)
            if has:
                cov['cards'] += 1
                if st.get('concrete') and st.get('visual'): cov['cards_ok'] += 1
                else: done = False; missing.append((L['id'], lab, 'support'))
            for role in ('concrete', 'visual'):
                for t in st.get(role) or []:
                    u = use[t['k']]; u[role] += 1; u['lessons'].add(L['id']); u['grades'][L['grade']] += 1
        cov['lessons_done'] += done
    return use, cov, missing


def main(argv):
    ids = {a for a in argv if not a.startswith('--') and not a.endswith('.json')}
    use, cov, missing = gather(ids)
    p = cov['problems'] or 1
    print(f"{cov['lessons']} lessons, {cov['problems']} problems. Lessons fully done (every problem 2+ best tools and "
          f"every support card with a concrete and a visual tool): {cov['lessons_done']}")
    print(f"  best tools chosen (2+): {cov['with_best']} ({100 * cov['with_best'] / p:.0f}%); falling back to first tools: "
          f"{cov['fallback']}; no tools at all: {cov['no_tools']}")
    print(f"  support cards: {cov['cards']}, with concrete + visual tool: {cov['cards_ok']}")
    tot = lambda u: u['best'] + u['concrete'] + u['visual']
    print('\nPLANNED tools by times chosen (build priority; catalogue estimate in parentheses):')
    print(f"  {'key':18} {'total':>6} {'best':>5} {'1st':>4} {'conc':>5} {'vis':>4} {'lessons':>7}  est   name")
    rows = sorted(TC.PLANNED.values(), key=lambda t: (-tot(use[t['key']]) if t['key'] in use else 0, t['priority']))
    for t in rows:
        u = use.get(t['key']) or {'best': 0, 'first': 0, 'concrete': 0, 'visual': 0, 'lessons': set()}
        print(f"  {t['key']:18} {tot(u):6} {u['best']:5} {u['first']:4} {u['concrete']:5} {u['visual']:4} {len(u['lessons']):7}  "
              f"~{t['est_problems']:<5} {t['name']}")
    if '--all' in argv:
        print('\nBUILT tools by times chosen:')
        for k in sorted(TC.EXISTING, key=lambda k: -(tot(use[k]) if k in use else 0)):
            u = use.get(k)
            if u: print(f"  {k:18} {tot(u):6} {u['best']:5} {u['first']:4} {u['concrete']:5} {u['visual']:4} {len(u['lessons']):7}")
        unused = [k for k in TC.EXISTING if k not in use]
        print('  never chosen:', ', '.join(sorted(unused)))
    unknown = sorted(k for k in use if k not in TC.CATALOG)
    if unknown: print('\nUNKNOWN keys (not in the catalogue):', unknown)
    if '--missing' in argv:
        print(f'\nMissing ({len(missing)}):')
        for i, lab, what in missing: print(f'  {i} {lab}: {what}')
    j = next((a for a in argv if a.endswith('.json')), None)
    if '--json' in argv and j:
        json.dump({'coverage': cov, 'use': {k: dict(v, lessons=sorted(v['lessons']), grades=dict(v['grades'])) for k, v in use.items()}},
                  open(j, 'w'), indent=1)
        print('wrote', j)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
