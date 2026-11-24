"""Shared helpers for the G4 W15 fraction-subtraction lessons (WRM Y5 Autumn Block 4 Steps 14 to 17):
Subtract fractions, Subtract from a mixed number, Subtract from a mixed number - breaking the whole,
Subtract two mixed numbers.
Not a lesson (the leading underscore keeps it from auto-loading). Builds on defs/_wk14g4.py (equation rows, fraction
bars, tool setups, mixed number tokens) and defs/_cc_b5.py (teacher wording P, guide, finish5, warm_note).
Pictures: stacked bars for a mixed number (whole bars over a fraction bar, red cross-outs, a whole bar split into
equal parts for an exchange) and write-in working rows with a minus sign."""
import re
import svg
from lessons import BOX, SBOX, _gd, choices  # noqa: F401
from defs._wk14g4 import (xeq, fbars, R, cards2, bubble, row, col, C1, C2, C3, C4, C5, AR2, guide, finish5, warm_note,  # noqa: F401
                          rect_sides, frame, vis, T, INK, M, MIX, NAME, mx, as_mixed, FB, FL, NL, PW)
from defs._cc_b5 import P as _P
import wordbank as W

RED = "#C0392B"

# Arabic key words: the batch list plus "difference" (word bank). "exchange" and "common denominator" come from AR2.
AR3 = dict(AR2)
for _t in ["difference", "subtract", "left"]:
    if W.ar(_t):
        AR3[_t] = f"{W.ar(_t)} ({W.translit(_t)})"


def _arabic(ar):
    return "Arabic: " + ", ".join(f"{w} {AR3[w]}" for w in ar) + "."


def P(intro, point, steps, say, student, ell, tier2, watch, tools, ar=(), tell=None, **kw):
    """_cc_b5.P with this batch's Arabic list."""
    if ar:
        ell = ell.rstrip(".") + ". " + _arabic(ar)
    return _P(intro, point, steps, say, student, ell, tier2, watch, tools, tell=tell, **kw)


def learn_note(words, point, say, student, tier2, watch, ar=()):
    ell = "Say each word. Students repeat. Point to the picture."
    if ar:
        ell += " " + _arabic(ar)
    return _gd(intro=f"In this part we learn 3 words: {', '.join(words)}.", point=point,
               steps=["Say each word. Students repeat it.", "Point to the picture for each word.", "Read the rule together.",
                      "Say the stem: choral, partner, alone."],
               say=say, student=student, ell=ell, tier2=tier2, watch=watch)


def BM(a_lab, a, b_lab, b, unit=""):
    """bar model tool: compare two amounts, the difference is '?'."""
    d = {"k": "barmodel", "mode": "compare", "bars": [{"label": a_lab, "value": a}, {"label": b_lab, "value": b}], "diff": "?"}
    if unit:
        d["unit"] = unit
    return d


MC = lambda c: {"k": "multchart", "col": c}


