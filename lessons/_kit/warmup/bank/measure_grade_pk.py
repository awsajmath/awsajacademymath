"""Measurement bank, Pre-K 4 lessons (warmups-all, phase 2). Contract: bank/__init__.py.

The 14 PK measure lessons (WRM Reception: size, length, height, capacity, mass, time; CCSS K.MD.A.1-2 readiness). The
base bank (measure.py) asked some of them grade 2 questions: Compare capacity and Compare mass took mL / L and g / kg
scales, My day and night asked days in a week, Order and sequence time and Talk about time read a clock, Compare size
became "the longer straw" and Find a balance had a box to write in. This module asks what each lesson teaches, from
its own You Do and exit questions (lessons/_kit/defs/pk_*.py), as pictures to circle:
  size        circle the big (small) one; the biggest (smallest) of 3
  length      circle the long (short) one; the longer, the longest (lined up at a start line)
  height      circle the tall (short) tower; the taller, the tallest
  capacity    circle the full glass; count the stones in the pitcher; circle the one that holds more (the most)
  mass        circle the heavy one; circle the scale that shows the heavier one (the heavier side goes down)
  balance     the scale is balanced: count the cubes; circle the scale that is balanced
  day, night  circle the night sky; circle what we do at night (in the day)
  sequence    circle what comes first (last): egg to chick, seed to flower, bread to sandwich
  time        circle the timer that has finished (just started); the toast that was in the longest
Four-year-olds do not read: the instructional assistant reads every prompt aloud (read_aloud). Core: 3 choices (2 for
the balance pictures, which are big); Support: 2 choices that are further apart.

solve() reads the answer again from the drawing (measure_grade_pk_pics.py tags every size, length, cube, container,
pan, time of day, step and timer). Long-term review of PK content stays with measure.py (no REVIEW here).
"""
import re

from .. import items as I
from . import measure as base
from . import addsub_grade_pk_pics as PK
from . import cpv_grade_pk_pics as CP
from . import measure_grade_pk_pics as M

SKILLS = {
    'pk_size': 'circle the big (small) one; the biggest (smallest) of 3 (PK)',
    'pk_long': 'circle the long (short) one; the longer, the longest strip from a start line (PK)',
    'pk_tall': 'circle the tall (short) tower; the taller, the tallest (PK)',
    'pk_holds': 'circle the full glass; count the stones in a pitcher; the one that holds more (the most) (PK)',
    'pk_heavy': 'circle the heavy one; the scale that shows which is heavier (PK)',
    'pk_balance': 'a balanced scale: count the cubes; circle the scale that is balanced (PK)',
    'pk_daynight': 'circle the night (day) sky; what we do at night (in the day) (PK)',
    'pk_first': 'circle what comes first (last) (PK)',
    'pk_timer': 'circle the timer that has finished (just started); the toast in the longest (PK)',
}
TITLES = {'Compare size': 'pk_size', 'Explore length': 'pk_long', 'Compare length': 'pk_long',
          'Explore height': 'pk_tall', 'Compare height': 'pk_tall', 'Explore capacity': 'pk_holds',
          'Compare capacity': 'pk_holds', 'Compare mass': 'pk_heavy', 'Find a balance': 'pk_balance',
          'My day and night': 'pk_daynight', 'Order and sequence time': 'pk_first', 'Talk about time': 'pk_timer'}
SIZE_KINDS = ['ball', 'apple', 'star', 'duck', 'fish', 'car', 'cup', 'flower']
STRIP_NOUN = {'pencil': 'pencil', 'crayon': 'crayon', 'ribbon': 'ribbon', 'straw': 'straw', 'marker': 'marker'}
THING_NOUN = {'brick': 'brick', 'melon': 'melon', 'book': 'book', 'feather': 'feather', 'leaf': 'leaf', 'apple': 'apple',
              'ball': 'ball', 'box': 'box'}
