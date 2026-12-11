"""House words in the teacher wording (Tim, D0-2, 8 and 11 Dec; handoff/teacher-wording/AUDIT.md on branch duet-reports).

    python3 lessons/_kit/teacher_wording.py            report only: counts and samples of what would change and what is left
    python3 lessons/_kit/teacher_wording.py --write    change the files

Words:
  1. "exchange" replaces swap and regroup when the sentence is about place value (ones, tens, hundreds, tenths, rods,
     flats, cubes, columns ...). "Jo swapped the hands" (a clock), "swap the order", "regroup the 12 in 3s" stay.
  2. "fourth" leads (Tim, 10 Dec): quarter(s) becomes fourth(s) when it is a fraction; the first one in each lesson
     reads "fourth (quarter)" so students learn both. Time ("quarter past", "quarter to", "quarter of an hour"), turns
     ("quarter turn"), quarter circles and the US coin stay, and so does every quarter in a lesson on money, time, turns,
     angles or position.
  3. "minus" only to read the sign aloud (Tim, 11 Dec): "minus" becomes "take away", except where the line teaches the
     word itself ("Minus means take away", "say minus 3", “minus”, the minus sign) and in negative numbers lessons.

Where: the teacher wording only, never the slides or papers students see:
  - lessons/<slug>/index.html: the strings of window.LESSON.guideSlides (Guide D notes; the Steps, ELL, Tier 2-3 and
    Concrete/visual lines come from here), text between tags only;
  - lessons/guide3/<slug>.json: say, ask, look_for.right, look_for.mistake.
Safe to run again: a changed line does not match again.
"""
import glob, json, os, re, sys, collections, random

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
DEC = json.JSONDecoder()

PV = re.compile(r'\b(ones?|tens?|hundreds?|thousands?|tenths?|hundredths?|thousandths?|rods?|flats?|cubes?|base[ -]?10|'
                r'columns?|place value|counters?|carry|carried|new ten|new hundred|exchang\w*)\b', re.I)
NOT_PV = re.compile(r'\b(hands?|clock|order|turn ?around|places? with|seats?|partners?|axis|axes|coordinates?|x and y|'
                    r'up and across|across and up|signs?|words?|names?|colou?rs?|shapes?|in \d+s|groups? of|rows?|equal groups|digits?|parts?|'
                    r'tens and (?:the )?ones|ones and (?:the )?tens|factors?|answers?|x and y|swap\w*\s+(?:the\s+)?\w+\s+and\s+(?:the\s+)?\w+|'
                    r',\s*swapping\s+(?:them|it)\b|digits swapped)\b', re.I)
SWAP = re.compile(r'\b(swap|swaps|swapped|swapping|regroup|regroups|regrouped|regrouping)\b', re.I)
SWAP_TO = {'swap': 'exchange', 'swaps': 'exchanges', 'swapped': 'exchanged', 'swapping': 'exchanging',
           'regroup': 'exchange', 'regroups': 'exchanges', 'regrouped': 'exchanged', 'regrouping': 'exchanging'}

QUARTER = re.compile(r'(?<!\()\b(quarter|quarters)\b(?!\))', re.I)     # not the "(quarter)" this script adds
Q_KEEP_AFTER = re.compile(r'^\W*(past|to|turns?|of an hour|hours?|circles?|inch|mile|full|turn|clockwise|anticlockwise|counter|'
                          r'right|left)\b', re.I)
Q_MONEY = re.compile(r'¢|\bcents?\b|\bcoins?\b|\bdimes?\b|\bnickels?\b|\bpennies\b|\bdollars?\b|\$', re.I)

MINUS = re.compile(r'\bminus\b', re.I)
MINUS_KEEP = re.compile(r'minus\s*(?:[.,:;”)!?]|$)|minus means|say\W+minus|“minus|"minus|minus\W*”|minus sign|sign\W+minus|read\w*\W+(it\W+)?as\W+minus|'
                        r'\bminus\s+\d+\s+and\s+negative|negative', re.I)


def case_like(src, word):
    if src.isupper() and len(src) > 1: return word.upper()
    return word[0].upper() + word[1:] if src[0].isupper() else word


def sentences(text):
    return re.split(r'(?<=[.!?:;])(\s+)', text)


