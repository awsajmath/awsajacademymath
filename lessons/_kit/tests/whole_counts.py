#!/usr/bin/env python3
"""The "Counts as right" column of a key says the whole answer (27 Dec): some rows had only its first part ("4 ×" for
"4 × (8 + 5)", "True" for "True. False. True."), cut at the first bracket, full stop or "·".
Writes the row's own answer there and prints the key's notes pages again (key_actions.py build).
Usage: python3 lessons/_kit/tests/whole_counts.py            write
       python3 lessons/_kit/tests/whole_counts.py --check    list what is cut; exit 1 when anything is
Words added after the answer ("6. 3 + 6 = 9.", "bird (2)") are no part of it: those rows stay as they are."""
import glob, html, os, re, sys
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ROOT = os.path.dirname(os.path.dirname(K))
sys.path.insert(0, K)
ROW = re.compile(r'(<tr><td class="n">[^<]*</td><td class="ans">)(.*?)(</td><td>)(.*?)(</td>)', re.S)


def text(s): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()
def norm(s): return re.sub(r'\band\b|qr|[\s,.;:·*x×]', '', s.lower())


def cut(ans, cell):
    """True when no form in the cell is the whole answer and the first one is only a part of it"""
    if not cell or ';' in cell or cell.startswith('all of') or re.match(r'[a-h]\) ', ans): return False
    first = cell.split(' · ')[0].strip(); a, c = norm(ans), norm(cell)
    if a == c or not a.startswith(norm(first)) or len(norm(first)) >= len(a): return False
    if any(norm(x) == a for x in cell.split(' · ')) or c.startswith(a): return False
    if len(first) > 1 and (re.search(r'[+\-−×÷=]$', first) or first.count('(') > first.count(')')): return True
    main = re.sub(r'\s*\([^)]*\)', '', ans)                                      # a note in brackets is not a part of its own
    if ' · ' in main and norm(main) != norm(first): return True
    parts = [p for p in re.split(r'\.\s+', main) if p.strip(' .')]
    return len(parts) > 1 and (all(re.match(r'(True|False)\b', p) for p in parts) or all(re.match(r'[A-Z]: ', p) for p in parts))


def whole(ans):
    """the whole answer; a product with a bracket counts the other way round too"""
    a = re.sub(r'\.\s*$', '', ans); m = re.fullmatch(r'(\d+) × (\([^()=]+\))', a)
    return a + (f' · {m[2]} × {m[1]}' if m else '')


def fix(h):
    n = 0
    def one(m):
        nonlocal n
        if not cut(text(m[2]), text(m[4])): return m[0]
        n += 1
        return m[1] + m[2] + m[3] + whole(m[2]) + m[5]
    return ROW.sub(one, h), n


def notes_again(p):
    """print the notes pages again; a weekly quiz has no Recommended action table, so none is added to it"""
    import key_actions as KA
    add = KA.add
    if p not in KA.keys(): KA.add = lambda notes, *_: notes
    try: return KA.build(p)
    finally: KA.add = add


def main(check):
    done = []
    for p in sorted(glob.glob(os.path.join(ROOT, 'lessons', 'tests', '*', '*-key.html'))):
        h = open(p, encoding='utf-8').read(); h2, n = fix(h)
        if not n: continue
        if check:
            for m in ROW.finditer(h):
                if cut(text(m[2]), text(m[4])): print(os.path.relpath(p, ROOT), text(m[1]), '|', text(m[2]), '|', text(m[4]))
        else: open(p, 'w', encoding='utf-8').write(h2)
        done.append(p)
    print(len(done), 'keys with a cut answer' if check else 'keys written')
    if check or not done: return 1 if check and done else 0
    from multiprocessing import Pool
    bad = 0
    with Pool(4) as P:
        for p, msg in P.imap_unordered(notes_again, done):
            bad += msg.startswith('STOP'); print(os.path.relpath(p, ROOT), msg, flush=True)
    return 1 if bad else 0


if __name__ == '__main__': sys.exit(main('--check' in sys.argv))
