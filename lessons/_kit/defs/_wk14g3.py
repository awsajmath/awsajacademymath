"""Shared helpers for builder wk14g3 (G3 W14 rounding to 1,000, add and subtract 1s/10s/100s/1,000s, G3 W10 convert
improper fractions to mixed numbers). Not a lesson file (leading underscore)."""
import wordbank as W
from lessons import _gd
from defs._cc_b5 import P
from defs._g3_place_value import fmt


def ar_line(terms):
    """'Arabic: round تقريب (taqrib), thousand ألف (alf).' from the word bank (key words only)."""
    out = []
    for t in terms:
        a, tr = W.ar(t), W.translit(t)
        if a:
            out.append(f"{t} {a} ({tr})")
    return "Arabic: " + ", ".join(out) + "."


def Q(intro, point, steps, say, student, ell, tier2, watch, tools, words=(), tell=None, **kw):
    """P(...) with the Arabic key words taken from the word bank."""
    ell = ell.rstrip(".") + ". " + ar_line(words)
    return P(intro, point, steps, say, student, ell, tier2, watch, tools, tell=tell, **kw)


def learn_note2(words, point, say, student, tier2, watch, terms):
    ell = "Say each word. Students repeat. Point to the picture. " + ar_line(terms)
    return _gd(intro=f"In this part we learn 3 words: {', '.join(words)}.", point=point,
               steps=["Say each word. Students repeat it.", "Point to the picture for each word.", "Read the rule together.",
                      "Say the stem: choral, partner, alone."],
               say=say, student=student, ell=ell, tier2=tier2, watch=watch)


def frame(t):
    return f'<p class="frame">{t}</p>'


def NLT(lo, hi, val=None, step=100, ask=False, answer=None):
    """numberline tool set up for a rounding line lo..hi."""
    d = {"k": "numberline", "from": lo, "to": hi, "step": step, "labels": [lo, (lo + hi) // 2, hi]}
    if val is not None:
        d["marks"] = [{"at": val, "show": "?"}] if ask else [val]
    if answer is not None:
        d["answer"] = answer
    return d


def PVT(n, show=None):
    d = {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": fmt(n)}
    if show:
        d["show"] = show
    return d


def pvbig(th, h, t, o, cw=112, r=23, per=2, rows=None):
    """a Th | H | T | O chart with big labelled place value counters, 2 per row in each column (fills a half cell)."""
    from defs._g3_place_value import _counter, HEAD, NAMES, F
    from svg import _svg
    hh = 40
    rows = rows or max(1, -(-max(th, h, t, o) // per))
    dd = 2 * r + 8
    bh = rows * dd + 14
    b = ""
    for i, ((k, name), n) in enumerate(zip(NAMES, (th, h, t, o))):
        x = 2 + i * cw
        b += (f'<rect x="{x}" y="2" width="{cw}" height="{hh}" fill="{HEAD[k]}" stroke="#222" stroke-width="1.6"/>'
              f'<text x="{x+cw/2}" y="{2+hh/2+7}" {F} font-size="{20 if len(name) < 9 else 19}" text-anchor="middle">{name}</text>'
              f'<rect x="{x}" y="{2+hh}" width="{cw}" height="{bh}" fill="white" stroke="#222" stroke-width="1.6"/>')
        for j in range(n):
            cx = x + cw / 2 + ((j % per) - (per - 1) / 2) * dd
            cy = 2 + hh + 7 + r + 4 + (j // per) * dd
            b += _counter(round(cx, 1), round(cy, 1), r, k)
    return _svg(4 + 4 * cw, 4 + hh + bh, b)


def fcount(n, d, ring=False, r=24, gap=6, ggap=22, maxw=660, fill="#f6c343", write=False):
    """n counters, each labelled 1/d (one unit fraction each). ring=True: every full group of d counters sits in a
    purple rounded frame (1 whole), the parts remaining stand apart. ring=False: one even row (or rows) to circle."""
    from svg import _svg
    F = 'font-family="Andika, sans-serif"'
    dd = 2 * r + gap

    def coin(cx, cy):
        return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="#222" stroke-width="1.8"/>'
                f'<text x="{cx:.1f}" y="{cy - 3:.1f}" {F} font-size="{r * .62:.1f}" font-weight="700" text-anchor="middle">1</text>'
                f'<line x1="{cx - r * .38:.1f}" y1="{cy + 1:.1f}" x2="{cx + r * .38:.1f}" y2="{cy + 1:.1f}" stroke="#222" stroke-width="1.6"/>'
                f'<text x="{cx:.1f}" y="{cy + r * .66:.1f}" {F} font-size="{r * .62:.1f}" font-weight="700" text-anchor="middle">{d}</text>')
    b = ""
    if not ring:
        per = max(1, min(n, int((maxw - 8) // dd)))
        rows = -(-n // per)
        for i in range(n):
            b += coin(6 + r + (i % per) * dd, 6 + r + (i // per) * dd)
        s = _svg(round(12 + per * dd - gap), round(12 + rows * dd - gap), b)
        return s.replace('<svg ', '<svg data-write="1" ', 1) if write else s
    groups = [d] * (n // d) + ([n % d] if n % d else [])
    x, y, H, W = 8, 8, 0, 0
    pad = 7
    for gi, k in enumerate(groups):
        gw = k * dd - gap + 2 * pad
        if x + gw > maxw and x > 8:
            x, y = 8, y + 2 * r + 2 * pad + 14
        full = k == d
        if full:
            b += f'<rect x="{x}" y="{y}" width="{gw}" height="{2 * r + 2 * pad}" rx="{r}" fill="none" stroke="#7b3fa0" stroke-width="3.2"/>'
        for j in range(k):
            b += coin(x + pad + r + j * dd, y + pad + r)
        W = max(W, x + gw)
        x += gw + ggap
    H = y + 2 * r + 2 * pad
    return _svg(round(W + 8), round(H + 8), b)
