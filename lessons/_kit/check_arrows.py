"""Arrowhead check for every drawn picture in the lessons (Tim, Nov 2026: "make sure the arrows are fully on the front
of the numberlines").

    python3 check_arrows.py              # all lessons: a summary and the worst problems
    python3 check_arrows.py ID ...       # some lessons
    python3 check_arrows.py --list       # every problem, one per line

For each arrowhead drawn as a small triangle (polygon, or a path M L L Z) it finds the end of the line or curve it
belongs to (a <line>, <polyline> or <path> with the same parent) and checks that
  - the tip of the head is at that end (not floating off it, not set back along the line, not past it), and
  - the head points along the line at that end (the end tangent).
Heads drawn with <marker> are checked too: the marker must turn with the line (orient="auto" or
"auto-start-reverse") and its refX must be at the tip of its shape (so the tip sits on the end of the line).
Clipping by the picture's edge is checked in the browser by the QA sweep (handoff/team/qa/pkset/sweep.js)."""
import math
import re
import sys
import xml.etree.ElementTree as ET

import jump_heads
import place_colors

NUM = re.compile(r'-?\d*\.?\d+(?:e-?\d+)?')


def _pts(s):
    v = [float(x) for x in NUM.findall(s or '')]
    return list(zip(v[0::2], v[1::2]))


def _path_cmds(d):
    toks = re.findall(r'[MLHVCSQTAZmlhvcsqtaz]|-?\d*\.?\d+(?:e-?\d+)?', d or '')
    out, i, cmd = [], 0, None
    while i < len(toks):
        t = toks[i]
        if re.match(r'[A-Za-z]', t):
            cmd = t; i += 1
            if cmd in 'Zz': out.append(('Z', []))
            continue
        n = {'M': 2, 'L': 2, 'H': 1, 'V': 1, 'C': 6, 'S': 4, 'Q': 4, 'T': 2, 'A': 7}[cmd.upper()]
        out.append((cmd, [float(x) for x in toks[i:i + n]])); i += n
        if cmd == 'M': cmd = 'L'
        elif cmd == 'm': cmd = 'l'
    return out


def path_ends(d):
    """the start and end of a path, each with the direction pointing OUT of the path there; None if closed."""
    pts, cur, start, first_dir, last_dir, prev = [], (0, 0), None, None, None, None
    closed = False
    for c, a in _path_cmds(d):
        rel = c.islower(); C = c.upper()
        bx, by = cur
        if C == 'Z':
            closed = True; continue
        if C == 'M':
            cur = (a[0] + bx, a[1] + by) if rel else (a[0], a[1])
            if start is None: start = cur
            continue
        if C == 'H':
            nxt = (a[0] + bx if rel else a[0], by); ctrl = cur
        elif C == 'V':
            nxt = (bx, a[0] + by if rel else a[0]); ctrl = cur
        elif C in 'LT':
            nxt = (a[0] + bx, a[1] + by) if rel else (a[0], a[1]); ctrl = cur
        elif C in 'QS':
            q = (a[0] + bx, a[1] + by) if rel else (a[0], a[1]); nxt = (a[2] + bx, a[3] + by) if rel else (a[2], a[3])
            ctrl = q; c0 = q
        elif C == 'C':
            c0 = (a[0] + bx, a[1] + by) if rel else (a[0], a[1]); ctrl = (a[2] + bx, a[3] + by) if rel else (a[2], a[3])
            nxt = (a[4] + bx, a[5] + by) if rel else (a[4], a[5])
        elif C == 'A':
            nxt = (a[5] + bx, a[6] + by) if rel else (a[5], a[6])
            # end tangent of an arc: perpendicular to the radius at the end; approximate with the arc's sweep
            rx = a[0] or 1; sweep = a[4]
            mx, my = (cur[0] + nxt[0]) / 2, (cur[1] + nxt[1]) / 2
            dx, dy = nxt[0] - cur[0], nxt[1] - cur[1]; ch = math.hypot(dx, dy) or 1
            hgt = math.sqrt(max(rx * rx - (ch / 2) ** 2, 0))
            s = -1 if (a[3] == sweep) else 1
            ccx, ccy = mx + s * hgt * (-dy / ch), my + s * hgt * (dx / ch)
            ex, ey = nxt[0] - ccx, nxt[1] - ccy
            t = (-ey, ex) if sweep else (ey, -ex)
            ctrl = (nxt[0] - t[0], nxt[1] - t[1]); c0 = None
            sx, sy = cur[0] - ccx, cur[1] - ccy
            t0 = (-sy, sx) if sweep else (sy, -sx)
            c0 = (cur[0] + t0[0], cur[1] + t0[1])
        else:
            continue
        if first_dir is None:
            f = c0 if C in 'QSCA' and c0 else nxt
            if f == cur: f = nxt
            first_dir = (cur[0] - f[0], cur[1] - f[1])
        e = ctrl if ctrl != nxt else cur
        last_dir = (nxt[0] - e[0], nxt[1] - e[1])
        prev, cur = cur, nxt
    if start is None or last_dir is None or closed:
        return None
    return [(start, first_dir), (cur, last_dir)]


