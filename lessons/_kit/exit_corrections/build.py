#!/usr/bin/env python3
"""Writes lessons/exit-corrections/<grade>.json: the "Exit ticket corrections" page of each exit ticket (lessons/player/exitcorrections.js).

Run:   python3 lessons/_kit/exit_corrections/build.py                  write the files
       python3 lessons/_kit/exit_corrections/build.py --check          only check (also that the files are up to date)
       python3 lessons/_kit/exit_corrections/build.py g3_time g3_area  only these word files, written to /tmp/exit-corrections/ (for work in progress)

Edit the words in words/*.py, never the json. kit.py says how to write them. The checks: every number sentence is true, the wrong
answer is not the right one, 3 steps each, the right answer is on the lesson's own exit slide, words are short enough for the page.
"""
import glob, importlib, json, os, re, sys, warnings
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, 'words')]
sys.dont_write_bytecode = True
warnings.simplefilter("ignore", SyntaxWarning)   # "0.5 (" in a text is not a call
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
OUT = os.path.join(ROOT, 'lessons', 'exit-corrections')
LIMIT = {'w': 22, 'name': 34, 'means': 150, 'short': 80, 'h': 34, 'say': 110}


# ---------------------------------------------------------------- is a number sentence true?
def value(x):
    """The value of 3 + 4 × 2, 1 3/4, 2.5, 10², or None when it is not a whole expression."""
    x = re.sub(r'(?<=\d),(?=\d{3}(?!\d))', '', x.strip()).replace('−', '-').replace('×', '*').replace('÷', ' // ').replace('²', '**2').replace('³', '**3')
    if not x or not re.match(r'^[-(\d]', x) or not re.search(r'[\d)]$', x): return None
    x = re.sub(r'(?<![\d.])(\d+) (\d+)/(\d+)', r'(F(\1)+F(\2,\3))', x)
    x = re.sub(r'(?<![\d.,(F])(\d+)/(\d+)(?![\d)])', r'F(\1,\2)', x).replace(' // ', '/')
    x = re.sub(r'(?<![\w.])(\d+(?:\.\d+)?)(?![\w.])', r'F("\1")', x) if 'F(' not in x else re.sub(r'(?<![\w.(,])(\d+(?:\.\d+)?)(?![\w.,)])', r'F("\1")', x)
    try: return Fraction(eval(x, {'F': Fraction}))
    except Exception: return None


PLACE = r'\s*(?:%|(?:ten|hundred|thousand|million|one|half|halve|quarter|third|fourth|fifth|sixth|eighth|tenth|hundredth|thousandth|group|row|riyal|dirham|r|R)s?\b)'


def bad_sums(text):
    out = []; t = re.sub(r'\*\*|\(\(|\)\)', '', text)
    for m in re.finditer(r'[\d.,/+−×÷()=<>²³ ]*[=<>][\d.,/+−×÷()=<>²³ ]*', t):
        s = m[0].rstrip(' .,'); before, after = t[:m.start()], t[m.start() + len(s):]
        r = re.match(r'^\s*(\d[\d,]*) ÷ (\d+) = (\d[\d,]*)$', s)
        if r and re.match(r' [rR] \d', after):
            a, b, q = (int(x.replace(',', '')) for x in r.groups())
            if b * q + int(re.match(r' [rR] (\d+)', after)[1]) != a: out.append(s + after[:4])
            continue
        p = re.split(r'\s*(=|<|>)\s*', re.split(r',\s', s)[-1]); v = [value(x) for x in p[::2]]
        if re.search(r'(?:\bof|[?%:a-zA-Z°])\s*$', before) and p[0] in s[:len(p[0]) + 2]: v[0] = None
        if re.match(PLACE, after) or re.match(r'\s*[?a-zA-Z²]*\s*[+−×÷]', after): v[-1] = None
        for i, op in enumerate(p[1::2]):
            a, b = v[i], v[i + 1]
            if a is not None and b is not None and not {'=': a == b, '<': a < b, '>': a > b}[op]: out.append(s.strip())
    return out


def exit_text(slug):
    h = open(os.path.join(ROOT, 'lessons', slug, 'index.html'), encoding='utf-8').read()
    ex = ' '.join(re.findall(r'<section data-sec="Exit".*?</section>', h, re.S)); ex = re.sub(r'<style.*?</style>', '', ex, flags=re.S)
    ans = re.findall(r'class="[^"]*\b(?:answer|cans|ans)\b[^"]*"[^>]*>(.*?)</(?:div|span|p)>', ex, re.S)
    txt = lambda s: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s))
    joined = re.sub(r'<[^>]+>', '', ' '.join(ans))   # digits in boxes, one after the other
    return txt(ex) + ' ' + ' '.join(map(txt, ans)) + ' ' + joined


