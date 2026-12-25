"""Put right what the built homework and warm-up papers say wrongly (answer check, 22 Dec).

    python3 lessons/_kit/fix_paper_answers.py            write the fixes
    python3 lessons/_kit/fix_paper_answers.py --check    list what is left; exit 1 when anything is

The faults were made by the builder (lessons/_kit/warmup), which is fixed too, so a new paper does not have them. The built
papers are not made again from scratch (that would change every question), so this changes only these things in them:

  boxes      an answer box that repeats what is printed beside it ("[5 cm] cm", "[50/100] over 100"), holds a comma or a
             piece of a word, or holds only the first number of a list (checkcard.settle, one_box, several)
  pictures   a bar or number line torn by the fraction answer box (slots.fix_slot), labels that run into each other or
             are cut off, an answer box in the wrong column of a place value chart
  words      "shares 27 stickers equally with 3 friends" (4 people?): between 3 friends
  one page   a bar chart drawn lower where the paper ran one line on to a second page (ONE_PAGE)
  steps      "change the tens digit" when 2 digits change; "to the arrow" on a pitcher, which has no arrow; fractions made
             simpler than the ones on the page; the faces and edges you can see on a triangular prism; and the like
After it: python3 lessons/_kit/publish.py --write (the papers are in the lesson bundles).
"""
import glob
import json
import os
import re
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from warmup import checkcard as K      # noqa: E402
from warmup import slots as SLOTS      # noqa: E402
from warmup import steps as STEPS      # noqa: E402
from warmup.bank.stats_draw import bar_chart   # noqa: E402

NUM = K.NUM
FONT = 'font-family="Andika, sans-serif"'
BOX = re.compile(r'<span class="box[^"]*"[^>]*></span>')
num = lambda s: int(s.replace(',', ''))


# ---------------------------------------------------------------- answer boxes of a lesson's own Check
def boxes(it):
    full, work = it.get('answer_full'), it.get('work')
    if not full or not work: return
    ba = it.get('box_answers')
    if it.get('choices'):
        a = K.several(full, it['choices'])
        if a: it['answer'] = it['paper_answer'] = a
        return
    if not ba: return
    if len(ba) == 1:
        if not K._answer_token(full): return
        ans, new = K.one_box(it['prompt'], work, full)
    else: ans, new = it['answer'], K.settle(work, full, ba)
    if new == ba and ans == it['answer']: return
    it['box_answers'] = new
    it['answer'] = it['paper_answer'] = ans
    k = iter(new)

    def draw(m):
        x = next(k, '')
        return f'<span class="box" data-n="{len(re.sub("[,.]", "", x)) if re.fullmatch(NUM, x or "-") else 0}"></span>'
    it['work'] = BOX.sub(draw, work)
    it['kind'] = 'number' if len(new) == 1 and re.fullmatch(NUM, ans) else 'text'
    if it['kind'] == 'number': it['boxes'] = len(re.sub('[,.]', '', ans))
    else: it.pop('boxes', None)
    if all(re.match(r'Box \d+\.$|The answer\.$', s['text']) for s in it['steps_detail']):
        it['steps_detail'] = [STEPS.S(f'Box {i + 1}.', x) for i, x in enumerate(new)] + [STEPS.S('The answer.', full)]


# ---------------------------------------------------------------- pictures
def _texts(v): return re.findall(r'<text\b[^>]*>[^<]*</text>', v)


def _at(t, k): return float(re.search(rf'(?<![\w-]){k}="(-?[\d.]+)"', t).group(1))


def _word(t): return re.search(r'>([^<]*)<', t).group(1)


def _room(v, left, right):
    """more room at the left and right of a picture"""
    m = re.search(r'viewBox="(-?[\d.]+) (-?[\d.]+) ([\d.]+) ([\d.]+)" width="([\d.]+)"', v)
    x, y, w, h, W = (float(a) for a in m.groups())
    f = lambda a: f'{a:.1f}'.rstrip('0').rstrip('.')
    return v.replace(m.group(0), f'viewBox="{f(x - left)} {f(y)} {f(w + left + right)} {f(h)}" width="{f(W * (w + left + right) / w)}"', 1)


