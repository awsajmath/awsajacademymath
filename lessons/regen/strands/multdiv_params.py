"""The lesson's own wording, as params for the Multiplication and Division types (lessons/regen/strands/multdiv.js).

coverage_strands.params_for reads the wording of the shared types (an op, 1/10/100 more ...). These are the params of
the round 2 types (Dec 11), so that Easier / Same / Harder keep the lesson's own kind of problem:
    multdiv_doublefact  h      the table that is doubled: the 2s to find the 4s (2), the 3s for the 6s (3), the 4s for the 8s (4)
    multdiv_adjust      m      the near number: × 9 (from × 10), × 11, × 99, × 101, × 999
    multdiv_split       factor, parts   the factor split (not n: tier_for keeps n for the CPV key number): 7 = 5 + 2, 11 = 10 + 1, 12 = 10 + 2, 9 = 6 + 3, 6 = 5 + 1
    multdiv_related     op     × or ÷ (the known fact's operation); tens 1 (a first line in tens: 4 × 6 tens = [] tens); side b (4 × 60)
    multdiv_nextfact    dir    + (more groups) or − (fewer groups)
Round 3 (Dec 18):
    multdiv_combos      kind (two, three, back), blank (the frame is [] × [] = []), unit (the frame ends in the word), style (menu, cafe)
    multdiv_timesword   kind (bigger, times, smaller, moretimes), ctx (count, money, length, height, weight)
    multdiv_twostep     unit (the answer line ends with the things)
    multdiv_pkshare     kind (each, left)
    multdiv_x5          half ('sign': [] ÷ 2 = []), verb ('Find')
    multdiv_onezero     kind (vase, k), forms (the lesson's own lines: 'a×1', '1×a', 'a×0', '0×a', 'a÷1', 'a÷a', '1×?', '?×1', 'a×?0', '?÷1', 'a÷?1')
and the size class of the lesson's own numbers (c, k or big: a tier field, see size_class below).

    wording(type, text) -> dict of params (empty when the words say nothing)
"""
import re

SPLITS = {6: (5, 1), 7: (5, 2), 8: (5, 3), 9: (6, 3), 11: (10, 1), 12: (10, 2)}


def _pairs(text):
    return [(int(a), int(b)) for a, b in re.findall(r"(?<![\d,])(\d+) × (\d+)(?![\d,])", text)]


def wording(t, text):
    P = {}
    if t == "multdiv_doublefact":
        m = re.search(r"Use the (\d+)s to find the (\d+)s|Double the (\d+)s fact|Use a (\d+)s fact", text)
        h = next((int(g) for g in (m.groups() if m else ()) if g), None)
        if h is None:
            ps = _pairs(text)
            for a, b in ps:
                if (a, 2 * b) in ps:
                    h = b
                    break
        if h in (2, 3, 4):
            P["h"] = h
    elif t == "multdiv_adjust":
        m = re.search(r"\d × (9|11|99|101|999)\b", text.replace(",", ""))
        if m:
            P["m"] = int(m.group(1))
    elif t == "multdiv_split":
        m = re.search(r"(?:Split|Partition) (\d+) into (\d+) (?:\+|and) (\d+)|\b(\d+) = (\d+) \+ (\d+)\.", text)
        if m:
            g = [int(x) for x in m.groups() if x]
            n, x, y = g[0], g[1], g[2]
            if x + y == n and n in SPLITS:
                P.update(factor=n, parts=[max(x, y), min(x, y)])
        elif re.search(r"\b10 and 1\b|into 10 and 1|10 \+ 1", text):
            P.update(factor=11, parts=[10, 1])
    elif t == "multdiv_related":
        m = re.search(r"(?:I know|Use) [\d,]+ (×|÷) \d|^[\d,]+ (×|÷) \d+ = [\d,]+\. Use (?:it|this)", text)
        if m:
            P["op"] = m.group(1) or m.group(2)
        work = text.split(" | ", 1)[-1]
        if re.match(r"[\d,]+(?: tens)? [×÷] \d+(?: tens)? = tens", work):
            P["tens"] = 1  # the lesson's first line counts in tens: "4 × 6 tens = [] tens", "21 tens ÷ 7 = [] tens"
        k = re.search(r"(?:I know|Use) (\d+) × (\d+) =", text)
        if k and re.search(r"(?<![\d,])" + k.group(1) + r" × " + k.group(2) + r"0\b", work) and k.group(1) != k.group(2):
            P["side"] = "b"  # the tens on the second factor, as the lesson writes them: 4 × 60, 4 × 600
    elif t == "multdiv_nextfact":
        work = text.split(" | ", 1)[-1]
        if re.search(r"= [\d,]+ −", work):
            P["dir"] = "−"
    elif t in ROUND3:
        P.update(ROUND3[t](text))
    P.update(size_class(t, text))
    return P


