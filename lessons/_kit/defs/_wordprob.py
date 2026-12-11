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
    return f"{n:,}" if n >= 1000 else str(n)


def equation(a):
    """(x, op, y, r, unknown) from an answer like "24 + 15 = ? · ? = 39 apples", "30 + ? = 47 · ? = 17" or
    "? − 12 = 25 · ? = 37 birds"; None when it is not a one-step equation with ?."""
    a = a.replace(" ", " ")
    m = re.search(r"(\?|\d[\d,]*)\s*([+−\-×÷])\s*(\?|\d[\d,]*)\s*=\s*(\?|\d[\d,]*)", a)
    if not m or (m.group(0).count("?") != 1):
        # "Add: 67 + 28 = 95": the result is the unknown
        m2 = re.search(r"(\d[\d,]*)\s*([+−\-×÷])\s*(\d[\d,]*)\s*=\s*(\d[\d,]*)", a)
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


def _art(schema):
    return "an" if schema[:1].lower() in "aeiou" else "a"


def read_line(g=None):
    """Step 1. G1 (Tim, 11 Dec): most students cannot read yet, so the class echoes: the teacher reads a short chunk,
    the class says it back, two times."""
    return "Read it two times. Class echo: teacher reads, class says it back." if g == "g1" else "Read it two times."


ECHO_NOTE = ("Class echo: read the story in short chunks. The class says each chunk back. "
             "Do it two times, then point to the numbers.")
UNDO = "Why? Addition and subtraction undo each other."
COUNT_ON_MAX = 8                      # M12 (Tim, 8 Dec): a gap of 8 or less: count on in small jumps


def _missing(e):
    """(known part, whole, missing part) when the unknown is a part of + or − (6 + ? = 11, ? + 6 = 11, 11 − ? = 6)."""
    x, op, y, r, k = e
    if op == "+" and k in (0, 1):
        return (y if k == 0 else x), r, r - (y if k == 0 else x)
    if op == "−" and k == 1:
        return r, x, x - r
    return None


def steps_for(a, schema, prompt="", g=None):
    """The Read, Circle, Draw, Write, Solve lines for one problem (a list), or None.
    g="g1" or "g3" (L3, Tim 11 Dec): G1 reads as a class echo; missing-number problems follow M12 (count on in small
    jumps when the gap is 8 or less, otherwise the inverse in columns, checked by adding back). × and ÷ (Equal groups,
    Times as many) need g too. g=None keeps the G2 lines exactly as they were."""
    e = equation(a)
    if not e:
        return None
    x, op, y, r, k = e
    if op in "×÷" and not g:              # G2 (6 Dec) had no × ÷ lines: keep its output as it was
        return None
    known = [n for i, n in enumerate((x, y, r)) if i != k]
    shown = ["?" if i == k else _fmt(n) for i, n in enumerate((x, y, r))]
    write = f"{shown[0]} {op} {shown[1]} = {shown[2]}"
    why_ = why(schema, op, k, prompt)
    solve2 = None
    mis = _missing(e) if g else None
    # solve: find the unknown; addition starts from the larger number
    if mis:                               # M12: a missing part
        part, whole, gap = mis
        if gap <= COUNT_ON_MAX:
            solve, check = f"count on from {_fmt(part)} to {_fmt(whole)}: {gap} small jumps", f"{_fmt(part)} + {gap} = {_fmt(whole)}"
        else:
            solve = f"use the inverse, ? = {_fmt(whole)} − {_fmt(part)}"
            solve2 = f"Subtract in columns: {_fmt(whole)} − {_fmt(part)} = {_fmt(gap)}."
            check, why_ = f"add back, {_fmt(part)} + {_fmt(gap)} = {_fmt(whole)}", UNDO
    elif op == "+" and k == 2:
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
    elif op == "×" and k == 2:
        solve, check = f"{_fmt(x)} × {_fmt(y)} = {_fmt(r)}", f"{_fmt(r)} ÷ {_fmt(y)} = {_fmt(x)}"
    elif op == "×":                       # a missing factor: divide the total
        kn = y if k == 0 else x
        solve, check = f"{_fmt(r)} ÷ {_fmt(kn)} = {_fmt(r // kn)}", f"{_fmt(x)} × {_fmt(y)} = {_fmt(r)}"
    elif op == "÷" and k == 2:
        solve, check = f"{_fmt(x)} ÷ {_fmt(y)} = {_fmt(r)}", f"{_fmt(r)} × {_fmt(y)} = {_fmt(x)}"
    elif op == "÷" and k == 0:            # the total is missing: multiply
        solve, check = f"{_fmt(r)} × {_fmt(y)} = {_fmt(x)}", f"{_fmt(x)} ÷ {_fmt(y)} = {_fmt(r)}"
    elif op == "÷":
        solve, check = f"{_fmt(x)} ÷ {_fmt(r)} = {_fmt(y)}", f"{_fmt(x)} ÷ {_fmt(y)} = {_fmt(r)}"
    else:
        return None
    a_, b_ = known
    out = [read_line(g),
           f"Circle {_fmt(a_)} and {_fmt(b_)}.",
           f"Draw {_art(schema)} {schema} bar.",
           f"Write {write}" + ("" if write.endswith("?") else "."),
           f"Solve: {solve}."]
    if solve2:
        out.append(solve2)
    out += [f"Check: {check}.", why_]
    return out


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


