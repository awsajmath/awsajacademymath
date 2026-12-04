"""Object pictures redrawn in pictures2 (Nov 2026) for the kinds round 1 kept as weak: pen, crayon, bun, clap.
Same flat look as the other pictures (dark outline, a few clear parts). Pen and crayon keep the colour asked for, so
"colour the red crayon" still works. Each fits the frame of the drawing it replaces, so nothing on the page moves.

    pen(cx, cy, h, c), crayon(cx, cy, h, c)  upright, from about cy - 0.8h to cy + 0.9h (the _k_w13 frame)
    bun(cx, cy, h, c)                        a currant bun with a cherry on the top, about 1.8h wide (the _pk_a frame)
    clap(cx, cy, h)                          two hands clapping, with motion lines (the _pk_b2 frame)"""
INK = '#222'
K = f'stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"'


def _shade(c, k):
    """c darker (k < 1) or lighter towards white (k > 1)"""
    c = c.lstrip('#')
    if len(c) == 3:
        c = ''.join(ch * 2 for ch in c)
    r, g, b = (int(c[i:i + 2], 16) for i in (0, 2, 4))
    f = (lambda v: round(v * k)) if k < 1 else (lambda v: round(v + (255 - v) * (k - 1)))
    return '#%02x%02x%02x' % tuple(max(0, min(255, f(v))) for v in (r, g, b))


def pen(cx, cy, h, c='#2f6fd1'):
    w = h * 0.3
    top, bot = cy - h * 0.82, cy + h * 0.42                 # the barrel; the nib below it to cy + 0.9h
    return (f'<rect x="{cx - w / 2:.1f}" y="{top:.1f}" width="{w:.1f}" height="{bot - top:.1f}" rx="{w * 0.35:.1f}" fill="{c}" {K}/>'
            f'<rect x="{cx - w / 2:.1f}" y="{top:.1f}" width="{w:.1f}" height="{h * 0.5:.1f}" rx="{w * 0.35:.1f}" fill="{_shade(c, 0.75)}" {K}/>'
            f'<rect x="{cx + w * 0.18:.1f}" y="{top + h * 0.06:.1f}" width="{w * 0.16:.1f}" height="{h * 0.5:.1f}" rx="{w * 0.08:.1f}" fill="#c9ced6" {K}/>'
            f'<rect x="{cx - w / 2:.1f}" y="{bot - h * 0.2:.1f}" width="{w:.1f}" height="{h * 0.2:.1f}" fill="#dfe3e8" {K}/>'
            f'<polygon points="{cx - w / 2:.1f},{bot:.1f} {cx + w / 2:.1f},{bot:.1f} {cx:.1f},{cy + h * 0.9:.1f}" fill="#c9ced6" {K}/>'
            f'<polygon points="{cx - w * 0.17:.1f},{cy + h * 0.74:.1f} {cx + w * 0.17:.1f},{cy + h * 0.74:.1f} {cx:.1f},{cy + h * 0.9:.1f}" fill="{c}" {K}/>')


def crayon(cx, cy, h, c='#d62828'):
    w = h * 0.4
    top, bot = cy - h * 0.75, cy + h * 0.45
    dk = _shade(c, 0.72)
    return (f'<rect x="{cx - w / 2:.1f}" y="{top:.1f}" width="{w:.1f}" height="{bot - top:.1f}" rx="{w * 0.12:.1f}" fill="{c}" {K}/>'
            f'<rect x="{cx - w / 2:.1f}" y="{top + h * 0.2:.1f}" width="{w:.1f}" height="{h * 0.72:.1f}" fill="{_shade(c, 1.45)}" {K}/>'
            f'<rect x="{cx - w / 2:.1f}" y="{top + h * 0.27:.1f}" width="{w:.1f}" height="{h * 0.08:.1f}" fill="{dk}"/>'
            f'<rect x="{cx - w / 2:.1f}" y="{top + h * 0.77:.1f}" width="{w:.1f}" height="{h * 0.08:.1f}" fill="{dk}"/>'
            f'<path d="M{cx - w * 0.3:.1f},{top + h * 0.55:.1f} q{w * 0.15:.1f},{-h * 0.08:.1f} {w * 0.3:.1f},0 t{w * 0.3:.1f},0" fill="none" stroke="{dk}" stroke-width="{max(1.2, h * 0.04):.1f}"/>'
            f'<polygon points="{cx - w / 2:.1f},{bot:.1f} {cx + w / 2:.1f},{bot:.1f} {cx + w * 0.16:.1f},{cy + h * 0.88:.1f} {cx - w * 0.16:.1f},{cy + h * 0.88:.1f}" fill="{c}" {K}/>')


