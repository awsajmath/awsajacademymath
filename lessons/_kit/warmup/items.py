"""Question generators for warm-up and homework papers, as structured items (Tim, 4 Dec: the papers will open in the
lesson player, so every question is data: prompt, picture, answer, choices, read-aloud and teacher wording).

Item = dict(
  skill, grade, level ('Core' or 'Support'), prompt, read_aloud,
  picture: an inline SVG string ('' if none), focus: True if the picture is what the question is about (drawn big),
  answer: {'type': 'digits', 'value': '362'}                         one joined box per number (DESIGN_RULES 1)
        | {'type': 'choice', 'options': ['7:30', ...], 'right': 0}   A, B, C list: answers to work out (a time)
        | {'type': 'circle', 'options': [svg or text], 'right': 1}  circle in place: the choices ARE the question
        | {'type': 'sign', 'value': '>', 'left': 532, 'right_n': 523} write <, > or = in the circle
  mistakes: what the wrong answers show (key and teacher page),
  teacher: {'say': ..., 'stuck': ...}, plus reteach / source / part filled in by the scheduler).
CPV skills come from the lesson title (skill_of); other domains (time, shape, half, length, add and subtract,
multiply) are for the long-term "Before" questions. All numbers come from a seeded random, so a paper is stable.
"""
import math
import re
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import svg  # noqa: E402

BLUE, RED = '#1F4E8C', '#C62828'


# ---------------------------------------------------------------- pictures (drawn the same way as the lessons)
def scale(s, f):
    def r(m): return f'{m.group(1)}="{float(m.group(2)) * f:.0f}"'
    head, rest = s.split('>', 1)
    return re.sub(r'\b(width|height)="([0-9.]+)"', r, head) + '>' + rest


def ten_frame_two(a, b, cell=24):
    out = ''
    for i in range(10):
        c, r = i % 5, i // 5
        x, y = 4 + c * cell, 4 + r * cell
        out += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="#222" stroke-width="2"/>'
        if i < a + b:
            col = '#d62828' if i < a else '#f2c300'
            out += f'<circle cx="{x + cell / 2}" cy="{y + cell / 2}" r="{cell * .36}" fill="{col}" stroke="#222"/>'
    return svg._svg(8 + 5 * cell, 8 + 2 * cell, out)


def ten_frame_cross(n, crossed, cell=24):
    b = ''
    for i in range(10):
        c, r = i % 5, i // 5
        x, y = 4 + c * cell, 4 + r * cell
        b += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="#222" stroke-width="2"/>'
        if i < n:
            cx, cy = x + cell / 2, y + cell / 2
            b += f'<circle cx="{cx}" cy="{cy}" r="{cell * .36}" fill="#d62828" stroke="#222"/>'
            if i >= n - crossed:
                d = cell * .32
                b += (f'<line x1="{cx - d}" y1="{cy - d}" x2="{cx + d}" y2="{cy + d}" stroke="#111" stroke-width="2.6"/>'
                      f'<line x1="{cx - d}" y1="{cy + d}" x2="{cx + d}" y2="{cy - d}" stroke="#111" stroke-width="2.6"/>')
    return svg._svg(8 + 5 * cell, 8 + 2 * cell, b)


def frames_row(n, cell=20):
    """n counters in horizontal ten frames side by side (teen numbers)."""
    parts, left = [], n
    while left > 0:
        parts.append(svg.ten_frame(min(10, left), cell)); left -= 10
    if len(parts) == 1: return parts[0]
    # side by side in ONE <svg> (frames moved with <g transform>): the paper player counts every <svg> inside a picture
    # choice as a choice of its own, so nested <svg>s made "the group with more" print 3 times too small
    out, x, H = '', 0.0, 0.0
    for s in parts:
        w = float(re.search(r'width="([\d.]+)"', s).group(1)); h = float(re.search(r'height="([\d.]+)"', s).group(1))
        out += f'<g transform="translate({x:g},0)">' + re.sub(r'^<svg[^>]*>|</svg>$', '', s) + '</g>'
        x += w + 10; H = max(H, h)
    W = x - 10
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:g} {H:g}" width="{W:g}" height="{H:g}">{out}</svg>'


