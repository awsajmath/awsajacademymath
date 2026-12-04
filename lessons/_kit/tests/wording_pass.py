"""Site-wide wording pass outside lessons/tests/ (Tim's rules, MASTER_PROMPT 2): "assessment" not "test" (the noun that
means an assessment; the verb "test" = try or check is left alone), "instructional assistant" not "TA", US spelling,
no em dashes. File names, ids, URLs and code identifiers are left alone: a word only changes where it stands as a word
in text (not touching / . _ - $ or letters on either side, so "unit-tests.html", "data-test", "testIds" never match).
Usage: python3 lessons/_kit/tests/wording_pass.py [--apply] [--list RULE]    (dry run: counts per rule and per area)"""
import collections, json, os, re, subprocess, sys

ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True).stdout.strip()
SKIP_DIRS = ('lessons/tests/', 'handoff/', 'lessons/_kit/', 'tracker/test/', 'node_modules/')
EXT = ('.html', '.js', '.json', '.mjs')        # site files; .md/.txt notes and .css are not text people see
L, R = r'(?<![\w/.$\-])', r'(?![\w/$\-]|\.(?:html|js|json|pdf|png|py|css)\b)'


def cap(m, rep):
    w = m.group(0)
    if w.isupper() and len(w) > 2: return rep.upper()
    return rep[0].upper() + rep[1:] if w[0].isupper() else rep


def word(src, rep):
    rx = re.compile(L + src + R, re.I)
    return rx, (lambda m: cap(m, rep))


# --- "test" the noun meaning an assessment (the verb is not changed) ------------------------------------------------
def test_noun():
    rules = []
    # a/an before the new word
    rules.append(('test: a test X', re.compile(L + r'(a|A) (test)(s?)( (?:question|format|item|type|picture|is|of))' + R),
                  lambda m: ('an' if m.group(1) == 'a' else 'An') + ' ' + cap(re.match(r'.*', m.group(2)), 'assessment') + m.group(3) + m.group(4)))
    rules.append(('test: pre/post-test', re.compile(L + r'(pre|post)-(test)(s?)' + R, re.I),
                  lambda m: m.group(1) + '-' + cap(re.match(r'.*', m.group(2)), 'assessment') + m.group(3)))
    rules.append(('test: X test', re.compile(L + r'((?:unit|rung|strand|lesson|diagnostic|placement|end-of-unit|the|each|both|three|two|every|this|that|next|same|their|your|our|ccss|compare) )(test)(s?)' + R + r'(?! (?:each|which|it|the|a|an|if|for|your|every|with|one|all|them|whether|to|and|again|before|both|real|yours|on)\b)', re.I),
                  lambda m: m.group(1) + cap(re.match(r'.*', m.group(2)), 'assessment') + m.group(3)))
    rules.append(('test: test X', re.compile(L + r'(test)(s?)( (?:question|questions|format|formats|item|items|type|types|picture|day|week|results?|scores?|papers?|ask|tells|recommends|comes|are|is|files))' + R, re.I),
                  lambda m: cap(re.match(r'.*', m.group(1)), 'assessment') + m.group(2) + m.group(3)))
    return rules


