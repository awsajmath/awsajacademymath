"""Every lesson's problem links (index.html sheetMap: problem -> page and box on sheet.pdf) still land on their problem:
inside each box on sheet.pdf are that problem's own words (from its cell in sheet.html), and no other problem's.
usage: python3 lessons/_kit/handoff/team/tests/links_land_scan.py REPO [slug ...]   (no slugs: every lesson with a sheet.pdf and a sheetMap)"""
import json, os, re, subprocess, sys, html as H
from collections import Counter
repo = sys.argv[1]; L = os.path.join(repo, 'lessons')
slugs = sys.argv[2:] or sorted(s for s in os.listdir(L) if os.path.isfile(os.path.join(L, s, 'sheet.pdf')) and os.path.isfile(os.path.join(L, s, 'index.html')))
STOP = {'the', 'and', 'of', 'to', 'in', 'is', 'a', 'it', 'on', 'for', 'how', 'many', 'what', 'write', 'circle', 'complete', 'find'}
tok = lambda s: [w.lower() for w in re.findall(r'[A-Za-z]{2,}|\d{2,}', s)]


def cells(sh):
    out = {}
    for m in re.finditer(r'<div\b[^>]*data-q="([^"]+)"[^>]*>', sh):
        depth, end = 0, len(sh)
        for t in re.finditer(r'<div\b[^>]*>|</div>', sh[m.start():]):
            depth += -1 if t.group() == '</div>' else 1
            if depth == 0: end = m.start() + t.end(); break
        inner = re.sub(r'<style.*?</style>|<svg\b.*?</svg>', ' ', sh[m.end():end], flags=re.S)
        out[m.group(1)] = tok(H.unescape(re.sub(r'<[^>]+>', ' ', inner)))
    return out


bad, n, nl = [], 0, 0
for s in slugs:
    t = open(os.path.join(L, s, 'index.html'), encoding='utf-8').read()
    m = re.search(r'Object\.assign\(window\.LESSON, (\{.*?\})\);</script>', t, re.S)
    if not m: continue
    M = json.loads(m.group(1)).get('sheetMap') or []
    if not M: continue
    C = cells(open(os.path.join(L, s, 'sheet.html'), encoding='utf-8').read())
    x = subprocess.run(['pdftotext', '-bbox', os.path.join(L, s, 'sheet.pdf'), '-'], capture_output=True, text=True).stdout
    pages = []
    for pg in re.finditer(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>', x, re.S):
        W, Hh = float(pg.group(1)), float(pg.group(2))
        pages.append([((float(a) + float(c)) / 2 / W, (float(b) + float(d)) / 2 / Hh, H.unescape(w)) for a, b, c, d, w in
                      re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>', pg.group(3))])
    nl += 1
    # a problem's key words: its words that no other problem on the sheet has
    allc = Counter(w for q in C for w in set(C[q]))
    for e in M:
        n += 1
        own = [w for w in dict.fromkeys(C.get(e['q'], [])) if w not in STOP and allc[w] == 1][:6]
        if e['p'] >= len(pages): bad.append((s, e['q'], 'no page')); continue
        if e['q'] not in C: bad.append((s, e['q'], 'not on the sheet')); continue
        inside = set(tok(' '.join(w for cx, cy, w in pages[e['p']] if e['l'] <= cx <= e['r'] and e['t'] <= cy <= e['b'])))
        others = [o for o in M if o['q'] != e['q'] and o['p'] == e['p']]
        foreign = [(o['q'], w) for o in others for w in [w for w in dict.fromkeys(C.get(o['q'], [])) if w not in STOP and allc[w] == 1][:6]
                   if w in inside and not (o['l'] < e['r'] and o['r'] > e['l'] and o['t'] < e['b'] and o['b'] > e['t'])]
        if own and sum(w in inside for w in own) / len(own) < .6: bad.append((s, e['q'], 'own words missing', own, sorted(inside)[:8]))
        elif foreign: bad.append((s, e['q'], 'other problems inside', foreign[:4]))
print(f'{nl} lessons, {n} problem links; {len(bad)} do not land on their problem')
for b in bad[:40]: print('  ', b)
