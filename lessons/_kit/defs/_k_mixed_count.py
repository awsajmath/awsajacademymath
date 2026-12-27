"""Kindergarten mixed review: the problems about numbers (count, compare, order, tens and ones). One function makes 1 problem;
defs/_k_mixed.py puts them in days. Pictures and tools: defs/_k_mixed_pics.py."""
from lessons import choices
from defs._mixed_review import P as P0, OWN, DONE
from defs._k_w09 import fr, frs
from defs._k_picfix import hand_pair
from defs._k_mixed_pics import *  # noqa: F401,F403
from defs._k_mixed_pics import nc


def P(src, prompt, a, tools, goal, steps, why, say, wrong, hands, draw, tier, word=None, **kw):
    """word: the answer word, when the answer line has no number and no letter (the Class echo makes it bold)"""
    p = P0(src, prompt, a, tools, goal, steps, why, say, wrong, hands, draw, **kw); p["_r"]["tier"] = tier
    if word: p["_r"]["word"] = word
    return p


cap = lambda s: s[0].upper() + s[1:]
NW = "zero one two three four five six seven eight nine ten".split()


# ============================================================ counting
def count(src, kind, n):
    w = many(kind); p = tour(lot(kind, n), range(n))
    return P(src, f"Count the {w}. How many?", f"{n} {w}", [TF(n), CTR(n), TRK(0, 10, m=n)], f"how many {w} there are", [f"Touch each {one(kind)} 1 time. Count.", f"The last number is {n}. There are {n} {w}."],
             "The last number we say tells how many.", ["Touch and count.", "The last number tells how many.", f"There are {n} {w}."], f"Counts 1 {one(kind)} 2 times: {n + 1}.",
             [f"Put 1 cube on each {one(kind)}.", "Move the cubes to a row. Count them."], [f"Draw 1 dot for each {one(kind)}.", "Count the dots."], "Fewer: count the top row first: 5. Then count on.",
             svg=p, work=fr("{B} " + w), keep=[mk(num_on(p.at[:5])), EQ(num_on(p.at), f"[{n}] {w}")], ask="How can we count and not miss one?")


def count_only(src, k1, k2, order, c1=None, c2=None):
    """count only 1 kind in a mixed group. order: a word of 1s and 2s"""
    p = mixed([(k1, c1) if q == "1" else (k2, c2) for q in order]); p = tour(p, [i for i, q in enumerate(order) if q == "1"]); n = order.count("1"); w = f"{c1} {many(k1)}" if c1 else many(k1); o = f"{c2} {many(k2)}" if c2 else many(k2); w1 = f"{c1} {one(k1)}" if c1 else one(k1); at = [q for q, s in zip(p.at, order) if s == "1"]
    return P(src, f"Count only the {w}. How many?", f"{n} {w}", [TF(n), CTR(n), TRK(0, 10, m=n)], f"how many {w} there are", [f"Find the {w}. Do not count the {o}.", f"Count: there are {n} {w}."],
             f"We count only the {w}.", [f"Look for the {w}.", "Count only those.", f"There are {n} {w}."], f"Counts everything: {len(order)}.", [f"Put a cube on each {w1}.", "Count the cubes."], [f"Draw a ring on each {w1}.", "Count the rings."],
             f"Give the first step: cover the {o} with paper.", svg=p, work=fr("{B} " + w), keep=[mk(*[ring_on([q], pad=1) for q in at]), EQ(num_on(at), f"[{n}] {w}")], ask="Do we count all of them?")


def which_frame(src, n, opts, word=False):
    i = opts.index(n); L = "ABC"[i]; show = NW[n] if word else str(n); p = letters([tf(o, c=36) for o in opts], gap=36)
    return P(src, f"Which ten frame shows {show}?", L, [KT(["Frame", "How many?"], [["ABC"[j], f"{o}@{j + 1}"] for j, o in enumerate(opts)], [f"Frame {'ABC'[j]} has |{o}|." + (f" Circle [{L}]." if j == 2 else "") for j, o in enumerate(opts)], "Count the counters in each frame.", f"{L} shows {show}.", L),
             KP(list("ABC"), i, f"Find [{n}] counters.", [f"it has {o}" for o in opts if o != n], f"It has {n}", "Count each ten frame."), KS([[f"word {'ABC'[j]}", 0 if o == n else 1, f"{'ABC'[j]} has {o} counters"] for j, o in enumerate(opts)], [f"shows {show}", f"not {show}"], f"We look for {n}.", f"Circle [{L}].", "A full top row is 5.", f"{L} shows <b>{show}</b>.", ["It is", L], i)],
             f"the ten frame that shows {show}", ([f"{cap(show)} is the number {n}."] if word else []) + ["A full top row is 5. Count on from 5.", f"Frame {L} has {n} counters. Circle {L}."], "A full row in a ten frame is 5.", ["A full row is 5.", "Count on from 5.", f"{L} shows {show}."],
             "Picks a frame and does not count.", [f"Put {n} counters on an empty ten frame.", "Fill the top row first."], [f"Draw {n} dots: 5 on top, then the rest below."], "Choice of 2: cover 1 wrong frame.", svg=p, keep=([gk(["t", f"{show} = {n}", "b", 48])] if word else []) + [OWN, DONE], ask="How many are in a full row?")


def word_for(src, n, opts):
    w = NW[n]; p = tour(tf(n, c=64), range(n))
    return P(src, "How many counters? Circle the word.", w, [KT(["Word", "Number"], [[o, f"{NW.index(o)}@{j + 1}"] for j, o in enumerate(opts)], [f"{cap(o)} is |{NW.index(o)}|." + (f" The frame has {n}: [{w}]." if j == 2 else "") for j, o in enumerate(opts)], f"The word for {n} is {w}.", f"{n} is {w}.", w), KP(opts, opts.index(w), f"The frame has [{n}] counters.", [f"{o} is {NW.index(o)}" for o in opts if o != w], f"{cap(w)} is {n}", f"{n} and {w} are the same number."), KS([[f"word {o}", 0 if o == w else 1, f"{cap(o)} is {NW.index(o)}"] for o in opts], [str(n), f"not {n}"], "Count the counters. Then read each word.", f"Circle [{w}].", f"{n} is the word {w}.", f"{n} is <b>{w}</b>.", ["It is", w], opts.index(w))],
             "the word for the number", [f"Count the counters: {n}.", f"The word for {n} is {w}. Circle {w}."], "Each number has a word.", ["Count the counters.", "Read the words.", f"The word is {w}."], f"Circles {[o for o in opts if o != w][0]}: does not count again.", [f"Count {n} cubes.", f"Hold up the word card {w}."],
             [f"Write {n}. Write {w} next to it."], "Choice of 2: cover 1 wrong word.", word=w, svg=p, work=choices(opts), keep=[mk(num_on(p.at)), EQ(num_on(p.at), f"{n} = [{w}]")], ask="How many counters are there?")