def dot_card(n, r=13):
    """dice-style dots for subitizing (1 to 6), else a row of 5s."""
    P = {1: [(1, 1)], 2: [(0, 0), (2, 2)], 3: [(0, 0), (1, 1), (2, 2)], 4: [(0, 0), (2, 0), (0, 2), (2, 2)],
         5: [(0, 0), (2, 0), (1, 1), (0, 2), (2, 2)], 6: [(0, 0), (2, 0), (0, 1), (2, 1), (0, 2), (2, 2)]}
    if n in P:
        g = 34
        b = f'<rect x="3" y="3" width="{3 * g + 10}" height="{3 * g + 10}" rx="12" fill="#fff" stroke="#222" stroke-width="2.5"/>'
        for cx, cy in P[n]:
            b += f'<circle cx="{8 + g / 2 + cx * g}" cy="{8 + g / 2 + cy * g}" r="{r}" fill="#d62828" stroke="#222" stroke-width="1.3"/>'
        return svg._svg(3 * g + 16, 3 * g + 16, b)
    return svg.dots(n, 5, 13, 34)


def shape(kind, size=60):
    s = size
    if kind == 'hex':
        pts = ' '.join(f'{s / 2 + s * .46 * math.cos(math.radians(60 * i)):.1f},{s / 2 + s * .46 * math.sin(math.radians(60 * i)):.1f}' for i in range(6))
        return svg._svg(s, s, f'<polygon points="{pts}" fill="#cfe3f6" stroke="#222" stroke-width="3"/>')
    if kind == 'pent':
        pts = ' '.join(f'{s / 2 + s * .46 * math.cos(math.radians(72 * i - 90)):.1f},{s / 2 + s * .46 * math.sin(math.radians(72 * i - 90)):.1f}' for i in range(5))
        return svg._svg(s, s, f'<polygon points="{pts}" fill="#f8cfca" stroke="#222" stroke-width="3"/>')
    if kind == 'tri':
        return svg._svg(s, s, f'<polygon points="{s / 2},5 {s - 5},{s - 5} 5,{s - 5}" fill="#b7e1a9" stroke="#222" stroke-width="3"/>')
    if kind == 'sq':
        return svg._svg(s, s, f'<rect x="5" y="5" width="{s - 10}" height="{s - 10}" fill="#9ecbe8" stroke="#222" stroke-width="3"/>')
    if kind == 'rect':
        return svg._svg(s * 1.6, s, f'<rect x="5" y="5" width="{s * 1.6 - 10}" height="{s - 10}" fill="#fde08a" stroke="#222" stroke-width="3"/>')
    if kind == 'circ':
        return svg._svg(s, s, f'<circle cx="{s / 2}" cy="{s / 2}" r="{s / 2 - 5}" fill="#fde08a" stroke="#222" stroke-width="3"/>')
    w = s * 1.6
    if kind == 'half':
        return svg._svg(w, s, f'<rect x="5" y="5" width="{w / 2 - 5}" height="{s - 10}" fill="#9ecbe8"/><rect x="5" y="5" width="{w - 10}" height="{s - 10}" fill="none" stroke="#222" stroke-width="3"/><line x1="{w / 2}" y1="5" x2="{w / 2}" y2="{s - 5}" stroke="#222" stroke-width="3"/>')
    if kind == 'unequal':
        return svg._svg(w, s, f'<rect x="5" y="5" width="{s * .45}" height="{s - 10}" fill="#9ecbe8"/><rect x="5" y="5" width="{w - 10}" height="{s - 10}" fill="none" stroke="#222" stroke-width="3"/><line x1="{s * .45 + 5}" y1="5" x2="{s * .45 + 5}" y2="{s - 5}" stroke="#222" stroke-width="3"/>')
    if kind == 'quarter':
        return svg._svg(w, s, f'<rect x="5" y="5" width="{(w - 10) / 4}" height="{s - 10}" fill="#9ecbe8"/><rect x="5" y="5" width="{w - 10}" height="{s - 10}" fill="none" stroke="#222" stroke-width="3"/>'
                        + ''.join(f'<line x1="{5 + (w - 10) * i / 4:.1f}" y1="5" x2="{5 + (w - 10) * i / 4:.1f}" y2="{s - 5}" stroke="#222" stroke-width="3"/>' for i in (1, 2, 3)))
    raise ValueError(kind)


