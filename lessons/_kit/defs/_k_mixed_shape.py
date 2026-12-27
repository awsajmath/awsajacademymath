"""Kindergarten mixed review: the problems about sorting, measuring, places and shapes. One function makes 1 problem;
defs/_k_mixed.py puts them in days. Pictures and tools: defs/_k_mixed_pics.py."""
import math
from defs._k_mixed_count import *  # noqa: F401,F403
from defs._k_mixed_count import P, cap
from defs._mixed_review import OWN, DONE
from defs._k_picfix import nc, kbalance
from defs._yb38 import glasses
from defs._yb40 import turn, car
from lessons import choices
from defs._k_w09 import fr, frs

WRONG = lambda opts, a: [o for o in opts if o != a][0]
FIT = ["fits", "does not fit"]


# ============================================================ sorting
def sorted_by(src, L, R, a, why, g1, g2):
    """2 hoops of things: how are they sorted? L, R = [(kind, color, size), ...]. why: a reason for each word"""
    opts = ["color", "size", "shape"]; b, at = "", []
    for j, G in enumerate((L, R)):
        cx = 150 + j * 300; b += f'<ellipse cx="{cx}" cy="112" rx="140" ry="104" fill="#fbfdff" stroke="{GRN}" stroke-width="5"/><g data-group="{j}">'
        for i, (k, c, s) in enumerate(G): x, y = ((cx - 52, 76), (cx + 52, 76), (cx, 158))[i] if len(G) == 3 else (cx - 58 + 116 * i, 112); b += art(k, x, y, s, c); at.append((x, y, s))
        b += "</g>"
    p = pic(600, 224, b, at)
    return P(src, "How are these sorted?", a, [KP(opts, opts.index(a), "Look at the 2 groups. What is [not the same]?", [why[o] for o in opts if o != a], cap(why[a]), "Look at 1 group, then the other."), KS([[f"word {o}", 0 if o == a else 1, cap(why[o])] for o in opts], ["the rule", "not the rule"], "What is not the same in the 2 groups?", f"Circle [{a}].", cap(why[a]) + ".", f"Sorted by <b>{a}</b>.", ["Sorted by", a], opts.index(a)), KT(["Group", cap(a)], [["left", g1 + "@1"], ["right", g2 + "@2"]], [f"The left group: |{g1}|.", f"The right group: |{g2}|. Sorted by [{a}]."], "Each group has something the same.", f"Sorted by {a}.", a)],
             "how the things are sorted", [f"The left group: {g1}. The right group: {g2}.", f"They are sorted by {a}. Circle {a}."], "The things in 1 group are the same in 1 way.", ["Look at the left group.", "Look at the right group.", f"They are sorted by {a}."], "Looks at only 1 group.", ["Sort real things in 2 hoops.", "Say why each one goes there."], ["Draw 2 circles. Draw 1 thing in each."], "Choice of 2: cover 1 wrong word.", word=a, svg=p, work=choices(opts), keep=[OWN, eq(f"sorted by [{a}]")], ask="What is the same in 1 group?")


def sort_total(src, k1, k2, order):
    p = mixed([(k1 if q == "1" else k2, None) for q in order]); a, b = order.count("1"), order.count("2"); t = a + b; A1 = [q for q, s in zip(p.at, order) if s == "1"]; A2 = [q for q, s in zip(p.at, order) if s == "2"]
    return P(src, "Count each group. Find the total.", f"{many(k1)} {a}; {many(k2)} {b}; total {t}", [KT(["Group", "How many?"], [[many(k1), f"{a}@1"], [many(k2), f"{b}@2"], ["total", f"{t}@3"]], [f"There are [{a}] {many(k1)}.", f"There are [{b}] {many(k2)}.", f"{a} and {b} make [{t}]."], "Count each group. Then count all.", f"The total is {t}.", f"{a}, {b}, {t}"), WHOLE(a, b), DOT(a, b)], "each group and the total", [f"There are {a} {many(k1)} and {b} {many(k2)}.", f"{a} and {b} make {t}. The total is {t}."], "The total is all of them together.", [f"There are {a} {many(k1)}.", f"There are {b} {many(k2)}.", f"{a}, {b}: the total is {t}."], f"Counts only 1 group: {max(a, b)}.",
             ["Sort the things into 2 hoops.", "Count each hoop. Count all."], [f"Draw 2 circles. Draw {a} dots and {b} dots."], "Fewer: count 1 group only. Cover the other.", svg=p, work=frs(many(k1) + " {B}", many(k2) + " {B}", "total {B}"), keep=[EQ(num_on(A1) + num_on(A2), f"[{a}] {many(k1)}", f"[{b}] {many(k2)}", h=200), EQ(num_on(p.at), f"{a} + {b} = [{t}]")], ask="Which 2 groups do you see?")


