#!/usr/bin/env python3
"""British math and everyday words become US words in every lesson, sheet, tool and assessment (Tim's card, 24 Dec 2026:
"Yes, change them all"). The word lists are below. One rule for every file, so a line and the key made from it stay the same.

    python3 lessons/_kit/us_math_words.py                 report: changes by kind of file
    python3 lessons/_kit/us_math_words.py --write         change the files
    python3 lessons/_kit/us_math_words.py --check         exit 1 when anything is left

Stay as they are: a word alone in quotes ("k": "jug", "shapes": ["cuboid"]) is the name of a tool or a picture, except in the
fields in SHOWN; slugs, addresses, class names and code; names of other people's files (White Rose, MW4K, IXL, videos).
"Partition" stays for shapes: it is the Common Core word there (partition a rectangle into 4 equal parts); a number is broken apart.
JavaScript files are not touched here: the tools and Steps read the US words and the old ones. Safe to run again.
"""
import collections, functools, json, multiprocessing, os, re, subprocess, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
L, R = r'(?<![\w/_#$=.\\-])(?<!\\[ntr])', r'(?![\w_/=]|-[a-z]|\()'
Q = r'(?:\\*"|\\*&quot;|\\*\'|\\*&#39;|`)'
SHOWN = 'w|cats|rows|cols|head|label|lab|title|unit|answer|answers|answer_line|paper_answer|choices|choice|names|v|eq|change|fill|right|a'
SHAPE = re.compile(r'rectang|circle|square|triang|hexagon|shapes?\b|equal (?:parts|areas|shares|pieces)|unequal|\brows\b|halves|a bar\b|the bar\b|clock face|pizza|cake\b|paper|pie\b|\bstrip', re.I)
SHAPEY = re.compile(r'rectangle|shape|equal-areas|halves|thirds|fourths|quarter|-half|unit-fraction|fractions-of-a-whole|equal-parts')


def case(old, new):
    if old.isupper() and len(old) > 1: return new.upper()
    return new[0].upper() + new[1:] if old[0].isupper() else new


def rx(p, f=re.I): return re.compile(p, f)


SIMPLE = [(rx(L + p + R), n) for p, n in [
    (r'cuboids', 'rectangular prisms'), (r'cuboid', 'rectangular prism'),
    (r'jugs', 'pitchers'), (r'jug', 'pitcher'),
    (r'tins', 'cans'), (r'tin(?! (?:foil|man)\b)', 'can'),
    (r'pictograms', 'picture graphs'), (r'pictogram', 'picture graph'),
    (r'forwards', 'forward'), (r'backwards', 'backward'),
    (r'right-angled', 'right'),
    (r'trapeziums', 'trapezoids'), (r'trapezium', 'trapezoid'),
    (r'timetables', 'schedules'), (r'timetable', 'schedule'),
    (r'formulae', 'formulas'), (r'per cent', 'percent'), (r'anticlockwise', 'counterclockwise'),
    (r'carriages', 'train cars'), (r'carriage', 'train car'),
    (r'gran', 'Grandma'), (r'films', 'movies'), (r'film', 'movie'), (r'cinema', 'movie theater'),
    (r'corridor', 'hallway'), (r'high street', 'Main Street'), (r'main road', 'Park Road'),
    (r'minibuses', 'vans'), (r'minibus', 'van'), (r'coaches(?! (?:it|them|you)\b)', 'buses'), (r'coach(?= (?:seats|has|is|holds|goes)\b|:|\.|<|")', 'bus'),
    (r'journeys', 'trips'), (r'journey', 'trip'), (r'flapjacks', 'oat bars'), (r'flapjack', 'oat bar'),
    (r'car park', 'parking lot'), (r'sweets', 'candies'), (r'biscuits', 'cookies'), (r'biscuit', 'cookie'),
    (r'ladybirds', 'ladybugs'), (r'ladybird', 'ladybug'), (r'parcels', 'packages'), (r'parcel', 'package'),
    (r'rubbers', 'erasers'), (r'rubber(?! band)', 'eraser')]]
