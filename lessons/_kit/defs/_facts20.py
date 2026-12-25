"""Shared helpers for the 6 facts and word problem lessons Tim asked for on 25 Dec 2026 (Grade 1: Find the missing
number within 20 and 3 word problem lessons; Grade 2: Add within 20: pick a fast way, Subtract within 20: think of the
add fact). Not a lesson (the leading underscore keeps it from auto-loading).

One problem is written once, as its equation and its words. From that this file makes the slide, the teacher note, the
support card, the 3 Best tools and the no-writing way, all with the problem's own numbers. The same record also makes
the written Steps, the Class echo, the Tier 2-3 line and the teacher notes of the slides (new_lesson_parts.py).

An equation is (x, op, y, r, k): x op y = r and k says which one is missing (0 x, 1 y, 2 r)."""
import svg
from lessons import _gd, set_best, set_support_tools, set_nopencil
from defs._g2_w09 import bm, cmp
from defs._yb18 import finish_warm, guide, wq, Wm, calc, fr, frs, big, pick, TF, vis  # noqa: F401
import re
from defs._gapg1 import S, W, warm_guides, TF as TENF, NL, PW, BARPW, BARCMP, CNT, BUN  # noqa: F401

INK, REDC, YELC = "#222", "#d62828", "#f2c300"
SECS = ("prereq", "ido", "wedo", "youdo", "exit")


class Eq:
    """x op y = r with one number missing."""
    def __init__(s, x, op, y, r, k):
        assert (x + y if op == "+" else x - y) == r, (x, op, y, r)
        s.x, s.op, s.y, s.r, s.k = x, op, y, r, k
        s.ans = (x, y, r)[k]
        s.whole = r if op == "+" else x
        s.parts = [x, y] if op == "+" else [y, r]
        slot = {"+": (0, 1, "w"), "−": ("w", 0, 1)}[op][k]
        s.miss = "whole" if slot == "w" else "part"
        s.slot = slot
        s.known = None if s.miss == "whole" else s.parts[1 - slot]

    def text(s, q="?", flip=False):
        v = [q if i == s.k else str(n) for i, n in enumerate((s.x, s.y, s.r))]
        return f"{v[2]} = {v[0]} {s.op} {v[1]}" if flip else f"{v[0]} {s.op} {v[1]} = {v[2]}"

    def full(s, flip=False, br=False):
        return s.text(f"[{s.ans}]" if br else str(s.ans), flip)

    def bar(s, W=380, h=46):
        if s.miss == "whole": return bm("?", s.parts, W=W, h=h)
        p = list(s.parts); p[s.slot] = "?"
        return bm(s.whole, p, widths=s.parts, W=W, h=h)

    def bartool(s):
        if s.miss == "whole": return BARPW("?", s.parts)
        p = list(s.parts); p[s.slot] = "?"
        return BARPW(s.whole, p)

    def pwtool(s):
        t = s.bartool(); return PW(t["whole"], t["parts"])

    def line(s):
        """the number line set-up: count on to the whole, or from the known part to the whole."""
        if s.miss == "whole": a, n = max(s.parts), min(s.parts); return NL(0, 20, [a, a + n, f"+{n}"], marks=[a])
        return NL(0, 20, [s.known, s.whole, f"+{s.ans}"], marks=[s.known, s.whole])

    def counters(s):
        a, b = s.parts if s.miss == "whole" else (s.known, s.ans)
        if s.miss == "whole": a, b = max(a, b), min(a, b)
        return TENF(a, b)


gdn = _gd


def near(n):
    lo = max(0, n - 1); return [lo, lo + 1, lo + 2]


def show_card(n, tool, what="the answer", when=None):
    return dict(mode="hold_up", card="fingers" if n <= 10 else "number", choices=near(n), answer=n, tool=tool,
                prompt=(f"Show {what} on your fingers or a card." if n <= 10 else f"Show {what} with your number cards."),
                correct_when=when or f"Shows {n} ({'fingers or the %d card' % n if n <= 10 else 'the number cards'}).")


def word_card(words, ans, tool, prompt=None):
    return dict(mode="hold_up", card="word", choices=words, answer=ans, tool=tool,
                prompt=prompt or f"Show {' or '.join(words)}.", correct_when=f"Shows {ans}.")


def two_frames(a, b, cell=34, gap=26, fill=False, pad=0):
    """2 ten frames with a red counters and b yellow counters. fill: the yellow counters first fill the first frame."""
    b1 = ""
    cells = [(f, r, c) for f in (0, 1) for r in (0, 1) for c in range(5)]
    red = cells[:a]
    yel = cells[a:a + b] if fill else cells[10:10 + b]
    for f, r, c in cells:
        x, y = 4 + pad + f * (5 * cell + gap) + c * cell, 4 + r * cell
        b1 += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="{INK}" stroke-width="2.2"/>'
        col = REDC if (f, r, c) in red else YELC if (f, r, c) in yel else None
        if col: b1 += f'<circle cx="{x+cell/2}" cy="{y+cell/2}" r="{cell*.38:.1f}" fill="{col}" stroke="{INK}" stroke-width="1.8"/>'
    return svg._svg(10 * cell + gap + 8 + 2 * pad, 2 * cell + 8, b1)


def jump_line(a, b, lo=0, hi=20, unit=30):
    """a number line with a and b marked and one dashed jump with a ? (the mockup's We Do picture)."""
    x = lambda n: 22 + (n - lo) * unit
    s = f'<line x1="8" y1="86" x2="{x(hi)+14}" y2="86" stroke="{INK}" stroke-width="3"/>'
    for n in range(lo, hi + 1):
        s += f'<line x1="{x(n)}" y1="76" x2="{x(n)}" y2="96" stroke="{INK}" stroke-width="2.4"/>'
        if n in (a, b) or n % 5 == 0 and min(abs(n - a), abs(n - b)) > 1:
            s += f'<text x="{x(n)}" y="122" font-family="Andika, sans-serif" font-size="24" font-weight="{700 if n in (a, b) else 400}" text-anchor="middle">{n}</text>'
    m = (x(a) + x(b)) / 2
    s += (f'<path d="M{x(a)} 80Q{m} 0 {x(b)} 80" fill="none" stroke="#c0392b" stroke-width="3" stroke-dasharray="8 6"/>'
          f'<text x="{m}" y="28" font-family="Andika, sans-serif" font-size="28" font-weight="700" fill="#c0392b" text-anchor="middle">?</text>'
          f'<circle cx="{x(a)}" cy="86" r="8" fill="#1f5fa8"/><circle cx="{x(b)}" cy="86" r="8" fill="white" stroke="#1f5fa8" stroke-width="3"/>')
    return svg._svg(x(hi) + 22, 130, s)


# ------------------------------------------------------------------ one problem = one record
def rec(prob, note, sup, best, np, steps, echo, tier, g3):
    """prob: the slide (prompt, svg, work, a ...). note: the teacher note (_gd fields). sup: S(...). best: 3 tools.
    np: the no-writing way. steps: goal, steps, why, say, answer (and pictures). echo: "idea | answer". tier: the Tier 2-3
    line. g3: (say, ask, right, mistake) for the slide."""
    return dict(prob=prob, note=note, sup=sup, best=best, np=np, steps=steps, echo=echo, tier=tier, g3=g3)


# ------------------------------------------------------------------ the same problem with new numbers (quizzes and tests)
def _wholes(e):
    """new whole and parts of the same size: within 10 stays within 10, past 10 stays between 11 and 18."""
    big = e.whole > 10
    return [(w, p) for w in (range(11, 19) if big else range(6, 11)) for p in range(3 if big else 2, 10)
            if (3 if big else 2) <= w - p <= 9 and w != 2 * p and w != e.whole and p not in e.parts]


def _remake_eq(e, rng):
    w, p = rng.choice(_wholes(e))
    return Eq(p, "+", w - p, w, e.k) if e.op == "+" else Eq(w, "−", p, w - p, e.k)


def _retext(t, e, n):
    """the story with the new numbers in the places of the old ones."""
    m = {str(a): str(b) for a, b in zip((e.x, e.y, e.r), (n.x, n.y, n.r))}
    return re.sub(r"\d+", lambda k: m[k.group()], t)


def with_remake(make, own):
    """make(rng) gives (the record with new numbers, its answer for a test: the number first, then the check).
    own: that answer for the lesson's numbers."""
    def deco(r):
        r["remake"], r["test_a"] = make, own
        return r
    return deco


def P(i, *a):
    """keep a problem's place readable in the defs."""
    return a[0] if len(a) == 1 else a


def assemble(L, recs, warm, warm_notes, warm_best, warm_np, warm_tier2):
    """put the records into the lesson: slides, notes, support cards, Best tools and no-writing ways."""
    for sec in SECS:
        L[sec] = []
        for r in recs[sec]:
            p = dict(r["prob"]); p["guide"] = _gd(tools=r["best"], support=dict(r["sup"]), **r["note"]); L[sec].append(p)
            if sec != "prereq": p.setdefault("multistep", False)
    finish_warm(L, warm, warm_tier2)
    warm_guides(L, warm_notes)
    set_best(L, dict(warm=warm_best, **{s: [r["best"] for r in recs[s]] for s in SECS}))
    set_support_tools(L, dict(warm=[(b[0], b[1]) for b in warm_best], **{s: [(r["best"][1], r["best"][0]) for r in recs[s]] for s in SECS}))
    set_nopencil(L, dict(warm=warm_np, **{s: [r["np"] for r in recs[s]] for s in SECS}))
    L["_recs"] = recs


def tidy_quotes(s): return "“" + s + "”"


# ------------------------------------------------------------------ number sentences with one missing number
def lead(n):
    return "8 and what make 11?" if n is None else ""


