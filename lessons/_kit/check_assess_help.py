#!/usr/bin/env python3
"""Show me on an assessment question is about that question (audit of 26 December, finding 26-11-01).

The help of a question is read from a lesson problem (lessons/tests/help/, build_assess_help.py). When that lesson problem is
swapped for another one, the question keeps its entry and Show me explains the new problem. This opens the help of every
question the way lessons/paper/paper.js does and compares its words with the words of the paper.

  python3 lessons/_kit/check_assess_help.py            list the questions whose help is about another problem; fail when there is one
  python3 lessons/_kit/check_assess_help.py --json F   the list as json
A help that a person has read and found right, in other words than the paper: assess_help/same.json, {"<fingerprint>": "<why>"}.
It also compares the pictures: the same words can stand over another picture (a right triangle that is B on the paper and C in the
lesson, two clocks with other times). A picture that is drawn in another way but shows the same is read by a person and kept in
assess_help/same-pictures.json, {"<fingerprint>": "<hash of the lesson's picture>"}, so a later change of the lesson is seen again.
  python3 lessons/_kit/check_assess_help.py --read-pictures FP ...   I looked at these pictures and they show the same
"""
import functools, hashlib, html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build_assess_help as BH, extra_new as XN, students_say as SS

LES = os.path.dirname(HERE)
SAME = os.path.join(HERE, 'assess_help', 'same.json')
SAMEPIC = os.path.join(HERE, 'assess_help', 'same-pictures.json')


@functools.lru_cache(None)
def lesson(slug):
    t = open(os.path.join(LES, slug, 'index.html'), encoding='utf-8').read()
    f = os.path.join(LES, 'steps-write', slug + '.json')
    return SS.field(t, 'guideProblems')[2], [m.group(0) for m in XN.SEC.finditer(t)], json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}


def parts(s, cls, tag):
    """the elements <tag class="cls ..."> of a slide, in order"""
    out = []
    for m in re.finditer(rf'<{tag}\b[^>]*class="(?:[^"]* )?{cls}\b[^"]*"[^>]*>' if cls else rf'<{tag}\b[^>]*>', s):
        d = 0
        for x in re.finditer(rf'<{tag}\b|</{tag}>', s[m.start():]):
            d += 1 if x.group()[1] != '/' else -1
            if d == 0: out.append(s[m.start():m.start() + x.end()]); break
    return out


def problem(slug, q):
    """the problem as its lesson shows it (lessonProblem in paper.js)"""
    gp, ss, _ = lesson(slug); lab = gp.get(q, {}).get('label', ''); part = q.split('-')[0]
    pick = lambda xs, rx, keys: xs[int(re.match(rx, lab)[1]) - 1] if re.match(rx, lab) and len(xs) == len(keys) and int(re.match(rx, lab)[1]) <= len(xs) else ''
    count = lambda a, rx: [k for k, v in gp.items() if k.startswith(a) and re.match(rx, v.get('label', ''))]
    if re.match(r'Extra Practice \d', lab):
        return pick([s for s in ss if XN.bar(s).startswith('Extra Practice') and 'data-sec="You Do"' in s[:80]], r'Extra Practice (\d+)', count('', r'Extra Practice \d+'))
    if part == 'youdo':
        keys = count('youdo-', r'You Do \d+'); y = [s for s in ss if 'data-sec="You Do"' in s[:80]]
        li = next((s for s in y if 'class="ylist' in s and 'ylist ans' not in s), '')
        xs = [x for u in parts(li, 'ylist', '(?:ul|ol)')[:1] for x in parts(u, '', 'li')] if li else []
        if len(xs) != len(keys): xs = [s for s in y if 'class="badge pb"' in s and not XN.bar(s).startswith('Extra Practice') and 'data-ms' not in s[:200]]
        return pick(xs, r'You Do (\d+)', keys)
    if part == 'exit': return pick(parts(next((s for s in ss if 'data-sec="Exit"' in s[:80]), ''), 'ecell', 'div'), r'Exit (\d+)', count('exit-', r'Exit \d+'))
    if part == 'pre':
        xs = parts(next((s for s in ss if 'data-sec="Check"' in s[:80] and 'ccell' in s and 'aval' not in s), ''), 'ccell', 'div')
        ks = sorted((k for k in gp if k.startswith('pre-')), key=lambda k: int(k[4:]))
        return xs[ks.index(q)] if len(xs) == len(ks) and q in ks else ''
    return ''


def words(x):
    x = re.sub(r'<(style|script)\b.*?</\1>|<div class="answer".*?</div>|<text\b[^>]*>|</text>|<div class="bar".*?</div>', ' ', x, flags=re.S)
    x = html.unescape(re.sub(r'<[^>]+>', ' ', x)).lower().replace('“', '"').replace('”', '"').replace('’', "'")
    return re.findall(r"[a-z]+|\d|[+−×÷]", x.replace("'", ''))         # digit by digit: a slide sets 0.2 and 510 in boxes of their own