def rcdws(L, schemas, extra=None, g=None):
    """Give each listed problem the Read, Circle, Draw, Write, Solve steps for its schema.
    schemas = {"ido": ["Put together", ...], ...}: one schema per problem (None leaves that problem as it is).
    extra = {("ido", 0): {"steps": [...], ...}} for hand-written notes (two-step problems).
    g = "g1" / "g3" (L3): the class echo (G1), M12 for missing numbers, × and ÷ bars, and the matching tools."""
    for sec, lst in schemas.items():
        for p, sc in zip(L[sec], lst):
            if not sc:
                continue
            a = p.get("a", "")
            if isinstance(sc, tuple):
                sc, a = sc
            apply(p, sc, a, g)
    for (sec, i), kw in (extra or {}).items():
        note(L[sec][i], **kw)


def apply(p, schema, a=None, g=None):
    """Write one problem's routine (and, with g, its bar picture and tool). True when it was written."""
    a = p.get("a", "") if a is None else a
    st = steps_for(a, schema, p.get("prompt", ""), g)
    if not st:
        return False
    note(p, steps=st)
    if g:
        e = equation(a)
        extras(p, schema, e, p.get("prompt", ""))
    return True


# ---- L3 (Tim, 11 Dec): bars for Equal groups and Times as many, and the tools that match each routine ----
import html as _html
import json as _json

_INK, _Q = "#111", "#c0392b"


def _lab(x, y, t, fs=15, col=_INK):
    col = _Q if str(t).startswith("?") else col
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}" text-anchor="middle" font-family="Lexend" fill="{col}">{t}</text>'


def _boxes(x0, y, w, n, h, lab, fill):
    """n equal boxes in width w (at most 10 drawn; more show as 4 ... 1 with the count)."""
    out = ""
    if n <= 10:
        bw = w / n
        for i in range(n):
            out += _r(round(x0 + i * bw, 1), y, round(bw, 1), h, fill) + _lab(x0 + (i + .5) * bw, y + h / 2 + 5, lab)
        return out
    bw = w / 6
    for i, t in enumerate([lab, lab, lab, lab, "...", lab]):
        out += (_r(round(x0 + i * bw, 1), y, round(bw, 1), h, fill) if t != "..." else "") + _lab(x0 + (i + .5) * bw, y + h / 2 + 5, t)
    return out


