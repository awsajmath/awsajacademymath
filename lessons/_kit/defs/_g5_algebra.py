"""Shared drawings for the G5 algebra lessons (WRM Y6 Spring Block 2): big function machines students write into,
tall machines with several inputs, input / output tables. Not a lesson (the leading underscore stops auto-loading).

Every drawing that has a blank box (None) gets data-write="1" so the sheet gives it more room."""
from svg import _svg

_F = 'font-family="Andika, sans-serif"'
BLUE, RED, INK, OPFILL, ARROW = "#2f6fd0", "#d62828", "#222", "#fdeebd", "#2f6fd0"


def _w(s, blank):
    return s.replace('<svg ', '<svg data-write="1" ', 1) if blank else s


def _txt(x, y, v, fs, col=INK, weight="400"):
    return f'<text x="{x}" y="{y}" {_F} font-size="{fs}" font-weight="{weight}" fill="{col}" text-anchor="middle">{v}</text>'


def _fs(v, w, base=30):
    n = len(str(v))
    return base if n <= 3 else max(16, int(base * 3.4 / n))


def _arrow(x1, x2, y):
    return (f'<line x1="{x1}" y1="{y}" x2="{x2-10}" y2="{y}" stroke="{ARROW}" stroke-width="4"/>'
            f'<polygon points="{x2-12},{y-8} {x2},{y} {x2-12},{y+8}" fill="{ARROW}"/>')


def machine(inp, ops, out, mids=None, back=None, bw=84, bh=72, gap=40, labels=True):
    """A big function machine: input box (blue) → op boxes (yellow) → output box (red).
    None = a blank box to write in (a blank op box is white).
    mids: the number carried between op boxes (one per gap between ops): a value, None = small blank box, '' = nothing.
    back: the inverse ops, right to left (one per op; j = 0 undoes the last op): a value or None = blank red box.
    With back, the undo path is drawn as its own reversed machine under the top one (picture fixes, G5): an arrow from
    the Output box down into the red inverse box under the last op, then left through each inverse box (and the value
    box between them, when mids are given) and up into the Input box, so every arrow ends on a box."""
    ops = list(ops)
    mids_top = mids if not back else None          # with back, the carried values sit in the undo row
    top = 50 if mids_top else 24
    items = [("in", inp)] + [("op", o) for o in ops] + [("out", out)]
    gaps = [gap] * (len(items) - 1)
    if back and mids:
        for i in range(1, len(ops)):
            if mids[i - 1] != "":
                gaps[i] = max(gap, 140)              # room for the value box in the undo row
    body, x, xs = "", 4, []
    for i, (k, v) in enumerate(items):
        col = {"in": BLUE, "op": INK, "out": RED}[k]
        fill = OPFILL if (k == "op" and v is not None) else "#fff"
        body += f'<rect x="{x}" y="{top}" width="{bw}" height="{bh}" rx="5" fill="{fill}" stroke="{col}" stroke-width="2.6"/>'
        if labels and k == "in":
            body += _txt(x + bw / 2, top - 7, "Input", 16, BLUE)
        if labels and k == "out":
            body += _txt(x + bw / 2, top - 7, "Output", 16, RED)
        if v is not None:
            fs = _fs(v, bw)
            body += _txt(x + bw / 2, top + bh / 2 + fs * 0.36, v, fs)
        xs.append(x)
        x += bw
        if i < len(items) - 1:
            g = gaps[i]
            body += _arrow(x + 4, x + g - 4, top + bh / 2)
            # the number carried between two op boxes
            if mids_top and 1 <= i <= len(ops) - 1:
                m = mids_top[i - 1]
                cx = x + g / 2
                if m == "":
                    pass
                else:
                    mw, mh = 62, 36
                    body += f'<line x1="{cx}" y1="{6+mh}" x2="{cx}" y2="{top+bh/2-6}" stroke="#888" stroke-width="1.6" stroke-dasharray="4 3"/>'
                    body += f'<rect x="{cx-mw/2}" y="6" width="{mw}" height="{mh}" rx="4" fill="#fff" stroke="#666" stroke-width="1.8"/>'
                    if m is not None:
                        body += _txt(cx, 6 + mh / 2 + 8, m, 22)
            x += g
    W, H = x + 4, top + bh + 6
    if back:
        ih = bh - 10                                   # inverse box height
        yr = top + bh + 40                             # top of the undo row
        yc = yr + ih / 2                               # its middle line
        sw = 3.4

        def larrow(x1, x2):                            # red arrow from x1 leftwards to x2 (head ends on x2)
            return (f'<line x1="{x1}" y1="{yc}" x2="{x2+12}" y2="{yc}" stroke="{RED}" stroke-width="{sw}"/>'
                    f'<polygon points="{x2+13},{yc-8} {x2},{yc} {x2+13},{yc+8}" fill="{RED}"/>')

        nops = len(ops)
        for j, lab in enumerate(back):                 # j = 0 undoes the last op
            k = nops - j                               # item index of that op
            bx = xs[k]
            if lab is None:
                body += f'<rect x="{bx}" y="{yr}" width="{bw}" height="{ih}" rx="5" fill="#fff" stroke="{RED}" stroke-width="2.6"/>'
            else:
                body += (f'<rect x="{bx}" y="{yr}" width="{bw}" height="{ih}" rx="5" fill="#fdecea" stroke="{RED}" stroke-width="2.6"/>'
                         + _txt(bx + bw / 2, yc + 10, lab, _fs(lab, bw, 28), RED, "700"))
        # Output down into the row, then left into the last inverse box
        ox = xs[-1] + bw / 2
        body += (f'<path d="M{ox} {top+bh+3} V{yc} H{xs[-2]+bw+14}" fill="none" stroke="{RED}" stroke-width="{sw}"/>'
                 f'<polygon points="{xs[-2]+bw+15},{yc-8} {xs[-2]+bw+2},{yc} {xs[-2]+bw+15},{yc+8}" fill="{RED}"/>')
        # between inverse boxes (right to left), through the carried value when there is one
        for k in range(nops, 1, -1):
            xr, xl = xs[k], xs[k - 1] + bw            # left edge of the right box, right edge of the left box
            m = mids[k - 2] if mids else ""
            if m == "" or m is False:
                body += larrow(xr - 4, xl + 2)
            else:
                mw, mh = 62, 40
                cx = (xr + xl) / 2
                body += larrow(xr - 4, cx + mw / 2 + 2)
                body += f'<rect x="{cx-mw/2}" y="{yc-mh/2}" width="{mw}" height="{mh}" rx="4" fill="#fff" stroke="#666" stroke-width="1.8"/>'
                if m is not None:
                    body += _txt(cx, yc + 8, m, 22)
                body += larrow(cx - mw / 2 - 4, xl + 2)
        # out of the first inverse box, left and up into the Input box
        ix = xs[0] + bw / 2
        body += (f'<path d="M{xs[1]-4} {yc} H{ix} V{top+bh+15}" fill="none" stroke="{RED}" stroke-width="{sw}"/>'
                 f'<polygon points="{ix-8},{top+bh+15} {ix},{top+bh+2} {ix+8},{top+bh+15}" fill="{RED}"/>')
        H = yr + ih + 6
    blank = None in [inp, out] + ops or (mids and None in mids) or (back and None in back)
    return _w(_svg(W, H, body), blank)


