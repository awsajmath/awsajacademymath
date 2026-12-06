"""Word-problem teaching rewrite (Tim, 6 Dec, mockup rewrite-2; branch rewrite-wordprob).

One routine on every word problem: Read, Circle, Draw, Write, Solve. Plain schema names: Put together, Take away,
Compare, Equal groups, Times as many. No key-word rules. Each "How to do it" line is one short action (at most 8
words; an equation counts as one word), and the last line is a Why prompt the student answers by pointing.
Addition is solved from the larger number. The bar model is the picture on every worked example.

    import defs._wordprob as WP
    WP.rcdws(L, {"ido": ["Put together", "Take away", "Compare"], ...})   # after finish(L), last in the def
"""
import re

ROUTINE = "Read, Circle, Draw, Write, Solve."
ORDER = ['Introduce', 'Teaching point', 'How to do it', 'Teacher words', 'Students say', 'Tell students', 'ELL access',
         'Tier 2-3 access', 'Watch for', 'If stuck', 'This shows']
WHY = {"Put together": "Why? Point to the whole.",
       "Take away": "Why? Point to the part we find.",
       "Compare": "Why? Point to the gap.",
       "Equal groups": "Why? Point to one group.",
       "Times as many": "Why? Point to one bar."}
OPS = {"+": "+", "−": "−", "-": "−", "×": "×", "÷": "÷"}


def _num(t):
    return int(t.replace(",", ""))


def _fmt(n):
    return f"{n:,}" if n >= 10000 else str(n)


def equation(a):
    """(x, op, y, r, unknown) from an answer like "24 + 15 = ? · ? = 39 apples", "30 + ? = 47 · ? = 17" or
    "? − 12 = 25 · ? = 37 birds"; None when it is not a one-step equation with ?."""
    a = a.replace(" ", " ")
    m = re.search(r"(\?|\d[\d,]*)\s*([+−\-×÷])\s*(\?|\d[\d,]*)\s*=\s*(\?|\d[\d,]*)", a)
    if not m or (m.group(0).count("?") != 1):
        # "Add: 67 + 28 = 95": the result is the unknown
        m2 = re.search(r"(\d[\d,]*)\s*([+−\-])\s*(\d[\d,]*)\s*=\s*(\d[\d,]*)", a)
        if not m2:
            return None
        return _num(m2.group(1)), OPS[m2.group(2)], _num(m2.group(3)), _num(m2.group(4)), 2
    x, op, y, r = m.group(1), OPS[m.group(2)], m.group(3), m.group(4)
    ans = re.search(r"\?\s*=\s*(\d[\d,]*)", a[m.end():]) or re.search(r"=\s*(\d[\d,]*)", a[m.end():])
    if not ans:
        return None
    v = _num(ans.group(1))
    vals = [None if t == "?" else _num(t) for t in (x, y, r)]
    k = vals.index(None)
    vals[k] = v
    return vals[0], op, vals[1], vals[2], k


def steps_for(a, schema, prompt=""):
    """The Read, Circle, Draw, Write, Solve lines for one problem (a list), or None."""
    e = equation(a)
    if not e:
        return None
    x, op, y, r, k = e
    known = [n for i, n in enumerate((x, y, r)) if i != k]
    shown = ["?" if i == k else _fmt(n) for i, n in enumerate((x, y, r))]
    write = f"{shown[0]} {op} {shown[1]} = {shown[2]}"
    # solve: find the unknown; addition starts from the larger number
    if op == "+" and k == 2:
        big, small = max(x, y), min(x, y)
        solve, check = f"{_fmt(big)} + {_fmt(small)} = {_fmt(r)}", f"{_fmt(r)} − {_fmt(y)} = {_fmt(x)}"
    elif op == "+":                       # a missing part: whole take away the known part
        part = y if k == 0 else x
        solve, check = f"{_fmt(r)} − {_fmt(part)} = {_fmt(r - part)}", f"{_fmt(max(x, y))} + {_fmt(min(x, y))} = {_fmt(r)}"
    elif op == "−" and k == 2:
        solve, check = f"{_fmt(x)} − {_fmt(y)} = {_fmt(r)}", f"{_fmt(max(r, y))} + {_fmt(min(r, y))} = {_fmt(x)}"
    elif op == "−" and k == 0:            # start unknown: the parts make the whole
        solve, check = f"{_fmt(max(y, r))} + {_fmt(min(y, r))} = {_fmt(x)}", f"{_fmt(x)} − {_fmt(y)} = {_fmt(r)}"
    elif op == "−":
        solve, check = f"{_fmt(x)} − {_fmt(r)} = {_fmt(y)}", f"{_fmt(x)} − {_fmt(y)} = {_fmt(r)}"
    else:
        return None
    a_, b_ = known
    return ["Read it two times.",
            f"Circle {_fmt(a_)} and {_fmt(b_)}.",
            f"Draw a {schema} bar.",
            f"Write {write}" + ("" if write.endswith("?") else "."),
            f"Solve: {solve}.",
            f"Check: {check}.",
            why(schema, op, k, prompt)]


