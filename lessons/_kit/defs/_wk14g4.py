"""Shared helpers for the G4 W14 fraction-addition lessons (WRM Y5 Autumn Block 4 Steps 10 to 13 and WRM Y4 Spring
Block 3 Step 11): Add fractions within 1, Add fractions with total greater than 1, Add to a mixed number, Add two or
more fractions, Add two mixed numbers.
Not a lesson (the leading underscore keeps it from auto-loading). Pictures build on defs/_g4_fractions_b.py
(xeq rows, fbars), defs/_g3_fractions.py (pwf part-whole) and defs/_cc_b5.py (teacher wording P, guide, finish5)."""
from fractions import Fraction as Fr
import svg
from lessons import BOX, SBOX, _gd  # noqa: F401
from defs._g4_fractions_b import xeq, fbars, R, cards2, bubble, row, col, C1, C2, C3, C4, C5  # noqa: F401
from defs._g4_fractions import _tok, _tok_w
from defs._g3_fractions import pwf  # noqa: F401
from defs._cc_b5 import AR, P as _P, guide, finish5, warm_note, rect_sides, area_rect, T, FILL, INK, BLUE  # noqa: F401
from defs._g2_mult import frame, vis  # noqa: F401
import wordbank as W

# Arabic key words (key words only). From the word bank where it has them; "common denominator" and "jug" are not in
# the word bank yet (written here, flagged for Tim).
AR2 = dict(AR)
for _t in ["mixed number", "improper fraction", "equivalent fractions", "multiple", "sum", "simplify", "whole number",
           "partition", "part-whole model", "unit fraction", "exchange"]:
    if W.ar(_t):
        AR2[_t] = f"{W.ar(_t)} ({W.translit(_t)})"
AR2["common denominator"] = "المقام المشترك (al-maqam al-mushtarak)"
AR2["kilometer"] = "كيلومتر (kilumitr)"


def P(intro, point, steps, say, student, ell, tier2, watch, tools, ar=(), tell=None, **kw):
    """_cc_b5.P with this batch's wider Arabic list."""
    if ar:
        ell = ell.rstrip(".") + ". Arabic: " + ", ".join(f"{w} {AR2[w]}" for w in ar) + "."
    return _P(intro, point, steps, say, student, ell, tier2, watch, tools, tell=tell, **kw)


def learn_note(words, point, say, student, tier2, watch, ar=()):
    ell = "Say each word. Students repeat. Point to the picture."
    if ar:
        ell += " Arabic: " + ", ".join(f"{w} {AR2[w]}" for w in ar) + "."
    return _gd(intro=f"In this part we learn 3 words: {', '.join(words)}.", point=point,
               steps=["Say each word. Students repeat it.", "Point to the picture for each word.", "Read the rule together.",
                      "Say the stem: choral, partner, alone."],
               say=say, student=student, ell=ell, tier2=tier2, watch=watch)


# ---------------------------------------------------------------- text
NAME = {2: "halves", 3: "thirds", 4: "quarters", 5: "fifths", 6: "sixths", 7: "sevenths", 8: "eighths", 9: "ninths",
        10: "tenths", 11: "elevenths", 12: "twelfths", 15: "fifteenths", 16: "sixteenths", 20: "twentieths"}


def fs_(n, d):
    return f"{n}/{d}"


def mx(w, n, d):
    """mixed number as text."""
    if n == 0:
        return str(w)
    return f"{w} {n}/{d}" if w else f"{n}/{d}"