# ============================================================ measuring
def cubelen(src, a, b, tall=False, short=False):
    """2 cube trains (or towers): A and B"""
    w = "shorter" if short else "taller" if tall else "longer"; t = min(a, b) if short else max(a, b); L = "A" if a == t else "B"; g = ""; th = "tower" if tall else "train"
    if tall:
        H = max(a, b) * 36
        for j, (n, c) in enumerate(((a, "red"), (b, "blue"))): g += "".join(art("cube", 70 + j * 170, 50 + H - (i + .5) * 36, 41.5, c) for i in range(n)) + T(70 + j * 170, 36, "AB"[j], 36)
        p = pic(310, H + 60, g + f'<line x1="10" y1="{H + 52}" x2="300" y2="{H + 52}" stroke="{INK}" stroke-width="4"/>')
    else:
        for j, (n, c) in enumerate(((a, "orange"), (b, "green"))): g += T(26, 47 + j * 78, "AB"[j], 36) + "".join(art("cube", 56 + (i + .5) * 44, 34 + j * 78, 51, c) for i in range(n))
        p = pic(70 + max(a, b) * 44, 148, g + f'<line x1="54" y1="2" x2="54" y2="146" stroke="{INK}" stroke-width="4"/>')
    o = {"longer": "goes farther", "taller": "goes higher", "shorter": "does not go as far"}[w]; q = "Fewer" if short else "More"; Th = cap(th)
    return P(src, f"Which {th} is {w}?", L, [{"k": "unitmeasure", "mode": "height" if tall else "length", "unit": "cubes", "units": True, "items": [{"name": "A", "len": a, "color": "red" if tall else "orange"}, {"name": "B", "len": b, "color": "blue" if tall else "green"}]}, KT([Th, "Cubes"], [["A", f"{a}@1"], ["B", f"{b}@2"]], [f"{Th} A has |{a}| cubes.", f"{Th} B has |{b}| cubes. {t} is {"less" if short else "more"}. Circle [{L}]."], f"{q} cubes: {w}.", f"{L} is {w}.", L), KS([["word A", 0 if L == "A" else 1, f"A has {a} cubes"], ["word B", 0 if L == "B" else 1, f"B has {b} cubes"]], [w, "not " + w], f"The {th}s start at the same line.", f"Circle [{L}].", f"It {o}.", f"<b>{L}</b> is {w}.", [f"The {w} one:", L], "AB".index(L))],
             f"which {th} is {w}", [f"The 2 {th}s start at the same line.", f"{L} {o}. {L} is {w}. Circle {L}."], "To compare, we start at the same line.", ["Start at the same line.", f"Which one {o if not short else 'stops first'}?", f"{L} is {w}."], f"Circles {'B' if L == 'A' else 'A'}: finds the other one.", [f"Make 2 {th}s: {a} and {b} cubes.", "Put them side by side."], ["Draw 2 bars that start at the same line."], "Point to the end of each one. Compare.", svg=p, keep=[OWN, DONE], ask="Do they start at the same line?")


def heavy(src, a, b, down, ask):
    """2 things on a balance, a on the left. down: the side that is down"""
    hv, lt = (a, b) if down == "left" else (b, a); w = hv if ask == "heavier" else lt; W = one(w); p = Pic(nc(kbalance(a, b, tip=down, s=104, W=420)).replace("<svg ", f'<svg data-down="{down}" ', 1)); up = "down" if ask == "heavier" else "up"; opts = [one(a), one(b)]; anti = "lighter" if ask == "heavier" else "heavier"
    return P(src, f"Which one is {ask}?", W, [KT(["Side", "Mass"], [[one(hv), "down: heavier@1"], [one(lt), "up: lighter@2"]], [f"The {one(hv)} side is |down|. It is heavier.", f"The {one(lt)} side is |up|. Circle [{W}]."], "The heavier side goes down.", f"The {W} is {ask}.", W), KS([[f"word {o}", 0 if o == W else 1, f"The {o} side is {'down' if o == one(hv) else 'up'}"] for o in opts], [ask, anti], "Look at the 2 sides of the scale.", f"Circle [{W}].", f"The {ask} side goes {up}.", f"The <b>{W}</b> is {ask}.", [cap(ask) + ":", W], opts.index(W)), KP(opts, opts.index(W), f"Which side is [{up}]?", [f"this side is {'up' if up == 'down' else 'down'}"], f"This side is {up}", f"The {ask} side goes {up}.")],
             f"which one is {ask}", [f"Look at the scale. The {one(hv)} side is down.", f"The {ask} side goes {up}. The {W} is {ask}."], "The heavier side goes down.", ["Look at the scale.", f"The {ask} side goes {up}.", f"The {W} is {ask}."], "Does not look at the scale.", ["Hold 1 thing in each hand.", "Which hand goes down?"], ["Draw the scale. Draw an arrow on the side that is down."], "Act it out: hold out 2 arms like a scale.", word=W, svg=p, work=choices(opts), keep=[OWN, eq(f"{ask}:", f"[{W}]", h=200)], ask="Which side is down?")


def mass_cubes(src, kind, n):
    k = one(kind); p = Pic(nc(kbalance(kind, ["cube"] * n, tip="level", s=104, W=420)).replace("<svg ", f'<svg data-cubes="{n}" ', 1))
    return P(src, f"The scale is level. How many cubes is the {k}?", f"{n} cubes", [CTR(n), TF(n), BAL(["cup"], ["cube"] * n)], f"how many cubes the {k} is", ["The scale is level. The 2 sides are the same.", f"There are {n} cubes. The {k} is {n} cubes."], "A level scale means the same mass.", ["Level means the same.", "Count the cubes.", f"The {k} is {n} cubes."], f"Counts the {k} too: {n + 1}.", [f"Put a {k} on a scale.", "Add cubes until it is level."], [f"Draw the scale. Draw {n} cubes."], "Point to 1 cube at a time. Count together.", svg=p, work=fr("{B} cubes"),
             keep=[OWN, eq(f"the {k} = [{n}] cubes")], ask="Is one side down?")


