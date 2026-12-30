#!/usr/bin/env python3
"""A real reason and a Class echo for every homework question (Ana, 29 Dec 2026: "Give homework Steps a real reason and a Class
echo, one kind of question at a time").

The end of a homework Steps window said "Why? Point to the whole bar." An order is not a reason. Each question in
lessons/papers/<lesson>/homework-*.json, and each quick fact of the fluency ladders that a homework shows, now carries

  why    the reason the answer is right, in 1 or 2 short sentences
  echo   the Class echo in the form of students_say (handoff/teacher-wording/STUDENTS_SAY_GUIDE.md):  idea | answer
         " / " cuts a line into chunks of at most 7 spoken words, *word* is the key word, [x] is the answer

They are written by KIND of question (homework_kinds.py: "8 + ? = 10", "3 L = ? mL", "Circle the longer pencil."), with the numbers of the
question worked out here and held against its key. A question that comes from its lesson's Check can use the reason written by
hand for that problem (lessons/steps-write, lessons/_kit/students_say). Nothing is guessed: a question that no kind knows is listed.

    python3 lessons/_kit/homework_why.py             what would change, and every question with no reason
    python3 lessons/_kit/homework_why.py --write     write the papers and ladders      then publish.py --write
    python3 lessons/_kit/homework_why.py --check     ends with 1 when a question has no reason, an order for one, or a wrong form
"""
import collections, glob, json, os, re, sys

B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
import homework_kinds as K

SITE = os.path.dirname(B)
ORDER = re.compile(r'\b(point to|look at the picture|see the picture)\b', re.I)
CHUNK, LINE, WHY = 7, 4, 110


def papers():
    for p in sorted(glob.glob(os.path.join(SITE, 'papers', '*', 'homework-*.json'))):
        yield p, os.path.basename(os.path.dirname(p))
    for p in sorted(glob.glob(os.path.join(SITE, 'papers', 'fluency', '*.json'))):
        yield p, ''


def items(d):
    for s in d.get('sections') or []: yield from s.get('items') or []
    yield from d.get('items') or []
    for l in d.get('levels') or []:
        if isinstance(l, dict): yield from (l.get('items') or []) + (l.get('items_support') or [])


def spoken(c):
    """the words the class says in a chunk (a number or a sign is a word; the answer's brackets and stars are not)"""
    c = re.sub(r'[*\[\]]', '', c)
    return len(re.findall(r'\d[\d,.]*(?:/\d+)?|[+−×÷=<>°%]|[A-Za-z][\w’\'²³-]*', c))


def faults(it):
    w, e = it.get('why') or '', it.get('echo') or ''; L = []
    if not w or not e: return ['no reason' if not w else 'no Class echo']
    if ORDER.search(w): L.append('an order, not a reason')
    if len(w) > WHY: L.append(f'the reason is {len(w)} letters long')
    if e.count('|') != 1: L.append('the echo needs 2 lines')
    if '[' not in e.split('|')[-1]: L.append('the answer is not marked in the echo')
    if re.search(r'[\[\]*]', re.sub(r'\*[^*\[\]]+\*|\[[^*\[\]]+\]', '', e)): L.append('a mark inside a mark: students would see the brackets')
    for ln in e.split('|'):
        ch = [c for c in ln.split(' / ')]
        if len(ch) > LINE: L.append('too many chunks in a line')
        L += [f'a chunk of {spoken(c)} words: {c.strip()}' for c in ch if spoken(c) > CHUNK]
    if re.search(r'\b1 (tens|ones|hundreds|groups|parts|wholes|sides|faces|jumps|equal parts)\b', w + ' ' + e): L.append('"1 tens"')
    if re.search(r'[—–{}]|undefined|\?\?', w + e) or '?' in w: L.append('a stray sign')
    if re.search(r'(?<![\d.])\.\.|\s[.,]|  ', w + e.replace(' | ', ' ')): L.append('spacing')
    return L


def main():
    a = sys.argv[1:]; write, check = '--write' in a, '--check' in a; bad, new, n = [], 0, collections.Counter()
    for p, slug in papers():
        t = open(p, encoding='utf-8').read(); d = json.loads(t); ch = 0
        for it in items(d):
            n['all'] += 1
            r = None if check else K.reason(it, slug)
            if r: n[r[2]] += 1
            if r and (it.get('why'), it.get('echo')) != r[:2]: it['why'], it['echo'] = r[:2]; ch += 1
            for f in faults(it): bad.append((f, slug or os.path.basename(p), it))
        if ch and write:
            c = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
            open(p, 'w', encoding='utf-8').write(c + ('\n' if t.endswith('\n') else ''))
        new += ch
    print(f'homework reasons: {n["all"]} questions, {n["all"] - len({id(b[2]) for b in bad})} with a reason and a Class echo, {len(bad)} faults' + (f', {new} {"written" if write else "to write"}' if new else ''))
    if '--kinds' in a: print(n.most_common())
    if '--list' in a or check:
        for f, s, it in bad[:None if '--list' in a else 30]: print(f'  {s} {it.get("n")}: {f}: {K.plain(it.get("prompt"))[:80]} | {it.get("why")} | {it.get("echo")}')
    return 1 if check and bad else 0


if __name__ == '__main__': sys.exit(main())
