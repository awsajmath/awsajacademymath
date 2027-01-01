#!/usr/bin/env python3
"""M9: build a materials list for every lesson.

Reads each lessons/<slug>/index.html (window.LESSON):
  - the "Concrete (hands-on)" steps of every problem (guideSlides),
  - the "Support" line of the Student sheet note (guide.Sheet),
  - the lesson's printed papers (sheet.pdf, cards.pdf, extra.pdf),
  - the lesson's screen tools (LESSON.tools).
Writes lessons/_kit/materials/<slug>.json and lessons/_kit/materials/index.json.

Amounts are per student (Tim, 8 Dec: 10 students a class, per student,
class = 10 student sets + 1 teacher demo set). The per-student amount is the
largest single build one student makes in the lesson, rounded up to a tidy
number. Real-only objects (balance, pitcher, meter stick) are per group of 3 or 4.

Run:  python3 -I lessons/_kit/materials_build.py
"""
import glob, html, json, math, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'lessons', '_kit', 'materials')
CLASS_STUDENTS = 10
GROUPS = 3  # groups of 3 or 4 in a class of 10

# id, name, regex, type (print/real), print stand-in, per (student/group/class),
# default amount when no number is given, unit word, step for rounding, cap
ITEMS = [
    ('pv_counters', 'Place value counters (1s, 10s, 100s, 1000s, decimals)',
     r'place[- ]value counters?|(?:thousandths?|hundredths?|tenths?|hundreds?|thousands?) counters?',
     'print', 'place value counter cards in rows', 'student', 20, 'counters', 10, 40),
    ('counters', 'Two-color counters', r'(?<!value )counters?\b', 'print',
     'card counters (circles in square cells)', 'student', 10, 'counters', 5, 50),
    ('cm_cubes', 'Centimeter cubes', r'cent[ie]met(?:er|re) cubes?|cm cubes?|unit cubes?(?= to build| for volume)',
     'real', 'cube nets or 1 cm squares', 'student', 12, 'cubes', 6, 64),
    ('base10_flats', 'Base 10 flats (hundreds)', r'(?:hundreds? |base[- ]?10 |\d+ )flats?\b|\bflats? \(|hundred squares? \(flat\)',
     'print', 'base 10 flat cards', 'student', 2, 'flats', 1, 10),
    ('base10_rods', 'Base 10 rods (tens)', r'(?:ten |tens )?rods?\b', 'print',
     'base 10 rod cards (1 by 10 strips)', 'student', 10, 'rods', 5, 30),
    ('base10_units', 'Base 10 unit cubes (ones)', None, 'print',
     'base 10 unit squares', 'student', 10, 'units', 5, 30),
    ('cubes', 'Linking cubes (2 or more colors)', r'(?:linking |snap |multilink |connecting )?cubes?\b(?! nets?)',
     'print', 'cube squares in 2 colors', 'student', 10, 'cubes', 5, 50),
    ('straws', 'Straws (with rubber bands for bundles of 10)', r'\bstraws?\b|\bbundles?(?= of)|\brubber bands?\b',
     'real', 'base 10 rod cards', 'student', 20, 'straws', 10, 50),
    ('ten_frames', 'Ten frames', r'(?:double |two )?ten[- ]frames?|tens frames?|five[- ]frames?', 'print',
     None, 'student', 1, 'frames', 1, 10),
    ('bead_string', 'Bead string or rekenrek', r'bead[- ]strings?|rekenreks?|\bbeads?\b', 'real',
     'bead strip card with a paper clip marker', 'student', 1, 'string', 1, 1),
    ('number_line', 'Number line', r'number lines?|\b\d+ to \d+ line\b|(?:empty|open|blank) lines?', 'print',
     None, 'student', 1, 'line', 1, 1),
    ('number_track', 'Number track', r'number tracks?', 'print', None, 'student', 1, 'track', 1, 1),
    ('hundred_chart', 'Hundred square (100 or 120 chart)', r'hundred squares?(?! \(flat)|hundred charts?|1(?:00|20) (?:chart|square)s?',
     'print', None, 'student', 1, 'chart', 1, 1),
    ('mult_chart', 'Multiplication chart', r'multiplication (?:chart|square|grid)s?|times[- ]table (?:chart|square|grid)s?',
     'print', None, 'student', 1, 'chart', 1, 1),
    ('pv_chart', 'Place value chart or mat', r'place[- ]value (?:charts?|mats?|grids?)|\b(?:tens and ones|(?:th ?\|? ?)?(?:h ?\|? ?)?t ?\|? ?o) (?:mats?|charts?|grids?|frames?)\b',
     'print', None, 'student', 1, 'mat', 1, 1),
    ('part_whole_mat', 'Part-whole mat', r'part[- ]whole (?:mats?|models?|diagrams?)|cherry (?:mats?|models?)',
     'print', None, 'student', 1, 'mat', 1, 1),
    ('plates', 'Paper plates, cups or hoops (for equal groups)',
     r'paper plates?|\bplates?\b|\bcups?\b(?! of)|\bhoops?\b|string rings?|\bbowls?\b|\btrays?\b',
     'real', 'group mats (squares on a sheet)', 'student', 4, 'plates', 1, 12),
    ('dice', 'Dice', r'\bdice\b|\bdie\b|\bspinners?\b', 'real', 'printed spinner with a pencil and paper clip',
     'group', 2, 'dice', 1, 4),
    ('digit_cards', 'Digit or number cards', r'(?:digit|number|numeral|place value) cards?|cards? (?:0|1) to \d+',
     'print', None, 'student', 1, 'set', 1, 1),
    ('sign_cards', 'Sign cards (<, >, =, +, -)', r'sign cards?|symbol cards?|&lt;|&gt;|< and >|greater than cards?',
     'print', None, 'student', 1, 'set', 1, 1),
    ('word_cards', 'Word or picture cards', r'(?:word|picture|event|vocabulary|shape|day|month|label|question) cards?',
     'print', None, 'student', 1, 'set', 1, 1),
    ('dot_cards', 'Dot cards or dominoes', r'dot cards?|dominoe?s?|playing cards?', 'print', None, 'student', 1, 'set', 1, 1),
    ('fraction_pieces', 'Fraction strips or pieces', r'fraction (?:strips?|pieces?|bars?|tiles?|walls?|towers?)',
     'print', None, 'student', 1, 'set', 1, 1),
    ('fraction_circles', 'Fraction circles', r'fraction circles?|circle pieces?', 'print',
     'fraction circles printed in square cells', 'student', 1, 'set', 1, 1),
    ('paper_to_fold', 'Paper strips, squares or circles to fold and cut',
     r'(?:paper|card) (?:strips?|squares?|circles?|rectangles?|shapes?)|strips? of paper|fold(?:s|ed)? (?:a|the|it)|\bfold\b',
     'print', None, 'student', 3, 'pieces', 1, 10),
    ('coins_notes', 'Coins and notes (play money)', r'\bcoins?\b|\bnotes?\b|bank ?notes?|play money',
     'print', 'coin and note cards (circles in square cells)', 'student', 10, 'coins and notes', 5, 30),
    ('clock', 'Geared or paper clock', r'\bclocks?\b|clock faces?', 'print', 'paper clock with a split pin',
     'student', 1, 'clock', 1, 1),
    ('timer', 'Sand timer or stopwatch', r'(?:sand )?timers?|stop ?watch(?:es)?|stopclock', 'real', None, 'class', 1, 'timer', 1, 1),
    ('calendar', 'Calendar', r'calendars?', 'print', None, 'class', 1, 'calendar', 1, 1),
    ('ruler', 'Ruler (cm)', r'\brulers?\b', 'print', '25 cm paper ruler strip', 'student', 1, 'ruler', 1, 1),
    ('meter_stick', 'Meter stick or tape measure', r'met(?:er|re) sticks?|tape measures?|measuring tapes?|trundle wheels?',
     'real', 'paper meter strip (4 joined 25 cm strips)', 'group', 1, 'stick', 1, 1),
    ('string', 'String or ribbon', r'\bstring\b(?! rings?)|\bribbon\b|\byarn\b', 'real', None, 'student', 1, 'piece', 1, 1),
    ('nonstandard_units', 'Small objects to measure with (paper clips, blocks, hand spans)',
     r'paper ?clips?|hand ?spans?|footsteps?|cubes? to measure|lolly sticks?|craft sticks?|lollipop sticks?|pencils? to measure',
     'real', 'paper clip strip cards', 'student', 10, 'objects', 5, 20),
    ('balance', 'Balance scale', r'balance scales?|pan balances?|\bbalances?\b(?! the)|kitchen scales?|weighing scales?|(?:on|onto|in) (?:a|the) (?:real )?scales?\b',
     'real', 'picture card of the scale (no real weighing)', 'group', 1, 'scale', 1, 1),
    ('weights', 'Weights or mass objects (1 kg, 100 g ...)', r'\bweights?\b|\b\d+ ?(?:kg|g) (?:weights?|masses?|bags?)',
     'real', None, 'group', 1, 'set', 1, 1),
    ('containers', 'Pitchers, cups and containers with water or rice',
     r'\bjugs?\b|containers?|bottles?|measuring (?:cups?|pitchers?|cylinders?)|\bbuckets?\b|\bwater\b|\brice\b',
     'real', 'picture card of the pitcher scale', 'group', 2, 'containers', 1, 4),
    ('thermometer', 'Thermometer', r'thermomet(?:er|ers)', 'print', 'paper thermometer with a sliding strip', 'class', 1, 'thermometer', 1, 1),
    ('shapes_2d', '2D shapes (pattern blocks, shape cut-outs)',
     r'pattern blocks?|2-?d shapes?|plastic shapes?|shape pieces?|tangrams?|attribute blocks?|real shapes?|shape tiles?',
     'print', 'shape cards cut on straight lines', 'student', 6, 'shapes', 1, 12),
    ('shapes_3d', '3D shapes (solids)', r'3-?d shapes?|\bsolids?\b|rectangular prisms?|cylinders?|\bcones?\b|spheres?|pyramids?|prisms?',
     'real', 'nets printed on card', 'group', 6, 'shapes', 1, 10),
    ('geoboard', 'Geoboard and bands', r'geoboards?', 'real', 'dot paper', 'student', 1, 'board', 1, 1),
    ('tiles', 'Square tiles', r'square tiles?|\btiles?\b(?! cards?)', 'print', 'square tile cards', 'student', 12, 'tiles', 6, 48),
    ('grid_paper', 'Grid or dot paper', r'(?:grid|squared|square|dot|graph|centimeter|cm) papers?|grid sheets?', 'print', None, 'student', 1, 'sheet', 1, 1),
    ('angle_tools', 'Right-angle checker or protractor', r'protractors?|right[- ]angle (?:checkers?|testers?|finders?)|paper right angles?|angle (?:checkers?|testers?|makers?)|paper corners?',
     'print', 'paper right-angle checker (folded square)', 'student', 1, 'tool', 1, 1),
    ('mirror', 'Mirror', r'\bmirrors?\b', 'real', 'fold the paper on the line', 'student', 1, 'mirror', 1, 1),
    ('objects', 'Small toys or objects to count and sort', r'\btoys?\b|teddy|teddies|\bbears?\b|small objects|\bbuttons?\b|\bshells?\b|pebbles?|\bstones?\b|counting objects|classroom objects',
     'real', 'card counters', 'student', 10, 'objects', 5, 20),
    ('bags_boxes', 'Bags or boxes to sort into', r'feely bags?|sorting (?:bags?|boxes|trays?|hoops?)|paper bags?|zip bags?|\bbaskets?\b|\bjars?\b|sort (?:them |it )?into (?:\d+ )?(?:bags?|boxes|trays?)',
     'real', 'sorting mat (2 or 3 squares on a sheet)', 'group', 2, 'bags', 1, 4),
    ('whiteboard', 'Mini whiteboard and pen', r'(?:mini )?white ?boards?|dry[- ]erase', 'real', 'laminated blank card', 'student', 1, 'board', 1, 1),
    ('stickers', 'Stickers or sticky notes', r'stickers?|sticky notes?|post-?its?', 'real', None, 'student', 5, 'stickers', 5, 10),
]
IDX = {it[0]: it for it in ITEMS}
COMPILED = [(it[0], re.compile(it[2], re.I)) for it in ITEMS if it[2]]

