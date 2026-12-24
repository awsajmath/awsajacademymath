#!/usr/bin/env python3
"""Domain assessment on the LAST school day of its domain (Tim 23 Dec, re-audit card S01 = B).

Where a domain exam step is the first thing in a week (no lesson of its domain before it in that week) and the week
before still teaches that domain, the exam moves to the end of that earlier week. If that week holds the suggested unit
post-assessment of the same domain, the exam takes its place (the domain assessment covers the unit). A week with no
free school day keeps the exam on day 1 of the next week (the first day after the last lesson).
All three pacings (standard, priority, essential). Exams after other domains on purpose (G3 Base Ten after OA) stay.

    python3 lessons/_kit/testdays/exam_last_day.py [--dry]
then: sync_domain_tests.py, handoff/team/tests/build_unit_map.py, node lessons/_kit/build_calendar.js, publish.py --write
"""
import base64, gzip, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import lock_pacing as L                     # noqa: E402
import base_ten_first as B                  # noqa: E402

LESSON = lambda s: s.get('f') not in ('test', 'exam')


def move(P, g, tr, log):
    W = P['grades'][g]['weeks']
    for i in range(1, len(W)):
        st = (L.T(W[i], tr) or {}).get('st', [])
        for s in list(st):
            if s.get('f') != 'exam': continue
            d = B.dom(g, s); k = st.index(s)
            if any(LESSON(x) and B.dom(g, x) == d for x in st[:k]): continue
            if any(LESSON(x) for x in st[:k]): continue          # lessons of another domain come first: leave it
            prev = (L.T(W[i - 1], tr) or {}).get('st', [])
            if not any(LESSON(x) and B.dom(g, x) == d for x in prev): continue
            post = [x for x in prev if x.get('f') == 'test' and x.get('k') == 'upost' and (x.get('d') == d or (x.get('u') or '').split('.')[1:2] == [d])]
            days = (P['weekDates'].get(W[i - 1]['wk']) or {}).get('days', 5)
            if len(prev) - len(post[-1:]) + 1 > days:
                log.append(f"{g} {tr} {d}: stays {W[i]['wk']} day 1 (no free day in {W[i-1]['wk']}: {len(prev)} steps, {days} days)"); continue
            st.remove(s)
            if post:
                prev.remove(post[-1]); log.append(f"{g} {tr} {d}: {W[i]['wk']} -> {W[i-1]['wk']} last day, replaces '{post[-1].get('n')}'")
            else:
                log.append(f"{g} {tr} {d}: {W[i]['wk']} -> {W[i-1]['wk']} last day (added)")
            prev.append(s)


def main():
    dry = '--dry' in sys.argv
    text = open(L.SITE, encoding='utf-8').read(); m, D = L.load_site(text); P = D['PACING']; log = []
    for g in ['K', 'G1', 'G2', 'G3', 'G4', 'G5']:
        for tr in ('standard', 'priority', 'essential'): move(P, g, tr, log)
        B.units(P, g); B.exams(P, g)
    print('\n'.join(log)); print(len(log), 'moves')
    if dry: return
    Pj = json.load(open(L.PJ, encoding='utf-8'))
    for g in ['K', 'G1', 'G2', 'G3', 'G4', 'G5']: Pj['grades'][g] = json.loads(json.dumps(P['grades'][g]))
    blob = base64.b64encode(gzip.compress(json.dumps(D, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), 9, mtime=0)).decode()
    open(L.SITE, 'w', encoding='utf-8').write(text[:m.start(2)] + blob + text[m.end(2):])
    json.dump(Pj, open(L.PJ, 'w', encoding='utf-8'), ensure_ascii=False)
    import spaced
    json.dump(spaced.build_schedule(L.PJ), open(spaced.SCHEDULE, 'w', encoding='utf-8'), indent=0, ensure_ascii=False)


if __name__ == '__main__':
    main()