def bar_svg(schema, groups, each, total, label=("", "")):
    """A small bar picture (reusable: the word-problem bank uses it too). groups / each / total are numbers or "?".
    Equal groups: the total on top, equal groups below. Times as many: one bar, then the bar that is n times as long."""
    W, x0 = 300, 64
    g = groups if isinstance(groups, int) else None
    t = lambda v: _fmt(v) if isinstance(v, int) else str(v)
    if schema == "Times as many":
        n = g or 3
        one = (W - x0 - 6) / n
        s = _r(x0, 8, round(one, 1), 30, "#d9efd9") + _lab(x0 + one / 2, 28, t(each))
        s += _boxes(x0, 50, W - x0 - 6, n, 30, t(each), "#fff1c9")
        s += _lab(30, 28, label[0] or "one", 13) + _lab(30, 70, label[1] or (f"{t(groups)} times" if g else "? times"), 13)
        s += (f'<path d="M{x0} 88 v6 H{W - 6} v-6" fill="none" stroke="{_INK}" stroke-width="2"/>' + _lab((x0 + W - 6) / 2, 110, t(total)))
        return f'<svg viewBox="0 0 {W} 116" width="{W}" height="116" xmlns="http://www.w3.org/2000/svg">{s}</svg>'
    n = g or 3
    s = _r(6, 8, W - 12, 30, "#fff1c9") + _lab(W / 2, 28, t(total))
    if g:
        s += _boxes(6, 46, W - 12, n, 30, t(each), "#fff")
    else:                                  # how many groups: one group drawn, the rest to find
        bw = (W - 12) / 4
        s += _r(6, 46, round(bw, 1), 30, "#fff") + _lab(6 + bw / 2, 66, t(each))
        s += f'<rect x="{6 + bw:.1f}" y="46" width="{W - 12 - bw:.1f}" height="30" fill="none" stroke="{_INK}" stroke-width="2" stroke-dasharray="6 4"/>'
        s += _lab(6 + bw + (W - 12 - bw) / 2, 66, "? groups")
    return f'<svg viewBox="0 0 {W} 84" width="{W}" height="84" xmlns="http://www.w3.org/2000/svg">{s}</svg>'


SHARE = re.compile(r"\b(shares?|shared|sharing|equally|between|among|each (?:get|gets|child|friend|person|team))\b", re.I)
GROUPS = re.compile(r"\bhow many (?:bags|boxes|groups|teams|rows|packs|plates|cars|vans|tables|baskets|jars|trays|pots|cups|bottles|boats|buses|shelves|pages|weeks|days)\b|\bin (?:groups|bags|boxes|rows|packs) of\b", re.I)
TIMES = re.compile(r"\btimes (?:as|more|longer|taller|heavier|bigger|older)\b", re.I)


def muldiv_parts(e, schema, prompt=""):
    """(groups, each, total) with "?" for the unknown, from (x, op, y, r, k). For Times as many: (times, one, total)."""
    x, op, y, r, k = e
    q = lambda i, v: "?" if i == k else v
    if schema == "Times as many":
        m = re.search(r"(\d+)\s+times\b", prompt or "")
        tn = int(m.group(1)) if m else None
        if op == "×":
            if tn == x and tn != y:
                return q(0, x), q(1, y), q(2, r)
            return q(1, y), q(0, x), q(2, r)
        return q(1, y), q(2, r), q(0, x)       # total ÷ times = one bar
    if op == "×":
        if each_of(prompt) == x and x != y:    # "15 crayons in a box, 8 boxes": 8 groups of 15
            return q(1, y), q(0, x), q(2, r)
        return q(0, x), q(1, y), q(2, r)
    if GROUPS.search(prompt or "") and not SHARE.search(prompt or ""):
        return q(2, r), q(1, y), q(0, x)       # grouping: x ÷ (each y) = r groups
    return q(1, y), q(2, r), q(0, x)           # sharing: x ÷ (y groups) = r each