def picture(it):
    v = it.get('svg')
    if not v: return
    if 'data-qf=' in v:
        new = SLOTS.fix_slot(v)
        if new.count('translate(') != v.count('translate(') or _spread(new) != _spread(v): v = new
    # a scale: "300 g400 g" -> the numbers alone, the unit once at the end
    sl = [t for t in _texts(v) if 'class="sl"' in t]
    wide = [len(_word(t)) * _at(t, 'font-size') * .56 for t in sl]
    if len(sl) > 2 and ' ' in _word(sl[0]) and any(_at(sl[i + 1], 'x') - _at(sl[i], 'x') < (wide[i] + wide[i + 1]) / 2 + 6 for i in range(len(sl) - 1)):
        for t in sl:
            n, u = _word(t).split(' ')
            new = t.replace(f'>{n} {u}<', f'>{n}<')
            if t is sl[-1]: new += re.sub(r' x="[\d.]+"', f' x="{_at(t, "x") + len(n) * 28 * .3 + 4 + 8 * len(u):.1f}"', new.replace(f'>{n}<', f'>{u}<'), count=1)
            v = v.replace(t, new)
    # a place value chart: the answer 50 does not go in its tens column: a "?" there, the answer in its own box
    if 'data-pv=' in v and it.get('inline_answer') and re.match(r'(10 ×|1/10 of)', it['prompt']):
        r = SLOTS.slots(v)[0]
        x, y, w, h = (_at(r, k) for k in ('x', 'y', 'width', 'height'))
        v = v.replace(r, f'<text x="{x + w / 2:.1f}" y="{y + h / 2 + 14:.1f}" {FONT} font-size="40" font-weight="700" fill="{SLOTS.BLUE}" text-anchor="middle">?</text>')
        it.pop('inline_answer')
    # a bar: a label wider than its part gets smaller
    for m in re.finditer(r'width="([\d.]+)" height="(\d+)"[^>]*/>(<text data-part="([^"]+)"[^>]*>[^<]*</text>)', v):
        w, h, t, lab = float(m.group(1)), float(m.group(2)), m.group(3), m.group(4)
        fs = _at(t, 'font-size'); pf = round((w - 3) / (len(lab) * .57), 1)
        if pf < fs: v = v.replace(t, re.sub(r' y="([\d.]+)"', lambda q: f' y="{float(q.group(1)) - (fs - pf) * .36:.1f}"', t, count=1).replace(f'font-size="{fs:g}"', f'font-size="{pf:g}"'))
    # "Find the length of side a": the label on the other side of the notch prints over the a
    if it['prompt'] == 'Find the length of side a.':
        ts = _texts(v); a = next(t for t in ts if _word(t) == 'a')
        for t in ts:
            if t is not a and abs(_at(t, 'x') - _at(a, 'x')) < 40 and abs(_at(t, 'y') - _at(a, 'y')) < 24: v = v.replace(t, '')
    # words cut at the edge of the picture
    vb = re.search(r'viewBox="(-?[\d.]+) (-?[\d.]+) ([\d.]+)', v)
    if 'data-layer=' in v and vb.group(1) == '0' and _at(_texts(v)[0], 'x') < 39: v = _room(v, 10, 10)
    if 'data-base=' in v and '>Omar<' in v and vb.group(1) == '0': v = _room(v, 8, 0)
    if v.startswith('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -22'):
        over = max(len(_word(t)) * 6.8 for t in _texts(v)) - 34
        if over > 1: v = _room(v, over, over)
    # growing pattern: "Step 1" wider than the shape over it
    st = re.findall(r'<g data-step="\d+">.*?</g><text\b[^>]*>Step \d</text>', v, re.S)
    if st and '<g transform' not in v:
        xs = [_at(re.search(r'<text[^>]*>', s).group(0), 'x') for s in st]
        gap = xs[1] - xs[0]
        if gap < 80:
            d = 86 - gap
            for i, s in enumerate(st): v = v.replace(s, f'<g transform="translate({d * i:g},0)">{s}</g>')
            v = _room(v, 36, 36 + d * (len(st) - 1))
    it['svg'] = v


