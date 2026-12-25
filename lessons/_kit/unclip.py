"""Nothing in a drawn picture is cut off at its edge (QA sweep, Nov 2026: 407 pictures clipped in 93 lessons, e.g.
"200 cm" cut to "2" on the Grade 2 Compare lengths slide).

    unclip.fit_svg(s)       -> the svg string with each <svg> whose content reaches past its view box given a view box
                               that takes the content in (its width and height stay, so the layout does not move: the
                               picture is drawn a little smaller instead)
    unclip.fix_strings(L)   -> the same for every svg in a lesson (changed in place); returns how many strings changed

The size of the content is worked out from the shapes themselves (lines, rects, circles, polygons, paths with their
curves, nested pictures, and text from its length and font size). Things clipped on purpose (clip-path, mask,
defs) are left out. lessons.py runs it on every lesson after loading; the player (player.js unclipSvgs) does the
same in the browser as a second check."""
import math
import re
import xml.etree.ElementTree as ET

NUM = re.compile(r'-?\d*\.?\d+(?:e-?\d+)?')
SKIP = {'defs', 'clipPath', 'mask', 'pattern', 'marker', 'symbol', 'title', 'desc', 'style', 'script', 'foreignObject',
        'linearGradient', 'radialGradient', 'filter'}
TOL = 4.0                       # how far (drawing units) content may reach past the edge before the view box grows
PAD = 2.0                       # room added round content that reached past the edge


def _mul(a, b):
    return (a[0] * b[0] + a[2] * b[1], a[1] * b[0] + a[3] * b[1], a[0] * b[2] + a[2] * b[3], a[1] * b[2] + a[3] * b[3],
            a[0] * b[4] + a[2] * b[5] + a[4], a[1] * b[4] + a[3] * b[5] + a[5])


I = (1, 0, 0, 1, 0, 0)


def _tf(s):
    m = I
    for name, args in re.findall(r'(\w+)\s*\(([^)]*)\)', s or ''):
        v = [float(x) for x in NUM.findall(args)]
        if name == 'translate':
            t = (1, 0, 0, 1, v[0], v[1] if len(v) > 1 else 0)
        elif name == 'scale':
            t = (v[0], 0, 0, v[1] if len(v) > 1 else v[0], 0, 0)
        elif name == 'matrix' and len(v) == 6:
            t = tuple(v)
        elif name == 'rotate':
            a = math.radians(v[0]); c, s_ = math.cos(a), math.sin(a)
            t = (c, s_, -s_, c, 0, 0)
            if len(v) == 3:
                t = _mul(_mul((1, 0, 0, 1, v[1], v[2]), t), (1, 0, 0, 1, -v[1], -v[2]))
        else:
            continue
        m = _mul(m, t)
    return m


def _ap(m, x, y):
    return m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5]


def _f(el, k, d=0.0):
    v = el.get(k)
    if v is None: return d
    n = NUM.findall(v)
    return float(n[0]) if n else d