def each_of(prompt):
    """The number in each group, from "boxes of 9", "9 in each team", "Each book has 40 pages" (None if unclear)."""
    t = _plain(prompt)
    m = re.search(r"\b(?:of|holds?|has|have)\s+(\d[\d,]*)\b(?=[^.?!]*\beach\b)|\beach\b[^.?!]*?\b(\d[\d,]*)\b|\b(\d[\d,]*)\b[^.?!\d]*\b(?:in |on |for )?each\b"
                  r"|\b(?:\w+s) of (\d[\d,]*)\b|\b(\d[\d,]*)\s+\w+\s+(?:are |is )?(?:in|on|per)\s+(?:a|one|every)\b", t, re.I)
    if not m:
        return None
    return _num(next(v for v in m.groups() if v))


def _tools(h):
    m = re.match(r'\s*<div class="gtools" data-tools="([^"]*)"></div>', h)
    return (_json.loads(_html.unescape(m.group(1))) if m else []), (h[m.end():] if m else h)


def add_tool(p, tool):
    """Put a tool first in the problem's tools row (replacing one of the same kind)."""
    h = str(p.get("guide", ""))
    ts, rest = _tools(h)
    ts = [tool] + [t for t in ts if not (isinstance(t, dict) and t.get("k") == tool["k"] and t.get("mode") == tool.get("mode"))]
    p["guide"] = f'<div class="gtools" data-tools="{_html.escape(_json.dumps(ts, ensure_ascii=False))}"></div>' + rest


def put_pic(p, svg):
    """The bar picture right under the How to do it list (one only)."""
    h = re.sub(r'<div class="wpbar">.*?</svg></div>', '', str(p.get("guide", "")), flags=re.S)
    i = h.find("<h4>How to do it</h4>")
    j = h.find("</ol>", i) if i >= 0 else -1
    if j >= 0:
        h = h[:j + 5] + f'<div class="wpbar">{svg}</div>' + h[j + 5:]
    p["guide"] = h


def extras(p, schema, e, prompt=""):
    """The tool (and, for × and ÷, the bar picture) that goes with the routine."""
    x, op, y, r, k = e
    if op in "×÷":
        gr, ea, to = muldiv_parts(e, schema, prompt)
        put_pic(p, bar_svg(schema, gr, ea, to))
        if schema == "Equal groups":
            mode = "equal" if to == "?" else ("share" if ea == "?" else "group")
            add_tool(p, {"k": "barmodel", "mode": mode, "groups": gr, "each": ea, "total": to})
        return
    mis = _missing(e)
    if not mis:
        return
    part, whole, gap = mis
    if gap <= COUNT_ON_MAX:                # a short number line that shows both numbers, small jumps of 1
        lo, hi = max(0, part - 2), whole + 2
        add_tool(p, {"k": "numberline", "from": lo, "to": hi, "step": 1, "labels": "all",
                     "jumps": [[n, n + 1, "+1"] for n in range(part, whole)]})
    else:
        add_tool(p, {"k": "column", "op": "-", "a": whole, "b": part, "mode": "steps"})


# ---- the automatic pass (L3, Tim 11 Dec: every other one-step word problem the tool can handle) ----
CMP = re.compile(r"\b((?:more|fewer|less) (?:\w+ )?than|more than|fewer than|less than|longer than|shorter than|taller than|heavier than|lighter than|older than|"
                 r"younger than|how many more|how much more|how many fewer|how much less|how many less|how much longer|"
                 r"how much shorter|how much taller|how much heavier|how much lighter|difference|longer|shorter|taller)\b", re.I)
