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
        m = re.search(r"(?:Split|Break apart) (\d+) into (\d+) (?:\+|and) (\d+)|\b(\d+) = (\d+) \+ (\d+)\.", text)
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
    if t == "multdiv_twofacts" and re.search(r"Write (?:one|a) × fact and (?:one|a) ÷ fact", text):
        g = nums(r"(\d+) (?:rows|groups) of (\d+)")
        mix = {"mix": 2 if text.startswith("Here is an array") else 1}  # round 5: one × fact and one ÷ fact
        return dict(mix, c=min(2, _pcls(g[0] * g[1]))) if g else mix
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


# ---------------------------------------------------------------- round 4 (Dec 18): Tiny checks, Draw it, Circle the picture
# Each returns the lesson's own params, and the tier field c read from the lesson's own numbers (the same classes the
# solvers in multdiv4_test.js use), so Same is the lesson's own level.
NOUN4 = {"cookies": "cookie", "apples": "apple", "buttons": "button", "counters": "counter", "coins": "coin", "strawberries": "strawberry",
         "dates": "date", "shells": "shell", "sheep": "sheep", "cows": "cow", "chicks": "chick", "cakes": "cake", "raisins": "raisin",
         "cubes": "cube", "seeds": "seed"}


def _band(x, cuts):
    i = 0
    while i < len(cuts) and x > cuts[i]:
        i += 1
    return i


