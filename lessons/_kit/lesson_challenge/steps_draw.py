"""The Steps of the challenge problems draw as they speak (Tim, 26 Dec).

    python3 steps_draw.py [--check]      then: python3 ../publish.py --write

run.py puts the marks of the finished picture on the last step only. steps_draw.json says what each earlier step already shows:
    "<slug>.<y or e>": {"of": ..., "steps": [[[marks of the last step, by number], [marks of this step only]], ...one per earlier step]}
The marks of this step only are count numbers, gold rings and lines that point (kinds: lc_draw.py). "last": a finished picture that
replaces the one of run.py. "pad" and "h": the card has no picture, so each step has a sheet of its own to draw on. "write": every picture written out in full (kinds: GH in player/cpa_types.js). "ask": the problem line with the choice the steps circle (askLine in probsteps.js). "of" is the problem these were drawn for (its steps and finished picture): when a problem is swapped or
reworded, it is left as it is and named here, so that it never gets the pictures of the old one. Safe to run again."""
import hashlib, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE)); WRITE = os.path.join(HERE, '../../steps-write')


def load(f): return json.load(open(f, encoding='utf-8'))
def parts(w): return w if isinstance(w, list) else [w]
def own(w): return next((x for x in parts(w) if isinstance(x, dict) and x.get('k') == 'own'), None)
def mark_of(steps, marks): return hashlib.md5(json.dumps([steps, marks]).encode()).hexdigest()[:10]


def draw(e, d):
    """one problem's written steps with their pictures; None when it is not the problem these were drawn for"""
    W = (e.get('pic') or {}).get('write') or []
    if 'write' in d: return d['write'] if len(W) == len(d['write']) and mark_of(e['steps'], []) == d['of'] else None
    if 'pad' in d:                             # no picture on the card: an empty sheet drawn on, over the number sentence
        if len(W) != len(d['pad']) or mark_of(e['steps'], []) != d['of']: return None
        return [[{'k': 'pad', 'h': d['h'], 'marks': m}, *[x for x in parts(w) if x.get('k') != 'pad']] for w, m in zip(W, d['pad'])]
    if len(W) != len(d['steps']) + 1 or not all(map(own, W)): return None
    M = own(W[-1]).get('marks') or []
    if mark_of(e['steps'], M) != d['of'] and M != d.get('last'): return None
    M = d.get('last', M); out, line = [], None
    for w, (shown, *only) in zip(W, d['steps']):
        marks = [M[i] for i in shown] + (only[0] if only else [])
        rest = [x for x in parts(w) if x is not own(w)]
        line = rest or line                    # the number sentence stays under the picture, so that the picture keeps its size
        out.append([{'k': 'own', **({'marks': marks} if marks else {})}, *(line or [])])
    out.append([{**x, 'marks': M} if x is own(W[-1]) else x for x in parts(W[-1])])
    return [w if len(w) > 1 else w[0] for w in out]


def main(check):
    import exit_match as EM
    D = load(os.path.join(HERE, 'steps_draw.json')); A = load(os.path.join(HERE, 'applied.json')); n, other = 0, []
    for slug in sorted({k.rsplit('.', 1)[0] for k in D}):
        f = os.path.join(WRITE, slug + '.json'); S = load(f); was = json.dumps(S)
        for p in A.get(slug, {}):
            d = D.get(f'{slug}.{p}'); e = S.get((A.get(slug, {}).get(p) or {}).get('q'))
            if not d: continue
            w = e and draw(e, d)
            if not w: other.append(f'{slug}.{p}'); continue
            n += e['pic']['write'] != w or e.get('ask') != d.get('ask', e.get('ask')); e['pic']['write'] = w
            if 'ask' in d: e['ask'] = d['ask']
        if json.dumps(S) != was and not check: EM.set_steps(f, S)
    print(n, 'problems', 'to draw' if check else 'drawn'); print(len(other), 'are another problem now:', *other)


if __name__ == '__main__': main('--check' in sys.argv)