# Screen tool keys -> friendly names (from lessons/_kit/tools_catalog.py where it has them)
def tool_names():
    names = {}
    p = os.path.join(ROOT, 'lessons', '_kit', 'tools_catalog.py')
    try:
        src = open(p).read()
        for k, n in re.findall(r"T\('([a-z0-9_]+)',\s*'([^']+)'", src):
            names[k] = n
    except OSError:
        pass
    return names

NUM = r'(\d{1,3}(?:,\d{3})*|\d+)'
WORDNUM = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7,
           'eight': 8, 'nine': 9, 'ten': 10, 'twelve': 12, 'twenty': 20, 'a': 1, 'an': 1}

def toint(x):
    x = x.lower()
    return WORDNUM[x] if x in WORDNUM else int(x.replace(',', ''))

def clean(t):
    t = re.sub(r'<[^>]+>', ' ', t)
    return html.unescape(t).replace(' ', ' ')

def count_before(text, start):
    """Number written just before an item word: '14 counters', '2 ten frames',
    '20 red and yellow counters'. Up to 3 words between."""
    pre = text[max(0, start - 40):start]
    m = re.search(r'(?:^|[^\d.,/])(\d{1,3}(?:,\d{3})*|\d+|two|three|four|five|six|seven|eight|nine|ten|twelve|twenty)\s+((?:[A-Za-z-]+\s+){0,3})$', pre, re.I)
    if not m:
        return None
    # only describing words in between ('20 red and yellow counters' is fine,
    # '8 counters on a ten frame' must not give 8 ten frames)
    stop = {'on', 'in', 'of', 'to', 'with', 'the', 'a', 'an', 'each', 'onto', 'into', 'from',
            'for', 'at', 'is', 'are', 'left', 'by', 'than', 'as', 'or', 'counters', 'cubes',
            'rods', 'plates', 'cups', 'groups', 'rows', 'towers', 'tens', 'ones', 'hundreds',
            'has', 'have', 'gets', 'makes', 'needs', 'was', 'were'}
    if any(w.lower() in stop for w in m.group(2).split()):
        return None
    # '0 to 10 paper strip', '1 to 20 track': a range, not a count
    if re.search(r'\b(?:to|and|-)\s*$', pre[:m.start(1)]):
        return None
    # skip "3 × 4 counters" style products and fractions like 1/4
    if re.search(r'[×x*/]\s*$', pre[:m.start(1)].rstrip()) :
        return None
    return toint(m.group(1))

