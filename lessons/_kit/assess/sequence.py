#!/usr/bin/env python3
"""One sequence for every assessment (Tim 13 Dec: rebuild all assessments from the current lesson order and pacing).

Reads what the site renders, so a pacing change only means re-running the builders:
  * grade level: index.html __data PACING (per grade, week, pacing: st[] steps) + PACING units (domain blocks)
  * pathway: lessons/intervention/pathways.json (strands -> grade rungs -> steps)
Each pacing step is matched to its lesson folder by title (the folder's <title>), the same rule as the L8 site inventory.

    python3 lessons/_kit/assess/sequence.py            # writes lessons/_kit/assess/sequence.json and prints counts
"""
import base64, collections, glob, gzip, html, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
GR = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']
GI = {g: i for i, g in enumerate(GR)}
TRACKS = ('standard', 'priority', 'essential')
SKIP = re.compile(r'Domain exam|MAP Growth|assessment|quiz', re.I)


def site_data(root=ROOT):
    s = open(os.path.join(root, 'index.html'), encoding='utf-8').read()
    blob = re.search(r'<script id="__data"[^>]*>(.*?)</script>', s, re.S).group(1).strip()
    return json.loads(gzip.decompress(base64.b64decode(blob)))


def norm(t):
    t = t.lower().replace('–', '-').replace('—', '-')
    t = re.sub(r'\(us: dollars & cents\)|\(riyals and dirhams\)|us dollars cents', '', t)
    t = t.replace('pounds', 'riyals').replace('pence', 'dirhams').replace('pound', 'riyal')
    return re.sub(r'[^a-z0-9]+', ' ', t).strip()


def lesson_titles(root=ROOT):
    """slug -> (grade, title) from each lesson folder's <title>Title · Grade N</title>."""
    out = {}
    for f in glob.glob(os.path.join(root, 'lessons', '*', 'index.html')):
        slug = os.path.basename(os.path.dirname(f))
        g = slug.split('-')[0].upper()
        if g not in GI: continue
        m = re.search(r'<title>([^<]*)', open(f, encoding='utf-8', errors='replace').read(4000))
        if not m: continue
        out[slug] = (g, html.unescape(m.group(1)).split(' · ')[0].strip())
    return out


class Finder:
    def __init__(self, titles):
        self.own, self.any = {}, collections.defaultdict(list)
        for slug, (g, t) in titles.items():
            self.own[(g, norm(t))] = slug
            self.any[norm(t)].append((g, slug))

    def __call__(self, g, name):
        n = norm(name)
        if (g, n) in self.own: return self.own[(g, n)]
        c = self.any.get(n)
        if not c: return None
        return sorted(c, key=lambda x: (GI[x[0]] > GI[g], abs(GI[x[0]] - GI[g])))[0][1]


def build(root=ROOT):
    d = site_data(root); P = d['PACING']
    find = Finder(lesson_titles(root))
    seq = {'grades': {}, 'pathway': [], 'unmatched': []}
    for g in GR:
        G = P['grades'][g]
        blocks = []
        for k, u in sorted(G['units'].items(), key=lambda kv: int(kv[1]['a'][1:])):
            blocks.append({'id': k, 'name': u.get('n', ''), 'domain': (u.get('dom') or 'E') if g != 'PK' else u.get('n', ''),
                           'from': u['a'], 'to': u['z']})
        def block_of(wk):
            w = int(wk[1:])
            for b in blocks:
                if int(b['from'][1:]) <= w <= int(b['to'][1:]): return b['id']
            return None
        weeks = []
        for w in G['weeks']:
            row = {'wk': w['wk'], 'block': block_of(w['wk'])}
            for tr in TRACKS:
                x = (w.get('t') or {}).get(tr) or ((w.get('t') or {}).get('intervention') if tr == 'essential' else None) or {}
                items = []
                for st in x.get('st', []):
                    if SKIP.search(st.get('n', '')):
                        items.append({'event': st['n']}); continue
                    slug = find(g, st['n'])
                    if not slug: seq['unmatched'].append([g, w['wk'], tr, st['n']])
                    items.append({'slug': slug, 'name': st['n'], 'ccss': st.get('c', []), 'review': bool(st.get('rv'))})
                row[tr] = items
            weeks.append(row)
        seq['grades'][g] = {'blocks': blocks, 'weeks': weeks}
    pw = json.load(open(os.path.join(root, 'lessons', 'intervention', 'pathways.json'), encoding='utf-8'))
    for s in pw['strands']:
        seq['pathway'].append({'id': s['id'], 'name': s['name'], 'rungs': [
            {'grade': r['grade'], 'steps': [{'slug': x['step'], 'title': x.get('title'), 'kind': x.get('kind'),
                                             'critical': bool(x.get('critical')), 'short': bool(x.get('short')), 'ccss': x.get('ccss')} for x in r['steps']]}
            for r in s['rungs']]})
    return seq


def first_taught(seq, g, tr):
    """slug -> first week (int) the pacing teaches it (not a review)."""
    out = {}
    for w in seq['grades'][g]['weeks']:
        for it in w[tr]:
            if it.get('slug') and not it['review'] and it['slug'] not in out: out[it['slug']] = int(w['wk'][1:])
    return out


if __name__ == '__main__':
    seq = build()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sequence.json')
    json.dump(seq, open(out, 'w'), indent=0)
    for g in GR:
        c = {tr: sum(1 for w in seq['grades'][g]['weeks'] for it in w[tr] if it.get('slug') and not it['review']) for tr in TRACKS}
        print(g, len(seq['grades'][g]['blocks']), 'blocks', c)
    print('pathway strands', len(seq['pathway']), 'steps', sum(len(r['steps']) for s in seq['pathway'] for r in s['rungs']))
    print('unmatched steps', len(seq['unmatched']), seq['unmatched'][:8])
