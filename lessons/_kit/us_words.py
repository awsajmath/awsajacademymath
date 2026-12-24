"""US words in every lesson line, slide and tool line (audit of all lessons, 23 Dec):
  - "round" as a place or movement word becomes "around" ("all the way round", "go round", "Turn it round").
    The shape word ("a round face", "Is it round all over?") and rounding numbers ("round to 40") stay.
  - "hop" becomes "jump" (Tim, 11 Dec: say jump, never hop). Data keys such as "hops" and data-hop stay.

    python3 lessons/_kit/us_words.py            report: how many lines would change, by kind of file, with samples
    python3 lessons/_kit/us_words.py --write    change the files (prints each printed page whose PDF must be printed again)
    python3 lessons/_kit/us_words.py --check    exit 1 when anything is left
Safe to run again: a changed line does not match again.
"""
import collections, glob, io, multiprocessing, os, re, sys, tokenize

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
MOVE = (r'way|turn(?:s|ed|ing)?|walk(?:s|ed|ing)?|go(?:es|ing)?|gone|went|count(?:s|ed|ing)?|trac(?:e|es|ed|ing)|run(?:s|ning)?|once|spin(?:s|ning)?|'
        r'mov(?:e|es|ed|ing)|jump(?:s|ed|ing)?|step(?:s|ped|ping)?|finger|look(?:s|ed|ing)?|draw(?:s|ing)?|edges|times\*?')
NOUN = (r'(?!\s+(?:to\b|up\b|down\b|or\b|and\b|off\b|both\b|\d|[\[_\u25a1]|numbers?\b|cakes?\b|plates?\b|things?\b|ones?\b|shapes?\b|faces?\b|surfaces?\b|holes?\b|'
        r'buttons?\b|counters?\b|objects?\b|parts?\b|pieces?\b|tops?\b|ends?\b|ears?\b|all over\b|each number|then\b|it\b|<))')
ROUND = [re.compile(r'\b((?:' + MOVE + r')) round\b' + NOUN, re.I),
         re.compile(r'(?<!it )(?<!is )(?<!are )(?<!Is )\b(all) round\b' + NOUN, re.I),
         re.compile(r'\b((?:turn|spin|flip|swing|move|swap|walk|pass)(?:s|ing)? (?:it|them|the \w+|one \w+|each \w+|your \w+|a \w+)) round\b' + NOUN, re.I),
         re.compile(r'\b(ring of them|tape|string|loop|arrow) round\b(?= (?:the|a|an|it|each)\b)', re.I)]
HOP = re.compile(r'''(?<![\w.$_{(/|-])(?<!&quot;)(?<!["'`])([Hh])op(s|ped|ping)?\b(?![-_=(:\[|?/\\]|\.[a-z(])|(?<=[ .>(\u201c*])(?<!\\|\()([Hh])op(s|ped|ping)?\b(?![-_=(:\[|?/\\]|\.[a-z(])|(?<=")([Hh])op(s|ped|ping)?(?= )|(?<=&quot;)([Hh])op(s|ped|ping)?(?= )''')
END = {None: '', '': '', 's': 's', 'ped': 'ed', 'ping': 'ing'}
STR = re.compile(r"'(?:\\.|[^'\\\n])*'|\"(?:\\.|[^\"\\\n])*\"|`(?:\\.|[^`\\])*`")


FAST = re.compile(r' round\b|\b[Hh]op(?:s|ped|ping)?\b')


def fix(t, log=None):
    """Look only at the words around each "round" or "hop" (a lesson page is up to 2 MB of pictures)."""
    out, at = [], 0
    for m in FAST.finditer(t):
        a, b = max(0, m.start() - 48), m.end() + 28
        s = t[a:b]; i = m.start() - a; L = []
        u = part(s, L, i, m.end() - a)
        if u is None: continue
        if log is not None: log += L
        out += [t[at:m.start()], u]; at = m.end()
    return ''.join(out) + t[at:]