CONT_NOUN = {'spoon': 'spoon', 'cup': 'cup', 'bottle': 'bottle', 'bucket': 'bucket', 'bath': 'bathtub'}
ACT_NOUN = {'bed': 'going to bed', 'toothbrush': 'brushing teeth', 'ball': 'playing ball', 'bowl': 'eating breakfast'}


def skill_of(title, grade):
    if title in TITLES: return TITLES[title]
    return base.skill_of(title, grade)


def make(skill, grade, level, rng, title=''):
    if skill in FN: return FN[skill](grade, level, rng, title)
    return base.make(skill, grade, level, rng, title)


def S(text, change=''):
    return {'text': text, 'change': str(change)}


def mk(skill, grade, level, prompt, answer, pic, read, calc, mistakes, say, stuck, ell, tier2, steps, min_h):
    it = I.item(skill, grade, level, prompt, answer, pic, bool(pic), read, mistakes, say, stuck, calc)
    it['teacher'].update(ell=ell, tier2=tier2)
    it['steps'] = steps
    it['min_h_mm'] = min_h
    return it


def pics(rng, right, wrongs, stack=False):
    opts = [right] + list(wrongs)
    rng.shuffle(opts)
    a = {'type': 'circle', 'options': opts, 'right': opts.index(right)}
    if stack: a['stack'] = True
    return a


def nums(rng, right, wrongs, k):
    opts = [right] + [w for w in dict.fromkeys(wrongs) if w != right and w >= 0][:k - 1]
    rng.shuffle(opts)
    return {'type': 'circle', 'options': [PK.num(o) for o in opts], 'right': opts.index(right)}


def spread(rng, k, lo, hi, gap):
    """k different whole numbers lo to hi, each at least gap apart."""
    while True:
        v = sorted(rng.sample(range(lo, hi + 1), k))
        if all(b - a >= gap for a, b in zip(v, v[1:])): return v


# ---------------------------------------------------------------- size
def size(grade, level, rng, title):
    sup = level == 'Support'
    kind = rng.choice(SIZE_KINDS)
    ss = [40, 100] if sup else [36, 66, 100]
    want = rng.choice(['big', 'small'])
    word = want if sup else {'big': 'biggest', 'small': 'smallest'}[want]
    col = rng.choice(['red', 'blue', 'green', 'yellow', 'purple', 'orange']) if kind in ('ball', 'car', 'cup', 'flower') else None
    opts = {s: M.sized(kind, s, 130, col) for s in ss}
    right = max(ss) if want == 'big' else min(ss)
    n = CP.NOUN[kind][0]
    return mk('pk_size', grade, level, f'Circle the {word} {n}.', pics(rng, opts[right], [opts[s] for s in ss if s != right]), '',
              f'Look at the {CP.NOUN[kind][1]}. Which one is the {word}? Circle it.', dict(v='size', want=want),
              mistakes=f'The {"small" if want == "big" else "big"} one: listen for the word {word}.', say=f'{word.capitalize()} means {"the most room" if want == "big" else "the least room"}. Look at each one.',
              stuck=f'Put a big and a small real {n} side by side. Say "big" and "small". Reteach: {title} (PK).',
              ell=f'Show big and small with your hands. Say "{word}".', tier2='Cover the other pictures. Compare 2 at a time.',
              steps=[S(f'Look at each {n}.', ''), S(f'Find the {word} one.', word), S('Circle it.', '')], min_h=22)


