"""mechanical sweep of every unique K-3 card. writes /tmp/s3/sweep/cards.json (unique cards with id, section,
slide text, flags) and prints counts per kind."""
import json, re, html, collections, sys
sys.path.insert(0, '/home/claude/awsajacademymath/lessons/_kit'); import tools_catalog as T
ROOT = '/home/claude/awsajacademymath/lessons/'
rs = [json.loads(l) for l in open('/tmp/s3/cards_now.jsonl')]
uniq = {}
for r in rs:
    key = (r['slug'], tuple(r['concrete']), tuple(r['visual']), json.dumps(r['concrete_tool']), json.dumps(r['visual_tool']))
    if key in uniq: uniq[key]['slides'].append(r['slide']); continue
    r['slides'] = [r['slide']]; uniq[key] = r
cards = list(uniq.values())
pages = {}
def slide_info(slug, i):
    if slug not in pages:
        t = open(ROOT + slug + '/index.html', encoding='utf-8').read()
        pages[slug] = re.findall(r'<section data-sec="([^"]*)">(.*?)</section>', t, re.S)
    sec, body = pages[slug][i]
    pic = bool(re.search(r'<svg|<img', body))
    b = re.sub(r'<script.*?</script>|<style.*?</style>', '', body, flags=re.S)
    txt = html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', b))).strip()
    return sec, txt, pic
MAT = {  # tool key -> words the step text should name
 'tenframe': r'ten ?frame', 'cubes': r'cube', 'cube': r'cube', 'counters': r'counter|chip|bead|button', 'numbertrack': r'track',
 'numberline': r'line', 'zoomline': r'line', 'doublenumberline': r'line', 'base10': r'rod|base ?10|flat|block|cube|ten',
 'bundles': r'bundle|straw|stick', 'pv1': r'place value|counter', 'pv10': r'place value|counter', 'pv100': r'place value|counter',
 'pvchart': r'place value|chart|column', 'barmodel': r'bar|strip', 'bar': r'bar|strip', 'fractionstrips': r'strip|bar|fraction',
 'fractionbar': r'strip|bar', 'coins': r'coin|bill|money|dirham|cent|dollar|price|QR', 'money': r'coin|bill|money|dirham|cent|dollar',
 'clock': r'clock|hand|time|o.clock', 'ruler': r'ruler|measure|cm|inch|mm|centimeter|meter', 'equalgroups': r'group|plate|circle|bag|share|pile',
 'array': r'array|row|column', 'partmat': r'part|whole|mat', 'partwhole': r'part|whole', 'hundred': r'hundred|100 (square|chart|grid)|chart|grid',
 'shapes2d': r'shape|square|circle|triangle|rectangle|hexagon|side|corner', 'shapes3d': r'cube|cone|sphere|cylinder|pyramid|prism|solid|shape|face',
 'scale': r'scale|weigh|gram|kilogram|pound', 'balance': r'balance|heav|light|weigh', 'jug': r'jug|cup|liter|liters|milliliter|pour|water|capacity',
 'tally': r'tally', 'pictogram': r'pictogram|picture graph|symbol', 'picturegraph': r'picture graph|pictogram', 'barchart': r'bar (chart|graph)|graph',
 'bargraph': r'bar (chart|graph)|graph', 'datatable': r'table|chart', 'dotcards': r'dot|card', 'dots': r'dot', 'fingers': r'finger|hand',
 'rekenrek': r'rekenrek|bead', 'countingstick': r'stick', 'dice': r'dice|die|cube', 'numcards': r'card|number', 'arrowcards': r'arrow card|card',
 'calendar': r'calendar|day|week|month', 'timer': r'timer|second|minute', 'sorter': r'sort|card|order|group', 'compare': r'compare|more|less|tower|longer|taller|bigger',
 'fractioncircles': r'circle|pie|fraction', 'decimalgrid': r'grid|hundredth|tenth', 'geoboard': r'geoboard|band', 'patternblocks': r'pattern block|block|shape',
 'tangram': r'tangram', 'grid': r'grid|square', 'gridmap': r'grid|map|square', 'position': r'left|right|above|below|position|forward|back|turn',
 'turns': r'turn', 'objects': r'.', 'countmat': r'mat|count', 'sharemat': r'share|plate|mat', 'multchart': r'chart|square|grid', 'areatiles': r'tile|square',
 'areamodel': r'area|rectangle|grid', 'paperfold': r'fold|paper', 'lineplot': r'line plot|plot|X', 'unitmeasure': r'measure|cube|clip|unit|hand',
 'volume': r'cube|volume|layer', 'flat': r'flat|hundred', 'rod': r'rod|ten', 'factfamily': r'fact|family|triangle', 'factorpairs': r'array|pair|factor',
 'functionmachine': r'machine|rule|in|out', 'ruletable': r'table|rule', 'matchline': r'match|line', 'mixedfrac': r'fraction|whole|strip',
 'partition': r'part|split|partition', 'convert': r'convert|change|=', 'barbuilder': r'bar', 'column': r'column|line up', 'fractionlines': r'line|fraction',
 'patternmaker': r'pattern', 'angle': r'angle|turn', 'protractor': r'protractor|angle', 'coordgrid': r'grid|coordinate',
}
UK = [('Ring (not Circle)', r'\bRing\b|\bring (the|each|it|them|a|an)\b'), ('em/en dash', r'[—–]'), ('lots of', r'\blots of\b'), ('hop', r'\bhop(s|ped|ping)?\b'),
      ('tick', r'\btick(s|ed)?\b'), ('sweets', r'\bsweets?\b'), ('pupil', r'\bpupils?\b'), ('rubber', r'\brubbers?\b(?! band)'),
      ('UK spelling', r'\b(colou?r(?<!color)|colour\w*|centre|metre|litre|grey|favourite|practise|maths|learnt|cheque|neighbour|odour|behaviour)\b'),
      ('notes for bills', r'\b\w*notes?\b(?<!footnote)(?=.*\b(pound|dollar|dirham|QR|money|coin))'), ('pence/pound', r'\bpence\b|£'),
      ('brackets', r'\(|\['), ('full stop', r'full stop')]