def check(D):
    err = []
    for slug, qs in D.items():
        if not os.path.isfile(os.path.join(ROOT, 'lessons', slug, 'index.html')):
            err.append(f'{slug}: no such lesson'); continue
        ex = exit_text(slug); n = sum(len(q['wrong']) for q in qs)
        if not 1 <= n <= 5: err.append(f'{slug}: {n} wrong answers (1 to 5)')
        for q in qs:
            for a in re.findall(r'\d(?:[\d,.]*\d)?', q['a']):
                if not re.search(rf'(?<![\d,.]){re.escape(a)}(?![\d]|[,.]\d)', ex): err.append(f'{slug}: the answer {a} is not on the exit slide')
            words = re.findall(r'[a-z]{3,}', q['a'].lower())
            if words and not re.search(r'\d', q['a']) and not any(w in ex.lower() for w in words): err.append(f'{slug}: the answer "{q["a"]}" is not on the exit slide')
            if len(qs) > 1 and not q['short'] and len(q['q']) > 30: err.append(f'{slug}: "{q["q"]}" needs a short name')
            if len(q['q']) > 60: err.append(f'{slug}: question over 60 letters: {q["q"]}')
            if len(q['a']) > 26: err.append(f'{slug}: right answer over 26 letters: {q["a"]}')
            if len({w['w'] for w in q['wrong']}) != len(q['wrong']): err.append(f'{slug}: a wrong answer twice')
            for w in q['wrong']:
                c = w['check']; at = f'{slug} {w["w"]}'
                if w['w'] == q['a'] or c['a'] == c['same']: err.append(f'{at}: wrong answer = right answer')
                if len(w['steps']) != 3 or w['show'] not in (0, 1, 2): err.append(f'{at}: 3 steps, and show = 0, 1 or 2')
                if len(c['q']) > 75 or len(c['a']) > 24 or len(c['same']) > 24: err.append(f'{at}: check words too long')
                if c['q'].endswith(' =') and value(c['q'][:-2]) is not None and value(c['a']) is not None and value(c['q'][:-2]) != value(c['a']): err.append(f'{at}: check {c}')
                for k, m in LIMIT.items():
                    for v in ([w[k]] if k in w else [s[k] for s in w['steps']]):
                        if len(v.replace('**', '')) > m: err.append(f'{at}: {k} has {len(v)} letters, {m} fit: {v}')
            words = [w for w in re.findall(r'"((?:[^"\\]|\\.)*)"', json.dumps(q, ensure_ascii=False))]
            for s in words:
                err += [f'{slug}: not true: {x}' for x in bad_sums(s)]
                b = re.search(r'—|–|\b(?:regroup\w*|borrow\w*|carry|maths|pupils?|colour\w*|centre|metres?|litres?|test)\b', s)
                if b: err.append(f'{slug}: "{b[0]}" is not a word we use: {s[:60]}')
                if '<' not in s and re.search(r'\d - \d|\d x \d', s): err.append(f'{slug}: use − × ÷: {s[:60]}')
    return err


def load(names):
    D = {}; err = []
    for n in names:
        for slug, q in importlib.import_module(n).D.items():
            if slug in D and not n.startswith('new_'): err.append(f'{slug}: in two word files')    # new_*.py: an exit ticket that changed, instead of its old words
            D[slug] = q
    return D, err


def files(D):
    out = {}
    for slug, qs in D.items():
        out.setdefault(slug.split('-')[0], {})[slug] = qs
    return {g + '.json': json.dumps(v, ensure_ascii=False, separators=(',', ':')) + '\n' for g, v in out.items()}


if __name__ == '__main__':
    some = [a.replace('.py', '') for a in sys.argv[1:] if a[0] != '-']
    D, err = load(some or sorted((os.path.basename(p)[:-3] for p in glob.glob(os.path.join(HERE, 'words', '*.py'))), key=lambda n: (n.startswith('new_'), n)))
    err += check(D); fs = files(D); out = '/tmp/exit-corrections/' + '+'.join(some) if some else OUT; os.makedirs(out, exist_ok=True)
    for n, t in fs.items():
        p = os.path.join(out, n)
        if '--check' in sys.argv and not some:
            if not os.path.isfile(p) or open(p, encoding='utf-8').read() != t: err.append(f'{n} is out of date: run build.py')
        else:
            open(p, 'w', encoding='utf-8').write(t)
    print('\n'.join(err)); w = sum(len(q['wrong']) for v in D.values() for q in v)
    print(f'{len(D)} lessons, {sum(map(len, D.values()))} questions, {w} wrong answers, {sum(map(len, fs.values()))} bytes, {len(err)} faults' + (f', written to {out}' if some else ''))
    sys.exit(bool(err))