# ---------------------------------------------------------------- pictures
def stack(w, n, d, cross_whole=0, cross=0, broke=False, dash=False, unit=420, h=42, gap=12, color=C1, write=False, labels=True):
    """A mixed number w n/d as bars one under another (WRM style): w whole bars, then 1 bar in d parts with n shaded.
    cross_whole: cross out that many whole bars (from the bottom whole bar up).
    broke: the last whole bar is split into d equal parts (an exchange); dash: every whole bar shows its d parts.
    cross: parts to cross out, first the shaded parts of the fraction bar (right to left), then parts of the split
    whole bar (right to left). labels: '1' at the left of each whole bar and n/d at the left of the fraction bar."""
    lw = 70 if labels else 0
    body = ""
    rows = w + (1 if (n or broke or cross) else 0)
    cw = unit / d
    left = cross
    # fraction bar first (crossing order), drawn last in position
    fr_cross = min(n, left)
    left -= fr_cross
    for i in range(rows):
        y = 6 + i * (h + gap)
        x0 = lw + 6
        is_whole = i < w
        if is_whole:
            split = dash or (broke and i == w - 1)
            if split:
                for j in range(d):
                    body += f'<rect x="{x0 + j * cw:.1f}" y="{y}" width="{cw:.1f}" height="{h}" fill="{color}" stroke="#222" stroke-width="{2 if broke and i == w - 1 else 1.2}"/>'
                if broke and i == w - 1 and left:
                    for j in range(d - left, d):
                        body += (f'<line x1="{x0 + j * cw + 4:.1f}" y1="{y + h - 4}" x2="{x0 + (j + 1) * cw - 4:.1f}" y2="{y + 4}" '
                                 f'stroke="{RED}" stroke-width="3.5" stroke-linecap="round"/>')
            else:
                body += f'<rect x="{x0}" y="{y}" width="{unit}" height="{h}" fill="{color}" stroke="#222" stroke-width="2"/>'
            body += f'<rect x="{x0}" y="{y}" width="{unit}" height="{h}" fill="none" stroke="#222" stroke-width="3"/>'
            if i >= w - cross_whole:
                body += f'<line x1="{x0 + 6}" y1="{y + h - 6}" x2="{x0 + unit - 6}" y2="{y + 6}" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>'
            if labels:
                body += T(lw / 2, y + h / 2 + 11, "1", 30, "700")
        else:
            for j in range(d):
                fill = color if j < n else "white"
                body += f'<rect x="{x0 + j * cw:.1f}" y="{y}" width="{cw:.1f}" height="{h}" fill="{fill}" stroke="#222" stroke-width="2"/>'
            for j in range(n - fr_cross, n):
                body += (f'<line x1="{x0 + j * cw + 4:.1f}" y1="{y + h - 4}" x2="{x0 + (j + 1) * cw - 4:.1f}" y2="{y + 4}" '
                         f'stroke="{RED}" stroke-width="3.5" stroke-linecap="round"/>')
            body += f'<rect x="{x0}" y="{y}" width="{unit}" height="{h}" fill="none" stroke="#222" stroke-width="3"/>'
            if labels and n:
                body += _flab(lw / 2, y + h / 2, n, d)
    s = svg._svg(round(lw + unit + 12), round(12 + rows * (h + gap) - gap), body)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if write else s


def _flab(cx, cy, n, d, fs=22):
    return (f'<text x="{cx}" y="{cy - 4}" font-family="Andika, sans-serif" font-size="{fs}" font-weight="700" text-anchor="middle">{n}</text>'
            f'<line x1="{cx - 14}" y1="{cy}" x2="{cx + 14}" y2="{cy}" stroke="#222" stroke-width="2"/>'
            f'<text x="{cx}" y="{cy + fs}" font-family="Andika, sans-serif" font-size="{fs}" font-weight="700" text-anchor="middle">{d}</text>')


def line2(a, D, unit=380, h=44, fs=30):
    """Two bars of the same length lined up: a = (n, d) shaded, under it an empty bar in D parts to shade (write-in)."""
    return fbars([R(a[1], a[0], fill=C1, lab=a), R(D, 0, lab=None)], unit=unit, h=h, fs=fs, gap=14, write=True)


def fline(lo, d, w=520, fs=26, mark=None, label_all=False):
    """A number line from the whole number lo to lo + 1 in steps of 1/d. Whole numbers labeled; mark = step to dot.
    label_all: label every step as a fraction (only when lo = 0)."""
    x0, x1, y = 30, 30 + w, 40
    step = w / d
    body = f'<line x1="{x0 - 12}" y1="{y}" x2="{x1 + 12}" y2="{y}" stroke="#222" stroke-width="3"/>'
    from defs.g4_recognise_equivalent_fractions import _frac
    for i in range(d + 1):
        x = x0 + i * step
        whole = i in (0, d)
        body += f'<line x1="{x:.1f}" y1="{y - (16 if whole else 11)}" x2="{x:.1f}" y2="{y + (16 if whole else 11)}" stroke="#222" stroke-width="{3 if whole else 2.2}"/>'
        if whole:
            body += f'<text x="{x:.1f}" y="{y + 24 + fs:.1f}" font-family="Andika, sans-serif" font-size="{fs + 4}" font-weight="700" text-anchor="middle">{lo + i // d}</text>'
        elif label_all:
            body += _frac(x, y + 22 + fs * 1.1, i, d, fs)
    if mark is not None:
        x = x0 + mark * step
        body += f'<circle cx="{x:.1f}" cy="{y}" r="9" fill="#f6b26b" stroke="#222" stroke-width="1.5"/>'
    return svg._svg(x1 + 32, round(y + 22 + fs * 2.4 + 8), body)