# ---------------------------------------------------------------- round 3 (Dec 18): the lesson's own kind of problem
def _combos(text):
    story, frame = (text.split(" | ", 1) + [""])[:2]
    P = {}
    if story.startswith("There are "):
        P["kind"] = "back"
    elif len(re.findall(r"\d+ [a-z]", story)) == 3:
        P["kind"] = "three"
    if story.startswith("A menu has"):
        P["style"] = "menu"
    elif story.startswith("A cafe has"):
        P["style"] = "cafe"
    if re.match(r"×(?: ×)? =", frame):
        P["blank"] = 1
    if re.search(r"= [a-z]+$", frame):
        P["unit"] = 1
    return P


def _timesword(text):
    story = text.split(" | ", 1)[0]
    kind = ("moretimes" if re.search(r"How many more", story) else "times" if re.search(r"How many times as", story)
            else "smaller" if re.search(r"(?:That is|It costs) \d+ times as much as", story) else "bigger")
    ctx = ("money" if re.search(r"\bQR\b", story) else "weight" if re.search(r"pounds|weighs", story) else "height" if re.search(r"\btall\b", story)
           else "length" if re.search(r"\blong\b|\bfeet\b|\binches\b", story) else "count")
    return {"kind": kind, "ctx": ctx}


OZ_FORMS = [("a÷a", r"(\d+) ÷ \1 ="), ("a×1", r"\d+ × 1 ="), ("1×a", r"1 × \d+ ="), ("a×0", r"\d+ × 0 ="), ("0×a", r"0 × \d+ ="), ("a÷1", r"\d+ ÷ 1 ="),
            ("1×?", r"1 × = \d+"), ("?×1", r"× 1 = \d+"), ("a×?0", r"\d+ × = 0"), ("?÷1", r"÷ 1 = \d+"), ("a÷?1", r"\d+ ÷ = 1")]


def oz_forms(frame):
    """the lesson's own lines of a 1 and 0 problem ("3 × 1 = 1 × 9 = 7 × 0 =" -> a×1, 1×a, a×0), or None"""
    out, rest = [], frame.strip()
    while rest:
        for f, rx in OZ_FORMS:
            m = re.match(rx + r"(?: |$)", rest)
            if m:
                out.append(f)
                rest = rest[m.end():].strip()
                break
        else:
            return None
    return out if len(out) >= 2 else None


def _onezero(text):
    story, frame = (text.split(" | ", 1) + [""])[:2]
    if re.match(r"There are \d+ [a-z]+\. There (?:are 0|is 1)", story):
        return {"kind": "vase", "k": 1 if "There is 1" in story else 0}
    f = oz_forms(frame)
    return {"forms": f} if f else {}


def _twostep(text):
    return {"unit": 1} if re.search(r"= [a-z]+$", text) else {}


def _pkshare(text):
    return {"kind": "left"} if "left over" in text else {}


def _x5(text):
    P = {"verb": "Find"} if text.startswith("Find") else {}
    if re.search(r"÷ 2 =", text):
        P["half"] = "sign"
    return P


ROUND3 = {"multdiv_x5": _x5, "multdiv_pkshare": _pkshare, "multdiv_combos": _combos, "multdiv_timesword": _timesword, "multdiv_onezero": _onezero, "multdiv_twostep": _twostep}


# ---------------------------------------------------------------- the size class of the lesson's own numbers
# The tiers of these types carry a class field (c, k or big). The size key that coverage_strands reads from all the
# numbers in the text cannot tell 4 × 9 from 11 × 9 here (the lesson's frame often prints a part answer: "6 × 10 = 60"),
# so the class is read from the one number that sets the level, and tier_for keeps only the tiers of that class.
def _cls(a):
    return 0 if a <= 5 else 1 if a <= 10 else 2


def _c4(x):
    return 0 if x <= 3 else 1 if x <= 5 else 2 if x <= 8 else 3


def _pcls(p):
    return 0 if p <= 20 else 1 if p <= 40 else 2 if p <= 72 else 3