def mass2(src, k1, a, k2, b, ask):
    """2 level scales: a thing and its cubes. Which is heavier / lighter?"""
    h = ask == "heavier"; w = k1 if (a > b) == h else k2; W, A, B = one(w), one(k1), one(k2); q = "more" if h else "fewer"; ql = "more" if h else "less"; t = a if w == k1 else b; o = b if t == a else a; opts = [A, B]
    g1, w1, h1 = inner(nc(kbalance(k1, ["cube"] * a, tip="level", s=80, W=300)), 0, 0); g2 = inner(nc(kbalance(k2, ["cube"] * b, tip="level", s=80, W=300)), w1 + 24, 0)[0]; p = pic(2 * w1 + 24, h1, f'<g data-mass="{A} {a}">{g1}</g><g data-mass="{B} {b}">{g2}</g>')
    return P(src, f"Which one is {ask}?", W, [KT(["Thing", "Cubes"], [[A, f"{a}@1"], [B, f"{b}@2"]], [f"The {A} is |{a}| cubes.", f"The {B} is |{b}| cubes. {t} is {ql}. Circle [{W}]."], f"{cap(q)} cubes: {ask}.", f"The {W} is {ask}.", W), KS([[f"word {A}", 0 if w == k1 else 1, f"The {A} is {a} cubes"], [f"word {B}", 0 if w == k2 else 1, f"The {B} is {b} cubes"]], [ask, "lighter" if h else "heavier"], "Count the cubes on each scale.", f"Circle [{W}].", f"{t} is {ql}.", f"The <b>{W}</b> is {ask}.", [cap(ask) + ":", W], opts.index(W)), KP(opts, opts.index(W), f"Which one has [{q}] cubes?", [f"it is {o} cubes"], f"It is {t} cubes", f"{cap(q)} cubes: {ask}.")],
             f"which one is {ask}", [f"The {A} is {a} cubes. The {B} is {b} cubes.", f"{t} is {ql} than {o}. The {W} is {ask}."], f"{cap(q)} cubes means {ask}.", ["Count the cubes.", f"{t} is {ql} than {o}.", f"The {W} is {ask}."], "Looks at the size and does not count.", ["Put each thing on a scale with cubes.", "Compare the cubes."], [f"Draw {a} cubes and {b} cubes. Compare."], "Fewer: count the cubes of 1 thing first.", word=W, svg=p, work=choices(opts), keep=[eq(f"{A}: {a} cubes", f"{B}: {b} cubes", h=190), eq(f"{ask}:", f"[{W}]", h=190)], ask="How many cubes is each one?")


LV = {0: "empty", 0.15: "nearly empty", 0.85: "nearly full", 1: "full"}
WH = {"empty": "there is no water", "nearly empty": "there is only a little water", "nearly full": "the water is close to the top", "full": "the water is at the top"}


def level(src, v, opts):
    w = LV[v]; p = Pic(nc(glasses([v], labels="", s=1.5)).replace("<svg ", f'<svg data-level="{v}" ', 1))
    return P(src, "Look at the glass. Circle the word.", w, [{"k": "jug", "scale": False, "jugs": [v]}, KP(opts, opts.index(w), "Where is the [top of the water]?", [f"{o}: {WH[o]}" for o in opts if o != w], cap(WH[w]), "Look for the top of the water."), KS([[f"word {o}", 0 if o == w else 1, f"{cap(o)}: {WH[o]}"] for o in opts], FIT, "Look at the top of the water.", f"Circle [{w}].", cap(WH[w]) + ".", f"It is <b>{w}</b>.", ["It is", w], opts.index(w))],
             "the word for the glass", ["Look for the top of the water.", f"{cap(WH[w])}. The glass is {w}."], "Full: the water is at the top. Empty: there is no water.", ["Look for the water.", cap(WH[w]) + ".", f"The glass is {w}."], f"Circles {WRONG(opts, w)}.", ["Fill a cup with water.", "Say empty, nearly full, full."], ["Draw a glass. Draw a line for the water."], "Choice of 2: cover 1 wrong word.", word=w, svg=p, work=choices(opts), keep=[OWN, eq(f"[{w}]")], ask="Where is the top of the water?")


def water(src, lv, ask):
    """same glasses: which has the most / the least water?"""
    t = max(lv) if ask == "most" else min(lv); i = lv.index(t); L = "ABC"[i]; p = Pic(nc(glasses(lv, s=1.15, gap=46)).replace("<svg ", f'<svg data-levels="{" ".join(map(str, lv))}" ', 1)); hl = "highest" if ask == "most" else "lowest"; an = "lower" if ask == "most" else "higher"
    return P(src, f"Which glass has the {ask} water?", L, [{"k": "jug", "scale": False, "jugs": lv}, KP(list("ABC"), i, f"Look for the [{hl}] water.", [f"the water is {an}"] * 2, f"The water is the {hl}", "The glasses are the same size."), KS([[f"word {'ABC'[j]}", 0 if j == i else 1, f"{'ABC'[j]}: the water is {'the ' + hl if j == i else an}"] for j in range(3)], [f"the {ask}", f"not the {ask}"], "The glasses are the same size. Look at the water.", f"Circle [{L}].", f"The {hl} water is the {ask}.", f"<b>{L}</b> has the {ask}.", [f"The {ask}:", L], i)],
             f"the glass with the {ask} water", ["The glasses are the same size.", f"The water in {L} is the {hl}. {L} has the {ask} water."], "In the same glass, higher water is more water.", ["Look at the water.", f"Find the {hl}.", f"Glass {L} has the {ask}."], f"Circles the glass with the {'least' if ask == 'most' else 'most'}.", ["Pour water into the same cups.", "Put them side by side."], ["Draw the glasses. Draw a line for the water."], "Point to the top of the water in each glass.", svg=p, keep=[OWN, DONE], ask="Are the glasses the same size?")


def capacity(src, th, n):
    nm = {"jug": "pitcher"}.get(th, th); g, w, h = inner(nc(glasses([1], [th], labels="", s=1.1)), 6, 6); b, at, w2, h2 = rows([("cup", None)] * n, 3, 62, 10, w + 46, 10); H = max(h, h2 + 10); d = (H - h2) / 2 - 2; at = [(x, y + d, s) for x, y, s in at]
    p = pic(w + 60 + w2, H + 14, g + f'<g transform="translate(0 {d:.1f})">{b}</g>', at); p = tour(p, range(n))
    return P(src, f"These cups fill the {nm}. How many cups?", f"{n} cups", [{"k": "pourfill", "container": th, "cups": n, "unit": "cup", "answer": n}, OBJ("cup", n), CTR(n)], f"how many cups fill the {nm}", ["Touch each cup. Count.", f"The last number is {n}. The {nm} holds {n} cups."], "Capacity is how much a thing can hold.", ["Count the cups.", "The last number tells how many.", f"The {nm} holds {n} cups."], f"Counts the {nm} too: {n + 1}.", [f"Fill a {nm} with cups of water.", "Count each cup."], ["Draw 1 box for each cup.", "Count the boxes."], "Point to 1 cup at a time. Count together.", svg=p, work=fr("{B} cups"),
             keep=[mk(num_on(at[:3])), EQ(num_on(at), f"[{n}] cups")], ask="What do we count?")