def _path_pts(d):
    toks = re.findall(r'[MLHVCSQTAZmlhvcsqtaz]|-?\d*\.?\d+(?:e-?\d+)?', d or '')
    pts, i, cmd, cur, start, last_c = [], 0, None, (0.0, 0.0), (0.0, 0.0), None
    while i < len(toks):
        t = toks[i]
        if t.isalpha():
            cmd = t; i += 1
            if cmd in 'Zz': cur = start
            continue
        if cmd is None: break
        n = {'M': 2, 'L': 2, 'H': 1, 'V': 1, 'C': 6, 'S': 4, 'Q': 4, 'T': 2, 'A': 7}.get(cmd.upper())
        if not n: break
        a = [float(x) for x in toks[i:i + n]]; i += n
        if len(a) < n: break
        rel, C = cmd.islower(), cmd.upper()
        bx, by = cur
        P = lambda x, y: (x + bx, y + by) if rel else (x, y)
        if C == 'M':
            cur = start = P(a[0], a[1]); pts.append(cur); cmd = 'l' if rel else 'L'; last_c = None; continue
        if C == 'H': nxt = (a[0] + bx if rel else a[0], by)
        elif C == 'V': nxt = (bx, a[0] + by if rel else a[0])
        elif C in 'LT': nxt = P(a[0], a[1])
        elif C == 'A': nxt = P(a[5], a[6])
        if C in 'HVLTA':
            if C == 'A':                                   # an arc (SVG spec F.6.5, no x-rotation): points along it
                rx, ry, rot, fa, fs = abs(a[0]), abs(a[1]), a[2], a[3], a[4]
                if rx and ry and not rot and cur != nxt:
                    x1p, y1p = (cur[0] - nxt[0]) / 2, (cur[1] - nxt[1]) / 2
                    lam = x1p ** 2 / rx ** 2 + y1p ** 2 / ry ** 2
                    if lam > 1: rx, ry = rx * math.sqrt(lam), ry * math.sqrt(lam)
                    num = rx * rx * ry * ry - rx * rx * y1p * y1p - ry * ry * x1p * x1p
                    den = rx * rx * y1p * y1p + ry * ry * x1p * x1p
                    co = (-1 if fa == fs else 1) * math.sqrt(max(num / den, 0)) if den else 0
                    cxp, cyp = co * rx * y1p / ry, -co * ry * x1p / rx
                    cx_, cy_ = cxp + (cur[0] + nxt[0]) / 2, cyp + (cur[1] + nxt[1]) / 2
                    t0 = math.atan2((y1p - cyp) / ry, (x1p - cxp) / rx)
                    t1 = math.atan2((-y1p - cyp) / ry, (-x1p - cxp) / rx)
                    dt = t1 - t0
                    if fs and dt < 0: dt += 2 * math.pi
                    if not fs and dt > 0: dt -= 2 * math.pi
                    for k in range(1, 24):
                        t = t0 + dt * k / 24
                        pts.append((cx_ + rx * math.cos(t), cy_ + ry * math.sin(t)))
            pts.append(nxt); cur = nxt; last_c = None; continue
        if C == 'Q':
            c1 = P(a[0], a[1]); nxt = P(a[2], a[3])
            for k in range(1, 13):
                t = k / 12
                pts.append(((1 - t) ** 2 * cur[0] + 2 * (1 - t) * t * c1[0] + t * t * nxt[0],
                            (1 - t) ** 2 * cur[1] + 2 * (1 - t) * t * c1[1] + t * t * nxt[1]))
        elif C in 'CS':
            if C == 'C': c1, c2, nxt = P(a[0], a[1]), P(a[2], a[3]), P(a[4], a[5])
            else:
                c1 = (2 * cur[0] - last_c[0], 2 * cur[1] - last_c[1]) if last_c else cur
                c2, nxt = P(a[0], a[1]), P(a[2], a[3])
            for k in range(1, 13):
                t = k / 12; u = 1 - t
                pts.append((u ** 3 * cur[0] + 3 * u * u * t * c1[0] + 3 * u * t * t * c2[0] + t ** 3 * nxt[0],
                            u ** 3 * cur[1] + 3 * u * u * t * c1[1] + 3 * u * t * t * c2[1] + t ** 3 * nxt[1]))
            last_c = c2
        cur = nxt
    return pts


def _style(el, k, inh):
    m = re.search(k + r'\s*:\s*([^;]+)', el.get('style') or '')
    return m.group(1).strip() if m else (el.get(k) or inh.get(k))


# advance widths (em) of the Andika regular / bold glyphs the lessons use (fonts/andika-latin-*.woff, read with
# fontTools, pictures2 Nov 2026). The old guess (0.5 em a digit, 0.32 for "1") was short: "1,000 mL" came out
# 3.7 em for 4.4 em of ink, so labels on pitchers and scales were still cut at the left edge.
_CH = ' !"#$%&\'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~×÷−–—°£€¢½¼¾·’“”‘é'
_AW4 = dict(zip(_CH, (int(v) / 1000 for v in '''269 373 500 586 586 745 597 295 388 388 502 586 317 420 312 488 586 586 586 586 586
586 586 586 586 586 312 317 586 586 586 513 831 681 627 662 701 566 562 693 720 476 471 640 527 876 732 713 583 720 637 574 618
703 667 1016 647 645 601 386 488 386 415 622 283 562 564 498 581 535 366 549 574 276 291 505 276 823 579 557 571 552 435 471 408
579 522 757 530 518 508 488 337 488 544 586 586 586 515 847 312 586 586 586 781 781 781 332 266 513 493 259 535'''.split())))
_AW7 = dict(zip(_CH, (int(v) / 1000 for v in '''269 381 530 605 605 764 662 305 420 420 508 586 325 437 347 527 605 605 605 605 605
605 605 605 605 605 347 347 586 586 586 532 851 725 676 676 725 592 586 719 740 510 503 698 552 906 754 732 623 754 674 607 618
728 715 1042 667 666 610 415 527 415 430 632 312 613 593 499 618 542 391 579 603 312 327 556 312 859 608 566 603 591 486 505 432
608 539 767 579 537 518 508 337 508 544 586 586 586 540 872 349 605 605 532 843 843 843 366 378 642 620 374 542'''.split())))