# ---------------------------------------------------------------- working rows (write-in boxes)
def E(*items, fs=44, gap=10):
    return xeq(list(items), fs=fs, gap=gap)


def sw2(a, b, conv, ans_d, fs=46, unit=None, full=False):
    """Working for a − b: 'conv − conv = __/ans_d' (conv uses None for a write-in). full: line 1 'a − b =' above it."""
    l2 = [conv[0], "−", conv[1], "=", (None, ans_d)] + ([unit] if unit else [])
    if not full:
        return xeq(l2, fs=fs)
    return col(xeq([a, "−", b, "="], fs=fs, write=False), xeq(l2, fs=fs), gap=0)


def sw1(a, b, conv, D, fs=44, unit=None):
    """One-line working for a wide cell: 'a − b = conv − conv = __/D'."""
    return xeq([a, "−", b, "=", conv[0], "−", conv[1], "=", (None, D)] + ([unit] if unit else []), fs=fs, gap=10)


def mf2(w, a, b, fs=46, unit=None):
    """Working for a mixed number w a minus a fraction b, no exchange (the problem is in the prompt): one line
    'w a' − b' = __ __/D' where a converted numerator is a write-in box."""
    (n, d), (m, D) = a, b
    big = max(d, D)
    first = ("m", w, None, big) if d < big else M(w, n, d)
    second = (None, big) if D < big else (m, D)
    return xeq([first, "−", second, "=", MIX(big)] + ([unit] if unit else []), fs=fs, gap=10)


def brk(w, a, b, fs=44, unit=None):
    """Working for a mixed number w a minus a fraction b WITH an exchange of 1 whole (the problem is in the prompt):
    (if the denominators differ) line '= w __/D − __/D' (convert), then '= __ __/D − b'' (exchange 1 whole),
    then '= __ __/D' (the answer)."""
    (n, d), (m, D) = a, b
    big = max(d, D)
    bb = (None, big) if D < big else (m, D)
    lines = []
    if d != D:
        lines.append(["=", ("m", w, None, big) if d < big else M(w, n, d), "−", bb])
    lines.append(["=", ("m", None, None, big) if w > 1 else (None, big), "−", bb])
    lines.append(["=", MIX(big) if w > 1 else (None, big)] + ([unit] if unit else []))
    return col(*[xeq(l, fs=fs, gap=8) for l in lines], gap=0)


def mm3(a, b, D, fs=44, unit=None):
    """3-line partition working for two mixed numbers a − b (no exchange): whole numbers, fractions (in D-ths), answer."""
    (w1, n1, d1), (w2, n2, d2) = a, b
    l1 = [str(w1), "−", str(w2), "=", "box"]
    l2 = [(n1, d1) if d1 == D else (None, D), "−", (n2, d2) if d2 == D else (None, D), "=", (None, D)]
    l3 = ["=", MIX(D)] + ([unit] if unit else [])
    return col(E(*l1, fs=fs, gap=8), E(*l2, fs=fs, gap=8), E(*l3, fs=fs, gap=8), gap=0)