def _spread(v): return re.findall(r'translate\([^)]*\)|viewBox="[^"]*"', v)


# ---------------------------------------------------------------- steps
SOLID = {'faces': (3, 2, 5), 'edges': (8, 6, 9), 'vertices': (6, 5, 6)}         # triangular prism: said, seen, all


def steps(it):
    st = it.get('steps_detail') or []
    svg = it.get('svg') or ''
    for i, s in enumerate(st):
        t, c = s['text'], str(s['change'])
        nxt = st[i + 1] if i + 1 < len(st) else {'text': '', 'change': ''}
        m = re.fullmatch(r'([\d,]+) (more|less): change the [a-z ]+ digit\.', t)
        if m:
            q = re.search(rf'({NUM}) → ({NUM})', nxt['text'] + ' ' + str(nxt['change']))
            if q: s['text'] = STEPS.more_less(num(m.group(1)), num(q.group(1)), num(q.group(2)), m.group(2) == 'more')
        m = re.fullmatch(r'(Add|Take away) 1 there(| and exchange)\.', t)
        p = re.search(rf'Find ({NUM}) (more|less) than ({NUM})', it['prompt'])
        if m and p:
            d, n = num(p.group(1)), num(p.group(3)); v = n + d if p.group(2) == 'more' else n - d
            s['text'] = f'{m.group(1)} 1 there' + (' and exchange.' if n // (d * 10) != v // (d * 10) else '.')
        m = re.fullmatch(r'Count (\d+) intervals? to (the arrow|the top of the water)\.', t)
        if m:
            jug = re.search(r'data-(?:jug|water|level)|fill="#(?:7ec8f0|8fd0f5|90caf9|9fd3f5|bfe3f8)', svg) or re.search(r'\b(mL|L)$', str(st[-1]['change']))
            s['text'] = f'Count {m.group(1)} interval{"" if m.group(1) == "1" else "s"} to {"the top of the water" if jug else "the arrow"}.'
        if t == 'Put commas after the millions and the thousands.' and num(c) < 10 ** 6: s['text'] = 'Put the comma after the thousands.'
        # fractions stay as they are on the page
        if t in ('Put them in order.', 'Compare.') and ' < ' in c and it.get('choices'):
            fr = [m.group(1) for m in (re.search(r'data-fr="(\d+/\d+)"', str(o)) for o in it['choices']) if m]
            if len(fr) == len(it['choices']):
                q = re.match(r'Make the denominators the same: (\d+/\d+) = (\d+/\d+)', st[0]['text'])
                if q: fr = [q.group(2) if x == q.group(1) else x for x in fr]
                if len(fr) == c.count('<') + 1: s['change'] = ' < '.join(sorted(fr, key=Fraction))
        # a triangular prism: what you can see, and what is hidden
        m = re.fullmatch(r'Count the (faces|edges|vertices) you can see\.', t)
        if m and 'data-solid="triangular prism"' in svg:
            old, see, n = SOLID[m.group(1)]
            s['change'] = str(see); nxt['change'] = f'{see} + {n - see} = {n}'
            it['mistakes'] = re.sub(r'^(\d+): counted (?:only the \w+ you can see.*|one twice\.)$',
                                    f'{see}: counted only the {m.group(1)} you can see. Count the hidden ones too (dashed lines).', it['mistakes'])
        if t == 'Angles all equal?' and c == 'no' and st[0]['change'] == 'no': s['change'] = 'no need to check'
        m = re.fullmatch(r'[A-Z][a-z]+ faces (north|south|east|west) now\.', t)
        if m and it['prompt'].startswith('Face '): s['text'] = f'You face {m.group(1)} now.'
    mixed(it)
    if it['prompt'] == 'Circle the name of the shape.': it['prompt'] = 'Circle the best name for the shape.'
    if it['prompt'].startswith('Join ') and it['prompt'].endswith(' in order. Name the shape.'):
        it['prompt'] = it['prompt'].replace('Name the shape.', 'What is the best name for the shape?')
    if st: it['steps'] = STEPS.as_strings(it['steps_detail'])


def mixed(it):
    """4 1/3 + 2: there is one fraction, so nothing is changed to twelfths"""
    st = it.get('steps_detail') or []
    if not st or st[0]['text'] != 'Make the denominators the same.' or it.get('kind') != 'fraction': return
    q = re.fullmatch(r'(\d+/\d+) = (\d+/\d+)', st[0]['change'])
    part = next((s['change'] for s in st if 'the fractions' in s['text']), '')
    m = re.fullmatch(r'(\d+) (\d+)/(\d+)', it['answer'])
    if not q or not m or not (part == q.group(2) or part.startswith(q.group(2) + ' − 0/')): return
    f = q.group(1); add = it['prompt'] == 'Add.'
    ans = f'{m.group(1)} {f}'
    it['answer'] = it['paper_answer'] = ans
    it['frac_boxes'] = [len(m.group(1)), *(len(x) for x in f.split('/'))]
    whole = next(s for s in st if 'the wholes' in s['text'])
    it['steps_detail'] = [whole, STEPS.S('The fraction stays.' if add else 'No fraction to take away. The fraction stays.', f), STEPS.S('The answer.', ans)]
    it['steps'] = STEPS.as_strings(it['steps_detail'])
    it['mistakes'] = f'{f}: dropped the whole number.' if not add else re.sub(r' Forgot to change .*', '', it['mistakes'])
    T = it.get('teacher') or {}
    if 'say' in T: T['say'] = 'The wholes change. The fraction stays.'
    if 'tier2' in T: T['tier2'] = 'Use fraction bars: whole bars for the wholes.'


# paper -> prompt of the card: the same chart, drawn low, with the height it prints at in mm
ONE_PAGE = {'g5-square-and-cube-numbers/warmup-support.json': {
    'How many more chose bike than bus?': (bar_chart(['Bike', 'Bus', 'Car'], [4, 1, 8], 1, 8, H=230), 42)}}


def one_page(f, it):
    pic = ONE_PAGE.get('/'.join(f.replace(os.sep, '/').split('/')[-2:]), {}).get(it.get('prompt'))
    if pic and it.get('answer') == '3': it['svg'], it['pic_mm'] = pic


def words(it):
    """"shares 27 stickers equally with 3 friends" can mean 4 people; the answer shares between the 3 friends."""
    for k in ('prompt', 'read_aloud'):
        if it.get(k): it[k] = re.sub(r'(shares \d+ stickers equally) with (\d+ friends\. How many does each friend get)', r'\1 between \2', it[k])


def fix(it):
    words(it); boxes(it); picture(it); steps(it)


def main(check=False):
    n = left = 0
    for f in sorted(glob.glob(os.path.join(ROOT, 'lessons/papers/*/*.json'))):
        if os.path.basename(f) == 'parts.json': continue
        raw = open(f, encoding='utf-8').read(); d = json.loads(raw)
        if not isinstance(d, dict) or 'sections' not in d or 'homework' not in f and 'warmup' not in f: continue
        for s in d['sections']:
            for it in s['items']:
                a = json.dumps(it, ensure_ascii=False)
                fix(it); one_page(f, it)
                if json.dumps(it, ensure_ascii=False) != a:
                    left += 1
                    if check or '-v' in sys.argv: print(os.path.relpath(f, ROOT), it['id'])
        new = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
        if new != raw:
            n += 1
            if not check: open(f, 'w', encoding='utf-8').write(new)
    print(f'{left} questions in {n} papers ' + ('still to fix' if check else 'fixed'))
    return 1 if check and left else 0


if __name__ == '__main__':
    sys.exit(main('--check' in sys.argv))