def fill_track(src, vals, hide, tens=False, tools=None):
    back = vals[0] > vals[-1]; a = ", ".join(map(str, hide)); p = track(vals, hide, c=74); lo, hi = min(vals), max(vals); d = "back" if back else "on"; by = " in 10s" if tens else ""; i = vals.index(hide[0]); prev = vals[i - 1]
    return P(src, f"Count {d}{by}. Write the missing numbers.", a, tools or [TRK(vals[0], vals[-1], hide), CARDS(lo, hi, sorted(hide)), NLK(lo, hi, ASKAT(*sorted(hide)))], "the missing numbers", [f"Start at {vals[0]}. Count {d}{by}.", f"After {prev} we say {hide[0]}. The missing numbers are {a}."],
             "Counting back goes down 1 each time." if back else "Each number is 10 more." if tens else "Each number is 1 more.", [f"Start at {vals[0]}.", f"Count {d}{by}.", f"The missing numbers are {a}."], f"Goes the wrong way: writes {prev + (hide[0] < prev) * 2 - 1}." if not tens else f"Counts in 1s: writes {prev + 1}.",
             ["Put the number cards in a row.", f"Say the numbers {'back' if back else 'in order'}. Point to each card."], ["Draw the boxes.", "Say each number. Write it in its box."], f"Say it first: count {d}{by} together from {vals[0]}. Then write.", svg=p, keep=[mk(ring_on(p.at[:i], pad=2)), DONE], ask=f"Do the numbers get {'smaller' if back else 'greater'}?")


def more1(src, kind, n, story, less=False):
    """1 more or 1 less with things (within 10)"""
    r = n - 1 if less else n + 1; w = many(kind); p = lot(kind, n) if less else two((kind, n, None), (kind, 1, None), per=4); q = "less" if less else "more"
    return P(src, story, f"{r} {w}", [TF(n) if less else TF2(n, 1), PART(n, 1) if less else TRK(0, 10, m=n), NLK(0, 10, [n], HOP(n, r))], f"how many {w} there are now", [f"There are {n} {w}. {'1 goes away' if less else 'There is 1 more'}.", f"1 {q} than {n} is {r}. Now there are {r} {w}."],
             f"1 {'less is the number before' if less else 'more is the number after'}.", [f"Start with {n}.", f"1 {q} than {n} is {r}.", f"Now there are {r} {w}."], f"Finds 1 {'more' if less else 'less'}: {n + 1 if less else n - 1}.", [f"Make {n} with cubes. {'Take 1 away' if less else 'Add 1 cube'}.", "Count the cubes."],
             [f"Draw {n} dots. {'Cross out 1' if less else 'Draw 1 more'}.", "Count the dots."], f"Act it out: {n} students stand up. 1 {'sits down' if less else 'more stands up'}.", svg=p, work=fr("{B} " + w), keep=[mk(x_on(p.at[-1:])) if less else mk(ring_on(p.at[-1:], pad=3)), EQ(num_on(p.at[:r]) + (x_on(p.at[-1:]) if less else []), f"[{r}] {w}")], ask="Do we get more or less?")


def moreless(src, n, less=False):
    """1 more / 1 less than a number of 11 to 99, with a picture of the number"""
    r = n - 1 if less else n + 1; w = "less" if less else "more"; t, o = divmod(n, 10); p = tf(n, c=46) if n <= 20 else sticks10(t, o); top = 20 if n <= 20 else n + 3
    tl = [TF(n), TRK(n - 3, min(n + 3, top), m=n), NLK(10, 20, [n], HOP(n, r))] if n <= 20 else [BUN(t, o), TRK(n - 3, n + 3, m=n), NLK(n - 4, n + 4, [n], HOP(n, r))]; lo = min(n, r) - 1
    return P(src, f"What is 1 {w} than {n}?", f"{r}", tl, f"1 {w} than {n}", [f"The picture shows {n}.", f"The number {'before' if less else 'after'} {n} is {r}. 1 {w} than {n} is {r}."], f"1 {w} is the number just {'before' if less else 'after'}.", [f"Start at {n}.", f"Go 1 {'back' if less else 'on'}.", f"1 {w} than {n} is {r}."],
             f"Goes the wrong way: writes {n + 1 if less else n - 1}.", [f"Make {n} with {'counters' if n <= 20 else 'bundles and sticks'}.", f"{'Take 1 away' if less else 'Add 1'}. Count again."], [f"Write {n}. Write the number {'before' if less else 'after'} it."], f"Give the first step: point to {n} on a number track.", svg=p, work=fr(f"1 {w} than {n} is " + "{B}"),
             keep=[OWN, gk(["nl", lo, lo + 3, 1, {"j": [[n, r, f"1 {w}", 1]], "m": {str(r): "b"}}], ["eq", f"[{r}]"])], ask="Do we go on or back?")


def at_arrow(src, lo, hi, n):
    p = line(lo, hi, arrows={"": n}, hide=(n,)); v = n - 1
    return P(src, "What number is the arrow at?", f"{n}", [NLK(lo, hi, ASKAT(n)), TRK(lo, hi, [n]), KT(["Place", "Number"], [["before", f"{v}@1"], ["at the arrow", f"{n}@2"]], [f"Before the arrow is |{v}|.", f"After {v} comes [{n}]."], "Numbers on a line go in order.", f"The arrow is at {n}.", str(n))], "the number at the arrow", [f"Look at the number before the arrow: {v}.", f"The number after {v} is {n}. The arrow is at {n}."], "The numbers on a line go in order.", [f"Before the arrow is {v}.", "Count on 1.", f"The arrow is at {n}."],
             f"Writes {v}: reads the number before.", ["Put number cards in a row on the floor.", "Walk to the empty place."], ["Draw the line.", "Say each number. Write the missing one."], f"Give the first step: count from {lo} to {v} together.", svg=p, keep=[mk(ring_on([p.at[v - lo]], pad=2)), DONE], ask="What number comes before the arrow?")