def size_class(t, text):
    nums = lambda rx: [int(x.replace(",", "")) for x in re.search(rx, text).groups()] if re.search(rx, text) else None
    if t == "multdiv_family":
        g = nums(r"(\d+) × (\d+) =")
        return {"c": _pcls(g[0] * g[1])} if g else {}
    if t == "multdiv_divfacts":
        g = nums(r"\d+ × \d+ = (\d+)\. Write")
        return {"c": _pcls(g[0])} if g else {}
    if t in ("multdiv_twofacts", "multdiv_fourfacts"):
        g = nums(r"(\d+) (?:rows|groups) of (\d+)")
        return {"c": min(2 if t == "multdiv_twofacts" else 2, _pcls(g[0] * g[1]))} if g else {}
    if t == "multdiv_doublefact":
        for a, b in _pairs(text):
            if (a, 2 * b) in _pairs(text):
                return {"c": _cls(a)}
        return {}
    if t == "multdiv_adjust":
        g = nums(r"(\d+) × (9|11|99|101|999)\b")
        if not g:
            g = nums(r"(\d+) × (10)\b")
        if not g:
            return {}
        a, m = g
        return {"c": _cls(a) if m in (9, 10, 11) else 0 if a <= 30 else 1 if a <= 99 else 2}
    if t == "multdiv_split":
        ps = _pairs(text)
        return {"c": _cls(ps[0][1])} if ps else {}
    if t == "multdiv_related":
        g = nums(r"(?:I know |Use |^)([\d,]+) (?:×|÷) (\d+) = ([\d,]+)")
        if not g:
            return {}
        a, b, c = g
        big = max(a, b) if re.search(r"(?:I know |Use |^)[\d,]+ × ", text) else max(b, c)
        return {"c": 0 if big <= 5 else 1 if big <= 9 else 2 if big <= 12 else 3}
    if t == "multdiv_timesas":
        g = nums(r"(\d+) = \d+ × \d+")
        return {"c": 0 if g[0] <= 25 else 1 if g[0] <= 60 else 2} if g else {}
    if t == "multdiv_nextfact":
        g = nums(r"(\d+) × (\d+) = [\d,]+(?:\.| to find)(?: Use (?:it|this) to (?:find|work out)| Work out)? (\d+) × (\d+)")
        if not g:
            return {}
        x1, y1, x2, y2 = g
        gfirst = x1 == x2
        gg, k, k2 = (x1, y1, y2) if gfirst else (y1, x1, x2)
        d = abs(k2 - k)
        c = 0 if gg <= 10 and k <= 10 and d == 1 and gg in (2, 5, 10) else 1 if gg <= 10 and k <= 10 and d == 1 else 2 if gg <= 12 else 3 if k <= 9 else 4
        return {"k": c}
    if t == "multdiv_story":
        # the tier field k (f25, fact, 2d1d, 3d1d, 2d2d) from the story's own two numbers: the size key cannot tell
        # 28 buses of 52 from 49 baskets of 5, or 215 shared by 14 from 554 by 7
        story = re.split(r" \|(?: |$)", text)[0]
        ns = [int(x.replace(",", "")) for x in re.findall(r"\d[\d,]*", re.sub(r"\b1 (?=\w+ (?:holds|seats|takes|has)\b)", "", story))]
        if len(ns) != 2 or min(ns) < 2:
            return {}
        div = not re.search(r"in all\?$|altogether\?$|can go\?$|are in \d+ \w+\?$|do \d+ \w+ have\?$|has \d+ (\w+)\. How many \1 are there\?$", story)
        b = min(ns)
        q = max(ns) // b if div else max(ns)
        if b >= 13:
            return {"k": "2d2d"}
        if q <= 10 and b in (2, 5, 10):
            return {"k": "f25"}
        return {"k": "fact" if q <= 12 else "2d1d" if q <= 99 else "3d1d"}
    if t == "multdiv_combos":
        story = text.split(" | ", 1)[0]
        f = [int(x) for x in re.findall(r"(\d+) [a-z]", story)]
        if story.startswith("There are ") and len(f) == 2 and f[0] % f[1] == 0:
            f = [f[1], f[0] // f[1]]  # back: the given kind and the missing one
        return {"c": _c4(max(f))} if f else {}
    if t == "multdiv_timesword":
        story = text.split(" | ", 1)[0]
        ns = [int(x.replace(",", "")) for x in re.findall(r"\d[\d,]*", story)]
        m = re.search(r"(\d+) times as", story)
        if len(ns) != 2:
            return {}
        if m and not re.search(r"(?:That is|It costs) \d+ times as much as", story):
            b = ns[0] * ns[1]  # bigger: the smaller amount and t (the answer is not in the story)
        else:
            b = max(ns)  # how many times, smaller, more and times: the bigger amount is in the story
        return {"c": 0 if b <= 25 else 1 if b <= 90 else 2 if b <= 225 else 3}
    if t == "multdiv_x5":
        g = nums(r"([\d,]+) × 5\b")
        return {"c": 0 if g[0] <= 9 else 1 if g[0] <= 30 else 2 if g[0] <= 99 else 3 if g[0] <= 999 else 4} if g else {}
    if t == "multdiv_pkshare":
        g = nums(r"Share (\d+) ")
        return {"c": 0 if g[0] <= 5 else 1 if g[0] <= 7 else 2} if g else {}
    if t == "multdiv_twostep":
        g = nums(r"(\d+) × (\d+) =") or nums(r"1 \w+ has (\d+) ")  # "1 pack has 12 pens. The teacher buys 6 packs."
        if not g:
            return {}
        k = g[-1]  # the group size (the lessons write groups × size: 4 × 9 for 4 boxes of 9)
        return {"c": 0 if k in (2, 5, 10) else 1 if k <= 9 else 2 if k <= 12 else 3 if k <= 30 else 4}
    if t == "multdiv_onezero":
        ns = [int(x) for x in re.findall(r"\d+", text)]
        big = max([x for x in ns if x > 1] or [2])
        return {"c": 0 if big <= 5 else 1 if big <= 10 else 2 if big <= 20 else 3 if big <= 99 else 4}
    if t == "multdiv_divfactors":
        g = nums(r"÷ (\d+)")
        return {"big": 1 if g[0] > 9 else 0} if g else {}
    return {}