def tall_machine(rows, ops, bw=84, bh=54, rgap=14, gap=40, opw=84):
    """Several inputs through the same machine (WRM's tall machine): rows = [(input, output)], ops = op labels.
    None = blank box. A blank op box is white (find the missing function)."""
    ops = list(ops)
    top = 24
    n = len(rows)
    Ht = n * bh + (n - 1) * rgap
    body = _txt(4 + bw / 2, top - 7, "Input", 16, BLUE)
    xin = 4
    xop0 = xin + bw + gap
    xout = xop0 + len(ops) * opw + (len(ops) - 1) * gap + gap
    body += _txt(xout + bw / 2, top - 7, "Output", 16, RED)
    for k, o in enumerate(ops):
        xo = xop0 + k * (opw + gap)
        fill = OPFILL if o is not None else "#fff"
        body += f'<rect x="{xo}" y="{top}" width="{opw}" height="{Ht}" rx="5" fill="{fill}" stroke="{INK}" stroke-width="2.6"/>'
        if o is not None:
            body += _txt(xo + opw / 2, top + Ht / 2 + 11, o, _fs(o, opw))
        if k < len(ops) - 1:
            for r in range(n):
                yc = top + r * (bh + rgap) + bh / 2
                body += _arrow(xo + opw + 4, xo + opw + gap - 4, yc)
    for r, (a, b) in enumerate(rows):
        y = top + r * (bh + rgap)
        body += f'<rect x="{xin}" y="{y}" width="{bw}" height="{bh}" rx="5" fill="#fff" stroke="{BLUE}" stroke-width="2.6"/>'
        body += f'<rect x="{xout}" y="{y}" width="{bw}" height="{bh}" rx="5" fill="#fff" stroke="{RED}" stroke-width="2.6"/>'
        if a is not None:
            body += _txt(xin + bw / 2, y + bh / 2 + 10, a, _fs(a, bw, 28))
        if b is not None:
            body += _txt(xout + bw / 2, y + bh / 2 + 10, b, _fs(b, bw, 28))
        body += _arrow(xin + bw + 4, xop0 - 4, y + bh / 2)
        body += _arrow(xop0 + len(ops) * opw + (len(ops) - 1) * gap + 4, xout - 4, y + bh / 2)
    blank = None in ops or any(None in r for r in rows)
    return _w(_svg(xout + bw + 4, top + Ht + 4, body), blank)