US = [('colour', 'color'), ('colours', 'colors'), ('coloured', 'colored'), ('colouring', 'coloring'), ('favourite', 'favorite'),
      ('favourites', 'favorites'), ('centre', 'center'), ('centres', 'centers'), ('centred', 'centered'), ('behaviour', 'behavior'),
      ('behaviours', 'behaviors'), ('neighbour', 'neighbor'), ('neighbours', 'neighbors'), ('grey', 'gray'), ('maths', 'math'),
      ('organise', 'organize'), ('organised', 'organized'), ('organising', 'organizing'), ('recognise', 'recognize'),
      ('recognises', 'recognizes'), ('recognised', 'recognized'), ('recognising', 'recognizing'), ('realise', 'realize'),
      ('summarise', 'summarize'), ('memorise', 'memorize'), ('visualise', 'visualize'), ('visualising', 'visualizing'),
      ('partitioning', 'partitioning'), ('analyse', 'analyze'), ('practise', 'practice'), ('practised', 'practiced'),
      ('practising', 'practicing'), ('programme', 'program'), ('labelled', 'labeled'), ('labelling', 'labeling'),
      ('modelled', 'modeled'), ('modelling', 'modeling'), ('travelled', 'traveled'), ('cancelled', 'canceled'),
      ('metre', 'meter'), ('metres', 'meters'), ('centimetre', 'centimeter'), ('centimetres', 'centimeters'),
      ('millimetre', 'millimeter'), ('millimetres', 'millimeters'), ('kilometre', 'kilometer'), ('kilometres', 'kilometers'),
      ('litre', 'liter'), ('litres', 'liters'), ('millilitre', 'milliliter'), ('millilitres', 'milliliters'),
      ('aeroplane', 'airplane'), ('aeroplanes', 'airplanes'), ('sweets', 'candies'), ('biscuit', 'cookie'), ('biscuits', 'cookies'),
      ('stripy', 'striped'), ('spotty', 'spotted'), ('tyre', 'tire'), ('tyres', 'tires'), ('jumper', 'sweater'),
      ('rubbers', 'erasers'), ('pyjamas', 'pajamas'), ('cheque', 'check'), ('storey', 'story'), ('mum', 'mom'),
      ('learnt', 'learned'), ('spelt', 'spelled'), ('enrol', 'enroll'), ('fulfil', 'fulfill'), ('cosy', 'cozy'),
      ('defence', 'defense'), ('licence', 'license'), ('catalogue', 'catalog'), ('dialogue', 'dialog'), ('fibre', 'fiber'),
      ('theatre', 'theater'), ('litre', 'liter'), ('ageing', 'aging'), ('artefact', 'artifact'), ('plough', 'plow'),
      ('mould', 'mold'), ('honour', 'honor'), ('humour', 'humor'), ('flavour', 'flavor'), ('flavours', 'flavors'),
      ('harbour', 'harbor'), ('rumour', 'rumor'), ('odour', 'odor'), ('vapour', 'vapor'), ('labour', 'labor'),
      ('kerb', 'curb'), ('cheques', 'checks'), ('symmetrise', 'symmetrize'), ('categorise', 'categorize'),
      ('categorised', 'categorized'), ('categorising', 'categorizing'), ('apologise', 'apologize'), ('emphasise', 'emphasize'),
      ('prioritise', 'prioritize'), ('minimise', 'minimize'), ('maximise', 'maximize'), ('generalise', 'generalize'),
      ('generalising', 'generalizing'), ('standardised', 'standardized'), ('personalised', 'personalized'),
      ('utilise', 'utilize'), ('criticise', 'criticize'), ('specialise', 'specialize'), ('finalise', 'finalize'),
      ('colour-coded', 'color-coded'), ('subitise', 'subitize'), ('subitising', 'subitizing'), ('subitised', 'subitized')]
US = [(a, b) for a, b in dict(US).items() if a != b]


def rules():
    out = list(test_noun())
    out.append(('TA', re.compile(r'(?<![\w/.$\-])TAs?(?![\w/$\-(])'), lambda m: 'instructional assistant' + ('s' if m.group(0).endswith('s') else '')))
    us = dict(US)
    alt = '|'.join(sorted((re.escape(a) for a in us), key=len, reverse=True))
    out.append(('US', re.compile(L + '(' + alt + ')' + R, re.I), lambda m: cap(m, us[m.group(0).lower()])))
    # an em dash between words: a comma; a lone em dash (an empty table cell): an en dash
    out.append(('em dash', re.compile(r'(?<=[\w)”"’.!?])\s*(?:—|&mdash;|&#8212;)\s*(?=[\w(“"‘])'), lambda m: ', '))
    out.append(('em dash', re.compile(r'—|&mdash;|&#8212;'), lambda m: '–'))
    return out


RULES = rules()
QUICK = re.compile('test|TA|—|mdash|8212|' + '|'.join(re.escape(a) for a, _ in US), re.I)
STR = re.compile(r"""'(?:\\.|[^'\\\n])*'|"(?:\\.|[^"\\\n])*"|`(?:\\.|[^`\\])*`""")
SCRIPT = re.compile(r'(<script\b[^>]*>)(.*?)(</script>)|(<style\b[^>]*>.*?</style>)', re.S | re.I)