def mm4(a, b, D, fs=44, unit=None, wholes=False):
    """Working for two mixed numbers a − b WITH an exchange: line 1 '= __ __/D − w2 __/D' (convert, and exchange 1
    whole in the first number), (wholes=True: a whole-number line), the fractions, the answer."""
    (w1, n1, d1), (w2, n2, d2) = a, b
    m2 = None if d2 != D else n2
    l1 = ["=", ("m", None, None, D), "−", ("m", w2, m2, D)]
    l2 = ["box", "−", str(w2), "=", "box"]
    l3 = [(None, D), "−", (m2, D), "=", (None, D)]
    l4 = ["=", MIX(D)] + ([unit] if unit else [])
    if not wholes:
        return col(E(*l1, fs=fs, gap=8), E(*l3, fs=fs, gap=8), E(*l4, fs=fs, gap=8), gap=0)
    return col(E(*l1, fs=fs, gap=8), E(*l2, fs=fs, gap=8), E(*l3, fs=fs, gap=8), E(*l4, fs=fs, gap=8), gap=0)


def grid_rect(c, r, s=34):
    """a c by r rectangle of unit squares (area by counting)."""
    b = ""
    for i in range(c):
        for j in range(r):
            b += f'<rect x="{6 + i * s}" y="{6 + j * s}" width="{s}" height="{s}" fill="#cdeac0" stroke="{INK}" stroke-width="1.6"/>'
    b += f'<rect x="6" y="6" width="{c * s}" height="{r * s}" fill="none" stroke="{INK}" stroke-width="3"/>'
    return svg._svg(c * s + 12, r * s + 12, b)


# ---------------------------------------------------------------- teacher wording builders
def _nm(d):
    return NAME.get(d, f"{d}ths")


def fsub_note(a, b, intro=None, star="", tell=None, tools=None, watch=None, tier2=None, ar=("denominator", "common denominator"),
              unit="", **kw):
    """Teacher wording for a − b where one denominator is a multiple of the other: convert one fraction, then subtract
    the numerators; the denominator stays."""
    (n, d), (m, D) = a, b
    big = max(d, D)
    na, nb = n * big // d, m * big // D
    r = na - nb
    steps = [f"Look at the denominators: {d} and {D}."]
    if d != D:
        cn, cd = (n, d) if d < D else (m, D)
        k = big // cd
        steps.append(f"Multiply the numerator and denominator by {k}: {cn}/{cd} = {cn * k}/{big}.")
    steps += [f"Subtract the numerators: {na} − {nb} = {r}.", f"Keep the denominator: {r}/{big}{unit}."]
    return P(intro or f"In this problem we subtract {m}/{D} from {n}/{d}.",
             (star + " " if star else "") + f"Make both denominators {big}. Then subtract the numerators.",
             steps,
             f"“{big} is a multiple of {min(d, D)}. Make both denominators {big}.” “What stays the same?”",
             f"“I make both denominators {big}. {na}/{big} − {nb}/{big} = {r}/{big}.”",
             "Point to each denominator. Ask: “Same or different?”",
             tier2 or f"Line up a {_nm(min(d, D))} bar over a {_nm(big)} bar. Shade {na}/{big}. Cross out {nb}.",
             watch or f"Subtracting the denominators too ({n - m}/{abs(d - D)}). Response: “The denominator names the parts. It stays {big}.”",
             tools or [FL([min(d, D), big], [f"{n}/{d}", f"{m}/{D}"]), FB(big, na)], ar=ar, tell=tell, **kw)