def _tri(el):
    tag = el.tag.split('}')[-1]
    if tag == 'polygon':
        p = _pts(el.get('points'))
    elif tag == 'path':
        cm = _path_cmds(el.get('d'))
        if not cm or cm[-1][0] != 'Z' or any(c not in 'MLZ' for c, _ in cm): return None
        p, cur = [], (0, 0)
        for c, a in cm:
            if c in 'ML': cur = (a[0], a[1]); p.append(cur)
    else:
        return None
    if len(p) == 4 and math.dist(p[0], p[3]) < 0.01: p = p[:3]
    return p if len(p) == 3 else None


def _ends(el):
    tag = el.tag.split('}')[-1]
    if tag == 'line':
        a = (float(el.get('x1', 0)), float(el.get('y1', 0))); b = (float(el.get('x2', 0)), float(el.get('y2', 0)))
        if a == b: return None
        return [(a, (a[0] - b[0], a[1] - b[1])), (b, (b[0] - a[0], b[1] - a[1]))]
    if tag == 'polyline':
        p = _pts(el.get('points'))
        if len(p) < 2: return None
        return [(p[0], (p[0][0] - p[1][0], p[0][1] - p[1][1])), (p[-1], (p[-1][0] - p[-2][0], p[-1][1] - p[-2][1]))]
    if tag == 'path' and (el.get('fill') in ('none', None) or 'fill="none"' in ET.tostring(el, 'unicode')[:200]):
        return path_ends(el.get('d'))
    return None


def _ang(u, v):
    a = math.atan2(u[1], u[0]) - math.atan2(v[1], v[0])
    return abs((math.degrees(a) + 180) % 360 - 180)


def _col(el, parent, attr):
    """an element's fill or stroke colour (its own, else its parent's), lower case."""
    v = el.get(attr) or parent.get(attr) or ''
    if not v:
        m = re.search(attr + r'\s*:\s*([^;"]+)', el.get('style', '') or '')
        v = m.group(1) if m else ''
    return v.strip().lower()


TURN = 20          # degrees a head may turn away from its line before it counts as wrong