def pencil(L, x0=4):
    return svg._svg(L + x0 + 12, 30, f'<rect x="{x0}" y="6" width="{L - 18}" height="18" fill="#f2c300" stroke="#222" stroke-width="1.5"/>'
                                     f'<polygon points="{x0 + L - 18},6 {x0 + L},15 {x0 + L - 18},24" fill="#f4d9a6" stroke="#222" stroke-width="1.5"/>')


def two_pencils(a, b, lined):
    """Decision 10: easier = lined up at one left line; harder = offset, so students must reason or measure."""
    off = 0 if lined else 40
    W = max(a, b + off) + 30
    body = (f'<rect x="4" y="6" width="{a - 18}" height="18" fill="#f2c300" stroke="#222" stroke-width="1.5"/>'
            f'<polygon points="{4 + a - 18},6 {4 + a},15 {4 + a - 18},24" fill="#f4d9a6" stroke="#222" stroke-width="1.5"/>'
            f'<rect x="{4 + off}" y="56" width="{b - 18}" height="18" fill="#4fa3e0" stroke="#222" stroke-width="1.5"/>'
            f'<polygon points="{4 + off + b - 18},56 {4 + off + b},65 {4 + off + b - 18},74" fill="#f4d9a6" stroke="#222" stroke-width="1.5"/>')
    if lined: body += '<line x1="3" y1="0" x2="3" y2="80" stroke="#888" stroke-width="2" stroke-dasharray="5 4"/>'
    return svg._svg(W, 82, body)