def missing(e, flip=False, pic="bar", prompt="Find the missing number.", intro=None, small=None, g3=None, fin=None, **kw):
    """8 + ? = 11, 15 − ? = 8 or ? − 4 = 9: whole missing, add the parts; part missing, count on from the part."""
    q, full = e.text(flip=flip), e.full(flip)
    box = e.text("{B}", flip)
    prob = dict(prompt=prompt, svg=e.bar() if pic == "bar" else jump_line(e.known, e.whole), work=fr(box), a=f"{full} · ? = {e.ans}", **kw)
    a, b = e.parts
    if e.miss == "whole":
        B, s = max(a, b), min(a, b)
        note = dict(intro=intro or f"In this problem the whole is missing: {q}.", point=f"{a} and {b} are the 2 parts. The whole is missing, so we add the parts.",
                    steps=[f"The parts are {a} and {b}.", "The ? is on the whole.", f"Add the parts: {B} + {s} = {e.ans}.", f"Write {e.ans} in the box."],
                    say="“Is the ? on the whole or on a part?”", student=f"“The whole is {e.ans}. {full}.”", ell=f"Frame: “The parts are {a} and {b}. The whole is ___.”",
                    tier2=f"Build {a} red cubes and {b} yellow cubes. Push them together and count.",
                    watch=f"Writing {abs(a-b)} (takes away because of the − sign). Response: “{x_first(e)} It is the whole. Add.”" if e.op == "−" else f"Writing {abs(a-b)}. Response: “The whole is all of it. Add the parts.”")
        sup = S([f"Make a tower of {a} red cubes and a tower of {b} yellow cubes.", "Put the 2 towers together.", f"Count all the cubes: {e.ans}."],
                [f"Draw the bar: ? on top, {a} and {b} below.", f"Start at {B} on a number line. Jump {s} to {e.ans}."], f"“The parts are {a} and {b}. The whole is missing, so add: {B} + {s} = {e.ans}.”", [e.bartool()])
        st = dict(goal=f"We find: the missing number in {q}.", steps=[f"The parts are {a} and {b}. The ? is the whole.", f"Add the parts: {B} + {s}.", f"Start at {B}. Count on {s}.", f"So {full}."],
                  why=f"The whole is missing. We add the 2 parts. Check: {e.ans} − {b} = {a}.", say=[f"The parts are {a} and {b}.", f"{B} + {s} = {e.ans}.", f"The missing number is {e.ans}."], answer=f"{full}. The missing number is {e.ans}.")
        echo = f"The parts are {a} and {b}. / The *whole* is missing, / so I add. | {B} + {s} = [{e.ans}]. / {e.full(flip, True)}."
        tier = small or f"Smaller: ? − 2 = 3 first. Then {q}."
        g = g3 or ("The question mark is on the whole, so add.", f"What is {B} + {s}?", None, f"Writes {abs(a-b)}, taking away.")
        np = show_card(e.ans, e.bartool(), "the missing number")
    else:
        kn, w, n = e.known, e.whole, e.ans
        cnt = ", ".join(str(i) for i in range(kn + 1, w + 1))
        note = dict(intro=intro or f"In this problem a part is missing: {q}.", point=f"{w} is the whole and {kn} is one part. A part is missing, so we count on from {kn} to {w}.",
                    steps=[f"The whole is {w}.", f"One part is {kn}.", f"Count on from {kn} to {w}: {cnt}.", f"That is {n} jumps. Write {n} in the box."],
                    say=f"“{kn} and what make {w}?”", student=f"“{kn} and {n} make {w}. {full}.”", ell=f"Frame: “{kn} and ___ make {w}.”",
                    tier2=f"Make a tower of {kn} cubes. Add yellow cubes 1 at a time until there are {w}. Count the yellow cubes.",
                    watch=(f"Writing {w+kn} (adds the 2 numbers). Response: “{w} is the whole. Find the other part.”" if e.op == "+" else
                           f"Writing {w+kn} (adds). Response: “{w} is the whole. We need a part, so it is less than {w}.”"))
        sup = S([f"Make a tower of {kn} red cubes.", f"Add yellow cubes until there are {w}.", f"Count the yellow cubes: {n}."],
                [f"Draw the bar: {w} on top, {kn} and ? below.", f"Draw a number line. Jump from {kn} to {w}: {n} jumps."], f"“{kn} and what make {w}? {kn} and {n} make {w}.”", [e.bartool()])
        st = dict(goal=f"We find: the missing number in {q}.", steps=[f"The whole is {w}. One part is {kn}.", "The ? is the other part.", f"Start at {kn}. Jump to {w}, 1 at a time. Count the jumps.", f"So {full}."],
                  why=f"{kn} and {n} make {w}, so the missing part is {n}.", say=[f"The whole is {w}.", f"{kn} and {n} make {w}.", f"The missing number is {n}."], answer=f"{full}. The missing number is {n}.")
        echo = f"The whole is {w}. / A *part* is missing, / so I count on. | {kn} and [{n}] make {w}. / {e.full(flip, True)}."
        tier = small or (f"Smaller: 3 + ? = 5 first. Then {q}." if e.op == "+" else f"Smaller: 5 − ? = 3 first. Then {q}.")
        g = g3 or (f"The whole is {w}, so find the missing part.", f"What goes with {kn} to make {w}?", None, f"Writes {w+kn}, adding the 2 numbers.")
        np = show_card(n, e.bartool(), "the missing number")
    st["pics"] = eq_pics(e, flip)

    ta = lambda m: f"{m.ans} ({m.full(flip)})"

    def again(rng):
        n = _remake_eq(e, rng)
        return missing(n, flip=flip, pic=pic, prompt=prompt, **kw), ta(n)
    return with_remake(again, ta(e))(rec(prob, note, sup, [e.bartool(), e.line(), e.pwtool()], np, st, echo, tier, g))


def x_first(e): return "The missing number comes first."


COL2 = [[0, "r"], [1, "y"]]


def eq_pics(e, flip=False):
    """Make it with cubes and See it with the bar, then the number line. The answer shows only in the last written step."""
    q = e.text(flip=flip)
    bar = lambda top, l, r: {"k": "bar", "rows": [{"parts": [[e.parts[0], str(l), "b"], [e.parts[1], str(r), "y"]], "top": str(top)}]}
    done = [bar(e.whole, *e.parts), {"k": "eq", "rows": [e.full(flip)]}]
    if e.miss == "whole":
        a, b = e.parts; B, s = max(a, b), min(a, b)
        cu = lambda lab: {"k": "gk", "p": [["cu", [[a, "b"], [b, "y"]], {"lab": lab}]]}
        make = [[f"Put {a} blue counters in a row.", {"k": "gk", "p": [["cu", [[a, "b"]], {"lab": f"{a}"}]]}],
                [f"Put {b} yellow counters next to them. These are the 2 parts.", {"k": "gk", "p": [["row", ["cu", [[a, "b"]], {"lab": f"{a}"}], ["cu", [[b, "y"]], {"lab": f"{b}"}], {"gap": 40}]]}],
                ["Push the 2 parts together. How many counters in all?", cu("?")]]
        ln = lambda ask: {"k": "line", "lo": B - 1, "hi": e.whole + 1, "step": 1, "lab": 1, "jumps": [[i, i + 1, str(i - B + 1)] for i in range(B, e.whole)], "ring": [B], **({"ask": [e.whole]} if ask else {})}
        see = [[f"Look at the bar. The parts are {a} and {b}.", bar("?", a, b)], ["The ? is on the whole. Do we add or take away?", bar("?", a, b)],
               [f"Add the parts. {B} + {s} = ?", [bar("?", a, b), {"k": "eq", "rows": [f"{B} + {s} = ?"]}]], [f"Start at {B}. Count on {s}. Where do we stop?", ln(True)]]
        return dict(make=make, see=see, keep=[0, 2, 3, done])
    kn, w, n = e.known, e.whole, e.ans
    lab = [None, None]; lab[1 - e.slot] = kn; lab[e.slot] = "?"
    make = [[f"Put {kn} blue counters in a row. This is the part we know.", {"k": "gk", "p": [["cu", [[kn, "b"]], {"lab": f"{kn}"}]]}],
            [f"Put yellow counters next to them until there are {w} in all.", {"k": "gk", "p": [["cu", [[kn, "b"], [n, "y"]], {"lab": f"{w} in all"}]]}],
            ["How many yellow counters did we put?", {"k": "gk", "p": [["row", ["cu", [[kn, "b"]], {"lab": f"{kn}"}], ["cu", [[n, "y"]], {"lab": "?"}], {"gap": 40}]]}]]
    see = [[f"Look at the bar. The whole is {w}. One part is {kn}.", bar(w, *lab)], [f"The ? is the other part. {kn} and what make {w}?", bar(w, *lab)],
           [f"Start at {kn}. Jump to {w}, 1 at a time. How many jumps?", {"k": "line", "lo": max(0, kn - 1), "hi": w + 1, "step": 1, "lab": 1, "jumps": [[i, i + 1, ""] for i in range(kn, w)], "ring": [kn, w]}]]
    return dict(make=make, see=see, keep=[0, 1, 2, done])


# ------------------------------------------------------------------ stories
def split7(t):
    """a Class echo chunk has at most 7 words: a longer sentence is cut before its last small phrase."""
    if len(t.split()) <= 7: return t
    i = next(t.index(w) for w in (" than ", " in the ", " on the ", " and ", " in all", " at first") if w in t)
    return t[:i] + " /" + t[i:]


SCH = dict(join="Put together", away="Take away", put="Put together", apart="Put together", cmp="Compare")


