"""Shared helpers for year batch yb33 (G4 W15: WRM Y5 Autumn Block 4 Steps 15 to 17, subtract from / with mixed
numbers; G5 W15: WRM Y6 Autumn Block 3 Steps 6 to 8, any two fractions and mixed numbers with unlike denominators;
K W16: near doubles, counting back, find a quarter; G1 W16: recognise a half). Not a lesson (name starts with _).

Fraction work: big bars where every whole is one bar cut into the common denominator; what we take away is crossed
out (whole bars with a big X, parts with a red slash, from the right, so a broken whole shows on its own).
The written working is 2 or 3 short lines of stacked fractions with landscape write-in boxes (xeq), never a/b."""
import math
from fractions import Fraction as Fr
import svg
from lessons import BOX, SBOX, _gd  # noqa: F401
from defs._g4_fractions import _tok, _tok_w
from defs._g4_fractions_b import xeq, col, C1, C2, C3
from defs.g4_recognise_equivalent_fractions import F

INK = "#222"
RED = "#C0392B"
lcm = lambda a, b: a * b // math.gcd(a, b)


def W(s):
    return s if 'data-write' in s[:200] else s.replace('<svg ', '<svg data-write="1" ', 1)


def M(w, n, d):
    return ("m", w, n, d)


def ft(t):
    """text form (the renderer stacks a/b): ('m', 2, 1, 4) -> '2 1/4', (3, 4) -> '3/4', 2 -> '2'."""
    if isinstance(t, tuple) and t[0] == "m":
        return f"{t[1]} {t[2]}/{t[3]}" if t[1] else f"{t[2]}/{t[3]}"
    if isinstance(t, tuple):
        return f"{t[0]}/{t[1]}"
    return str(t)


def mt(w, n, d):
    """a value as text: whole only, fraction only or mixed."""
    if n == 0:
        return str(w)
    return f"{n}/{d}" if w == 0 else f"{w} {n}/{d}"


def parts(t):
    """-> (whole, num, den); an int is (k, 0, 1)."""
    if isinstance(t, int):
        return t, 0, 1
    if t[0] == "m":
        return t[1], t[2], t[3]
    return 0, t[0], t[1]


