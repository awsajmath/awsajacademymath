#!/usr/bin/env python3
"""Materials line for each problem in the teacher Guide (Tim, 11 Dec: "Materials: 10 counters, 1 ten frame").

Builds on M9 (materials_build.py): the same reading of each problem's "Concrete (hands-on)" steps, but kept per
problem, with the amount that problem needs (not the lesson's biggest build), and every problem listed (the M9
`sources` list stops at 8).

Writes lessons/_kit/materials/problems/<slug>.json:
  {"slug": ..., "problems": {"<where>": "10 counters, 1 ten frame", ...}}
<where> is the same key as M9's `sources`: the problem's heading on a slide with several problems ("Warm-up 2",
"Check 5"), else "<section> (slide N)" with N the 1-based slide number ("I Do (slide 7)").
lessons/player/guide3.js reads it and shows "Materials: ..." under the problem's Look for line.

Run after materials_build.py:  python3 -I lessons/_kit/materials_problems.py
"""
import glob, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import materials_build as M  # noqa: E402

OUT = os.path.join(M.OUT, 'problems')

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
    'containers': ('jug or container', 'jugs or containers'),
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


LOOSE = ('counters', 'cubes', 'objects', 'tiles')   # things counted one by one: the problem needs as many as its biggest count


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
    vals = [v for v in vals if v < 1000]
    flats = 'base10_flats' in found
    rods = max([((v // 10) % 10) + (0 if flats else 10 * (v // 100)) for v in vals] or [0])
    units = max([v % 10 for v in vals] or [0])
    said_r = [int(m.group(1)) for m in re.finditer(r'(\d+) (?:ten |tens )?rods?\b', low)]
    said_r += [int(m.group(1)) * int(m.group(2)) for m in re.finditer(r'(\d+) (?:groups?|rows?|piles?) of (\d+) (?:ten |tens )?rods?\b', low)]
    if 'base10_flats' in found:          # flats: the hundreds of the biggest number built
        f = max([v // 100 for v in vals] + [int(m.group(1)) for m in re.finditer(r'(\d+) (?:hundred |hundreds )?flats?\b', low)] + [0])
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
    have = [k for k in LOOSE if k in found]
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
    for m in re.finditer(r'towers? of ((?:\d+)(?:(?:,| and) \d+)+)', low):
        nums.append(sum(int(x) for x in re.findall(r'\d+', m.group(1))))
    for m in re.finditer(r'(?:tower|line|row|stick|train|group|pile) of (\d+)', low):
        nums.append(int(m.group(1)))
    # "Put 5 counters on one plate and 5 on another"
    m = re.search(r'(\d+) (?:\w+ ){0,2}(?:counters|cubes|objects)? ?on (?:one|a|the first) \w+ and (\d+) on (?:another|the other|a second)', low)
    if m:
        nums.append(int(m.group(1)) + int(m.group(2)))
    # counts said aloud: "Count: 9", "Count on: 6 to 10", "1, 2, 3, 4, 5", "= 48"
    for m in re.finditer(r'(?:count[^.:]*:|=|\bto)\s*(\d+)(?!\d|[.,/]\d)', low):
        nums.append(int(m.group(1)))
    if 'ten_frames' in found and re.search(r'fill|full|make 10|to 10\b', low):
        nums.append(10 * max(1, found['ten_frames']['need'] or 1))
    nums = [n for n in nums if 0 < n <= 100]
    if not nums:
        return
    top = max(nums)
    k = have[0] if len(have) == 1 else max(have, key=lambda x: found[x]['need'] or 0)
    found[k]['need'] = max(found[k]['need'] or 0, top)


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
            raw = [re.sub(r'\bbundles? of (\d+ counters)', r'groups of \1', x) for x in raw]
            # "Build 524 with base 10 (blocks)": rods and cubes (and flats past 99)
            raw = [re.sub(r'with base[- ]?10(?: blocks)?', lambda m: 'with hundred flats, ten rods and cubes', x, flags=re.I) for x in raw]
            raw = [re.sub(r'\b(?:thousand|3d|real) cubes?|\b\d+ cubes? and \d+ (?:sphere|cone|cylinder)s?', 'solids',
                          re.sub(r'\bdice (?=pattern|arrangement|dots?)', 'dot ', x))
                   for x in raw]
            M.scan_problem(raw, found, where)
            counts_up(raw, found)
            if 'ten_frames' in found:
                # n counters on ten frames need n/10 frames, rounded up ("Put 12 counters on two ten frames" is 2,
                # "Fill ten frames" with 30 counters is 3); the M9 reading gives 1 when no number sits before "ten frame"
                fill = max([found[k]['need'] for k in ('counters', 'cubes', 'objects') if k in found] or [0])
                found['ten_frames']['need'] = max(found['ten_frames']['need'] or 1, -(-fill // 10))
            if found:
                ids = sorted(found, key=lambda k: order[k])
                probs[where] = ', '.join(phrase(k, found[k]['need']) for k in ids)
    return {'slug': slug, 'problems': probs}


def main():
    os.makedirs(OUT, exist_ok=True)
    n = withp = 0
    for path in sorted(glob.glob(os.path.join(M.ROOT, 'lessons', '*', 'index.html'))):
        r = lesson(path)
        if not r:
            continue
        with open(os.path.join(OUT, r['slug'] + '.json'), 'w') as f:
            json.dump(r, f, indent=1, ensure_ascii=False)
            f.write('\n')
        n += 1
        withp += len(r['problems'])
    print('wrote', n, 'lessons,', withp, 'problems with a materials line, to', OUT)


if __name__ == '__main__':
    main()
