#!/usr/bin/env python3
"""Materials line for each problem in the teacher Guide (Tim, 11 Dec: "Materials: 10 counters, 1 ten frame").

Builds on M9 (materials_build.py): the same reading of each problem's "Concrete (hands-on)" steps, but kept per
problem, with the amount that problem needs (not the lesson's biggest build), and every problem listed (the M9
`sources` list stops at 8).

Writes lessons/materials/problems/<grade>.json (pk, k, g1 ... g5):
  {"grade": ..., "lessons": {"<slug>": {"problems": {"<where>": "10 counters, 1 ten frame", ...}, "none": [...], "guessed": [...]}}}
Every line there was written by reading the problem's steps (11 Dec). This script keeps them and only adds a
rule-based guess for a problem that has no line yet.
<where> is the same key as M9's `sources`: the problem's heading on a slide with several problems ("Warm-up 2",
"Check 5"), else "<section> (slide N)" with N the 1-based slide number ("I Do (slide 7)").
lessons/player/guide3.js reads the lesson's grade file and shows "Materials: ..." under the problem's Look for line.

Run after materials_build.py:  python3 -I lessons/_kit/materials_problems.py
"""
import glob, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import materials_build as M  # noqa: E402

# published (lessons/_kit is not): one file per grade keeps the site under the hosts' file limits
OUT = os.path.join(M.ROOT, 'lessons', 'materials', 'problems')

# short name per item for the line: (one, many). Items counted as "1 set", "1 chart" read as one thing.
SHORT = {
    'pv_counters': ('place value counter', 'place value counters'),
    'counters': ('counter', 'counters'),
    'cm_cubes': ('centimeter cube', 'centimeter cubes'),
    'base10_flats': ('base 10 flat', 'base 10 flats'),
    'base10_rods': ('base 10 rod', 'base 10 rods'),
    'base10_units': ('base 10 unit cube', 'base 10 unit cubes'),
    'cubes': ('linking cube', 'linking cubes'),
    'straws': ('straw', 'straws'),
    'ten_frames': ('ten frame', 'ten frames'),
    'bead_string': ('bead string', 'bead strings'),
    'number_line': ('number line', 'number lines'),
    'number_track': ('number track', 'number tracks'),
    'hundred_chart': ('hundred square', 'hundred squares'),
    'mult_chart': ('multiplication chart', 'multiplication charts'),
    'pv_chart': ('place value chart', 'place value charts'),
    'part_whole_mat': ('part-whole mat', 'part-whole mats'),
    'plates': ('plate or cup', 'plates or cups'),
    'dice': ('dice', 'dice'),
    'digit_cards': ('set of number cards', 'sets of number cards'),
    'sign_cards': ('set of sign cards', 'sets of sign cards'),
    'word_cards': ('set of word cards', 'sets of word cards'),
    'dot_cards': ('set of dot cards', 'sets of dot cards'),
    'fraction_pieces': ('set of fraction strips', 'sets of fraction strips'),
    'fraction_circles': ('set of fraction circles', 'sets of fraction circles'),
    'paper_to_fold': ('piece of paper to fold', 'pieces of paper to fold'),
    'coins_notes': ('coin or note', 'coins and notes'),
    'clock': ('clock', 'clocks'),
    'timer': ('timer', 'timers'),
    'calendar': ('calendar', 'calendars'),
    'ruler': ('ruler', 'rulers'),
    'meter_stick': ('meter stick', 'meter sticks'),
    'string': ('piece of string', 'pieces of string'),
    'nonstandard_units': ('paper clip or block', 'paper clips or blocks'),
    'balance': ('balance scale', 'balance scales'),
    'weights': ('set of weights', 'sets of weights'),
    'containers': ('pitcher or container', 'pitchers or containers'),
    'thermometer': ('thermometer', 'thermometers'),
    'shapes_2d': ('2D shape', '2D shapes'),
    'shapes_3d': ('3D shape', '3D shapes'),
    'geoboard': ('geoboard', 'geoboards'),
    'tiles': ('square tile', 'square tiles'),
    'grid_paper': ('sheet of grid paper', 'sheets of grid paper'),
    'angle_tools': ('right-angle checker', 'right-angle checkers'),
    'mirror': ('mirror', 'mirrors'),
    'objects': ('small object', 'small objects'),
    'bags_boxes': ('bag or box', 'bags or boxes'),
    'whiteboard': ('mini whiteboard', 'mini whiteboards'),
    'stickers': ('sticker', 'stickers'),
}
# one of these per student or group, whatever the steps' numbers say ("2 ten frames" stays 2; "a hundred square" is 1)
ONE_THING = {'line', 'track', 'chart', 'mat', 'clock', 'ruler', 'board', 'tool', 'mirror', 'string', 'calendar',
             'sheet', 'piece', 'stick', 'scale', 'thermometer', 'timer', 'set'}