def nums(x):
    out = []
    if isinstance(x, dict):
        for k, v in x.items():
            if k in ('k', 'grade', 'label'): continue
            out += nums(v)
    elif isinstance(x, list):
        for v in x: out += nums(v)
    elif isinstance(x, (int, float)) and not isinstance(x, bool): out.append(x)
    elif isinstance(x, str):
        out += [float(n.replace(',', '')) for n in re.findall(r'\d[\d,]*(?:\.\d+)?', x)]
    return out
def numset(text): return {float(n.replace(',', '')) for n in re.findall(r'\d[\d,]*(?:\.\d+)?', text)}
cnt = collections.Counter(); floor_by_lesson = collections.defaultdict(list)
for i, r in enumerate(cards):
    r['id'] = i
    sec, stext, pic = slide_info(r['slug'], r['slide'])
    r['section'], r['slide_text'], r['slide_has_picture'] = sec, stext[:1500], pic
    fl = []
    C, V = r['concrete'], r['visual']
    ctext, vtext = ' '.join(C), ' '.join(V)
    if not C: fl.append('no concrete')
    if not V: fl.append('no visual')
    if len(C) == 1 and not re.search(r'\b(put|make|build|take|count|move|line up|lay|hold|show|stack|snap|place|use|roll|pour|fill|cut|fold|share|draw|join|press|walk|stand)\b', ctext, re.I): fl.append('concrete has no hands-on action')
    for role, lst in (('concrete', C), ('visual', V)):
        tl = r[role + '_tool'] or []
        text = ' '.join(lst)
        for t in tl:
            k = t.get('k')
            if k in T.PLANNED: fl.append('planned tool ' + k); continue
            if k not in T.EXISTING: fl.append('unknown tool ' + str(k)); continue
            rx = MAT.get(k)
            if rx and not re.search(rx, text, re.I): fl.append('tool does not match text (%s %s)' % (role, k))
            ns = [n for n in nums(t) if n > 2]
            known = numset(ctext + ' ' + vtext + ' ' + r['teacher'] + ' ' + stext)
            miss = [n for n in ns if n not in known]
            if miss: fl.append('tool numbers not in card or slide (%s %s: %s)' % (role, k, ','.join(str(int(n) if n == int(n) else n) for n in miss[:4])))
    alltext = ctext + ' ' + vtext
    for nm, rx in UK:
        if re.search(rx, alltext, re.I if nm not in ('Ring (not Circle)',) else 0): fl.append('wording: ' + nm)
    for m in re.finditer(r'\b(?:Count out|Put|Take|Get|Use|Make|Line up)\s+(\d[\d,]*)\s+(?:loose\s+)?(counters|cubes|beads|buttons|chips|blocks|sticks|straws|pennies|coins|objects|cards)\b', ctext, re.I):
        if int(m.group(1).replace(',', '')) > 30: fl.append('over 30 loose pieces'); break
    if re.search(r'\bfold\w*\b[^.]*\b(5|7|9|10|11|12|fifths|sevenths|ninths|tenths|elevenths|twelfths)\b', ctext, re.I): fl.append('folding into odd parts')
    if re.search(r'floor line|floor number line', alltext, re.I):
        floor_by_lesson[r['slug']].append(i)
        if sec in ('You Do', 'Exit', 'Check'): fl.append('floor walk on ' + sec)
    if re.search(r'Move to the picture', alltext) and not pic: fl.append('move to the picture but slide has no picture')
    if r['grade'] == 'K' and V and re.match(r'Draw', V[0]) and sec not in ('You Do',) and pic: fl.append('K visual draws what the slide shows')
    if re.search(r'\d{1,2},?\d{3}', alltext) and re.search(r'\b(rods?|flats?|cubes?)\b', ctext, re.I) and not re.search(r'place value', ctext, re.I): fl.append('4-digit with loose blocks')
    r['flags'] = fl
for slug, ids in floor_by_lesson.items():
    texts = {}
    for i in ids:
        t = ' '.join(cards[i]['concrete'] + cards[i]['visual'])
        if re.search(r'tape a floor line', t, re.I): texts.setdefault(re.sub(r'\W', '', t)[:60], []).append(i)
    if len(texts) > 1:
        first = min(texts.values(), key=lambda l: min(cards[x]['slide'] for x in l))
        for l in texts.values():
            if l is first: continue
            for i in l: cards[i]['flags'].append('second floor walk in lesson')
for r in cards:
    for f in r['flags']: cnt[re.sub(r' \(.*', '', f) if not f.startswith('planned') else 'planned tool'] += 1
print('unique cards', len(cards), 'flagged', sum(1 for r in cards if r['flags']))
for k, v in cnt.most_common(): print('%6d  %s' % (v, k))
json.dump(cards, open('/tmp/s3/sweep/cards.json', 'w'), ensure_ascii=False)
