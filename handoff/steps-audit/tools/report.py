# python3 report.py before.jsonl after.jsonl OUTDIR : counts per check / grade / picture kind, before and after; hits.csv
import json, sys, collections, csv, re, os
B, A, OUT = sys.argv[1:4]
NAMES = {1: 'every problem has Steps', 2: 'every step changes the picture', 3: "the problem's own picture, big (no thumbnail)",
         4: 'starts at the beginning', 5: 'one hop / one piece per Next', 6: 'never the answer early', 7: 'sequences: predict, then fill',
         8: 'number lines: labelled ticks, given blue, answer green', 9: 'shape and colour patterns', 10: 'art (style A, shared clock, no grey, big)',
         11: 'problem line: no glyph, the real answer box', 12: 'last step fills the box (green) with the key', 13: 'fits 1366 and 1920, last step in view',
         14: 'the guide follows each step (SAY)'}
def load(f):
    rs = [json.loads(l) for l in open(f) if l.strip()]
    probs = [r for r in rs if r.get('vw') == 1366]
    big = {(r['slug'], r['q']): r for r in rs if r.get('vw') == 1920}
    out = []
    for r in probs:
        hits = list(r.get('hits', []))
        b = big.get((r['slug'], r['q']))
        if b: hits += [[c, d + ' (1920)'] for c, d in b.get('hits', []) if c == 13]
        out.append((r, hits))
    return out
def grade(s): return s.split('-')[0].upper()
def tally(rows):
    per = collections.Counter(); hitsN = collections.Counter(); g = collections.defaultdict(collections.Counter); v = collections.defaultdict(collections.Counter)
    gp = collections.Counter(); vp = collections.Counter(); anyp = 0
    for r, hs in rows:
        gp[grade(r['slug'])] += 1; vp[r.get('vis') or '(none)'] += 1
        cs = set(c for c, _ in hs)
        if cs: anyp += 1
        for c in cs: per[c] += 1; g[grade(r['slug'])][c] += 1; v[r.get('vis') or '(none)'][c] += 1
        for c, _ in hs: hitsN[c] += 1
    return per, hitsN, g, v, gp, vp, anyp
b, a = load(B), load(A)
tb, ta = tally(b), tally(a)
L = []
L.append(f"Problems audited: before {len(b)}, after {len(a)} (lessons: before {len(set(r['slug'] for r, _ in b))}, after {len(set(r['slug'] for r, _ in a))}).")
L.append(f"Problems with at least one hit: before {tb[6]}, after {ta[6]}.")
L.append('')
L.append('| # | Check | Problems before | Problems after | Hits before | Hits after |')
L.append('|---|---|---|---|---|---|')
for c in range(1, 15):
    L.append(f'| {c} | {NAMES[c]} | {tb[0][c]} | {ta[0][c]} | {tb[1][c]} | {ta[1][c]} |')
L.append('')
L.append('By grade (problems with a hit on any check, and the problems audited):')
L.append('')
L.append('| Grade | Problems | With a hit before | With a hit after | ' + ' | '.join(f'C{c} b/a' for c in range(1, 15)) + ' |')
L.append('|---|---|---|---|' + '---|' * 14)
for gname in ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']:
    if not tb[4][gname] and not ta[4][gname]: continue
    hb = sum(1 for r, hs in b if grade(r['slug']) == gname and hs); ha = sum(1 for r, hs in a if grade(r['slug']) == gname and hs)
    L.append(f'| {gname} | {ta[4][gname]} | {hb} | {ha} | ' + ' | '.join(f'{tb[2][gname][c]}/{ta[2][gname][c]}' for c in range(1, 15)) + ' |')
L.append('')
L.append('By picture kind (the Steps visual; "before" is the kind main drew, "after" the kind this branch draws):')
L.append('')
L.append('| Kind | Problems before | Problems after | With a hit before | With a hit after |')
L.append('|---|---|---|---|---|')
kinds = sorted(set(tb[5]) | set(ta[5]), key=lambda k: -(ta[5][k] + tb[5][k]))
for k in kinds:
    hb = sum(1 for r, hs in b if (r.get('vis') or '(none)') == k and hs); ha = sum(1 for r, hs in a if (r.get('vis') or '(none)') == k and hs)
    L.append(f'| {k} | {tb[5][k]} | {ta[5][k]} | {hb} | {ha} |')
L.append('')
L.append('After: what is left, by reason:')
L.append('')
sub = collections.Counter()
for r, hs in a:
    for c, d in hs: sub[(c, re.sub(r'step \d+', 'step N', re.sub(r'\d[\d,]*', '#', d)))] += 1
L.append('| # | Reason | Hits |')
L.append('|---|---|---|')
for (c, d), n in sorted(sub.items(), key=lambda x: (x[0][0], -x[1])): L.append(f'| {c} | {d} | {n} |')
open(os.path.join(OUT, 'counts.md'), 'w').write('\n'.join(L) + '\n')
with open(os.path.join(OUT, 'hits.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['phase', 'grade', 'lesson', 'problem', 'label', 'steps_kind', 'source', 'check', 'check_name', 'detail', 'prompt'])
    for phase, rows in (('before', b), ('after', a)):
        for r, hs in rows:
            for c, d in hs: w.writerow([phase, grade(r['slug']), r['slug'], r['q'], r.get('label', ''), r.get('vis') or '', r.get('source') or '', c, NAMES[c], d, (r.get('prompt') or '')[:160]])
print('\n'.join(L[:24]))