# ---------------------------------------------------------------- length
def long_(grade, level, rng, title):
    sup = level == 'Support'
    explore = title.startswith('Explore')
    kinds = rng.sample(M.STRIP_KINDS, 2 if sup else 3)
    if explore:
        want = rng.choice(['long', 'short'])
        if sup: ns = [rng.randint(8, 10), rng.randint(2, 3)]
        elif want == 'long': ns = [rng.randint(8, 10)] + rng.sample([2, 3, 4], 2)
        else: ns = [rng.randint(2, 3)] + rng.sample([7, 8, 9, 10], 2)
        word, words = want, want
    else:
        want = rng.choice(['long', 'short'])
        ns = spread(rng, 2, 2, 10, 3) if sup else spread(rng, 3, 2, 10, 2)
        rng.shuffle(ns)
        word = ('longer' if want == 'long' else 'shorter') if sup else ('longest' if want == 'long' else 'shortest')
        words = word
    right_n = max(ns) if want == 'long' else min(ns)
    S_ = {n: M.strip(k, n) for n, k in zip(ns, kinds)}
    rk = kinds[ns.index(right_n)]
    return mk('pk_long', grade, level, f'Circle the {words} one.', pics(rng, S_[right_n], [S_[n] for n in ns if n != right_n], stack=True), '',
              f'They all start at the line. Which one is the {word}? Circle it.', dict(v='len', want=want),
              mistakes=f'The {"short" if want == "long" else "long"} one: look at where each one ends.',
              say='They start at the same line. Look at the ends.', stuck=f'Line up real pencils and ribbons at one end. Compare the other ends. Reteach: {title} (PK).',
              ell=f'Show long and short with your hands. Say "{word}".', tier2='Run a finger along each one from the line.',
              steps=[S('They all start at the line.', ''), S('Look at the other ends.', ''), S(f'The {STRIP_NOUN[rk]} is the {word}. Circle it.', right_n)],
              min_h=24 if sup else 32)


# ---------------------------------------------------------------- height
def tall(grade, level, rng, title):
    sup = level == 'Support'
    explore = title.startswith('Explore')
    want = rng.choice(['tall', 'short'])
    if explore:
        if sup: ns = [rng.randint(6, 8), rng.randint(1, 2)]
        elif want == 'tall': ns = [rng.randint(6, 8)] + rng.sample([1, 2, 3], 2)
        else: ns = [rng.randint(1, 2)] + rng.sample([5, 6, 7, 8], 2)
        word = want
    else:
        ns = spread(rng, 2, 1, 8, 3) if sup else spread(rng, 3, 1, 8, 2)
        word = ('taller' if want == 'tall' else 'shorter') if sup else ('tallest' if want == 'tall' else 'shortest')
    cols = rng.sample(M.TOWER_COLS, len(ns))
    T = {n: M.tower(n, c) for n, c in zip(ns, cols)}
    right_n = max(ns) if want == 'tall' else min(ns)
    return mk('pk_tall', grade, level, f'Circle the {word} tower.', pics(rng, T[right_n], [T[n] for n in ns if n != right_n]), '',
              f'The towers stand on the floor. Which tower is the {word}? Circle it.', dict(v='tall', want=want),
              mistakes=f'The {"short" if want == "tall" else "tall"} tower: look at the tops.',
              say='They all stand on the floor. Look at the tops.', stuck=f'Build 2 real towers on the table. Compare the tops. Reteach: {title} (PK).',
              ell=f'Stand tall, then crouch down. Say "{word}".', tier2='Put a ruler flat across the top of each tower.',
              steps=[S('The towers stand on the floor.', ''), S('Look at the tops.', ''), S(f'Circle the {word} tower.', right_n)], min_h=30)