SIMPLE = [(r, n) for r, n in SIMPLE if n != 'Park Road']
FIRST = [(rx(L + p), n) for p, n in [
    (r'(flexible partitioning of numbers) to (\d[\d,]*(?: 000)*)', lambda m: case(m[1], 'break apart numbers') + f' to {m[2]} in different ways'),
    (r'(flexibly partition) (numbers to \d[\d,]*(?: 000)*|decimals)', lambda m: case(m[1], 'break apart') + f' {m[2]} in different ways'),
    (r'(flexible partitioning of numbers)' + R, lambda m: case(m[1], 'breaking apart numbers in different ways')),
    (r'(flexible partitioning)' + R, lambda m: case(m[1], 'breaking apart in different ways')),
    (r'(flexible partitions?)' + R, lambda m: case(m[1], 'different ways to break apart')),
    (r'(vertically opposite)(\*?) (angles?)\b', lambda m: case(m[1], 'vertical') + m[2] + ' ' + m[3]),
    (r'(angle) vertically opposite (?=\d)', lambda m: m[1] + ' vertical to '),
    (r'(tick) to tick' + R, lambda m: case(m[1], 'tick mark') + ' to tick mark'),
    (r'(lift) line' + R, lambda m: case(m[1], 'elevator') + ' line'),
    (r'(square mark: )right-angled', lambda m: m[1] + 'right angle'),
    (r'(partition) tree', lambda m: case(m[1], 'break-apart') + ' tree'),
    (r'(divide) a partition that came', lambda m: m[1] + ' parts that came'),
    (r'([Uu]se the) partition to work out', lambda m: m[1] + ' parts to work out'),
    (r'(an exchange) partition' + R, lambda m: 'parts from an exchange'),
    (r'((?:we check|correct|the other) )partitions', lambda m: m[1] + 'ways to break apart'),
    (r'(is|are) (\*?)(vertically opposite)(\*?) (?=(?:to )?(?:\d|[a-z]\b|\[))', lambda m: f'{m[1]} {m[2]}vertical to{m[4]} '),
    (r'(vertically opposite)' + R, lambda m: case(m[1], 'vertical angles')),
    (r'(a|1|one) dice' + R, lambda m: m[1] + ' die'),
    (r'(an?) imperial' + R, lambda m: ('A' if m[1][0] == 'A' else 'a') + ' customary'),
    (r'(imperial)' + R, lambda m: case(m[1], 'customary')),
    (r'(a|the) lift(?= (?:starts|goes|is|at|to|from|up|down|in)\b|[.,?”"<])', lambda m: (m[1] + 'n' if m[1] in 'aA' else m[1]) + ' elevator'),
    (r'(a|A) rubber(?! band)' + R, lambda m: m[1] + 'n eraser')]]
NOUN = rx(L + r'(?<!partner )(?<!student )(?<!child )(?<!person )((?:(?:usual|new|one|both|every|either|exchange|only|flexible|first|last|other|\d-part|standard|non-standard|good|best|different|easy|new|second|equal|complete|decimal|two-part|unbundled|many|two|three|\d+|which|the|a|this|each|\w+[’\']s) )+)(partitions?)' + R + r'(?! (?:into|\d))')
PRON = rx(L + r'(partition)(s?) (it|them|each|both)' + R)
PART = [(rx(L + p + R), n) for p, n in [(r'partitioning', 'breaking apart'), (r'partitioned', 'broken apart'), (r'partitions', 'breaks apart'), (r'partition', 'break apart')]]
OFF = r'(?= (?:each|every|the (?!box|ones|answer)|them\b|it\b|sides?\b|\d+ (?:sides|dots)|as you\b|together\b|off\b))'
TICK = [
    (rx(L + r'(tick) or (?:a )?cross' + R), lambda m: case(m[1], 'check') + ' or X'),
    (rx(L + r'((?:an?|the|each|every|same|middle|red|first|second|third|\d+(?:st|nd|rd|th)?|no|one|two|both|both the|equal-side|minute|big|small|to|from|between|counting|count|with|its|crowded|fraction|halfway|line[’\']s|lesson[’\']s|\d+-minute) )(tick)(s?)' + R +
        r'(?! (?:marks?|each|every|them|it|the|sides|off|only if|a and|b and|c and|one)\b)'), 'NOUN'),
    (rx(L + r'(ticks)' + R + r'(?! (?:it|each|them|the)\b)'), 'NOUNS'),
    (rx(L + r'(ticking)' + R), lambda m: case(m[1], 'checking off')),
    (rx(L + r'(ticked)' + R), lambda m: case(m[1], 'checked')),
    (rx(L + r'(ticks)' + R), lambda m: case(m[1], 'checks')),
    (rx(L + r'(tick) (it|them)' + R), lambda m: case(m[1], 'check') + f' {m[2]} off'),
    (rx(L + r'(tick) off' + R), lambda m: case(m[1], 'check off')),
    (rx(L + r'(tick)' + OFF), lambda m: case(m[1], 'check off')),
    (rx(L + r'(tick)' + R + r'(?! marks?\b)'), lambda m: case(m[1], 'check'))]