def story_pics(e, find, shown, two=None):
    """the pictures of a story whose missing number is not at the end (the player draws the other stories by itself)."""
    q = f"Find {find}."; st = {"k": "story", "nums": [str(n) for n in shown], "q": q}
    read = [["Read it two times. Teacher reads, class says it back. Which 2 numbers do we know?", st]]
    row = lambda a, b, la, lb: {"k": "gk", "p": [["row", ["cu", [[a, "b"]], {"lab": la}], ["cu", [[b, "y"]], {"lab": lb}], {"gap": 50}]]}
    if two:
        sm, lo, bg, hi, d = two
        bars = lambda v: {"k": "bar", "rows": [{"lab": bg, "parts": [[hi, str(hi), "b"]]}, {"lab": sm, "parts": [[lo, str(lo), "g"], [d, v, "y"]]}]}
        who = lambda n: n if n[0].isupper() and " " not in n and not n.endswith("s") else "the " + n.lower()
        cells = lambda *r: {"k": "bar", "rows": [{"lab": l, "parts": [[1, "", c] for c in cs]} for l, cs in r]}
        return dict(make=[[f"Put {hi} cubes in a row for {who(bg)}.", cells((f"{bg} {hi}", "b" * hi))], [f"Put {lo} cubes under them for {who(sm)}. Start at the same place.", cells((f"{bg} {hi}", "b" * hi), (f"{sm} {lo}", "g" * lo))],
                          ["Match them 1 with 1. How many cubes have no partner?", cells((bg, "b" * lo + "y" * d), (sm, "g" * lo))]],
                    see=read + [["Draw 2 bars that start together. The extra piece is the ?.", bars("?")], [f"Count on from {lo} to {hi}. How many jumps?", {"k": "line", "lo": lo - 1, "hi": hi + 1, "step": 1, "lab": 1, "jumps": [[i, i + 1, ""] for i in range(lo, hi)], "ring": [lo, hi]}]],
                    keep=[0, 0, 1, 2, [bars(str(d)), {"k": "eq", "rows": [e.full()]}]])
    P0 = eq_pics(e); w = e.whole
    if e.miss == "whole":
        a, b = e.parts
        return dict(make=[[f"Put {a} blue counters. This is one part.", P0["make"][0][1]], [f"Put {b} yellow counters. This is the other part.", P0["make"][1][1]], ["Put the 2 parts together. How many in all?", P0["make"][2][1]]],
                    see=read + [["Draw the bar. The ? is on the whole.", P0["see"][0][1]]] + P0["see"][2:], keep=[0, 0, 1, 2, 3, P0["keep"][3]])
    kn, n = e.known, e.ans
    return dict(make=[[f"Put out {w} counters. This is the whole.", {"k": "gk", "p": [["cu", [[w, "b"]], {"lab": str(w)}]]}], [f"Move {kn} to one side. This is the part we know.", row(kn, n, str(kn), "?")], ["Count the other part. How many?", row(kn, n, str(kn), "?")]],
                see=read + [[f"Draw the bar. The whole is {w}. One part is {kn}.", P0["see"][0][1]], P0["see"][2]], keep=[0, 0, 1, 2, P0["keep"][3]])


def story(kind, e, text, find, unit, fin, stars=None, small="", names=None, act=None, extra=None, g3=None, **kw):
    """a one-step story. e: its equation. text: the story. find: what we find ("how many shells Noor found").
    fin: the last sentence, with {n}. names: (name of the shorter bar, name of the longer bar) for a compare story."""
    n = e.ans; q = e.text(); full = e.full()
    ans = f"{q} · ? = {n} {unit}" if e.k != 2 else f"{full} {unit}"
    F = fin.format(n=n); FB = split7(fin.format(n=f"[{n}]"))
    shown = [v for i, v in enumerate((e.x, e.y, e.r)) if i != e.k]
    cnt = lambda a, b: ", ".join(str(i) for i in range(a + 1, b + 1))
    if kind == "cmp":
        sm, bg = names; d = e.y if e.k != 2 or e.op == "+" else e.r
        if e.op == "+": lo, hi, diff, miss = e.x, e.r, e.y, "long"
        elif e.k == 2 and kw.pop("fewer_than", False): lo, hi, diff, miss = e.r, e.x, e.y, "short"
        else: lo, hi, diff, miss = e.y, e.x, e.r, "gap"
        lab = (lo if miss != "short" else "?", hi if miss != "long" else "?", diff if miss != "gap" else "?")
        lw = 24 + 11 * max(len(sm), len(bg))
        pic = cmp(sm, lab[0], bg, lab[1], diff=lab[2], wa=lo, wb=hi, W=kw.pop('W', 360), lw=max(84, lw))
        tool = BARCMP(sm, lab[0], bg, lab[1], diff=lab[2])
        if miss == "gap":
            line = NL(0, 20, [lo, hi, f"+{diff}"], marks=[lo, hi]); third = TENF(lo, diff)
            how = [f"{bg}: {hi}. {sm}: {lo}.", "The extra piece of the long bar is the ?.", f"Count on from {lo} to {hi}: {cnt(lo, hi)}.", f"{hi} − {lo} = {diff}."]
            point = f"The bars start together. The extra piece of the long bar is the difference: {hi} − {lo} = {diff}."
            wr = [f"Draw a Compare bar: 2 bars that start together. {bg}: {hi}. {sm}: {lo}. The extra piece of the long bar is the ? box.", f"Find the difference: {hi} − {lo}."]
            why = f"The extra piece of the long bar is the difference. Check: {lo} + {diff} = {hi}."
            say = ["I find the extra piece.", f"{full}.", F]; echo = f"The bars start together. / The *extra piece* / is the difference. | {e.full(br=True)}. / {FB}"
            con = [f"Make a tower of {lo} cubes ({sm}) and a tower of {hi} cubes ({bg}).", "Stand them side by side. Line up the bottoms.", f"Count the extra cubes: {diff}."]
            vs = [f"Draw 2 bars that start together: {lo} and {hi}.", f"Count on from {lo} to {hi}: {diff}."]
            sayt = f"“The extra piece is the difference: {hi} − {lo} = {diff}.”"; watch = f"Writing {hi+lo} (adds). Response: “The question is about the extra piece. Subtract.”"
            g = ("The extra piece of the long bar is the difference.", f"What is {hi} − {lo}?", None, f"Writes {hi+lo}, adding.")
        elif miss == "long":
            line = NL(0, 20, [lo, hi, f"+{diff}"], marks=[lo]); third = TENF(lo, diff)
            how = [f"{sm}: {lo}.", f"{bg}: {lo} and {diff} more.", f"Add: {lo} + {diff} = {hi}.", F]
            point = f"The long bar is {lo} and {diff} more, so we add: {lo} + {diff} = {hi}."
            wr = [f"Draw a Compare bar: 2 bars that start together. {sm}: {lo}. {bg}: {lo} and {diff} more. The long bar is the ? box.", f"Add the extra piece: {lo} + {diff}."]
            why = f"{bg} has the same as {sm} and {diff} more. We add. Check: {hi} − {diff} = {lo}."
            say = [f"The same as {lo} and {diff} more.", f"{full}.", F]; echo = f"{bg} has / {sm}'s {lo} / and *{diff} more*. | {e.full(br=True)}. / {FB}" if sm[0].isupper() else f"The long bar is / {lo} and *{diff} more*. | {e.full(br=True)}. / {FB}"
            con = [f"Make a tower of {lo} cubes ({sm}).", f"Make the same tower for {bg}. Then add {diff} more cubes.", f"Count {bg}'s tower: {hi}." if bg[0].isupper() else f"Count the tall tower: {hi}."]
            vs = [f"Draw 2 bars that start together: {lo}, and {lo} with {diff} more.", f"Count on {diff} from {lo}: {cnt(lo, hi)}."]
            sayt = f"“{diff} more than {lo}, so we add: {lo} + {diff} = {hi}.”"; watch = f"Writing {lo-diff if lo > diff else diff-lo} (takes away). Response: “Which bar is longer? Add the extra piece.”"
            g = (f"{bg} has more, so add." if bg[0].isupper() else "The long bar has more, so add.", f"What is {lo} + {diff}?", None, f"Writes {abs(lo-diff)}, taking away.")
        else:
            line = NL(0, 20, [hi, lo, f"−{diff}"], marks=[hi]); third = TENF(10, hi - 10) if hi > 10 else TENF(hi)
            how = [f"{bg}: {hi}.", f"{sm}: {diff} fewer.", f"Take away: {hi} − {diff} = {lo}.", F]
            point = f"The short bar is {hi} with {diff} taken away, so we subtract: {hi} − {diff} = {lo}."
            wr = [f"Draw a Compare bar: 2 bars that start together. {bg}: {hi}. The extra piece is {diff}. The short bar is the ? box.", f"Take away the extra piece: {hi} − {diff}."]
            why = f"{sm} has {diff} fewer. We take away the extra piece. Check: {lo} + {diff} = {hi}."
            say = [f"{diff} fewer than {hi}.", f"{full}.", F]; echo = f"The short bar is / *{diff} fewer* than {hi}, / so I subtract. | {e.full(br=True)}. / {FB}"
            con = [f"Make 2 towers of {hi} cubes.", f"Take {diff} cubes off {sm}'s tower." if sm[0].isupper() else f"Take {diff} cubes off one tower.", f"Count that tower: {lo}."]
            vs = [f"Draw 2 bars that start together: {hi}, and a bar that is {diff} shorter.", f"Jump back {diff} from {hi} to {lo}."]
            sayt = f"“{diff} fewer than {hi}, so we subtract: {hi} − {diff} = {lo}.”"; watch = f"Writing {hi+diff} (adds). Response: “Fewer: is the bar longer or shorter?”"
            g = ("Fewer means the bar is shorter, so subtract.", f"What is {hi} − {diff}?", None, f"Writes {hi+diff}, adding.")
        sq = "“Who has more? Which bar is longer?”" if bg[0].isupper() else "“Which bar is longer?”"
        tk2 = f"Make 2 cube towers side by side. Line up the bottoms."
        ellt = f"Teach “more” and “fewer” with 2 towers. Frame: “{F}”"
    else:
        pic, tool, line, third = e.bar(W=500, h=44), e.bartool(), e.line(), e.counters()
        a, b = e.parts; gone = kind == "away"
        if e.miss == "whole":
            B, s = max(a, b), min(a, b)
            pn = (f"{e.y} went away and {e.r} are left. The whole at first is missing" if gone else f"The parts are {a} and {b}. The whole is missing")
            how = [f"The parts are {a} and {b}.", "The ? is on the whole.", f"Add the parts: {B} + {s} = {n}.", F]
            point = f"{pn}, so we add the parts: {B} + {s} = {n}."
            wr = [f"Draw a {SCH[kind]} bar. The parts are {a} and {b}. The whole{' at first' if gone else ''} is the ? box.", f"Add the parts: {B} + {s}.", f"Start at {B}. Count on {s}."]
            why = f"The whole is missing. We add the parts. Check: {n} − {b} = {a}."
            say = ["The whole is missing.", f"{B} + {s} = {n}.", F]; echo = f"The parts are {a} and {b}. / The *whole* is missing, / so I add. | {B} + {s} = [{n}]. / {FB}"
            con = [f"Make a tower of {a} red cubes and a tower of {b} yellow cubes.", "Put the 2 towers together: that is the whole.", f"Count all the cubes: {n}."]
            vs = [f"Draw the bar: ? on top, {a} and {b} below.", f"Start at {B} on a number line. Jump {s} to {n}."]
            sayt = f"“The parts are {a} and {b}. The whole is missing, so add: {B} + {s} = {n}.”"
            watch = f"Writing {abs(a-b)} (takes away). Response: “{'We need all of them at first. ' if gone else ''}The whole is missing. Add.”"
            g = (("Some went away, but the whole at first is missing, so add." if gone else "The whole is missing, so add."), f"What is {B} + {s}?", None, f"Writes {abs(a-b)}, taking away.")
        else:
            kn, w = e.known, e.whole; left = e.k == 2
            how = [f"The whole is {w}.", f"One part is {kn}.", (f"Take away: {w} − {kn} = {n}." if left else f"Count on from {kn} to {w}: {cnt(kn, w)}."), F]
            point = f"{w} is the whole and {kn} is one part. A part is missing, so we {'subtract' if left else f'count on from {kn} to {w}'}: {full}."
            wr = [f"Draw a {SCH[kind]} bar. The whole is {w}. One part is {kn}. The other part is the ? box."] + ([f"Take the part from the whole: {w} − {kn}."] if left else [f"{kn} and what make {w}? Start at {kn}. Count on to {w}."])
            why = f"A part is missing. We {'take the part we know from the whole' if left else f'count on from {kn} to {w}'}. Check: {kn} + {n} = {w}."
            say = ["A part is missing.", f"{full}.", F]; echo = f"The whole is {w}. / A *part* is missing, / so I {'subtract' if left else 'count on'}. | {e.full(br=True)}. / {FB}"
            con = [f"Make a tower of {w} cubes: that is the whole.", f"Break off {kn} cubes: the part we know.", f"Count the cubes in the other part: {n}."]
            vs = [f"Draw the bar: {w} on top, {kn} and ? below.", f"Draw a number line. Jump from {kn} to {w}: {n} jumps."]
            sayt = f"“{w} is the whole. {kn} and what make {w}? {kn} and {n} make {w}.”"
            watch = f"Writing {w+kn} (adds the 2 numbers). Response: “{w} is the whole. Is the ? the whole or a part?”"
            g = (f"{w} is the whole, so find the missing part.", (f"What is {w} − {kn}?" if left else f"What goes with {kn} to make {w}?"), None, f"Writes {w+kn}, adding.")
        sq = "“Is the ? on the whole or on a part?”"; tk2 = act or "Act the story out with cubes, one sentence at a time."
        ellt = f"Act out the story. Frame: “{F}”"
    prob = dict(prompt=text, svg=pic, work=kw.pop("work", fr("? = {B}")), a=ans, **kw)
    if kind == "cmp" and miss == "gap": st_pics = story_pics(e, find, shown, (sm, lo, bg, hi, diff))
    elif kind != "cmp" and (e.k != 2 or kind == "apart"): st_pics = story_pics(e, find, shown)
    else: st_pics = None
    if stars: prob["stars"] = stars
    if extra: prob["extra"] = True
    note = dict(intro=f"In this problem we find {find}.", point=point, steps=how, say=sq, student=f"“{F}”", ell=ellt, tier2=tk2, watch=watch)
    st = dict(goal=f"We find: {find}.", steps=["Read it two times. Teacher reads, class says it back.", f"Circle {shown[0]} and {shown[1]}."] + wr + [f"So {full}. {F}"], why=why, say=say, answer=f"{full}. {F}")
    if st_pics: st["pics"] = st_pics


    ta = lambda m: f"{m.full()} {unit}" if m.k == 2 else f"{m.ans} {unit} ({m.full()})"

    def again(rng):
        m = _remake_eq(e, rng)
        r = story(kind, m, _retext(text, e, m), find, unit, fin, names=names, act=act, extra=extra, **kw)
        return r, ta(m)
    return with_remake(again, ta(e))(rec(prob, note, S(con, vs, sayt, [tool]), [tool, line, third], show_card(n, tool, f"{find.replace('how many', 'how many')}" if len(find) < 40 else "the answer"),
               st, echo, f"Smaller: {small} first. Then the story.", g3 or g))