def _isprime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def claim_class(s):
    """the claim's kind and class (multdiv4_test.js claim()), or None"""
    N = lambda x: int(x.replace(",", ""))
    m = re.match(r"([\d,]+) × ([\d,]+) = [\d,]+$", s)
    if m:
        a, b = N(m[1]), N(m[2])
        if a <= 1 or b <= 1:
            return "zero", _band(b if a <= 1 else a, [12, 99])
        big, small = max(a, b), min(a, b)
        c = 5 if small >= 13 else 4 if big >= 1000 else 3 if big >= 100 else 2 if big >= 13 else 0 if (a in (2, 5, 10) or b in (2, 5, 10)) and big <= 10 else 1
        return "mul", c
    m = re.match(r"([\d,]+) ÷ (\d+) = ([\d,]+) r \d+$", s)
    if m:
        a, b = N(m[1]), int(m[2])
        return "rem", 3 if b >= 12 else 2 if a >= 1000 else 1 if a >= 100 else 0
    m = re.match(r"([\d,]+) ÷ ([\d,]+) = [\d,]+$", s)
    if m:
        a, b = N(m[1]), N(m[2])
        q = a / b
        return "div", (5 if a >= 1000 else 4) if b >= 12 else 3 if a >= 1000 else 2 if a >= 100 and q >= 12 else 1 if q >= 12 else 0
    m = re.match(r"half of (\d+) is \d+$", s, re.I)
    if m:
        return "half", _band(int(m[1]) // 2, [5, 10, 24])
    m = re.match(r"double (\d+) is \d+$", s, re.I)
    if m:
        return "double", _band(int(m[1]), [5, 10, 24])
    m = re.match(r"([\d,]+) is (?:even|odd)$", s)
    if m:
        return "even", _band(N(m[1]), [20, 99])
    m = re.match(r"[\d,]+ is a multiple of (\d+)$", s)
    if m:
        d = int(m[1])
        return "multiple", 0 if d in (2, 5, 10) else 1 if d <= 4 else 2 if d <= 9 else 3
    m = re.match(r"\d+ is a factor of (\d+)$", s)
    if m:
        return "factor", _band(int(m[1]), [20, 50])
    m = re.match(r"\d+, \d+ and \d+ are factors of (\d+)$", s)
    if m:
        return "factors3", _band(int(m[1]), [12, 30])
    m = re.match(r"(\d+) is (?:a )?prime(?: number)?$", s)
    if m:
        return "prime", _band(int(m[1]), [20, 50])
    m = re.match(r"(?:All multiples of (\d+) are multiples of|Every number divisible by (\d+) is divisible by) (\d+)$", s)
    if m:
        a, b = int(m[1] or m[2]), int(m[3])
        sm = (2, 4, 5, 10)
        return "allmult", 0 if a in sm and b in sm else 2 if max(a, b) >= 12 else 1
    return None


SENT4 = (r"[\d,]+ [×÷] [\d,]+ = [\d,]+(?: r \d+)?|half of \d+ is \d+|double \d+ is \d+|\d+ is (?:even|odd)|\d+ is a multiple of \d+"
         r"|\d+, \d+ and \d+ are factors of \d+|\d+ is prime|All multiples of \d+ are multiples of \d+|Every number divisible by \d+ is divisible by \d+")


def _claim(text):
    story, work = (text.split(" | ", 1) + [""])[:2]
    P = {}
    rows = re.findall(r"(\d+ is a factor of \d+|\d+ is a prime number)\. True False", work)
    if story == "Circle True or False." and len(rows) == 3:
        cs = [claim_class(x) for x in rows]
        return {"kind": cs[0][0], "rows": 1, "c": max(c for k, c in cs)}
    m = re.search(SENT4, story, re.I)
    s = m.group(0) if m else ""
    sp = re.match(r"(Tiny|[A-Z][a-z]+) says", story)
    sp = sp.group(1) if sp else None
    c = claim_class(s)
    if not c:
        return {}
    P["kind"], P["c"] = c
    P["who"] = "tiny" if sp == "Tiny" else "name" if sp else "none"
    P["ask"] = "tf" if "True or False" in story else "correct" if "correct?" in story else "agree" if "Agree" in story else "yesno"
    if s.startswith("Every number divisible"):
        P["phrase"] = "div"
    return P


def _fairpic(text):
    for k, rx in (("fairyes", r"Circle yes if it is fair"), ("pickfair", r"Circle the plates that are fair"), ("pickeq", r"Circle the equal groups"), ("double", r"Is it a double"),
                  ("same", r"The same\?"), ("parts", r"Are the 2 parts equal"), ("equal", r"Are the (?:2 )?groups equal"), ("fair", r"Is it fair")):
        if re.search(rx, text):
            return {"ask": k}
    return {}


def _pkdraw(text):
    P = {}
    m = re.search(r"(\d+) ([a-z]+)", text)
    nums = [int(x) for x in re.findall(r"\d+", text.split(" | ")[0])]
    w = re.search(r"\b(" + "|".join(NOUN4) + r")\b", text)
    if w:
        P["obj"] = NOUN4[w.group(1)]
    if text.startswith("Share the"):
        P["form"] = "onplates"
    elif text.startswith("Draw the"):
        P["form"] = "counters"
    elif "equal groups of" in text:
        P["form"] = "equal"
    elif text.startswith("Put the"):
        P["form"] = "put"
    if "teddies" in text:
        P["holder"] = "teddies"
    if "Circle how many each" in text:
        P["ask"] = "circle"
    elif "left over" in text:
        P["ask"] = "left"
    n = nums[0] if nums else 4
    g = nums[1] if len(nums) > 1 else 2
    P["c"] = 3 if n > 12 else (0 if n <= 4 else 1) if g == 2 else 2
    return P


PKGROUP_LEADS = [
    (r"^Put (\d+) sheep in each field\. How many fields do we need\?", "Put {k} sheep in each field. How many fields do we need?", "sheep", {}),
    (r"^Put the (\d+) sheep (\d+) in a field\.", "Put the {n} sheep {k} in a field. How many fields do you use? Circle.", "sheep", {"circ": 1, "nk": 1}),
    (r"^Put the cows in groups of (\d+)\.", "Put the cows in groups of {k}. How many fields?", "cow", {}),
    (r"^Put the chicks in groups of (\d+)\.", "Put the chicks in groups of {k}. How many are left over?", "chick", {"ask": "left"}),
    (r"^Put (\d+) cakes on each plate\.", "Put {k} cakes on each plate. How many plates?", "cake", {}),
    (r"^Show (\d+) raisins on each cookie\.", "Show {k} raisins on each cookie. Count the cookies.", "raisin", {}),
    (r"^Show towers of (\d+) cubes\.", "Show towers of {k} cubes. Count the towers.", "cube", {}),
    (r"^Show (\d+) seeds in each pot\.", "Show {k} seeds in each pot. Find what is left.", "seed", {"ask": "left"}),
    (r"^Count the groups of (\d+)\. Circle the number\.", "Count the groups of {k}. Circle the number.", "counter", {"circ": 1}),
    (r"^1\. Circle groups of (\d+)\. 2\. Circle the number of groups\.", "1. Circle groups of {k}. 2. Circle the number of groups.", "counter", {"circ": 1}),
    (r"^1\. Circle groups of (\d+)\. 2\. Color the one left over\.", "1. Circle groups of {k}. 2. How many are left over?", "counter", {"ask": "left"}),
    (r"^Draw a loop around each group of (\d+)\. Circle the one left over\.", "Draw a loop around each group of {k}. How many are left over?", "counter", {"ask": "left"}),
    (r"^Draw a loop around each group of (\d+)\. \|", "Draw a loop around each group of {k}. How many groups?", "counter", {}),
    (r"^\| Put (\d+) counters in groups of (\d+)\.", "Put {n} counters in groups of {k}. How many groups?", "counter", {"unit": 1, "nk": 1}),
]


def _pkgroup(text):
    for rx, lead, obj, extra in PKGROUP_LEADS:
        m = re.search(rx, text)
        if m:
            P = {"lead": lead, "obj": obj}
            P.update({k: v for k, v in extra.items() if k != "nk"})
            if extra.get("nk"):
                n = int(m.group(1))
                P["c"] = 0 if n <= 8 else 1 if n <= 12 else 2 if n <= 16 else 3
            return P
    return {}


def _oddeven(text):
    m = re.match(r"Show (\d+) counters in 2 groups\. (Circle|Find:) (odd or even|even or odd)\.", text)
    if m:
        n = int(m.group(1))
        return {"form": "pic", "lead": "Show {n} counters in 2 groups. " + m.group(2) + " " + m.group(3) + ".", "order": "eo" if m.group(3).startswith("even") else "oe", "c": _band(n, [5, 10, 20])}
    if text.startswith("Count all the counters"):
        return {"form": "pic", "order": "eo"}
    m = re.match(r"(Circle the pairs|Make pairs)\. Is (\d+) odd or even\?", text)
    if m:
        return {"form": "num", "lead": m.group(1) + ". Is {n} odd or even?", "c": _band(int(m.group(2)), [5, 10, 20, 99])}
    if text.startswith("Circle odd or even."):
        ns = [int(x) for x in re.findall(r"(\d+) is odd even", text)]
        return {"form": "rows", "c": _band(max(ns), [5, 10, 20, 99])}
    return {}


def _circleall(text):
    head, work = (text.split(" | ", 1) + [""])[:2]
    m = re.search(r"multiples of (\d+)", head)
    if m:
        d = int(m.group(1))
        return {"kind": "multiple", "m": d, "c": 0 if d in (2, 5, 10) else 1 if d <= 4 else 2 if d <= 9 else 3}
    m = re.search(r"factors of (\d+)", head)
    if m:
        return {"kind": "factor", "c": _band(int(m.group(1)), [20, 50])}
    nums = [int(x) for x in re.findall(r"\b\d+\b", re.sub(r"[a-d]\) ", "", work))] or [int(x) for x in re.findall(r"\d+", head)]
    if "prime" in head:
        return {"kind": "prime", "c": _band(max(nums or [20]), [20, 50])}
    m = re.search(r"divisible by (\d+)", head)
    if m:
        d = int(m.group(1))
        return {"kind": "divisible", "m": d, "c": 0 if d in (2, 5, 10) else 1 if d in (3, 9) else 2}
    if "even" in head:
        return {"kind": "even", "c": _band(max(nums or [20]), [20, 99])}
    return {}


ROUND4 = {"multdiv_claim": _claim, "multdiv_fairpic": _fairpic, "multdiv_pkdraw": _pkdraw, "multdiv_pkgroup": _pkgroup, "multdiv_oddeven": _oddeven, "multdiv_circleall": _circleall}
ROUND3.update(ROUND4)


# ---- round 4b: multdiv_lines (a frame of number lines with boxes; the lesson's numbers become a template) ----
from fractions import Fraction as _F

_NUM5 = r"\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?"
_TOK5 = re.compile(r"\s*(" + _NUM5 + r"|[×÷+−=])")


def _tok5(s):
    out, i, s = [], 0, s.strip()
    while i < len(s):
        m = _TOK5.match(s, i)
        if not m:
            return None
        g = m.group(1)
        out.append(_F(g.replace(",", "")) if g[0].isdigit() else g)
        i = m.end()
        while i < len(s) and s[i] == " ":
            i += 1
    return out


def _parses5(toks):
    """Every way to read the flat frame as lines of segments; a box ("B") goes where a number is missing."""
    res = []

    def go(i, lines, segs, seg, expect):
        if len(res) > 64:
            return
        if expect == "E":
            if i < len(toks) and not isinstance(toks[i], str):
                go(i + 1, lines, segs, seg + [toks[i]], "O")
            else:
                go(i, lines, segs, seg + ["B"], "O")
            if seg == [] and segs and i < len(toks) and toks[i] != "=":  # "= 1 × 8" or "= × 3": a box here, then a new line
                go(i, lines + [segs + [["B"]]], [], [], "E")
            return
        if i == len(toks):
            res.append(lines + [segs + [seg]])
            return
        t = toks[i]
        if not isinstance(t, str):
            go(i, lines + [segs + [seg]], [], [], "E")
        elif t == "=":
            go(i + 1, lines, segs + [seg], [], "E")
        else:
            go(i + 1, lines, segs, seg + [t], "E")
            if segs:  # "= 0.332 ÷ 10": the line may end at the number and the next one start with a box
                go(i, lines + [segs + [seg]], [], [], "E")

    go(0, [], [], [], "E")
    return res


def _ev5(seg):
    """Value of a segment with no box (× ÷ before + −)."""
    terms, ops, cur, op = [], [], seg[0], None
    for j in range(1, len(seg), 2):
        o, x = seg[j], seg[j + 1]
        if o in "×÷":
            if o == "÷" and x == 0:
                return None
            cur = cur * x if o == "×" else cur / x
        else:
            terms.append(cur)
            ops.append(o)
            cur = x
    terms.append(cur)
    v = terms[0]
    for o, x in zip(ops, terms[1:]):
        v = v + x if o == "+" else v - x
    return v


def _solve5(seg, V):
    """The box value that makes the segment equal V (one box)."""
    lo, hi = _F(0), _F(1)
    a = _ev5([x if x != "B" else lo for x in seg]) if True else None
    try:
        a = _ev5([x if x != "B" else _F(0) for x in seg])
        b = _ev5([x if x != "B" else _F(1) for x in seg])
        c = _ev5([x if x != "B" else _F(2) for x in seg])
    except ZeroDivisionError:
        a = None
    if a is not None and b is not None and c is not None and b - a == c - b and b != a:
        return (V - a) / (b - a)  # linear in the box
    # the box divides: seg = k / box (a ÷ box, possibly × or ÷ after)
    try:
        k = _ev5([x if x != "B" else _F(1) for x in seg])
        k2 = _ev5([x if x != "B" else _F(2) for x in seg])
    except ZeroDivisionError:
        return None
    if k is not None and k2 is not None and k2 * 2 == k and V != 0:
        return k / V
    return None


def _term5(x):
    return x.denominator & (x.denominator - 1) == 0 or all(p in (2, 5) for p in _pf5(x.denominator))


def _pf5(n):
    out, d = [], 2
    while d * d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def _check5(lines):
    """Solve a parse; None if it does not work. Returns (values of the boxes, line kinds)."""
    vals, boxes, kinds = [], [], []
    for segs in lines:
        nb = sum(s.count("B") for s in segs)
        if len(segs) < 2:
            return None
        if len(segs) == 2 and segs[0] in (["B", "+", "B"], ["B", "−", "B"]) and segs[1] == ["B"] and len(vals) >= 2:
            r = vals[-2] + vals[-1] if segs[0][1] == "+" else vals[-2] - vals[-1]
            if r < 0:
                return None
            boxes += [vals[-2], vals[-1], r]
            vals.append(r)
            kinds.append("sum")
            continue
        segs = [list(s) for s in segs]
        kind = "line"
        full = [s for s in segs if "B" not in s]
        if not full and segs[0][0] == "B" and vals:
            segs[0][0] = vals[-1]
            boxes.append(vals[-1])
            kind = "carry"
            full = [s for s in segs if "B" not in s]
        if not full or any(s.count("B") > 1 for s in segs):
            return None
        V = _ev5(full[0])
        if V is None or V < 0 or any(_ev5(s) != V for s in full):
            return None
        for s in segs:
            if "B" in s:
                x = _solve5(s, V)
                if x is None or x < 0 or not _term5(x):
                    return None
                boxes.append(x)
        vals.append(V)
        kinds.append(kind)
    return boxes, kinds


def _key5(lines, r):
    """How likely a reading is the lesson's own. A line with 3 or more full sides is 3 lines run together (320 ÷ 10 = 3,200 ÷ 100 ...);
    "2 × 5 = × 2 =" is a box that carries the line above (unless the box is the line above's answer: "9 × 5 = − 5" after 10 × 5 = 50);
    a later line starting with a box is rare; then fewer lines, then fewer boxes."""
    boxes, kinds = r
    vals, pen, runs = [], 0, 0
    for i, segs in enumerate(lines):
        full = [s for s in segs if "B" not in s]
        p10 = [f for f in full if len(f) == 3 and f[1] in "×÷" and f[2] in (10, 100, 1000)]
        runs += len(full) >= 3 or (len(full) >= 2 and len(p10) == len(full))
        if kinds[i] == "carry":
            pen += 2
        elif i and segs[0][0] == "B":
            pen += 1
        if kinds[i] == "line" and len(segs) > 2 and segs[1][0] == "B" and len(segs[1]) > 1:
            V = _ev5(full[0]) if full else None
            box = _solve5(segs[1], V) if V is not None else None
            if box is None or box not in vals:
                pen += 3
        full = [s for s in segs if "B" not in s]
        if kinds[i] == "line" and full:
            vals.append(_ev5(full[0]))
        elif kinds[i] == "sum":
            vals.append(boxes[-1] if False else None)
    return (-runs, -pen, -len(lines), -len(boxes))


def _parse5(frame):
    toks = _tok5(frame)
    if not toks:
        return None
    if not any(t in ("×", "÷") for t in toks if isinstance(t, str)) and not (len(toks) <= 4 and "=" in toks):
        return None  # + and − only: one short sentence (a prerequisite "40 − 4 =" or "26 = 20 +")
    best = None
    for lines in _parses5(toks):
        r = _check5(lines)
        if r is None or not r[0]:
            continue
        key = _key5(lines, r)
        if best is None or key > best[0]:
            best = (key, lines, r)
    return best and (best[1], best[2])


def _dstr5(x):
    if x.denominator == 1:
        return str(x.numerator)
    s = "%.6f" % float(x)
    return s.rstrip("0").rstrip(".")


def _lvl5(x):
    """(level, e): the number is m × 10^e, m not ending in 0; level sizes m."""
    s = _dstr5(x)
    e = -len(s.split(".")[1]) if "." in s else 0
    m = int(s.replace(".", ""))
    while m and m % 10 == 0:
        m //= 10
        e += 1
    if m <= 1:
        return None, e
    lv = 0 if m <= 5 else 1 if m <= 9 else 2 if m <= 12 else 3 if m <= 99 else 4 if m <= 999 else 5 if m <= 9999 else 6
    return lv, e


LINES_LEADS = re.compile(r"^(?:Complete\.|Work out\.|Find the missing numbers?\.|Write the missing numbers?\.|Multiply\.|Divide\.|Complete the division\.|"
                         r"Complete the multiplication\.|Use the array\. Complete\.|Use factors\. Complete\.|Write the multiplications for the arrays\.)?")


def _model5(lines, head):
    """The lesson's numbers as letters (a, b ... smallest first), their sizes, the links between them and the lead."""
    nums = [t for segs in lines for s in segs for t in s if not isinstance(t, str)]
    hn = [_F(x.replace(",", "")) for x in re.findall(_NUM5, head)]
    two = bool(re.search(r"\b(?:[Dd]ouble|[Hh]alve|[Hh]alf|twice)\b", head))
    plus = any(t in ("+", "−") for segs in lines for s in segs for t in s) or bool(re.search(r"[+−]|[Pp]artition| and \d", head))

    def const(x):
        if x in (0, 1) or (two and x == 2):
            return True
        lv, e = _lvl5(x)
        return lv is None
    vs = sorted({x for x in nums + hn if not const(x)})
    if len(vs) > 10:
        return None
    name = {x: "abcdefghij"[i] for i, x in enumerate(vs)}

    def nm(x):
        return name.get(x) or _dstr5(x)
    tpl = " / ".join(" = ".join(" ".join(nm(t) if not isinstance(t, str) else t for t in s) for s in segs) for segs in lines)
    lead = re.sub(_NUM5, lambda m: "{" + name[_F(m.group(0).replace(",", ""))] + "}" if _F(m.group(0).replace(",", "")) in name else m.group(0), head)
    cls = []
    for x in vs:
        lv, e = _lvl5(x)
        cls.append("%s:%d:%d" % (name[x], lv, e))
    allv = vs + sorted({x for x in nums + hn if const(x) and x not in (0, 1)} | {_F(1), _F(10), _F(100), _F(1000)} | ({_F(2)} if two else set()))
    cons = []
    # 9 next to 10 (9 × 5 = 10 × 5 − 5): one less than 10 is the lesson's link, not 3 × 3 (the 9 and 11 tables keep their 9, 11)
    near = {x for x in vs for p in (10, 100, 1000) if 0 < p - x <= 2 and (_F(p) in set(nums + hn) or p >= 100)}
    for x in vs:  # 6 is 2 × 3, 9 is 3 × 3 (the 3, 6 and 9 tables; 36 × 5 = 18 × 10)
        for k in (2, 3):
            if x >= 3 and x * k in name and _F(k) not in name and x * k not in near:
                cons.append("%d*%s=%s" % (k, name[x], name[x * k]))
    for i, x in enumerate(allv):
        for y in allv[i:]:
            for op in ("*", "+"):
                if op == "+" and not plus and not (x in name and y in name and max(_lvl5(x)[1], _lvl5(y)[1]) >= 1 and min(x, y) * 10 <= max(x, y)):
                    continue
                z = x * y if op == "*" else x + y
                if op == "*" and x == y and x in (2, 3) and z in name and x in name:  # 3 × 3 = 9 on the 3, 6, 9 tracks: 9 is 3 times the 3
                    if z not in near:
                        cons.append("%d*%s=%s" % (x, name[x], name[z]))
                    continue
                if z in name and z != x and z != y and not (op == "*" and (x == 1 or y == 1 or (x == y and x < 3))):
                    cons.append("%s%s%s=%s" % (nm(x), op, nm(y), name[z]))
    made = {c.split("=")[1] for c in cons}
    for i, x in enumerate(vs):  # 13 × 3 and 11 × 3 from 12 × 3: one more, one less
        for z in vs[i + 1:]:
            if x >= 10 and z - x in (1, 2, 3) and name[z] not in made:
                cons.append("%s+%d=%s" % (name[x], z - x, name[z]))
                made.add(name[z])
    for x in vs:  # 9 × 5 next to 10 × 5: one less than 10; 99 and 999 are always one less than 100 and 1,000
        for p in (10, 100, 1000):
            if 0 < p - x <= 2 and name[x] not in made and (_F(p) in set(nums + hn) or p >= 100):
                cons.append("%d-%d=%s" % (p, p - x, name[x]))
                made.add(name[x])
    for x in vs:  # "Use 9 ÷ 3 = 3.": one 3 is the letter, the other stays 3 (9 is always 3 times the letter), so never "Use 6 ÷ 2 = 2."
        k = "%d*%s=" % (x, name[x])
        z = next((c.split("=")[1] for c in cons if c.startswith(k)), None)
        if z:
            a, z = "{%s}" % name[x], "{%s}" % z
            lead = lead.replace("%s ÷ %s = %s" % (z, a, a), "%s ÷ %s = %d" % (z, a, x)).replace("%s × %s = %s" % (a, a, z), "%d × %s = %s" % (x, a, z))
    return {"tpl": tpl, "cls": ",".join(cls), "cons": ";".join(cons), "lead": lead, "name": name, "nm": nm}


LINES_PIC = [(r"^Use the array\. ", ""), (r"^Use the tracks\. ", ""), (r"^Write the multiplications for the arrays\.", "Complete the multiplications."),
             (r" Look at the groups of \d+\.$", ""), (r"^Use the Gattegno chart\. ", "")]


def _links5(M, head):
    """What the lesson's words say about its numbers: "Add 1 row of 7" is one more 7 (35, then 42); "double, then double again" is
    always × 4; "Choose how to split 8" keeps the 8 (7 cannot be split into equal parts)."""
    m = re.search(r"Use (\d+) ÷ (\d+) = \d+\. Add 1 row of \2\.", head)
    if m:
        c, b, d = (M["name"].get(_F(x)) for x in (int(m.group(1)), int(m.group(2)), int(m.group(1)) + int(m.group(2))))
        if c and b and d:
            M["cons"] = ";".join([x for x in M["cons"].split(";") if x and not x.endswith("=" + d)] + ["%s+%s=%s" % (b, c, d)])
    m = re.search(r"[Dd]ouble(?: it twice|, then double again)|Choose how to split (\d+)", head)
    k = M["name"].get(_F(int(m.group(1) or 4))) if m else None
    if k:
        n = m.group(1) or "4"
        M["tpl"] = " ".join(n if t == k else t for t in M["tpl"].split(" "))
        M["lead"] = M["lead"].replace("{%s}" % k, n)
        M["cls"] = ",".join(x for x in M["cls"].split(",") if not x.startswith(k + ":"))
        M["cons"] = ";".join(x for x in M["cons"].split(";") if x and k not in x)


def _lines(text):
    head, frame = (text.split("|", 1) + [""])[:2]
    head = head.strip()
    know = 0
    if frame.strip().startswith("I know: "):  # "I know: 3 × 4 = 12  3 × 40 = ..." (the known fact first)
        frame, know = frame.strip()[len("I know: "):], 1
    got = _parse5(frame)
    if not got:
        return {}
    lines, (boxes, kinds) = got
    if know and any(x == "B" for seg in lines[0] for x in seg):
        return {}
    # words that point to a picture the type does not draw (an array, tracks, groups, a chart)
    for rx, to in LINES_PIC:
        head = re.sub(rx, to, head)
    M = _model5(lines, head)
    if not M:
        return {}
    _links5(M, head)
    blk = ",".join(("i" if b.denominator == 1 else "d") + str(-1 if b == 0 or _lvl5(b)[0] is None else _lvl5(b)[0]) for b in boxes)
    out = {"tpl": M["tpl"], "cls": M["cls"], "cons": M["cons"], "lead": M["lead"], "blk": blk, "c": 0}
    if "Add 1 row of" in head:
        out["blk"] = "i"  # the answer is one more than the fact's: any 1-digit answer, or only 4 problems fit
    if know:
        out["know"] = 1
    return out


ROUND3["multdiv_lines"] = _lines


def _side5(s):
    t = _tok5(s)
    if not t or "=" in t or isinstance(t[0], str) or isinstance(t[-1], str):
        return None
    if any(isinstance(a, str) == isinstance(b, str) for a, b in zip(t, t[1:])):
        return None
    return t


def _tfrows(text):
    """True or False for each number sentence: rows "left = right True False", or one sentence in the words."""
    head, frame = [x.strip() for x in (text.split("|", 1) + [""])[:2]]
    sents, lead = [], head
    if "True False" in frame and frame.replace("True False", "").strip():
        parts = [x.strip() for x in frame.split("True False")]
        if parts[-1]:
            return {}
        sents = parts[:-1]
    else:
        m = re.match(r"^(?:Is (.+?)\? Circle True or False\.|True or false\? (.+?)|Is it true or false\? Circle\. \| (.+))$", head)
        if not m or frame not in ("True False", ""):
            return {}
        sents = [next(g for g in m.groups() if g)]
        lead = "Circle True or False."
    rows = []
    for sn in sents:
        if sn.count(" = ") != 1:
            return {}
        l, r = [_side5(x) for x in sn.split(" = ")]
        if not l or not r:
            return {}
        rows.append([l, r])
    if not 1 <= len(rows) <= 4:
        return {}
    M = _model5(rows, lead if lead != head or len(rows) > 1 else head)
    if not M:
        return {}
    tf, off, set_ = "", [], set()
    allnums = [t for row in rows for side in row for t in side if not isinstance(t, str)] + [_F(x.replace(",", "")) for x in re.findall(_NUM5, M["lead"])]
    once = {x for x in allnums if allnums.count(x) == 1}
    for i, (l, r) in enumerate(rows):
        a, b = _ev5(l), _ev5(r)
        if a is None or b is None:
            return {}
        tf += "T" if a == b else "F"
        # a side that is one number is set from the other side (the lesson's own gap: 0 when true, 32 is 36 − 4)
        if len(r) == 1 and r[0] in M["name"] and r[0] in once and len(l) > 1:
            k, x = r[0] - a, r[0]
        elif len(l) == 1 and l[0] in M["name"] and l[0] in once and len(r) > 1:
            k, x = l[0] - b, l[0]
        else:
            continue
        set_.add(x)
        off.append("%d:%s" % (i, ("-" if k < 0 else "") + _dstr5(abs(k))))
    gone = {M["name"][x] for x in set_}
    M["cons"] = ";".join(c for c in M["cons"].split(";") if c and not (set(re.findall(r"[a-j]", c)) & gone))
    if "{" in M["lead"] and len(rows) == 1 and lead == "Circle True or False.":
        M["lead"] = lead
    return {"tpl": M["tpl"], "cls": M["cls"], "cons": M["cons"], "lead": M["lead"], "tf": tf, "off": ",".join(off), "c": 0}


_EXPR5 = _NUM5.join(["(?:", r")(?: [×÷+−] (?:", "))+"])


def _pick(text):
    """Circle the answer: the question's expression, a known fact in the words, the choices (a) b) c) or bare numbers)."""
    head, frame = [x.strip() for x in (text.split("|", 1) + [""])[:2]]
    m = re.match(r"^(" + _EXPR5 + r") = \? Circle\.((?: (?:" + _NUM5 + r")){3,4})$", frame)
    if m and not head:
        q, opts, let, lead = m.group(1), m.group(2).split(), 0, ""
    else:
        lt = re.findall(r"(?:^| )[a-d]\) (" + _NUM5 + r")(?= [a-d]\)|$)", frame)
        bare = frame.split() if re.fullmatch(r"(?:" + _NUM5 + r")(?: (?:" + _NUM5 + r")){2,3}", frame) else []
        opts, let = (lt, 1) if len(lt) >= 3 else (bare, 0)
        if not opts:
            return {}
        exprs = [x for x in re.finditer(_EXPR5, head) if not re.match(r" = " + _NUM5, head[x.end():])]
        if not exprs:
            return {}
        q, lead = exprs[-1].group(0), head
    qt = _side5(q)
    if not qt:
        return {}
    facts = []
    for f in re.finditer("(" + _EXPR5 + r") = (" + _NUM5 + ")", head):
        l, r = _side5(f.group(1)), _side5(f.group(2))
        if l and r and _ev5(l) == _ev5(r):
            facts.append([l, r])
    lines = facts + [[qt, ["B"]]]
    A = _ev5(qt)
    vals = [_F(o.replace(",", "")) for o in opts]
    if A is None or vals.count(A) != 1 or len(set(vals)) != len(vals):
        return {}
    M = _model5(lines, lead)
    if not M:
        return {}
    name = M["name"]
    dis = []
    for v in vals:
        if v == A:
            continue
        code = None
        for k in (1, -1, 2, -2, 3, -3, 4, -4):
            if v == A * _F(10) ** k:
                code = "p:%d" % k
                break
        ops = [t for t in qt if not isinstance(t, str)]
        for k in (2, 3, 4):
            if code is None and v == A * k:
                code = "x:%d" % k
            if code is None and v * k == A:
                code = "q:%d" % k
        if code is None and v.denominator == 1 and A.denominator == 1 and A >= 10 and str(v.numerator) == str(A.numerator)[::-1]:
            code = "rev"
        if code is None and len(ops) == 2:
            a, b = ops
            for c, w in (("sum", a + b), ("dif", abs(a - b)), ("op", a * b if "÷" in qt else (a / b if b else None)),
                         ("cat", _F(_dstr5(a) + _dstr5(b)) if a.denominator == b.denominator == 1 else None)):
                if w is not None and v == w:
                    code = c
                    break
        if code is None:
            for x, n in sorted(name.items()):
                for k in range(-3, 4):
                    if v == x * _F(10) ** k:
                        code = "v:%s:%d" % (n, k)
                        break
                if code:
                    break
        if code is None:
            d = v - A
            hit = [n for x, n in sorted(name.items()) if x == abs(d)]
            code = ("+" if d > 0 else "-") + (hit[0] if hit else _dstr5(abs(d)))
        dis.append(code)
    lv = _lvl5(A)[0]
    blk = ("i" if A.denominator == 1 else "d") + str(-1 if A == 0 or lv is None else lv)
    return {"tpl": M["tpl"], "cls": M["cls"], "cons": M["cons"], "lead": M["lead"], "blk": blk, "dis": ",".join(dis), "at": vals.index(A), "let": let, "c": 0}


ROUND3["multdiv_tfrows"] = _tfrows
ROUND3["multdiv_pick"] = _pick


def _dbl(text):
    """Doubles in words and boxes: the form, the lesson's lead ({n} the number, {m} its double), the size class c."""
    head, frame = [x.strip() for x in (text.split("|", 1) + [""])[:2]]
    band = lambda n: 0 if n <= 5 else 1 if n <= 10 else 2 if n <= 20 else 3

    def lead_of(h, n):
        m = 2 * n
        return re.sub(r"\b\d+\b", lambda x: "{n}" if int(x.group(0)) == n else "{m}" if int(x.group(0)) == m else x.group(0), h)
    mm = re.match(r"^(?:Count (\d+) and \d+\. Complete: double \d+ is ___\.|Count the spots\. Double (\d+) is ___\.|1\. Find double (\d+)\. 2\. Find it on the caterpillar\.)$", head)
    if mm:
        n = int(next(g for g in mm.groups() if g))
        lead = "Find double {n}." if head.startswith("1.") else lead_of(head.replace("Count the spots. ", ""), n)  # no spots are drawn
        return {"form": "is", "lead": lead, "c": band(n)}
    mm = re.match(r"^(Find|Circle) the number (?:that was )?doubled to make (\d+)\.$", head)
    if mm:
        n = int(mm.group(2)) // 2
        return {"form": "backc" if mm.group(1) == "Circle" else "back", "lead": lead_of(head, n), "c": band(n)}
    mm = re.match(r"^\+ = (\d+)$", frame)
    if mm and head == "Write the same number in both boxes.":
        return {"form": "same", "c": band(int(mm.group(1)) // 2)}
    mm = re.match(r"^(?:Half of|Halve) (\d+) =$", frame)
    if mm and head.startswith("Draw counters to show half of"):
        n = int(mm.group(1)) // 2
        return {"form": "half", "lead": lead_of(head, n), "hv": 1 if frame.startswith("Halve") else 0, "c": band(n)}
    ms = re.findall(r"(\d+) = \+", frame)
    if ms and re.fullmatch(r"(?:\d+ = \+ ?)+", frame):
        ns = [int(x) // 2 for x in ms]
        return {"form": "dfact", "k": len(ns), "lead": lead_of(head, ns[0]) if len(ns) == 1 else head, "c": band(max(ns))}
    parts = re.findall(r"(Double|Half of|Halve) (\d+ )?= (\d+)?", frame)
    if parts and head == "Find the missing numbers.":
        seq, ns = [], []
        for w, a, b in parts:
            if a and not b:
                seq.append("D" if w == "Double" else "H")
                ns.append(int(a) if w == "Double" else int(a) // 2)
            elif b and not a:
                seq.append("Db" if w == "Double" else "Hv" if w == "Halve" else "Hb")
                ns.append(int(b) // 2 if w == "Double" else int(b))
            else:
                return {}
        return {"form": "miss", "seq": ",".join(seq), "c": band(max(ns))}
    return {}


ROUND3["multdiv_dbl"] = _dbl


_UN5 = {"one": 0, "ones": 0, "ten": 1, "tens": 1, "hundred": 2, "hundreds": 2, "thousand": 3, "thousands": 3}


def _units(text):
    head, frame = [x.strip() for x in (text.split("|", 1) + [""])[:2]]
    band = lambda k: 0 if k == 1 else 1 if k <= 9 else 2
    pre = 1 if frame.startswith("Complete. ") else 0
    f = frame[10:] if pre else frame
    m = re.match(r"^(\d+) (ones?|tens?|hundreds?|thousands?) = (ones?|tens?|hundreds?|thousands?)$", f)
    if m:
        k, a, b = int(m.group(1)), _UN5[m.group(2)], _UN5[m.group(3)]
        if a > b:
            return {"form": "eq", "u1": a, "u2": b, "pre": pre, "c": band(k)}
        if b > a and k % 10 ** (b - a) == 0:
            return {"form": "rev", "u1": b, "u2": a, "pre": pre, "c": band(k // 10 ** (b - a))}
        return {}
    m = re.match(r"^How many (ones|tens|hundreds) (?:are in ([\d,]+)|make (\d+) (ten|hundred|thousand)s?)\? (?:ones|tens|hundreds)$", f)
    if m:
        b = _UN5[m.group(1)]
        if m.group(2):
            n = int(m.group(2).replace(",", ""))
            return {"form": "in", "u1": b, "u2": b, "c": band(n // 10 ** b)} if n % 10 ** b == 0 else {}
        return {"form": "make", "u1": _UN5[m.group(4)], "u2": b, "c": band(int(m.group(3)))}
    return {}


ROUND3["multdiv_units"] = _units


def _circlex(text):
    """Circle all that match: the options (lettered or not), the target in the words, or the options' own sentences."""
    head, frame = [x.strip() for x in (text.split("|", 1) + [""])[:2]]
    ex = _EXPR5
    tgt = None
    m = re.search(r"(?:product of|an answer of|that equal|that are equal to|divisions that equal|facts that equal) (" + _NUM5 + r")\.", head)
    if m:
        tgt = [_F(m.group(1).replace(",", ""))]
    m2 = re.search(r"ways that find (" + ex + r")\.", head)
    if m2:
        tgt = _side5(m2.group(1))
    eq = 1 if re.search(r"Circle all that are true\.|Which facts are true\?", head) else 0
    body = re.sub(r"(?:^| )[a-d]\) ", " ", " " + frame).strip()
    if eq:
        sents = re.findall("(" + ex + r") = (" + _NUM5 + ")", body)
        rows = [[_side5(a), _side5(b)] for a, b in sents]
        if re.sub("(" + ex + r") = (" + _NUM5 + ")", "", body).strip():
            return {}
    else:
        if tgt is None:
            return {}
        opts = re.findall(ex, body)
        if re.sub(ex, "", body).strip():
            return {}
        rows = [[_side5(o), list(tgt)] for o in opts]
    if not 3 <= len(rows) <= 4 or any(not a or not b for a, b in rows):
        return {}
    lead = re.sub(r" Circle all that apply\.", "", head)
    extra = None
    if m2 and len(tgt) == 3 and tgt[1] == "÷" and tgt[2] and (tgt[0] / tgt[2]).denominator == 1:
        extra = [[tgt[2], "×", tgt[0] / tgt[2]], [tgt[0]]]  # the dividend stays a multiple of the divisor
    M = _model5(rows + ([extra] if extra else []), lead)
    if not M:
        return {}
    if extra:
        M["tpl"] = " / ".join(M["tpl"].split(" / ")[:-1])
    tf = "".join("T" if _ev5(a) == _ev5(b) else "F" for a, b in rows)
    if "T" not in tf or "F" not in tf:
        return {}
    off = []
    if eq:
        allnums = [t for row in rows for side in row for t in side if not isinstance(t, str)]
        for i, (a, b) in enumerate(rows):
            if len(b) == 1 and b[0] in M["name"] and allnums.count(b[0]) == 1:
                k = b[0] - _ev5(a)
                off.append("%d:%s" % (i, ("-" if k < 0 else "") + _dstr5(abs(k))))
        gone = {M["name"][rows[int(o.split(":")[0])][1][0]] for o in off}
        M["cons"] = ";".join(c for c in M["cons"].split(";") if c and not (set(re.findall(r"[a-j]", c)) & gone))
    return {"tpl": M["tpl"], "cls": M["cls"], "cons": M["cons"], "cxl": M["lead"], "tf": tf, "off": ",".join(off), "eq": eq, "c": 0}


ROUND3["multdiv_circlex"] = _circlex


def _divcheck(text):
    """Check 702 for 3, 6 and 9. | ÷ 3? ÷ 6? ÷ 9?  /  Use the digit sum. Divisible by 9? | 63: ÷ 9? 57: ÷ 9?"""
    head, frame = [x.strip() for x in (text.split("|", 1) + [""])[:2]]
    m = re.match(r"^Check ([\d,]+) for (\d+(?:(?:,|,? and) (?:for )?\d+)*)\.( Explain\.)?$", head)
    if m:
        n = int(m.group(1).replace(",", ""))
        ds = re.findall(r"\d+", m.group(2))
        if frame != " ".join("÷ %s?" % d for d in ds) or not 10 <= n < 100000:
            return {}
        return {"form": "check", "ds": ",".join(ds), "c": len(str(n)) - 2, "exp": 1 if m.group(3) else 0}
    m = re.match(r"^(Use the digit sum\. )?Divisible by (\d+)\?$", head)
    rows = re.findall(r"([\d,]+): ÷ (\d+)\?", frame)
    if m and len(rows) >= 2 and all(d == m.group(2) for _, d in rows) and re.sub(r"[\d,]+: ÷ \d+\?", "", frame).strip() == "":
        ns = [int(x.replace(",", "")) for x, _ in rows]
        if not all(10 <= x < 100000 for x in ns):
            return {}
        return {"form": "list", "ds": m.group(2), "k": len(ns), "c": len(str(max(ns))) - 2, "dl": head}
    return {}


ROUND3["multdiv_divcheck"] = _divcheck


# ---- round 5 (Dec 18, evening): circle the number sentence or operation, remainder stories, groups of 10, × and ÷ fact
def _wocls(a, b):
    return 0 if max(a, b) <= 5 else 2 if min(a, b) >= 6 else 1


def _whichop(text):
    t = text.lstrip("| ").strip()
    m = re.match(r"Circle the number sentence for (\d+) groups of (\d+)\. ((?:\d+ [+×−] \d+ ?){2,3})$", t) or re.match(r"Circle (\d+) groups of (\d+)\. ((?:\d+ [+×−] \d+ ?){2,3})$", t)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        P = {"kind": "groups", "ops": "".join(re.findall(r"[+×−]", m.group(3))), "c": _wocls(a, b)}
        if t.startswith("Circle " + m.group(1)):
            P["lead"] = "Circle {a} groups of {b}."
        return P
    m = re.match(r"Share (\d+) into (\d+) equal groups\. Circle the number sentence\. ((?:\d+ [+×−÷] \d+ ?){2,3})$", t)
    if m:
        n, b = int(m.group(1)), int(m.group(2))
        return {"kind": "share", "ops": "".join(re.findall(r"[+×−÷]", m.group(3))), "c": _wocls(n // b, b)}
    m = re.match(r"Circle what (\d+) × (\d+) means\.", t)
    if m:
        return {"kind": "means", "c": _wocls(int(m.group(1)), int(m.group(2)))}
    m = re.match(r"(\d+) [a-z]+\. (\d+) [a-z]+ in each [a-z]+\. How many [a-z]+\? Circle × or ÷\.", t)
    if m:
        return {"kind": "op", "c": _wocls(int(m.group(1)), int(m.group(2)))}
    m = re.match(r"Which is greater\? Circle it\. \| a\) ([\d,]+) × ([\d,]+) b\) ([\d,]+) × ([\d,]+) c\) They are equal\.$", t)
    if m:
        big = max(int(x.replace(",", "")) for x in m.groups())
        return {"kind": "greater", "c": 0 if big <= 20 else 1 if big <= 99 else 2}
    m = re.match(r"(\d+) is (\d+) times as many as (\d+)\. Circle the equation\.", t)
    if m:
        return {"kind": "times", "c": _wocls(int(m.group(2)), int(m.group(3)))}
    return {}


RS_WORDS = [("triangle", "sticks"), ("pencil", "pencils"), ("bottle", "bottles"), ("egg", "eggs"), ("cupcake", "cupcakes"), ("cookie", "cookies"), ("visitor", "visitors"), ("table", "people")]


def _remstory(text):
    head, frame = [x.strip() for x in (text.split("|", 1) + [""])[:2]]
    ns = [int(x.replace(",", "")) for x in re.findall(r"\d[\d,]*", re.sub(r"\b1 (?=box|pack|table|ride)", "", head))]
    if len(ns) != 2:
        return {}
    n, k = max(ns), min(ns)
    c = (5 if n >= 1000 else 4) if k >= 12 else 3 if n >= 1000 else 2 if n >= 100 else 1 if n >= 51 else 0
    ctx = next((v for w, v in RS_WORDS if w in head.lower()), None)
    if "empty seats" in head:
        P = {"kind": "seats"}
    elif "Circle it" in head:
        P = {"kind": "upc"}
    elif re.search(r"needed|so all go once", head):
        P = {"kind": "up", "form": "eq" if " r" in frame else "unit"}
    elif "can be filled" in head:
        P = {"kind": "left", "form": "fill"}
    elif "Full" in frame:
        P = {"kind": "left", "form": "lab"}
    elif re.match(r"^full ", frame):
        P = {"kind": "left", "form": "words"}
    else:
        P = {"kind": "left", "form": "eq"}
    if ctx:
        P["ctx"] = ctx
    P["c"] = c
    return P


def _tenframes(text):
    work = text.split("|", 1)[-1]
    return {"form": "trays" if "trays" in work else "groups" if "groups of 10" in work else "frames"}


ROUND3["multdiv_whichop"] = _whichop
ROUND3["multdiv_remstory"] = _remstory
ROUND3["multdiv_tenframes"] = _tenframes


def _timesas(text):
    head, work = [x.strip() for x in (text.split("|", 1) + [""])[:2]]
    ns = [int(x) for x in re.findall(r"\d+", text)]
    P = {}
    if head.startswith("Fill in both numbers"):
        P["form"] = "fill"
    elif head.startswith("How many times as many"):
        P["form"] = "div"
    elif head.endswith("Write the equation."):
        P["form"] = "eq"
    elif head.startswith("Write a sentence and an equation"):
        P["form"] = "sent"
    elif re.search(r"times as many [a-z]+ as", head):
        P["form"] = "story"
    elif not head and re.match(r"(?:\[PIC\] )?\d+ is times as many as \d+\.$", work):
        P["form"] = "one"
    if ns:
        w = max(ns)
        P["c"] = 0 if w <= 25 else 1 if w <= 60 else 2
    return P


ROUND3["multdiv_timesas"] = _timesas


def _estimate(text):
    head, work = [x.strip() for x in (text.split("|", 1) + [""])[:2]]
    ns = [int(x.replace(",", "")) for x in re.findall(r"\d[\d,]*", text)]
    P = {}
    if "not more than" in text:
        P["kind"] = "notmore"
        k = ns[1] if len(ns) > 1 else 2
        P["c"] = 0 if k <= 5 else 1 if k <= 9 else 2
    elif "÷" in text:
        P["kind"] = "div"
        P["c"] = 0 if ns[0] < 1000 else 1
    elif "−" in text:
        P["kind"] = "sub"
        if "Circle" not in head:
            P["form"] = "work"
            if "Round to the nearest" in head:
                P["near"] = 1
        P["c"] = 0 if ns[0] < 1000 else 1
    else:
        P["kind"] = "mul"
        a, b = ns[0], ns[1]
        n = len(re.findall(r"\b[a-d]\)", work))
        if n == 4:
            P["n"] = 4
        m = re.match(r"(.*?)[\d,]+ × \d+(.*)$", head)
        if m:
            P["lead"] = m.group(1) + "{a} × {b}" + m.group(2)
        P["c"] = 0 if a < 1000 else 1 if b < 10 else 2
    return P


ROUND3["multdiv_estimate"] = _estimate


# ---- round 6 (Dec 18, night): two-step word problems (multdiv_multistep). The lesson's story sets form and ctx, its
# frame sets fr, and its numbers the size class c (the same classes as the solver in multdiv6_test.js).
MS_RX = [
    ("mulmul", "packbox", r"^A pack has (\d+) [a-z ]+\. A box holds (\d+) packs\. A shop orders (\d+) boxes\."),
    ("mulmul", "rows", r"^[A-Z][a-z]+ come in boxes of (\d+) rows of (\d+)\. Find the [a-z]+ in (\d+) boxes\."),
    ("mulmul", "shelves", r"^The [a-z]+ has (\d+) [a-z]+\. Each [a-z]+ has (\d+) [a-z]+\. Each [a-z]+ has (\d+) [a-z]+\."),
    ("mulmul", "tiles", r"^A [a-z]+ has (\d+) rows of (\d+) [a-z]+\. Each [a-z]+ costs QR (\d+)\."),
    ("muldiv", "share", r"^(\d+) packs of (\d+) [a-z]+ are shared between (\d+) people\."),
    ("muldiv", "machines", r"^(\d+) machines make [a-z]+\. Each machine makes ([\d,]+) [a-z]+\. The [a-z]+ are packed into (\d+) boxes equally\."),
    ("change", "buy", r"^1 [a-z]+ costs QR ([\d,]+)\. [A-Z][a-z]+ buys (\d+) [a-z]+\. [A-Z][a-z]+ pays with QR ([\d,]+)\."),
    ("change", "school", r"^A school buys (\d+) [a-z]+ at QR ([\d,]+) each\. It pays with QR ([\d,]+)\."),
    ("sum", "raise", r"^(\d+) [a-z]+ (?:raise|collect) QR (\d+) each\. (\d+) [a-z]+ (?:raise|collect) QR (\d+) each\."),
    ("sum", "buy2", r"^A class buys (\d+) [a-z]+ at QR (\d+) each\. Then it buys (\d+) [a-z]+ at QR (\d+) each\."),
    ("divmul", "balls", r"^A school pays QR ([\d,]+) for (\d+) [a-z]+\. It buys (\d+) more [a-z]+ at the same price\."),
    ("divmul", "laptops", r"^A school pays QR ([\d,]+) for (\d+) [a-z]+\. Each [a-z]+ costs the same\. Find the cost of 1 [a-z]+\. Then find the cost of (\d+) [a-z]+\."),
    ("empty", "car", r"^A parking lot has (\d+) rows of (\d+) spaces\. ([\d,]+) cars are parked\."),
    ("compare", "packets", r"^[A-Z][a-z]+ has (\d+) [a-z]+ of (\d+) [a-z]+\. [A-Z][a-z]+ has (\d+) [a-z]+ of (\d+) [a-z]+\. Who has more\?"),
    ("compare", "combos", r"^[A-Z][a-z]+: (\d+) [a-z]+, (\d+) [a-z]+\. [A-Z][a-z]+: (\d+) [a-z]+, (\d+) [a-z]+\. Who has more combinations\?"),
    ("enough", "pencils", r"^Pencils come in sets of (\d+)\. There are (\d+) children\. The teacher has (\d+) sets\."),
    ("enough", "juice", r"^A bottle holds (\d+) liters of juice\. [A-Z][A-Za-z ]+ needs (\d+) liters\. [A-Z][A-Za-z ]+ has (\d+) bottles\."),
    ("upcost", "cakes", r"^A box of (\d+) cakes costs QR (\d+)\. [A-Z][a-z]+ needs ([\d,]+) cakes\."),
    ("upcost", "balloons", r"^Balloons come in packs of (\d+)\. 1 pack costs QR (\d+)\. [A-Z][a-z]+ needs ([\d,]+) balloons\."),
]


def _multistep(text):
    head, work = [x.strip() for x in (text.split("|", 1) + [""])[:2]]
    for form, ctx, rx in MS_RX:
        m = re.match(rx, head)
        if not m:
            continue
        g = [int(x.replace(",", "")) for x in m.groups()]
        P = {"form": form, "ctx": ctx}
        if form == "mulmul":
            a, b, c = g
            P["fr"] = "n" if "= n, n =" in work else "three" if re.match(r"\d+ × \d+ × \d+ =", work) else "cost" if "QR" in work and re.match(r"\d+ × \d+ =", work) else "two" if re.match(r"\d+ × \d+ =", work) else ""
            P["c"] = 0 if max(a, b, c) <= 5 else 1 if max(a, b, c) <= 9 else 2 if max(a, b) <= 9 else 3 if a <= 30 else 4
        elif form == "muldiv":
            a, b, d = g
            P["fr"] = "n" if "= n, n =" in work else ""
            P["c"] = 4 if a >= 10 else 3 if b >= 100 else 2 if b >= 10 else 0 if max(a, b, d) <= 5 else 1
        elif form == "change":
            p = g[0] if ctx == "buy" else g[1]
            P["c"] = 0 if p <= 5 else 1 if p <= 12 else 2 if p <= 99 else 3 if p <= 999 else 4
        elif form == "sum":
            a, p, b, q = g
            P["c"] = 1 if p <= 9 else 2 if max(a, b) <= 9 else 3 if max(a, b) <= 20 else 4
        elif form == "divmul":
            T, n, k = g
            u = T // n
            P["c"] = 4 if n >= 10 else 3 if u >= 100 else 2 if u >= 13 else 1
        elif form == "empty":
            a, b, _ = g
            P["c"] = 4 if a >= 100 else 3 if b >= 10 else 2
        elif form == "compare":
            xs = g
            P["c"] = 0 if max(xs) <= 5 or all(x in (2, 3, 4, 5, 10) for x in xs) else 1 if max(xs) <= 9 else 3 if min(xs[0], xs[2]) >= 10 else 2
        elif form == "enough":
            k, need, n = g
            P["c"] = 2 if n >= 10 else 0 if k in (2, 5, 10) else 1
        elif form == "upcost":
            k, p, need = g
            P["c"] = (4 if need >= 1000 else 3) if k >= 10 else 1 if need <= 60 else 2
        return P
    return {}


ROUND3["multdiv_multistep"] = _multistep


def _tens(text):
    """round 6: "Multiply. Use 4 × 3 = 12. |" with the column 40 × 3 drawn: a 1-digit number of tens times a 1-digit number
    (tier 0: D 1, z 1). The words have no tens number and the answer (120, 300) is not the size."""
    return {"tier": 0} if re.match(r"^Multiply\.(?: Use \d × \d = \d+\.)? \|$", text) else {}


ROUND3["multdiv_tens"] = _tens


_EST_THEN = re.compile(r"^(?:Find ([\d,]+) × (\d+)\. Estimate first(?:: [\d,]+ × \d+ = [\d,]+)?\.|Estimate first: [\d,]+ × \d+\. Then work out ([\d,]+) × (\d+)\.) \|")


def _estimate6(text):
    """round 6: estimate first, then the exact product (kind then; form given, first or est), else the round 5 kinds"""
    m = _EST_THEN.match(text)
    if not m:
        return _estimate(text)
    a, b = [int(x.replace(",", "")) for x in (m.group(1, 2) if m.group(1) else m.group(3, 4))]
    form = "first" if text.startswith("Estimate first") else "given" if re.match(r"Find [\d,]+ × \d+\. Estimate first: ", text) else "est"
    return {"kind": "then", "form": form, "c": 0 if a < 100 else 1 if b < 10 else 2}


ROUND3["multdiv_estimate"] = _estimate6


def _repadd(text):
    """round 6: equal groups as repeated addition (multdiv_repadd): the form from the lesson's words, c from the number added"""
    m = re.search(r"((?:\d+ \+ )+\d+) =", text)
    if not m:
        return {}
    k = int(m.group(1).split(" + ")[0])
    form = ("asmul" if "Write as a multiplication" in text else "both" if "Write the addition and the multiplication" in text
            else "read" if "Read the rows" in text else "groups" if "Look at the groups" in text else "add" if re.search(r"Add the \d+s\.", text) else "total")
    return {"form": form, "c": 0 if k in (2, 5, 10) else 1 if k <= 4 else 2}


def _placediv(text):
    """round 6: divide one place at a time (multdiv_placediv): form place or digit (at hundreds or tens), c 3 or 4 digits"""
    m = re.match(r"(?:Find|Work out) ([\d,]+) ÷ \d", text)
    if not m:
        return {}
    P = {"c": 0 if len(m.group(1).replace(",", "")) == 3 else 1}
    if "one place at a time" in text:
        P["form"] = "place"
    else:
        P.update(form="digit", at="tens" if "tens place" in text else "hundreds")
    return P


ROUND3["multdiv_repadd"] = _repadd
ROUND3["multdiv_placediv"] = _placediv


# ---------------------------------------------------------------- round 7 (regen-80 round 5, Dec 18 late night)
def _num(x):
    return int(str(x).replace(",", ""))


def _band(x, cuts):
    i = 0
    while i < len(cuts) and x > cuts[i]:
        i += 1
    return i


_TENW = {"twenty": 2, "thirty": 3, "forty": 4, "fifty": 5, "sixty": 6, "seventy": 7, "eighty": 8, "ninety": 9}


def _count10(text):
    m = re.search(r"Circle (twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety) ?\.", text)
    if m:
        k = _TENW[m.group(1)]
        return {"form": "name", "c": 0 if k <= 3 else 1 if k <= 6 else 2}
    m = re.search(r"(\d+), (\d+), (\d+), \? Circle\.", text)
    if m:
        s = int(m.group(1))
        return {"form": "next", "c": 0 if s == 0 else 1 if s % 10 == 0 else 2}
    if text.startswith("Count in 10s. What comes next? Circle."):
        return {"form": "nextq", "c": 1}
    m = re.search(r"starts at (\d+) and counts in 10s\. Will [A-Z][a-z]+ say (\d+)\?", text)
    if m:
        s = int(m.group(1))
        return {"form": "say", "c": 0 if s < 5 else 1 if s < 10 else 2}
    m = re.search(r"There are (\d+) full ten frames, so there are \d+ counters", text)
    if m:
        n = int(m.group(1))
        return {"form": "frames", "c": 0 if n <= 2 else 1 if n <= 5 else 2}
    m = re.search(r"needs (\d+) [a-z]+\. Does [A-Z][a-z]+ have enough\?", text)
    if m:
        x = int(m.group(1))
        return {"form": "enough", "c": 0 if x <= 30 else 1 if x <= 70 else 2}
    return {}


def _tens_digit(a, b):
    return max(a // 10, b // 10)


def _eqchoice(text):
    m = re.search(r"Which is the same as (\d+) × (\d+)\? Circle\.", text)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        if "−" in text:
            return {"form": "adj", "c": _band(b, [9, 99])}
        return {"form": "dist", "c": 2 if a > 10 else 0 if b <= 5 else 1}
    m = re.search(r"Which fact is double (\d+) × (\d+)\?", text)
    if m:
        return {"form": "double", "c": _band(int(m.group(1)), [5, 9])}
    m = re.search(r"Which part of (\d+) × (\d+) is", text)
    if m:
        return {"form": "part", "c": _band(_tens_digit(int(m.group(1)), int(m.group(2))), [2, 5])}
    m = re.search(r"finds (\d+) × (\d+) with only", text)
    if m:
        return {"form": "miss", "c": _band(_tens_digit(int(m.group(1)), int(m.group(2))), [2, 5])}
    m = re.search(r"Which one is equal to \d+ × ([\d,]+)\?", text)
    if m:
        return {"form": "tens", "c": _band(_num(m.group(1)), [90, 900])}
    m = re.search(r"([\d,]+) ÷ ___ = ([\d,]+)\. Circle it\.", text)
    if m:
        return {"form": "div", "c": _band(_num(m.group(1)) // _num(m.group(2)), [20, 35])}
    m = re.search(r"Circle the factor pair of (\d+)\.", text)
    if m:
        return {"form": "fpair", "c": _band(int(m.group(1)), [20, 50])}
    m = re.search(r"Circle the way that is the same as ÷ (\d+)\.", text)
    if m:
        return {"form": "way", "c": _band(int(m.group(1)), [10, 18])}
    m = re.search(r"Is ([\d,]+) divisible by 9\? Circle the answer\.", text)
    if m:
        return {"form": "nine", "c": _band(_num(m.group(1)), [99, 999])}
    return {}


def _remq(text):
    if text.startswith("Write the greatest remainder"):
        ds = [int(x) for x in re.findall(r"÷ (\d+):", text)]
        return {"form": "greatest", "c": _band(max(ds), [5, 9]) if ds else 1}
    m = re.search(r"Which division has a remainder of \d+\? Circle\. \| a\) ([\d,]+) ÷", text)
    if m:
        return {"form": "which", "c": _band(_num(m.group(1)), [99, 999])}
    m = re.search(r"says: “?([\d,]+) ÷ (\d+) = [\d,]+ r \d+\.”? Explain why", text)
    if m:
        return {"form": "fix", "c": _band(_num(m.group(1)), [99, 999])}
    m = re.search(r"divides a number by (\d+)\. [A-Z][a-z]+ gets a remainder of \d+\.", text)
    if m:
        return {"form": "can", "c": _band(int(m.group(1)), [5, 9])}
    return {}


def _convert(text):
    m = re.search(r"Find the days in (\d+) weeks", text)
    if m:
        return {"u": "week", "c": _band(int(m.group(1)), [5, 10])}
    P = {"dir": "mul" if re.search(r"\bFind its [a-z]+ in\b", text) else "div", "fr": "eq" if re.search(r"\| [\d,]+ [×÷] [\d,]+ =", text) else "unit"}
    m = re.search(r"([\d,]+) (mm|cm|m|g|kg|mL|L) = ([\d,]+) (mm|cm|m|g|kg|mL|L)", text)
    k = max(_num(m.group(1)), _num(m.group(3))) if m else 100
    P["c"] = 0 if k == 10 else 1 if k == 100 else 2
    if re.search(r"\b(?:kg|g)\b", text):
        P["u"] = "mass"
    elif re.search(r"\b(?:mL|L)\b", text):
        P["u"] = "cap"
    return P


def _multiples(text):
    m = re.search(r"Write the next multiple of (\d+) after ([\d,]+)", text)
    if m:
        return {"form": "nb", "m": int(m.group(1)), "c": _band(_num(m.group(2)), [40, 100])}
    m = re.search(r"(?:Complete the|shaded) multiples of (\d+)\.", text)
    if not m:
        return {}
    k = int(m.group(1))
    P = {"form": "seq", "c": 0 if k in (2, 5, 10) else 1 if k <= 4 else 2 if k <= 9 else 3 if k <= 12 else 4 if k <= 19 else 5 if k <= 29 else 6}
    if "Write the next 3" in text:
        P["wd"] = "next3"
    return P


def _steps10(text):
    m = re.search(r"Show the 2 steps for ([\d,]+) (×|÷) ([\d,]+)\.", text)
    if not m:
        return {}
    a, op, b = _num(m.group(1)), m.group(2), _num(m.group(3))
    if op == "×":
        return {"op": "×", "c": _band(b, [90, 900])}
    return {"op": "÷", "c": _band(a // b, [9, 90])}


def _mental(text):
    m = re.search(r"Work out ([\d,]+) − ([\d,]+)\. \|", text)
    if m:
        return {"form": "near", "c": _band(_num(m.group(1)), [200, 2000])}
    m = re.search(r"Work out (\d+) − (\d+) in your head\.", text)
    if m:
        return {"form": "same", "c": _band(int(m.group(2)), [9, 99])}
    m = re.search(r"Break apart to add\. \| (\d+) \+ (\d+)", text)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        return {"form": "part", "c": 2 if max(a, b) >= 100 else 0 if a % 10 + b % 10 < 10 else 1}
    m = re.search(r"Round and adjust: QR (\d+) \+ QR (\d+)", text)
    if m:
        return {"form": "round", "c": _band(max(int(m.group(1)), int(m.group(2))), [49, 99])}
    m = re.search(r"Work out (\d+) \+ (\d+) in your head\.", text)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        return {"form": "plain", "c": 0 if b < 10 else 1 if max(a, b) < 100 else 2}
    return {}


def _usefactors(text):
    m = re.search(r"^A [a-z]+ has (\d+) [a-z]+\. How many [a-z]+ are in (\d+) [a-z]+\? Use a factor pair of \d+\.", text)
    if m:
        return {"form": "story", "c": _band(int(m.group(1)), [15, 40])}
    m = re.search(r"\| (\d+) × (\d+) = \d+ × \d+ × \d+ ", text)
    if m:
        return {"form": "split", "c": _band(int(m.group(1)), [15, 40])}
    m = re.search(r"\| (\d+) × (\d+) = \d+ × ", text)
    if m:
        return {"form": "whole", "c": _band(int(m.group(1)), [15, 40])}
    return {}


def _tenstory(text):
    nums = [_num(x) for x in re.findall(r"(?<![\d,])\d[\d,]*", text.split(" | ")[0].replace("1 bus", "bus"))]
    ctx = "pages" if "pages" in text else "run" if re.search(r"\bruns\b", text) else "ticket"
    if len(nums) < 2:
        return {"ctx": ctx}
    k, n = max(nums), min(nums)
    return {"ctx": ctx, "c": 2 if k >= 100 else 0 if k <= 50 and n <= 5 else 1}


def _adjprice(text):
    m = re.search(r"^(\d+) children go on a trip", text)
    if m:
        return {"form": "count", "c": _band(int(m.group(1)), [9, 39])}
    m = re.search(r"costs QR ([\d,]+)\. A school buys", text)
    return {"form": "price", "c": _band(_num(m.group(1)), [500, 3500])} if m else {}


_CL7 = [
    ("divby", r"(?:To find ([\d,]+) ÷ (\d+), I divide by \d+, then by \d+|works out ([\d,]+) ÷ (\d+) by dividing by \d+, then by \d+)"),
    ("pp", r"(\d\d) × (\d\d) = \d+ × \d+ \+ \d+ × \d+"),
    ("split3", r"(\d+) × (\d+) = (\d+) × (\d+) × (\d+)"),
    ("adj", r"(\d+) × 9 = [\d,]+ − \d+"),
    ("dist", r"(\d+) × (\d+) = \d+ × \d+ \+ \d+"),
    ("combo", r"(\d+) [a-z]+ and (\d+) [a-z]+ make \d+ choices"),
]


def _claim7(text):
    story = text.split(" | ", 1)[0]
    for kind, rx in _CL7:
        m = re.search(rx, story)
        if not m:
            continue
        g = [x for x in m.groups() if x]
        if kind == "divby":
            c = _band(_num(g[0]) // int(g[1]), [12, 99])
        elif kind == "pp":
            c = _band(_tens_digit(int(g[0]), int(g[1])), [2, 5])
        elif kind == "split3":
            a, b = int(g[0]), int(g[1])
            n = a if g[4] == g[1] else b
            c = _band(n, [9, 20])
        elif kind == "adj":
            c = _band(int(g[0]), [5, 12])
        elif kind == "dist":
            b = int(g[1])
            c = 2 if b >= 11 else 0 if b <= 3 else 1
        else:
            c = _band(max(int(g[0]), int(g[1])), [3, 6])
        sp = re.match(r"(Tiny|[A-Z][a-z]+) (?:says|works out)", story)
        P = {"kind": kind, "c": c, "who": "none" if not sp else "tiny" if sp.group(1) == "Tiny" else "name"}
        P["ask"] = "yesno" if re.search(r"Is \w+ (?:right|correct)\?", story) and "True False" not in text else "tf"
        if kind == "dist" and re.search(r"\+ \d+ = \d+", story):
            P["res"] = 1
        return P
    return _claim(text)


def _estimate7(text):
    m = re.match(r"Estimate ([\d,]+) × (\d+)\. Then multiply\. \|", text)
    if m:
        a, b = _num(m.group(1)), int(m.group(2))
        return {"kind": "then", "form": "thenmul", "c": 0 if a < 100 else 1 if b < 10 else 2}
    return _estimate6(text)


ROUND3.update({"multdiv_count10": _count10, "multdiv_eqchoice": _eqchoice, "multdiv_remq": _remq, "multdiv_convert": _convert, "multdiv_multiples": _multiples,
               "multdiv_steps10": _steps10, "multdiv_mental": _mental, "multdiv_usefactors": _usefactors, "multdiv_tenstory": _tenstory,
               "multdiv_adjprice": _adjprice, "multdiv_claim": _claim7, "multdiv_estimate": _estimate7})


def _derive(text):
    for form, rx in (("dbl", r"Use the 3s to find the 6s\. 6 is double 3\. \| (\d+) ×"), ("treble", r"Treble the 3s fact\. (\d+) × 3"), ("dd", r"Work out (\d+) × 8 another way"),
                     ("ddd", r"Work out (\d+) × 8\. Double, double, double"), ("split", r"method: (\d+) × 12 = "), ("tenplus", r"Explain how 10 × (\d+) helps you find 11 × \d+"),
                     ("hd", r"Halve one number\. Double the other\. Work out (\d+) × 5"), ("both5", r"work out (\d+) × 5\. Use both ways")):
        m = re.search(rx, text)
        if m:
            a = int(m.group(1))
            rg = DV7[form]
            c = next((i for i, (lo, hi) in enumerate(rg) if lo <= a <= hi), 1)
            return {"form": form, "c": c}
    return {}


DV7 = {"dbl": [(2, 5), (6, 10), (11, 12)], "treble": [(2, 5), (6, 10), (11, 12)], "dd": [(2, 5), (6, 10), (11, 12)], "ddd": [(2, 5), (6, 10), (11, 12)],
       "tenplus": [(2, 5), (6, 12), (13, 19)], "split": [(3, 9), (11, 19), (21, 25)], "hd": [(4, 10), (12, 20), (22, 48)], "both5": [(11, 13), (14, 19), (21, 29)]}


def _cmp10(text):
    m = re.search(r"\| ([\d.]+) (×|÷)", text)
    if not m:
        return {}
    return {"op": m.group(2), "c": len((m.group(1).split(".") + [""])[1])}


ROUND3.update({"multdiv_derive": _derive, "multdiv_cmp10": _cmp10})


# ---------------------------------------------------------------- audit (Dec 22): the lesson's own tier, from its own two numbers
# The size key is the band of the biggest number only. It cannot tell 1,236 × 4 from 1,236 × 36, 672 ÷ 4 from 672 ÷ 16, or
# 260 ÷ 20 from 13 × 20, so Same was often another kind of problem. For these types the tier is read here from the digits of
# the lesson's own two numbers and its own sign. It is given as the tier (not as a tier field), so the ladder keeps all its
# core levels. coverage_strands.params_for then uses no size key.
_OP = re.compile(r"(?<![\d,.])(\d[\d,]*) ([×÷]) (\d[\d,]*)(?!\d|[.,]\d)")
MD_KINDS = [("f25", "G2 G3"), ("fact", "G2 G3 G4"), ("div", "G2 G3 G4 G5"), ("x10", "G3 G4 G5"), ("d10", "G4 G5"), ("m2", "G3 G4 G5"), ("d0", "G4 G5")]


def _asked(text):
    """(a, sign, b) of the problem the lesson asks: the one in its instruction, else the last one of its work line"""
    head, _, work = text.partition(" | ")
    ops = _OP.findall(head)
    if ops and not re.match(r"\d+ × \d+ = ", head):
        a, o, b = ops[0]
    else:
        ops = _OP.findall(work) or ops
        if not ops:
            return None
        a, o, b = ops[-1]
    return _num(a), o, _num(b)


def _table(text):
    """a times-table fact: op, table (the number the lesson counts in) and the tier of the other factor"""
    ops = [(_num(a), o, _num(b)) for a, o, b in _OP.findall(text.partition(" | ")[2] or text)]
    if not ops:
        return {}
    op = ops[0][1]
    ops = [x for x in ops if x[1] == op]
    if op == "÷":
        t = max(b for a, o, b in ops)
        k = max((a // b for a, o, b in ops if b == t), default=0)
    else:
        # the table is the factor its facts share (2 × 6, 5 × 6, 10 × 6), else the second one (5 × 7: count in 7s)
        same = lambda i: len({x[i] for x in ops}) == 1
        i = 0 if len(ops) > 1 and same(0) and not same(2) else 2
        if not 2 <= ops[0][i] <= 12:
            i = 2 - i
        t = ops[0][i]
        k = max(x[2 - i] for x in ops if x[i] == t)
    P = {"op": op}
    if 2 <= t <= 12:
        P["table"] = t
    P["tier"] = (0 if op == "÷" and "[PIC]" in text else 1) if k <= 5 else 2 if k <= 10 else 3
    return P


def own_tier(t, text, grade):
    """{"tier": n} (and op, table) for the types the size key cannot place, else {}"""
    nd = lambda x: len(str(x))
    if t == "multdiv_fact":
        return _table(text)
    if t == "multdiv_double":
        ds = [_num(x) for x in re.findall(r"[Dd]ouble (\d+)", text)] or [_num(x) for x in re.findall(r"(\d+) \+ \1", text)]
        hs = [_num(x) // 2 for x in re.findall(r"(\d+) ÷ 2 =|Half of (\d+)|Halve (\d+)", text) for x in x if x]
        half = bool(hs) and not ds
        n = (hs[0] if half else ds[-1] if ds else 0)
        if not n:
            return {}
        P = {"tier": 0 if n <= 5 else 1 if n <= 10 else 2 if n <= 19 else 3}
        return dict(P, op="half") if half else P
    if t == "multdiv_compare":
        ops = _OP.findall(text)
        if ops and all(o == "÷" for a, o, b in ops):
            return {"tier": 2}
        if len(ops) == 2 and ops[0][0] == ops[1][2] and ops[0][2] == ops[1][0]:
            return {"tier": 0}
        return {}
    if t == "multdiv_orderops":
        e = text.partition(" | ")[2] or text
        n = len(re.findall(r" [+−×÷] ", e))
        if "{" in e:
            return {"tier": 4}
        if "[" in e:
            return {"tier": 3}
        if e.count("=") > 1:
            return {}
        return {"tier": 2 if "(" in e else 0 if n <= 2 else 1} if n else {}
    if t == "check_multdiv":
        m = _OP.search(text)
        if not m:
            return {}
        a, o, b = _num(m.group(1)), m.group(2), _num(m.group(3))
        big = a if o == "×" else a // b
        k = ("x10" if o == "×" else "d10") if b in (10, 100, 1000) and big > 12 else ("m2" if max(a, b) > 12 else "fact") if o == "×" else "div" if big <= 12 else "d0"
        L = [x for x, g in MD_KINDS if grade in g.split()]
        return {"tier": L.index(k)} if k in L else {}
    if t not in ("multdiv_tens", "multdiv_column", "multdiv_area", "multdiv_divide", "multdiv_remainder"):
        return {}
    q = _asked(text)
    if not q:
        return {}
    a, o, b = q
    if t == "multdiv_tens":
        if o == "×" and a % 10 == 0 and (b % 10 or len(str(a).rstrip("0")) == 1 and a > b):
            a, b = b, a  # 80 × 2, 30 × 9: the tens number is the first one
        z = min(3, nd(b) - len(str(b).rstrip("0")))
        x = a if o == "×" else a // b
        if not z:
            return {}
        return {"op": o, "tier": z - 1 if x <= 9 else 2 + min(z, 2)}
    if t == "multdiv_column" and o == "×":
        if b > a:
            a, b = b, a
        if b < 10:
            return {"tier": {2: 1 if any(int(c) * b >= 10 for c in str(a)) else 0, 3: 2}.get(nd(a), 3)}
        return {"tier": {2: 4, 3: 5}.get(nd(a), 6)}
    if t == "multdiv_area":
        if o == "÷":
            return {"op": "÷", "tier": (0 if a < 100 else 1) if b < 10 else 2 if a < 1000 else 3}
        a, b = max(a, b), min(a, b)
        return {"tier": 0 if a <= 19 and b <= 12 else 1} if b < 10 or a <= 12 else {}
    if t == "multdiv_divide" and o == "÷":
        if b >= 10:
            return {"tier": 5 if a < 1000 else 6}
        ex, r = False, 0
        for i, c in enumerate(str(a)):
            r = (r * 10 + int(c)) % b
            ex = ex or bool(r and i < nd(a) - 1)
        return {"tier": {2: 1 if ex else 0, 3: 2, 4: 3}.get(nd(a), 4)}
    if t == "multdiv_remainder" and o == "÷":
        if b >= 10:
            return {"tier": 4 if a < 1000 else 5}
        return {"tier": {2: 0 if a <= 30 and re.search(r"counters|Ring|\[PIC\]", text) else 1, 3: 2}.get(nd(a), 3)}
    return {}