def fix_text(text, slug, state, log):
    """text between tags: one sentence at a time"""
    out = []
    for sent in sentences(text):
        s = sent
        # 1 exchange
        if SWAP.search(s):
            # swap means exchange only as "swap X for Y" ("Tiny swapped the tens and ones" is a reversed number);
            # regroup is always the place value word here
            ok = [m for m in SWAP.finditer(s) if m.group(0).lower().startswith('regroup') or re.match(r'[^.;:]{0,40}?\bfor\b', s[m.end():])
                  or re.search(r'\b(rods?|flats?|cubes?|ones|tens|hundreds|base[ -]?10)\b', s, re.I)]
            ok = [m for m in ok if m.group(0).lower().startswith('regroup') or PV.search(s) or re.search(r'\bQR\b|\bdh\b|\bnotes?\b|\bcoins?\b|\d|\bstrips?\b', s)]
            if ok and not NOT_PV.search(s):
                s2 = SWAP.sub(lambda m: case_like(m.group(0), SWAP_TO[m.group(0).lower()]) if m in ok or any(m.span() == o.span() for o in ok) else m.group(0), s)
                log['exchange', 'changed'].append((slug, s.strip()[:110], s2.strip()[:110])); s = s2
            else:
                log['exchange', 'left'].append((slug, s.strip()[:110], ''))
        # 2 fourth
        if QUARTER.search(s):
            money = Q_MONEY.search(s) or re.search(r'money|coin|dollar|turn|angle|degree|clock|time|past|hour|minute|compass|direction|position', slug)

            def q(m):
                after = s[m.end():]
                if money or Q_KEEP_AFTER.match(after) or re.search(r'quarter\W+(past|to)\b', s[m.start():m.start() + 20], re.I):
                    log['fourth', 'left'].append((slug, s.strip()[:110], '')); return m.group(0)
                w = 'fourths' if m.group(0).lower().endswith('s') else 'fourth'
                w = case_like(m.group(0), w)
                if not state.get('q'):
                    state['q'] = 1; w += ' (quarters)' if w.lower().endswith('s') else ' (quarter)'
                return w
            s2 = QUARTER.sub(q, s)
            if s2 != s: log['fourth', 'changed'].append((slug, s.strip()[:110], s2.strip()[:110])); s = s2
        # 3 minus
        if MINUS.search(s):
            if MINUS_KEEP.search(s) or 'negative' in slug:
                log['minus', 'left'].append((slug, s.strip()[:110], ''))
            else:
                s2 = MINUS.sub(lambda m: case_like(m.group(0), 'take away'), s)
                log['minus', 'changed'].append((slug, s.strip()[:110], s2.strip()[:110])); s = s2
        out.append(s)
    return ''.join(out)


def fix_html(h, slug, state, log):
    return ''.join(p if p.startswith('<') else fix_text(p, slug, state, log) for p in re.split(r'(<[^>]+>)', h))


def g3layouts(g):
    yield json.dumps(g, ensure_ascii=False)
    for ind in (1, 2): yield json.dumps(g, ensure_ascii=False, indent=ind)
    if list(g) == ['slug', 'slides']:              # one slide per line
        yield '{"slug": ' + json.dumps(g['slug'], ensure_ascii=False) + ',\n "slides": [\n' + \
              ',\n'.join('  ' + json.dumps(e, ensure_ascii=False) for e in g['slides']) + '\n ]}'


def g3dump(g, old, raw):
    """the new content in the file's own layout (the one that gives back the old file exactly)"""
    body = raw.rstrip('\n'); end = raw[len(body):]
    for i, lay in enumerate(g3layouts(old)):
        if lay == body: return list(g3layouts(g))[i] + end
    raise SystemExit('guide3 layout not known: ' + g['slug'])


def lesson(path, write, log):
    slug = path.split(os.sep)[-2]
    t = open(path, encoding='utf-8').read()
    i = t.find('"guideSlides":')
    if i < 0: return 0
    j = i + len('"guideSlides":')
    while t[j] == ' ': j += 1
    v, end = DEC.raw_decode(t[j:])
    if json.dumps(v, ensure_ascii=False) != t[j:j + end]:
        log['skip', 'encoding'].append((slug, '', '')); return 0
    state = {}
    nv = [fix_html(s, slug, state, log) if isinstance(s, str) else s for s in v]
    changed = nv != v
    g3p = os.path.join(ROOT, 'lessons', 'guide3', slug + '.json')
    g3c = False
    if os.path.exists(g3p):
        raw = open(g3p, encoding='utf-8').read(); g = json.loads(raw); g0 = json.loads(raw)
        for e in g.get('slides', []):
            for k in ('say', 'ask'):
                if isinstance(e.get(k), str):
                    n = fix_text(e[k], slug, state, log); g3c |= n != e[k]; e[k] = n
            lf = e.get('look_for') or {}
            for k in ('right', 'mistake'):
                if isinstance(lf.get(k), str):
                    n = fix_text(lf[k], slug, state, log); g3c |= n != lf[k]; lf[k] = n
        if g3c and write:
            open(g3p, 'w', encoding='utf-8').write(g3dump(g, g0, raw))
    if changed and write:
        open(path, 'w', encoding='utf-8').write(t[:j] + json.dumps(nv, ensure_ascii=False) + t[j + end:])
    return int(changed) + int(g3c)


def main():
    write = '--write' in sys.argv
    log = collections.defaultdict(list); files = 0
    for p in sorted(glob.glob(os.path.join(ROOT, 'lessons', '*', 'index.html'))):
        if os.sep + 'tests' + os.sep in p: continue
        files += lesson(p, write, log)
    random.seed(4)
    for k in sorted(log):
        print(f'{k[0]} {k[1]}: {len(log[k])}')
    if '-v' in sys.argv:
        for k in sorted(log):
            print('\n==', *k)
            for a, b, c in random.sample(log[k], min(int(os.environ.get('N', 12)), len(log[k]))):
                print(f'  {a}: {b}' + (f'\n      -> {c}' if c else ''))
    print(('changed' if write else 'would change'), files, 'files')


if __name__ == '__main__':
    main()