# ---------------------------------------------------------------- the arithmetic
def calc(a, b, op="−"):
    """a op b for whole / fraction / mixed a and b, by the way to break apart method in the common denominator.
    -> dict(D, x, y, w1, w2, brk (a whole was broken), cross (the parts passed 1), W, n (the answer W n/D),
    f1, f2 (the multipliers))."""
    w1, n1, d1 = parts(a)
    w2, n2, d2 = parts(b)
    D = lcm(d1, d2) if n2 else d1
    if isinstance(b, int):
        D = d1
    x, y = n1 * D // d1, (n2 * D // d2 if n2 else 0)
    r = dict(D=D, x=x, y=y, w1=w1, w2=w2, f1=D // d1, f2=(D // d2 if n2 else 1), brk=False, cross=False)
    if op == "−":
        brk = y > x
        r.update(brk=brk, W=w1 - w2 - (1 if brk else 0), n=x - y + (D if brk else 0))
    else:
        s = x + y
        r.update(cross=s >= D, s=s, W=w1 + w2 + s // D, n=s % D)
    return r


def ans(a, b, op="−"):
    """the answer as text (for a=)."""
    r = calc(a, b, op)
    return mt(r["W"], r["n"], r["D"])


# ---------------------------------------------------------------- pictures: bars
def _xbar(x0, y0, w, h):
    return (f'<line x1="{x0+6:.1f}" y1="{y0+6:.1f}" x2="{x0+w-6:.1f}" y2="{y0+h-6:.1f}" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>'
            f'<line x1="{x0+w-6:.1f}" y1="{y0+6:.1f}" x2="{x0+6:.1f}" y2="{y0+h-6:.1f}" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>')


def bars(rows, unit=None, h=46, fs=30, gap=18, bgap=14, lab=True):
    """rows of bars. Each row: dict(t=the amount (mixed, fraction or ('w', k)), D=parts per whole (default the den),
    xw=whole bars crossed with an X (from the left), xp=parts crossed (from the right end), fill, lab=label token or
    None, show=the den shown by thick marks (the old den when the bar is cut into D))."""
    body = ""
    labs = []
    nbs = []
    for r in rows:
        t = r["t"]
        if isinstance(t, tuple) and t[0] == "w":
            wh, n, d = t[1], 0, r.get("D", 1)
        else:
            wh, n, d = parts(t)
        D = r.get("D") or d
        r["_v"] = (wh, n * D // d, D)
        nbs.append(wh + (1 if n else 0))
        lt = r.get("lab", t if not (isinstance(t, tuple) and t[0] == "w") else str(t[1]))
        labs.append(lt)
    nb = max(nbs)
    unit = unit or max(110, min(260, round(560 / nb)))
    lw = (max([_tok_w(l, fs) for l in labs if l is not None] + [fs]) + 18) if lab else 0
    Wd = 0
    gap = max(gap, fs * 2.6 - h) if lab else gap
    for ri, r in enumerate(rows):
        wh, k, D = r["_v"]
        y0 = 8 + ri * (h + gap) + (fs * 0.4 if ri == 0 else fs * 0.4)
        tot = wh * D + k
        xp = r.get("xp", 0)
        xw = r.get("xw", 0)
        fill = r.get("fill", C1)
        cw = unit / D
        for b in range(wh + (1 if k else 0)):
            x0 = lw + 6 + b * (unit + bgap)
            for i in range(D):
                j = b * D + i
                f = fill if j < tot else "white"
                body += f'<rect x="{x0 + i*cw:.1f}" y="{y0:.1f}" width="{cw:.1f}" height="{h}" fill="{f}" stroke="{INK}" stroke-width="1.6"/>'
                if xp and tot - xp <= j < tot:
                    body += (f'<line x1="{x0 + i*cw + 3:.1f}" y1="{y0 + h - 5:.1f}" x2="{x0 + (i+1)*cw - 3:.1f}" y2="{y0 + 5:.1f}" '
                             f'stroke="{RED}" stroke-width="3.6" stroke-linecap="round"/>')
            sd = r.get("show")
            if sd and sd != D:
                for i in range(1, sd):
                    xx = x0 + i * unit / sd
                    body += f'<line x1="{xx:.1f}" y1="{y0:.1f}" x2="{xx:.1f}" y2="{y0+h:.1f}" stroke="{INK}" stroke-width="5"/>'
            body += f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{unit}" height="{h}" fill="none" stroke="{INK}" stroke-width="3"/>'
            if b < xw:
                body += _xbar(x0, y0, unit, h)
            Wd = max(Wd, x0 + unit + 6)
        if lab and labs[ri] is not None:
            body += _tok(4, y0 + h / 2, labs[ri], fs)
    H = 16 + len(rows) * (h + gap) - gap + fs * 0.8
    return svg._svg(round(Wd), round(H), body)


def take_bars(a, b, D=None, show_old=True, fs=30, unit=None, h=46):
    """one row: a in bars cut into the common denominator, with b crossed out (whole bars from the left, the parts
    from the right, so a broken whole shows)."""
    r = calc(a, b)
    D = D or r["D"]
    w2, n2, d2 = parts(b)
    old = parts(a)[2]
    row = dict(t=a, D=D, xw=w2, xp=(n2 * D // d2 if n2 else 0), show=old if (show_old and old != D) else None)
    return bars([row], fs=fs, unit=unit, h=h)


def two_bars(a, b, D=None, fs=30, unit=None, h=46, fills=(C1, C2)):
    """two rows, a and b, in the common denominator (for adding: line them up)."""
    D = D or calc(a, b, "+")["D"]
    rows = []
    for t, f in zip((a, b), fills):
        rows.append(dict(t=t, D=D, fill=f, show=parts(t)[2] if parts(t)[2] != D else None))
    return bars(rows, fs=fs, unit=unit, h=h)


def frac_bars(a, b, D, fs=30, unit=300, h=44, both=True):
    """unlike fractions: a and b as they are, then (both=True) each again cut into D parts (same length bars)."""
    rows = [dict(t=a, fill=C1), dict(t=b, fill=C2)]
    if both:
        rows += [dict(t=a, D=D, fill=C1, lab=(a[0] * D // a[1], D)), dict(t=b, D=D, fill=C2, lab=(b[0] * D // b[1], D))]
    return bars(rows, fs=fs, unit=unit, h=h)


def mults(d1, d2, n=6, ring=None, fs=28):
    """two short lists of multiples, the first common one circled (the common denominator)."""
    ring = ring or lcm(d1, d2)
    body, Wd = "", 0
    for ri, d in enumerate((d1, d2)):
        y = 10 + ri * (fs * 2.0) + fs
        lab = f"× {d}:"
        body += f'<text x="8" y="{y:.1f}" font-family="{F}" font-size="{fs}" font-weight="700" fill="{INK}">{lab}</text>'
        x = 8 + len(lab) * fs * 0.62 + 12
        k = 1
        while k <= n or d * (k - 1) < ring:
            v = d * k
            if v > max(ring, d * n):
                break
            t = str(v)
            cx = x + len(t) * fs * 0.32
            body += f'<text x="{cx:.1f}" y="{y:.1f}" font-family="{F}" font-size="{fs}" fill="{INK}" text-anchor="middle">{t}</text>'
            if v == ring:
                body += f'<ellipse cx="{cx:.1f}" cy="{y - fs*0.36:.1f}" rx="{len(t)*fs*0.42 + 8:.1f}" ry="{fs*0.72:.1f}" fill="none" stroke="{RED}" stroke-width="3"/>'
            x += len(t) * fs * 0.64 + 22
            k += 1
        Wd = max(Wd, x)
    return svg._svg(round(Wd + 6), round(16 + 2 * fs * 2.0), body)


# ---------------------------------------------------------------- the written working (write-in boxes)
def _mb(w, D):
    """a mixed number with the fraction numerator left blank (or an improper fraction box when w is 0)."""
    return (None, D) if w == 0 else ("m", w, None, D)


def work_sub(a, b, fs=38, gap=4):
    """the working for a − b (a mixed or whole; b whole, fraction or mixed)."""
    r = calc(a, b)
    D = r["D"]
    w1, n1, d1 = parts(a)
    w2, n2, d2 = parts(b)
    ans_box = ("m", None, None, D)
    L = []
    if isinstance(b, int):
        L.append(xeq([a, "−", str(b), "=", ("m", None, None, d1)], fs=fs))
    elif w2 == 0 and not r["brk"]:
        L.append(xeq([a if d1 == D else ("m", w1, None, D), "−", (n2, D) if d2 == D else (None, D), "=", ans_box], fs=fs))
    elif w2 == 0:                                          # a fraction, breaking a whole
        first = [a, "="] + ([("m", w1, None, D), "="] if d1 != D else []) + [_mb(w1 - 1, D)]
        L.append(xeq(first, fs=fs))
        L.append(xeq([_mb(w1 - 1, D), "−", (n2, D) if d2 == D else (None, D), "=", ans_box], fs=fs))
    elif not r["brk"]:                                     # two mixed numbers, no break: wholes, parts, total
        L.append(xeq([str(w1), "−", str(w2), "=", "box"], fs=fs))
        L.append(xeq([(n1, D) if d1 == D else (None, D), "−", (n2, D) if d2 == D else (None, D), "=", (None, D)], fs=fs))
        L.append(xeq(["=", ans_box], fs=fs))
    else:                                                  # two mixed numbers, break a whole of the first
        first = [a, "="] + ([("m", w1, None, D), "="] if d1 != D else []) + [_mb(w1 - 1, D)]
        L.append(xeq(first, fs=fs))
        L.append(xeq([_mb(w1 - 1, D), "−", ("m", w2, n2 if d2 == D else None, D), "=", ans_box], fs=fs))
    return W(col(*L, gap=gap))


def work_add(a, b, fs=38, gap=4):
    """the working for a + b, both mixed (or one a fraction): wholes, parts in the common denominator, total."""
    r = calc(a, b, "+")
    D = r["D"]
    w1, n1, d1 = parts(a)
    w2, n2, d2 = parts(b)
    L = []
    if w2 and w1:
        L.append(xeq([str(w1), "+", str(w2), "=", "box"], fs=fs))
    L.append(xeq([(n1, D) if d1 == D else (None, D), "+", (n2, D) if d2 == D else (None, D), "=", (None, D)], fs=fs))
    L.append(xeq(["=", ("m", None, None, D)] + (["=", ("m", None, None, D)] if r["cross"] else []), fs=fs))
    return W(col(*L, gap=gap))


def work_frac(a, b, op="+", fs=38, gap=4, simp=True):
    """unlike fractions a op b: both changed to the common denominator, then the numerators; a mixed-number or
    simplest-form line when it is needed."""
    D = lcm(a[1], b[1])
    x, y = a[0] * D // a[1], b[0] * D // b[1]
    res = x + y if op == "+" else x - y
    L = []
    conv = []
    for t in (a, b):
        if t[1] != D:
            conv += [t, "=", (None, D)] + ([" "] if False else [])
    for t in (a, b):
        if t[1] != D:
            L.append(xeq([t, "=", (None, D)], fs=fs))
    L.append(xeq([(None, D) if a[1] != D else a, op, (None, D) if b[1] != D else b, "=", (None, D)], fs=fs))
    if op == "+" and res > D:
        L.append(xeq(["=", ("m", None, None, D)], fs=fs))
    elif simp and math.gcd(res, D) > 1:
        L.append(xeq(["=", (None, None)], fs=fs))
    return W(col(*L, gap=gap))


def frac_ans(a, b, op="+"):
    D = lcm(a[1], b[1])
    x, y = a[0] * D // a[1], b[0] * D // b[1]
    res = x + y if op == "+" else x - y
    s = f"{a[0]}/{a[1]} = {x}/{D}; {b[0]}/{b[1]} = {y}/{D}; {x}/{D} {op} {y}/{D} = {res}/{D}"
    if res > D:
        s += f" = {mt(res // D, res % D, D)}"
        g = math.gcd(res % D, D)
        if g > 1 and res % D:
            s += f" = {mt(res // D, res % D // g, D // g)}"
    elif math.gcd(res, D) > 1:
        g = math.gcd(res, D)
        s += f" = {res // g}/{D // g}"
    return s


# ---------------------------------------------------------------- teacher notes for a − b
def tools_mx(whole, num, den):
    return {"k": "mixedfrac", "whole": whole, "num": num, "den": den, "shape": "square"}


def tools_fb(den, shaded, nb=None):
    d = {"k": "fractionbar", "den": den, "shaded": shaded}
    if nb:
        d["bars"] = nb
    return d


def tools_fl(dens, to=1, marks=None):
    d = {"k": "fractionlines", "dens": sorted(set(x for x in dens if x <= 12))[:5] or [12], "to": to}
    if marks:
        d["marks"] = marks
    return d


def sub_tools(a, b):
    r = calc(a, b)
    D = r["D"]
    w1 = parts(a)[0]
    out = []
    if D <= 12:
        out.append(tools_mx(w1, r["x"], D))
    out.append(tools_fb(D, w1 * D + r["x"], w1 + (1 if r["x"] else 0)))
    out.append(tools_fl([parts(a)[2], parts(b)[2] if not isinstance(b, int) else parts(a)[2]], to=min(3, w1 + 1)))
    return out


def number(items):
    return [f"{i + 1}. {t}" for i, t in enumerate(items)]


def n_sub(a, b, you=True, **kw):
    """the Guide D note for a − b: intro, point (the why), steps, ell, tier2, watch (+ tell for You Do), tools."""
    r = calc(a, b)
    D = r["D"]
    w1, n1, d1 = parts(a)
    w2, n2, d2 = parts(b)
    A, B = ft(a), ft(b)
    res = mt(r["W"], r["n"], D)
    conv = []
    if n1 and d1 != D:
        conv.append(f"{n1}/{d1} = {r['x']}/{D}")
    if n2 and d2 != D:
        conv.append(f"{n2}/{d2} = {r['y']}/{D}")
    ctext = ("Same-size parts first: " + ", ".join(conv) + ". ") if conv else ""
    if isinstance(b, int):
        pt = (f"{A} is {w1} wholes and {n1}/{d1}. We take away {b} whole{'s' if b > 1 else ''}, so only the wholes change: "
              f"{w1} − {b} = {w1 - b}. The {n1}/{d1} stays. {A} − {b} = {res}.")
        st = [f"Break apart: {A} = {w1} + {n1}/{d1}.", f"Take the wholes: {w1} − {b} = {w1 - b}.", f"Keep {n1}/{d1}. Write {res}."]
        ell = "Frame: “I subtract the wholes. The fraction stays the same.” Point to the whole, then to the fraction."
        t2 = f"Bars: cross out {b} whole bar{'s' if b > 1 else ''}. Count what is left: {res}."
        wa = f"Taking {b} from the numerator ({w1} {n1 - b}/{d1}). Response: “{b} is wholes. Take it from the wholes.”"
    elif w2 == 0 and not r["brk"]:
        pt = (f"We take away a fraction, so the whole {w1} stays. {ctext}{r['x']}/{D} − {r['y']}/{D} = {r['x'] - r['y']}/{D}. "
              f"{A} − {B} = {res}.")
        st = ([f"Change: {', '.join(conv)}."] if conv else []) + [f"Keep the whole: {w1}.", f"Parts: {r['x']} − {r['y']} = {r['x'] - r['y']}. Keep {D}.", f"Write {res}."]
        ell = "Frame: “The whole stays ___. I subtract the parts.”" + (" Point to the denominators: “same or different?”" if conv else "")
        t2 = f"Bars cut in {D}: shade {A}, cross out {r['y']} part{'s' if r['y'] > 1 else ''} from the end. Count what is left."
        wa = (f"Subtracting the denominators too ({r['x'] - r['y']}/0). Response: “The denominator names the parts. It stays {D}.”" if not conv
              else f"Taking {n2} from {n1} without changing ({w1} {n1 - n2}/{d1}). Response: “Are the parts the same size? Change first.”")
    elif w2 == 0:
        pt = (f"{ctext}There are only {r['x']}/{D} in the fraction part, and we take {r['y']}/{D}: not enough. "
              f"Break 1 whole into {D}/{D}: {A} = {mt(w1 - 1, r['x'] + D, D)}. Now {r['x'] + D}/{D} − {r['y']}/{D} = {r['n']}/{D}. Answer {res}.")
        st = ([f"Change: {', '.join(conv)}."] if conv else []) + [f"Is {r['x']}/{D} enough to take {r['y']}/{D}? No.",
              f"Break 1 whole: {mt(w1, r['x'], D)} = {mt(w1 - 1, r['x'] + D, D)}.", f"{r['x'] + D} − {r['y']} = {r['n']}. Write {res}."]
        ell = f"Frame: “Not enough {'parts' if D > 12 else _plural(D)} to subtract, so I break 1 whole into {D} parts.”"
        t2 = f"Bars cut in {D}: cross out the {r['x']} shaded parts, then {r['y'] - r['x']} more from the next whole. Count what is left."
        wa = (f"Taking the smaller fraction from the bigger one ({mt(w1, r['y'] - r['x'], D)}). Response: “Can you take {r['y']} from {r['x']}? "
              f"No. Break a whole first.”")
    elif not r["brk"]:
        pt = (f"Break apart both. Wholes: {w1} − {w2} = {w1 - w2}. {ctext}Parts: {r['x']}/{D} − {r['y']}/{D} = {r['n']}/{D}. "
              f"Put them back together: {res}.")
        st = [f"Wholes: {w1} − {w2} = {w1 - w2}."] + ([f"Change: {', '.join(conv)}."] if conv else []) + \
             [f"Parts: {r['x']} − {r['y']} = {r['n']}. Keep {D}.", f"Write {res}."]
        ell = "Frame: “I subtract the wholes. Then I subtract the parts.”" + (" Point to the denominators: “same or different?”" if conv else "")
        t2 = f"Bars cut in {D}: cross out {w2} whole bar{'s' if w2 > 1 else ''}, then {r['y']} part{'s' if r['y'] > 1 else ''}. Count what is left."
        wa = f"Subtracting the denominators ({r['n']}/0). Response: “The denominator names the parts. It stays {D}.”"
    else:
        pt = (f"{ctext}{r['x']}/{D} is less than {r['y']}/{D}, so break 1 whole of the first number: {mt(w1, r['x'], D)} = "
              f"{mt(w1 - 1, r['x'] + D, D)}. Wholes: {w1 - 1} − {w2} = {w1 - 1 - w2}. Parts: {r['x'] + D}/{D} − {r['y']}/{D} = {r['n']}/{D}. Answer {res}.")
        st = ([f"Change: {', '.join(conv)}."] if conv else []) + [f"Is {r['x']}/{D} enough to take {r['y']}/{D}? No.",
              f"Break 1 whole: {mt(w1, r['x'], D)} = {mt(w1 - 1, r['x'] + D, D)}.", f"Wholes: {w1 - 1} − {w2} = {w1 - 1 - w2}.",
              f"Parts: {r['x'] + D} − {r['y']} = {r['n']}. Write {res}."]
        ell = "Frame: “Not enough parts, so I break 1 whole.” Then: “Wholes, then parts.”"
        t2 = f"Bars cut in {D}: cross out {w2} whole bar{'s' if w2 > 1 else ''} from the left, then {r['y']} parts from the right end. Count what is left."
        wa = (f"Taking the parts in the wrong order ({mt(w1 - w2, r['y'] - r['x'], D)}). Response: “Can you take {r['y']}/{D} from {r['x']}/{D}? No. "
              f"Break a whole first.”")
    d = dict(intro=f"We find {A} − {B}.", point=pt, steps=number(st) if you else st, ell=ell, tier2=t2, watch=wa, tools=sub_tools(a, b))
    if you:
        d["tell"] = ("“Can I take the parts? If not, break a whole.”" if r["brk"] else
                     ("“Same-size parts first.”" if conv else "“Wholes with wholes. Parts with parts.”"))
    d.update(kw)
    return d


def _plural(D):
    names = {2: "halves", 3: "thirds", 4: "quarters", 5: "fifths", 6: "sixths", 7: "sevenths", 8: "eighths", 9: "ninths", 10: "tenths",
             12: "twelfths"}
    from defs._yb20 import den_word
    return names.get(D) or den_word(D)


def psub(a_, b, bars_=True, prompt=None, **kw):
    """a subtraction problem: the bars on top (b crossed out) when bars_, the working below, one picture."""
    a = a_
    work = work_sub(a, b)
    d = dict(prompt=prompt or f"Find {ft(a)} − {ft(b)}.")
    if bars_ is True:
        d["svg"] = col(take_bars(a, b), work, gap=22)
        d["wide"] = True
    elif bars_:
        d["svg"] = col(bars_, work, gap=22)
        d["wide"] = True
    else:
        d["svg"] = work
    d.setdefault("a", sub_text(a, b))
    d.update(kw)
    return d


def sub_text(a, b):
    """the worked answer as text."""
    r = calc(a, b)
    D = r["D"]
    w1, n1, d1 = parts(a)
    w2, n2, d2 = parts(b)
    res = mt(r["W"], r["n"], D)
    if isinstance(b, int):
        return f"{w1} − {b} = {w1 - b}; {res}"
    s = []
    if n1 and d1 != D:
        s.append(f"{n1}/{d1} = {r['x']}/{D}")
    if n2 and d2 != D:
        s.append(f"{n2}/{d2} = {r['y']}/{D}")
    if r["brk"]:
        s.append(f"{mt(w1, r['x'], D)} = {mt(w1 - 1, r['x'] + D, D)}")
    if w2:
        s.append(f"{w1 - (1 if r['brk'] else 0)} − {w2} = {w1 - w2 - (1 if r['brk'] else 0)}")
    s.append(f"{r['x'] + (D if r['brk'] else 0)}/{D} − {r['y']}/{D} = {r['n']}/{D}")
    s.append(res)
    return "; ".join(s)


def add_text(a, b):
    r = calc(a, b, "+")
    D = r["D"]
    w1, n1, d1 = parts(a)
    w2, n2, d2 = parts(b)
    s = []
    if n1 and d1 != D:
        s.append(f"{n1}/{d1} = {r['x']}/{D}")
    if n2 and d2 != D:
        s.append(f"{n2}/{d2} = {r['y']}/{D}")
    s.append(f"{w1} + {w2} = {w1 + w2}")
    s.append(f"{r['x']}/{D} + {r['y']}/{D} = {r['s']}/{D}")
    if r["cross"]:
        s.append(f"{r['s']}/{D} = {mt(1, r['s'] - D, D)}")
    s.append(mt(r["W"], r["n"], D))
    return "; ".join(s)


def padd(a_, b, bars_=False, prompt=None, **kw):
    a = a_
    work = work_add(a, b)
    d = dict(prompt=prompt or f"Find {ft(a)} + {ft(b)}.")
    if bars_ is True:
        d["svg"] = col(two_bars(a, b), work, gap=22)
        d["wide"] = True
    elif bars_:
        d["svg"] = col(bars_, work, gap=22)
    else:
        d["svg"] = work
    d.setdefault("a", add_text(a, b))
    d.update(kw)
    return d


def n_add(a, b, you=True, **kw):
    r = calc(a, b, "+")
    D = r["D"]
    w1, n1, d1 = parts(a)
    w2, n2, d2 = parts(b)
    A, B = ft(a), ft(b)
    res = mt(r["W"], r["n"], D)
    conv = []
    if d1 != D:
        conv.append(f"{n1}/{d1} = {r['x']}/{D}")
    if d2 != D:
        conv.append(f"{n2}/{d2} = {r['y']}/{D}")
    ctext = (f"{D} is a multiple of {d1} and {d2}: " + ", ".join(conv) + ". ") if conv else ""
    pt = f"Wholes: {w1} + {w2} = {w1 + w2}. {ctext}Parts: {r['x']}/{D} + {r['y']}/{D} = {r['s']}/{D}. "
    st = [f"Wholes: {w1} + {w2} = {w1 + w2}."] + ([f"Change: {', '.join(conv)}."] if conv else []) + [f"Parts: {r['x']} + {r['y']} = {r['s']}. Keep {D}."]
    if r["cross"]:
        pt += f"{r['s']}/{D} is more than 1 whole: {r['s']}/{D} = {mt(1, r['n'], D)}, so carry 1 whole. Answer {res}."
        st.append(f"{r['s']}/{D} = {mt(1, r['n'], D)}. Write {res}.")
        wa = f"Leaving {mt(w1 + w2, r['s'], D)}. Response: “{r['s']}/{D} is more than 1 whole. Make 1 more whole.”"
        t2 = f"Bars cut in {D}: shade {r['s']} parts, ring {D} of them (1 whole), count the {r['n']} left."
    else:
        pt += f"Put them together: {res}."
        st.append(f"Write {res}.")
        wa = f"Adding the denominators ({r['x'] + r['y']}/{2 * D}). Response: “The parts do not change size. The denominator stays {D}.”"
        t2 = f"Bars cut in {D}: shade the parts in 2 colors and count them."
    d = dict(intro=f"We find {A} + {B}.", point=pt, steps=number(st) if you else st,
             ell="Frame: “Wholes with wholes. Parts with parts.”" + (" Point to the denominators: “same or different?”" if conv else ""),
             tier2=t2, watch=wa,
             tools=([tools_mx(r["W"], r["n"], D)] if D <= 12 else []) + [tools_fb(D, r["W"] * D + r["n"], r["W"] + (1 if r["n"] else 0)),
                                                                       tools_fl([d1, d2], to=1)])
    if you:
        d["tell"] = "“Same-size parts first. Are the parts more than 1 whole?”" if conv else "“Are the parts more than 1 whole?”"
    d.update(kw)
    return d


def n_frac(a, b, op="+", you=True, **kw):
    """note for unlike fractions a op b (common denominator = the lowest common multiple)."""
    D = lcm(a[1], b[1])
    x, y = a[0] * D // a[1], b[0] * D // b[1]
    res = x + y if op == "+" else x - y
    A, B = ft(a), ft(b)
    rel = D in (a[1], b[1])
    how = (f"{D} is a multiple of both {a[1]} and {b[1]}" + (" (it is the first number in both lists)" if not rel else ""))
    pt = (f"The parts are different sizes, so we cannot {'add' if op == '+' else 'subtract'} yet. {how}: {A} = {x}/{D}, {B} = {y}/{D}. "
          f"Now the parts are the same size: {x}/{D} {op} {y}/{D} = {res}/{D}.")
    st = [f"Find a common multiple of {a[1]} and {b[1]}: {D}.", f"Change: {A} = {x}/{D}" + (f" and {B} = {y}/{D}." if b[1] != D else "."),
          f"{'Add' if op == '+' else 'Subtract'} the numerators: {x} {op} {y} = {res}. Keep {D}."]
    g = math.gcd(res, D)
    if res > D:
        pt += f" {res}/{D} is more than 1: {mt(res // D, res % D, D)}."
        st.append(f"{res}/{D} = {mt(res // D, res % D, D)}.")
    elif g > 1:
        pt += f" Simplify: ÷ {g} top and bottom, {res // g}/{D // g}."
        st.append(f"Simplify: ÷ {g}: {res // g}/{D // g}.")
    d = dict(intro=f"We find {A} {op} {B}.", point=pt, steps=number(st) if you else st,
             ell=f"Frame: “I change both to {_plural(D)}.” Say the multiples aloud: “{a[1]}, {2 * a[1]}, {3 * a[1]} …”",
             tier2=f"Fraction strips: lay {A} and {B} on strips cut in {D}; count the {_plural(D) if D <= 12 else 'parts'}." +
                   (" Give a multiplication chart for the lists." if not rel else ""),
             watch=(f"{'Adding' if op == '+' else 'Subtracting'} the denominators ({a[0] + b[0] if op == '+' else abs(a[0] - b[0])}/{a[1] + b[1] if op == '+' else abs(a[1] - b[1])}). "
                    f"Response: “Are the parts the same size? Make them the same first.”"),
             tools=[tools_fl([a[1], b[1], D] if D <= 12 else [a[1], b[1]], to=2 if res > D else 1), tools_fb(D, res if op == "+" else x, 2 if res > D else 1),
                    {"k": "multchart", "col": a[1], "row": b[1]}])
    if you:
        d["tell"] = "“Find a common multiple first. Change both fractions.”"
    d.update(kw)
    return d


def n_gen(intro, point, steps, ell, tier2, watch, tools, you=True, **kw):
    d = dict(intro=intro, point=point, steps=number(steps) if you else steps, ell=ell, tier2=tier2, watch=watch, tools=tools)
    d.update(kw)
    return d


def chk(L):
    """check every answer in a lesson built with these helpers is a true sum (a quick self-test)."""
    return L


def nl_seg(lo, hi, d, marks=(), hop=None, w=560, fs=30):
    """a number line from lo to hi (wholes) cut in 1/d steps; whole numbers labeled. marks = [(value Fraction, label
    token)] shown with a dot and the label above; jump = (from, to) a red arc with a box under it (count on)."""
    n = (hi - lo) * d
    x0, y = 30, 110
    step = (w - 2 * x0) / n
    X = lambda v: x0 + float(v - lo) * d * step
    b = f'<line x1="{x0 - 12}" y1="{y}" x2="{w - x0 + 12}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for i in range(n + 1):
        x = x0 + i * step
        big = i % d == 0
        b += f'<line x1="{x:.1f}" y1="{y - (16 if big else 10)}" x2="{x:.1f}" y2="{y + (16 if big else 10)}" stroke="{INK}" stroke-width="{3 if big else 2}"/>'
        if big:
            b += f'<text x="{x:.1f}" y="{y + 26 + fs:.1f}" font-family="{F}" font-size="{fs + 4}" font-weight="700" text-anchor="middle">{lo + i // d}</text>'
    for v, labt in marks:
        x = X(v)
        b += f'<circle cx="{x:.1f}" cy="{y}" r="8" fill="{RED}"/>'
        b += _tok(x - _tok_w(labt, fs * 0.8) / 2, y - 62, labt, fs * 0.8)
    if hop:
        a, c = X(hop[0]), X(hop[1])
        b += f'<path d="M{a:.1f},{y - 14} Q{(a + c) / 2:.1f},{y - 70} {c:.1f},{y - 14}" fill="none" stroke="{C2}" stroke-width="4"/>'
    return svg._svg(w, round(y + 40 + fs), b)


def gurl(grade, block, step):
    """the Guide D link for a WRM step (from the site's resource list)."""
    try:
        import fetch_step
        for e in fetch_step.step_files(grade, block, step)[1]:
            if e.get("k") == "guide":
                fid = e.get("id") or e.get("f") or ""
                return f"https://drive.google.com/file/d/{fid}/view" if fid else ""
    except Exception:
        pass
    return ""


WORK = {"work": True, "multistep": True}     # multi-step: grid paper beside it (multistep=True too: the sheet clears work=True first)


def explain(lead="because"):
    """an "Explain why" answer line."""
    return f'<p class="frame">{lead} {BOX}</p>'


def pfrac(a_, b, op="+", bars_=False, lists=False, prompt=None, **kw):
    """unlike fractions a op b: (bars of both, and cut into the common denominator), (the multiples lists), the working."""
    a = a_
    D = lcm(a[1], b[1])
    pics = []
    if bars_:
        pics.append(frac_bars(a, b, D, unit=320, h=34, fs=26))
    if lists:
        pics.append(mults(a[1], b[1], n=4, fs=34))
    pics.append(work_frac(a, b, op))
    d = dict(prompt=prompt or f"Find {ft(a)} {op} {ft(b)}.", svg=col(*pics, gap=18) if len(pics) > 1 else pics[0])
    if bars_:
        d["wide"] = True
    d["a"] = frac_ans(a, b, op)
    d.update(kw)
    return d


# ---------------------------------------------------------------- K and G1 pictures
KRED, KYEL, KBLU = "#d62828", "#f2c300", "#2f6fd1"


def nd_rows(a, b, r=22, gap=56, ring=True):
    """near double: a red counters on top, b yellow below, lined up from the left; the 1 extra counter ringed
    (dashed blue) so the double and the 1 more (or 1 less) show."""
    body = ""
    for row, (n, c) in enumerate(((a, KRED), (b, KYEL))):
        for i in range(n):
            cx, cy = 8 + r + i * gap, 8 + r + row * (2 * r + 22)
            body += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="2.2"/>'
    if ring and a != b:
        row, i = (0, a - 1) if a > b else (1, b - 1)
        cx, cy = 8 + r + i * gap, 8 + r + row * (2 * r + 22)
        body += f'<circle cx="{cx}" cy="{cy}" r="{r + 9}" fill="none" stroke="{KBLU}" stroke-width="3.4" stroke-dasharray="7 5"/>'
    return svg._svg(16 + 2 * r + (max(a, b) - 1) * gap + 10, 16 + 4 * r + 22 + 10, body)


def food(kind, s=150):
    """a plain object to split (write-in): pizza (circle), sandwich (square), chocolate bar (rectangle), cake."""
    if kind in ("pizza", "cake"):
        fill, edge = ("#f6c66b", "#b5651d") if kind == "pizza" else ("#f7d6e6", "#a8557a")
        b = (f'<circle cx="{6+s/2}" cy="{6+s/2}" r="{s/2}" fill="{edge}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
             f'<circle cx="{6+s/2}" cy="{6+s/2}" r="{s/2-10}" fill="{fill}" stroke="none" data-cell="0"/>')
        if kind == "pizza":
            for dx, dy in ((-30, -25), (28, -18), (-12, 30), (32, 28), (0, -2)):
                b += f'<circle cx="{6+s/2+dx*s/150:.1f}" cy="{6+s/2+dy*s/150:.1f}" r="{8*s/150:.1f}" fill="#d94b3d" data-cell="0"/>'
        return W(svg._svg(s + 12, s + 12, b))
    if kind == "sandwich":
        b = f'<rect x="6" y="6" width="{s}" height="{s}" rx="10" fill="#f3dfb0" stroke="#b07a3a" stroke-width="7" data-cell="0"/>'
        return W(svg._svg(s + 12, s + 12, b))
    w, h = s * 1.7, s * 0.9
    b = f'<rect x="6" y="6" width="{w:.0f}" height="{h:.0f}" rx="6" fill="#c99a6b" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
    return W(svg._svg(round(w + 12), round(h + 12), b))