def capacity2(src, a, b, ask):
    """A fills a cups, B fills b cups. Which holds more / less?"""
    t = max(a, b) if ask == "more" else min(a, b); o = min(a, b) if ask == "more" else max(a, b); L = "A" if a == t else "B"; g = ""; q = "more" if ask == "more" else "fewer"; ql = "more" if ask == "more" else "less"; y = 6
    for j, (k, n) in enumerate((("jug", a), ("bottle", b))): r, w, h = inner(nc(glasses([0], [k], labels="", s=.62)), 56, y); g += T(24, y + h / 2 + 12, "AB"[j], 38) + r + f'<g data-cups="{"AB"[j]}">{rows([("cup", None)] * n, 9, 56, 8, 190, y + h / 2 - 28)[0]}</g>'; y += h + 14
    p = pic(200 + max(a, b) * 64, y, g)
    return P(src, f"The cups fill A and B. Which one holds {ask}?", L, [KT(["Thing", "Cups"], [["A", f"{a}@1"], ["B", f"{b}@2"]], [f"A holds |{a}| cups.", f"B holds |{b}| cups. {t} is {ql}. Circle [{L}]."], "Count the cups.", f"{L} holds {ask}.", L), KS([["word A", 0 if L == "A" else 1, f"A holds {a} cups"], ["word B", 0 if L == "B" else 1, f"B holds {b} cups"]], [f"holds {ask}", f"does not"], "Count the cups for each one.", f"Circle [{L}].", f"{t} is {ql}.", f"<b>{L}</b> holds {ask}.", [f"Holds {ask}:", L], "AB".index(L)), KP(["A", "B"], "AB".index(L), f"A holds {a} cups. B holds {b} cups. Find [{q}].", [f"it holds {o}"], f"It holds {t}", "Compare the cups.")],
             f"which one holds {ask}", [f"Count the cups: A holds {a}. B holds {b}.", f"{t} is {ql} than {o}. {L} holds {ask}. Circle {L}."], f"{cap(q)} cups: it holds {ask}.", ["Count the cups.", f"{t} is {ql} than {o}.", f"{L} holds {ask}."], "Looks at the size and does not count the cups.", ["Fill 2 things with cups of water.", "Count the cups for each one."], [f"Draw {a} boxes and {b} boxes. Compare."], "Fewer: count the cups for A first.", svg=p, keep=[OWN, DONE], ask="What do the cups tell us?")


# ============================================================ places
def boxes(n, c): return "".join(f'<rect x="{4 + q * c}" y="4" width="{c}" height="{c}" fill="#fffffe" stroke="{INK}" stroke-width="3" data-cell="0"/>' for q in range(n))


def lr(src, n, i, k1, j, k2):
    w, o = ("left", "right") if i < j else ("right", "left"); c = 84; y = 4 + c / 2; d = 1 if w == "right" else -1; at = [(4 + (q + .5) * c, y, 70) for q in (i, j)]; A, B = one(k1), one(k2)
    p = pic(n * c + 8, c + 14, boxes(n, c) + art(k1, at[0][0], y, 66) + art(k2, at[1][0], y, 66), at)
    side = lambda q: f"the {A} is {'' if q == w else 'not '}on the {q} side of the {B}"
    return P(src, f"The {A} is to the ___ of the {B}.", w, [KT(["Thing", "Box"], [[B, f"{j + 1}@1"], [A, f"{i + 1}@2"]], [f"The {B} is in box |{j + 1}|.", f"The {A} is in box |{i + 1}|. That is to the [{w}]."], f"Start at the {B}.", f"The {A} is to the {w}.", w), KS([["word left", 0 if w == "left" else 1, cap(side("left"))], ["word right", 0 if w == "right" else 1, cap(side("right"))]], FIT, f"Put a finger on the {B}. Then find the {A}.", f"Circle [{w}].", f"From the {B} we go {w}.", f"The {A} is to the <b>{w}</b>.", ["To the", w], 0 if w == "left" else 1), KP(["left", "right"], 0 if w == "left" else 1, f"Start at the {B}. Go to the [{A}].", ["it is the other way"], f"We go {w}", f"Start at the {B}.")],
             f"where the {A} is", [f"Put a finger on the {B}.", f"Go {w} to the {A}. The {A} is to the {w}."], f"We start at the {B}.", [f"Start at the {B}.", f"Go to the {A}.", f"It is to the {w}."], f"Circles {o}: starts at the {A}.", ["Put 2 toys in a row.", "Point from 1 toy to the other."], ["Draw an arrow from the second thing to the first."], "Prerequisite first: hold up your left hand. Then your right.", word=w, svg=p, work=choices(["left", "right"]),
             keep=[mk(ring_on(at[1:], pad=1)), EQ(ring_on(at[1:], pad=1) + [["arrow", at[1][0] + d * 38, y, at[0][0] - d * 36, y, "r"]], f"to the [{w}]")], ask="Where do we start?")