def mf_note(w, a, b, intro=None, star="", tell=None, tools=None, watch=None, tier2=None, ar=("mixed number", "partition"), unit="", **kw):
    """Teacher wording for w a − b (a fraction from a mixed number, no exchange): keep the whole number, subtract the
    fractions (convert first if the denominators differ)."""
    (n, d), (m, D) = a, b
    big = max(d, D)
    na, nb = n * big // d, m * big // D
    r = na - nb
    ans = mx(w, r, big)
    steps = [f"Partition: {mx(w, n, d)} = {w} + {n}/{d}."]
    if d != D:
        cn, cd = (n, d) if d < D else (m, D)
        steps.append(f"Make both denominators {big}: {cn}/{cd} = {cn * big // cd}/{big}.")
    steps += [f"Subtract the fractions: {na}/{big} − {nb}/{big} = {r}/{big}.", f"Keep the whole number: {ans}{unit}."]
    return P(intro or f"In this problem we subtract {m}/{D} from {mx(w, n, d)}.",
             (star + " " if star else "") + "Subtract a fraction: the whole number stays the same." + (" Make the denominators the same first." if d != D else ""),
             steps,
             "“Are we subtracting a whole or a fraction?” “What stays the same?”",
             f"“I subtract the fractions. The whole number {w} stays. The answer is {ans}.”",
             "Point to the whole number, then the fraction. Say “whole number” and “fraction”.",
             tier2 or f"Show {mx(w, n, d)} with bars: {w} whole bar{'s' if w > 1 else ''} and 1 {_nm(big)} bar. Cross out {nb} {_nm(big)}.",
             watch or f"Dropping the whole number (writing {r}/{big}). Response: “Where did the {w} go? It stays.”",
             tools or [FB(big, w * big + na, w + 1), NL(big, w + 1, w, jumps=[[mx(w, na, big), ans, f"−{nb}/{big}"]])],
             ar=ar, tell=tell, **kw)


def mw_note(w, n, d, k, intro=None, star="", tell=None, tools=None, tier2=None, watch=None, ar=("mixed number", "whole number"), unit="", **kw):
    """Teacher wording for w n/d − k (a whole number from a mixed number): subtract the whole numbers, keep the fraction."""
    ans = mx(w - k, n, d)
    return P(intro or f"In this problem we subtract {k} from {mx(w, n, d)}.",
             (star + " " if star else "") + "Subtract a whole number: the fraction stays the same.",
             [f"Partition: {mx(w, n, d)} = {w} + {n}/{d}.", f"Subtract the whole numbers: {w} − {k} = {w - k}.", f"Keep the fraction: {ans}{unit}."],
             "“Are we subtracting a whole or a fraction?” “What stays the same?”",
             f"“{w} − {k} = {w - k}. The fraction {n}/{d} stays. The answer is {ans}.”",
             "Point to the whole number, then the fraction. Students say each part.",
             tier2 or f"Build {mx(w, n, d)} with bars. Cross out {k} whole bar{'s' if k > 1 else ''}. Count what is left.",
             watch or f"Subtracting {k} from the fraction, not the wholes. Response: “{k} is a whole number. Subtract it from the wholes.”",
             tools or [FB(d, w * d + n, w + 1), NL(d, w + 1, 0, jumps=[[mx(w, n, d), ans, f"−{k}"]])], ar=ar, tell=tell, **kw)


def brk_note(w, a, b, intro=None, star="", tell=None, tools=None, watch=None, tier2=None, ar=("exchange", "mixed number"), unit="", **kw):
    """Teacher wording for w a − b where the fraction part is too small: convert, exchange 1 whole for D parts, subtract."""
    (n, d), (m, D) = a, b
    big = max(d, D)
    na, nb = n * big // d, m * big // D
    ex = na + big
    r = ex - nb
    ans = mx(w - 1, r, big) if r < big else mx(w, r - big, big)
    steps = []
    if d != D:
        cn, cd = (n, d) if d < D else (m, D)
        steps.append(f"Make both denominators {big}: {cn}/{cd} = {cn * big // cd}/{big}.")
    steps += [f"{na}/{big} is less than {nb}/{big}. Not enough {_nm(big)}.",
              f"Exchange 1 whole: {mx(w, na, big)} = {mx(w - 1, ex, big) if w > 1 else f'{ex}/{big}'}.",
              f"Subtract the fractions: {ex}/{big} − {nb}/{big} = {r}/{big}.", f"Write the answer: {ans}{unit}."]
    return P(intro or f"In this problem we subtract {m}/{D} from {mx(w, n, d)}.",
             (star + " " if star else "") + f"Not enough {_nm(big)}: exchange 1 whole for {big}/{big}.",
             steps,
             f"“Is there enough to subtract {nb}/{big}?” “Exchange 1 whole for {big} {_nm(big)}.”",
             f"“There are not enough {_nm(big)}. I exchange 1 whole for {big} {_nm(big)}. The answer is {ans}.”",
             f"Point to {na}/{big}, then {nb}/{big}. Ask: “Enough or not enough?”",
             tier2 or f"Split 1 whole bar into {big} parts. Shade {ex}/{big}. Cross out {nb}.",
             watch or f"Subtracting the other way ({nb}/{big} − {na}/{big}). Response: “Is there enough to take {nb}/{big} from {na}/{big}? Exchange 1 whole.”",
             tools or [FB(big, w * big + na, w + 1), NL(big, w + 1, w - 1, jumps=[[mx(w, na, big), ans, f"−{nb}/{big}"]])],
             ar=ar, tell=tell, **kw)