def io_table(ins, outs, heads=("Input", "Output"), cw=68, ch=58, hw=108):
    """A 2-row input / output table. None = a blank cell to write in."""
    n = len(ins)
    body = ""
    for r, (head, vals, col) in enumerate([(heads[0], ins, "#dbe8fb"), (heads[1], outs, "#f8d7d4")]):
        y = 4 + r * ch
        body += f'<rect x="4" y="{y}" width="{hw}" height="{ch}" fill="{col}" stroke="{INK}" stroke-width="2"/>'
        fs = 20 if len(head) <= 10 else 16
        body += _txt(4 + hw / 2, y + ch / 2 + fs * 0.36, head, fs, INK, "700")
        for i, v in enumerate(vals):
            x = 4 + hw + i * cw
            body += f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            if v is not None:
                fs = _fs(v, cw, 26)
                body += _txt(x + cw / 2, y + ch / 2 + fs * 0.36, v, fs)
    blank = None in list(ins) + list(outs)
    return _w(_svg(4 + hw + n * cw + 4, 4 + 2 * ch + 4, body), blank)


def label(text, w=None, fs=20, bold=True):
    """a short caption as an svg (for stacking under or over a machine)."""
    w = w or max(60, len(text) * fs * 0.52)
    return _svg(w, fs + 10, _txt(w / 2, fs + 2, text, fs, INK, "700" if bold else "400"))


def speech2(name, words, w=250, fs=18):
    """a speech bubble with a name (bigger text than svg.speech)."""
    lines = words.split("|")
    h = 30 + (fs + 6) * len(lines)
    body = f'<rect x="3" y="3" width="{w}" height="{h}" rx="14" fill="#fff" stroke="{BLUE}" stroke-width="2.2"/>'
    body += f'<text x="16" y="{fs+10}" {_F} font-weight="700" font-size="{fs}">{name}:</text>'
    for i, ln in enumerate(lines):
        body += f'<text x="16" y="{fs+10+(i+1)*(fs+6)}" {_F} font-size="{fs}">{ln}</text>'
    return _svg(w + 6, h + 6, body)


def vstack(*svgs, gap=20, center=True):
    """stack drawings top to bottom with <g> groups (not nested <svg>), so the sheet's picture CSS
    does not shrink the inner drawings. Keeps data-write if any part has it."""
    import re
    parts, y, W, items = "", 0, 0, []
    for s in svgs:
        w = float(re.search(r'width="([\d.]+)"', s).group(1)); h = float(re.search(r'height="([\d.]+)"', s).group(1))
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s)
        items.append((w, h, inner)); W = max(W, w)
    for w, h, inner in items:
        x = (W - w) / 2 if center else 0
        parts += f'<g transform="translate({x},{y})">{inner}</g>'
        y += h + gap
    return _w(_svg(W, y - gap, parts), any('data-write' in s for s in svgs))


def hstack(*svgs, gap=40):
    """drawings side by side with <g> groups (not nested <svg>). Keeps data-write if any part has it."""
    import re
    parts, x, H, items = "", 0, 0, []
    for s in svgs:
        w = float(re.search(r'width="([\d.]+)"', s).group(1)); h = float(re.search(r'height="([\d.]+)"', s).group(1))
        items.append((w, h, re.sub(r'^<svg[^>]*>|</svg>$', '', s))); H = max(H, h)
    for w, h, inner in items:
        parts += f'<g transform="translate({x},{(H - h) / 2})">{inner}</g>'
        x += w + gap
    return _w(_svg(x - gap, H, parts), any('data-write' in s for s in svgs))