# ------------------------------------------------------------------ open problems, true or false, check boxes
def custom(prompt, svg_, work, a, note, sup, best, np, steps, echo, tier, g3, **kw):
    return rec(dict(prompt=prompt, svg=svg_, work=work, a=a, **kw), note, sup, best, np, steps, echo, tier, g3)


def check(q, a, slide, note, sup, best, np, steps, echo, tier, calc_=False):
    p = dict(q=q, a=a, slide=slide)
    if calc_: p["calc"] = True
    return rec(p, note, sup, best, np, steps, echo, tier, None)


# ------------------------------------------------------------------ the check boxes most lessons share
def pre_part(w, p):
    n = w - p; T = PW(w, [p, "?"])
    return check(f'Find the missing part.{vis(svg.part_whole(w, [p, None], r=30, gap=30))}', str(n), f"The whole is {w}. One part is {p}. Find the other part.",
        dict(intro=f"In this problem we find the missing part of {w}.", point=f"{p} and {n} make {w}, so the missing part is {n}.", steps=[f"The whole is {w}.", f"One part is {p}.", f"Count on from {p} to {w}: {n}."], say=f"“{p} and what make {w}?”",
             ell=f"Frame: “{p} and ___ make {w}.”", tier2=f"Use {w} cubes: {p} red, the rest yellow. Count the yellow cubes.", watch=f"Writing {w+p} (adds). Response: “{w} is the whole. Find the part.”", stuck="Gate: practice part-whole with cubes first."),
        S([f"Put {w} cubes in a row: {p} red, then yellow.", f"Count the yellow cubes: {n}."], [f"Draw the part-whole circles: {w} on top, {p} and ? below.", f"Count on from {p} to {w}."], f"“{p} and what make {w}? {p} and {n} make {w}.”", [T]),
        [T, CNT(w), BARPW(w, [p, "?"])], show_card(n, T, "the missing part"),
        dict(goal=f"We find: the missing part of {w}.", steps=[f"The whole is {w}. One part is {p}.", f"Start at {p}. Count on to {w}.", f"So the missing part is {n}. {p} + {n} = {w}."], why=f"{p} and {n} make {w}.", say=[f"{p} and {n} make {w}.", f"The missing part is {n}."], answer=f"{p} + {n} = {w}. The missing part is {n}."),
        f"The whole is {w}. / One part is {p}. / I find the *missing part*. | {p} and [{n}] / make {w}.", f"Smaller: whole 5, one part 4 first. Then whole {w}, one part {p}.")


def pre_add(a, b):
    """a + b across 10, a the bigger number: make 10 first."""
    r = a + b; m = 10 - a; k = b - m; T = TENF(a, b)
    return check(f'<p class="big">{a} + {b} =</p>', str(r), f"{a} + {b} = ___",
        dict(intro=f"In this problem we add {a} and {b}.", point=f"{a} needs {m} to make 10. {b} is {m} and {k}. 10 and {k} is {r}.", steps=[f"Make 10: {a} + {m}.", f"{k} more: {r}."], say=f"“What does {a} need to make 10?”", ell=f"Frame: “{a} and {b} make {r}.”", tier2="Use two ten frames.",
             watch=f"Writing {r-1}. Response: “Start at {a}. Count on {b}: the first number is {a+1}.”"),
        S([f"Put {a} red counters on a ten frame and {b} yellow on the next.", f"Move {m} yellow to fill the first frame.", f"10 and {k} is {r}."], [f"Draw a number line. Jump {m} to 10, then {k} to {r}."], f"“Make 10 first. 10 and {k} is {r}.”", [T]),
        [T, NL(0, 20, [a, 10, f"+{m}"], [10, r, f"+{k}"]), PW("?", [a, b])], show_card(r, T, f"{a} + {b}"),
        dict(goal=f"We find: {a} + {b} = ?", steps=[f"Start at {a}.", f"{a} and {m} make 10. {b} is {m} and {k}.", f"10 and {k} more is {r}.", f"So {a} + {b} = {r}."], why=f"We made 10 first. 10 and {k} make {r}.", say=[f"{a} and {m} make 10.", f"{b} is {m} and {k}.", f"10 and {k} is {r}."], answer=f"{a} + {b} = {r}."),
        f"{a} needs {m} / to *make 10*. / {b} is {m} and {k}. | {a} + {m} = 10. / 10 + {k} = [{r}].", f"Give the split: {b} is {m} and {k} is written. Student does {a} + {m}, then 10 + {k}.", calc_=True)


