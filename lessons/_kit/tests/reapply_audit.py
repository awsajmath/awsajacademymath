"""Merge of fix-answer-choices into audit-assessments (4 Dec): the 13 units and 3 geometry rungs that hold a fixed
choice item are re-rendered by the generator (choice_fixes), which drops the audit's hand fixes in those folders.
This puts them back:
  items.json  every item the audit changed (vs BASE) gets the audit's changed fields, matched by (version, form,
              source lesson, problem, occurrence); the 24 fixed choice problems keep the generator's version.
  forms with no fixed item: paper, key, PDFs, cut-outs and items are the audit's (AUD) copies, unchanged.
  forms with a fixed item: the audit's HTML edits (BASE -> AUD) are re-applied to the new render where their
              surrounding text is found exactly once; the rest are listed (fix by hand).
Usage: python3 lessons/_kit/tests/reapply_audit.py BASE AUD folder [folder ...]   (run from the repo root)"""
import difflib, json, os, re, subprocess, sys
sys.path.insert(0, 'lessons/_kit')
from tests import choice_fixes as CF

TARGETS = set(CF.FIXES) | set(CF.SPLITS)
IGN = {'image', 'n', 'id'}


def show(rev, p):
    r = subprocess.run(['git', 'show', f'{rev}:{p}'], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def index(d):
    out = {}
    for vk, v in d.get('versions', {}).items():
        for fk, f in v['forms'].items():
            seen = {}
            for it in f['items']:
                s = it.get('source_lesson') or {}
                k = (s.get('id'), s.get('problem'))
                seen[k] = seen.get(k, 0) + 1
                out[(vk, fk, k, seen[k])] = it
    return out


def fixed_forms(d):
    return {(vk, fk) for vk, v in d.get('versions', {}).items() for fk, f in v['forms'].items()
            if any(((it.get('source_lesson') or {}).get('id'), (it.get('source_lesson') or {}).get('problem')) in TARGETS
                   or it.get('mistakes') or it.get('multi') for it in f['items'])}




def toks(s):
    return re.findall(r'<[^>]*>|[^<]+', s)


def rebase(base, aud, new, ctx=4):
    """apply the edits BASE -> AUD to NEW; returns (text, applied, missed)."""
    a, b = toks(base), toks(aud)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    ok = miss = 0; missed = []
    for op, i1, i2, j1, j2 in reversed(sm.get_opcodes()):
        if op == 'equal': continue
        for c in range(ctx, 40):
            pre, post = ''.join(a[max(0, i1 - c):i1]), ''.join(a[i2:i2 + c])
            old = pre + ''.join(a[i1:i2]) + post
            n = new.count(old)
            if n == 1:
                new = new.replace(old, pre + ''.join(b[j1:j2]) + post); ok += 1; break
            if n == 0: c = None; break
        else:
            c = None
        if c is None:
            miss += 1; missed.append((''.join(a[i1:i2])[:160], ''.join(b[j1:j2])[:160]))
    return new, ok, missed


def main(base, aud, folders):
    report = []
    for fo in folders:
        d = f'lessons/tests/{fo}'
        p = f'{d}/items.json'
        B, A, N = (json.loads(show(base, p)), json.loads(show(aud, p)), json.load(open(p, encoding='utf-8')))
        ib, ia, inn = index(B), index(A), index(N)
        ff = fixed_forms(N)
        # items: forms with no fixed item are the audit's copy
        for vk, v in N['versions'].items():
            for fk in v['forms']:
                if (vk, fk) not in ff and vk in A['versions'] and fk in A['versions'][vk]['forms']:
                    v['forms'][fk] = A['versions'][vk]['forms'][fk]
        inn = index(N)
        n_items = 0
        for k, x in ia.items():
            if (k[0], k[1]) not in ff: continue
            y0 = ib.get(k)
            if y0 is None or k not in inn: continue
            ch = {f for f in set(x) | set(y0) if f not in IGN and x.get(f) != y0.get(f)}
            if not ch: continue
            if k[2] in TARGETS or inn[k].get('mistakes') or inn[k].get('multi'):
                report.append(f'  target kept from generator: {fo} {x["id"]} audit had {sorted(ch)}'); continue
            for f in ch:
                if f in x: inn[k][f] = x[f]
                else: inn[k].pop(f, None)
            n_items += 1
        json.dump(N, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        # pages
        restored = rebased = 0
        for vk, v in N['versions'].items():
            for fk in v['forms']:
                stem = f'{d}/{vk}-{fk}'
                files = [stem + '.html', stem + '-key.html', stem + '.pdf', stem + '-key.pdf']
                if (vk, fk) not in ff:
                    have = [f for f in files if subprocess.run(['git', 'cat-file', '-e', f'{aud}:{f}']).returncode == 0]
                    pngs = [f'{d}/paper/{it["id"]}.png' for it in v['forms'][fk]['items']]
                    have += [f for f in pngs if subprocess.run(['git', 'cat-file', '-e', f'{aud}:{f}']).returncode == 0]
                    if have: subprocess.run(['git', 'checkout', aud, '--'] + have, check=True); restored += len(have)
                    continue
                for h in files[:2]:
                    bs, au = show(base, h), show(aud, h)
                    if bs is None or au is None or bs == au: continue
                    new = open(h, encoding='utf-8').read()
                    out, ok, missed = rebase(bs, au, new)
                    open(h, 'w', encoding='utf-8').write(out)
                    rebased += 1
                    report.append(f'  {h}: {ok} audit edits re-applied, {len(missed)} not found')
                    for m in missed: report.append(f'     MISSED {m[0]!r} -> {m[1]!r}')
        print(f'{fo}: {n_items} items re-patched, {restored} files restored from audit, {rebased} pages rebased, fixed forms {sorted(ff)}')
    print('\n'.join(report))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