def phrase(iid, need):
    it = M.IDX[iid]
    per, dflt, unit = it[5], it[6], it[7]
    n = need or (1 if iid == 'paper_to_fold' else dflt)
    if unit in ONE_THING and iid not in ('number_line', 'hundred_chart', 'pv_chart'):
        n = 1
    if iid in ('number_line', 'hundred_chart', 'pv_chart', 'ten_frames'):
        n = max(1, min(n, 10 if iid == 'ten_frames' else 4))   # "2 ten frames" yes; "20 on the number line" is not 20 lines
    one, many = SHORT[iid]
    s = '%d %s' % (n, one if n == 1 else many)
    if per == 'group':
        s += ' per group'
    elif per == 'class':
        s += ' for the class'
    return s


LOOSE = ('counters', 'cubes', 'objects', 'tiles', 'straws', 'cm_cubes')   # things counted one by one: the problem needs as many as its biggest count


def base10(low, found):
    """Rods and unit cubes: enough for the biggest number built or counted ("Show 40 with 4 rods. Add 1 rod and
    3 cubes. Count: 50, 53" needs 5 rods and 3 cubes), and for every "N rods" / "N cubes" said."""
    if not any(k in found for k in ('base10_rods', 'base10_units')):
        return
    if 'cubes' in found and 'base10_rods' in found and not re.search(r'linking|snap|multilink|tower', low):
        c = found.pop('cubes')           # "Take 5 rods and 9 cubes. Count on the cubes": the same unit cubes
        u = found.setdefault('base10_units', {'need': 0, 'where': c['where'], 'example': c['example']})
        u['need'] = max(u['need'] or 0, c['need'] or 0)
    vals = [int(m.group(1).replace(',', '')) for m in re.finditer(
        r'(?:build|show|make|count[^.:]*:|=)\s*(\d{1,3}(?:,\d{3})?)(?!\d|[.,/]\d)', low)]
    for m in re.finditer(r'count[^.:]*:\s*((?:\d+(?:,| \.\.\.)? )+\d+)', low):
        vals += [int(x) for x in re.findall(r'\d+', m.group(1))]
    vals += [int(m.group(1)) for m in re.finditer(r'(?:add|take away|take) \d+ (?:ten )?(?:rods?|cubes?)\s*:\s*(\d+)(?!\d|[.,/]\d)', low)]
    vals = [v for v in vals if v < 1000]
    # "Build 56 and 37", "Build 435 and 287 with base 10 blocks": both at once
    pairs = []
    for m in re.finditer(r'(?:build|make|show)\s+(\d{1,3}) and (\d{1,3})\b', low):
        a, b = int(m.group(1)), int(m.group(2))
        pairs.append((a // 100 + b // 100, (a // 10) % 10 + (b // 10) % 10, a % 10 + b % 10))
    if (any(v >= 100 for v in vals) or any(p[0] for p in pairs)) and 'base10_rods' in found and 'base10_flats' not in found:
        found['base10_flats'] = {'need': 0, 'where': found['base10_rods']['where'], 'example': ''}
    flats = 'base10_flats' in found
    rods = max([((v // 10) % 10) + (0 if flats else 10 * (v // 100)) for v in vals] + [p[1] for p in pairs] or [0])
    units = max([v % 10 for v in vals] + [p[2] for p in pairs] or [0])
    said_r = [int(m.group(1)) for m in re.finditer(r'(\d+) (?:ten |tens )?rods?\b', low)]
    said_r += [int(m.group(1)) * int(m.group(2)) for m in re.finditer(r'(\d+) (?:groups?|rows?|piles?) of (\d+) (?:ten |tens )?rods?\b', low)]
    if 'base10_flats' in found:          # flats: the hundreds of the biggest number built
        f = max([v // 100 for v in vals] + [p[0] for p in pairs] + [int(m.group(1)) for m in re.finditer(r'(\d+) (?:hundred |hundreds )?flats?\b', low)] + [0])
        if f:
            found['base10_flats']['need'] = min(f, 10)
    if 'base10_units' in found and not re.search(r'cubes?\b|units?\b|\bones?\b', low):
        found.pop('base10_units')        # "Make 4 groups of 3 ten rods": no ones in the steps
    said_u = [int(m.group(1)) for m in re.finditer(r'(\d+) (?:unit |ones? )?(?:cubes?|units?)\b', low)]
    # what the steps say wins over the M9 guess ("Take 5 rods and 3 cubes" is 3 cubes, not 5 + 3)
    for k, got, said in (('base10_rods', rods, said_r), ('base10_units', units, said_u)):
        if k in found and (got or said):
            found[k]['need'] = min(max([got] + said), 30)


def counts_up(raw, found):
    """The M9 reading takes the number written just before the item ("Put 3 red counters"). One problem often needs
    more: "Build 2 rows of 6 cubes ... 8 rows of 6 = 48" needs 48, "Put 3 red counters on a ten frame. Fill the empty
    squares with yellow: 7" needs 10, "Build cube towers of 10, 9 and 8" needs 27, "5 on one plate and 5 on another"
    needs 10. So for counters, cubes and small objects take the biggest of: rows/groups of, towers of (added up),
    the counts said in the steps ("Count: 9", "6 to 10"), and a full ten frame when the steps fill it."""
    text = ' '.join(M.clean(x) for x in raw)
    low = text.lower()
    base10(low, found)
    have = [k for k in LOOSE if k in found and (k != 'straws' or 'bundle' in low or len(found) == 1)]
    if not have:
        return
    # one counter hopped along a track or line ("Hop a counter on a number track: 5, 7, 9"): 1, whatever is counted
    if re.search(r'\b(?:a|one|1) (?:\w+ )?(?:counter|cube)\b', low) and not re.search(r'\beach\b|\bevery\b', low) \
            and re.search(r'\b(?:hop|jump|move|slide|walk)', low) and not any(found[k]['need'] > 1 for k in have):
        for k in have:
            found[k]['need'] = 1
        return
    if re.search(r'\bdecimal|\d\.\d|thousand|hundred|\bpv\b|place value|qr|\$|money', low):
        return                       # values, not counts of objects
    nums = []
    for m in re.finditer(r'(\d+) (?:rows?|groups?|columns?|plates?|towers?|bags?|cups?) of (\d+)', low):
        nums.append(int(m.group(1)) * int(m.group(2)))
    for m in re.finditer(r'towers?[^.:]*?(?:of|:) ((?:\d+|_+)(?:(?:,| and) (?:\d+|_+))+)', low):   # towers of 6, 7, ___, 9: all of them
        got = [int(x) for x in re.findall(r'\d+', m.group(1))]
        if '_' in m.group(1) and len(got) >= 2:
            got.append(got[-1] - 1)
        nums.append(sum(got))
    for m in re.finditer(r'towers? of ((?:\d+)(?:(?:,| and) \d+)+)', low):
        nums.append(sum(int(x) for x in re.findall(r'\d+', m.group(1))))
    for m in re.finditer(r'(?:tower|line|row|stick|train|group|pile) of (\d+)', low):
        nums.append(int(m.group(1)))
    # "Put 5 counters on one plate and 5 on another"
    # counts said aloud: "Count: 9", "Count on: 6 to 10", "1, 2, 3, 4, 5", "= 48"
    for m in re.finditer(r'(?:count[^.:]*:|=|count[^.]*?\bto)\s*(\d+)(?!\d|[.,/]\d)', low):
        nums.append(int(m.group(1)))
    for m in re.finditer(r'count[^.:]*:\s*((?:\d+(?:,| \.\.\.)? )+\d+)', low):   # "Count on from 6: 7, 8, 9, 10"
        nums += [int(x) for x in re.findall(r'\d+', m.group(1))]
    for m in re.finditer(r':\s*((?:\d+, ){2,}\d+)', low):                    # "Add one tower at a time: 3, 6, 9, 12"
        nums += [int(x) for x in re.findall(r'\d+', m.group(1))]
    for m in re.finditer(r'(\d+) ?(?:[×x]|by) ?(\d+)(?! ?[×x])', low):                    # "Build 3 × 8, 7 × 4 and 10 × 8"
        nums.append(int(m.group(1)) * int(m.group(2)))
    # "5 red and 3 blue counters", "6 in one ten frame and 6 in another"
    for m in re.finditer(r'(\d+) (?:\w+ ){0,2}and (\d+) \w+ (?:counters|cubes|straws)', low):
        nums.append(int(m.group(1)) + int(m.group(2)))
    for m in re.finditer(r'(\d+) (?:\w+ ){0,2}(?:on|in) (?:one|a|the first) [\w ]{1,15}? and (\d+) (?:on|in) (?:another|the other|a second)', low):
        nums.append(int(m.group(1)) + int(m.group(2)))
    if 'ten_frames' in found and re.search(r'\band (?:\d+ )?(?:in|on) another\b|\btwo ten|\b2 ten', low):
        found['ten_frames']['need'] = max(found['ten_frames']['need'] or 0, 2)
    if 'ten_frames' in found and re.search(r'fill|full|make 10|to 10\b', low):
        # one full frame; every frame only when the steps fill them all ("Fill ten frames one at a time")
        allf = re.search(r'fill (?:the |both |all )?(?:\w+ )?frames|fill ten frames|frames are full', low)
        nums.append(10 * (max(1, found['ten_frames']['need'] or 1) if allf else 1))
    nums = [n for n in nums if 0 < n <= 100]
    if not nums:
        return
    top = max(nums)
    k = have[0] if len(have) == 1 else max(have, key=lambda x: found[x]['need'] or 0)
    found[k]['need'] = max(found[k]['need'] or 0, top)


SINGLE = {'counters': 'counter', 'cubes': 'cube', 'tiles': 'tile', 'plates': 'plate|cup|hoop|bowl', 'objects': 'toy|ball|teddy',
          'nonstandard_units': 'paper ?clip|block|hand ?span|pencil', 'straws': 'straw', 'shapes_2d': 'shape|pattern block',
          'shapes_3d': 'solid|cube|cone|cylinder|sphere|pyramid|prism', 'containers': 'pitcher|container|bottle|cup|tank'}


def adjust(raw, found):
    """Clean-up rules from hand checks of random problems (Tim, 11 Dec: fix the wrong amounts by rule)."""
    low = ' '.join(M.clean(x) for x in raw).lower()
    money = re.search(r'\bcoins?\b|\bqr\b|\bdh\b|dirham|\$|\bcents?\b|\bdollars?\b|play money|bank ?notes?', low)
    # "sticky note", "read the note": not money
    if 'coins_notes' in found and not money:
        found.pop('coins_notes')
    if 'coins_notes' in found:
        # "Put out 2 QR 1 notes and a 50 dh coin": 3; "Put out the 3 coins": 3
        W = {'a': 1, 'an': 1, 'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5}
        cs = [W.get(m.group(1), None) or int(m.group(1)) for m in re.finditer(
            r'\b(\d+|a|an|one|two|three|four|five) (?:(?:qr|aed|\$) ?)?(?:\d+ (?:dh|fils|c|cents?) )?(?:\d+ )?(?:play |real )?(?:notes?|coins?)\b', low)]
        cs = [c for c in cs if c <= 30]
        if cs:
            found['coins_notes']['need'] = sum(cs)
    if 'shapes_3d' in found and 'cubes' in found and re.search(r'cubes?(?:,| and| or) (?:a |an )?(?:pyramid|cylinder|sphere|cone|rectangular prism|prism)|(?:pyramid|cylinder|sphere|cone|rectangular prism|prism)s?(?:,| and| or) (?:a |an )?cubes?', low):
        found.pop('cubes')               # "Hold a cube, a pyramid and a cylinder": 3D shapes, not linking cubes
        found['shapes_3d']['need'] = max(found['shapes_3d']['need'] or 0, len(re.findall(r'\b(?:cube|pyramid|cylinder|sphere|cone|rectangular prism|prism)s?\b', low)))
    if 'straws' in found and not found['straws']['need']:
        k = [int(x) for x in re.findall(r'(\d+) of \d+ ?cm', low)]   # "2 of 8 cm and 2 of 3 cm"
        if k:
            found['straws']['need'] = sum(k)
    # "Put a cone on halfway": a floor marker, not a 3D shape to study
    if 'shapes_3d' in found and not re.search(r'3-?d|solid|faces?|edges?|vertices|roll|stack|net', low):
        found.pop('shapes_3d')
    # "Lay it on the scale. Shade up to the arrow": a number scale, not a balance
    if 'balance' in found and not re.search(r'heav|light|weigh|balance|\bkg\b|\d ?g\b|mass|pan', low):
        found.pop('balance')
    # "Build 406 with counters: 4 hundreds, 0 tens, 6 ones": place value counters, one per digit
    if 'counters' in found and 'bundle' not in low and (re.search(r'\d+ hundreds?\b|\d+ tens\b|\d+ thousands?\b|place value|\bones counters?|\b(?:th|h|t|o)(?:, | )(?:h|t|o)\b', low)
                                or re.search(r'(?:build|make|show) \d{1,3},\d{3}|(?:build|make|show) [1-9]\d{2,} with counters', low)):
        c = found.pop('counters')
        built = [int(x.replace(',', '')) for x in re.findall(r'(?:build|show|make|put)\s+(\d{1,3}(?:,\d{3})*)', low)]
        need = max([sum(int(d) for d in str(v)) for v in built] + [0])
        if need and 'exchange' in low:
            need += 10
        pv = found.setdefault('pv_counters', {'need': 0, 'where': c['where'], 'example': c['example']})
        pv['need'] = max(pv['need'] or 0, need) if need else pv['need']
    elif 'pv_counters' in found:
        built = [int(x.replace(',', '')) for x in re.findall(r'(?:build|show|make|put)\s+(\d{1,3}(?:,\d{3})*)', low)]
        need = max([sum(int(d) for d in str(v)) for v in built] + [0])
        if need:
            found['pv_counters']['need'] = need + (10 if 'exchange' in low else 0)
    # "Hold a square tile", "a paper clip", "round a plate": one, when no number is given
    for k, words in SINGLE.items():
        if k in found and not found[k]['need'] and not re.search(r'\beach\b|\bevery\b', low):
            if re.search(r'\b(?:a|an|one) (?:\w+ ){0,2}(?:%s)\b(?!s)' % words, low) and \
                    not re.search(r'\d+ (?:\w+ ){0,2}(?:%s)s\b' % words, low):
                found[k]['need'] = 1


def lesson(path):
    s = open(path).read()
    m = re.search(r'window\.LESSON = (\{.*?\});?\s*</script>', s, re.S)
    if not m:
        return None
    L = json.loads(m.group(1))
    slug = os.path.basename(os.path.dirname(path))
    secs = re.findall(r'<section data-sec="([^"]*)"', s)
    probs = {}
    order = {it[0]: k for k, it in enumerate(M.ITEMS)}
    for i, g in enumerate(L.get('guideSlides') or []):
        if not g:
            continue
        sec = secs[i] if i < len(secs) else ''
        heads = re.findall(r'class="gqh">(.*?)<', g)
        blocks = re.findall(r'<h5>Concrete \(hands-on\)</h5><ol>(.*?)</ol>', g, re.S)
        for j, b in enumerate(blocks):
            where = heads[j] if heads and j < len(heads) else '%s (slide %d)' % (sec or 'lesson', i + 1)
            if where in probs:
                continue
            found = {}
            raw = [re.sub(r'\bsticky notes?', 'stickers', x) for x in re.findall(r'<li>(.*?)</li>', b, re.S)]
            raw = [re.sub(r'\bbundles? of (\d+ (?:counters|straws|sticks))', r'groups of \1', x) for x in raw]
            # "Build 524 with base 10 (blocks)": rods and cubes (and flats past 99)
            raw = [re.sub(r'with base[- ]?10(?: blocks)?', lambda m: 'with hundred flats, ten rods and cubes', x, flags=re.I) for x in raw]
            raw = [re.sub(r'\b(?:thousand|3d) cubes?|\b\d+ cubes? and \d+ (?:sphere|cone|cylinder)s?', 'solids',
                          re.sub(r'\bdice (?=pattern|arrangement|dots?)', 'dot ', x))
                   for x in raw]
            M.scan_problem(raw, found, where)
            counts_up(raw, found)
            adjust(raw, found)
            if 'ten_frames' in found:
                # n counters on ten frames need n/10 frames, rounded up ("Put 12 counters on two ten frames" is 2,
                # "Fill ten frames" with 30 counters is 3); the M9 reading gives 1 when no number sits before "ten frame"
                fill = max([found[k]['need'] for k in ('counters', 'cubes', 'objects') if k in found] or [0])
                found['ten_frames']['need'] = max(found['ten_frames']['need'] or 1, -(-fill // 10))
            if found:
                ids = sorted(found, key=lambda k: order[k])
                probs[where] = ', '.join(phrase(k, found[k]['need']) for k in ids)
    return {'slug': slug, 'problems': probs}


def problem_steps(path):
    """(key, steps text) for each problem with Concrete steps, keyed the same way as the guide (gqh heading, else
    '<section> (slide N)'). The steps text is what the hand check read, so its hash finds the checked line even after
    slides move."""
    s = open(path, encoding='utf-8').read()
    m = re.search(r'window\.LESSON = (\{.*?\});?\s*</script>', s, re.S)
    if not m:
        return []
    L = json.loads(m.group(1))
    secs = re.findall(r'<section data-sec="([^"]*)"', s)
    out, seen = [], set()
    for i, g in enumerate(L.get('guideSlides') or []):
        if not g:
            continue
        heads = re.findall(r'class="gqh">(.*?)<', g)
        for j, b in enumerate(re.findall(r'<h5>Concrete \(hands-on\)</h5><ol>(.*?)</ol>', g, re.S)):
            w = heads[j] if heads and j < len(heads) else '%s (slide %d)' % (secs[i] if i < len(secs) else 'lesson', i + 1)
            if w in seen:
                continue
            seen.add(w)
            steps = [M.clean(x).strip() for x in re.findall(r'<li>(.*?)</li>', b, re.S)]
            out.append((w, ' / '.join(steps)))
    return out


LINES = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'materials_lines.json')


def main():
    """Hand-checked lines (11 Dec: every problem's steps read one by one) live in materials_lines.json, keyed by lesson
    and a hash of the problem's Concrete steps, so a line follows its problem when slides move. A problem whose steps
    are new or changed gets the rule-based guess, listed under "guessed" so it can be checked by hand. Problems checked
    as needing nothing are listed under "none". Writes lessons/materials/problems/<grade>.json (published)."""
    import hashlib
    os.makedirs(OUT, exist_ok=True)
    hand = json.load(open(LINES, encoding='utf-8'))['lessons']
    n = added = 0
    files = {}
    for path in sorted(glob.glob(os.path.join(M.ROOT, 'lessons', '*', 'index.html'))):
        slug = os.path.basename(os.path.dirname(path))
        items = problem_steps(path)
        if not items:
            continue
        r = lesson(path) or {'problems': {}}
        h = hand.get(slug, {})
        e = {'problems': {}, 'none': [], 'guessed': []}
        for k, st in items:
            key = hashlib.sha1(st.encode('utf-8')).hexdigest()[:12]
            if key in h:
                if h[key]:
                    e['problems'][k] = h[key]
                else:
                    e['none'].append(k)
            elif r['problems'].get(k):
                e['problems'][k] = r['problems'][k]
                e['guessed'].append(k)
                added += 1
        gr = slug.split('-')[0]
        files.setdefault(gr, {'grade': gr, 'about': 'Materials line per problem for the teacher Guide. Built by '
                              'lessons/_kit/materials_problems.py from materials_lines.json (hand-checked); "guessed" = '
                              'rule guess, not checked yet.', 'lessons': {}})['lessons'][slug] = e
        n += 1
    for gr, d in files.items():
        with open(os.path.join(OUT, gr + '.json'), 'w', encoding='utf-8') as f:
            json.dump(d, f, ensure_ascii=False, separators=(',', ':'))
            f.write('\n')
    print('checked', n, 'lessons;', added, 'problems got a guessed line (see "guessed" in each file)')


if __name__ == '__main__':
    main()