def part(s, L, i, j):
    """The new word for the one at s[i:j], or None when it stays."""
    if s[i] == ' ':
        for r in ROUND:
            if any(x.end() == j for x in r.finditer(s)): L.append(s); return ' around'
        return None
    for m in HOP.finditer(s):
        if m.start() == i:
            g = m.groups(); k = next(k for k in (0, 2, 4, 6) if g[k]); L.append(s)
            return ('J' if g[k] == 'H' else 'j') + 'ump' + END[g[k + 1]]
    return None


def fix_js(t, log=None):
    """Only the words a teacher or student reads: text in quotes with a space in it, never code or comments."""
    out = []
    for line in t.split('\n'):
        if not line.lstrip().startswith(('//', '*', '/*')) and re.search(r'\b(round|[Hh]op(?:s|ped|ping)?)\b', line):
            line = STR.sub(lambda m: fix(m[0], log) if ' ' in m[0] and re.search(r'[A-Za-z]{2,} ', m[0]) and not re.search(r'=== ?$|data-(?:m|part|hop)=', m[0][:60]) else m[0], line)
        out.append(line)
    return '\n'.join(out)


TEXT = ['lessons/*/index.html', 'lessons/*/group.html', 'lessons/*/cards.html', 'lessons/guide3/*.json', 'lessons/steps-write/*.json', 'lessons/_kit/students_say/*.json',
        'lessons/_kit/tier23/*.json', 'lessons/_kit/materials/*.json', 'lessons/_kit/materials_lines.json', 'lessons/_kit/best*.json', 'lessons/materials/*/*.json', 'lessons/player/*.json',
        'lessons/_kit/defs/*.py']
PRINT = ['lessons/*/sheet.html', 'lessons/*/extra.html', 'lessons/papers/*/*.json']
JS = ['lessons/player/*.js', 'lessons/player/tk/*.js', 'lessons/regen/strands/*.js']


def names(t): return [(x.string, x.start[0]) for x in tokenize.generate_tokens(io.StringIO(t).readline) if x.type == tokenize.NAME]


def fix_py(t, log=None):
    """A lesson's own data file: lines where the word is a Python name (def hop, import hops) stay as they are."""
    u = fix(t)
    if u == t: return t
    old, new = t.split('\n'), u.split('\n')
    for (a, i), (b, _) in zip(names(t), names(u)):
        if a != b: new[i - 1] = old[i - 1]
    if log is not None: log += [x.strip()[:90] for x, y in zip(old, new) if x != y]
    return '\n'.join(new)


def one(job):
    f, g, k, w = job
    t = open(f, encoding='utf-8').read(); log = []
    u = (fix_js if k == 'j' else fix_py if f.endswith('.py') else fix)(t, log)
    if u != t and w: open(f, 'w', encoding='utf-8').write(u)
    return f, g, k, log


def main():
    w, chk = '--write' in sys.argv, '--check' in sys.argv
    n, ex, again = collections.Counter(), collections.defaultdict(list), []
    jobs = []
    for gs, k in ((TEXT, "t"), (PRINT, "p"), (JS, "j")):
        for g in gs:
            for f in sorted(glob.glob(g)):
                if f.endswith('_test.js') or '.min.' in f: continue
                jobs.append((f, g, k, w))
    with multiprocessing.Pool(3) as pool:
        for f, g, k, log in pool.imap(one, jobs, 8):
            if not log: continue
            n[g] += len(log); ex[g] += [(f, x) for x in log]
            if k == 'p': again.append(f)
    for g, c in n.most_common():
        print(c, g)
        if not w: print(*[f'      {f.split("/")[-2]}/{f.split("/")[-1]}: {x!r}' for f, x in ex[g][::max(1, len(ex[g]) // 4)][:4]], sep='\n')
    if again: print('Print again:', *again)
    if chk: sys.exit(1 if n else 0)


if __name__ == '__main__': main()