def mms_note(a, b, intro=None, star="", tell=None, tools=None, watch=None, tier2=None, ar=("mixed number", "partition"), unit="", **kw):
    """Teacher wording for two mixed numbers a − b: subtract the whole numbers, then the fractions (convert first);
    exchange 1 whole when the first fraction is too small."""
    (w1, n1, d1), (w2, n2, d2) = a, b
    big = max(d1, d2)
    f1, f2 = n1 * big // d1, n2 * big // d2
    A, B = mx(w1, n1, d1), mx(w2, n2, d2)
    steps = []
    if d1 != d2:
        cn, cd = (n1, d1) if d1 < d2 else (n2, d2)
        steps.append(f"Make both denominators {big}: {cn}/{cd} = {cn * big // cd}/{big}.")
    if f1 >= f2:
        Wd, r = w1 - w2, f1 - f2
        steps += [f"Subtract the whole numbers: {w1} − {w2} = {Wd}.", f"Subtract the fractions: {f1}/{big} − {f2}/{big} = {r}/{big}."]
        ex = False
    else:
        Wd, r = w1 - 1 - w2, f1 + big - f2
        steps += [f"Not enough {_nm(big)}. Exchange 1 whole: {w1 - 1} {f1 + big}/{big}.",
                  f"Subtract the whole numbers: {w1 - 1} − {w2} = {Wd}.", f"Subtract the fractions: {f1 + big}/{big} − {f2}/{big} = {r}/{big}."]
        ex = True
    ans = mx(Wd, r, big)
    steps.append(f"Put them together: {ans}{unit}.")
    return P(intro or f"In this problem we subtract {B} from {A}.",
             (star + " " if star else "") + "Subtract the whole numbers. Subtract the fractions." + (" Make the denominators the same first." if d1 != d2 else "")
             + (" Exchange 1 whole first." if ex else ""),
             steps[:5],
             "“Partition both. Whole numbers first, then the fractions.”" + (f" “Is there enough to subtract {f2}/{big}?”" if ex else ""),
             f"“The whole numbers make {Wd}. The fractions make {r}/{big}. The answer is {ans}.”",
             "Point to the whole numbers, then the fractions. Say “whole numbers” and “fractions”.",
             tier2 or (f"Build {A} with bars. Split 1 whole bar into {big} parts. Cross out {B}." if ex else
                       f"Build {A} with bars. Cross out {w2} whole bar{'s' if w2 != 1 else ''} and {f2} {_nm(big)}."),
             watch or (f"Subtracting the fractions the other way ({f2}/{big} − {f1}/{big}). Response: “Not enough {_nm(big)}. Exchange 1 whole.”" if ex else
                       f"Subtracting the denominators too. Response: “The denominator stays {big}. Subtract only the numerators.”"),
             tools or [FB(big, w1 * big + f1, w1 + (1 if f1 else 0)), NL(big, w1 + 1, max(0, w2 - 1) if Wd == 0 else w2, jumps=[[B, A, "+" + ans]]), PW(A, [B, "?"])],
             ar=ar, tell=tell, **kw)