BRACKET = [(rx(L + p + R), n) for p, n in [(r'open brackets?', 'open parenthesis'), (r'close brackets?', 'close parenthesis'), (r'brackets', 'parentheses'), (r'(?<!a )(?<!the )(?<!whole )bracket(?= (?:open parenthesis )?\d)', 'parenthesis')]]
ANY = rx(r'cuboid|partition|\bjugs?\b|\btins?\b|\btick(?:s|ed|ing)?\b|vertically opp|right-angled|pictogram|forwards|backwards|\bdice\b|carriage|\bgran\b|\bfilms?\b|corridor|minibus|\bcoach|journey|formulae|imperial|\bbrackets?\b|'
         r'flapjack|cinema|car park|high street|\bsweets\b|biscuit|\brubbers?\b|trapezium|timetable|ladybird|parcel|per cent|anticlockwise|\blift\b')
SINGLE = rx('(' + Q + r')(' + r"cuboids?|partition(?:s|ed|ing)?|jugs?|tins?|tick(?:s|ed|ing)?|pictograms?|forwards|backwards|right-angled|trapezium|timetable|formulae|carriages?|gran|films?|cinema|corridor|minibus(?:es)?|coach(?:es)?|journeys?|imperial|brackets?|flapjacks?|sweets|biscuits?|parcels?|rubbers?|lift" + r')(' + Q + ')')
KEEP = re.compile(r'<style[^>]*>.*?</style>|\bclass=\\*"[^"]*"|\b(?:href|src|id|data-(?:id|key|src|slug|k|unit|sec|part|act))=\\*"[^"]*"|https?://[^\s"\'<>\\]+|data:[a-z]+/[a-z0-9+.-]+;base64,[A-Za-z0-9+/=]*|'
                  r'"(?:url|path|href|file|src|source|wrm|drive|video|ccss_text|standard_text)": ?"(?:\\.|[^"\\])*"|(?:lessons|papers)/[\w./-]+', re.S)


def words(t, slug=''):
    """the rule itself, on a run of words with no code in it"""
    if not ANY.search(t): return t
    for r, f in FIRST: t = r.sub(f, t)
    if 'artition' in t or 'ARTITION' in t:
        def ok(m):
            a = t0[max(0, m.start() - 70):m.start()]; b = t0[m.end():m.end() + 70]
            a = re.split(r'[.!?](?=[ <”"\\])|</|\\n|&quot;', a)[-1]; b = re.split(r'[.!?](?=[ <”"\\])|</|\\n|&quot;', b)[0]
            if re.match(r'\W{0,8}(?:both )?(?:<[^>]*>)*\d', b): return True
            return not (SHAPE.search(a + ' ' + b) or SHAPEY.search(slug) and not re.search(r'\d|number|tens|ones|decimal', b))
        t0 = t; t = NOUN.sub(lambda m: m[0] if not ok(m) else m[1] + ('ways' if m[2].lower().endswith('s') else 'way') + ' to break apart', t)
        t0 = t; t = PRON.sub(lambda m: m[0] if not ok(m) else case(m[1], 'break') + m[2] + f' {m[3]} apart' if m[3].lower() in ('it', 'them') and ok(m) else m[0], t)
        for r, n in PART:
            t0 = t; t = r.sub(lambda m: case(m[0], n) if ok(m) else m[0], t)
    if re.search(r'\btick', t, re.I):
        for r, f in TICK:
            t0 = t
            def mark(m):
                near = t0[max(0, m.start() - 60):m.end() + 60]
                return ' check mark' if re.search(r'table|column|\bbox|\bcard|answer|✓|☐|\bcross|\bYes\b', near) and not re.search(r'number line|ruler|\bcm\b|inch|scale|clock|equal[- ]side', near) else ' tick mark'
            if f == 'NOUN': t = r.sub(lambda m: m[1].rstrip() + mark(m) + m[3], t)
            elif f == 'NOUNS': t = r.sub(lambda m: case(m[1], 'check marks' if re.search(r'✓|\bcross|[Bb]ox', t0[max(0, m.start() - 40):m.end() + 40]) else 'tick marks'), t)
            else: t = r.sub(f, t)
    if re.search(r'bracket', t, re.I) and not re.search(r'parenthes|braces|\[ ?\]', t, re.I):
        for r, n in BRACKET: t = r.sub(lambda m: case(m[0], n), t)
    for r, n in SIMPLE: t = r.sub(lambda m: n if n in ('Grandma', 'Main Street') else case(m[0], n), t)
    return t


CUT = re.compile(r'((?:</p>|<\\/p>|</li>|<\\/li>|</div>|<\\/div>|</h\d>|<\\/h\d>|</td>|</text>|\n)+)')


@functools.lru_cache(200000)
def part(t, slug): return words(t, slug)