def _titles():
    """lesson titles (White Rose step names) are lookup keys in the home app (wsFind, "G1|recognise a half") and in
    lessons/index.json, which is not changed here: they keep their spelling (a question for Tim, STATUS.md)."""
    try: d = json.load(open(os.path.join(ROOT, 'lessons', 'index.json'), encoding='utf-8'))['lessons']
    except Exception: return None
    us = re.compile(L + '(' + '|'.join(re.escape(a) for a, _ in US) + ')' + R, re.I)
    ts = sorted({x['title'] for x in d if us.search(x.get('title', ''))}, key=len, reverse=True)
    return re.compile('|'.join(re.escape(t) for t in ts), re.I) if ts else None


TITLES = _titles()


def prose(t, count, where, only, no_us=False):
    """all rules on a piece of text people read; lesson titles are kept as they are."""
    kept = []
    if TITLES is not None:
        def hold(m):
            kept.append(m.group(0)); count['kept: lesson title'] += 1; where['kept: lesson title'][CUR[0]] += 1
            return f'\x00{len(kept) - 1}\x00'
        t = TITLES.sub(hold, t)
    t = _rules(t, count, where, only, no_us)
    return re.sub('\x00(\\d+)\x00', lambda m: kept[int(m.group(1))], t) if kept else t


def _rules(t, count, where, only, no_us=False):
    for name, rx, f in RULES:
        if no_us and name == 'US': continue
        def sub(m, name=name, f=f):
            key = name if name != 'US' else 'US: ' + m.group(0).lower()
            count[key] += 1; where[key][CUR[0]] += 1
            if only and key.startswith(only): print(CUR[1], '|', m.string[max(0, m.start() - 50):m.end() + 40].replace('\n', ' '))
            return f(m)
        t = rx.sub(sub, t)
    return t


def strings(code, count, where, only):
    """code: only string literals that hold prose (a space in them), so keys and identifiers never change."""
    def one(m):
        x = m.group(0); body = x[1:-1].strip()
        if ' ' not in body or '|' in body: return x                       # ids, keys ("G1|recognise a half")
        short = len(body.split()) <= 8 and not re.search(r'[.!?:]["”]?$|[.!?] ', body)   # a label or a title: spelling kept
        return prose(x, count, where, only, no_us=short)
    return STR.sub(one, code)


def html(t, count, where, only):
    out, pos = [], 0
    for m in SCRIPT.finditer(t):
        out.append(prose(t[pos:m.start()], count, where, only))
        if m.group(4): out.append(m.group(4))
        else: out.append(m.group(1) + strings(m.group(2), count, where, only) + m.group(3))
        pos = m.end()
    out.append(prose(t[pos:], count, where, only))
    return ''.join(out)


CUR = ['', '']


def area(p):
    if p.startswith('lessons/'):
        parts = p.split('/')
        return 'lessons/<lesson>/' + parts[-1] if len(parts) == 3 and parts[1] not in ('player',) else 'lessons/' + parts[1] + '/'
    return p.split('/')[0] + ('/' if '/' in p else '')


def files():
    out = subprocess.run(['git', 'ls-files'], capture_output=True, text=True, cwd=ROOT).stdout.split('\n')
    return [p for p in out if p.endswith(EXT) and not p.startswith(SKIP_DIRS) and p != 'lessons/index.json']


def main(a):
    apply = '--apply' in a
    only = a[a.index('--list') + 1] if '--list' in a else None
    count = collections.Counter(); where = collections.defaultdict(collections.Counter); changed = []
    for p in files():
        fp = os.path.join(ROOT, p)
        try: t = open(fp, encoding='utf-8', newline='').read()
        except (UnicodeDecodeError, FileNotFoundError): continue
        if not QUICK.search(t): continue
        CUR[0], CUR[1] = area(p), p
        new = html(t, count, where, only) if p.endswith('.html') else strings(t, count, where, only)
        if new != t:
            changed.append(p)
            if apply: open(fp, 'w', encoding='utf-8', newline='').write(new)
    tot = collections.Counter()
    for k, v in count.items(): tot[k.split(':')[0]] += v
    print('totals:', dict(tot), '| files changed:', len(changed))
    for k, v in sorted(count.items(), key=lambda x: -x[1]): print(f'  {v:6d}  {k}   ', dict(where[k].most_common(4)))
    if apply: open(os.path.join(ROOT, '.wording_changed.txt'), 'w').write('\n'.join(changed))


if __name__ == '__main__':
    main(sys.argv[1:])