def pre_sub(w, p):
    """w − p across 10: back to 10 first."""
    r = w - p; m = w - 10; k = p - m; T = TENF(10, m)
    return check(f'<p class="big">{w} − {p} =</p>', str(r), f"{w} − {p} = ___",
        dict(intro=f"In this problem we subtract {p} from {w}.", point=f"{p} is {m} and {k}. Take away {m} to get to 10, then {k} more.", steps=[f"Take away {m}: 10.", f"Take away {k} more: {r}."], say="“How many to get back to 10?”", ell=f"Frame: “{w} take away {p} is {r}.”", tier2="Take counters off two ten frames.",
             watch=f"Writing {w+p} (adds). Response: “Look at the sign. Take away.”"),
        S([f"Put {w} counters on 2 ten frames: 10 and {m}.", f"Take away the {m}, then {k} more.", f"Count what is left: {r}."], [f"Draw a number line. Jump back {m} to 10, then {k} to {r}."], f"“{p} is {m} and {k}. Back to 10, then {k} more.”", [T]),
        [NL(0, 20, [w, 10, f"−{m}"], [10, r, f"−{k}"]), T, BARPW(w, [p, "?"])], show_card(r, T, f"{w} − {p}"),
        dict(goal=f"We find: {w} − {p} = ?", steps=[f"Start at {w}.", f"{p} is {m} and {k}. Jump back {m} to 10.", f"Jump back {k} more.", f"So {w} − {p} = {r}."], why=f"We got to 10 first. Check: {r} + {p} = {w}.", say=[f"Back {m} to 10.", f"Back {k} more is {r}.", f"{w} − {p} = {r}."], answer=f"{w} − {p} = {r}."),
        f"Take away {m} / to *get to 10*. / {p} is {m} and {k}. | {w} − {m} = 10. / 10 − {k} = [{r}].", f"Give the split: {p} is {m} and {k} is written. Student does {w} − {m}, then 10 − {k}.", calc_=True)


# ------------------------------------------------------------------ warm-up boxes: (box, note, best, no-writing way, Steps, echo, tier)
def w_teen(n, when="fluency"):
    r = 10 + n; T = TENF(10, n)
    return (calc(f"10 + {n} =", str(r), "Add 10 and some more", when),
        W(f"In this box we add 10 and {n}.", ["Start with the full ten frame: 10.", f"{n} more: {r}."], "10 and some ones make a teen number.", f"Frame: “10 and {n} make {r}.”", f"Fill 1 ten frame. Put {n} counters on the next one.", f"Writing 10{n}. Response: “10 and {n} more is {r}.”", [T],
          S(["Fill 1 ten frame with 10 counters.", f"Put {n} more on the next frame.", f"Say: 10 and {n} is {r}."], [f"Draw 1 full frame and {n} dots."], f"“10 and {n} more is {r}.”", [T])),
        [T, NL(0, 20, [10, r, f"+{n}"], marks=[10]), PW("?", [10, n])], show_card(r, T, f"10 + {n}"),
        dict(goal=f"We find: 10 + {n} = ?", steps=["Start at 10.", f"Count on {n}: {', '.join(str(i) for i in range(11, r + 1))}.", f"So 10 + {n} = {r}."], why=f"10 and {n} ones make {r}.", say=[f"10 and {n} make {r}.", f"10 + {n} = {r}."], answer=f"10 + {n} = {r}."),
        f"10 and some ones / make a *teen number*. | 10 + {n} = [{r}].", f"Smaller: 10 + 1 first. Then 10 + {n}.")


def w_bond(a, when="fluency"):
    b = 10 - a; T = TENF(a, b)
    return (calc(f"{a} + {b} =", "10", "Bonds to 10", when),
        W(f"In this box we add {a} and {b}.", [f"Show {a} on a ten frame.", f"Add {b} more.", "The frame is full: 10."], f"{a} and {b} fill the ten frame.", f"Frame: “{a} and {b} make 10.”", f"Use fingers: {a} up, then {b} more.", "Writing 9 or 11. Response: “Is the frame full? Full is 10.”", [T],
          S([f"Put {a} red counters on a ten frame.", f"Add {b} yellow counters.", "No gaps: 10."], ["Draw a ten frame.", f"Draw {a} dots, then {b} more."], f"“{a} and {b} fill the frame.”", [T])),
        [T, PW("?", [a, b]), NL(0, 10, [a, 10, f"+{b}"], marks=[a])], show_card(10, T, f"{a} + {b}"),
        dict(goal=f"We find: {a} + {b} = ?", steps=[f"Start at {a}.", f"Count on {b}: {', '.join(str(i) for i in range(a + 1, 11))}.", f"So {a} + {b} = 10."], why=f"{a} and {b} fill the ten frame.", say=[f"{a} and {b} make 10.", f"{a} + {b} = 10."], answer=f"{a} + {b} = 10."),
        f"{a} and {b} / fill the *ten frame*. | {a} + {b} = [10].", f"Prerequisite first: 5 and 5 make 10. Then {a} and {b}.")


def w_double(n, when="last month"):
    r = 2 * n; T = TENF(n, n)
    return (calc(f"{n} + {n} =", str(r), "Doubles", when),
        W(f"In this box we find double {n}.", [f"{n} and the same again.", f"{n} + {n} = {r}."], f"A double is 2 parts that are the same: {n} and {n}.", f"Frame: “Double {n} is {r}.”", f"Build 2 towers of {n}. Count them all.", f"Writing {n}. Response: “{n} and {n} more.”", [T],
          S([f"Make 2 towers of {n} cubes.", f"Put them together and count: {r}."], [f"Draw 2 rows of {n} dots."], f"“Double {n} is {r}.”", [T])),
        [T, PW("?", [n, n]), CNT(r)], show_card(r, T, f"{n} + {n}"),
        dict(goal=f"We find: {n} + {n} = ?", steps=[f"{n} + {n} is a double.", f"Start at {n}. Count on {n}.", f"So {n} + {n} = {r}."], why="Both parts are the same.", say=[f"{n} and {n} is a double.", f"Double {n} is {r}."], answer=f"{n} + {n} = {r}."),
        f"{n} and the *same again*. | Double {n} is [{r}].", f"Smaller: double 2 first. Then double {n}.")