def near(ask, shown):
    """how much of the paper's question stands in the problem the help shows"""
    a, b = words(ask), words(shown)
    if not a: return 1.0
    b = list(b); hit = 0
    for w in a:
        if w in b: b.remove(w); hit += 1
    return hit / len(a)


def lost(answer, shown, write):
    """numbers of the paper's answer that the help never says ("1" alone is only the mark of a drawing)"""
    if str(answer).strip() in ('', '1'): return []
    num = lambda x: set(re.findall(r'\d+(?:\.\d+)?', re.sub(r'(?<=\d),(?=\d{3})', '', re.sub(r'<[^>]+>', ' ', str(x)))))
    return sorted(num(answer) - num(json.dumps(write or {}, ensure_ascii=False)) - num(shown) - num(' '.join(re.findall(r'data-an="([^"]*)"', shown))))


def shapes(x):
    """what the pictures of a question are made of, without colors and labels"""
    x = re.sub(r'<(style|script)\b.*?</\1>|<div class="answer".*?</div>|<div class="bar".*?</div>', ' ', x, flags=re.S); out = []
    for s in re.findall(r'<svg\b.*?</svg>', x, flags=re.S):
        for m in re.finditer(r'<(circle|rect|path|line|polygon|polyline|ellipse|image|use)\b([^>]*)>', s):
            a = dict(re.findall(r'([\w:-]+)="([^"]*)"', m[2]))
            out.append('|'.join([m[1]] + [a.get(k, '') for k in ('d', 'points', 'x1', 'y1', 'x2', 'y2', 'cx', 'cy', 'r', 'x', 'y', 'width', 'height', 'rx', 'ry', 'transform', 'href', 'xlink:href')]))
    return sorted(out)


def pictures():
    """the questions whose help is drawn with another picture that nobody has looked at yet: {fingerprint: (hash, where, words)}"""
    T, seen, out = BH.table(), set(), {}
    same = json.load(open(SAMEPIC, encoding='utf-8')) if os.path.exists(SAMEPIC) else {}
    for folder, form, o, cell, fp, _ in BH.questions():
        h = T.get(fp)
        if not h or fp in seen: continue
        seen.add(fp); a = shapes(cell)
        if not a: continue
        b = shapes(h.get('ask') or (problem(h['l'], h['q']) if h.get('l') else ''))
        if a == b: continue
        k = hashlib.sha1('\n'.join(b).encode()).hexdigest()[:10]
        if same.get(fp) != k: out[fp] = (k, f'{folder}/{form}/{o["id"]}', f'{h.get("l")} {h.get("q")} | {BH.plain(o["prompt"])[:70]}')
    return out


def look():
    T, seen, out = BH.table(), {}, []
    same = json.load(open(SAME, encoding='utf-8')) if os.path.exists(SAME) else {}
    for folder, form, o, cell, fp, _ in BH.questions():
        h = T.get(fp)
        if not h: continue
        if fp not in seen:
            shown = h.get('ask') or (problem(h['l'], h['q']) if h.get('l') else '')
            ask = BH.plain(o['prompt']); body = re.sub(r'<svg\b.*?</svg>', ' ', cell, flags=re.S)
            seen[fp] = {'fp': fp, 'l': h.get('l'), 'q': h.get('q'), 'own': bool(h.get('ask')), 'score': round(near(o['prompt'], shown), 2), 'cell': round(near(body, shown), 2), 'none': not shown, 'lost': lost(o['answer'], shown, h.get('write') or (lesson(h['l'])[2].get(h['q']) if h.get('l') else {})),
                        'ask': ask, 'shown': ' '.join(words(re.sub(r'<svg\b.*?</svg>', ' ', shown, flags=re.S)))[:200], 'answer': str(o['answer'])[:120], 'at': []}
        seen[fp]['at'].append(f'{folder}/{form}/{o["id"]}')
    return [v for f, v in seen.items() if f not in same]


if __name__ == '__main__':
    P = pictures()
    if '--read-pictures' in sys.argv:
        S = json.load(open(SAMEPIC, encoding='utf-8')) if os.path.exists(SAMEPIC) else {}
        S.update({f: P[f][0] for f in sys.argv[sys.argv.index('--read-pictures') + 1:] if f in P})
        with open(SAMEPIC, 'w', encoding='utf-8') as h: h.write(json.dumps(dict(sorted(S.items())), indent=1) + '\n')
        sys.exit(0)
    R = look()
    if '--json' in sys.argv: json.dump(R, open(sys.argv[sys.argv.index('--json') + 1], 'w'), ensure_ascii=False, indent=0)
    bad = [r for r in R if r['none'] or r['lost'] or r['score'] < .8]
    for r in sorted(bad, key=lambda r: r['score']): print(r['fp'], r['score'], ','.join(r['lost']), r['l'], r['q'], '|', r['ask'][:70], '|', r['shown'][:90], '|', len(r['at']))
    print(f'{len(R)} questions, {len(bad)} with help about another problem ({sum(len(r["at"]) for r in bad)} places)')
    for f, (k, at, w) in P.items(): print(f, 'another picture:', at, w)
    print(f'{len(P)} with another picture that nobody has looked at')
    sys.exit(1 if bad or P else 0)
