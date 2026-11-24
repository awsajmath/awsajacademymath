"""Shared helpers for builder b015's G5 W15 lessons (WRM Y6 Autumn Block 3, Fractions A, Steps 6 to 8):
add and subtract any two fractions, add mixed numbers, subtract mixed numbers.
Not a lesson (the leading underscore keeps it from auto-loading). Builds on defs/_wk14g5.py, defs/_wk14g4.py,
defs/_g4_fractions_b.py and defs/_cc_b5.py (imported, never edited).
New here: a part-whole bar with fraction labels, mixed-number bars with crossed-out parts, 3-line working
(wholes, fractions, total), and Arabic key words for this set."""
import svg
from lessons import BOX, SBOX, choices, _gd  # noqa: F401
from defs._wk14g5 import (xeq, fbars, R, col, row, bubble, coord, machine, factors, FB, FL, NL, MC,  # noqa: F401
                          C1, C2, C3, C4, C5)
from defs._wk14g4 import M, MIX, AR2  # noqa: F401
from defs._g4_fractions import _tok, _tok_w
from defs._cc_b5 import P as _P, guide, finish5, warm_note, T, INK  # noqa: F401
from defs._g2_mult import frame, vis  # noqa: F401
import wordbank as W

# Arabic key words (key words only). From the word bank where it has them.
AR = dict(AR2)
for _t in ["common multiple", "multiple", "difference", "simplify", "equivalent fractions", "sum"]:
    if W.ar(_t):
        AR[_t] = f"{W.ar(_t)} ({W.translit(_t)})"


def P(intro, point, steps, say, student, ell, tier2, watch, tools, ar=(), tell=None, **kw):
    """_cc_b5.P with this set's Arabic list."""
    if ar:
        ell = ell.rstrip(".") + ". Arabic: " + ", ".join(f"{w} {AR[w]}" for w in ar) + "."
    return _P(intro, point, steps, say, student, ell, tier2, watch, tools, tell=tell, **kw)


def learn_note(words, point, say, student, tier2, watch, ar=()):
    ell = "Say each word. Students repeat. Point to the picture."
    if ar:
        ell += " Arabic: " + ", ".join(f"{w} {AR[w]}" for w in ar) + "."
    return _gd(intro=f"In this part we learn 3 words: {', '.join(words)}.", point=point,
               steps=["Say each word. Students repeat it.", "Point to the picture for each word.", "Read the rule together.",
                      "Say the stem: choral, partner, alone."],
               say=say, student=student, ell=ell, tier2=tier2, watch=watch)


# ---------------------------------------------------------------- pictures
def E(*items, fs=40, gap=10):
    """one equation row (None in a token = a box to write in)."""
    return xeq(list(items), fs=fs, gap=gap)


def lines(*rows, fs=40, gap=8):
    """working on several lines, one equation row each, stacked and centered."""
    return col(*[xeq(list(r), fs=fs, gap=gap) for r in rows], gap=gap)


def mbar(w, n, d, cross=0, fill=C1, unit=150, h=46, fs=28, lab=True):
    """a mixed number w n/d as w full bars and 1 part-shaded bar, in d-ths; cross = the last parts crossed out."""
    k = w * d + n
    nb = w + (1 if n else 0)
    r = R(d, k, fill=fill, nb=nb, cross=cross, lab=("m", w, n, d) if lab else None)
    return fbars([r], unit=unit, h=h, fs=fs, bgap=12, label=lab)


def mult_lists(a, b, n=5, ring=None, fs=28):
    """'Multiples of a: ...' and 'Multiples of b: ...', the first n multiples each; ring = the common one to circle."""
    rg = (ring,) if ring else ()
    return factors([(a, [a * i for i in range(1, n + 1)]), (b, [b * i for i in range(1, n + 1)])], fs=fs, ring=rg,
                   word="Multiples")


def pwbar(whole, parts, W_=560, h=64, fs=30, fills=(C1, C2, C3)):
    """A bar model: the whole on top, the parts below with widths in proportion. Labels are (n, d) fractions,
    (None, None) for a write-in fraction, or '?'. whole/parts values for the widths come from vals."""
    body = ""
    x0, y0 = 8, 8
    body += f'<rect x="{x0}" y="{y0}" width="{W_}" height="{h}" fill="#fefefe" stroke="{INK}" stroke-width="2.6"/>'
    body += _lab(x0 + W_ / 2, y0 + h / 2, whole, fs)
    tot = sum(v for v, _ in parts)
    x = x0
    y1 = y0 + h + 10
    for i, (v, lab) in enumerate(parts):
        pw = W_ * v / tot
        fill = fills[i % len(fills)] if lab is not None and lab != "?" and None not in (lab if isinstance(lab, tuple) else ()) else "#fefefe"
        body += f'<rect x="{x:.1f}" y="{y1}" width="{pw:.1f}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="2.6"/>'
        body += _lab(x + pw / 2, y1 + h / 2, lab, fs)
        x += pw
    s = svg._svg(W_ + 16, y1 + h + 8, body)
    write = any(isinstance(l, tuple) and None in l for l in [whole] + [p[1] for p in parts])
    return s.replace('<svg ', '<svg data-write="1" ', 1) if write else s


def _lab(cx, cy, lab, fs):
    if isinstance(lab, tuple):
        tw = _tok_w(lab, fs)
        return _tok(cx - tw / 2, cy, lab, fs)
    return f'<text x="{cx:.1f}" y="{cy + fs * 0.4:.1f}" font-family="Andika, sans-serif" font-size="{fs + 6}" font-weight="700" text-anchor="middle">{lab}</text>'


def pw(a, b, D, fs=38, unit=None, given_d=True, exch=False, total=True, op="+"):
    """Partition working for a + b (a, b = (w, n, d) mixed numbers), fractions in D-ths:
    line 1 the wholes, line 2 the fractions (a fraction already in D-ths is printed; exch adds '= mixed number'),
    line 3 the total as a mixed number. given_d=False leaves the denominators blank too."""
    (w1, n1, d1), (w2, n2, d2) = a, b
    dd = D if given_d else None
    f1 = (n1, d1) if d1 == D else (None, dd)
    f2 = (n2, d2) if d2 == D else (None, dd)
    rows = [[str(w1), op, str(w2), "=", "box"], [f1, op, f2, "=", (None, dd)]] + ([["=", ("m", None, None, dd)]] if exch else [])
    if total == "full":
        rows.append([M(w1, n1, d1), op, M(w2, n2, d2), "=", ("m", None, None, dd)] + ([unit] if unit else []))
    elif total:
        rows.append([total if isinstance(total, str) else ("Total:" if op == "+" else "Answer:"), ("m", None, None, dd)] + ([unit] if unit else []))
    return lines(*rows, fs=fs)


def PWT(whole, parts):
    return {"k": "partwhole", "whole": whole, "parts": list(parts)}