def fb(src, n, at_, face, goal):
    fwd = (goal > at_) == (face == "right"); w, o = ("forward", "backward") if fwd else ("backward", "forward"); c = 92; X = lambda q: 4 + (q + .5) * c; way = "right" if goal > at_ else "left"; e = 1 if way == "right" else -1; y = 4 + c / 2
    p = pic(n * c + 8, c + 14, boxes(n, c) + f'<g data-it="car" data-face="{face}" data-x="{X(at_)}">{nc(car(X(at_), 4 + c - 14, s=76, face=face))}</g><circle data-goal="1" cx="{X(goal)}" cy="{y}" r="15" fill="{INK}" data-cell="0"/>', [(X(at_), y, 80), (X(goal), y, 60)])
    return P(src, "The car goes to the dot. Which way does it go?", w, [KT(["The car", "Way"], [["faces", f"{face}@1"], ["goes", f"{way}@2"]], [f"The front of the car is on the |{face}|.", f"The car goes |{way}|. That is [{w}]."], "Forward is the way the car faces.", f"The car goes {w}.", w), {"k": "turns", "job": "walk", "cols": n, "rows": 1, "at": [at_, 0], "face": face, "moves": [f"{'F' if fwd else 'B'}{abs(goal - at_)}"], "ask": "dir", "thing": "car", "also": f"That is *{w}*.", "lb": "It moves:", "v": w}, KS([["word forward", 0 if fwd else 1, f"Forward is to the {face}"], ["word backward", 1 if fwd else 0, f"Backward is to the {'left' if face == 'right' else 'right'}"]], FIT, f"The front of the car is on the {face}. The dot is on the {way}.", f"Circle [{w}].", f"The car faces {face} and goes {way}.", f"The car goes <b>{w}</b>.", ["It goes", w], 0 if fwd else 1)],
             "which way the car goes", [f"Find the front of the car. It faces {face}.", f"The dot is {'in front of' if fwd else 'behind'} the car. It goes {w}."], "Forward is the way the car faces.", [f"The car faces {face}.", f"The dot is {'in front' if fwd else 'behind it'}.", f"The car goes {w}."], f"Circles {o}: does not look for the front.", ["Stand in the first box.", "Walk forward. Walk backward."], ["Draw an arrow from the car to the dot."], "Act it out: face the door. Walk forward.", word=w, svg=p, work=choices(["forward", "backward"]),
             keep=[OWN, EQ([["arrow", X(at_) + e * 44, y, X(goal) - e * 20, y, "r"]], f"[{w}]")], ask="Where is the front of the car?")


def ab(src, top, bot, ask_top):
    """2 things on 2 shelves"""
    k1, k2 = (top, bot) if ask_top else (bot, top); w, o = ("above", "below") if ask_top else ("below", "above"); hh, lh = ("higher", "lower") if ask_top else ("lower", "higher"); A, B = one(k1), one(k2); at = [(170, 72, 92), (170, 194, 92)]; me = at[:1] if ask_top else at[1:]
    p = pic(340, 256, f'<rect x="5" y="5" width="330" height="246" rx="6" fill="#f7ecd8" stroke="#8a5a2b" stroke-width="8" data-cell="0"/><line x1="6" y1="124" x2="334" y2="124" stroke="#8a5a2b" stroke-width="9"/>' + art(top, 170, 74, 86) + art(bot, 170, 200, 86), at)
    return P(src, f"The {A} is ___ the {B}.", w, [KT(["Shelf", "Thing"], [["top", f"{one(top)}@1"], ["bottom", f"{one(bot)}@2"]], [f"On the top shelf: |{one(top)}|.", f"On the bottom shelf: |{one(bot)}|. The {A} is [{w}]."], "Above is higher. Below is lower.", f"The {A} is {w}.", w), KS([["word above", 0 if ask_top else 1, "Above means higher"], ["word below", 1 if ask_top else 0, "Below means lower"]], FIT, f"Is the {A} higher or lower?", f"Circle [{w}].", f"The {A} is {hh}.", f"The {A} is <b>{w}</b> the {B}.", ["It is", w], 0 if ask_top else 1), KP(["above", "below"], 0 if ask_top else 1, f"The {A} is [{hh}] than the {B}.", [f"{o} means {lh}"], f"{cap(w)} means {hh}", "Look up. Look down.")],
             f"where the {A} is", [f"Find the {A}. It is on the {'top' if ask_top else 'bottom'} shelf.", f"It is {hh} than the {B}. It is {w} the {B}."], "Above is higher. Below is lower.", [f"Find the {A}.", f"It is {hh}.", f"It is {w} the {B}."], f"Circles {o}: starts with the {B}.", ["Put 1 toy on a table and 1 toy below it.", "Say above and below."], ["Draw 1 thing. Draw the other above or below."], "Point up for above. Point down for below.", word=w, svg=p, work=choices(["above", "below"]),
             keep=[mk(ring_on(me, pad=0)), EQ(ring_on(me, pad=0), f"[{w}]")], ask="Which one is higher?")


# ============================================================ shapes
FACT3 = {"cube": "all the flat faces are squares", "sphere": "it is round like a ball", "cone": "it has a point and 1 circle", "cylinder": "it has 2 circles like a can", "cuboid": "it is long like a box", "square pyramid": "it has a square and a point"}
N3 = {"cuboid": "rectangular prism"}
FACT2 = {"circle": "it is round with no corners", "triangle": "it has 3 sides", "square": "it has 4 sides the same", "rectangle": "it has 2 long, 2 short sides", "hexagon": "it has 6 sides", "pentagon": "it has 5 sides"}
BASE = {"right triangle": "triangle", "long triangle": "triangle", "tall rectangle": "rectangle"}
nm3 = lambda k: N3.get(k, k)
nm2 = lambda k: BASE.get(k, k)
bare = lambda f: f.replace("it has ", "").replace("it is ", "")