def fill_line(src, lo, hi, hide, step=1):
    p = line(lo, hi, step, hide=hide); a = ", ".join(map(str, hide)); i = (hide[0] - lo) // step; by = " in 10s" if step == 10 else ""
    tb = KT(["Before", "Next"], [[str(h - step), f"{h}@{j + 1}"] for j, h in enumerate(hide)], [f"After {h - step} comes |{h}|." + (f" Write [{a}]." if j == len(hide) - 1 else "") for j, h in enumerate(hide)], f"Each number is {step} more.", f"{a}.", a)
    return P(src, f"Count on{by}. Write the missing numbers.", a, [NLK(lo, hi, ASKAT(*hide), step=step), HUN(1, 100, hide) if step == 10 else TRK(lo, hi, hide), tb if step == 10 else CARDS(lo, hi, hide)],
             "the missing numbers", [f"Start at {lo}. Count on{by}.", f"The missing numbers are {a}."], f"Each number is {step} more than the number before.", [f"Start at {lo}.", f"Count on{by}.", f"The missing numbers are {a}."], f"Skips a number: writes {hide[0] + step} first.", ["Put number cards in order.", "Turn over the missing cards."], ["Draw the line.", "Say each number. Write the missing ones."], f"Say it first: count from {lo}{by} together.",
             svg=p, keep=[mk(ring_on(p.at[:i], pad=1)), DONE], ask="Do we count on or back?")


def closer(src, lo, hi, n):
    mid = (lo + hi) // 2; r = hi if n > mid else lo; o = lo if r == hi else hi; p = line(lo, hi, arrows={"": n}, labels=[lo, mid, hi]); mm = "more" if r == hi else "less"; j1, j2 = n - lo, hi - n; jl = lambda q: f"{q} jump{'s' if q > 1 else ''}"
    return P(src, f"The arrow is at {n}. Is {n} closer to {lo} or {hi}?", f"{r}", [NLK(lo, hi, [mid, n], labels="ends"), KS([[f"word {lo}", 0 if r == lo else 1, f"From {lo} to {n} is {jl(j1)}"], [f"word {hi}", 0 if r == hi else 1, f"From {n} to {hi} is {jl(j2)}"]], ["closer", "not closer"], f"Find {n}. Count the jumps to each end.", f"Circle [{r}].", f"{n} is {mm} than {mid}. {mid} is halfway.", f"{n} is closer to <b>{r}</b>.", ["Closer to", str(r)], 0 if r == lo else 1), KT(["To", "Jumps"], [[str(lo), f"{j1}@1"], [str(hi), f"{j2}@2"]], [f"From {lo} to {n}: |{j1}|.", f"From {n} to {hi}: |{j2}|. Circle [{r}]."], "Fewer jumps is closer.", f"{n} is closer to {r}.", str(r))],
             f"which number {n} is closer to", [f"Halfway is {mid}. {n} is {mm} than {mid}.", f"{n} is closer to {r}. Circle {r}."], f"{mid} is halfway between {lo} and {hi}.", [f"Halfway is {mid}.", f"{n} is {mm} than {mid}.", f"{n} is closer to {r}."], f"Circles {o}: does not look for halfway.",
             [f"Make a number line on the floor: {lo} to {hi}.", f"Stand at {n}. Walk to the closer end."], [f"Draw a line from {lo} to {hi}. Mark {mid}."], f"Give the first step: put a finger on {mid}, the middle.", svg=p, work=choices([lo, hi]), keep=[mk(ring_on([p.at[mid - lo]], pad=2)), EQ(ring_on([p.at[r - lo]], pad=2), f"closer to [{r}]")], ask="What number is halfway?")


def which_arrow(src, lo, hi, n, spots):
    """spots: {A: number, B: number}"""
    mid = (lo + hi) // 2; L = [k for k, v in spots.items() if v == n][0]; w = [k for k in spots if k != L][0]; p = line(lo, hi, arrows=spots, labels=[lo, mid, hi]); side = "after" if n > mid else "before"
    return P(src, f"Which arrow is at {n}?", L, [KP(list(spots), list(spots).index(L), f"Start at {mid}. Count to [{n}].", [f"this arrow is at {spots[w]}"], f"This arrow is at {n}", f"{mid} is halfway."), KS([[f"word {k}", 0 if k == L else 1, f"Arrow {k} is {abs(v - mid)} {'after' if v > mid else 'before'} {mid}: {v}"] for k, v in spots.items()], [f"at {n}", f"not at {n}"], f"{mid} is halfway. Look at each arrow.", f"Circle [{L}].", f"{n} is {side} {mid}.", f"Arrow <b>{L}</b> is at {n}.", ["Arrow", L], list(spots).index(L)), KT(["Arrow", "Number"], [[k, f"{v}@{j + 1}"] for j, (k, v) in enumerate(spots.items())], [f"Arrow {k} is at |{v}|." + (f" Circle [{L}]." if j == len(spots) - 1 else "") for j, (k, v) in enumerate(spots.items())], f"Count the marks from {mid}.", f"Arrow {L} is at {n}.", L)],
             f"the arrow at {n}", [f"Halfway is {mid}. {n} is {side} {mid}.", f"Count on from {mid} to {n}. That is arrow {L}. Circle {L}."], f"{mid} is halfway between {lo} and {hi}.", [f"Halfway is {mid}.", f"{n} is {side} {mid}.", f"{n} is at arrow {L}."], f"Picks arrow {w}: does not use {mid}.", [f"Make a floor line from {lo} to {hi}.", f"Stand at {mid}. Walk to {n}."], [f"Draw a line. Write {lo}, {mid} and {hi}."],
             f"Give the first step: put a finger on {mid}.", svg=p, keep=[mk(ring_on([p.at[mid - lo]], pad=2)), DONE], ask="What number is halfway?")


