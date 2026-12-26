"""Sentence starts on "explain" problems (Tim, 25 Dec): lessons/player/explain_starts.json, read by player/whystart.js.

    python3 explain_starts.py --check         every start still finds its problem (exit 1 if a problem's words changed),
                                              and how many "explain" problems have no start
    python3 explain_starts.py --add FILE      FILE: lesson|slide number|start|reason, one a line (start empty = "I know because")
"""
import html, json, os, re, sys

LES = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(LES, 'player', 'explain_starts.json')
ASKS = re.compile(r'\bexplain\b|How do you know', re.I)
HAS = re.compile(r'\bbecause\b|I know', re.I)


def words(h):
    h = re.sub(r'<(style|script|svg)\b.*?</\1>', '', h, flags=re.S)
    return html.unescape(re.sub(r'<[^>]+>', '', h))


def key(q, a):
    t = re.sub(r'[^0-9A-Za-z]', '', words(q)) + '|' + re.sub(r'[^0-9A-Za-z]', '', words(a)); h = 5381
    for c in t: h = ((h * 33) & 0xffffffff) ^ ord(c)
    s = ''
    while h: h, r = divmod(h, 36); s = '0123456789abcdefghijklmnopqrstuvwxyz'[r] + s
    return s or '0'


def slides(slug):
    """[(slide number, its answer line, [(directions, the rest of the problem's words)])]. A Talk first slide has no problem here: it asks
    "I think ___ is right because ___" already"""
    deck = open(os.path.join(LES, slug, 'index.html'), encoding='utf-8').read().split('id="deck"')[-1]
    out = []
    for n, s in enumerate(re.split(r'(?=<section)', deck)[1:], 1):
        s = s.split('</section>')[0]
        m = re.search(r'<div class="answer[^>]*>(.*?)</div>', s, re.S); a = m[1] if m else ''
        body = re.split(r'<div class="answer', s)[0]
        ps = [(m[1], body[m.end():]) for m in re.finditer(r'<div class="(?:prompt|etxt)[^"]*"[^>]*>(.*?)</div>', body, re.S)]
        if 'class="talkf"' in s: ps = []
        out.append((n, a, [(q, re.split(r'<div class="ecell', r)[0]) for q, r in ps]))
    return out


def main():
    d = json.load(open(DATA, encoding='utf-8')) if os.path.exists(DATA) else {}
    if '--add' in sys.argv:
        for l in open(sys.argv[sys.argv.index('--add') + 1], encoding='utf-8'):
            if not l.strip(): continue
            slug, n, st, re_ = l.rstrip('\n').split('|')
            _, a, ps = slides(slug)[int(n) - 1]
            q = next((q for q, r in ps if ASKS.search(words(q))), None) or next((q for q, r in ps if ASKS.search(words(r))), None)
            if q is None: print('no "explain" on', slug, n); continue
            d.setdefault(slug, {})[key(q, a)] = [st or 'I know because', re_]
        with open(DATA, 'w', encoding='utf-8') as f:
            f.write('{\n' + ',\n'.join(json.dumps(k) + ':' + json.dumps(d[k], ensure_ascii=False, separators=(',', ':')) for k in sorted(d)) + '\n}\n')
        print(sum(map(len, d.values())), 'starts in', len(d), 'lessons'); return
    lost, none = [], []
    for slug in sorted(x for x in os.listdir(LES) if re.match(r'(pk|k|g\d)-', x) and os.path.exists(os.path.join(LES, x, 'index.html'))):
        seen = set()
        for n, a, ps in slides(slug):
            for q, rest in ps:
                k = key(q, a)
                if k in d.get(slug, {}): seen.add(k)
                elif ASKS.search(words(q)) and not HAS.search(words(q) + words(rest)) and not re.search(r'>[^<]*\banswers\b', q): none.append((slug, n))
        lost += [(slug, v) for k, v in d.get(slug, {}).items() if k not in seen]
    for x in lost: print('LOST its problem:', *x)
    print(sum(map(len, d.values())) - len(lost), 'starts in place,', len(lost), 'lost,', len(none), '"explain" problems with no start')
    if '-v' in sys.argv: print(*('%s %d' % x for x in none), sep='\n')
    sys.exit(1 if lost else 0)


if __name__ == '__main__': main()