def base10_from_line(line):
    """'Build 67 and 28 with rods and cubes' -> (tens, ones, hundreds)."""
    if not re.search(r'rods?|flats?', line, re.I):
        return None
    m = re.search(r'(?:build|show|make|count out|put out|take)\s+((?:\d[\d,]*)(?:\s*(?:,|and|\+|-|then)\s*\d[\d,]*)*)', line, re.I)
    if not m:
        return None
    nums = [int(n.replace(',', '')) for n in re.findall(r'\d[\d,]*', m.group(1))]
    nums = [n for n in nums if n < 1000]
    if not nums:
        return None
    h = sum(n // 100 for n in nums)
    t = sum((n // 10) % 10 for n in nums)
    o = sum(n % 10 for n in nums)
    return t, o, h

def nice(n, step, cap):
    n = max(1, n)
    n = int(math.ceil(n / float(step)) * step)
    return min(n, cap) if cap else n

def scan_problem(lines, found, where):
    """lines: the concrete steps of one problem. Updates found[id] = max need."""
    container = None  # last 'N plates/cups/groups'
    for raw in lines:
        line = clean(raw)
        low = line.lower()
        hits = {}
        spans = []
        for iid, rx in COMPILED:
            for m in rx.finditer(line):
                # base-10 context: 'cubes' next to rods means unit cubes
                use = iid
                if iid == 'cubes' and re.search(r'\brods?\b|\bflats?\b|base[- ]?10', low):
                    use = 'base10_units'
                if iid == 'counters' and re.search(r'place[- ]value|thousandths|hundredths|tenths', low):
                    continue
                if iid == 'hundred_chart' and re.search(r'cut (?:a|the) (?:hundred|100) square|(?:hundred|100) squares? into', low):
                    use = 'grid_paper'
                if iid == 'plates' and re.search(r'cups? of|plate of food', low):
                    continue
                if iid == 'coins_notes' and re.search(r'\bnote (?:it|the|down|that)|\bnotes? (?:the|it)\b', low):
                    continue
                # 'a 100 counter', 'the 700 counters': the number is the value printed on it, not how many
                value = iid == 'counters' and re.search(r'(?:^|[^\d,.])(?:\d[1-9]?0|0\.\d+|\d00|\d,000) $' if m.group(0).lower() == 'counter'
                                                        else r'(?:^|[^\d,.])(?:0\.\d+|\d00|\d,000) $', line[:m.start()])
                if value:
                    use = 'pv_counters'
                if any(a <= m.start() < b for a, b in spans):
                    continue
                spans.append((m.start(), m.end()))
                n = None if value else count_before(line, m.start())
                per = re.match(r'\s*\((?:about )?(\d+) per (?:student|child|pair)', line[m.end():])
                if per:
                    n = int(per.group(1))
                hits.setdefault(use, []).append(n)
        if not hits:
            continue
        # equal groups: 'Put 2 counters on each of 3 plates' / 'Put 6 plates. Put 3 on each'
        m = re.search(r'(\d+)\s+(?:plates|cups|hoops|bowls|groups|rows|towers|bags|boxes)', low)
        if m and 'plates' in hits:
            container = int(m.group(1))
        each = re.search(r'\b(?:on|in|into|to) each(?: of (?:the )?(\d+))?(?! other)|(\d+) (?:each|apiece)\b', low)
        b10 = base10_from_line(line)
        for iid, ns in hits.items():
            n = max([x for x in ns if x is not None], default=None)
            if iid in ('base10_rods', 'base10_units', 'base10_flats') and b10:
                t, o, h = b10
                n = {'base10_rods': t, 'base10_units': o, 'base10_flats': h}[iid] or n
            if n is not None and each and iid in ('counters', 'cubes', 'objects', 'base10_rods', 'base10_units', 'coins_notes', 'pv_counters'):
                k = each.group(1)
                k = int(k) if k else container
                if re.search(r'share|one for each|1 for each|between', low):
                    k = None
                if k:
                    n = n * k
            rec = found.setdefault(iid, {'need': 0, 'where': [], 'example': line.strip()})
            if n is not None and n > rec['need']:
                rec['need'] = n
                rec['example'] = line.strip()
            if where not in rec['where']:
                rec['where'].append(where)
        if 'base10_rods' in hits and b10 and b10[1] and 'base10_units' not in hits:
            rec = found.setdefault('base10_units', {'need': 0, 'where': [], 'example': line.strip()})
            rec['need'] = max(rec['need'], b10[1])
            if where not in rec['where']:
                rec['where'].append(where)

def amount_text(it, n):
    _, name, _, typ, stand, per, dflt, unit, step, cap = it
    if per == 'class':
        return '%d for the class' % n, n
    if per == 'group':
        total = n * (GROUPS + 1)
        return '%d per group of 3 or 4 (%d for the class with the teacher set)' % (n, total), total
    total = n * (CLASS_STUDENTS + 1)
    word = unit if n != 1 else re.sub(r's$', '', unit) if unit not in ('set',) else unit
    if unit in ('set', 'line', 'track', 'chart', 'mat', 'clock', 'ruler', 'board', 'tool', 'mirror', 'string', 'calendar', 'sheet', 'piece', 'stick', 'scale', 'thermometer', 'timer'):
        return '1 %s per student (%d for the class with the teacher set)' % (unit, total), total
    return '%d %s per student (%d for the class with the teacher set)' % (n, word, total), total

# amounts read by hand where the words of a step hide the number ("2 towers of 15 cubes" = 30)
AMOUNTS = {
    'g1-find-the-missing-number-within-20': {'cubes': 20, 'counters': 20},
    'g1-word-problems-how-many-more-how-many-fewer': {'cubes': 30},
    'g2-add-within-20-pick-a-fast-way': {'counters': 20, 'cubes': 20, 'ten_frames': 2, 'plates': 1},
    'g2-subtract-within-20-think-of-the-add-fact': {'counters': 15, 'ten_frames': 2},
}


def lesson_json(path, tnames):
    s = open(path).read()
    m = re.search(r'window\.LESSON = (\{.*?\});?\s*</script>', s, re.S)
    if not m:
        return None
    L = json.loads(m.group(1))
    slug = os.path.basename(os.path.dirname(path))
    secs = re.findall(r'<section data-sec="([^"]*)"', s)
    found = {}
    nprob = 0
    for i, g in enumerate(L.get('guideSlides') or []):
        if not g:
            continue
        sec = secs[i] if i < len(secs) else ''
        heads = re.findall(r'class="gqh">(.*?)<', g)
        blocks = re.findall(r'<h5>Concrete \(hands-on\)</h5><ol>(.*?)</ol>', g, re.S)
        for j, b in enumerate(blocks):
            nprob += 1
            label = heads[j] if j < len(heads) else sec
            where = label if heads and j < len(heads) else '%s (slide %d)' % (sec or 'lesson', i + 1)
            scan_problem(re.findall(r'<li>(.*?)</li>', b, re.S), found, where)
    support = ''
    sm = re.search(r'<h4>Support</h4><p>(.*?)</p>', (L.get('guide') or {}).get('Sheet', ''), re.S)
    if sm:
        support = clean(sm.group(1)).strip()
        scan_problem([support], found, 'Support line (Student sheet note)')
    # amounts
    items = []
    for iid, rec in found.items():
        it = IDX[iid]
        _, name, _, typ, stand, per, dflt, unit, step, cap = it
        n = rec['need'] or dflt
        if per == 'student':
            n = nice(n, step, cap)
        elif per == 'group':
            n = min(max(1, n), cap)
        else:
            n = 1
        n = AMOUNTS.get(slug, {}).get(iid, n)
        text, total = amount_text(it, n)
        concrete_where = [w for w in rec['where'] if not w.startswith('Support')]
        main = [w for w in concrete_where if not re.search(r'Warm-up|Check', w)]
        items.append({
            'id': iid,
            'item': name,
            'amount': text,
            'per': per,
            'per_amount': n,
            'class_total': total,
            'type': typ,
            'print_instead': stand if typ == 'real' else None,
            'used_in': 'lesson' if main or not concrete_where else 'warm-up or check only',
            'example': rec['example'][:160],
            'sources': rec['where'][:8] + (['... %d more' % (len(rec['where']) - 8)] if len(rec['where']) > 8 else []),
        })
    order = {it[0]: k for k, it in enumerate(ITEMS)}
    items.sort(key=lambda x: (x['used_in'] != 'lesson', order[x['id']]))
    papers = []
    d = os.path.dirname(path)
    for fn, name, amt in (('sheet.pdf', 'Student sheet', '1 per student'),
                          ('cards.pdf', 'No-pencil cards', '1 set per student'),
                          ('extra.pdf', 'Extra practice', '1 per student who needs it')):
        if os.path.exists(os.path.join(d, fn)):
            papers.append({'item': name, 'file': 'lessons/%s/%s' % (slug, fn), 'amount': amt})
    return {
        'slug': slug,
        'title': L.get('title'),
        'grade': L.get('grade'),
        'class_size': CLASS_STUDENTS,
        'manipulatives': [x['id'] for x in items],
        'materials': items,
        'printouts': papers,
        'screen_tools': [{'id': t, 'name': tnames.get(t, t)} for t in (L.get('tools') or [])],
        'support_line': support,
        'problems_scanned': nprob,
    }

def main():
    os.makedirs(OUT, exist_ok=True)
    tnames = tool_names()
    index = {}
    n = 0
    for path in sorted(glob.glob(os.path.join(ROOT, 'lessons', '*', 'index.html'))):
        r = lesson_json(path, tnames)
        if not r:
            continue
        with open(os.path.join(OUT, r['slug'] + '.json'), 'w') as f:
            json.dump(r, f, indent=1, ensure_ascii=False)
            f.write('\n')
        index[r['slug']] = {'title': r['title'], 'grade': r['grade'], 'manipulatives': r['manipulatives']}
        n += 1
    catalogue = {it[0]: {'name': it[1], 'type': it[3], 'print_instead': it[4], 'per': it[5]} for it in ITEMS}
    with open(os.path.join(OUT, 'index.json'), 'w') as f:
        json.dump({'about': 'M9 materials lists. One file per lesson: lessons/_kit/materials/<slug>.json. '
                            'Built by lessons/_kit/materials_build.py from the Concrete steps, the Support line, '
                            'the printed papers and the lesson tools. Amounts per student, class of %d + 1 teacher set.' % CLASS_STUDENTS,
                   'items': catalogue, 'lessons': index}, f, indent=1, ensure_ascii=False)
        f.write('\n')
    print('wrote', n, 'lessons to', OUT)
    import importlib.util  # the served copy for the kit page (lessons/materials/lists/)
    sp = importlib.util.spec_from_file_location('materials_publish', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'materials_publish.py'))
    mp = importlib.util.module_from_spec(sp); sp.loader.exec_module(mp); mp.main()

if __name__ == '__main__':
    main()