def check_svg(s, fixes=None):
    """problems with the arrowheads in one svg string: [(what, detail)]. With a list as fixes, each faulty head adds
    (its old points or d attribute, the same head redrawn with its tip on the line end and pointing along the line)."""
    s2 = re.sub(r'&(?!amp;|lt;|gt;|quot;|apos;|#)', '&amp;', s)
    s2 = re.sub(r'\sxmlns(:\w+)?="[^"]*"', '', s2)
    try:
        root = ET.fromstring(f'<root>{s2}</root>')
    except ET.ParseError:
        return []
    out = []
    for m in root.iter('marker'):
        o = m.get('orient', '')
        if o not in ('auto', 'auto-start-reverse'):
            out.append(('marker-orient', f'marker {m.get("id")} orient="{o}"'))
        pts = []
        for c in m:
            t = _tri(c)
            if t: pts += t
            elif c.tag == 'path': pts += [p for p in _pts(re.sub(r'[A-Za-z]', ' ', c.get('d', '')))]
        if pts:
            tip = max(p[0] for p in pts); lo = min(p[0] for p in pts); w = (tip - lo) or 1
            rx = float(m.get('refX', 0) or 0)
            if abs(rx - tip) > 0.25 * w:
                out.append(('marker-ref', f'marker {m.get("id")} refX={rx} but its tip is at x={tip:g}'))
    for parent in root.iter():
        kids = list(parent)
        heads = [(k, t) for k in kids if (t := _tri(k))]
        if not heads: continue
        shafts = [(_col(k, parent, 'stroke'), e) for k in kids if (e := _ends(k))]
        for el, t in heads:
            fill = _col(el, parent, 'fill')
            hs = _col(el, parent, 'stroke')
            if fill in ('white', '#fff', '#ffffff', 'none', '') or (hs not in ('', 'none') and hs != fill):
                continue                                   # an outlined or white triangle (a speech-bubble tail): not a head
            sides = sorted(math.dist(t[(i + 1) % 3], t[(i + 2) % 3]) for i in range(3))
            if sides[2] < sides[0] * 1.12:
                continue                                   # equilateral: a shape or a pointer, not a head on a line
            best = None
            # the line end it belongs to: the same colour, near it, lined up best (any corner may be the tip)
            for i in range(3):
                apex = t[i]; b1, b2 = t[(i + 1) % 3], t[(i + 2) % 3]
                base = ((b1[0] + b2[0]) / 2, (b1[1] + b2[1]) / 2)
                hv = (apex[0] - base[0], apex[1] - base[1]); hl = math.hypot(*hv)
                if hl < 2 or hl > 60: continue
                e1, e2 = math.dist(apex, b1), math.dist(apex, b2)
                if abs(e1 - e2) > 0.22 * max(e1, e2): continue      # a head is the same on both sides of its tip
                for col, ends in shafts:
                    if col != fill: continue
                    for p, d in ends:
                        dist = min(math.dist(p, apex), math.dist(p, base))
                        if dist > 1.6 * hl: continue
                        ang = _ang(hv, d) if math.hypot(*d) else 0
                        sc = dist / hl + ang / 30
                        if best is None or sc < best[0]: best = (sc, p, ang, apex, base, hv, hl, math.dist(b1, b2), d)
            if best is None:
                continue                                   # no line of its colour near it: not an arrowhead
            _, p, ang, apex, base, hv, hl, bw, d = best
            u = (hv[0] / hl, hv[1] / hl)
            along = (p[0] - base[0]) * u[0] + (p[1] - base[1]) * u[1]     # 0 = end at the base, hl = end at the tip
            side = abs((p[0] - base[0]) * u[1] - (p[1] - base[1]) * u[0])
            n0 = len(out)
            if ang > 60 or side > bw + 2:
                continue                       # a flag on its pole, a speech-bubble tail: a triangle, not a head
            if ang > TURN:
                out.append(('turned', f'head points {ang:.0f}° away from its line at ({p[0]:.0f},{p[1]:.0f})'))
            elif side > 0.45 * bw + 1.5:
                out.append(('off-line', f'head {side:.1f} off its line end ({p[0]:.0f},{p[1]:.0f})'))
            elif along < -0.15 * hl - 1.5:
                out.append(('floating', f'head {-along:.1f} past the end of its line ({p[0]:.0f},{p[1]:.0f})'))
            elif along > hl + 2.5:
                out.append(('short', f'line runs {along - hl:.1f} past the tip ({p[0]:.0f},{p[1]:.0f})'))
            if fixes is not None and len(out) > n0 and math.hypot(*d):
                # the same head (length and width) with its tip on the line end, pointing along the line there
                dl = math.hypot(*d); ux, uy = d[0] / dl, d[1] / dl; w = bw / 2
                bx, by = p[0] - ux * hl, p[1] - uy * hl
                q = [(p[0], p[1]), (bx - uy * w, by + ux * w), (bx + uy * w, by - ux * w)]
                if el.tag == 'polygon':
                    fixes.append(('points="' + el.get('points') + '"', 'points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in q) + '"'))
                else:
                    fixes.append(('d="' + el.get('d') + '"', 'd="M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in q) + ' Z"'))
    return out


def fix_svg(s):
    """the svg with every faulty arrowhead redrawn: tip on the end of its line, pointing along the line there."""
    s = jump_heads.fix(s)                                   # the jumps on a number line first
    s = place_colors.fix(s)[0]                              # each place value heading in its own color
    fixes = []
    check_svg(s, fixes)
    for old, new in fixes:
        s = s.replace(old, new)
    return s


def fix_strings(o):
    """fix_svg on every svg in a lesson (its dicts and lists are changed in place); returns how many strings changed."""
    n = 0
    items = o.items() if isinstance(o, dict) else enumerate(o) if isinstance(o, list) else []
    for k, v in list(items):
        if isinstance(v, str):
            if '<svg' in v and ('<polygon' in v or ' Z"' in v):
                depth, start, last, out = 0, 0, 0, ''
                for m in re.finditer(r'<svg\b|</svg>', v):
                    if m.group(0) == '</svg>':
                        depth -= 1
                        if depth == 0:
                            out += v[last:start] + fix_svg(v[start:m.end()]); last = m.end()
                    else:
                        if depth == 0: start = m.start()
                        depth += 1
                out += v[last:]
                if out != v:
                    o[k] = out; n += 1
        elif isinstance(v, (dict, list)):
            n += fix_strings(v)
    return n


def svgs_of(o, path=''):
    if isinstance(o, str):
        depth, start = 0, 0
        for m in re.finditer(r'<svg\b|</svg>', o):
            if m.group(0) == '</svg>':
                depth -= 1
                if depth == 0: yield path, o[start:m.end()]
            else:
                if depth == 0: start = m.start()
                depth += 1
    elif isinstance(o, dict):
        for k, v in o.items():
            yield from svgs_of(v, f'{path}.{k}' if path else str(k))
    elif isinstance(o, (list, tuple)):
        for i, v in enumerate(o):
            yield from svgs_of(v, f'{path}[{i}]')


def check_lesson(L):
    out = []
    for where, s in svgs_of({k: v for k, v in L.items() if k not in ('guide', 'warm_guide')}):
        for what, det in check_svg(s):
            out.append((where, what, det))
    return out


if __name__ == '__main__':
    import os
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import lessons
    ids = [a for a in sys.argv[1:] if not a.startswith('--')]
    full = '--list' in sys.argv
    tot, per = 0, []
    for L in lessons.LESSONS:
        if ids and L['id'] not in ids: continue
        r = check_lesson(L)
        if r:
            per.append((L['id'], r)); tot += len(r)
    from collections import Counter
    print(f'arrowheads: {tot} problems in {len(per)} lessons', dict(Counter(w for _, r in per for _, w, _ in r)))
    for lid, r in sorted(per, key=lambda x: -len(x[1]))[: None if full else 25]:
        print(f'{len(r):4d}  {lid}')
        for where, what, det in (r if full else r[:3]):
            print(f'        {what:13s} {where}: {det}')