def find_shape(src, items, want, solid):
    """A, B, C: which one is the ...?"""
    fact, nm = (FACT3.get, nm3) if solid else (lambda k: FACT2[nm2(k)], nm2); N = [nm(k) for k, c in items]; i = N.index(want); L = "ABC"[i]; f = fact(items[i][0]); p = (solids if solid else shapes)(items)
    return P(src, f"Which one is a {want}?", L, [KP(list("ABC"), i, f"Look for the [{want}].", [fact(k) for j, (k, c) in enumerate(items) if j != i], cap(f), f"A {want}: {f}."), KT(["Shape", "Name"], [["ABC"[j], f"{N[j]}@{j + 1}"] for j in range(3)], [f"{'ABC'[j]} is a |{N[j]}|." + (f" Circle [{L}]." if j == 2 else "") for j in range(3)], f"A {want}: {f}.", f"{L} is a {want}.", L), KS([[f"word {'ABC'[j]}", 0 if j == i else 1, f"{'ABC'[j]} is a {N[j]}"] for j in range(3)], [want, "not a " + want], "Say the name of each shape.", f"Circle [{L}].", cap(f) + ".", f"<b>{L}</b> is a {want}.", [f"The {want}:", L], i)],
             f"the {want}", [f"Think of a {want}: {f}.", f"{L} is a {want}. Circle {L}."], f"A {want}: {f}.", [f"What does a {want} look like?", "Look at each shape.", f"{L} is a {want}."], "Picks a shape and does not think of the name.", [f"Find a {want} in the room.", "Touch it. Say its name."], ["Trace the shape with a finger."], "Choice of 2: cover 1 wrong shape.", svg=p, keep=[OWN, DONE], ask=f"What does a {want} look like?")


def name_shape(src, k, opts, solid, col="blue"):
    nm = nm3(k) if solid else nm2(k); back = {v: q for q, v in N3.items()}; fact = (lambda o: FACT3[back.get(o, o)]) if solid else FACT2.get; f = fact(nm); p = solids([(k, None)], abc=False, size=190) if solid else shapes([(k, col)], s=180, abc=False)
    return P(src, "What is the name of this shape?", nm, [KP(opts, opts.index(nm), "Look at the shape. What do you [see]?", [fact(o) for o in opts if o != nm], cap(f), f"A {nm}: {f}."), KS([[f"word {o}", 0 if o == nm else 1, f"A {o}: {fact(o)}"] for o in opts], FIT, "Look at the shape. Read each name.", f"Circle [{nm}].", cap(f) + ".", f"It is a <b>{nm}</b>.", ["It is a", nm], opts.index(nm)), KT(["Look", "This shape"], [["we see", f"{bare(f)}@1"], ["name", f"{nm}@2"]], [f"We see: |{bare(f)}|.", f"It is a [{nm}]."], "Look at the shape to find its name.", f"It is a {nm}.", nm)],
             "the name of the shape", [f"Look at the shape: {f}.", f"It is a {nm}. Circle {nm}."], f"A {nm}: {f}.", ["Look at the shape.", cap(f) + ".", f"It is a {nm}."], f"Says {WRONG(opts, nm)}.", [f"Find a {nm} in the room.", "Touch it. Say its name."], ["Trace the shape with a finger."], "Choice of 2: cover 1 wrong name.", word=nm, svg=p, work=choices(opts), keep=[OWN, eq(f"[{nm}]")], ask="What do you see?")


def roll(src, items):
    fx = {"sphere": "it is round all over"}; ff = lambda k: fx.get(k, "it has only flat faces"); i = [k == "sphere" for k, c in items].index(True); L = "ABC"[i]; p = solids(items)
    return P(src, "Which shape can roll?", L, [KS([[f"word {'ABC'[j]}", 0 if j == i else 1, f"{'ABC'[j]}: {ff(q)}"] for j, (q, c) in enumerate(items)], ["can roll", "cannot roll"], "Round shapes roll. Flat shapes slide.", f"Circle [{L}].", "It is round all over.", f"<b>{L}</b> can roll.", ["It can roll:", L], i), KP(list("ABC"), i, "Which one is [round]?", [ff(q) for j, (q, c) in enumerate(items) if j != i], "It is round all over", "Round shapes roll."), KT(["Shape", "Look"], [["ABC"[j], f"{'round' if j == i else 'flat faces'}@{j + 1}"] for j in range(3)], [f"{'ABC'[j]}: |{'round' if j == i else 'flat faces'}|." + (f" Circle [{L}]." if j == 2 else "") for j in range(3)], "Round shapes roll.", f"{L} can roll.", L)],
             "the shape that can roll", ["Round shapes roll. Shapes with only flat faces slide.", f"{L} is round all over. {L} can roll. Circle {L}."], "The faces tell us if a shape can roll.", ["Flat faces slide.", "Round shapes roll.", f"{L} can roll."], "Picks a shape with a flat face.", ["Try it with real blocks.", "Push each one."], ["Draw the shape. Color the flat faces."], "Act it out: push a ball and push a box.", svg=p, keep=[OWN, DONE], ask="Is it flat or round?")