ASKS = re.compile(r"\b(how many|how much|how long|how far|how tall|how heavy|find how|find the (?:total|cost|difference|length|mass|number|height))\b", re.I)
SKIP = re.compile(r"\b(step 1|step 2|then|change|half|halves|double|quarter|third|o'clock|minutes?|hours?|estimate|round|true or false|which)\b|[:/]\d|\d\.\d", re.I)
EQS = re.compile(r"(?:\?|\d[\d,]*)\s*[+−\-×÷]\s*(?:\?|\d[\d,]*)\s*=")
DONE = []                                  # (lesson id, section, index, schema) written by auto(), for the report


def _plain(s):
    return re.sub(r"\s+", " ", _html.unescape(re.sub(r"<[^>]+>", " ", str(s or "")))).strip()


def schema_of(prompt, op):
    if op in "×÷":
        return "Times as many" if TIMES.search(prompt) else "Equal groups"
    return "Compare" if CMP.search(prompt) else ("Put together" if op == "+" else "Take away")


ODD = re.compile(r"\b(divide|multiply|how many (?:hundreds|tens|thousands|ones)|long and|wide|menu|flavou?rs|choices|"
                 r"combinations|ways|meals|outfits|perimeter|area|side|digit|place)\b", re.I)


def infer(t, a):
    """The one-step equation behind a bare answer ("440 seats") from the story's 2 numbers, when only one fits."""
    nums = [_num(n) for n in re.findall(r"(?<![\d.])\d[\d,]*(?![\d.])", t)]
    got = re.findall(r"(?<![\d.])\d[\d,]*(?![\d.])", a)
    if len(nums) != 2 or not got or len({_num(n) for n in got}) != 1:
        return None
    n = _num(got[0])
    p, q = nums
    big, small = max(p, q), min(p, q)
    fits = []
    if p + q == n: fits.append(f"{p} + {q} = {n}")
    if big - small == n and big != small: fits.append(f"{big} − {small} = {n}")
    if p * q == n and p > 1 and q > 1: fits.append(f"{p} × {q} = {n}")
    if small > 1 and big % small == 0 and big // small == n: fits.append(f"{big} ÷ {small} = {n}")
    return fits[0] if len(fits) == 1 else None


def story(p):
    """(schema, equation) when the problem is a one-step story whose answer the routine can write, else None."""
    t = _plain(p.get("prompt"))
    a = str(p.get("a", ""))
    if str(p.get("multistep")) == "True" or not t or not ASKS.search(t) or SKIP.search(t) or SKIP.search(a):
        return None
    if len([x for x in re.split(r"(?<=[.?!])\s+", t) if x.strip()]) < 2 or len(EQS.findall(a)) > 1:
        return None
    if not EQS.findall(a):
        a = infer(t, a)
        if not a:
            return None
    e = equation(a)
    if not e:
        return None
    x, op, y, r, k = e
    nums = {_num(n) for n in re.findall(r"\d[\d,]*", t)}
    if any(v not in nums for i, v in enumerate((x, y, r)) if i != k):
        return None                        # the answer's numbers must be the story's numbers
    if op in "×÷" and ODD.search(t):
        return None                        # place value, area, perimeter and how-many-ways problems are not equal groups
    if op == "÷" and x % y or op == "×" and x * y != r or op == "+" and x + y != r or op == "−" and x - y != r:
        return None
    return schema_of(t, op), e, a


def auto(L, g):
    """The routine on every one-step story not yet written by hand (How to do it without "Read it two times")."""
    n = 0
    for sec in ("prereq", "ido", "wedo", "youdo", "exit"):
        for i, p in enumerate(L.get(sec) or []):
            if not isinstance(p, dict) or "Read it two times" in str(p.get("guide", "")):
                continue
            s = story(p)
            if s and apply(p, s[0], s[2], g):
                DONE.append((L.get("id"), sec, i, s[0])); n += 1
    return n