def _text_box(el, inh):
    txt = ''.join(el.itertext()).strip()
    if not txt: return None
    fs = float(NUM.findall(_style(el, 'font-size', inh) or '16')[0] or 16)
    bold = (_style(el, 'font-weight', inh) or '') in ('700', 'bold', '800', '900')
    wt = _AW7 if bold else _AW4
    w = sum(wt.get(ch, 1.0 if ord(ch) > 0x2000 else 0.6) for ch in txt) * fs
    x, y = _f(el, 'x'), _f(el, 'y')
    anc = _style(el, 'text-anchor', inh) or 'start'
    x0 = x - w / 2 if anc == 'middle' else x - w if anc == 'end' else x
    db = _style(el, 'dominant-baseline', inh) or ''
    if 'middle' in db or 'central' in db: y0, y1 = y - fs * 0.42, y + fs * 0.42
    elif 'hanging' in db or 'text-before' in db: y0, y1 = y, y + fs * 0.85
    else: y0, y1 = y - fs * 0.75, y + fs * 0.2
    return [(x0, y0), (x0 + w, y0), (x0, y1), (x0 + w, y1)]


def _box(root, m, inh, out):
    """every point of the content of root (drawn with matrix m) into out; nested pictures fitted on the way."""
    for el in root:
        tag = el.tag.split('}')[-1]
        if tag in SKIP or el.get('clip-path') or el.get('mask') or el.get('display') == 'none' or el.get('visibility') == 'hidden':
            continue
        mm = _mul(m, _tf(el.get('transform'))) if el.get('transform') else m
        h = dict(inh)
        for k in ('font-size', 'font-weight', 'text-anchor', 'stroke', 'stroke-width', 'dominant-baseline'):
            if el.get(k) is not None: h[k] = el.get(k)
        sw = 0.0
        if (_style(el, 'stroke', h) or 'none') != 'none':
            sw = _f(el, 'stroke-width', float(NUM.findall(str(h.get('stroke-width', 1)))[0] or 1)) / 2
        pts = []
        if tag == 'svg':
            x, y = _f(el, 'x'), _f(el, 'y'); W, H = _f(el, 'width'), _f(el, 'height')
            if W and H:
                pts = [(x, y), (x + W, y), (x, y + H), (x + W, y + H)]
                if el.get('overflow') == 'visible':
                    vb = [float(v) for v in NUM.findall(el.get('viewBox') or '')]
                    if len(vb) == 4 and vb[2] and vb[3]:
                        k = min(W / vb[2], H / vb[3])
                        inner = _mul(mm, (k, 0, 0, k, x - vb[0] * k, y - vb[1] * k))
                        _box(el, inner, h, out)
            sw = 0
        elif tag == 'g' or tag == 'a':
            _box(el, mm, h, out); continue
        elif tag == 'rect' or tag == 'image' or tag == 'use':
            x, y, W, H = _f(el, 'x'), _f(el, 'y'), _f(el, 'width'), _f(el, 'height')
            if tag == 'use' and not (W and H): continue
            pts = [(x, y), (x + W, y), (x, y + H), (x + W, y + H)]
        elif tag in ('circle', 'ellipse'):
            cx, cy = _f(el, 'cx'), _f(el, 'cy')
            rx = _f(el, 'r') if tag == 'circle' else _f(el, 'rx'); ry = _f(el, 'r') if tag == 'circle' else _f(el, 'ry')
            pts = [(cx + rx * math.cos(t * math.pi / 8), cy + ry * math.sin(t * math.pi / 8)) for t in range(16)]
        elif tag == 'line':
            pts = [(_f(el, 'x1'), _f(el, 'y1')), (_f(el, 'x2'), _f(el, 'y2'))]
        elif tag in ('polyline', 'polygon'):
            v = [float(x) for x in NUM.findall(el.get('points') or '')]
            pts = list(zip(v[0::2], v[1::2]))
        elif tag == 'path':
            pts = _path_pts(el.get('d'))
        elif tag == 'text':
            pts = _text_box(el, h) or []; sw = 0
        if not pts: continue
        for x, y in pts:
            for dx, dy in ((-sw, -sw), (sw, sw)) if sw else ((0, 0),):
                out.append(_ap(mm, x + dx, y + dy))


