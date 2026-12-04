"""every choice item in every lessons/tests/*/items.json: (1) at least one accept value is a choice (the Form can
mark a right option); (2) strict: every accept value is a choice; multi items must pass strict, have 2+ accept values
and no duplicate choices. Prints the counts and every failure of (1) and of the multi rules."""
import json, glob, sys
def walk(x):
    if isinstance(x, dict):
        if 'id' in x and 'kind' in x: yield x
        else:
            for v in x.values(): yield from walk(v)
    elif isinstance(x, list):
        for v in x: yield from walk(v)
n = one = strict = multi = 0; bad = []; dup = []
for p in sorted(glob.glob('lessons/tests/*/items.json')):
    for it in walk(json.load(open(p))):
        if it.get('kind') != 'choice': continue
        n += 1
        ch, acc = it.get('choices') or [], it.get('accept') or []
        if len(set(ch)) != len(ch): dup.append((p, it['id'], ch))
        if any(a in ch for a in acc): one += 1
        else: bad.append((p, it['id'], ch, acc))
        if acc and all(a in ch for a in acc): strict += 1
        if it.get('multi'):
            multi += 1
            if not (len(acc) >= 2 and all(a in ch for a in acc)): bad.append(('MULTI', p, it['id'], ch, acc))
print(f'choice items {n}; at least one accept value is a choice: {one}; every accept value is a choice: {strict}; multi (checkbox): {multi}')
print('no right option on the Form:', len([b for b in bad if b[0] != 'MULTI']), '| bad multi:', len([b for b in bad if b[0] == 'MULTI']), '| duplicate choices:', len(dup))
for b in bad + dup: print('  ', b)
