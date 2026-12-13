"""The lesson's own balance, as params for the balance types (lessons/regen/strands/balance.js).

coverage_strands calls
    ok(type, text, svg)                      the match stands only when the lesson's picture is the balance the type draws
                                             (bal_heavy: one tipped balance, or two labeled cube planks; bal_count: one level
                                             balance, or one plank with no label). A child holding two things, two balances
                                             to compare, level scales to pick from: left out.
    wording(type, text, answer, pic, grade)       style ('pka' | 'pkb' | 'k' | 'plank': the lesson's own balance, read from its
                                             picture), ask (heavier | lighter), q (the lesson's question), the tier
                                             (bal_heavy: 1, the Same rung; bal_count: the lesson's cube number), fr, circ.
text is the row text ("prompt | work"); svg the lesson problem's picture.
"""
import re

_BEAM = re.compile(r'<line x1="([-\d.]+)" y1="([-\d.]+)" x2="([-\d.]+)" y2="([-\d.]+)" stroke="#222" stroke-width="([67])" stroke-linecap="round"')
_PLANK = re.compile(r'height="12" rx="4" fill="#c98b4a"')
_LAB = re.compile(r'>(\d+) cubes?</text>')
# the cube numbers of each tier (balance.js RANGE)
RANGE = {"PK": [(1, 2), (3, 5), (6, 7)], "K": [(2, 4), (5, 7), (8, 10)], "G1": [(2, 4), (5, 7), (8, 10)]}


def beams(svg):
    out = []
    for m in _BEAM.finditer(svg or ""):
        y1, y2 = float(m.group(2)), float(m.group(4))
        out.append((m.group(5), "left" if y1 > y2 + 1 else "right" if y2 > y1 + 1 else "level"))
    return out


def style(svg):
    svg = svg or ""
    if _PLANK.search(svg):
        return "plank"
    b = beams(svg)
    if not b:
        return None
    if b[0][0] == "6":
        return "pka"
    if re.search(r'<polygon[^>]*fill="#9aa3ad" stroke="#222" stroke-width="2"', svg):
        return "k"
    return "pkb" if 'fill="#888"' in svg else None


def ok(t, text, svg):
    st, b, planks, labs = style(svg), beams(svg), len(_PLANK.findall(svg or "")), _LAB.findall(svg or "")
    if t == "bal_heavy":
        if st == "plank":
            return planks == 2 and len(labs) == 2 and labs[0] != labs[1]
        return st is not None and len(b) == 1 and b[0][1] != "level"
    if t == "bal_count":
        if st == "plank":
            return planks == 1 and not labs
        return st in ("pkb", "k") and len(b) == 1 and b[0][1] == "level"
    return False


def wording(t, text, answer="", pic=(), grade="K"):
    svg = getattr(pic, "svg", "") or ""
    first = text.split("|")[0].strip() or text.split("|")[1].strip()
    q = re.sub(r"\s*\[PIC\].*$", "", first).strip()
    P = {"style": style(svg) or "k", "q": q}
    if t == "bal_heavy":
        P["ask"] = "lighter" if re.search(r"\blighter\b", q) and not re.search(r"word", q, re.I) else "heavier"
        P["tier"] = 1  # the lesson's own rung: circle one of two (Same); Easier = A/B/C, Harder = two balances
        return P
    m = re.match(r"\s*(\d+)", answer or "")
    n = int(m.group(1)) if m else None
    if re.search(r"balances cubes\.", text) or P["style"] == "pkb":
        P["fr"] = "balances"  # PK: "The apple balances [] cubes." (the lesson's key says "The mass of the apple is 3 cubes.")
    else:
        P["fr"] = "cubes"
    if re.search(r"Circle the number", text):
        P["circ"] = 1
    if n is not None:
        P["tier"] = tier_for(grade, n)
    return P


def tier_for(grade, n):
    """the tier whose cube numbers hold the lesson's n (the nearest one when none does)"""
    rs = RANGE.get(grade, RANGE["K"])
    for i, (lo, hi) in enumerate(rs):
        if lo <= n <= hi:
            return i
    return min(range(len(rs)), key=lambda i: min(abs(n - rs[i][0]), abs(n - rs[i][1])))