def tens_of(src, t, how="frames"):
    n = 10 * t; L = ", ".join(str(10 * i) for i in range(1, t + 1))
    if how == "frames":
        c, per, b = 30, 3 if t > 4 else t, ""
        for i in range(t): b += f'<g data-frame="{i}" data-tour="{i}">{frame(10, 6 + (i % per) * (5 * c + 24), 6 + (i // per) * (2 * c + 22), c)[0]}</g>'
        p = pic(per * (5 * c + 24) - 12, (t + per - 1) // per * (2 * c + 22) - 10, b)
    else: p = sticks10(t, 0)
    th = "ten frames" if how == "frames" else "bundles of 10"
    return P(src, "How many tens? What number?", f"{t} tens = {n}", [BUN(t, 0), NLK(0, max(50, n), [], [[10 * i, 10 * i + 10, ""] for i in range(t)], step=10), PVC(n) if t > 5 else KT(["Tens", "Number"], [[str(i), f"{10 * i}@{i}"] for i in range(1, t + 1)], [f"{i} ten{'s' if i > 1 else ''} is |{10 * i}|." for i in range(1, t)] + [f"[{t} tens] is [{n}]."], "Each ten is 10 more.", f"{t} tens is {n}.", f"{t} tens = {n}")],
             "how many tens and what number", [f"Count the {th}. There are {t} tens.", f"Count in 10s: {L}. {t} tens is {n}."], "10 ones make 1 ten.", [f"There are {t} tens.", "Count in 10s.", f"{t} tens is {n}."], f"Writes {t} for the number: counts tens as ones.", [f"Make {t} towers of 10 cubes.", "Touch each tower. Count in 10s."], [f"Draw {t} sticks. 1 stick is 10.", "Count in 10s."],
             "Say it first: count in 10s with your fingers.", svg=p, work=fr("{B} tens = {B}"), keep=[OWN, eq(f"{t} tens = [{n}]")], ask="How many are in each group?")


def trays(src, n, kind, per, prompt):
    """boxes of 10 things: how many in all"""
    b, c, w, t = "", 34, many(kind), 10 * n; W = 5 * (c + 4) + 12
    for i in range(n): x, y = 4 + (i % per) * (W + 16), 4 + (i // per) * (2 * (c + 4) + 28); b += f'<g data-tray="1">{card(x, y, W, 2 * (c + 4) + 12)}{rows([(kind, None)] * 10, 5, c, 4, x + 8, y + 8)[0]}</g>'
    p = pic(per * (W + 16) - 8, (n + per - 1) // per * (2 * (c + 4) + 28) - 8, b); L = ", ".join(str(10 * i) for i in range(1, n + 1))
    return P(src, prompt, f"{t} {w}", [BUN(n, 0), NLK(0, 50, [], [[10 * i, 10 * i + 10, ""] for i in range(n)], step=10), KT(["Boxes", "How many?"], [[str(i), f"{10 * i}@{i}"] for i in range(1, n + 1)], [f"{i} box{'es' if i > 1 else ''}: |{10 * i}|." for i in range(1, n)] + [f"{n} boxes: [{t}]."], "Each box has 10. Count in 10s.", f"There are {t} {w}.", str(t))],
             f"how many {w} in all", ["Each box has 10. Count in 10s.", f"{L}. There are {t} {w}."], "When every group has 10, we count in 10s.", ["Each box has 10.", "Count in 10s.", f"There are {t} {w}."], f"Writes {n}: counts the boxes only.", [f"Make {n} towers of 10 cubes.", "Count in 10s."], [f"Draw {n} boxes. Write 10 in each box."], f"Say it first: count in 10s to {t}.",
             svg=p, work=fr("{B} " + w), keep=[OWN, eq(L.rsplit(", ", 1)[0] + f", [{t}]")], ask="How many are in each box?")


def who_is(src, kinds, n, opts):
    p = tour(lineup(kinds), range(n)); a = kinds[n - 1]; o = ORD[n - 1]; dn = [(x, y + 60, s) for x, y, s in p.at]
    return P(src, f"Start at the front. Who is {o}?", a, [KT(["Place", "Who"], [[ORD[i], f"{kinds[i]}@{i + 1}"] for i in range(n)], [f"{ORD[i]} is the |{kinds[i]}|." + (f" Circle [{a}]." if i == n - 1 else "") for i in range(n)], "Start at the front.", f"The {a} is {o}.", a), KP(opts, opts.index(a), f"Start at the front. Who is [{o}]?", [f"the {k} is {ORD[kinds.index(k)]}" for k in opts if k != a], f"The {a} is {o}", "Count from the front."), KS([[f"word {k}", 0 if k == a else 1, f"The {k} is {ORD[kinds.index(k)]}"] for k in opts], [o, f"not {o}"], "Start at the front. Count the places.", f"Circle [{a}].", "The front is 1st.", f"The <b>{a}</b> is {o}.", [f"{o}:", a], opts.index(a))],
             f"who is {o} in the line", ["The one next to the flag is 1st.", f"Count: {', '.join(ORD[:n])}. The {a} is {o}."], f"{o} means number {n} from the front.", ["Start at the front.", f"Count to {o}.", f"{cap(o)} is the {a}."], "Starts from the back of the line.", ["Stand in a line.", f"Count from the front to {o}."], ["Write 1, 2, 3 under the pictures."], "Point to the flag first. Count from there.", word=a, svg=p, work=choices(opts),
             keep=[mk(num_on(dn[:1])), EQ(num_on(dn[:n]) + ring_on([p.at[n - 1]], pad=1), f"{o}: [{a}]")], ask="Where is the front?")


def place_of(src, kinds, who):
    n = kinds.index(who) + 1; p = tour(lineup(kinds), range(n)); a = ORD[n - 1]; opts = ORD[1:4]; dn = [(x, y + 60, s) for x, y, s in p.at]
    return P(src, f"Start at the front. What place is the {who}?", a, [KT(["Who", "Place"], [[kinds[i], f"{ORD[i]}@{i + 1}"] for i in range(n)], [f"The {kinds[i]} is |{ORD[i]}|." + (f" Circle [{a}]." if i == n - 1 else "") for i in range(n)], "Start at the front.", f"The {who} is {a}.", a), KS([[f"word {k}", 0 if k == who else 1, f"The {k} is {ORD[i]}"] for i, k in enumerate(kinds[:n])], [f"the {who}", f"not the {who}"], "Start at the front. Say the places.", f"Circle [{a}].", "The front is 1st.", f"The {who} is <b>{a}</b>.", ["It is", a], n - 1), KP(opts, opts.index(a), f"Count from the front to the {who}.", [f"the {kinds[ORD.index(o)]} is {o}" for o in opts if o != a], f"The {who} is {a}", "Count from the front.")],
             f"the place of the {who}", ["Start at the front. The first one is 1st.", f"Count: {', '.join(ORD[:n])}. The {who} is {a}."], "We count places from the front.", ["Start at the front.", f"Count to the {who}.", f"The {who} is {a}."], f"Counts from the back: {ORD[len(kinds) - n]}.", ["Line up toys behind a flag.", "Say 1st, 2nd, 3rd."], ["Write 1, 2, 3 under the pictures."], "Point to the flag first. Count from there.", word=a, svg=p, work=choices(opts),
             keep=[mk(num_on(dn[:1])), EQ(num_on(dn[:n]) + ring_on([p.at[n - 1]], pad=1), f"the {who}: [{a}]")], ask="Where is the front?")


# ============================================================ comparing
def fewer(src, A, a, B, b, kind):
    """2 named rows: does B have fewer or more than A?"""
    w = "fewer" if b < a else "more"; p = named([(A, kind, a, None), (B, kind, b, None)]); at = p.at; m = min(a, b); d = abs(a - b); opts = ["fewer", "more", "the same"]; end = f"{B} has {w}."
    L = [["line", at[i][0], at[i][1] + 24, at[a + i][0], at[a + i][1] - 24, "g"] for i in range(m)]; extra = at[m:a] if a > b else at[a + m:]; cm = "less than" if b < a else "more than"
    return P(src, f"Look at {A} and {B}. What does {B} have?", w, [KS([[f"word {A}: {a}", 1 if b < a else 0, f"{A} has {'more' if a > b else 'fewer'}"], [f"word {B}: {b}", 0 if b < a else 1, f"{B} has {w}"]], ["fewer", "more"], f"Look at {B}. Is {b} {cm} {a}?", f"Circle [{w}].", f"{b} is {cm} {a}.", f"{B} has <b>{w}</b>.", [f"{B} has", w], 1), KP(opts, opts.index(w), f"{A} has {a}. {B} has [{b}].", [{"fewer": f"{b} is not less than {a}", "more": f"{b} is not more than {a}", "the same": f"{b} is not {a}"}[o] for o in opts if o != w], f"{b} is {cm} {a}", "Match 1 to 1."), KT(["Who", "How many?"], [[A, f"{a}@1"], [B, f"{b}@2"]], [f"{A} has |{a}|.", f"{B} has |{b}|. {b} is {cm} {a}. Circle [{w}]."], "Match 1 to 1 to compare.", end, w)],
             f"what {B} has: fewer or more", ["Match 1 to 1.", f"{A if a > b else B} has {d} extra. {B} has {w}."], "Fewer means a smaller number. More means a bigger number.", ["Match 1 to 1.", "Look for extra ones.", end], f"Answers for {A}, not for {B}.", [f"Make 2 rows of cubes: {a} and {b}.", "Put them side by side."], ["Draw a line from each one to its match."], "Point to the extra ones first.",
             word=w, svg=p, work=choices(opts), keep=[mk(L), EQ(L + ring_on(extra, pad=1), f"{B}: [{w}]")], ask="Who has extra?")


def match(src, k1, a, k2, b):
    ok = b >= a; w = "yes" if ok else "no"; s = 72; n = max(a, b); at, g = [], ""; X = lambda i: 14 + s / 2 + i * (s + 20); an = "an" if k2[0] in "aeiou" else "a"; m = min(a, b)
    for i in range(a): g += art(k1, X(i), 44, s); at.append((X(i), 44, s))
    for i in range(b): g += art(k2, X(i), 178, s * .84); at.append((X(i), 178, s * .84))
    p = pic(28 + n * (s + 20) - 20, 218, g, at); L = [["line", at[i][0], 84, at[a + i][0], 142, "g"] for i in range(m)]; end = f"Yes, there are {b} {many(k2)}." if ok else f"No, there are only {b} {many(k2)}."
    left = f"No {one(k1)} is left out" if ok else f"{num(a - b, k1)} {'has' if a - b == 1 else 'have'} no {one(k2)}"; en = "enough" if ok else "not enough"
    return P(src, f"Can each {one(k1)} have {an} {one(k2)}? Match.", w, [KT(["Things", "How many?"], [[many(k1), f"{a}@1"], [many(k2), f"{b}@2"]], [f"There are |{a}| {many(k1)}.", f"There are |{b}| {many(k2)}. {left}. Circle [{w}]."], f"Each {one(k1)} needs 1 {one(k2)}.", f"{cap(w)}. {left}.", w), KS([[f"word {a} {many(k1)}", 0, f"We need {a} {many(k2)}"], [f"word {b} {many(k2)}", 1, f"We have {b} {many(k2)}"]], ["we need", "we have"], f"Each {one(k1)} needs 1 {one(k2)}.", f"Circle [{w}].", f"{b} is {en}.", f"The answer is <b>{w}</b>.", ["Enough?", w], 1), KP(["yes", "no"], 0 if ok else 1, f"We need {a} {many(k2)}. We have [{b}].", [f"{b} is {en}"], f"{b} is {en}", f"Match 1 {one(k1)} to 1 {one(k2)}.")],
             f"if there are enough {many(k2)}", [f"Draw a line from each {one(k1)} to 1 {one(k2)}.", f"{left}. The answer is {w}: there are {b} {many(k2)}."], "We match 1 to 1.", ["Match 1 to 1.", "Look: is anyone left out?", end], "Looks at the pictures and does not match.", [f"Use {a} cubes and {b} counters.", "Put 1 counter on each cube."], ["Draw 1 line for each pair."], "Give the first step: draw the first line together.", word=cap(w), svg=p, work=choices(["yes", "no"]),
             keep=[mk(L), EQ(L + (ring_on(at[m:a], pad=1) if not ok else []), f"[{w}]")], ask="Is anyone left out?")


def sign(src, a, b, kind="cube", c1="red", c2="blue", frames=False):
    s = "<" if a < b else ">" if a > b else "="; w = {"<": "less than", ">": "greater than", "=": "equal to"}[s]; e = lambda q: q.replace("<", "&lt;").replace(">", "&gt;")
    if frames:
        c = 30; x2 = 6 + 5 * c + 110; h = 4 * c + 20; p = pic(x2 + 5 * c + 6, h + 62, stack(a, 6, c) + stack(b, x2, c) + T(6 + 2.5 * c, h + 40, a, 40) + T(x2 + 2.5 * c, h + 40, b, 40) + sign_circle(61 + 5 * c, h + 26))
    else: p = signpair((a, c1), (b, c2), kind)
    return P(src, "Write &lt;, &gt; or =.", f"{a} {e(s)} {b}", [CMPK(a, b), TOW(a, b), NLK(0, 20 if max(a, b) > 10 else 10, [a, b]) if a != b else KT(["Side", "How many?"], [["left", f"{a}@1"], ["right", f"{b}@2"]], [f"The left side has |{a}|.", f"The right side has |{b}|. Write [=]."], "The 2 numbers are the same.", f"{a} is equal to {b}.", "=")], f"the sign between {a} and {b}", [f"Look at the 2 numbers: {a} and {b}.", f"{a} is {w} {b}. Write {s}."], "The open side of the sign is next to the greater number." if s != "=" else "The = sign means the 2 sides are the same.", ["Count each side.", "The open side goes to the greater." if s != "=" else "The 2 sides are the same.", f"{a} is {w} {b}."],
             f"Writes {e('>' if s == '<' else '<')}: turns the sign around." if s != "=" else "Writes &lt;: looks at the color, not the number.", [f"Make 2 towers: {a} and {b} cubes.", "Put them side by side."], [f"Draw {a} dots and {b} dots.", "Match them 1 to 1."], "Choice of 2: show only 2 signs.", word=w, svg=p, keep=[OWN, DONE], ask="Which side has more?" if s != "=" else "Does one side have more?")


def who_more(src, A, a, B, b):
    """2 names with ten frames to 20: who has more"""
    W = A if a > b else B; hi, lo = max(a, b), min(a, b); c = 38; g, at = "", []
    for j, (nm, n) in enumerate(((A, a), (B, b))):
        y = 6 + j * (2 * c + 30); g += T(62, y + c + 12, nm, 34)
        for f in range(2): q, aa = frame(max(0, min(10, n - 10 * f)), 130 + f * (5 * c + 26), y, c, 0 if f else None); g += q; at += [(x, y_, s, nm) for x, y_, s in aa]
    p = pic(130 + 10 * c + 34, 4 * c + 44, g, [q[:3] for q in at]); ten = lambda i, m: [q[:3] for q in at if q[3] == i][10:m]
    return P(src, f"{A} and {B} have counters. Who has more?", W, [KT(["Who", "How many?"], [[A, f"{a}@1"], [B, f"{b}@2"]], [f"{A} has |{a}|.", f"{B} has |{b}|. {hi} is greater than {lo}. Circle [{W}]."], "1 full ten each. Then compare the ones.", f"{W} has more.", W), KP([A, B], 0 if W == A else 1, f"{A} has {a}. {B} has {b}. Who has [more]?", [f"{lo} is less"], f"{hi} is greater", "Count from 10."), KS([[f"word {A}: {a}", 0 if W == A else 1, f"{A} has {a}"], [f"word {B}: {b}", 0 if W == B else 1, f"{B} has {b}"]], ["more", "fewer"], "A full ten frame is 10. Count on from 10.", f"Circle [{W}].", f"{hi} is greater than {lo}.", f"<b>{W}</b> has more.", ["More:", W], 0 if W == A else 1)],
             "who has more", [f"{A} has 10 and {a - 10}: {a}. {B} has 10 and {b - 10}: {b}.", f"{hi} is greater than {lo}. {W} has {hi}, so {W} has more."], "Both have 1 full ten. Look at the ones.", [f"{A} has {a}.", f"{B} has {b}.", f"{W} has more: {hi}."], "Looks only at the full ten frames.", [f"Make {a} and {b} on ten frames.", "Compare the ones."], [f"Write {a} and {b}. Circle the greater number."], "Give the first step: each full frame is 10.", svg=p, work=choices([A, B]),
             keep=[mk(num_on(ten(A, a), 11, 20), num_on(ten(B, b), 11, 20)), eq(f"{hi} is more than {lo}", f"[{W}]", h=190)], ask="How many are in a full ten frame?")


def most(src, groups, least=False):
    """groups A, B, C of things: which has the most / the fewest"""
    ns = [n for k, n in groups]; t = min(ns) if least else max(ns); i = ns.index(t); L = "ABC"[i]; w = "fewest" if least else "most"; g = "smallest" if least else "greatest"; p = letters([lot(k, n, per=3, s=50) for k, n in groups], gap=50)
    return P(src, f"Which group has the {w}?", L, [KT(["Group", "How many?"], [["ABC"[j], f"{n}@{j + 1}"] for j, n in enumerate(ns)], [f"Group {'ABC'[j]} has |{n}|." + (f" {t} is the {g}. Circle [{L}]." if j == 2 else "") for j, n in enumerate(ns)], "Count each group.", f"{L} has the {w}.", L), KP(["A", "B", "C"], i, f"Count each group. Find the [{w}].", [f"it has {n}" for n in ns if n != t], f"It has {t}, the {w}", "Compare the numbers."), KS([[f"word {'ABC'[j]}", 0 if j == i else 1, f"{'ABC'[j]} has {n}"] for j, n in enumerate(ns)], [f"the {w}", f"not the {w}"], "Count each group.", f"Circle [{L}].", f"{t} is the {g} number.", f"<b>{L}</b> has the {w}.", [f"The {w}:", L], i)],
             f"the group with the {w}", [f"The groups have {ns[0]}, {ns[1]} and {ns[2]}.", f"{t} is the {g}. Circle {L}."], f"The {w} is the {g} number.", ["Count each group.", f"Find the {g} number.", f"{L} has the {w}."], f"Circles the group with the {'most' if least else 'fewest'}.", ["Make 3 cube towers.", "Stand them side by side."], ["Write the number under each group."], "Fewer: count 2 groups first. Compare them.",
             svg=p, keep=[OWN, DONE], ask="How can we find out?")


def order3(src, nums, cubes=False):
    s = sorted(nums); a = ", ".join(map(str, s)); hi = 20 if max(nums) > 10 else 10; C3 = ("red", "blue", "green")
    if cubes: H = max(nums) * 26; p = pic(380, H + 60, "".join("".join(art("cube", 60 + j * 130, 8 + H - (i + .5) * 26, 30, c) for i in range(n)) + T(60 + j * 130, H + 48, n, 40) for j, (n, c) in enumerate(zip(nums, C3))))
    else: p = pic(420, 104, "".join(f'<rect x="{10 + j * 140}" y="6" width="120" height="90" rx="12" fill="#e8f0fb" stroke="{INK}" stroke-width="3" data-cell="0"/>' + T(70 + j * 140, 68, n, 52) for j, n in enumerate(nums)))
    nl = lambda v: ["nl", 0, hi, 1, {"m": {str(x): "b" for x in v}, "l": sorted(set(s + [0, hi])) if hi == 20 else 1}]
    return P(src, "Write the numbers in order. Start with the smallest.", a, [NLK(0, hi, s), KT(["Order", "Number"], [["smallest", f"{s[0]}@1"], ["next", f"{s[1]}@2"], ["greatest", f"{s[2]}@3"]], [f"The smallest is |{s[0]}|.", f"The next is |{s[1]}|.", f"The greatest is |{s[2]}|. Write [{a}]."], "Small numbers come first when we count.", f"{a}.", a), {"k": "unitmeasure", "mode": "height", "unit": "cubes", "units": True, "items": [{"name": str(n), "len": n, "color": c} for n, c in zip(nums, C3)]} if cubes else CARDS(max(1, s[2] - 9), s[2])],
             "the order of the numbers", [f"The smallest number is {s[0]}. Write it first.", f"The next is {s[1]}. The greatest is {s[2]}. Write {a}."], "On a number line, smaller numbers come first.", ["Find the smallest.", "Then find the next one.", f"The order is {a}."], f"Starts with the greatest: {', '.join(map(str, s[::-1]))}.", ["Put the number cards on a number line.", "Read them from the left."], ["Draw a number line. Mark the 3 numbers."], "Give the first step: find the smallest together.",
             svg=p, work=fr("{B} , {B} , {B}"), keep=[gk(nl(s[:1])), gk(nl(s), ["eq", f"[{s[0]}] , [{s[1]}] , [{s[2]}]"])], ask="Which number comes first when we count?")


# ============================================================ tens and ones
def to_ten(src, n):
    r = 10 - n; p = tf(n, c=62); rest = [(5 + (i % 5 + .5) * 62, 5 + (i // 5 + .5) * 62, 40) for i in range(n, 10)]
    return P(src, "How many more make 10?", f"{r} more", [TF(n), PART(10, n), NLK(0, 10, [n], HOP(n, 10))], "how many more make 10", [f"There are {n} counters. {r} boxes are empty.", f"{n} and {r} make 10. We need {r} more."], "A full ten frame is 10.", ["A full frame is 10.", "Count the empty boxes.", f"We need {r} more."], f"Writes {n}: counts the counters.", [f"Put {n} counters on a ten frame.", "Fill the frame. Count the new ones."], ["Draw the ten frame.", "Draw dots in the empty boxes."],
             "Point to each empty box and count.", svg=p, work=fr("{B} more"), keep=[OWN, EQ(num_on(rest, size=34), f"{n} + [{r}] = 10")], ask="Is the ten frame full?")


def hands(src, n1, n2):
    n = n1 + n2; p = Pic(nc(hand_pair(n1, n2, s=190)).replace("<svg ", f'<svg data-hands="{n1} {n2}" ', 1))
    return P(src, "How many fingers?", f"{n} fingers", [{"k": "fingers", "n": n}, TF(n), WHOLE(n1, n2)], "how many fingers are up", [f"1 hand has {n1} fingers. The other hand has {n2} fingers.", f"{n1} and {n2} make {n}. There are {n} fingers."], "2 hands have 10 fingers.", [f"{n1} on this hand.", f"{n2} on that hand.", f"There are {n} fingers."], f"Counts 1 hand only: {n1}.", ["Hold up the same fingers.", "Count them all."], [f"Draw {n1} lines and {n2} lines. Count."], "Point to 1 finger at a time. Count together.", svg=p, work=fr("{B} fingers"), keep=[OWN, eq(f"{n1} + {n2} = [{n}]")], ask="How many are on each hand?")


def teen(src, n, ask="ones"):
    """a teen number is 1 ten and some ones. ask: ones (ten frames), or number (sticks)"""
    o = n - 10; sk = f"{o} more stick{'s' if o > 1 else ''}"
    if ask == "ones":
        p = tour(tf(n, c=46), range(10, n))
        return P(src, f"{n} is 1 ten and how many ones?", f"{o} ones", [TF(n), BUN(1, o), PART(n, 10)], f"how many ones {n} has", ["The first frame is full. That is 1 ten.", f"Count the yellow counters. {n} is 1 ten and {o} ones."], "10 ones make 1 ten.", ["A full frame is 1 ten.", "Count the yellow ones.", f"{n} has {o} ones."], f"Writes {n}: counts all the counters.", [f"Make {n} on 2 ten frames.", "Count the ones in the second frame."], [f"Draw 1 stick for the ten and {o} dots."], "Give the first step: 1 full frame is 1 ten.",
                 svg=p, work=fr("1 ten and {B} ones"), keep=[mk(ring_on(p.at[:10], pad=4)), EQ(num_on(p.at[10:], size=24), f"{n} = 10 + [{o}]")], ask="How many frames are full?")
    p = sticks10(1, o, 1.5)
    return P(src, "1 bundle has 10 sticks. How many sticks are there?", f"{n} sticks", [BUN(1, o), TF(n), WHOLE(10, o)], "how many sticks there are", [f"The bundle is 10. There {'are' if o > 1 else 'is'} {sk}.", f"10 and {o} make {n}. There are {n} sticks."], f"10 and {o} make {n}.", ["The bundle is 10.", f"Count on {o} more.", f"There are {n} sticks."], f"Writes {o + 1}: counts the bundle as 1.", [f"Tie 10 sticks. Put {sk} next to them.", "Count on from 10."], [f"Draw 1 stick for the ten and {num(o, 'dot')}.", "Count on from 10."], "Say it first: 10. Then count on.",
             svg=p, work=fr("{B} sticks"), keep=[OWN, eq(f"10 + {o} = [{n}]")], ask="How many are in the bundle?")


def teen20(src, n):
    """count the counters in 2 ten frames"""
    o = n - 10; p = tour(tf(n, c=46), range(10, n))
    return P(src, "How many counters?", f"{n} counters", [TF(n), BUN(1, o), BEAD(n)], "how many counters there are", ["The first frame is full. That is 10.", f"Count on from 10. There are {n} counters."], "A full ten frame is 10.", ["A full frame is 10.", f"Count on {o} more.", f"There are {n} counters."], f"Writes {o}: counts only the second frame.", ["Fill a ten frame with counters.", f"Put {o} more. Count on."], [f"Draw 1 stick for the ten and {o} dots."], "Say it first: 10. Then count on.", svg=p, work=fr("{B} counters"),
             keep=[mk(ring_on(p.at[:10], pad=4)), EQ(num_on(p.at[10:], 11, 22), f"10 + {o} = [{n}]")], ask="Is the first frame full?")


def twenty_tens(src):
    p = tf(20, c=46); R1, R2 = ring_on(p.at[:10], pad=4), ring_on(p.at[10:], pad=4)
    return P(src, "There are 20 counters. How many tens?", "2 tens", [NLK(0, 20, [20], [(0, 10), (10, 20)], 10), KP(["1 ten", "2 tens", "20 tens"], 1, "How many frames are [full]?", ["1 ten is only 10", "20 tens is too many"], "2 frames are full", "1 full frame is 1 ten."), KT(["Tens", "Number"], [["1", "10@1"], ["2", "20@2"]], ["1 ten is |10|.", "[2 tens] is |20|."], "1 full frame is 1 ten.", "20 is 2 tens.", "2 tens")], "how many tens are in 20", ["1 full frame is 1 ten.", "2 frames are full. 20 is 2 tens."], "2 tens make 20.", ["A full frame is 1 ten.", "Count the full frames.", "20 is 2 tens."], "Writes 20: counts the ones.", ["Make 2 towers of 10 cubes.", "Count the towers."], ["Draw 2 sticks. 1 stick is 10."], "Give the first step: ring 1 full frame.",
             svg=p, work=fr("{B} tens"), keep=[mk(R1), EQ(R1 + R2, "20 = [2] tens")], ask="How many frames are full?")


def twenty_more(src, n):
    r = 20 - n; c = 46; p = tf(n, c=c); rest = [(5 + 5 * c + 26 + (i % 5 + .5) * c, 5 + (i // 5 + .5) * c, 30) for i in range(n - 10, 10)]
    return P(src, "How many more make 20?", f"{r} more", [TF(n), PART(20, n), NLK(10, 20, [n], HOP(n, 20))], "how many more make 20", [f"There are {n} counters. {r} boxes are empty.", f"{n} and {r} make 20. We need {r} more."], "2 full ten frames are 20.", ["2 full frames are 20.", "Count the empty boxes.", f"We need {r} more."], f"Writes {n}: counts the counters.", [f"Put {n} counters on 2 ten frames.", "Fill the frames. Count the new ones."], ["Draw the frames. Draw dots in the empty boxes."], "Point to the empty boxes. Count them.", svg=p, work=fr("{B} more"),
             keep=[OWN, EQ(num_on(rest, size=26), f"{n} + [{r}] = 20")], ask="Are both ten frames full?")


def packs(src, t, o, both=False):
    """bundles of 10 and single sticks. both: ask for the tens and the ones, not the number"""
    n = 10 * t + o; p = sticks10(t, o); L = ", ".join(str(10 * i) for i in range(1, t + 1)); ans = f"{t} tens and {o} ones"
    tl = [BUN(t, o), PVC(n), KT(["Part", "How many?"], [["tens", f"{t}@1"], ["ones", f"{o}@2"], ["number", f"{n}@3"]], [f"There are |{t}| tens.", f"There are |{o}| ones.", f"{ans} is [{n}]."] if not both else [f"There are [{t} tens].", f"There are [{o} ones].", f"The number is |{n}|."], "Count the tens first. Then the ones.", f"{ans} is {n}.", ans if both else str(n))]
    if both: tl[0] = KS([[f"word {t} bundles", 0, "1 bundle is 1 ten"], [f"word {o} sticks", 1, "1 stick is 1 one"]], ["tens", "ones"], "Count the bundles. Count the sticks.", f"Write [{ans}].", "1 bundle is 10 sticks.", f"There are <b>{ans}</b>.", ["It is", ans])
    if both:
        return P(src, "How many tens? How many ones?", ans, tl, "how many tens and ones", ["1 bundle is 1 ten. 1 stick is 1 one.", f"Count: {ans}."], "1 bundle is 1 ten.", ["1 bundle is 1 ten.", "1 stick is 1 one.", f"There are {ans}."], f"Writes {o} tens and {t} ones: mixes them up.", [f"Make {t} bundles of 10 and {o} sticks.", "Count the bundles. Count the sticks."], [f"Draw {t} sticks for the tens and {o} dots."], "Give the first step: count only the bundles.",
                 svg=p, work=fr("{B} tens and {B} ones"), keep=[OWN, eq(f"[{t}] tens", f"[{o}] ones", h=190)], ask="Which are the tens?")
    return P(src, "1 bundle has 10 sticks. How many sticks are there?", f"{n} sticks", tl, "how many sticks there are", [f"Count the bundles in 10s: {L}.", f"Count on the {o} ones. There are {n} sticks."], "Tens first, then ones.", ["Count in 10s.", "Then count the ones.", f"There are {n} sticks."], f"Writes {t + o}: counts a bundle as 1.", [f"Make {t} bundles of 10 and {o} sticks.", "Count in 10s, then in 1s."], [f"Draw {t} sticks for the tens and {o} dots."], f"Say it first: count in 10s to {10 * t}.", svg=p, work=fr("{B} sticks"),
             keep=[OWN, eq(f"{10 * t} + {o} = [{n}]")], ask="How many are in 1 bundle?")


def breakup(src, n):
    t, o = divmod(n, 10); m = pwm(n, 10 * t, None); s = sticks10(t, o); v = vb(s); p = pic(360 + v[2], 246, inner(m, 0, 0)[0] + inner(s, 350, (246 - v[3]) / 2)[0], m.at)
    return P(src, f"Break {n} into tens and ones. What is the missing part?", f"{o}", [PART(n, 10 * t), BUN(t, o), PVC(n)], f"the ones in {n}", [f"{n} has {t} tens. That is {10 * t}.", f"{n} is {10 * t} and {o}. The missing part is {o}."], f"{n} is {t} tens and {o} ones.", [f"The tens part is {10 * t}.", "Count the ones.", f"The missing part is {o}."], f"Writes {n}: does not take out the tens.", [f"Make {n} with bundles and sticks.", "Move the tens away. Count the ones."], ["Draw a part-whole model.", "Write the tens in 1 part."], "Give the first step: cover the bundles. Count the rest.",
             svg=p, keep=[mk(ring_on([p.at[1]], pad=4)), DONE], ask="How many tens are there?")