# ---------------------------------------------------------------- capacity
def holds(grade, level, rng, title):
    sup = level == 'Support'
    if title == 'Explore capacity':
        if not sup and rng.random() < .5:
            n = rng.randint(3, 6)
            pic = M.jug(n)
            return mk('pk_holds', grade, level, 'Count the stones in the pitcher. Circle the number.', nums(rng, n, [n + 1, n - 1, n + 2], 3), pic,
                      'Look at the pitcher. Count the stones in it. How many? Circle the number.', dict(v='stones'),
                      mistakes=f'{n - 1} or {n + 1}: a counting slip.', say='Touch each stone and count.',
                      stuck=f'Fill a real pitcher with stones. Count them as you take them out. Reteach: {title} (PK).',
                      ell=f'Say "{n} stones". Show {n} fingers.', tier2='Mark each stone with a dot as you count.',
                      steps=[S('Touch each stone.', ', '.join(str(i) for i in range(1, n + 1))), S(f'There are {n}.', n), S(f'Circle {n}.', n)], min_h=26)
        want = rng.choice(['full', 'empty'])
        lv = [1, 0] if sup else [1, 0.5, 0]
        G = {x: M.glass(x) for x in lv}
        right = 1 if want == 'full' else 0
        return mk('pk_holds', grade, level, f'Circle the {want} glass.', pics(rng, G[right], [G[x] for x in lv if x != right]), '',
                  f'Look at the glasses. Which glass is {want}? Circle it.', dict(v='glass', want=want),
                  mistakes='A glass with some water: full is to the top, empty has none.', say='Full: water to the top. Empty: no water.',
                  stuck=f'Fill a real cup to the top, then pour it out. Say "full", "empty". Reteach: {title} (PK).',
                  ell=f'Say "{want}". Show a full cup and an empty cup.', tier2='Point to the top of each glass.',
                  steps=[S('Look at the water in each glass.', ''), S(f'{want.capitalize()}: {"water to the top" if want == "full" else "no water"}.', ''), S('Circle it.', '')],
                  min_h=22)
    ks = list(M.HOLDS)
    if sup:
        while True:
            pick = rng.sample(ks, 2)
            if abs(M.HOLDS[pick[0]] - M.HOLDS[pick[1]]) >= 2: break
        word = 'more'
    else:
        pick = rng.sample(ks, 3)
        word = 'the most'
    right = max(pick, key=M.HOLDS.get)
    C = {k: M.container(k) for k in pick}
    return mk('pk_holds', grade, level, f'Circle the one that holds {word}.', pics(rng, C[right], [C[k] for k in pick if k != right]), '',
              f'Look at the {", the ".join(CONT_NOUN[k] for k in pick[:-1])} and the {CONT_NOUN[pick[-1]]}. Which one holds {word} water? Circle it.',
              dict(v='holds'), mistakes='A small container: it holds less.', say='A bigger container holds more.',
              stuck=f'Fill a cup and pour it into a bucket. Which holds more? Reteach: {title} (PK).',
              ell=f'Say "holds {word}". Show with your arms.', tier2='Name each one first.',
              steps=[S('Name each one.', ''), S(f'Which one holds {word}?', CONT_NOUN[right]), S('Circle it.', '')], min_h=22)


# ---------------------------------------------------------------- mass
def heavy(grade, level, rng, title):
    sup = level == 'Support'
    if sup:
        h, l = rng.choice(M.HEAVY), rng.choice(M.LIGHT)
        want = rng.choice(['heavy', 'light'])
        r, w = (h, l) if want == 'heavy' else (l, h)
        return mk('pk_heavy', grade, level, f'Circle the {want} one.', pics(rng, M.thing(r), [M.thing(w)]), '',
                  f'A {THING_NOUN[h]} and a {THING_NOUN[l]}. Which one is {want}? Circle it.', dict(v='heavy', want=want),
                  mistakes=f'The {THING_NOUN[w]}: think of holding it in your hand.', say='Heavy is hard to lift. Light is easy to lift.',
                  stuck=f'Hold a real book and a feather, one in each hand. Reteach: {title} (PK).',
                  ell=f'Say "{want}". Act it out: lift something heavy, then something light.', tier2='Pretend to lift each one.',
                  steps=[S('Pretend to hold each one.', ''), S(f'The {THING_NOUN[r]} is {want}.', ''), S('Circle it.', '')], min_h=22)
    x, y = rng.sample(['apple', 'ball', 'book', 'box'], 2)
    want = rng.choice(['heavier', 'lighter'])
    good = 'L' if want == 'heavier' else 'R'
    bad = 'R' if good == 'L' else 'L'
    opts = [M.balance(x, y, good), M.balance(x, y, bad)]
    return mk('pk_heavy', grade, level, f'Circle the scale that shows the {THING_NOUN[x]} is {want}.', pics(rng, opts[0], opts[1:], stack=True), '',
              f'Look at the 2 scales. The heavier side goes down. Which scale shows the {THING_NOUN[x]} is {want}? Circle it.',
              dict(v='scale', thing=x, want=want),
              mistakes=f'The other scale: there the {THING_NOUN[y]} is {want}.', say='The heavier side goes down. The lighter side goes up.',
              stuck=f'Use a real balance with 2 objects. Watch which side goes down. Reteach: {title} (PK).',
              ell='Say "heavier: down", "lighter: up". Show it with your arms.', tier2=f'Find the {THING_NOUN[x]} on each scale first.',
              steps=[S(f'Find the {THING_NOUN[x]} on each scale.', ''), S(f'{want.capitalize()}: its side goes {"down" if want == "heavier" else "up"}.', ''), S('Circle that scale.', '')],
              min_h=44)