def as_mixed(n, d):
    """n/d as a mixed number text (no simplifying)."""
    return mx(n // d, n % d, d)


# ---------------------------------------------------------------- pictures
def bars2(a, b, unit=330, h=46, fs=30, write=False):
    """Two fraction bars of the same length, one under the other: a = (n, d) shaded blue, b = (m, D) shaded orange.
    Lines up the sizes so students see how to make the denominators the same."""
    rows = [R(a[1], a[0], fill=C1, lab=a), R(b[1], b[0], fill=C2, lab=b)]
    return fbars(rows, unit=unit, h=h, fs=fs, gap=14, write=write)


def bars_n(items, unit=330, h=44, fs=30):
    """One bar per fraction, all the same length, each shaded in its own color."""
    cols = [C1, C2, C3, C4]
    return fbars([R(d, n, fill=cols[i % 4], lab=(n, d)) for i, (n, d) in enumerate(items)], unit=unit, h=h, fs=fs, gap=12)


def sumbar(D, parts, nb=None, unit=330, h=48, label=None, write=False, fs=30):
    """Whole bars in D parts, shaded part by part: one color per addend (parts = counts in D-ths)."""
    cols = [C1, C2, C3, C4]
    r = R(D, sum(parts), segs=[(n, cols[i]) for i, n in enumerate(parts)], nb=nb, lab=label)
    return fbars([r], unit=unit, h=h, fs=fs, label=label is not None, write=write)


def mixbars(w, n, d, color=C1, unit=150, h=44, lab=None, fs=28):
    """A mixed number as bars: w full bars then one bar with n parts shaded, side by side."""
    r = R(d, w * d + n, fill=color, nb=w + (1 if n else 0), lab=lab)
    return fbars([r], unit=unit, h=h, fs=fs, bgap=12, label=lab is not None)


def work(items, fs=34):
    """an equation row with write-in boxes (None)."""
    return xeq(items, fs=fs)


def jugs(a, b, unit="L", w=130, h=190, fs=40):
    """Two plain measuring jugs, each filled to a fraction of 1 L, the amount written under each (stacked fraction)."""
    body = ""
    for i, (n, d) in enumerate([a, b]):
        x0 = 20 + i * (w + 90)
        y0 = 10
        body += f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="8" fill="white" stroke="{INK}" stroke-width="2.6"/>'
        body += f'<path d="M{x0+w},{y0+30} q36,8 0,70" fill="none" stroke="{INK}" stroke-width="2.6"/>'
        lv = h * n / d
        body += f'<rect x="{x0+3}" y="{y0+h-lv+1:.1f}" width="{w-6}" height="{lv-4:.1f}" fill="#bfe0f7"/>'
        tw = _tok_w((n, d), fs)
        body += _tok(x0 + w / 2 - tw / 2 - 12, y0 + h + fs * 1.4, (n, d), fs)
        body += T(x0 + w / 2 + tw / 2 - 4, y0 + h + fs * 1.75, unit, fs, "700", INK, "start")
    return svg._svg(2 * w + 90 + 60, round(h + fs * 2.9), body)


def pyramid(bottom, mid=(None, None), top=None, cw=120, ch=96, fs=30):
    """An addition pyramid: each brick is the sum of the 2 bricks under it. Items (n, d), ('m', w, n, d) or None."""
    body = ""
    rows = [list(bottom), list(mid), [top]]
    for r, items in enumerate(rows):
        k = len(items)
        x0 = (3 - k) * cw / 2 + 4
        y0 = 4 + (2 - r) * ch
        for i, it in enumerate(items):
            x = x0 + i * cw
            body += f'<rect x="{x:.1f}" y="{y0}" width="{cw}" height="{ch}" fill="{"#fff8e1" if it is not None else "white"}" stroke="{INK}" stroke-width="2.4"/>'
            if it is not None:
                tw = _tok_w(it, fs)
                body += _tok(x + cw / 2 - tw / 2, y0 + ch / 2, it, fs)
    s = svg._svg(3 * cw + 8, 3 * ch + 8, body)
    return s.replace('<svg ', '<svg data-write="1" ', 1)


# ---------------------------------------------------------------- tools (TOOLS_SPEC.md)
def FB(den, shaded, bars=None):
    d = {"k": "fractionbar", "den": den, "shaded": shaded}
    if bars:
        d["bars"] = bars
    return d


def FL(dens, marks=(), to=1):
    return {"k": "fractionlines", "dens": list(dens), "to": to, "marks": list(marks)}


def NL(den, to=1, frm=0, jumps=None, marks=None):
    d = {"k": "numberline", "from": frm, "to": to, "den": den, "labels": "ends"}
    if jumps:
        d["jumps"] = jumps
    if marks:
        d["marks"] = marks
    return d


def PW(whole, parts):
    return {"k": "partwhole", "whole": whole, "parts": list(parts)}


# ---------------------------------------------------------------- note builders
def conv_note(a, b, intro=None, star="", tell=None, tools=None, watch=None, tier2=None, ar=("denominator", "common denominator"), **kw):
    """Teacher wording for a + b where one denominator is a multiple of the other: convert the other fraction, then
    add. a = (n, d), b = (m, D) in the order of the problem. A total greater than 1 is converted to a mixed number."""
    (n, d), (m, D) = a, b
    big = max(d, D)
    if d <= D:
        k, cn, cd, keep = D // d, n, d, m
    else:
        k, cn, cd, keep = d // D, m, D, n
    ck = cn * k
    s = ck + keep
    steps = [f"Look at the denominators: {d} and {D}.", f"Multiply the numerator and denominator by {k}: {cn}/{cd} = {ck}/{big}." if k > 1 else "The denominators are the same.",
             f"Add the numerators: {n * (big // d)} + {m * (big // D)} = {s}.", f"Keep the denominator: {s}/{big}."]
    if s > big:
        steps.append(f"Convert: {s}/{big} = {as_mixed(s, big)}.")
    na, nb_ = (f"{n * (big // d)}/{big}", f"{m * (big // D)}/{big}")
    student = f"“{cn}/{cd} = {ck}/{big}. {na} + {nb_} = {s}/{big}" + (f" = {as_mixed(s, big)}.”" if s > big else ".”")
    return P(intro or f"In this problem we add {n}/{d} and {m}/{D}.",
             (star + " " if star else "") + f"Make both denominators {big}, then add the numerators." + (" Convert to a mixed number." if s > big else ""), steps,
             f"“{big} is a multiple of {min(d, D)}. Make both denominators {big}.”" + (f" “Is {s}/{big} greater than 1?”" if s > big else ""),
             student,
             "Point to each denominator. Ask: “Same or different?”",
             tier2 or f"Line up a {NAME.get(min(d, D), str(min(d, D)))} bar over a {NAME.get(big, str(big))} bar. Count the parts.",
             watch or (f"Adding the denominators ({n + m}/{d + D}). Response: “The parts do not change size. Keep {big}.”" if s <= big else
                       f"Stopping at {s}/{big}. Response: “The numerator is greater than the denominator. How many wholes?”"),
             tools or [FL([min(d, D), big], [f"{cn}/{cd}"], to=1 if s <= big else 2), FB(big, s)], ar=ar, tell=tell, **kw)


def work2(a, b, conv, ans_d, fs=36, unit=None):
    """Two-line working: line 1 'a + b =', line 2 'conv + conv = answer'. conv = the two converted fractions with
    None for a write-in numerator, e.g. [(None, 6), (1, 6)]; ans_d = the answer's denominator (or an item)."""
    l1 = [a, "+", b, "="]
    l2 = [conv[0], "+", conv[1], "=", (None, ans_d) if isinstance(ans_d, int) else ans_d] + ([unit] if unit else [])
    return col(xeq(l1, fs=fs, write=False), xeq(l2, fs=fs), gap=0)



def work3(a, b, conv, D, fs=34, unit=None):
    """Three-line working for a total greater than 1: 'a + b =', 'conv + conv = __/D', '= __ __/D' (mixed number)."""
    l1 = [a, "+", b, "="]
    l2 = [conv[0], "+", conv[1], "=", (None, D)]
    l3 = ["=", ("m", None, None, D)] + ([unit] if unit else [])
    return col(xeq(l1, fs=fs, write=False), xeq(l2, fs=fs), xeq(l3, fs=fs), gap=0)


def work3w(a, b, conv, D, fs=38, unit=None):
    """Two-line working for a wide exit box: 'a + b = conv + conv', '= __/D = __ __/D'."""
    l1 = [a, "+", b, "=", conv[0], "+", conv[1]]
    l2 = ["=", (None, D), "=", ("m", None, None, D)] + ([unit] if unit else [])
    return col(xeq(l1, fs=fs), xeq(l2, fs=fs), gap=4)


def M(w, n, d):
    return ("m", w, n, d)


def MIX(D):
    """a write-in mixed number: a box for the whole number and a box for the numerator over D."""
    return ("m", None, None, D)


def mfrac_note(w, a, b, intro=None, star="", tell=None, tools=None, watch=None, tier2=None, fr_first=False,
               ar=("mixed number", "partition"), **kw):
    """Teacher wording for a mixed number w a + a fraction b (fr_first: the fraction is written first).
    Partition, convert if the denominators differ, add the fractions, cross a whole if needed, add the whole back."""
    (n, d), (m, D) = a, b
    big = max(d, D)
    na, nb = n * big // d, m * big // D
    s = na + nb
    ww, rem = w + s // big, s % big
    ans = mx(ww, rem, big)
    steps = [f"Partition: {mx(w, n, d)} = {w} + {n}/{d}."]
    if d != D:
        cn, cd = (n, d) if d < D else (m, D)
        steps.append(f"Make both denominators {big}: {cn}/{cd} = {cn * big // cd}/{big}.")
    steps.append(f"Add the fractions: {na}/{big} + {nb}/{big} = {s}/{big}.")
    if s >= big:
        steps.append(f"Convert: {s}/{big} = {as_mixed(s, big)}.")
    steps.append(f"Add the whole numbers: the answer is {ans}.")
    txt = f"{m}/{D} and {mx(w, n, d)}" if fr_first else f"{mx(w, n, d)} and {m}/{D}"
    return P(intro or f"In this problem we add {txt}.",
             (star + " " if star else "") + "Keep the whole number. Add the fractions." + (" Make the denominators the same first." if d != D else ""),
             steps[:5],
             f"“Partition it. The whole number is {w}. Add the fractions.”" if d == D else f"“Make both denominators {big}, then add the fractions.”",
             f"“{na}/{big} + {nb}/{big} = {s}/{big}. The answer is {ans}.”",
             "Point to the whole number, then the fraction. Say “whole number” and “fraction”.",
             tier2 or f"Show {mx(w, n, d)} with bars: {w} full bars and 1 bar in {NAME.get(d, str(d))}. Cover the full bars.",
             watch or f"Dropping the whole number (writing {s}/{big}). Response: “Where did the {w} go? Add it back.”",
             tools or [FB(big, w * big + s, w + 1 + (1 if s >= big else 0)), NL(big, w + 2, w, marks=[mx(w, n, d)])], ar=ar, tell=tell, **kw)


def whole_note(k, w, n, d, intro=None, star="", tell=None, tools=None, ar=("mixed number", "whole number"), extra=None, **kw):
    """Teacher wording for a whole number k (or numbers: list) + a mixed number w n/d: add the whole numbers, keep the fraction."""
    ks = k if isinstance(k, list) else [k]
    tot = w + sum(ks)
    plus = " + ".join(str(x) for x in [w] + ks)
    return P(intro or f"In this problem we add {' and '.join(str(x) for x in ks)} to {mx(w, n, d)}.",
             (star + " " if star else "") + "Add the whole numbers. The fraction stays the same.",
             [f"Partition: {mx(w, n, d)} = {w} + {n}/{d}.", f"Add the whole numbers: {plus} = {tot}.", f"Put the fraction back: {mx(tot, n, d)}."],
             "“Add the whole numbers first. Then put the fraction back.”", f"“{plus} = {tot}. The answer is {mx(tot, n, d)}.”",
             "Point to the whole number and the fraction. Students say each part.",
             "Use whole bars for the whole numbers. Keep the fraction bar to one side.",
             f"Adding the whole number to the numerator ({w} {n + ks[0]}/{d}). Response: “{ks[0]} is a whole number. Add it to the wholes.”",
             tools or [NL(d, tot + 1, 0, marks=[mx(w, n, d)], jumps=[[mx(w, n, d), mx(tot, n, d), "+" + str(sum(ks))]]), PW(mx(tot, n, d), [str(tot), f"{n}/{d}"])],
             ar=ar, tell=tell, **kw)


def same_note(nums, d, intro=None, star="", tell=None, tools=None, watch=None, tier2=None, ar=("numerator", "denominator"), unit="", **kw):
    """Teacher wording for adding 2 or 3 fractions with the same denominator d (numerators nums); converts a total
    greater than 1 to a mixed number."""
    s = sum(nums)
    fr = [f"{n}/{d}" for n in nums]
    nm = NAME.get(d, f"{d}ths")
    steps = [f"The denominators are the same: {nm}.", f"Add the numerators: {' + '.join(str(n) for n in nums)} = {s}.",
             f"Keep the denominator: {s}/{d}."]
    if s > d:
        steps.append(f"Convert: {s}/{d} = {as_mixed(s, d)}.")
    words = " + ".join(f"{n} {nm}" for n in nums)
    return P(intro or f"In this problem we add {' and '.join(fr) if len(fr) == 2 else ', '.join(fr[:-1]) + ' and ' + fr[-1]}{unit}.",
             (star + " " if star else "") + "Same denominator: add the numerators. The denominator stays." + (" Convert to a mixed number." if s > d else ""),
             steps, f"“{words} = ___ {nm}.”" + (f" “Is it greater than 1?”" if s > d else ""),
             f"“{' + '.join(fr)} = {s}/{d}" + (f" = {as_mixed(s, d)}.”" if s > d else ".”"),
             f"Say “{nm}” with the class. Point to each numerator.",
             tier2 or f"Shade the parts on {'a' if s <= d else (s + d - 1) // d} {nm} bar{'s' if s > d else ''}, one color for each fraction.",
             watch or (f"Adding the denominators ({s}/{d * len(nums)}). Response: “The parts stay {nm}. Count how many.”" if s <= d else
                       f"Stopping at {s}/{d}. Response: “How many {nm} make 1 whole? {d}.”"),
             tools or [FB(d, s, max(1, (s + d - 1) // d)), NL(d, max(1, (s + d - 1) // d), 0, jumps=_hops(nums, d))],
             ar=ar, tell=tell, **kw)


def _hops(nums, d):
    """number line jumps for adding fractions with denominator d, starting at 0."""
    out, at = [], 0
    for n in nums:
        out.append([as_mixed(at, d) if at else "0", as_mixed(at + n, d), f"+{n}/{d}"])
        at += n
    return out


def mm_note(a, b, intro=None, star="", tell=None, tools=None, watch=None, tier2=None, ar=("mixed number", "partition"), unit="", **kw):
    """Teacher wording for adding two mixed numbers a = (w1, n1, d1), b = (w2, n2, d2): partition, add the whole numbers,
    convert if the denominators differ, add the fractions, cross a whole if needed, put them together."""
    (w1, n1, d1), (w2, n2, d2) = a, b
    big = max(d1, d2)
    f1, f2 = n1 * big // d1, n2 * big // d2
    s, W_ = f1 + f2, w1 + w2
    ww, rem = W_ + s // big, s % big
    ans = mx(ww, rem, big)
    steps = [f"Add the whole numbers: {w1} + {w2} = {W_}."]
    if d1 != d2:
        cn, cd = (n1, d1) if d1 < d2 else (n2, d2)
        steps.append(f"Make both denominators {big}: {cn}/{cd} = {cn * big // cd}/{big}.")
    steps.append(f"Add the fractions: {f1}/{big} + {f2}/{big} = {s}/{big}.")
    if s >= big:
        steps.append(f"Convert: {s}/{big} = {as_mixed(s, big)}. Add 1 more whole.")
    steps.append(f"Put them together: {ans}{unit}.")
    A, B = mx(w1, n1, d1), mx(w2, n2, d2)
    return P(intro or f"In this problem we add {A} and {B}.",
             (star + " " if star else "") + "Add the whole numbers. Add the fractions." + (" Make the denominators the same first." if d1 != d2 else "")
             + (" The fractions make more than 1." if s >= big else ""),
             steps, "“Partition both. Whole numbers first, then the fractions.”" + (f" “Is {s}/{big} more than 1?”" if s >= big else ""),
             f"“The whole numbers make {W_}. The fractions make {s}/{big}. The total is {ans}.”",
             "Point to the whole numbers, then the fractions. Say “whole numbers” and “fractions”.",
             tier2 or f"Build both with bars: whole bars and {NAME.get(big, str(big))} bars. Group the whole bars together.",
             watch or (f"Writing {W_} {s}/{big}. Response: “{s}/{big} is more than 1. Convert it and add 1 more whole.”" if s >= big else
                       f"Adding the denominators ({W_} {n1 + n2}/{d1 + d2}). Response: “The denominator stays {big}. Add only the numerators.”"),
             tools or [PW(ans, [A, B]), FB(big, (w1 + w2) * big + s, ww + (1 if rem else 0)), NL(big, ww + 1, 0, jumps=[["0", A, ""], [A, ans, "+" + B]])],
             ar=ar, tell=tell, **kw)