# ---- house words (Tim, 11 Dec): "groups of" (not "lots of") and "jump" (not "hop") in G1 and G3 ----
_HOUSE = [(re.compile(r"\b([Ll])ots of\b"), lambda m: ("G" if m.group(1) == "L" else "g") + "roups of"),
          (re.compile(r"\b([Hh])op(s|ped|ping)?\b"),
           lambda m: ("J" if m.group(1) == "H" else "j") + "ump" + {"s": "s", "ped": "ed", "ping": "ing"}.get(m.group(2) or "", ""))]
_TAG = re.compile(r"(<[^>]*>)")
NOKEY = {"k", "mode", "img", "kind", "key", "id", "slug", "cls", "class", "type", "tool", "src"}


def house_text(s, hops=True):
    if not isinstance(s, str) or not re.search(r"(?i)\blots of\b|\bhop", s):
        return s
    parts = _TAG.split(s)
    for i in range(0, len(parts), 2):      # text only: tags and their attributes stay as they are
        for rx, fn in (_HOUSE if hops else _HOUSE[:1]):
            parts[i] = rx.sub(fn, parts[i])
    return "".join(parts)


def house(x, hops=True):
    """Every text in a lesson (nested dicts and lists, strings, guide notes) with the house words. hops=False keeps
    "hop" (the multiply and divide by 10 and 100 digit pictures)."""
    if isinstance(x, dict):
        for k in list(x.keys()):
            if k not in NOKEY:
                x[k] = house(x[k], hops)
        return x
    if isinstance(x, list):
        x[:] = [house(v, hops) for v in x]
        return x
    if isinstance(x, tuple):
        return tuple(house(v, hops) for v in x)
    if isinstance(x, str):
        n = house_text(x, hops)
        if n is not x and n != x and hasattr(x, "kw"):
            n2 = type(x)(n); n2.kw = x.kw; return n2
        return n
    return x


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


# ---- hand-written lines (L3): the same routine for two-step, money and change stories ----
def R(g, circle, *rest):
    """Read (G1: class echo) and Circle, then the lesson's own lines."""
    return [read_line(g), f"Circle {circle}."] + list(rest)


def two(g, circle, b1, e1, b2, e2, why_):
    """A two-step story: one bar per step."""
    return R(g, circle, f"Draw {_art(b1)} {b1} bar.", f"Step 1: {e1}.", f"Draw {_art(b2)} {b2} bar.", f"Step 2: {e2}.",
             f"Why? {why_}")


def mis(g, part, whole, schema="Take away", circle=None, pre=(), why_=None, unit=""):
    """A missing part (change, the other piece): part + ? = whole, solved by M12 (count on, or the inverse)."""
    st = steps_for(f"{part} + ? = {whole} · ? = {whole - part}", schema, "", g)
    if circle:
        st[1] = f"Circle {circle}."
    st[2:2] = list(pre)
    if why_ and st[-1] != UNDO:
        st[-1] = f"Why? {why_}"
    return st


LEARN_ROUTINE = ("Read, Circle, Draw, Write, Solve, every word problem. Name the bar: Put together, Take away, Compare, "
           "Equal groups or Times as many. Check with the inverse. End with “Why? Point to ...”.")
LEARN_ROUTINE_G1 = ("Read, Circle, Draw, Write, Solve, every word problem. Read it as a class echo: you read a short chunk, "
              "the class says it back, two times. Name the bar: Put together, Take away or Compare. Check with the "
              "inverse. End with “Why? Point to ...”.")


def learn(L, g, rule=None):
    """The Learn slide rule and the Learn guide's Routine line for a word-problem lesson."""
    if rule is not None:
        L["intro"]["rule"] = rule
    gd = L.get("guide") or {}
    r = LEARN_ROUTINE_G1 if g == "g1" else LEARN_ROUTINE
    h = str(gd.get("Learn", ""))
    new = f"<h4>Routine</h4><p>{r}</p>"
    h2, n = re.subn(r"<h4>Routine</h4>\s*<p>.*?</p>", lambda m: new, h, count=1, flags=re.S)
    gd["Learn"] = h2 if n else h + new
    L["guide"] = gd