def num_line_arrow(lo, hi, step, at, ticks=10):
    """A number line from lo to hi with `ticks` intervals, end labels and the middle label; an arrow to `at`.
    Drawn compact (330 wide) with big labels, so it still reads at homework-card size."""
    W, x0, y = 330, max(34, round(len(f'{hi:,}') * 6.8)), 44
    X = lambda v: x0 + W * (v - lo) / (hi - lo)
    b = f'<line x1="{x0 - 10}" y1="{y}" x2="{x0 + W + 10}" y2="{y}" stroke="#222" stroke-width="3.5"/>'
    for i in range(ticks + 1):
        x = x0 + W * i / ticks; big_ = i in (0, ticks // 2, ticks)
        b += f'<line x1="{x:.1f}" y1="{y - (15 if big_ else 10)}" x2="{x:.1f}" y2="{y + (15 if big_ else 10)}" stroke="#222" stroke-width="{3 if big_ else 2}"/>'
    for v in (lo, (lo + hi) // 2, hi):
        b += f'<text x="{X(v):.1f}" y="{y + 44}" font-family="Andika, sans-serif" font-size="26" text-anchor="middle">{v:,}</text>'
    xv = X(at)
    b += (f'<line x1="{xv:.1f}" y1="{y - 62}" x2="{xv:.1f}" y2="{y - 24}" stroke="{BLUE}" stroke-width="4"/>'
          f'<polygon points="{xv - 9:.1f},{y - 30} {xv + 9:.1f},{y - 30} {xv:.1f},{y - 14}" fill="{BLUE}"/>')
    return svg._svg(W + 2 * x0, y + 54, b).replace(f'viewBox="0 0 {W + 2 * x0} {y + 54}"', f'viewBox="0 -22 {W + 2 * x0} {y + 76}"').replace(f'height="{y + 54}"', f'height="{y + 76}"')


def seq_track(cells):
    """Number cards in a row for 'What comes next?' (the last one empty), big enough to read on a homework card."""
    w = max(70, 22 + 17 * max(len(c) for c in cells)); h = 70
    b = ''
    for i, c in enumerate(cells):
        x = 4 + i * (w + 10)
        b += f'<rect x="{x}" y="4" width="{w}" height="{h}" rx="8" fill="{"#fff" if c else "#f3f6fb"}" stroke="#222" stroke-width="2.5"{"" if c else " stroke-dasharray=\"7 5\""}/>'
        if c: b += f'<text x="{x + w / 2}" y="{4 + h / 2 + 11}" font-family="Andika, sans-serif" font-size="30" text-anchor="middle">{c}</text>'
    return svg._svg(8 + len(cells) * (w + 10) - 10, h + 8, b)


def b10(n, s=7):
    return svg.base10_hto(n // 100, n // 10 % 10, n % 10, s=s)


def clock(h, m, f=1.0, key=False):
    """The ONE shared clock (lessons/_kit/clock.py): hour hand blue and short, minute hand red and long. Drawn at
    170 px (4.5 cm), scaled by f; the papers never print it below 4.5 cm (min_h_mm)."""
    from clock import clock_svg
    return clock_svg(h, m, size=170 * f, key=key)


def big(t, size=None):
    n = len(str(t))
    size = size or (44 if n <= 3 else 36 if n <= 5 else 30 if n <= 7 else 25)
    return f'<span style="font-size:{size}px;white-space:nowrap">{t}</span>'


# ---------------------------------------------------------------- CPV skills
def bound_of(title, grade):
    """The number range of a lesson: "to N" / "within N" in its title, else the grade's usual range."""
    default = {'PK': 10, 'K': 20, 'G1': 100, 'G2': 1000, 'G3': 1000, 'G4': 1000000, 'G5': 10000000}[grade]
    m = re.findall(r'(?:to|within|beyond 10 \(\d+ ?-|-)\s*([\d,]+)', title)
    nums = [int(x.replace(',', '')) for x in m if x.replace(',', '').isdigit()]
    nums = [x for x in nums if x >= 5]
    if grade == 'K' and not nums and 'ten' in title.lower(): default = 100
    return max(nums) if nums else default


def skill_of(title):
    t = title.lower()
    rules = [('round', 'round'), ('power', 'times10'), ('10 times', 'times10'), ('multiply and divide', 'times10'),
             ('more or less', 'moreless'), ('1 more', 'moreless'), ('1 less', 'moreless'), ('more, 1 less', 'moreless'),
             ('number line', 'numline'), ('estimate', 'numline'), ('integers', 'compare'), ('compare', 'compare'),
             ('fewer', 'compare'), ('less than', 'compare'), ('order', 'order'), ('count in', 'seq'), ('count on', 'seq'),
             ('counting', 'seq'), ('pattern', 'seq'), ('20, 30', 'seq'), ('count from', 'seq'), ('backwards', 'seq'),
             ('tens to 100', 'seq'), ('partition', 'partition'), ('expanded', 'partition'), ('sort', 'oddone'),
             ('match', 'oddone'), ('identify a set', 'oddone'), ('composition', 'compose'), ('bonds', 'compose'),
             ('double', 'compose'), ('combine', 'compose'), ('arrangements', 'compose'), ('pairs', 'compose'),
             ('even', 'compose')]
    for k, v in rules:
        if k in t: return v
    return 'howmany'


def _digits(v):
    return {'type': 'digits', 'value': f'{v:,}' if isinstance(v, int) and v >= 1000 else str(v)}


def item(skill, grade, level, prompt, answer, picture='', focus=True, read=None, mistakes='', say='', stuck='', calc=None):
    return dict(skill=skill, grade=grade, level=level, prompt=prompt, read_aloud=read or prompt, picture=picture, focus=focus,
                answer=answer, mistakes=mistakes, teacher=dict(say=say, stuck=stuck), calc=calc or {})


def cpv(skill, grade, level, bound, rng, title=''):
    sup = level == 'Support'
    B = bound if not sup else max(10, bound // 10)
    small = B <= 20
    if skill == 'howmany':
        if B <= 10 or grade in ('PK',):
            n = rng.randint(2, min(B, 6 if sup else 10))
            pic = dot_card(n) if n <= 6 else frames_row(n, 24)
            return item(skill, grade, level, 'How many?', _digits(n), pic, mistakes=f'{n - 1} or {n + 1}: missed or counted one twice.',
                        say='Touch and count each one.', stuck='Count with the student, one touch per counter.', calc=dict(n=n))
        if B <= 20:
            n = rng.randint(11, B)
            return item(skill, grade, level, 'How many?', _digits(n), frames_row(n, 22), mistakes=f'{n - 10}: forgot the full ten frame.',
                        say='A full ten frame is 10. Count on from 10.', stuck='Cover the full frame: "10". Then count on.', calc=dict(n=n))
        if B <= 1000:
            n = rng.randint(21, min(B - 1, 99)) if B <= 100 else rng.randint(101, B - 1)
            if n % 10 == 0: n += 3
            h, t, o = n // 100, n // 10 % 10, n % 10
            return item(skill, grade, level, 'How many?', _digits(n), b10(n, 8 if n < 100 else 6),
                        mistakes=f'{h + t + o}: counted the pieces, not their value.' if h else f'{t + o}: counted the pieces.',
                        say='Count the hundreds, then the tens, then the ones.', stuck='Say "100, 200, …" for the flats, then count on in tens and ones.', calc=dict(h=h, t=t, o=o))
        n = rng.randint(B // 10 + 1, B - 1)
        digs = str(n)
        cols = ['M', 'HTh', 'TTh', 'Th', 'H', 'T', 'O'][-len(digs):]
        return item(skill, grade, level, 'Write the number.', _digits(n), pv_table(cols, digs),
                    mistakes='A missing zero or a comma in the wrong place.', say='Read the chart from the left. Put a comma after the thousands.',
                    stuck='Point to each column and say its name. Write one digit per space.', calc=dict(digits=digs))
    if skill == 'compose':
        tot = rng.randint(3, min(10, B if B >= 3 else 5)) if not sup else rng.randint(3, 6)
        a = rng.randint(1, tot - 1)
        return item(skill, grade, level, f'{a} + {tot - a} =', _digits(tot), ten_frame_two(a, tot - a, 30),
                    mistakes=f'{tot - 1} or {tot + 1}: counting slip.', say='Count all the counters.', stuck='Count the red, then count on the yellow.', calc=dict(a=a, b=tot - a))
    if skill == 'moreless':
        if B <= 20:
            n = rng.randint(2, min(B, 9 if sup else B) - 1); d = 1
        else:
            d = rng.choice([x for x in (1, 10, 100, 1000, 10000, 100000) if x * 10 <= B] or [1])
            if 'more or less' in title.lower() and grade in ('G4', 'G5') and not sup: d = rng.choice([1000, 10000, 100000])
            n = rng.randint(max(B // 20 + 12, 2 * d + 1), max(B // 2, 9 * d))
        more = rng.random() < .6
        v = n + d if more else n - d
        word = 'more' if more else 'less'
        pic = b10(n, 7) if n < 1000 and n >= 10 and sup else (frames_row(n, 22) if n <= 20 else '')
        return item(skill, grade, level, f'Find {d:,} {word} than {n:,}.', _digits(v), pic, focus=bool(pic),
                    mistakes=(f'{n + (d * 10 if more else -d * 10):,}: changed the next digit.' if d == 1 else f'{n + (d * 10 if more else -d * 10):,} or {n + (1 if more else -1):,}: changed the wrong digit.'),
                    say=f'Which digit changes? The {"ones" if d == 1 else "tens" if d == 10 else "hundreds" if d == 100 else "thousands"} digit.',
                    stuck='Build it with base 10 (or a place value chart) and add or take one piece.', calc=dict(n=n, d=d, more=more))
    if skill in ('compare', 'order'):
        if 'integers' in title.lower():
            a, b = rng.randint(-9, -1), rng.randint(-5, 8)
        elif B <= 20:
            a, b = rng.sample(range(1, B + 1), 2)
        else:
            lo = 10 if B <= 100 else B // 10
            a = rng.randint(lo, B - 1)
            ds = list(str(a)); i = rng.randint(0, len(ds) - 1)
            ds[0], ds[-1] = ds[-1], ds[0]
            b = int(''.join(ds)) if ds[0] != '0' and int(''.join(ds)) != a else a + (10 if a + 10 < B else -10)
            if b <= 0 or b == a: b = a + 1
        if skill == 'order':
            c = max(1, min(a, b) + rng.randint(1, 9)) if B > 10 else rng.choice([x for x in range(1, 11) if x not in (a, b)])
            opts = [a, b, c]; rng.shuffle(opts)
            right = opts.index(min(opts))
            return item(skill, grade, level, 'Circle the smallest number.', {'type': 'circle', 'options': [big(f'{x:,}') for x in opts], 'right': right},
                        mistakes='Picked by the last digit, not the first.', say='Compare the first digits.', stuck='Put the numbers on a number line.', calc=dict(nums=opts, want='min'))
        right = 0 if a > b else 1
        if B <= 20 and grade in ('PK', 'K') or sup and B <= 100 and max(a, b) <= 20:
            opts = [frames_row(a, 20), frames_row(b, 20)]
            return item(skill, grade, level, 'Circle the group with more.', {'type': 'circle', 'options': opts, 'right': right},
                        mistakes='Picked the longer-looking group.', say='Count each group. Which has more?', stuck='Match the counters one to one.', calc=dict(nums=[a, b], want='max'))
        if sup and max(a, b) < 1000:
            opts = [f'<div style="display:flex;flex-direction:column;align-items:center">{b10(x, 4)}{big(f"{x:,}")}</div>' for x in (a, b)]
        else:
            opts = [big(f'{x:,}') for x in (a, b)]
        return item(skill, grade, level, 'Circle the greater number.', {'type': 'circle', 'options': opts, 'right': right},
                    mistakes=f'{min(a, b):,}: compared the last digits first.', say='Look at the first digit. Same? Look at the next.',
                    stuck='Build both numbers. Compare the biggest pieces first.', calc=dict(nums=[a, b], want='max'))
    if skill == 'seq':
        st = rng.choice([1, 2, 5, 10] if B <= 100 else [10, 50, 100])
        if '50s' in title: st = 50
        if '3s' in title: st = 3
        if B <= 20: st = 1
        back = 'backwards' in title.lower()
        start = rng.randint(1, 5) * st if not sup else st
        if back: start = rng.randint(4, 9) * st
        seq = [start + (-i if back else i) * st for i in range(4)]
        cells = [f'{x:,}' for x in seq[:3]] + ['']
        return item(skill, grade, level, 'What comes next?', _digits(seq[3]), seq_track(cells),
                    mistakes=f'{seq[2] + (1 if not back else -1):,}: counted on in 1s, not {st}s.', say=f'Count in {st}s.',
                    stuck=f'Count in {st}s on a number line or a hundred square.', calc=dict(shown=seq[:3]))
    if skill == 'numline':
        if B <= 20:
            lo, hi, ticks = (0, 10, 10) if sup or B <= 10 else (10, 20, 10)
        elif B <= 100:
            lo, hi, ticks = 0, 100, 10
        elif B <= 1000:
            lo, hi, ticks = 0, 1000, 10
        else:
            hi = B; lo = 0; ticks = 10
        step = (hi - lo) // ticks
        at = lo + rng.randint(1, ticks - 1) * step
        if at == (lo + hi) // 2: at += step
        return item(skill, grade, level, 'What number is the arrow on?', _digits(at), num_line_arrow(lo, hi, step, at, ticks),
                    mistakes=f'{at - step:,} or {at + step:,}: miscounted the jumps.', say=f'Each jump is {step:,}. Count the jumps.',
                    stuck=f'Count along the line in {step:,}s, touching each mark.', calc=dict(lo=lo, hi=hi, ticks=ticks, index=(at - lo) // step))
    if skill == 'partition':
        if B <= 100:
            n = rng.randint(21, 99); n += (n % 10 == 0); t, o = n // 10 * 10, n % 10
            return item(skill, grade, level, f'{n} = {t} + ?', _digits(o), b10(n, 7), read=f'{n} equals {t} plus what?',
                        mistakes=f'{n - t + 1} or {t // 10}: confused tens and ones.', say='Tens and ones. How many ones?', stuck='Build it with base 10.', calc=dict(n=n, shown=[t]))
        n = rng.randint(101, min(B, 9999) - 1)
        parts = [int(d) * 10 ** i for i, d in enumerate(reversed(str(n))) if d != '0'][::-1]
        miss = parts[1] if len(parts) > 1 else parts[0]
        shown = ' + '.join('?' if p == miss else f'{p:,}' for p in parts)
        return item(skill, grade, level, f'{n:,} = {shown}', _digits(miss), b10(n, 5) if n < 1000 else '', focus=n < 1000,
                    read=f'{n:,} equals {shown.replace("?", "what")}', mistakes=f'{str(miss)[0]}: wrote the digit, not its value.',
                    say='What is that digit worth?', stuck='Use a place value chart.', calc=dict(n=n, shown=[p for p in parts if p != miss]))
    if skill == 'round':
        to = rng.choice([10, 100] if grade == 'G3' or sup else [100, 1000, 10000])
        lo = rng.randint(1, 9 if to >= 1000 else 30) * to
        v = lo + rng.randint(1, to - 1)
        if v - lo == to // 2: v += 1
        r_ = lo if v - lo < to / 2 else lo + to
        return item(skill, grade, level, f'Round {v:,} to the nearest {to:,}.', _digits(r_), svg.round_line(lo, lo + to, v, w=380),
                    mistakes=f'{lo if r_ != lo else lo + to:,}: rounded the wrong way.', say=f'Is {v:,} nearer {lo:,} or {lo + to:,}?',
                    stuck='Find the halfway mark first.', calc=dict(v=v, to=to))
    if skill == 'times10':
        a = rng.randint(2, 9 if sup else 99); m = rng.choice([10] if sup else [10, 100, 1000])
        return item(skill, grade, level, f'{a} × {m:,} =', _digits(a * m), '', focus=False,
                    mistakes=f'{a * m // 10:,}: one zero short.', say=f'× {m:,}: each digit moves {len(str(m)) - 1} place{"s" if m > 10 else ""} left.',
                    stuck='Write it in a place value chart and move the digits.', calc=dict(a=a, m=m))
    if skill == 'oddone':
        kinds = rng.sample(['circ', 'tri', 'sq', 'hex'], 2)
        opts_k = [kinds[0]] * 3 + [kinds[1]]; rng.shuffle(opts_k)
        right = opts_k.index(kinds[1])
        return item(skill, grade, level, 'Circle the one that is different.', {'type': 'circle', 'options': [shape(k, 62) for k in opts_k], 'right': right},
                    mistakes='Looked at the color only.', say='Which shape does not match?', stuck='Point to each shape and say its name.', calc=dict(kinds=opts_k))
    raise ValueError(skill)


def pv_table(cols, digs):
    names = {'M': 'M', 'HTh': 'HTh', 'TTh': 'TTh', 'Th': 'Th', 'H': 'H', 'T': 'T', 'O': 'O'}
    cw, hh, bh = 56, 30, 56
    col = {'H': '#d6ecd0', 'T': '#fdeebd', 'O': '#f8cfca'}
    b = ''
    for i, (c, d) in enumerate(zip(cols, digs)):
        x = 2 + i * cw
        b += (f'<rect x="{x}" y="2" width="{cw}" height="{hh}" fill="{col.get(c, "#e3e8f4")}" stroke="#222" stroke-width="1.5"/>'
              f'<text x="{x + cw / 2}" y="{2 + hh / 2 + 6}" font-family="Andika, sans-serif" font-size="16" text-anchor="middle">{names[c]}</text>'
              f'<rect x="{x}" y="{2 + hh}" width="{cw}" height="{bh}" fill="#fff" stroke="#222" stroke-width="1.5"/>'
              f'<text x="{x + cw / 2}" y="{2 + hh + bh / 2 + 12}" font-family="Andika, sans-serif" font-weight="700" font-size="34" text-anchor="middle">{d}</text>')
    return svg._svg(4 + len(cols) * cw, 4 + hh + bh, b)


# ---------------------------------------------------------------- other domains (long-term "Before" questions)
DOMAINS = {   # domain -> minimum grade of the CONTENT it reviews
    'time': 'K', 'shape': 'K', 'length': 'PK', 'half': 'G1', 'addsub': 'G1', 'array': 'G2',
}
DOMAIN_NAME = {'time': 'Time', 'shape': 'Shape', 'length': 'Length', 'half': 'Fractions', 'addsub': 'Addition and subtraction',
               'array': 'Multiplication'}
STRAND_DOMAIN = {'Addition and Subtraction': 'addsub', 'Measurement': 'time', 'Geometry': 'shape',
                 'Fractions, Decimals and Percentages': 'half', 'Multiplication, Division and Operations': 'array',
                 'Statistics': 'addsub', 'Counting and Place Value': None}
G_ORDER = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']


def other(domain, grade, level, rng):
    """grade = the grade of the content reviewed (an earlier grade for "Before")."""
    sup = level == 'Support'
    gi = G_ORDER.index(grade)
    if domain == 'time':
        if gi <= 2 or sup:
            h = rng.randint(1, 12)
            if sup or gi <= 1:
                wrong = (h % 12 + 1, 0) if h == 12 else (12, h * 5 % 60)          # never the same time as the right one
                return item('time', grade, level, f"Circle {h}:00.", {'type': 'circle', 'options': [clock(h, 0, .9), clock(*wrong, .9)], 'right': 0},
                            mistakes='The second clock: mixed up the hour and minute hands.', say='The short hand shows the hour.',
                            stuck="Show o'clock on the clock tool.")
            m = 30
        else:
            h, m = rng.randint(1, 11), rng.choice([15, 30, 45])
        right = f'{h}:{m:02d}'
        wrong = [f'{h % 12 + 1}:{m:02d}', f'{m // 5}:{h * 5 % 60:02d}' if m // 5 else f'12:{h * 5:02d}']
        opts = [right] + [w for w in wrong if w != right][:2]
        order = sorted(range(len(opts)), key=lambda i: rng.random())
        opts2 = [opts[i] for i in order]
        return item('time', grade, level, 'What time is it?', {'type': 'choice', 'options': opts2, 'right': opts2.index(right)},
                    clock(h, m, 1.05), mistakes=f'{wrong[0]}: read the next number for the hour. {wrong[1]}: read the hands the wrong way round.',
                    say='The short hand shows the hour. The long hand shows the minutes.', stuck='Clock tool: move the long hand, watch the short hand.')
    if domain == 'shape':
        k = rng.choice(['tri', 'sq'] if sup else ['pent', 'hex', 'tri', 'rect'])
        n = {'tri': 3, 'sq': 4, 'rect': 4, 'pent': 5, 'hex': 6}[k]
        return item('shape', grade, level, 'How many sides?', _digits(n), shape(k, 120),
                    mistakes=f'{n + 1}: counted a side twice.', say='Touch each side. Count.', stuck='Mark the first side with your finger.')
    if domain == 'length':
        if gi <= 1 or sup:
            a, b = rng.sample([90, 130, 170, 210], 2)
            lined = sup or gi <= 1
            off = 0 if lined else 30
            return item('length', grade, level, 'Circle the longer pencil.',
                        {'type': 'circle', 'options': [pencil(a), pencil(b, 4 + off)], 'right': 0 if a > b else 1, 'stack': True, 'lined': lined},
                        '', focus=False, mistakes='Picked the one that sticks out further.' if not lined else 'Picked the top one.',
                        say='Look at both ends.' if lined else 'The pencils start in different places. Check both ends.', stuck='Line them up at one end.')
        n = rng.randint(4, 8)
        return item('length', grade, level, 'How many cubes long?', _digits(n), svg.pencil_cubes(n, 30),
                    mistakes=f'{n - 1} or {n + 1}: miscounted the cubes.', say='Count the cubes under the pencil.', stuck='Touch each cube.')
    if domain == 'half':
        ks = ['unequal', 'half', 'quarter']; rng.shuffle(ks)
        return item('half', grade, level, 'Circle one half.', {'type': 'circle', 'options': [shape(k, 50) for k in ks], 'right': ks.index('half')},
                    mistakes='2 parts that are not equal; or one quarter.', say='Half: 2 equal parts.', stuck='Fold a paper strip in half.')
    if domain == 'addsub':
        if sup or gi <= 2:
            a = rng.randint(2, 4) * 10 + rng.randint(1, 4); b = rng.randint(1, 4) * 10 + rng.randint(1, 4)
            return item('addsub', grade, level, f'{a} + {b} =', _digits(a + b), b10(a, 6) if sup else '', focus=sup,
                        mistakes='Added the tens to the ones.', say='Add the tens. Add the ones.', stuck='Build both numbers with base 10.')
        a = rng.randint(120, 480); b = rng.randint(110, 399)
        return item('addsub', grade, level, f'{a} + {b} =', _digits(a + b), '', focus=False,
                    mistakes='Forgot to exchange 10 ones for a ten.', say='Line up the places.', stuck='Column method on grid paper.')
    if domain == 'array':
        r, c = rng.randint(2, 4 if sup else 5), rng.randint(2, 5)
        return item('array', grade, level, 'How many dots?', _digits(r * c), svg.dot_array(r, c, 12, 34),
                    mistakes=f'{r + c}: added the rows and columns.', say=f'{r} rows of {c}.', stuck=f'Count in {c}s, one row at a time.')
    raise ValueError(domain)


def domains_for(grade):
    gi = G_ORDER.index(grade)
    return [d for d, g in DOMAINS.items() if G_ORDER.index(g) <= gi]