def _fit_one(el):
    """a new view box for this svg element if its content reaches past it, else None."""
    vb = [float(v) for v in NUM.findall(el.get('viewBox') or '')]
    W, H = _f(el, 'width'), _f(el, 'height')
    if len(vb) != 4:
        if not (W and H) or '%' in (el.get('width') or '') + (el.get('height') or ''): return None
        vb = [0, 0, W, H]
    if not vb[2] or not vb[3]: return None
    pts = []
    _box(el, I, {}, pts)
    if not pts: return None
    x0 = min(p[0] for p in pts); y0 = min(p[1] for p in pts); x1 = max(p[0] for p in pts); y1 = max(p[1] for p in pts)
    X0, Y0, X1, Y1 = vb[0], vb[1], vb[0] + vb[2], vb[1] + vb[3]
    if x0 >= X0 - TOL and y0 >= Y0 - TOL and x1 <= X1 + TOL and y1 <= Y1 + TOL: return None
    nx0 = min(X0, x0 - PAD) if x0 < X0 - TOL else X0; ny0 = min(Y0, y0 - PAD) if y0 < Y0 - TOL else Y0
    nx1 = max(X1, x1 + PAD) if x1 > X1 + TOL else X1; ny1 = max(Y1, y1 + PAD) if y1 > Y1 + TOL else Y1
    # never more than half as big again: something that far out is a mistake to fix in its helper, not to shrink for
    if (nx1 - nx0) > 1.5 * vb[2] or (ny1 - ny0) > 1.5 * vb[3]: return None
    return f'{nx0:.1f} {ny0:.1f} {nx1 - nx0:.1f} {ny1 - ny0:.1f}'


def fit_svg(s):
    """s (one outer <svg>...</svg>) with every picture in it that cuts its content given a view box that holds it."""
    s2 = re.sub(r'&(?!amp;|lt;|gt;|quot;|apos;|#)', '&amp;', s)
    s2 = re.sub(r'\sxmlns(:\w+)?="[^"]*"', '', s2)
    s2 = re.sub(r'\s[\w-]+:[\w-]+="[^"]*"', '', s2)
    try:
        root = ET.fromstring(s2)
    except ET.ParseError:
        return s
    # the opening tags in document order, matched to the parsed <svg> elements in the same order
    opens = [m for m in re.finditer(r'<svg\b[^>]*>', s)]
    els = [e for e in root.iter() if e.tag == 'svg']
    if len(opens) != len(els): return s
    new = {}
    for i, el in enumerate(reversed(els)):                 # innermost first
        try:
            v = _fit_one(el)
        except Exception:
            v = None
        if v:
            k = len(els) - 1 - i
            el.set('viewBox', v); new[k] = v
    if not new: return s
    out, last = '', 0
    for k, m in enumerate(opens):
        if k not in new: continue
        tag = m.group(0)
        if 'viewBox=' in tag:
            t2 = re.sub(r'viewBox="[^"]*"', f'viewBox="{new[k]}"', tag)
        else:
            t2 = tag[:-1].rstrip('/') + f' viewBox="{new[k]}"' + ('/>' if tag.endswith('/>') else '>')
        out += s[last:m.start()] + t2; last = m.end()
    return out + s[last:]


def fix_strings(o):
    n = 0
    items = o.items() if isinstance(o, dict) else enumerate(o) if isinstance(o, list) else []
    for k, v in list(items):
        if isinstance(v, str):
            if '<svg' in v:
                depth, start, last, out = 0, 0, 0, ''
                for m in re.finditer(r'<svg\b|</svg>', v):
                    if m.group(0) == '</svg>':
                        depth -= 1
                        if depth == 0:
                            out += v[last:start] + fit_svg(v[start:m.end()]); last = m.end()
                    else:
                        if depth == 0: start = m.start()
                        depth += 1
                out += v[last:]
                if out != v:
                    o[k] = out; n += 1
        elif isinstance(v, (dict, list)):
            n += fix_strings(v)
    return n