def w_cmp(a, b, when="last month"):
    sg = "<" if a < b else ">"; wd = "less" if a < b else "greater"; w2 = "less" if a < b else "more"; ta, tb = a // 10, b // 10
    T = {"k": "compare", "a": a, "b": b}
    return (Wm(wq("Write &lt;, &gt; or =.", None, f"{a} {{B}} {b}"), sg, f"{a} ___ {b}", "Compare numbers", when),
        W(f"In this box we compare {a} and {b}.", [f"{a} has {ta} tens. {b} has {tb} tens.", f"{ta} tens is {w2} than {tb} tens.", "Write the sign."], "Look at the tens first.", f"Frame: “{a} is {wd} than {b}.”", f"Build {ta} rods and {tb} rods. Which has more?", f"Looking at the ones first. Response: “Point to the tens: {ta} tens or {tb} tens?”", [T],
          S([f"Build {a} and {b} with rods and cubes.", "Line up the rods.", "Say which has more tens."], [f"Draw {ta} sticks and {tb} sticks."], f"“{ta} tens is {w2} than {tb} tens.”", [T])),
        [T, {"k": "pvchart", "digits": a, "cols": ["T", "O"]}, NL(min(a, b) // 10 * 10, max(a, b) // 10 * 10 + 10, marks=[a, b], step=1)],
        dict(mode="hold_up", card="word", choices=["<", "=", ">"], answer=sg, prompt="Show the sign card: greater than, less than or equal to.", correct_when=f"Shows {sg}.", tool=T),
        dict(goal=f"We decide: <, > or = for {a} and {b}.", steps=[f"{a} has {ta} tens. {b} has {tb} tens.", f"{ta} tens is {w2} than {tb} tens.", f"So {a} {sg} {b}."], why=f"The number with {'fewer' if a < b else 'more'} tens is {wd}.", say=["Compare the tens first.", f"{a} is {wd} than {b}."], answer=f"{a} {sg} {b}."),
        f"Compare the *tens* first. / {ta} tens is {w2} / than {tb} tens. | {a} [{sg}] {b}.", f"Smaller: compare {ta} and {tb} first. Then compare {ta} tens and {tb} tens.")


def w_tens(t, o, when="last week"):
    n = 10 * t + o; T = {"k": "pvchart", "digits": n, "cols": ["T", "O"]}
    return (Wm(wq("Write the number.", None, f"{t} tens and {o} ones = {{B}}"), str(n), f"{t} tens and {o} ones = ___", "Tens and ones", when),
        W("In this box we write a number from its tens and ones.", [f"{t} tens is {10*t}.", f"{o} ones more: {n}."], "The tens digit comes first, then the ones digit.", f"Frame: “{t} tens and {o} ones is {n}.”", f"Build {t} rods and {o} cubes. Count by tens, then ones.", f"Writing {10*o+t}. Response: “Tens first. How many tens?”", [T],
          S([f"Build {t} rods and {o} cubes.", "Count the rods by tens.", "Count on the cubes."], [f"Draw {t} sticks and {o} dots."], f"“{t} tens is {10*t}. {o} more is {n}.”", [T])),
        [T, {"k": "bundles", "tens": t, "ones": o}, {"k": "hundred", "shade": [n]}], show_card(n, T, f"{t} tens and {o} ones"),
        dict(goal=f"We find: {t} tens and {o} ones.", steps=[f"{t} tens is {10*t}.", f"Count on {o} ones.", f"So {t} tens and {o} ones is {n}."], why="We write the tens first, then the ones.", say=[f"{t} tens is {10*t}.", f"{t} tens and {o} ones is {n}."], answer=f"{t} tens and {o} ones is {n}."),
        f"*Tens* first, / then ones. / {t} tens is {10*t}. | {t} tens and {o} ones / is [{n}].", f"Smaller: 1 ten and {o} ones first. Then {t} tens and {o} ones.")


def w_three(a, b, c, when="last week"):
    """a + b + c where a and c make 10 or a double that makes 10."""
    assert a + c == 10; r = 10 + b; T = TENF(10, b)
    return (calc(f"{a} + {b} + {c} =", str(r), "Add three numbers", when),
        W("In this box we add 3 numbers.", [f"Make 10 first: {a} + {c} = 10.", f"10 + {b} = {r}."], "We can add in any order, so we make 10 first.", f"Frame: “{a} and {c} make 10. {b} more is {r}.”", f"Put the {a} and the {c} together first.", f"Writing 10. Response: “You added {a} and {c}. Now add the {b}.”", [T],
          S([f"Put {a}, {b} and {c} cubes in 3 groups.", f"Put the {a} and the {c} together: 10.", f"Add {b} more: {r}."], [f"Ring {a} and {c}. Write 10. Count on {b}."], f"“Make 10 first. Then {b} more.”", [T])),
        [T, CNT(r), NL(0, 20, [10, r, f"+{b}"], marks=[10])], show_card(r, T, f"{a} + {b} + {c}"),
        dict(goal=f"We find: {a} + {b} + {c} = ?", steps=[f"Make 10 first: {a} + {c} = 10.", f"Count on {b}: {', '.join(str(i) for i in range(11, r + 1))}.", f"So {a} + {b} + {c} = {r}."], why=f"We can add in any order. {a} and {c} make 10.", say=[f"{a} + {c} = 10.", f"10 and {b} is {r}."], answer=f"{a} + {b} + {c} = {r}."),
        f"I can add / in *any order*. / I make 10 first. | {a} + {c} = [10]. / 10 + {b} = [{r}].", f"Fewer: add {a} + {c} only. Then count on {b}.")


def warm(*boxes):
    """(warm4, notes, best, no-writing ways) and the word record for L["_warm"]."""
    z = list(zip(*boxes))
    return z[0], z[1], z[2], z[3], dict(steps=list(z[4]), echo=list(z[5]), tier=list(z[6]))


def exits(recs, shows):
    for r in recs:
        r["tier"] = "Exit: no change to the task. Read it aloud; answer by pointing or saying."
        r["note"]["tier2"] = "Read it aloud. Allow cubes. No prompting."; r["note"]["reveals"] = shows
    return recs


def two_ways(w, op, text, a, b, unit, intro, small, extra=False):
    """an open problem: the whole is known and both parts are missing. More than one answer."""
    box = f"{w} − {{B}} = {{B}}" if op == "−" else f"{{B}} + {{B}} = {w}"
    one = f"{w} − {a} = {b}" if op == "−" else f"{a} + {b} = {w}"
    alt = f"{w} − {a+1} = {b-1}" if op == "−" else f"{a+1} + {b-1} = {w}"
    bars = lambda l, r: {"k": "bar", "rows": [{"parts": [[a, str(l), "b"], [b, str(r), "y"]], "top": str(w)}]}
    cu = lambda x, y, l1="?", l2="?": {"k": "gk", "p": [["row", ["cu", [[x, "b"]], {"lab": l1}], ["cu", [[y, "y"]], {"lab": l2}], {"gap": 50}]]}
    return custom(text, dots(w), fr(box), f"More than one answer. One way: {one}.",
        dict(intro=intro, point=f"{w} is the whole. Any 2 parts that make {w} are right: {a} and {b}, {a+1} and {b-1}, {a+2} and {b-2}.", steps=[f"The whole is {w}.", "Pick 1 part. Write it.", f"Count on from that part to {w}.", f"Write the other part. Check: do the parts make {w}?"],
             tell="“Pick a part you like. Then find the other part.”", student=f"“___ and ___ make {w}.”", ell="“Could” means there is more than one right answer.", tier2=f"Give a tower of {w} cubes. The student breaks it into 2 parts and writes them.",
             watch=f"Writing {w} in a box and stopping. Response: “{w} is the whole. Break it into 2 parts.”", reveals="Knows that 1 whole can have many pairs of parts."),
        S([f"Make a tower of {w} cubes.", "Break it into 2 parts.", "Count each part. Break it in a new place."], [f"Draw a bar: {w} on top. Draw a line to make 2 parts.", "Write a number in each part."], f"“{w} is the whole. My parts are ___ and ___.”", [BARPW(w, ["?", "?"])]),
        [CNT(w), BARPW(w, ["?", "?"]), NL(0, 20, marks=[w])], dict(mode="build", prompt=f"Break a tower of {w} cubes into 2 parts.", correct_when=f"Makes 2 parts that make {w}, and shows how many in each part.", tool=CNT(w)),
        dict(goal=f"We find: 2 parts that make {w}.", steps=[f"The whole is {w}.", "Pick a number for the first part.", f"Count on from that number to {w}. That is the other part.", f"So one way is {one}. There are more ways."], why=f"Many pairs of parts make {w}.", say=[f"The whole is {w}.", f"{a} and {b} make {w}.", "There is more than one way."],
             answer=f"One way: {one}. Another way: {alt}.",
             pics=dict(make=[[f"Put out {w} counters. This is the whole.", {"k": "gk", "p": [["cu", [[w, "b"]], {"lab": str(w)}]]}], ["Break them into 2 parts. You choose where.", cu(a, b)], ["Count each part. Can you find a new way?", cu(a + 2, b - 2)]],
                       see=[[f"{w} is the whole. The 2 parts are missing.", bars("?", "?")], [f"Pick 1 part. We pick {a}.", bars(a, "?")], [f"{a} and what make {w}? Count the jumps.", {"k": "line", "lo": a - 1, "hi": w + 1, "step": 1, "lab": 1, "jumps": [[i, i + 1, ""] for i in range(a, w)], "ring": [a, w]}]],
                       keep=[0, 1, 2, [bars(a, b), {"k": "eq", "rows": [one]}]])),
        f"{w} is the *whole*. / Many parts / make {w}. | One way: / [{a}] and [{b}] make {w}.", f"Smaller: {small} first, with cubes. Then {w}.", ("There is more than one right answer here.", "What is one part you could pick?", f"Parts that make {w}, like {a} and {b}", f"Writes 2 parts that do not make {w}."), stars=3, wide=True, **(dict(extra=True) if extra else {}))


def is_true(e, text, wrong, who, find, F, unit, small, intro, kind="join"):
    """a story with a wrong number sentence: True or False, then the right number."""
    q = story(kind, e, text, find, unit, F, small=small); w, kn, n = e.whole, e.known, e.ans
    p = q["prob"]; p.update(svg=e.bar(W=720, h=40), prompt=f"{text} {who} writes {wrong}. Circle True or False.", work=TF + fr(e.text("{B}")), a=f"False · {e.full()}", stars=3, extra=True)
    q["note"].update(intro=intro, tell="“Is the ? the whole or a part?”", steps=[f"The whole is {w}. One part is {kn}.", f"{who} added the 2 numbers.", f"Count on from {kn} to {w}: {n}.", f"Circle False. Write {n}."], watch=f"Circling True. Response: “{w} is all of it. Can a part be more than {w}?”", reveals="Knows a part is less than the whole. Skip if overloaded.")
    bar = eq_pics(e)
    q["steps"] = dict(goal=f"We decide: is {who} right?", steps=[f"The whole is {w}. One part is {kn}.", f"{who} added the 2 numbers. A part cannot be more than {w}.", f"Start at {kn}. Count on to {w}.", f"So circle False. {e.full()}. {F.format(n=n)}"], why="The ? is a part, so it is less than the whole.", say=[f"{w} is the whole.", f"{kn} and {n} make {w}.", f"{who} is not right."], answer=f"False. {e.full()}. {F.format(n=n)}",
                      pics=dict(make=bar["make"], see=[["Read it two times. Teacher reads, class says it back. Look at the bar.", bar["see"][0][1]], ["The ? is a part. Can a part be more than the whole?", bar["see"][1][1]], bar["see"][2]], keep=bar["keep"]))
    q["echo"] = f"{w} is the *whole*. / A part is / less than the whole. | {kn} and [{n}] make {w}. / {who} is [not right]."
    q["np"] = word_card(["true", "false"], "false", e.bartool())
    q["g3"] = (f"{who} added the 2 numbers, so let's check.", "Can a part be more than the whole?", None, f"Agrees with {who}: adds every number in the story.")
    return q


def two_rows(a, b, r=19, gap=12, pad=0):
    """2 rows of dots that start together: a red dots over b yellow dots."""
    s = ""; st = 2 * r + gap
    for i in range(a): s += f'<circle cx="{r+4+pad+i*st}" cy="{r+4}" r="{r}" fill="{REDC}" stroke="{INK}" stroke-width="2.4"/>'
    for i in range(b): s += f'<circle cx="{r+4+pad+i*st}" cy="{3*r+20}" r="{r}" fill="{YELC}" stroke="{INK}" stroke-width="2.4"/>'
    return svg._svg(max(a, b) * st - gap + 8 + 2 * pad, 4 * r + 24, s)


def dots(n, r=17, gap=9):
    """n counters in one long row with a space after every 5: students draw a line to break the row into 2 parts."""
    st = 2 * r + gap; x = lambda i: r + 5 + i * st + (i // 5) * 16
    s = "".join(f'<circle cx="{x(i)}" cy="{r+5}" r="{r}" fill="#8fbce6" stroke="{INK}" stroke-width="2.4"/>' for i in range(n))
    return svg._svg(x(n - 1) + r + 5, 2 * r + 10, s)


def w_count(start, step, when="last month"):
    """count on in steps: 3 numbers and the next one."""
    v = [start + step * i for i in range(4)]; n = v[3]; T = NL(v[0] - step, n + step, [v[2], n, f"+{step}"], step=step, marks=v[:3])
    return (Wm(wq("What comes next?", None, f"{v[0]}, {v[1]}, {v[2]}, {{B}}"), str(n), f"{v[0]}, {v[1]}, {v[2]}, ___", f"Count in {step}s", when),
        W(f"In this box we count in {step}s.", [f"Each number is {step} more.", f"{v[2]} and {step} more is {n}."], f"The numbers go up by {step} each time.", f"Frame: “{v[2]}, then {n}.”", f"Use a hundred square. Jump {step} each time.", f"Writing {v[2]+1}. Response: “How many more each time?”", [T],
          S([f"Put cubes in groups of {step}.", "Point to each group and count."], [f"Draw a number line. Jump {step} each time."], f"“{step} more each time.”", [T])),
        [T, {"k": "hundred", "shade": v[:3]}, BUN(n)], show_card(n, T, "the next number"),
        dict(goal=f"We find: the number after {v[2]}.", steps=[f"The numbers go up by {step}.", f"Start at {v[2]}. Jump {step} more.", f"So {n} comes next."], why=f"We add {step} each time.", say=[f"Count in {step}s.", f"{v[2]}, {n}."], answer=f"{n} comes next.",
             pics=dict(see=[[f"How many more each time?", {"k": "line", "lo": v[0] - step, "hi": v[2], "step": step, "lab": step, "jumps": [[v[0], v[1], f"+{step}"], [v[1], v[2], f"+{step}"]], "ring": v[:3]}],
                            [f"Start at {v[2]}. Jump {step} more. Where do we stop?", {"k": "line", "lo": v[0] - step, "hi": n + step, "step": step, "lab": step, "jumps": [[v[2], n, f"+{step}"]], "ring": v[:3], "ask": [n]}]],
                       keep=[0, 1, {"k": "eq", "rows": [", ".join(map(str, v))]}])),
        f"We count / in *{step}s*. | {v[0]}, {v[1]}, {v[2]}, [{n}].", f"Smaller: count {step}, {2*step}, {3*step} first. Then start at {v[0]}.")


# ------------------------------------------------------------------ Grade 2: fast ways to add and subtract within 20
def start_line(a, hi=20, unit=30):
    """a number line 0 to 20 with 1 dot on the start number."""
    x = lambda n: 22 + n * unit
    s = f'<line x1="8" y1="26" x2="{x(hi)+14}" y2="26" stroke="{INK}" stroke-width="3"/>'
    for n in range(hi + 1):
        s += f'<line x1="{x(n)}" y1="16" x2="{x(n)}" y2="36" stroke="{INK}" stroke-width="2.4"/><text x="{x(n)}" y="62" font-family="Andika, sans-serif" font-size="{23 if n == a else 20}" font-weight="{700 if n == a else 400}" text-anchor="middle">{n}</text>'
    return svg._svg(x(hi) + 22, 72, s + f'<circle cx="{x(a)}" cy="26" r="9" fill="#1f5fa8"/>')


def _tf(a, b, m=0, lab=None):
    """ten frames: a red and b yellow, with m of the yellow moved up to fill the first frame."""
    A = ["cu", [[a, "r"], [m, "y"], [10 - a - m, "e"]] if m else [[a, "r"], [10 - a, "e"]], {"per": 5, "lab": str(a + m) if lab else ""}]
    B = ["cu", [[b - m, "y"], [10 - b + m, "e"]], {"per": 5, "lab": str(b - m) if lab else ""}]
    return {"k": "gk", "p": [["row", ["tf", a, m, {"c2": "y"}], ["tf", 0, b - m, {"c2": "y"}], {"gap": 50}]]}


def add_fast(a, b, way, prompt=None, hint=True, intro=None, tier=None, **kw):
    """a + b within 20 with 1 fast way. way: ten (make 10 first), near (use a double), on (count on from the bigger).
    hint: the picture and the half-done number sentence; without it the student picks the way."""
    r = a + b; B, s = max(a, b), min(a, b); eq = f"{a} + {b}"; e = lambda t: {"k": "eq", "rows": [t]}
    ln = lambda js, ask, ring: {"k": "line", "lo": ring - 1, "hi": r + 1, "step": 1, "lab": 1, "jumps": js, "ring": [ring], "ask": [ask]}
    if way == "ten":
        m = 10 - B; k = s - m; T = TENF(B, s); best = [T, NL(0, 20, [B, 10, f"+{m}"], [10, r, f"+{k}"]), PW(s, [m, k])]
        pic, work, a_ = two_frames(B, s, pad=55), fr(f"{B} + {m} + {{B}} = {{B}}"), f"{B} + {m} + {k} = {r}"
        name = "Make 10"; pr = f"{eq}: make 10 first."
        note = dict(point=f"{B} is close to 10. {B} needs {m} to make 10. {s} is {m} and {k}. 10 and {k} is {r}.", steps=[f"{B} needs {m} to make 10.", f"Break {s} into {m} and {k}.", f"{B} + {m} = 10.", f"10 + {k} = {r}."], say=f"“What does {B} need to make 10?”", student=f"“{B} and {m} make 10. 10 and {k} is {r}.”",
                    ell=f"Frame: “{B} needs ___ to make 10.”", tier2=f"Put {B} red and {s} yellow counters on 2 ten frames. Move {m} yellow to fill the first frame.", watch=f"Writing {10+s} (adds all of {s} to 10). Response: “{m} are used. How many are left?”")
        sup = S([f"Put {B} red counters on a ten frame and {s} yellow on the next.", f"Move {m} yellow to fill the first frame.", f"Read it: 10 and {k} is {r}."], [f"Draw a number line. Jump {m} from {B} to 10.", f"Jump {k} more to {r}."], f"“{B} and {m} make 10. 10 and {k} is {r}.”", [T])
        st = dict(steps=[f"{B} is close to 10. {B} needs {m} more.", f"{s} is {m} and {k}. {B} + {m} = 10.", f"10 and {k} more.", f"So {eq} = {r}."], why=f"We only moved counters, so the total is the same. 10 and {k} is easy to see.", say=[f"{B} and {m} make 10.", f"{s} is {m} and {k}.", f"10 and {k} is {r}."],
                  pics=dict(make=[[f"Put {B} red counters on a ten frame. Put {s} yellow counters on the next frame.", _tf(B, s)], [f"Fill the first frame. How many yellow counters do you move?", _tf(B, s)], [f"Now the first frame is full. 10 and how many more?", _tf(B, s, m)]],
                            see=[[f"Look at {B}. How many more to make 10?", _tf(B, s)], [f"Break {s} into {m} and the rest.", [_tf(B, s, m), {"k": "gk", "p": [["pw", str(s), [str(m), "?"]]]}]], [f"Jump to 10. Then jump {k} more. Where do we stop?", {"k": "line", "lo": B - 1, "hi": r + 1, "step": 1, "lab": 1, "jumps": [[B, 10, f"+{m}"], [10, r, f"+{k}"]], "ring": [B], "ask": [r]}]],
                            keep=[0, 1, 2, [_tf(B, s, m), e(f"10 + {k} = {r}")]]))
        echo = f"{B} needs {m} / to *make 10*. / {s} is {m} and {k}. | {B} + {m} = 10. / 10 + {k} = [{r}]."; tier = tier or f"Give the split: {s} is {m} and {k} is written. Student does {B} + {m}, then 10 + {k}."
        g = (f"{B} is close to 10, so make 10 first.", f"What does {B} need to make 10?", None, f"Writes {10+s}: adds all of {s} to 10.")
    elif way == "near":
        d = s; rr = 2 * d; x = B - s; T = TENF(d, B); best = [{"k": "dotcards", "n": r, "layout": "domino", "parts": [d, d + x]}, NL(0, 20, [rr, r, f"+{x}"], marks=[rr]), PW("?", [a, b])]
        pic, work, a_ = two_rows(B, s, pad=80), fr(f"{d} + {d} + {{B}} = {{B}}"), f"{d} + {d} + {x} = {r}"
        name = "Use a double"; pr = f"{eq}: use a double."
        note = dict(point=f"{s} and {B} are {x} apart. Double {d} is {rr}. {x} more is {r}.", steps=[f"{s} and {B} are close: {x} apart.", f"Double {d} is {rr}.", f"{x} more: {r}."], say=f"“Which double can help?”", student=f"“Double {d} is {rr}. {x} more is {r}.”", ell=f"Frame: “Double ___ is ___. {x} more is ___.”",
                    tier2=f"Make 2 towers of {d}. Put {x} more cube on one. Count on from {rr}.", watch=f"Writing {rr} (forgets the {x} more). Response: “Double {d} is {rr}. Now add {x} more.”")
        sup = S([f"Make 2 towers of {d}: {rr}.", f"Put {x} more cube on one tower.", f"Count on: {r}."], [f"Draw 2 rows: {s} dots and {B} dots.", "Match them. Ring the extra dot."], f"“Double {d} is {rr}. {x} more is {r}.”", [T])
        two = lambda y, z, lab="": {"k": "gk", "p": [["col", ["cu", [[y, "r"]], {}], ["cu", [[d, "y"], [z, "g"]] if z else [[d, "y"]], {"lab": lab} if lab else {}]]]}
        st = dict(steps=[f"{s} and {B} are {x} apart. {d} + {d} can help.", f"Double {d}: {d} + {d} = {rr}.", f"Count on {x} from {rr}.", f"So {eq} = {r}."], why=f"{B} is {x} more than {s}, so the total is {x} more than double {d}.", say=[f"Double {d} is {rr}.", f"{x} more is {r}.", f"{eq} = {r}."],
                  pics=dict(make=[[f"Make 2 rows of {d} counters. This is double {d}.", two(d, 0)], [f"Double {d} is {rr}. Put {x} more counter. It is green.", two(d, x)], [f"Start at {rr}. Count on {x}. How many in all?", two(d, x, "?")]],
                            see=[[f"Look at the 2 numbers. How far apart are they?", {"k": "own"}], [f"Find the double. {d} + {d} = ?", [two(d, 0), e(f"{d} + {d} = ?")]], [f"Double {d} is {rr}. Count on {x}. Where do we stop?", {"k": "line", "lo": rr - 3, "hi": r + 2, "step": 1, "lab": 1, "jumps": [[rr, r, f"+{x}"]], "ring": [rr], "ask": [r]}]],
                            keep=[0, 1, 2, [two(d, x), e(f"{eq} = {r}")]]))
        echo = f"{s} and {B} are close. / I use *double {d}*. | {d} + {d} = [{rr}]. / {x} more is [{r}]."; tier = tier or f"Give the fact: double {d} is {rr} is written. Student counts on {x}."
        g = (f"{s} and {B} are close, so a double can help.", f"What is double {d}?", None, f"Writes {rr}: forgets to add {x} more.")
    else:
        T = NL(0, 20, [B, r, f"+{s}"], marks=[B]); best = [T, TENF(B, s), PW("?", [a, b])]
        pic, work, a_ = start_line(B), fr(f"{B} + {s} = {{B}}"), f"{B} + {s} = {r}"
        cnt = ", ".join(str(i) for i in range(B + 1, r + 1)); name = "Count on"; pr = f"{eq}: start with the bigger number."
        note = dict(point=f"{s} is a small number, so counting on is fast. Start at {B}, the bigger number: {cnt}.", steps=[f"The bigger number is {B}.", f"{a} + {b} is the same as {B} + {s}.", f"Count on {s}: {cnt}.", f"Write {r}."], say="“Which number is bigger? Start there.”", student=f"“Start at {B}. {cnt}.”", ell=f"Frame: “I start at ___ and count on ___.”",
                    tier2=f"Hold {B} in your head. Count on with {s} fingers.", watch=f"Writing {r-1} (says {B} as the first count). Response: “Start at {B}. The next number is {B+1}.”")
        sup = S([f"Put {B} counters in a cup. Write {B} on it.", f"Drop in {s} more, 1 at a time: {cnt}."], [f"Draw a dot on {B} on a number line.", f"Jump {s} times, 1 at a time."], f"“Start at the bigger number: {B}. Count on {s}.”", [T])
        js = [[i, i + 1, str(i - B + 1)] for i in range(B, r)]
        st = dict(steps=[f"{s} is small. Start at the bigger number, {B}.", f"Count on {s} from {B}.", f"So {eq} = {r}."], why=f"We can add in any order. {s} small jumps are faster than {B} jumps.", say=[f"Start at {B}.", f"Count on {s}.", f"{eq} = {r}."],
                  pics=dict(make=[[f"Put {B} red counters on a ten frame. This is the bigger number.", {"k": "gk", "p": [["tf", B, 0]]}], [f"Put {s} yellow counters, 1 at a time. Start at {B}. Where do we stop?", {"k": "gk", "p": [["row", ["tf", B, min(s, 10 - B), {"c2": "y"}], ["tf", 0, r - 10, {"c2": "y"}], {"gap": 50}]]} if r > 10 else {"k": "gk", "p": [["tf", B, s, {"c2": "y"}]]}]],
                            see=[[f"Which number is bigger, {a} or {b}? Start there.", {"k": "line", "lo": 0, "hi": 10, "step": 1, "lab": 1, "ring": [B]}], [f"Count on {s}, 1 jump at a time. Where do we stop?", ln(js, r, B)]], keep=[0, 1, [{"k": "line", "lo": B - 1, "hi": r + 1, "step": 1, "lab": 1, "jumps": js, "ring": [B, r]}, e(f"{eq} = {r}")]]))
        echo = f"{s} is small. / I start at / the *bigger number*. | Start at {B}. / {cnt.replace(str(r), f'[{r}]')}."; tier = tier or f"Smaller: {B} + 1 first. Then {B} + {s}."
        g = (f"{s} is a small number, so count on.", "Which number do we start with?", None, f"Starts at {s} and counts on {B}.")
    if not hint:
        pic, work, pr = None, fr(f"{eq} = {{B}}"), "Pick a way. Then add."; a_ = f"{eq} = {r} · One fast way: {name.lower()}."
        note["tell"] = "“What do you see first: a number close to 10, a double or a small number?”"
        g = ("Look at both numbers, then pick a way.", "Which way is fast for you here?", f"{eq} = {r}, with any way that works", g[3])
    note = dict(intro=intro or f"In this problem we add {a} and {b}.", **note)
    st = dict(goal=f"We find: {eq} = ?", answer=f"{eq} = {r}.", **st)
    if not hint: st["pics"]["see"][0][1] = st["pics"]["see"][0][1] if way != "near" else {"k": "gk", "p": [["col", ["cu", [[s, "r"]], {"lab": str(s)}], ["cu", [[B, "y"]], {"lab": str(B)}]]]}

    def again(rng):
        if way == "ten":
            B2, s2 = rng.choice([(x, y) for x in (8, 9) for y in range(3, 8) if x + y > 10 and (x, y) != (B, s) and y != s])
        elif way == "near":
            s2 = rng.choice([x for x in range(4, 9) if x != s]); B2 = s2 + 1
        else:
            B2, s2 = rng.choice([(x, y) for x in range(6, 10) for y in (2, 3) if (x, y) != (B, s) and x != B])
        a2, b2 = (B2, s2) if a >= b else (s2, B2)
        r2 = add_fast(a2, b2, way, hint=hint, **kw)
        return r2, (r2["prob"]["a"] if hint else f"{a2} + {b2} = {a2 + b2}")
    return with_remake(again, a_ if hint else f"{eq} = {r}")(rec(dict(prompt=prompt or pr, svg=pic, work=work, a=a_, **kw), note, sup, best, show_card(r, best[0], eq), st, echo, tier, g))


def sub_think(w, p, prompt=None, hint=True, intro=None, tier=None, **kw):
    """w − p: think of the add fact, p + ? = w."""
    n = w - p; e = Eq(p, "+", n, w, 1); q = f"{w} − {p}"; ev = lambda *t: {"k": "eq", "rows": list(t)}
    P0 = eq_pics(e); T = e.bartool()
    note = dict(intro=intro or f"In this problem we subtract {p} from {w}.", point=f"{w} is the whole and {p} is one part. {p} and {n} make {w}, so {q} = {n}.", steps=[f"Think: {p} and what make {w}?", f"{p} + {n} = {w}.", f"So {q} = {n}."], say=f"“{p} and what make {w}?”", student=f"“{p} and {n} make {w}, so {w} take away {p} is {n}.”",
                ell=f"Frame: “{p} and ___ make {w}, so {w} take away {p} is ___.”", tier2=f"Make a tower of {w}. Break off {p}. Say the add fact, then the subtract fact.", watch=(f"Writing {w+p} (adds). Response: “{w} is the whole. The answer is a part.”"))
    sup = S([f"Make a tower of {w} cubes: {p} red and the rest yellow.", f"Say it: {p} and {n} make {w}.", f"Take off the {p} red cubes: {n} are left."], [f"Draw the bar: {w} on top, {p} and ? below.", f"Jump from {p} to {w}: {n}."], f"“{p} and {n} make {w}, so {q} = {n}.”", [T])
    st = dict(goal=f"We find: {q} = ?", steps=[f"The whole is {w}. One part is {p}.", f"Think of the add fact: {p} + ? = {w}.", f"{p} and what make {w}? Count on if you need to.", f"So {p} + {n} = {w} and {q} = {n}."], why="Adding and subtracting use the same whole and the same parts.", say=[f"{p} and {n} make {w}.", f"So {q} = {n}."], answer=f"{p} + {n} = {w}, so {q} = {n}.",
              pics=dict(make=[[f"Put out {w} counters. This is the whole.", {"k": "gk", "p": [["cu", [[w, "b"]], {"lab": str(w)}]]}], [f"Take away {p}. Move them to one side.", {"k": "gk", "p": [["row", ["cu", [[p, "b"]], {"lab": str(p)}], ["cu", [[n, "y"]], {"lab": "?"}], {"gap": 50}]]}], [f"{p} and what make {w}? Count the other part.", {"k": "gk", "p": [["row", ["cu", [[p, "b"]], {"lab": str(p)}], ["cu", [[n, "y"]], {"lab": "?"}], {"gap": 50}]]}]],
                        see=[[f"Look at the bar. {w} is the whole. {p} is one part.", P0["see"][0][1]], [f"Think of the add fact. {p} + ? = {w}", [P0["see"][0][1], ev(f"{p} + ? = {w}")]], [f"Start at {p}. Jump to {w}. How many jumps?", P0["see"][2][1]]], keep=[0, 1, 2, [P0["keep"][3][0], ev(f"{p} + {n} = {w}", f"{q} = {n}")]]))
    work = fr(f"{p} + {{B}} = {w}, so {q} = {{B}}") if hint else fr(f"{q} = {{B}}")
    prob = dict(prompt=prompt or ("Think of the add fact. Then subtract." if hint else "Subtract. Think of the add fact."), svg=e.bar(W=540, h=44) if hint else None, work=work, a=f"{p} + {n} = {w} · {q} = {n}" if hint else f"{q} = {n}", **kw)
    if p == n: tier = tier or f"Prerequisite first: double {p} is {w}. Then {q}."


    ta = lambda w, p: f"{w - p} ({p} + {w - p} = {w} and {w} − {p} = {w - p})"

    def again(rng):
        w2, p2 = rng.choice([(x, y) for x, y in _wholes(e) if y != p])
        return sub_think(w2, p2, prompt=prompt, hint=hint, **kw), ta(w2, p2)
    r = with_remake(again, ta(w, p))(rec(prob, note, sup, [T, e.line(), e.pwtool()], show_card(n, T, q), st, f"The *add fact* helps. / {p} and what make {w}? | {p} + [{n}] = {w}. / So {q} = [{n}].", tier or f"Smaller: {5 if p != 5 else 6} − 3 first: 3 and what make {5 if p != 5 else 6}? Then {q}.",
               (f"Think of the add fact with {p}.", f"What goes with {p} to make {w}?", None, f"Writes {n+1} or {n-1}: loses count.")))
    if hint: r["test_work"] = fr(f"{p} + {{B}} = {w}") + fr(f"{w} − {p} = {{B}}")     # 2 lines: a test page is narrow
    return r