def odd(src, items, solid=False):
    """3 of the same and 1 that is not: which one does not belong?"""
    N = [(nm3 if solid else nm2)(k) for k, c in items]; same = max(set(N), key=N.count); i = [n != same for n in N].index(True); L = "ABCD"[i]; it = N[i]; pl = same + "s"; p = solids(items, size=100, gap=34) if solid else shapes(items)
    return P(src, "Which shape does not belong?", L, [KP(list("ABCD"), i, f"3 shapes are [{pl}].", [f"a {same}"] * 3, f"This is a {it}", "Look at the shape." if solid else "Look at the shape, not the color."), KS([[f"word {'ABCD'[j]}", 1 if j == i else 0, f"{'ABCD'[j]} is a {n}"] for j, n in enumerate(N)], [pl, f"not {pl}"], "Say the name of each shape.", f"Circle [{L}].", f"The {it} is not a {same}.", f"<b>{L}</b> does not belong.", ["Not the same:", L], i), KT(["Shape", "Name"], [["ABCD"[j], f"{n}@{j + 1}"] for j, n in enumerate(N)], [f"{'ABCD'[j]} is a |{n}|." + (f" Circle [{L}]." if j == 3 else "") for j, n in enumerate(N)], f"3 are {pl}.", f"{L} is a {it}.", L)],
             "the shape that does not belong", [f"Look at the shapes: 3 of them are {pl}.", f"{L} is a {it}. {L} does not belong. Circle {L}."], "Shapes in 1 group have the same name.", [f"3 shapes are {pl}.", f"1 shape is a {it}.", f"{L} does not belong."], "Looks at the size." if solid else "Looks at the colors.", ["Sort blocks into 2 groups.", "Say the name of each group."], [f"Draw a {same}. Draw a {it}."], "Fewer: look at 2 shapes first. Are they the same?", svg=p, keep=[OWN, DONE], ask="Which ones are the same?")


def sides(src, k, col, corners=False):
    V = SHAPES[k]; n = len(V); w = "corners" if corners else "sides"; w1 = w[:-1]; X = [(14 + a * 2, 14 + b * 2) for a, b in V]; nm = nm2(k); cx, cy = sum(x for x, y in X) / n, sum(y for x, y in X) / n; p = pic(228, 228, shp(k, 14, 14, 200, col))
    E = [["line", *X[i], *X[(i + 1) % n], "r"] for i in range(n)]; D = [["dot", x, y, "r"] for x, y in X]; mid = lambda i: ((X[i][0] + X[(i + 1) % n][0]) / 2, (X[i][1] + X[(i + 1) % n][1]) / 2)
    pt = [(x + (cx - x) * .27, y + (cy - y) * .27, 40) for x, y in (X if corners else [mid(i) for i in range(n)])]
    return P(src, f"Count the {w} of this shape. How many?", f"{n} {w}", [{"k": "shapes2d", "shape": nm, "show": ["vertices" if corners else "sides"]}, CTR(n), TRK(0, 10, m=n)], f"how many {w} the shape has", [f"Start at 1 {w1}. Touch each {w1} 1 time.", f"Count to {n}. The shape has {n} {w}."], "A corner is where 2 sides meet." if corners else "A side is a straight line.", [f"Touch each {w1} 1 time.", "Stop where you started.", f"It has {n} {w}."], f"Counts 1 {w1} 2 times: {n + 1}.", ["Make the shape with sticks.", f"Count the {'corners' if corners else 'sticks'}."], [f"Put a dot on each {w1} as you count."], f"Give the first step: mark the first {w1}.", svg=p, work=fr("{B} " + w),
             keep=[mk(D[:1] if corners else E[:1]), EQ((D if corners else E) + num_on(pt, size=24), f"[{n}] {w}")], ask="Where do we start to count?")