def bun(cx, cy, h, c='#e3a957'):
    """a currant bun with a cherry on the top (the WRM 'Five Currant Buns' picture): a domed bun with currants,
    white icing over the top and a red cherry"""
    x0, x1, yb = cx - h * 0.88, cx + h * 0.88, cy + h * 0.55
    dome = f'M{x0:.1f},{yb:.1f} C{x0 - h * 0.05:.1f},{cy - h * 0.62:.1f} {x1 + h * 0.05:.1f},{cy - h * 0.62:.1f} {x1:.1f},{yb:.1f} Z'
    cur = ''.join(f'<ellipse cx="{cx + dx * h:.1f}" cy="{cy + dy * h:.1f}" rx="{h * 0.075:.1f}" ry="{h * 0.055:.1f}" fill="#5a2d14"/>'
                  for dx, dy in ((-0.55, 0.3), (-0.2, 0.38), (0.2, 0.32), (0.55, 0.36), (0.0, 0.18), (-0.38, 0.15), (0.4, 0.14)))
    # icing: a wavy white cap over the top of the dome
    ic = (f'M{cx - h * 0.66:.1f},{cy - h * 0.02:.1f} C{cx - h * 0.62:.1f},{cy - h * 0.42:.1f} {cx + h * 0.62:.1f},{cy - h * 0.42:.1f} {cx + h * 0.66:.1f},{cy - h * 0.02:.1f}'
          f' Q{cx + h * 0.5:.1f},{cy + h * 0.12:.1f} {cx + h * 0.36:.1f},{cy - h * 0.02:.1f} Q{cx + h * 0.2:.1f},{cy + h * 0.1:.1f} {cx:.1f},{cy - h * 0.02:.1f}'
          f' Q{cx - h * 0.2:.1f},{cy + h * 0.1:.1f} {cx - h * 0.36:.1f},{cy - h * 0.02:.1f} Q{cx - h * 0.5:.1f},{cy + h * 0.12:.1f} {cx - h * 0.66:.1f},{cy - h * 0.02:.1f} Z')
    return (f'<path d="{dome}" fill="{c}" {K}/>' + cur +
            f'<path d="{ic}" fill="white" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/>'
            f'<path d="M{cx:.1f},{cy - h * 0.42:.1f} q{h * 0.05:.1f},{-h * 0.22:.1f} {h * 0.2:.1f},{-h * 0.3:.1f}" fill="none" stroke="#3f7a2a" stroke-width="{max(1.2, h * 0.05):.1f}" stroke-linecap="round"/>'
            f'<circle cx="{cx:.1f}" cy="{cy - h * 0.36:.1f}" r="{h * 0.15:.1f}" fill="#d62828" {K}/>'
            f'<circle cx="{cx - h * 0.05:.1f}" cy="{cy - h * 0.41:.1f}" r="{h * 0.04:.1f}" fill="white" opacity="0.8"/>')


def clap(cx, cy, h):
    """two open hands meeting (palms together, fingers up), with motion lines"""
    skin = '#f2c9a0'
    out = ''
    for sgn in (-1, 1):
        # one hand drawn upright at the origin, then leaned toward the other
        g = f'<rect x="{-h * 0.2:.1f}" y="{-h * 0.05:.1f}" width="{h * 0.4:.1f}" height="{h * 0.5:.1f}" rx="{h * 0.14:.1f}" fill="{skin}" {K}/>'
        for i in range(4):
            fx = -h * 0.2 + i * h * 0.1 + h * 0.005
            fl = h * (0.32, 0.4, 0.38, 0.3)[i]
            g += f'<rect x="{fx:.1f}" y="{-fl:.1f}" width="{h * 0.09:.1f}" height="{fl + h * 0.12:.1f}" rx="{h * 0.045:.1f}" fill="{skin}" {K}/>'
        g += f'<rect x="{-h * 0.2:.1f}" y="{-h * 0.02:.1f}" width="{h * 0.4:.1f}" height="{h * 0.12:.1f}" fill="{skin}"/>'   # fingers into palm
        tx = h * 0.2 if sgn < 0 else -h * 0.2                     # the thumb on the outer side
        g += f'<ellipse cx="{-tx * 1.05:.1f}" cy="{h * 0.18:.1f}" rx="{h * 0.07:.1f}" ry="{h * 0.18:.1f}" fill="{skin}" {K} transform="rotate({sgn * 30} {-tx * 1.05:.1f} {h * 0.18:.1f})"/>'
        g += f'<rect x="{-h * 0.16:.1f}" y="{h * 0.45:.1f}" width="{h * 0.32:.1f}" height="{h * 0.16:.1f}" rx="{h * 0.04:.1f}" fill="#4f8fd6" {K}/>'  # sleeve
        out += f'<g transform="translate({cx + sgn * h * 0.24:.1f} {cy + h * 0.05:.1f}) rotate({-sgn * 22})">{g}</g>'
        out += "".join(f'<line x1="{cx + sgn * h * 0.62:.1f}" y1="{cy - h * 0.5 + i * h * 0.3:.1f}" x2="{cx + sgn * h * 0.88:.1f}" y2="{cy - h * 0.6 + i * h * 0.3:.1f}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>' for i in range(3))
    return out