def fix(t, slug='', js=False):
    """a whole file or string: code, addresses and names of tools are kept apart from the words"""
    if not ANY.search(t): return t
    hold = []
    def put(m): hold.append(m[0]); return f'\x01{len(hold) - 1}\x02'
    t = KEEP.sub(put, t)
    def single(m):
        if m[2].lower() not in ('forwards', 'backwards') and re.match(r'\s*:', t[m.end():m.end() + 3]): return put(m)
        a = t[max(0, m.start() - 400):m.start()]
        f = re.search(r'([\w-]+)' + Q + r'?\s*:\s*(?:\[[^{}:]*)?$', a)
        if f and re.fullmatch(SHOWN, f[1]) and not js:
            return m[1] + words(m[2], slug) + m[3]
        if m[2].lower() in ('forwards', 'backwards'): return m[1] + m[2][:-1] + m[3]
        return put(m)
    t = SINGLE.sub(single, t)
    t = ''.join(part(x, slug) for x in CUT.split(t))
    while '\x01' in t: t = re.sub('\x01(\\d+)\x02', lambda m: hold[int(m[1])], t)
    return t


OUT = re.compile(r'^(?:awsaj/|handoff/|index\.html$|sw\.js|lessons/_kit/(?:handoff|mastery|us_|brand)|lessons/mastery/|lessons/bundles/|lessons/player/res/|lessons/intervention/clips\.json|'
                 r'lessons/[\w-]+/mastery\.js|lessons/player/mastery|home/(?:vendor|mw4k|ixl|mastery|ws_extra|lesson_tags|std_index|build_)|lessons/_kit/(?:ixl|drive_|build_mw4k|build_ixl|exchange_words|hops_|round))|_test\.(?:js|py)$|\.min\.|node_modules|/vendor/')
def files():
    fs = subprocess.check_output(['git', '-C', ROOT, 'ls-files', '-z'], text=True).split('\0')
    return [f for f in fs if re.search(r'\.(html|json|js|py|tsv)$', f) and not OUT.search(f) and f.split('/')[0] in ('lessons', 'home', 'pd')]


def one(job):
    f, w = job; p = os.path.join(ROOT, f)
    t = open(p, encoding='utf-8').read()
    if not ANY.search(t): return f, None, []
    m = re.match(r'lessons/(?:papers/|tests/)?((?:pk|k|g\d)-[\w-]+)/', f) or re.search(r'/((?:pk|k|g\d)-[\w-]+)\.json$', f); slug = m[1] if m else ''
    if f.endswith('.js'): return f, 'js', []
    u = fix(t, slug)
    if f.endswith('.py'):
        import io, tokenize
        nm = lambda s: [(x.string, x.start[0]) for x in tokenize.generate_tokens(io.StringIO(s).readline) if x.type == tokenize.NAME]
        a, b = t.split('\n'), u.split('\n')
        try:
            for (x, i), (y, _) in zip(nm(t), nm(u)):
                if x != y: b[i - 1] = a[i - 1]
        except Exception as e: return f, 'bad py', []
        u = '\n'.join(b)
    if u == t: return f, None, []
    if f.endswith('.json') and not f.endswith('regen_matches.json'): json.loads(u)
    log = []
    if not w:
        A = re.split(r'(?<=[.!?”>])|\\n|(?<=",)', t); B = re.split(r'(?<=[.!?”>])|\\n|(?<=",)', u)
        log = [(x.strip()[-170:], y.strip()[-170:]) for x, y in zip(A, B) if x != y] if len(A) == len(B) else [('?', '?')]
    if w: open(p, 'w', encoding='utf-8').write(u)
    return f, 'x', log


def kind(f):
    p = f.split('/')
    if re.match(r'(pk|k|g\d)-', p[1]): return 'lesson ' + p[-1]
    return '/'.join(p[1:3]) if p[1] in ('_kit', 'player') else p[1]


def main():
    w = '--write' in sys.argv; n = collections.Counter(); S = collections.Counter(); js = []
    with multiprocessing.Pool(3) as pool:
        for f, k, log in pool.imap_unordered(one, [(f, w) for f in files()], 16):
            if k == 'js': js.append(f); continue
            if k: n[kind(f)] += 1; S.update(log)
            if k == 'bad py': print('not read:', f)
    print(sum(n.values()), 'files to change', dict(n.most_common(40)))
    if '--dump' in sys.argv: json.dump([[a, b, c] for (a, b), c in S.most_common()], open('/tmp/a/usdiff.json', 'w'), ensure_ascii=False)
    if '--check' in sys.argv: sys.exit(1 if n else 0)


if __name__ == '__main__': main()