def bal(grade, level, rng, title):
    sup = level == 'Support'
    x = rng.choice(['apple', 'ball', 'book', 'box'])
    if sup or rng.random() < .6:
        n = rng.randint(2, 4) if sup else rng.randint(3, 6)
        pic = M.balance(x, 'cubes', 'level', nr=n)
        return mk('pk_balance', grade, level, 'The scale is balanced. Count the cubes.', nums(rng, n, [n + 2, n - 2] if sup else [n + 1, n - 1, n + 2], 2 if sup else 3), pic,
                  f'The scale is balanced: the {THING_NOUN[x]} and the cubes. How many cubes? Circle the number.', dict(v='cubes'),
                  mistakes=f'{n - 1} or {n + 1}: a counting slip.', say='Count each cube once.',
                  stuck=f'Balance a real {THING_NOUN[x]} with cubes. Count the cubes. Reteach: {title} (PK).',
                  ell=f'Say: "The {THING_NOUN[x]} is {n} cubes."', tier2='Touch each cube as you count.',
                  steps=[S('The scale is balanced.', ''), S('Count the cubes.', ', '.join(str(i) for i in range(1, n + 1))), S(f'Circle {n}.', n)], min_h=26)
    n = rng.randint(3, 5)
    opts = [M.balance(x, 'cubes', 'level', nr=n), M.balance(x, 'cubes', rng.choice(['L', 'R']), nr=n + rng.choice([-2, 2]))]
    return mk('pk_balance', grade, level, 'Circle the scale that is balanced.', pics(rng, opts[0], opts[1:], stack=True), '',
              'Look at the 2 scales. Balanced means the 2 sides are level. Circle the scale that is balanced.', dict(v='level'),
              mistakes='The scale that tips: one side is down.', say='Balanced: the 2 sides are level, not up and down.',
              stuck=f'Use a real balance. Add cubes until it is level. Reteach: {title} (PK).',
              ell='Hold your arms out level: "balanced".', tier2='Put a ruler along the bar of each scale.',
              steps=[S('Look at the bar of each scale.', ''), S('Balanced: the bar is level.', ''), S('Circle that scale.', '')], min_h=44)