def pattern(src, unit, n, opts):
    """a row that repeats; what comes next? n: how many are shown"""
    u = len(unit); seq = [unit[i % u] for i in range(n)]; a = unit[n % u][0]; s, gap = 76, 14; b, at = "", [(8 + i * (s + gap) + s / 2, 8 + s / 2, s) for i in range(n)]
    for (x, y, _), q in zip(at, seq): b += shp(q[0], x - s / 2, 8, s, q[1])
    x = 8 + n * (s + gap); b += card(x, 8, s, s, True) + T(x + s / 2, 8 + s / 2 + 14, "?", 42); p = pic(x + s + 8, s + 16, b, at); rep = ", ".join(q[0] for q in unit); last = seq[-1][0]
    return P(src, "What comes next?", a, [KT(["Look for", "Shape"], [["the part that repeats", f"{rep}@1"], ["the last one", f"{last}@2"], ["next", f"{a}@3"]], [f"It repeats: |{rep}|.", f"The last one is |{last}|.", f"Next is [{a}]."], "The same part comes again and again.", f"Next is a {a}.", a), KP(opts, opts.index(a), f"It repeats: {rep}. What comes [next]?", ["not next"] * (len(opts) - 1), f"Next is a {a}", "Say the pattern aloud."), KS([[f"word {o}", 0 if o == a else 1, f"The {o} {'comes' if o == a else 'does not come'} next"] for o in opts], ["next", "not next"], f"Say it: {rep}. Then again.", f"Circle [{a}].", "The pattern repeats.", f"The <b>{a}</b> comes next.", ["Next:", a], opts.index(a))],
             "what comes next in the pattern", [f"Find the part that repeats: {rep}.", f"The last one is a {last}. Next is a {a}."], "The same part comes again and again.", ["Say the pattern.", "Find the part that repeats.", f"Next is a {a}."], f"Picks {WRONG(opts, a)}: does not say the pattern.", ["Make the pattern with blocks.", "Say it aloud. Add 1 more."], ["Draw a ring around the part that repeats."], "Say it first: read the pattern aloud together.", word=a, svg=p, work=choices(opts),
             keep=[mk(ring_on(at[:u], pad=4)), EQ(sum([ring_on(at[j:j + u], "yb"[j // u % 2], pad=4) for j in range(0, n - u + 1, u)], []), f"next: [{a}]")], ask="What part repeats?")


NS = {"triangle": 3, "square": 4, "hexagon": 6, "circle": 0}


def build(src, k, opts):
    """sticks and balls: which shape can you make?"""
    n = NS[k]; b, at = "", []; x0 = 24 + n * 34 + 50; m = max(2, (n + 1) // 2)
    for i in range(n): x = 24 + i * 34; b += f'<g data-it="stick"><rect x="{x}" y="14" width="14" height="150" rx="7" fill="#c98a3c" stroke="{INK}" stroke-width="2" data-cell="0"/></g>'; at.append((x + 7, 88, 30))
    b += "".join(f'<g data-it="ball"><circle cx="{x0 + (i % m) * 56}" cy="{62 + (i // m) * 56}" r="20" fill="{ORG}" stroke="{INK}" stroke-width="2.4" data-cell="0"/></g>' for i in range(n)); p = pic(x0 + (m - 1) * 56 + 30, 178, b, at)
    return P(src, f"You have {n} sticks and {n} balls. Which shape can you make?", k, [KS([[f"word {o}", 0 if o == k else 1, f"A {o} has {NS[o]} sides"] for o in opts], ["can make", "cannot make"], f"We have {n} sticks. 1 stick is 1 side.", f"Circle [{k}].", f"{n} sticks make {n} sides.", f"We can make a <b>{k}</b>.", ["We make a", k], opts.index(k)), KT(["Shape", "Sides"], [[o, f"{NS[o]}@{j + 1}"] for j, o in enumerate(opts)], [f"A {o} has |{NS[o]}| sides." + (f" We have {n} sticks: [{k}]." if j == len(opts) - 1 else "") for j, o in enumerate(opts)], "1 stick is 1 side.", f"{n} sticks make a {k}.", k), KP(opts, opts.index(k), f"We have [{n}] sticks.", [f"it needs {NS[o]} sticks" if NS[o] else "it has no straight sides" for o in opts if o != k], f"It has {n} sides", "1 stick is 1 side.")],
             "the shape we can make", [f"1 stick is 1 side. {n} sticks make {n} sides.", f"A {k} has {n} sides. We can make a {k}."], "Sticks are the sides. Balls are the corners.", [f"{n} sticks make {n} sides.", f"{n} balls make {n} corners.", f"We can make a {k}."], f"Picks {WRONG(opts, k)}: does not count the sticks.", [f"Take {n} sticks and {n} balls of clay.", "Make the shape."], [f"Draw {n} dots. Join them with straight lines."], "Give the first step: count the sticks.", word=k, svg=p, work=choices(opts), keep=[mk(num_on(at, size=22)), gk(["sh", k], ["eq", f"[{k}]"])], ask="How many sticks are there?")


def compose(src, name, cut, part):
    """a big shape made of equal small shapes: how many?"""
    if cut == "tri4": A, B, C = (120, 12), (228, 199), (12, 199); m = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2); Q = [[A, m(A, B), m(A, C)], [m(A, B), B, m(B, C)], [m(A, C), m(B, C), C], [m(A, B), m(B, C), m(A, C)]]; w, h = 240, 210
    elif cut == "sq6": Q = [[(10 + x * 72, 10 + y * 72), (82 + x * 72, 10 + y * 72), (82 + x * 72, 82 + y * 72), (10 + x * 72, 82 + y * 72)] for y in range(2) for x in range(3)]; w, h = 236, 164
    g = "".join(f'<polygon data-it="{part}" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in q)}" fill="#a9cbef" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' for q in Q); at = [(sum(x for x, y in q) / len(q), sum(y for x, y in q) / len(q), 44) for q in Q]; n = len(Q); p = pic(w, h, g, at); S = part + "s"
    return P(src, f"This big {name} is made of small {S}. How many small {S}?", f"{n} {S}", [CTR(n), TRK(0, 10, m=n), TF(n)], f"how many small {S}", [f"Touch each small {part} 1 time.", f"Count to {n}. {n} {S} make the big {name}."], "Small shapes can make a big shape.", [f"Find the small {S}.", "Count each one.", f"There are {n} small {S}."], f"Counts the big {name} too: {n + 1}.", [f"Put {n} {part} blocks together.", f"Make a {name}."], ["Color each small shape as you count."], "Point to 1 small shape at a time. Count.", svg=p, work=fr("{B} " + S), keep=[mk(num_on(at[:1])), EQ(num_on(at), f"[{n}] {S}")], ask="Which small shape do you see?")


TURN = {1: "quarter turn", 2: "half turn", 4: "full turn"}
TW = {"quarter turn": "it goes a quarter of the way", "half turn": "it goes halfway around", "full turn": "it goes all the way around"}


def turns(src, start, q):
    a = TURN[q]; opts = list(TURN.values()); D = ["up", "right", "down", "left"]; end = D[(D.index(start) + q) % 4]; p = Pic(nc(turn(start, q / 4, s=230)).replace('fill="white"', 'fill="#fffffe"').replace('fill="#fff"', 'fill="#fffffe"').replace("<svg ", f'<svg data-turn="{start} {end}" ', 1)); W = {"up": "up", "down": "down", "left": "left", "right": "right"}
    return P(src, "The arrow turns. What turn is it?", a, [{"k": "turns", "start": start, "turn": q, "dir": "clockwise", "end": True, "hide": True}, KP(opts, opts.index(a), "Follow the [blue line].", [TW[o] for o in opts if o != a], cap(TW[a]), "Look at the start and the end."), KS([[f"word {o}", 0 if o == a else 1, f"{cap(o)}: {TW[o]}"] for o in opts], FIT, "Start at the gray arrow. Follow the blue line.", f"Circle [{a}].", cap(TW[a]) + ".", f"It is a <b>{a}</b>.", ["It is a", a], opts.index(a))],
             "the name of the turn", [f"Start: the gray arrow points {W[start]}. End: the red arrow points {W[end]}.", f"{cap(TW[a])}. It is a {a}."], "A half turn goes halfway around. A full turn goes all the way.", ["Look at the start.", "Follow the blue line.", f"It is a {a}."], f"Says {WRONG(opts, a)}.", ["Stand up. Point to the door.", f"Make a {a}."], ["Draw a circle. Draw the turn."], "Act it out: turn your body the same way.", word=a, svg=p, work=choices(opts), keep=[OWN, eq(f"[{a}]")], ask="Where does the arrow start?")