def why(schema, op, k, prompt=""):
    """The pointing prompt: the whole, the missing part, the gap or the longer bar."""
    if schema in ("Put together", "Take away"):
        whole = (op == "+" and k == 2) or (op == "−" and k == 0)
        return "Why? Point to the whole." if whole else "Why? Point to the missing part."
    if schema == "Compare" and k == 2 and ("find the length" in prompt.lower() or op == "+"):
        return "Why? Point to the longer bar." if op == "+" else "Why? Point to the shorter bar."
    return WHY[schema]


def body(v):
    if isinstance(v, (list, tuple)):
        return "<ol>" + "".join(f"<li>{i}</li>" for i in v) + "</ol>"
    return f"<p>{v}</p>"


def setsec(h, head, v):
    """Put one section (<h4>head</h4> + body) into a guide note, in place, keeping its tools and best rows."""
    new = f"<h4>{head}</h4>{body(v)}"
    pat = re.compile(r"<h4>" + re.escape(head) + r"</h4>\s*(?:<p>.*?</p>|<ol>.*?</ol>)", re.S)
    if pat.search(h):
        return pat.sub(lambda m: new, h, count=1)
    later = ORDER[ORDER.index(head) + 1:] if head in ORDER else []
    for nx in later:
        i = h.find(f"<h4>{nx}</h4>")
        if i >= 0:
            return h[:i] + new + h[i:]
    for tail in ('<details class="gsupport"', '<div class="gbest"'):
        i = h.find(tail)
        if i >= 0:
            return h[:i] + new + h[i:]
    return h + new


def note(p, **sec):
    """Change sections of one problem's guide note: note(p, steps=[...], tell="...")."""
    keys = {'intro': 'Introduce', 'point': 'Teaching point', 'steps': 'How to do it', 'say': 'Teacher words',
            'student': 'Students say', 'tell': 'Tell students', 'ell': 'ELL access', 'tier2': 'Tier 2-3 access',
            'watch': 'Watch for', 'reveals': 'This shows'}
    h = str(p.get("guide", ""))
    for k, v in sec.items():
        h = setsec(h, keys[k], v)
    p["guide"] = h


def rcdws(L, schemas, extra=None):
    """Give each listed problem the Read, Circle, Draw, Write, Solve steps for its schema.
    schemas = {"ido": ["Put together", ...], ...}: one schema per problem (None leaves that problem as it is).
    extra = {("ido", 0): {"steps": [...], ...}} for hand-written notes (two-step problems)."""
    for sec, lst in schemas.items():
        for p, sc in zip(L[sec], lst):
            if not sc:
                continue
            a = p.get("a", "")
            if isinstance(sc, tuple):
                sc, a = sc
            st = steps_for(a, sc, p.get("prompt", ""))
            if st:
                note(p, steps=st)
    for (sec, i), kw in (extra or {}).items():
        note(L[sec][i], **kw)


# ---- small pictures for the Learn words (the picture first, then the word) ----
def _svg(inner):
    return f'<svg viewBox="0 0 120 70" width="96" height="58" xmlns="http://www.w3.org/2000/svg">{inner}</svg>'


def _r(x, y, w, h, fill="#fff", stroke="#111"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="3"/>'


PIC = {
    "bar model": _svg(_r(6, 8, 108, 24) + _r(6, 38, 66, 24, "#f8d7d7") + _r(72, 38, 42, 24, "#d9efd9")),
    "whole": _svg(_r(6, 8, 108, 24, "#ffe9a8") + _r(6, 38, 66, 24) + _r(72, 38, 42, 24)),
    "part": _svg(_r(6, 8, 108, 24) + _r(6, 38, 66, 24, "#ffe9a8") + _r(72, 38, 42, 24)),
    "compare": _svg(_r(6, 8, 108, 24) + _r(6, 38, 66, 24) + '<rect x="72" y="38" width="42" height="24" fill="none" stroke="#c0392b" stroke-width="3" stroke-dasharray="6 4"/>'),
    "difference": _svg(_r(6, 8, 108, 24) + _r(6, 38, 66, 24) + '<rect x="72" y="38" width="42" height="24" fill="#ffe9a8" stroke="#c0392b" stroke-width="3" stroke-dasharray="6 4"/>'),
    "longer": _svg(_r(6, 8, 108, 24, "#ffe9a8") + _r(6, 38, 66, 24)),
    "shorter": _svg(_r(6, 8, 108, 24) + _r(6, 38, 66, 24, "#ffe9a8")),
    "equation": _svg('<text x="60" y="46" font-size="26" text-anchor="middle" font-family="Lexend">5 + ? = 8</text>'),
    "unknown": _svg(_r(30, 12, 60, 46, "#fff", "#c0392b") + '<text x="60" y="47" font-size="34" text-anchor="middle" fill="#c0392b" font-family="Lexend">?</text>'),
}


def vpics(L, words=None):
    """Put the pictures for the lesson's Learn words (those PIC has) into L["intro"]["vpics"]."""
    want = words or [w for w, _ in L["intro"]["vocab"]]
    L["intro"]["vpics"] = {w: PIC[w] for w in want if w in PIC}