# ---------------------------------------------------------------- day and night
def daynight(grade, level, rng, title):
    sup = level == 'Support'
    when = rng.choice(['day', 'night'])
    if sup:
        A = {w: M.sky(w) for w in ('day', 'night')}
        return mk('pk_daynight', grade, level, f'Circle the {when} sky.', pics(rng, A[when], [A['night' if when == 'day' else 'day']]), '',
                  f'Look at the 2 skies. Which one is the {when} sky? Circle it.', dict(v='sky', want=when),
                  mistakes='The other sky: the sun is out in the day; the moon at night.', say='Day: the sun. Night: the moon and stars.',
                  stuck=f'Show day and night pictures. Talk about what we see. Reteach: {title} (PK).',
                  ell=f'Say "{when}". Point to the {"sun" if when == "day" else "moon"}.', tier2='Name what you see in each sky.',
                  steps=[S('Look at each sky.', ''), S(f'{when.capitalize()}: the {"sun" if when == "day" else "moon"}.', ''), S('Circle it.', '')], min_h=22)
    day, night = ['ball', 'bowl'], ['bed', 'toothbrush']
    right = rng.choice(day if when == 'day' else night)
    wrong = night if when == 'day' else day
    phrase = 'in the day' if when == 'day' else 'at night'
    return mk('pk_daynight', grade, level, f'Circle what we do {phrase}.', pics(rng, M.act(right), [M.act(k) for k in wrong]), '',
              f'Look at the pictures: {", ".join(ACT_NOUN[k] for k in [right] + wrong)}. What do we do {phrase}? Circle it.', dict(v='act', want=when),
              mistakes='Something we do at the other time of day.', say='Think of your day: morning, then night.',
              stuck=f'Sort real day and night picture cards. Reteach: {title} (PK).', ell=f'Say "{phrase}". Act out going to bed and waking up.',
              tier2='Name each picture first.', steps=[S('Name each picture.', ''), S(f'We do it {phrase}: {ACT_NOUN[right]}.', ''), S('Circle it.', '')],
              min_h=22)


# ---------------------------------------------------------------- first, then, finally
def first(grade, level, rng, title):
    sup = level == 'Support'
    name = rng.choice(list(M.SEQ))
    want = rng.choice(['first', 'last'])
    steps_ = [0, 2] if sup else [0, 1, 2]
    O = {k: M.seq(name, k) for k in steps_}
    r = 0 if want == 'first' else 2
    w3 = M.SEQ_WORDS[name]
    return mk('pk_first', grade, level, f'Circle what comes {want}.', pics(rng, O[r], [O[k] for k in steps_ if k != r]), '',
              f'Look at the pictures. What comes {want}? Circle it.', dict(v='step', want=want),
              mistakes='A picture from the middle or the other end: say "first, then, finally".',
              say=f'First {w3[0]}, then {w3[1]}, finally {w3[2]}.', stuck=f'Act it out with picture cards: first, then, finally. Reteach: {title} (PK).',
              ell=f'Say "{want}". Show 1 finger for first.', tier2='Put the picture cards in order, then point.',
              steps=[S('Tell the story: first, then, finally.', ''), S(f'{want.capitalize()}: {w3[r]}.', ''), S('Circle it.', '')], min_h=22)


# ---------------------------------------------------------------- time
def timer_q(grade, level, rng, title):
    sup = level == 'Support'
    if rng.random() < .6:
        want = rng.choice(['finished', 'started'])
        st = ['top', 'bottom'] if sup else ['top', 'mid', 'bottom']
        O = {s: M.timer(s) for s in st}
        r = 'bottom' if want == 'finished' else 'top'
        p = 'has finished' if want == 'finished' else 'is just starting'
        return mk('pk_timer', grade, level, f'Circle the timer that {p}.', pics(rng, O[r], [O[s] for s in st if s != r]), '',
                  f'Look at the sand timers. Which timer {p}? Circle it.', dict(v='sand', want=want),
                  mistakes='A timer with sand at the top and the bottom: it is still going.',
                  say='The sand falls down. All at the bottom: finished. All at the top: just starting.',
                  stuck=f'Turn a real sand timer over. Watch the sand fall. Reteach: {title} (PK).',
                  ell=f'Say "{want}". Point to the sand.', tier2='Look where the sand is: the top or the bottom.',
                  steps=[S('Look where the sand is.', ''), S(f'{"All at the bottom" if want == "finished" else "All at the top"}.', ''), S('Circle it.', '')],
                  min_h=22)
    want = rng.choice(['long', 'short'])
    ks = [1, 3] if sup else [1, 2, 3]
    O = {k: M.toast(k) for k in ks}
    r = 3 if want == 'long' else 1
    p = 'was in the longest' if want == 'long' else 'was in for a short time'
    return mk('pk_timer', grade, level, f'Circle the toast that {p}.', pics(rng, O[r], [O[k] for k in ks if k != r]), '',
              f'Look at the toast. The longer it is in, the darker it gets. Which toast {p}? Circle it.', dict(v='toast', want=want),
              mistakes='Dark toast was in a long time; light toast a short time.', say='The longer in the toaster, the darker the toast.',
              stuck=f'Talk about toast: light, then darker, then darkest. Reteach: {title} (PK).',
              ell='Say "a long time" and "a short time". Show with your hands.', tier2='Compare the colors: light or dark.',
              steps=[S('Look at the color of each toast.', ''), S(f'{"The darkest" if want == "long" else "The lightest"} one.', ''), S('Circle it.', '')], min_h=22)


FN = {'pk_size': size, 'pk_long': long_, 'pk_tall': tall, 'pk_holds': holds, 'pk_heavy': heavy, 'pk_balance': bal,
      'pk_daynight': daynight, 'pk_first': first, 'pk_timer': timer_q}


# ---------------------------------------------------------------- solve: read the drawing again
def _unique(flags):
    hits = [i for i, f in enumerate(flags) if f]
    return hits[0] if len(hits) == 1 else -1


def _attr(s, name):
    m = re.search(rf'data-{name}="([^"]*)"', s)
    return m.group(1) if m else None


def _pick(vals, most):
    best = max(vals) if most else min(vals)
    return _unique([v == best for v in vals])


def solve(it):
    if it['skill'] not in FN: return base.solve(it)
    c, pic, opts = it['calc'], it.get('picture') or '', it['answer']['options']
    v, want = c['v'], c.get('want')
    num = lambda x: _unique([CP.num_of(o) == str(x) for o in opts])
    if v == 'size': return _pick([float(_attr(o, 'size')) for o in opts], want == 'big')
    if v == 'len': return _pick([int(_attr(o, 'len')) for o in opts], want == 'long')
    if v == 'tall': return _pick([o.count('data-cube="1"') for o in opts], want == 'tall')
    if v == 'holds': return _pick([M.HOLDS[_attr(o, 'container')] for o in opts], True)
    if v == 'glass': return _unique([float(_attr(o, 'level')) == (1 if want == 'full' else 0) for o in opts])
    if v in ('stones', 'cubes'): return num(pic.count('data-stone="1"') + pic.count('data-cube="1"'))
    if v == 'heavy': return _unique([(_attr(o, 'thing') in M.HEAVY) == (want == 'heavy') for o in opts])
    if v == 'scale':
        def shows(o):
            low = re.search(rf'data-pan="[LR]" data-thing="{c["thing"]}" data-low="(\d)"', o).group(1) == '1'
            other_low = re.search(rf'data-pan="[LR]" data-thing="(?!{c["thing"]}")[a-z]+" data-low="(\d)"', o).group(1) == '1'
            return low and not other_low if want == 'heavier' else other_low and not low
        return _unique([shows(o) for o in opts])
    if v == 'level': return _unique(['data-low="1"' not in o for o in opts])
    if v in ('sky', 'act'): return _unique([_attr(o, 'when') == want for o in opts])
    if v == 'step': return _pick([int(_attr(o, 'step')) for o in opts], want == 'last')
    if v == 'sand': return _unique([_attr(o, 'sand') == ('bottom' if want == 'finished' else 'top') for o in opts])
    if v == 'toast': return _pick([int(_attr(o, 'toast')) for o in opts], want == 'long')
    raise KeyError(v)
