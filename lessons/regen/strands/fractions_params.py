"""The lesson's own form, as params for the Fractions, decimals and percentages types (lessons/regen/strands/fractions.js).

coverage_strands.params_for reads the shared wording (op, dir ...) and the size key; these are the round 3 params (18 Dec):
    form 'choices', nch   the lesson answers by lettered choices ("Circle the answer. | a) 3.8 b) 4.2 c) 3.2 d) 4.8"):
                          the same problem with 3 or 4 lettered choices (fractions.js toChoices); the size key is read from
                          the problem without its choices
    ask, yn, verb, nch,   fractions_equal_shape: the lesson's question (equal parts, is one half shaded, how much is shaded,
    tier                  equal groups), its answer words (equal / unequal, equal / not equal, Yes / No) and its tier (the
                          fraction asked, the number of dates); no numbers to size it by (key None)
    kind, tier            fractions_line_fill: decimals or fractions on the line, and its tier from the picture's labels (from
                          0, from a whole number, across a whole number; the denominator; how many are missing)
    kind, order           fractions_times_whole: a unit, non-unit or mixed number fraction, the whole number first (kx)
                          or the fraction first (xk), as the lesson writes it (also from the picture: "6 × 1 7 =")

    wording(type, text, answer, pic, P) -> dict of params (empty when the words say nothing)
"""
import re
from math import gcd

CHOICES = re.compile(r"\ba\) (.+?) b\) (.+?)(?: c\) (.+?))?(?: d\) (.+?))?\s*$")


# the types that answer with words or letters of their own (their build makes the choices): never the number choices form
NO_CHOICES = {"fractions_equal_shape", "fractions_circleall", "fractions_shapepick", "fractions_shade", "fractions_claim"}


ROUND9_PARAMS = {}  # round 9 (r5) params readers, read after ROUND5_PARAMS (filled at the end of this file)
ROUND10_PARAMS = {}  # round 10 (r6) params readers, read last (filled at the end of this file)
ROUND5_PARAMS = {}  # round 5 types' own params readers (filled at the end of this file)


def _pic_text(pic):
    svg = getattr(pic, "svg", "") or ""
    if not svg:
        return ""
    import coverage_strands as cs  # noqa: E402  (read only; imported here: coverage_strands imports this module)
    return cs.pic_text(svg)


def wording(t, text, answer="", pic=(), P=None):
    import coverage_strands as cs  # noqa: E402
    Q = {}
    m = CHOICES.search(text)
    if m and t not in NO_CHOICES:
        Q["form"] = "choices"
        n = sum(1 for g in m.groups() if g)
        if n == 3:
            Q["nch"] = 3
        Q["key"] = cs.size_key(text[:m.start()]) or (P or {}).get("key")
    if t == "fractions_make_whole" and text.startswith("Shade more parts to make 1 whole."):
        Q.update(tier=2, key=None)  # the bar with some parts shaded: n/d + []/d = 1
    if t == "fractions_line_fill":
        pt = _pic_text(pic)
        nums = pt.split()
        if "." in pt:
            vals = [float(x) for x in nums if re.match(r"^\d+(?:\.\d+)?$", x)]
            dp2 = any(len(x.split(".")[1]) == 2 for x in nums if "." in x)
            miss = max(0, 11 - len(vals))
            st = vals[0] if vals else 0
            Q["tier"] = 4 if dp2 else (0 if miss <= 2 else 1) if st == 0 else 2 if st == int(st) else 3
        else:
            Q["kind"] = "frac"
            m = re.search(r"\b(tenths|fifths|quarters|thirds|eighths|sixths)\b", text)
            d = {"tenths": 10, "fifths": 5, "quarters": 4, "thirds": 3, "eighths": 8, "sixths": 6}.get(m.group(1) if m else "", 5)
            shown = len(re.findall(r"(?<!\S)\d+ %d(?!\S)" % d, pt))
            miss = max(1, d - 1 - shown)
            Q["tier"] = 0 if d <= 5 else 1
            Q["d"] = d
        Q["key"] = None
    if t == "fractions_equal_shape":
        frame = text.split(" | ", 1)[1] if " | " in text else text
        Q["yn"] = "notequal" if re.search(r"\bnot equal\b", frame) else "unequal" if re.search(r"\bunequal\b", frame) else "yesno"
        if re.search(r"groups", text):
            Q["ask"] = "groups"
            m = re.search(r"share (\d+)", text)
            tot = int(m.group(1)) if m else 6
            Q["tier"] = 0 if tot <= 6 else 1 if tot <= 10 else 2
        elif re.search(r"How much is shaded", text):
            Q["ask"] = "howmuch"
            if not re.search(r"\b(?:D\.|d\)) ", text):
                Q["nch"] = 3
            Q["tier"] = 1 if re.search(r"half", answer or "") else 2
        elif re.search(r"\bIs (?:one half|1 2|1 quarter|1 4) shaded|Does this show", text):
            Q["ask"] = "is"
            if re.search(r"Does this show", text):
                Q["verb"] = "does"
            Q["tier"] = 4 if re.search(r"three quarters", text) else 2 if re.search(r"quarter|1 4", text) else 1
        else:
            Q["ask"] = "equal"
            Q["tier"] = {"K": 0, "G1": 1}.get((P or {}).get("grade"), 2)
        if Q["ask"] != "groups" and Q["yn"] != "yesno" and Q["ask"] != "equal":
            Q.pop("yn")
        Q["key"] = None
    if t == "fractions_claim":
        Q.update(claim_params(text))
    if t in ROUND5_PARAMS:
        Q.update(ROUND5_PARAMS[t](text, answer, pic, P or {}))
    if t in ROUND9_PARAMS:
        Q.update(ROUND9_PARAMS[t](text, answer, pic, P or {}))
    if t in ROUND10_PARAMS:
        Q.update(ROUND10_PARAMS[t](text, answer, pic, P or {}))
    if t == "fractions_addsub" and "op" not in (P or {}):
        # the sum is in the picture ("3 1 4 − 1 1 2 =" is 3 1/4 − 1 1/2): its sign, mixed numbers and denominators
        f = re.match(r"^(?:(\d+) )?(\d+) (\d+) ([+−]) (?:(\d+) )?(\d+) (\d+) =", _pic_text(pic))
        if f:
            a, b = int(f.group(3)), int(f.group(7))
            Q.update(op=f.group(4), mix=1 if (f.group(1) or f.group(5)) else 0,
                     rel="same" if a == b else "tenhund" if {a, b} == {10, 100} else "related" if max(a, b) % min(a, b) == 0 else "any")
    if t == "fractions_equiv":
        # a unit fraction (1/4 = ?/16) or not (3/4 = ?/16): the tier field unit, so Same keeps the lesson's kind
        f = re.search(r"(?<![\d/])(\d+)/(\d+) = (?:\?|\d+)/", text) or re.match(r"^(?:× × )?(\d+) (\d+) (?:= \d+|\d+ =)$", _pic_text(pic))
        if f:
            Q["unit"] = 1 if f.group(1) == "1" else 0
    if t == "fractions_times_whole":
        s = text + " " + _pic_text(pic)
        f = re.search(r"(\d+) × (\d+) (\d+)/(\d+)|(\d+) (\d+)/(\d+) × (\d+)|(\d+) × (\d+)/(\d+)|(\d+)/(\d+) × (\d+)", s)
        g = re.search(r"(?<![\d/] )(?<![\d/])(\d+) × (\d+) (\d+)(?= =)|(?<![\d/] )(\d+) (\d+) × (\d+)(?= =)|(\d+) (\d+) (\d+) × (\d+)(?= =)|"
                      r"(\d+) × (\d+) (\d+) (\d+)(?= =)", s)
        if f:
            if f.group(1):
                Q.update(order="kx", kind="mixed")
            elif f.group(5):
                Q.update(order="xk", kind="mixed")
            elif f.group(9):
                Q.update(order="kx", kind="unit" if f.group(10) == "1" else "non")
            else:
                Q.update(order="xk", kind="unit" if f.group(12) == "1" else "non")
        elif g:  # the picture's stacked numbers: "6 × 1 7 =" (6 × 1/7), "2 7 × 3 =" (2/7 × 3), "1 3 4 × 3 =" (1 3/4 × 3)
            if g.group(1):
                Q.update(order="kx", kind="unit" if g.group(2) == "1" else "non")
            elif g.group(4):
                Q.update(order="xk", kind="unit" if g.group(4) == "1" else "non")
            elif g.group(7):
                Q.update(order="xk", kind="mixed")
            else:
                Q.update(order="kx", kind="mixed")
    Q.update(decimal_level(t, text, Q))
    return Q


# ---------------------------------------------------------------- the 22 Dec audit: decimal levels the size key gets wrong
# "Write 3 tenths as a decimal." has only the number 3, so its size key fitted 16/25; "How many tenths make 1 whole?" fitted
# the hundredths; 0.3 × 4 fitted 0.2 × 0.2; 135.40 and 135.4 fitted 0.1 and 0.9. Read the level from the words instead.
_UNIT_DEN = {"tenth": 10, "hundredth": 100, "thousandth": 1000}


def decimal_level(t, text, Q):
    def dp(x):
        return len(x.split(".")[1]) if "." in x else 0
    if t == "fractions_dec_convert" and Q.get("form") != "choices" and "fraction" not in text:
        m = re.search(r"\b(\d+) (tenth|hundredth|thousandth)s?\b(?! and)", text)
        two = re.search(r"\b(\d) tenths? and (\d) hundredths?\b", text)
        if two or m:  # the words stay words: "Write 7 hundredths as a decimal."
            n, d = (int(two.group(1) + two.group(2)), 100) if two else (int(m.group(1)), _UNIT_DEN[m.group(2)])
            return dict(form="words", tier=0 if d == 10 else 3 if d == 1000 else 2 if n < 10 else 1, key=None)
        f = re.search(r"\| (\d) (2|4|5|8) =", text)
        if f:
            return dict(tier=5 if f.group(2) == "8" else 3, key=None)
    if t == "fractions_dec_muldiv":
        m = re.search(r"(?<![\d.])(\d+(?:\.\d+)?) × (\d+(?:\.\d+)?)(?![\d.])", text)
        if m and (dp(m.group(1)) or dp(m.group(2))):
            a, b = m.groups()
            if dp(a) and dp(b):
                return dict(tier=4 if float(a) < 1 and float(b) < 1 else 5, key=None)
            a, b = (a, b) if dp(a) else (b, a)
            if len(b) == 1:
                return dict(tier=3 if dp(a) == 2 else 2 if float(a) > 1 else 1 if int(a[-1]) * int(b) >= 10 else 0, key=None)
    if t == "fractions_dec_compare":
        nums = re.findall(r"(?<![\d.])\d+\.\d+(?![\d.])", text)
        if len(nums) in (2, 4):
            lv = []
            for x, y in zip(nums[::2], nums[1::2]):
                (wx, fx), (wy, fy) = x.split("."), y.split(".")
                diff = len(fx) != len(fy)
                pos = 0 if wx != wy else next((i + 1 for i, (p, q) in enumerate(zip(fx.ljust(3, "0"), fy.ljust(3, "0"))) if p != q), 9)
                lv.append(0 if pos == 0 else (3 if pos == 1 else 4) if diff else (1 if pos == 1 else 2))
            return dict(tier=max(lv), key=None)
    if t == "fractions_dec_units" and re.search(r"\bHow many tenths make 1 (?:one|whole)\b|\bHow many ones do 10 tenths make\b|\| 1 one = tenths|\| 10 tenths = one", text):
        return dict(tier=0, key=None)
    if t == "fractions_dec_round":
        m = re.search(r"\bHow many decimal places does (\d+\.\d+) have\?", text)
        if m:
            return dict(ask="dps", tier=1, key=None)
        m = re.match(r"^Round [\d,]+\.(\d+) to the nearest tenth\.", text)
        if m and len(m.group(1)) == 3:  # 3,086.157 to the nearest tenth: never the hundredths level
            return dict(tier=4, key=None)
    if t == "check_decimal":
        m = re.search(r"\d ([+−×÷]) \d", text)
        if m:
            k = {"op": m.group(1)}
            f = re.search(r"(\d+(?:\.\d+)?) [×÷] (10|100|1,000) = ", text)
            if f:
                k.update(tier=len(f.group(2).replace(",", "")) - 2, key=None)
            return k
    return {}


# ---------------------------------------------------------------- round 5 (18 Dec): fractions_claim (Tiny says ...)
# The claim sentences the type makes, each with its kind; the lesson's own sentence gives the kind and its tier (Same).
_F5 = r"(?:\d+ )?\d+/\d+"
_D5 = r"\d[\d,]*\.\d+|\d[\d,]*"
CLAIM_SENTS = [
    ("fracof", r"(?:Half|A quarter|\d+/\d+) of \d+ (?:is|=) \d+"),
    ("unit", r"\d+/\d+ is a unit fraction"),
    ("whole", r"(?:\d+/\d+|\d+ (?:halves|thirds|quarters|fifths|sixths)) is (?:less than|equal to|more than) 1 whole"),
    ("cmpfrac", r"\d+/\d+ (?:is (?:greater|less) than|[<>]) \d+/\d+"),
    ("cmpdec", r"\d+\.\d+ (?:is (?:greater|less) than|[<>]) \d+\.\d+"),
    ("next", r"After \d+\.\d+ comes \d+\.\d+|\d+\.\d+, \d+\.\d+, \d+\.\d+"),
    ("round", r"\d+\.\d+ rounds (?:down |up )?to \d+(?:\.\d+)?(?: to 1 decimal place| to the nearest tenth)?|\d+\.\d+ rounded to the nearest whole number is \d+"),
    ("fracdec", r"\d+/\d+ = 0\.\d+"),
    ("pvw", r"\d ones, \d tenths and \d thousandths? is \d+\.\d+|\d ones and \d (?:tenths|hundredths) is \d+\.\d+|\d+ thousandths (?:is|as) 0\.\d+"),
    ("equiv", r"\d+/\d+ (?:=|is equal to|is equivalent to) \d+/\d+"),
    ("mixsum", _F5 + r" [+−] " + _F5 + r" = (?:" + _F5 + r"|\d+)|\d+ \d+/\d+ × \d+ = \d+ \d+/\d+"),
    ("decsum", r"0\.\d \+ 0\.\d = [\d.]+|\d\.\d − \d\.\d\d = [\d.]+|\d+\.\d × \d = [\d,.]+|\d ÷ 0\.\d = [\d.]+"),
]
CLAIM_SENT_RX = "(?:" + "|".join("(?:" + rx + ")" for k, rx in CLAIM_SENTS) + ")"
CLAIM_LEAD = r"(?:(?:Tiny|[A-Z][a-z]+) (?:says|counts|writes)(?::|,)? “?|True or false\? )"
CLAIM_TAIL = r"(?:,? because [^|]*?|\. [A-Z0-9][^|]*?)?\.?”?\.?"
CLAIM_ASK = (r"(?: (?:Is \w+ (?:right|correct|finished)\?|Is the answer finished\?|Circle (?:True or False|Yes or No|yes or no|Agree or Disagree)\.|"
             r"Do you agree\?|True or false\?|Explain(?: why)?\.|Write the next number\.|Circle\.|Then find [^|.]*\.))+")
CLAIM_PATTERN = "^" + CLAIM_LEAD + "(" + CLAIM_SENT_RX + ")" + CLAIM_TAIL + CLAIM_ASK + r" \| (?:[\d./<>]+ [<>] [\d./<>]+ )?(?:True False|Yes No|Agree Disagree)\b(?!.*(?:True False|Yes No).*(?:True False|Yes No))"


def _q(s):
    from fractions import Fraction
    s = s.replace(",", "")
    m = re.match(r"^(\d+) (\d+)/(\d+)$", s)
    if m:
        return Fraction(int(m.group(1)) * int(m.group(3)) + int(m.group(2)), int(m.group(3)))
    return Fraction(s) if "/" in s else Fraction(s)


def claim_params(text):
    """kind, tier, ask, who, exp, sym, eq, form of a lesson's claim ("Tiny says 4 2/9 + 5/9 = 7/9. Is Tiny right?"); {} when
    the sentence is not one the type makes"""
    m = re.match(CLAIM_PATTERN, text)
    if not m:
        return {}
    s = m.group(1)
    s = re.sub(r"^(\d+) thousandths as ", r"\1 thousandths is ", s)
    kind = next(k for k, rx in CLAIM_SENTS if re.fullmatch(rx, s))
    Q = {"kind": kind}
    head = text.split(" | ")[0]
    Q["ask"] = "finished" if "finished" in head else "tf" if re.search(r"True or False|True or false", head) else "agree" if re.search(r"agree", head, re.I) else "yesno"
    if kind == "mixsum" and Q["ask"] == "finished":
        Q["kind"] = kind = "finished"
    if head.startswith("True or false?"):
        Q["who"] = "none"
    if "Explain" in head:
        Q["exp"] = 1
    if re.search(r" [<>] ", s):
        Q["sym"] = 1
    if kind == "next" and "," in s:
        Q["form"] = "count"
    t = 0
    if kind == "fracof":
        f = re.match(r"(Half|A quarter|(\d+)/(\d+)) of (\d+) (is|=)", s)
        if f.group(5) == "=":
            Q["eq"] = 1
        t = 0 if f.group(1) == "Half" else 1 if f.group(1) == "A quarter" else 2 if f.group(2) == "1" else 4 if int(f.group(4)) > 60 else 3
    elif kind == "unit":
        d = int(re.match(r"\d+/(\d+)", s).group(1))
        t = 0 if d <= 4 else 1 if d <= 10 else 2
    elif kind == "whole":
        f = re.match(r"(\d+)/(\d+)", s)
        t = 0 if not f else 2 if int(f.group(1)) > int(f.group(2)) else 1
    elif kind == "cmpfrac":
        a, b = re.findall(r"(\d+)/(\d+)", s)
        ds = {int(a[1]), int(b[1])}
        t = 0 if a[1] == b[1] else 1 if a[0] == b[0] == "1" else 2 if a[0] == b[0] else 4 if ds == {10, 100} else 5 if ds == {100, 1000} else 3
    elif kind == "cmpdec":
        dps = [len(x) for x in re.findall(r"\.(\d+)", s)]
        mx, mix = max(dps), len(set(dps)) > 1
        t = 0 if mx == 1 else 1 if mx == 2 else 3 if mix else 2
    elif kind == "next":
        x = re.findall(r"\d+\.\d+", s)[-2]
        dp = len(x.split(".")[1])
        t = (0 if dp == 1 else 2) + (1 if int(x.split(".")[0]) > 0 or x.endswith(".99") else 0)
    elif kind == "round":
        x, y = re.findall(r"\d+(?:\.\d+)?", s)[:2]
        frm = len(x.split(".")[1])
        to = 1 if re.search(r"decimal place|tenth", s) or "." in y else 0
        nd = int(x.replace(".", "")[-1]) if frm - to == 1 else int(x.split(".")[1][to])
        if to == 1:
            t = 5 if x.split(".")[1][0] == "9" and int(x[-1]) >= 5 else 4
        elif frm == 2:
            t = 3
        else:
            t = 1 if nd == 5 else 2 if float(x) >= 10 else 0
    elif kind == "fracdec":
        d = int(re.match(r"\d+/(\d+)", s).group(1))
        t = 0 if d == 10 else 1 if d == 100 else 2 if d <= 5 else 3
    elif kind == "pvw":
        t = 2 if "thousandth" in s and "ones" in s else 3 if "thousandths" in s else 0 if "tenths" in s else 1
    elif kind == "equiv":
        a, b = re.findall(r"(\d+)/(\d+)", s)
        t = 0 if a[0] == "1" else 2 if int(a[1]) > int(b[1]) else 1
    elif kind in ("mixsum", "finished"):
        f = re.match("(" + _F5 + ") ([+−×]) (" + _F5 + r"|\d+) =", s)
        A, op, B = f.group(1), f.group(2), f.group(3)
        da, db = int(A.split("/")[1]), int(B.split("/")[1]) if "/" in B else 0
        ma, mb = " " in A, " " in B
        if kind == "finished":
            t = 2 if op == "×" else 0 if da == db else 1 if (da % db == 0 or db % da == 0) else 3
        else:
            t = 0 if not ma and not mb and da == db else 1 if ma and not mb and op == "+" else 2 if ma and not mb else 3 if not ma and not mb else 4
    elif kind == "decsum":
        t = "+−×÷".index(re.search(r" ([+−×÷]) ", s).group(1))
    Q["tier"] = t
    Q["key"] = None
    return Q


# ---------------------------------------------------------------- round 5: the other types' rules and params
ROUND5_RULES = []
ROUND5_SKIP = []


# ---------------------------------------------------------------- round 5b: circle the shape (fractions_shapepick)
SHAPEPICK_ASK = {"with equal parts": "equal", "that shows one half": "half", "that show one half": "half", "with half shaded": "half",
                 "with 1 quarter shaded": "quarter", "with 1 equal part shaded": "unit", "that shows three quarters": "threeq",
                 "that show three quarters": "threeq"}
SHAPEPICK_PATTERN = (r"^(?:\| )?Circle (all )?the (shape|square)(s?) (with equal parts|with \d equal parts|that shows? one half|with half shaded"
                     r"|with 1 quarter shaded|with 1 equal part shaded|that shows? three quarters)\.(?: ?\|.*| \[PIC\].*)?$")


def shapepick_params(text, answer, pic, P):
    m = re.match(SHAPEPICK_PATTERN, text)
    if not m:
        return {}
    words, Q = m.group(4), {"key": None}
    n = re.match(r"with (\d) equal parts", words)
    Q["ask"] = "nparts" if n else SHAPEPICK_ASK[words]
    if n:
        Q["n"] = int(n.group(1))
    if m.group(2) == "square":
        Q["noun"] = "square"
    if m.group(1) or m.group(3):
        Q["all"] = 1
        if words not in ("with equal parts",) and not n:
            Q["words"] = words.replace("shows", "show")
        Q["tier"] = 1 if re.search(r"\bA B C D\b", text) else 0
    else:
        if words != "with equal parts" and not n:
            Q["words"] = words
        Q["tier"] = 0 if re.search(r"\[PIC\] A B$", text) or P.get("grade") == "K" else 1
    return Q


# ---------------------------------------------------------------- round 5c: shade it (fractions_shade)
SHADE_WORDS = {"one half": 0, "half": 0, "1 quarter": 1, "one quarter": 1, "three quarters": 2}
SHADE_PATTERN = (r"^(?:(Color|Shade) (one half|half|1 quarter|three quarters|\d+/\d+|\d+ tenths) of (?:the|each) (square|circle|rectangle|bar|shape|hundred square)\.(?: Write the fraction\.)?"
                 r"|Color 1 quarter\. Write the fraction\."
                 r"|Split the (square|circle|rectangle|bar) (?:in half|into (\d) equal parts)\. Shade 1 part\. Write the fraction\."
                 r"|Shade (\d+) tenths\. Write the decimal\."
                 r"|Shade the hundred square to show 0\.\d\d\."
                 r"|Shade the bottom bar to show the same amount\.)(?: ?\|.*)?$")


def shade_params(text, answer, pic, P):
    m = re.match(SHADE_PATTERN, text)
    if not m:
        return {}
    Q = {"key": None}
    if text.startswith("Split"):
        d = int(m.group(5) or 2)
        Q.update(form="split", tier={2: 0, 3: 1, 4: 2}.get(d, 3))
        if m.group(4) == "rectangle":
            Q["bar"] = "rectangle"
    elif text.startswith("Color 1 quarter. Write"):
        Q.update(form="write", tier=1)
    elif m.group(6):
        Q.update(form="dec", tier=0)
    elif text.startswith("Shade the hundred square"):
        Q.update(form="color", fw="dec", tier=1)
    elif text.startswith("Shade the bottom bar"):
        Q.update(form="same", tier=1)
    else:
        verb, what, noun = m.group(1), m.group(2), m.group(3)
        Q["form"] = "write" if "Write the fraction" in text else "color"
        if verb == "Shade":
            Q["verb"] = "Shade"
        if noun == "rectangle":
            Q["bar"] = "rectangle"
        if what in SHADE_WORDS:
            Q.update(fw="words", tier=SHADE_WORDS[what])
            Q["form"] = "write" if Q["form"] == "write" else "color"
        elif "tenths" in what:
            Q.update(fw="tenths", tier=0)
        else:
            d = int(what.split("/")[1])
            Q.update(fw="digits", tier=0 if d <= 5 else 1 if d <= 8 else 2 if d <= 12 else 3)
    return Q


ROUND5_PARAMS.update(fractions_shapepick=shapepick_params, fractions_shade=shade_params)
ROUND5_RULES += [
    {"type": "fractions_shapepick", "grades": "K G1 G2 G3", "note": "round 5: circle the shape (all the shapes) with equal parts, one half, 1 quarter",
     "pattern": SHAPEPICK_PATTERN},
    {"type": "fractions_shade", "grades": "G1 G2 G3 G4", "note": "round 5: color a fraction of a shape; split it; shade tenths or hundredths",
     "pattern": SHADE_PATTERN},
]


# ---------------------------------------------------------------- round 5d: circle all (fractions_circleall)
_N5 = r"\d+(?:\.\d+)?"
CIRCLEALL_PATTERN = (r"^(?:\| )?(?:"
                     r"Circle all the numbers between " + _N5 + r" and " + _N5 + r"\."
                     r"|Circle all the numbers (?:greater|less) than \d+\.\d+\."
                     r"|Circle all the numbers that round to " + _N5 + r"\."
                     r"|Circle all (?:the numbers equal to|that are equal to) \d+\.\d+\.(?= \|.*\d\.\d)"
                     r"|Circle all (?:the numbers with|that have) \d (?:tenths|hundredths|thousandths)\."
                     r"|Circle the fractions equivalent to \d+/\d+\."
                     r"|Circle (?:all )?the (?:unit|non-unit|improper) fractions\."
                     r"|Circle the (?:unit fraction|mixed number|improper fraction)\. \d+(?: \d+)?(?:/| )\d+ \d+(?: \d+)?(?:/| )\d+"
                     r"|Circle the fraction in its simplest form\."
                     r"|Circle all the (?:sums that equal|pairs that make|additions that make|calculations with the answer) " + _N5 + r"\."
                     r"|Circle all the sums that are more than 1\."
                     r"|Circle the 2 bonds that make 1 whole\."
                     r"|Circle all that are equal to (?:\d tenths|\d+/\d+)\."
                     r"|Circle all the ways to show \d tenths\."
                     r"|Circle all that equal \d+\.\d+\.(?= \|.*÷)"
                     r"|Circle all the ones that are 1 whole\."
                     r"|Circle the (?:greater|smaller) (?:number|fraction)\. " + _N5 + r"(?:/\d+)? " + _N5 + r"(?:/\d+)?$"
                     r"|Circle the one equal to \d+\.\d+\."
                     r"|Which (?:number|fraction) is (?:the )?(?:greater|smaller|greatest|smallest)\? Circle it\.(?= \| (?:a\) )?\d+\.\d+ )"
                     r"|Which number is (?:greater|less) than \d+\.\d+\? Circle it\."
                     r"|Which number has \d (?:in the )?(?:tenths|hundredths|thousandths)\? Circle (?:it|the answer)\."
                     r"|Which are equal to \d\.\d+\? Circle all that apply\."
                     r"|Which numbers round to \d+(?:\.\d)?\?(?: Round to the nearest whole number\.)? Circle all that apply\."
                     r")(?: ?\|.*| .*)?$")


def _which_to_circle(t):
    """a lesson's "Which ...? Circle it." as the "Circle ..." sentence it asks"""
    for rx, rep in ((r"^Which (number|fraction) is (?:the )?(greater|smaller|greatest|smallest)\? Circle it\.", r"Circle the \2 \1."),
                    (r"^Which number is (greater|less) than (\S+)\? Circle it\.", r"Circle the number \1 than \2."),
                    (r"^Which number has (\d) (?:in the )?(tenths|hundredths|thousandths)\? Circle (?:it|the answer)\.", r"Circle the number with \1 \2."),
                    (r"^Which are equal to (\S+)\? Circle all that apply\.", r"Circle all that are equal to \1."),
                    (r"^Which numbers round to (\S+)\?(?: Round to the nearest whole number\.)? Circle all that apply\.", r"Circle all the numbers that round to \1.")):
        u = re.sub(rx, rep, t)
        if u != t:
            return u
    return None


def _dps(s):
    return max([len(m) for m in re.findall(r"\d\.(\d+)", s)] or [0])


def circleall_params(text, answer, pic, P):
    t = re.sub(r"^\| ", "", text)
    if not re.match(CIRCLEALL_PATTERN, text):
        return {}
    head, _, tail = t.partition("|")
    if not tail:  # a prerequisite row: the items follow the sentence
        m = re.match(r"^(.*?\.)\s*(.*)$", t)
        head, tail = m.group(1), m.group(2)
    head, mx, Q = head.strip(), _dps(tail), {"key": None}
    w = _which_to_circle(head)
    if w:
        Q = {"key": None, "ask": "which"}
        m = re.match(r"Circle the (greater|smaller|greatest|smallest) (number|fraction)\.", w)
        if m:
            n = len(re.findall(r"\d+\.\d+", tail))
            return dict(Q, kind="max" if m.group(1).startswith("great") else "min", one=1,
                        tier=2 if n > 2 else 1 if len({len(x) for x in re.findall(r"\.(\d+)", tail)}) > 1 else 0)
        m = re.match(r"Circle the number (greater|less) than (\S+)\.", w)
        if m:
            Q.update(kind="greater", one=1, tier=2 if _dps(m.group(2)) >= 2 else 1 if mx >= 2 else 0)
            if m.group(1) == "less":
                Q["rel"] = "less"
            return Q
        m = re.match(r"Circle the number with \d (tenths|hundredths|thousandths)\.", w)
        if m:
            return dict(Q, kind="digit", one=1, tier=["tenths", "hundredths", "thousandths"].index(m.group(1)))
        m = re.match(r"Circle all that are equal to (\S+)\.", w)
        if m:
            return dict(Q, kind="same", tform="dec", tier=1 if _dps(m.group(1)) >= 2 else 0)
        m = re.match(r"Circle all the numbers that round to (\S+)\.", w)
        if m:
            return dict(Q, kind="roundto", tier=2 if "." in m.group(1) else 1 if mx >= 2 else 0)
    m = re.match(r"Circle all the numbers between (\S+) and (\S+)\.", head)
    if m:
        return dict(Q, kind="between", tier=2 if m.group(1).endswith(".5") else 1 if mx >= 2 else 0)
    m = re.match(r"Circle all the numbers (greater|less) than (\S+)\.", head)
    if m:
        Q.update(kind="greater", tier=2 if _dps(m.group(2)) >= 2 else 1 if mx >= 2 else 0)
        if m.group(1) == "less":
            Q["rel"] = "less"
        return Q
    m = re.match(r"Circle all the numbers that round to (\S+)\.", head)
    if m:
        return dict(Q, kind="roundto", tier=2 if "." in m.group(1) else 1 if mx >= 2 else 0)
    m = re.match(r"Circle all (the numbers equal to|that are equal to) (\d+\.\d+)\.", head)
    if m:
        words = 1 if re.search(r"tenths|hundredths", tail) else 0
        return dict(Q, kind="eqdec", tier=2 if _dps(m.group(2)) >= 2 else words)
    m = re.match(r"Circle all (the numbers with|that have) \d (tenths|hundredths|thousandths)\.", head)
    if m:
        Q.update(kind="digit", tier=["tenths", "hundredths", "thousandths"].index(m.group(2)))
        if m.group(1) == "that have":
            Q["lead"] = "Circle all that have {x}."
        return Q
    m = re.match(r"Circle the fractions equivalent to (\d+)/(\d+)\.", head)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        return dict(Q, kind="equiv", tier=0 if a == 1 else 2 if gcd(a, b) > 1 else 1)
    m = re.match(r"Circle (all )?the (unit|non-unit|improper) fractions\.", head)
    if m:
        return dict(Q, kind="ftype", what=m.group(2).replace("-", ""), tier=0 if P.get("grade") in ("G1", "G2") else 1)
    m = re.match(r"Circle the (unit fraction|mixed number|improper fraction)\.", head)
    if m:
        ds = [int(x) for x in re.findall(r"(?:/| )(\d+)(?= |$)", tail)] or [4]
        return dict(Q, kind="ftype", what=m.group(1).split()[0], one=1, tier=0 if max(ds) <= 4 else 1)
    if head.startswith("Circle the fraction in its simplest form"):
        ds = [int(x) for x in re.findall(r"/(\d+)", tail)] or [12]
        return dict(Q, kind="ftype", what="simplest", one=1, tier=0 if max(ds) <= 6 else 1 if max(ds) <= 10 else 2)
    m = re.match(r"Circle all the (sums that equal|pairs that make|additions that make|calculations with the answer) (\S+)\.", head)
    if m:
        x = float(m.group(2))
        Q.update(kind="sum", tier=2 if x >= 2 else 1 if mx >= 2 else 0)
        if m.group(1) == "pairs that make":
            Q["bond"] = 1
        if m.group(1) == "additions that make":
            Q["lead"] = "Circle all the additions that make {x}."
        if m.group(1) == "calculations with the answer":
            Q["op"] = "−" if "−" in tail else "+"
        return Q
    if head.startswith("Circle all the sums that are more than 1"):
        return dict(Q, kind="sum", rel="gt", tier=1 if mx >= 2 else 0)
    if head.startswith("Circle the 2 bonds that make 1 whole"):
        return dict(Q, kind="sum", bond=1, lead="Circle the 2 bonds that make {x}.", tier=1 if mx >= 2 else 0)
    m = re.match(r"Circle all (?:that are equal to|the ways to show) (.+)\.", head)
    if m:
        x = m.group(1)
        Q.update(kind="same", tform="words" if "tenths" in x else "frac", tier=0 if re.search(r"tenths|/10$", x) else 1 if re.search(r"/100$", x) else 2)
        if head.startswith("Circle all the ways"):
            Q["lead"] = "Circle all the ways to show {x}."
        return Q
    m = re.match(r"Circle all that equal (\d+\.\d+)\.", head)
    if m:
        return dict(Q, kind="divten", tier=2 if _dps(m.group(1)) >= 2 else 1 if float(m.group(1)) >= 1 else 0)
    if head.startswith("Circle all the ones that are 1 whole"):
        return dict(Q, kind="whole", tier=2 if re.search(r"fifth|sixth|eighth", tail) else 1 if "third" in tail else 0)
    m = re.match(r"Circle the (greater|smaller) (number|fraction)\.", head)
    if m:
        Q.update(kind="max" if m.group(1) == "greater" else "min", one=1)
        if m.group(2) == "fraction":
            ds = re.findall(r"/(\d+)", tail)
            Q.update(vals="frac", tier=1 if len(set(ds)) > 1 else 0)
        else:
            Q["tier"] = 1 if len({len(x) for x in re.findall(r"\.(\d+)", tail)}) > 1 else 0
        return Q
    if head.startswith("Circle the one equal to"):
        return dict(Q, kind="eqdec", one=1, lead="Circle the one equal to {x}.", tier=0)
    return {}


ROUND5_PARAMS["fractions_circleall"] = circleall_params
ROUND5_RULES.append({"type": "fractions_circleall", "grades": "G1 G2 G3 G4 G5", "note": "round 5: circle all (or the one): numbers between, greater, round to, equal, equivalent, sums",
                     "pattern": CIRCLEALL_PATTERN})


# ---------------------------------------------------------------- round 5e: scaling (fractions_scale), 5f: rows and columns (fractions_grid)
SCALE_PATTERN = (r"^(?:\| )?(?:Circle\. Is (\S+) × \d+ greater or less than \d+\?|Circle\. Is (\d+/\d+) greater or less than 1\?"
                 r"|Compare\.(?: Do not multiply\.)? Circle >, (\S+) × \d+ ○ \d+ < > =|Circle the product that is greater than \d+\.)(?: ?\|.*| .*)?$")


def _sc_tier(f):
    if "/" not in f:
        return 0
    n, d = (int(x) for x in f.split("/"))
    return 1 if n == 1 else 2 if n < d else 3


def scale_params(text, answer, pic, P):
    m = re.match(SCALE_PATTERN, text)
    if not m:
        return {}
    if m.group(1):
        return {"key": None, "form": "gl", "tier": _sc_tier(m.group(1))}
    if m.group(2):
        return {"key": None, "form": "one", "tier": _sc_tier(m.group(2)) - 1}
    if m.group(3):
        return {"key": None, "form": "cmp", "tier": _sc_tier(m.group(3))}
    return {"key": None, "form": "prod", "tier": 1 if re.search(r"\d/\d+ ×", text) else 0}


GRID_PATTERN = (r"^(?:\| )?(?:Count the rows\. Count the squares in one row\. Count all the squares\."
                r"|1\. Draw lines to make (\d) rows and (\d) columns\. 2\. Count the squares\."
                r"|1\. Draw the lines (?:across|down) to make \d (?:rows|columns)\. 2\. Count the squares\."
                r"|Are these same-size squares\? Circle\.|Count the squares\. \[PIC\])(?: ?\|.*)?$")


def grid_params(text, answer, pic, P):
    m = re.match(GRID_PATTERN, text)
    if not m:
        return {}
    t, Q = re.sub(r"^\| ", "", text), {"key": None, "tier": 1}
    if m.group(1):
        n = int(m.group(1)) * int(m.group(2))
        return dict(Q, form="draw", tier=0 if n <= 6 else 1 if n <= 12 else 2)
    d = re.match(r"1\. Draw the lines (across|down)", t)
    if d:
        return dict(Q, form="draw", part=d.group(1))
    if t.startswith("Are these"):
        return dict(Q, form="same")
    if t.startswith("Count the squares"):
        return dict(Q, form="all")
    return dict(Q, form="count")


ROUND5_PARAMS.update(fractions_scale=scale_params, fractions_grid=grid_params)
ROUND5_RULES += [
    {"type": "fractions_scale", "grades": "G5", "note": "round 5: multiplication as scaling: greater or less, compare without multiplying", "pattern": SCALE_PATTERN},
    {"type": "fractions_grid", "grades": "G2", "note": "round 5: rows and columns of same-size squares: count, draw, same size", "pattern": GRID_PATTERN},
]


# ---------------------------------------------------------------- round 6 (r3, 18 Dec): fraction and decimal word problems
# fractions_story (fractions.js ROUND 6): the lesson's story gives the kind (params.kind) and its tier (Same), from its own
# numbers, as the solver (strands/fractions6_test.js) ranks a story. One step only: two-step stories, two questions, three
# amounts and "explain" stories are left out. Picture stories (G5 Multi-step problems: the story is in the picture) read the
# picture's stacked numbers ("1 1 2" is 1 1/2). The area of a labeled rectangle is params.form 'pic'.
ROUND6_RULES = []
_FX = r"(\d+ \d+/\d+|\d+/\d+)"
_DX = r"(\d[\d,]*\.\d+)"
_NAME = r"[A-Z][a-z]+"


def _q(s):
    from fractions import Fraction
    m = re.match(r"^(\d+) (\d+)/(\d+)$", s)
    if m:
        return Fraction(int(m.group(1)) * int(m.group(3)) + int(m.group(2)), int(m.group(3)))
    return Fraction(s.replace(",", ""))


def _parts(s):
    m = re.match(r"^(?:(\d+) )?(\d+)/(\d+)$", s)
    return int(m.group(1) or 0), int(m.group(2)), int(m.group(3))


def _stacked(pt):
    """the picture's stacked numbers as fractions: '1 1 2 km' -> '1 1/2 km', '3 4 km' -> '3/4 km'"""
    pt = re.sub(r"(?<![\d/])(\d+) (\d+) (\d+)(?![\d/])", r"\1 \2/\3", pt)
    return re.sub(r"(?<![\d/])(\d+) (\d+)(?![\d/])", r"\1/\2", pt)


_ADDRANK = {"same0": 0, "same1": 1, "same2": 2, "related0": 3, "related1": 4, "any0": 5, "related2": 6, "any2": 7}


def _rel(a, b):
    return "same" if a == b else "related" if max(a, b) % min(a, b) == 0 else "any"


def _two(fr):
    (w1, n1, d1), (w2, n2, d2) = _parts(fr[0]), _parts(fr[1])
    mix = (1 if w1 else 0) + (1 if w2 else 0)
    return _ADDRANK.get(_rel(d1, d2) + str(mix), 5 if _rel(d1, d2) == "any" else 4)


def _area_rank(x, y):
    (w1, n1, d1), (w2, n2, d2) = _parts(x), _parts(y)
    mx = (1 if w1 else 0) + (1 if w2 else 0)
    if mx:
        return 2 + mx
    u = (1 if n1 == 1 else 0) + (1 if n2 == 1 else 0)
    return 0 if u == 2 else 1 if u == 1 else 2


def _dp(s):
    return len(s.split(".")[1]) if "." in s else 0


# (kind, grades, pattern on the words) ; the tier comes from story_params below
STORY_PATTERNS = [
    ("add", "G4 G5", r"^%s eats %s of a bar\. %s eats %s of a bar\. Find how much they eat in all\." % (_NAME, _FX, _NAME, _FX)),
    ("add", "G4 G5", r"^A pitcher has %s (?:liter|l|L)\. %s adds %s (?:liter|l|L)\. Find the total\." % (_FX, _NAME, _FX)),
    ("add", "G4 G5", r"^%s (?:walks|runs) %s km(?: to school)?\. Then (?:%s|he|she) (?:walks|runs) %s km(?: more| to the park)?\. Find (?:how far %s (?:walks|runs)|the total distance)\." % (_NAME, _FX, _NAME, _FX, _NAME)),
    ("add", "G4 G5", r"^A red ribbon is %s m\. A blue ribbon is %s m\. Find the total length\." % (_FX, _FX)),
    ("add", "G4 G5", r"^%s reads %s of a book on Monday\. %s reads %s on Tuesday\. Find how much %s reads in all\." % (_NAME, _FX, _NAME, _FX, _NAME)),
    ("add", "G4 G5", r"^%s drinks %s l of milk and %s l of water\. Find how much she drinks in all\." % (_NAME, _FX, _FX)),
    ("sub", "G4 G5", r"^%s has %s liters of juice\. %s pours out %s liters\. Find how much juice is left\." % (_NAME, _FX, _NAME, _FX)),
    ("sub", "G4 G5", r"^A (?:bag|pitcher) has %s (?:kg|l|liter) of (?:rice|juice|dog food)\. (?:%s|The dog) (?:uses|pours out|eats|drinks) %s (?:kg|l|liter)\. Find how much is left\." % (_FX, _NAME, _FX)),
    ("sub", "G4 G5", r"^%s has %s bags of sugar\. %s uses %s of a bag\. Find how much is left\." % (_NAME, _FX, _NAME, _FX)),
    ("diff", "G4 G5", r"^%s walks %s km to school\. %s walks %s km\. How much further does %s walk\?" % (_NAME, _FX, _NAME, _FX, _NAME)),
    ("diff", "G4 G5", r"^A plant is %s in tall\. Another plant is %s in tall\. Find how much taller the first plant is\." % (_FX, _FX)),
    ("diff", "G4 G5", r"^%s has %s kg of potatoes and %s kg of carrots\. Find how much heavier the potatoes are\." % (_NAME, _FX, _FX)),
    ("of", "G4 G5", r"^A class has (\d+) students\. (\d+/\d+) of them walk to school\. How many (?:students )?walk\?"),
    ("of", "G4 G5", r"^A water bottle holds ([\d,]+) ml\. %s drinks (\d+/\d+) of it\. How much does she drink\?" % _NAME),
    ("ofleft", "G4 G5", r"^%s has QR ([\d,]+)\. (?:%s|He|She) spends (\d+/\d+) of it(?: on books)?\. How much money does %s have left\?" % (_NAME, _NAME, r"(?:%s|he|she)" % _NAME)),
    ("ofleft", "G4 G5", r"^([\d,]+) people go on a school trip\. (\d+/\d+) of the people are students\. The rest are adults\. How many adults go on the trip\?"),
    ("whole", "G1 G4 G5", r"^%s has a ribbon\. (\d+/\d+) of the ribbon is (\d+) cm\. Find the length of the ribbon\." % _NAME),
    ("whole", "G1 G4 G5", r"^%s runs (\d+) m\. That is (\d+/\d+) of the race\. Find the length of the race\." % _NAME),
    ("whole", "G1 G4 G5", r"^%s has run (\d+/\d+) of a race\. She has run ([\d,]+) m\. How long is the race\?" % _NAME),
    ("whole", "G1 G4 G5", r"^(1/\d+) of the people in a town voted\. ([\d,]+) people voted\. Find how many people are in the town\."),
    ("times", "G4 G5", r"^%s drinks (\d+/\d+) of a pitcher each day\. He drinks for (\d+) days\. How much does he drink\?" % _NAME),
    ("times", "G4 G5", r"^%s uses (\d+/\d+) of a cup of rice for 1 pot\. She makes (\d+) pots\. How many cups of rice does she use\? Write a mixed number\." % _NAME),
    ("times", "G4 G5", r"^%s has (\d+) bottles of juice\. Each bottle has (1/\d+) liter\. How many liters altogether\? Write a mixed number\." % _NAME),
    ("times", "G4 G5", r"^A ribbon is (\d+ \d+/\d+) m long\. %s needs (\d+) ribbons\. Find how many meters of ribbon %s needs\." % (_NAME, _NAME)),
    ("divunit", "G5", r"^(?:There are|%s has) (\d+) (?:cups of rice|m|liters of juice|m of rope)(?: long)?\. Each (?:person eats|piece is|cup holds|bowl gets) (1/\d+) (?:cup|m|liter)(?: long)?\. Find the number of (?:people|pieces|cups|bowls)\." % _NAME),
    ("divunit", "G5", r"^A ribbon is (\d+) m long\. Each piece is (1/\d+) m long\. Find the number of pieces\."),
    ("fdiv", "G5", r"^%s has (\d+/\d+) of a (?:pizza|cake)\. (?:He|She) (?:cuts it into|shares it equally with) (\d+) (?:equal pieces|children)\. (?:What fraction|Find the fraction)" % _NAME),
    ("fdiv", "G5", r"^(\d+/\d+) of a pizza is shared equally by (\d+) children\. Find the fraction of the pizza each child gets\."),
    ("area", "G5", r"^A (?:tile|mat|card|rectangle) is %s m long and %s m wide\. Find (?:its area|the area)\." % (_FX, _FX)),
    ("recipe", "G5", r"^(?:Rice: (\d+ \d+/\d+) cups\. %s makes (1/2) of the recipe\. How much rice does he need\?|A recipe needs (\d+ \d+/\d+) cups of flour\. %s makes (1/2) of the recipe\. How much flour does she need\?)" % (_NAME, _NAME)),
    ("who", "G4 G5", r"^%s takes (\d+/\d+) of the marbles\. %s takes (\d+/\d+) of the marbles\. Who has more marbles\?" % (_NAME, _NAME)),
    ("who", "G4 G5", r"^%s has (\d+ \d+/\d+) bottles of juice\. %s has (\d+ \d+/\d+) bottles\. Who has more juice\?" % (_NAME, _NAME)),
    ("who", "G4 G5", r"^%s (?:eats|runs|drinks) (\d+/\d+) of (?:a cake|a km|a bottle of water)\. %s (?:eats|runs|drinks) (\d+/\d+) of (?:the same size cake|a km|the same size bottle)\. Who (?:eats more|runs farther|drinks more)\?" % (_NAME, _NAME)),
    ("dadd", "G3 G4 G5", r"^%s runs (0\.\d) km\. Then she runs (0\.\d) km more\. How far does she run\?" % _NAME),
    ("dadd", "G3 G4 G5", r"^A book costs QR (\d+\.\d\d)\. A game costs QR (\d+\.\d\d)\. Find the total cost\."),
    ("dadd", "G3 G4 G5", r"^A bus drives (\d+\.\d+) km\. Then it drives (\d+\.\d+) km\. Find the total distance\."),
    ("dsub", "G3 G4 G5", r"^%s has QR (1|\d+\.\d\d)\. (?:%s|She|He) (?:spends|buys a pen for) QR (\d+\.\d\d)\. How much (?:money )?is left\?" % (_NAME, _NAME)),
    ("dsub", "G3 G4 G5", r"^A ribbon is (1) m long\. One piece is (0\.\d+) m\. How long is the rest\?"),
    ("dsub", "G3 G4 G5", r"^A (?:plank|bottle) (?:is|holds) (\d+\.\d) (?:m long|L of water)\. (?:A worker|%s) (?:cuts off|drinks) (\d+\.\d+) (?:m|L)\. How (?:long is the plank now|much water is left)\?" % _NAME),
    ("dmul", "G5", r"^%s runs (\d+\.\d+) km every day for (\d) days\. How far does %s run in all\?" % (_NAME, _NAME)),
    ("dmul", "G5", r"^A (?:banana|cake) has a mass of (\d+\.\d+) kg\. What is the mass of (\d) (?:bananas|cakes)\?"),
    ("dmul", "G5", r"^A bottle of milk costs QR (\d+\.\d\d)\. How much do (\d) bottles cost\?"),
    ("ddiv", "G5", r"^%s helped wash the car (\d) times\. %s earned QR (\d+\.\d\d) and got the same amount each time\." % (_NAME, _NAME)),
    ("ddiv", "G5", r"^%s saved the same amount each week for (\d) weeks\. %s saved QR (\d+\.\d\d) in all\." % (_NAME, _NAME)),
    ("ddiv", "G5", r"^(\d) rods have a total length of (\d+\.\d+) m\. How long is one rod\?"),
    ("ddiv", "G5", r"^A plank is (\d+\.\d+) m long\. It is cut into (\d) equal pieces\. How long is each piece\?"),
    ("dround", "G3 G4", r"^A (?:pen|book|scarf) costs QR (\d+\.\d\d)\. Round it to the nearest riyal\."),
    ("dround", "G3 G4", r"^%s's bag of rice weighs (\d+\.\d\d) kg\. Round it to 1 decimal place\." % _NAME),
]
# picture stories (G5 Multi-step problems): (kind, words, picture)
STORY_PICS = [
    ("add", r"^How (?:much does %s drink|far does %s walk) in all\? \|" % (_NAME, _NAME), r"^%s (?:drinks|walks) \d+ \d+(?: \d+)? (?:cup|km)[^.]*\. (?:Then )?%s (?:drinks|walks) \d+ \d+(?: \d+)? (?:cup|km)[^.]*\.$" % (_NAME, _NAME)),
    ("diff", r"^How much taller is the (?:first plant|sunflower)\? \|", r"^(?:Plant A|A sunflower) is \d+ \d+ \d+ (?:inches|feet) tall\. (?:Plant B|A rose) is \d+ \d+ \d+ (?:inches|feet) tall\.$"),
    ("diff", r"^How much more water than milk does %s drink\? \|" % _NAME, r"^Milk: \d+ \d+ cup\. Water: \d+ \d+ cup\.$"),
    ("times", r"^How many cans does the dog eat in (\d+) weeks\? \|", r"^A dog eats \d+ \d+ \d+ cans of food a week\.$"),
    ("area", r"^Find the area of the rectangle\. \| m²", r"^\d+ \d+ m \d+ \d+ m$"),
]


def story_params(text, answer, pic, P):
    words = text.split(" | ")[0]
    for kind, grades, pat in STORY_PATTERNS:
        if re.match(pat, words):
            Q = dict(_story_tier(kind, words), kind=kind, key=None)
            if kind == "add" and _within1(words, answer):
                Q["w1"] = 1
            return Q
    pt = _pic_text(pic)
    for kind, wpat, ppat in STORY_PICS:
        if re.match(wpat, text) and re.match(ppat, pt):
            Q = dict(_story_tier(kind, _stacked(pt) + " " + words), kind=kind, key=None)
            if kind == "area":
                Q["form"] = "pic"
            return Q
    return {}


def _within1(words, answer):
    # two proper fractions and a proper-fraction answer: the lesson adds within 1, so the sums stay under 1
    fr = re.findall(r"\d+ \d+/\d+|\d+/\d+", words)
    last = re.findall(r"\d+ \d+/\d+|\d+/\d+", str(answer or "").split("=")[-1])
    if len(fr) < 2 or not last or any(" " in x for x in fr[:2] + last[-1:]):
        return False
    n, d = map(int, last[-1].split("/"))
    return n < d


def _story_tier(kind, s):
    fr = re.findall(r"\d+ \d+/\d+|\d+/\d+", s)
    nums = [x for x in re.findall(r"\d[\d,]*\.\d+|\d[\d,]*", re.sub(r"\d+ \d+/\d+|\d+/\d+", " ", s))]
    if kind in ("add", "sub", "diff"):
        return {"tier": _two(fr[:2])}
    if kind in ("of", "ofleft"):
        w, n, d = _parts(fr[0])
        N = int(nums[0].replace(",", ""))
        return {"tier": (0 if N <= 20 else 1) if n == 1 else (2 if N <= 60 else 3 if N <= 200 else 4)}
    if kind == "whole":
        w, n, d = _parts(fr[0])
        p = int(nums[0].replace(",", ""))
        if n == 1:
            return {"tier": 2 if p > 10 else 0 if d == 2 else 1}
        return {"tier": 4 if p * d // n > 100 else 3}
    if kind == "times":
        w, n, d = _parts(fr[0])
        k = int(nums[0])
        return {"tier": 3 if w else 2 if n > 1 else 1 if k >= 6 else 0}
    if kind == "divunit":
        n, d = int(nums[0]), _parts(fr[0])[2]
        return {"tier": 2 if n > 6 or d > 6 else 1 if n > 3 or d > 4 else 0}
    if kind == "fdiv":
        w, a, b = _parts(fr[0])
        k = int(nums[0])
        return {"tier": 0 if a % k == 0 else 1 if a == 1 else 3 if b >= 7 or k >= 5 else 2}
    if kind == "area":
        return {"tier": _area_rank(fr[0], fr[1])}
    if kind == "recipe":
        big, f = (fr[0], fr[1])
        w, n, d = _parts(f)
        return {"tier": (0 if (n, d) == (1, 2) else 2 if n == 1 else 3) + (1 if _parts(big)[0] and (n, d) == (1, 2) else 0)}
    if kind == "who":
        (w1, n1, d1), (w2, n2, d2) = _parts(fr[0]), _parts(fr[1])
        return {"tier": 4 if w1 or w2 else 0 if d1 == d2 else 1 if n1 == n2 else 2 if _rel(d1, d2) == "related" else 3}
    ds = re.findall(r"\d[\d,]*\.\d+|\d+", s)
    if kind == "dadd":
        a, b = _dp(ds[0]), _dp(ds[1])
        return {"tier": 0 if a == b == 1 else 1 if a == b == 2 else 2}
    if kind == "dsub":
        x, y = ds[0], ds[1]
        return {"tier": (0 if _dp(y) == 2 else 1) if x == "1" else 2 if _dp(x) == 2 else 3}
    if kind == "dmul":
        x = [v for v in ds if "." in v][0]
        return {"tier": 0 if _dp(x) == 1 else 1 if float(x) < 1 else 2}
    if kind == "ddiv":
        from fractions import Fraction
        x = [v for v in ds if "." in v][0]
        k = [v for v in ds if "." not in v][0]
        a = Fraction(x) / int(k)
        return {"tier": 0 if (a * 10).denominator == 1 else 1 if a < 1 else 2}
    if kind == "dround":
        x = [v for v in ds if "." in v][0]
        return {"tier": 2 if "decimal place" in s else 0 if x.endswith("0") else 1}
    return {}


ROUND5_PARAMS["fractions_story"] = story_params
NO_CHOICES.add("fractions_story")
for _k in dict.fromkeys(k for k, g, p in STORY_PATTERNS):
    ROUND6_RULES.append({"type": "fractions_story", "grades": next(g for k, g, p in STORY_PATTERNS if k == _k), "note": "round 6: word problem (" + _k + ")",
                         "pattern": "|".join("(?:" + p + ")" for k, g, p in STORY_PATTERNS if k == _k)})
for _k, _w, _p in STORY_PICS:
    ROUND6_RULES.append({"type": "fractions_story", "grades": "G5", "note": "round 6: picture word problem (" + _k + ")", "pattern": _w, "pic": _p})


# ---------------------------------------------------------------- round 7 (r3, 18 Dec): decimal and fraction frames
# fractions_frames (fractions.js ROUND 7): params.form and its tier from the lesson's own numbers (fractions written 3/4 or
# stacked "3 4" in the lesson text). Two-part problems ("Then write it in words") are left out.
_ST = r"(\d+)(?:/| )(\d+)"
FRAME_PATTERNS = [
    ("fdec", "G4 G5", r"^Complete\. \| %s = (10|100) =$" % _ST),
    ("fdec", "G4 G5", r"^Write (\d+)/(\d+) as (?:tenths|hundredths) and as a decimal\. \| \d+/\d+ = (10|100) =$"),
    ("fdec", "G4 G5", r"^8 does not go into 100\. Make the denominator 1,000\. \| %s = (1,000) =$" % _ST),
    ("part", "G3 G4", r"^(?:Partition(?: \d+/\d+(?: into tenths and hundredths)?)?\.|\d+ hundredths is \d tenths and \d hundredths\. Complete\.) \| %s = 10 \+ 100(?: \+ 1000)?$" % _ST),
    ("partalt", "G3 G4", r"^Break apart (\d+)/(\d+) another way\. Complete\. \| \d+/\d+ = \d/10 \+ \d/100 \+ 1000$"),
    ("partalt", "G3 G4", r"^Break apart (0\.\d+) another way\. Complete\. \| 0\.\d+ = 0\.\d \+ 0\.0\d \+$"),
    ("sumdec", "G4 G5", r"^Write the sum as a decimal\. \| (\d+ \d+(?: \+ \d+ \d+)+) =$"),
    ("expand", "G4 G5", r"^Complete the expanded form of (\d+\.\d+)\. \| \d+\.\d+ = \d+ × 1 \+ × 1/10 \+ × 1/100(?: \+ × 1/1000)?$"),
    ("expand", "G4 G5", r"^Write (\d+\.\d+) in expanded form with fractions\. \| \d+ × 1 \+ × 1/10 \+ × 1/100(?: \+ × 1/1000)?$"),
    ("toword", "G5", r"^Write (0\.\d+) in word form\. \| (?:tenths|hundredths|thousandths)$"),
    ("fromword", "G5", r"^Write the number: [a-z]+ and [a-z -]+ (tenths|hundredths|thousandths)\. \|$"),
    ("pvnum", "G3 G4 G5", r"^Write the number: (\d [a-z]+(?:, \d [a-z]+)+)\. \|$"),
    ("pvnum", "G3 G4 G5", r"^\| (\d ones, \d tenths and \d hundredths)\. Write the number\.$"),
    ("th", "G3 G4", r"^Complete\. \| %s = (10|100|1000) %s = (10|100|1000)$" % (_ST, _ST)),
    ("th", "G3 G4", r"^\| Complete\. (1)/(10) = (100)$"),
    ("conv", "G3 G4 G5", r"^Write each (fraction|decimal|number) as a (decimal|fraction)\. \| ((?:(?:\d+ \d+|0\.\d+|\d+ (?:tenths|hundredths)) = ?)+)$"),
    ("conv", "G3 G4 G5", r"^Write as a fraction\. \| ((?:\d+ hundredths = ?)+)$"),
    ("conv", "G3 G4 G5", r"^Write (?:the mixed number|\d+ \d+/100) as a decimal\. \| (\d+ \d+(?:/| )(?:10|100)) =$"),
    ("digpick", "G5", r"^Which number has an? \d worth (10 times|1/10 of) the \d in \d+\.\d+\? Circle it\. \| (.+)$"),
]


def frames_params(text, answer, pic, P):
    for form, grades, pat in FRAME_PATTERNS:
        m = re.match(pat, text)
        if m:
            Q = dict(_frame_tier(form, text, m), form=form, key=None)
            return Q
    return {}


def _frame_tier(form, text, m):
    if form == "fdec":
        d, to = int(m.group(2)), int(m.group(3).replace(",", ""))
        Q = {"tier": 0 if to == 10 else 3 if to == 1000 else 1 if d <= 5 else 2}
        if text.startswith("Write"):
            Q["ask"] = "write"
        if text.startswith("8 does"):
            Q["ask"] = "make"
        return Q
    if form == "part":
        n, den = m.group(1), int(m.group(2))
        return {"tier": 0 if den == 100 else 2 if "0" in n else 1}
    if form == "partalt":
        if "." in m.group(1):
            return {"tier": 1 if len(m.group(1)) == 5 else 0, "dec": 1}
        return {"tier": 0 if m.group(2) == "100" else 1}
    if form == "sumdec":
        dens = [len(t.split()[1]) - 1 for t in m.group(1).split(" + ")]
        return {"tier": 2 if any(d != i + 1 for i, d in enumerate(dens)) else 1 if len(dens) == 3 else 0}
    if form == "expand":
        dg = m.group(1).split(".")[1]
        Q = {"tier": 0 if len(dg) == 2 else 2 if "0" in dg else 1}
        if text.startswith("Write"):
            Q["ask"] = "write"
        return Q
    if form == "toword":
        return {"tier": len(m.group(1).split(".")[1]) - 1}
    if form == "fromword":
        return {"tier": {"tenths": 0, "hundredths": 1, "thousandths": 2}[m.group(1)]}
    if form == "pvnum":
        s = m.group(1)
        return {"tier": (3 if "thousandth" in s else 2) if "tens" in s else 1 if re.search(r"\b0 ", s) else 0}
    if form == "th":
        if text.startswith("| "):
            return {"tier": 0, "rows": 1}
        return {"tier": 1 if "1000" in (m.group(3), m.group(6)) else 0}
    if form == "conv":
        g = m.groups()
        if text.startswith("Write as a fraction"):
            return {"kind": "w2f", "tier": 1, "rows": len(re.findall(r"=", g[0]))}
        if text.startswith("Write the mixed") or re.match(r"^Write \d", text):
            return {"kind": "f2d", "tier": 3, "rows": 1}
        rows = re.findall(r"(\d+ \d+|0\.\d+|\d+ (?:tenths|hundredths)) =", g[2])
        kind = {"fraction": "f2d", "decimal": "d2f", "number": "w2d"}[g[0]]
        ks = []
        for x in rows:
            if x.startswith("0."):
                ks.append(len(x) - 2)
            elif x.endswith("ths"):
                ks.append(1 if "tenth" in x else 2)
            else:
                ks.append(len(x.split()[1]) - 1)
        return {"kind": kind, "tier": max(ks) - 1, "rows": len(rows)}
    if form == "digpick":
        n = len(re.findall(r"\d[\d,]*\.\d+", m.group(2)))
        return {"tier": 1 if m.group(1) == "10 times" else 2, "nch": 4 if n >= 4 else 2}
    return {}


ROUND5_PARAMS["fractions_frames"] = frames_params
NO_CHOICES.add("fractions_frames")
for _k in dict.fromkeys(k for k, g, p in FRAME_PATTERNS):
    ROUND6_RULES.append({"type": "fractions_frames", "grades": next(g for k, g, p in FRAME_PATTERNS if k == _k), "note": "round 6: frame (" + _k + ")",
                         "pattern": "|".join("(?:" + p + ")" for k, g, p in FRAME_PATTERNS if k == _k)})


# fractions_dec_shift with an exponent (G5 Powers of 10: "Draw the arrows. Find 380 ÷ 10².")
SHIFT_EXP_PATTERN = r"^Draw the arrows\.(?: Find)? (\d+) (÷|×) 10([¹²³])(?:\.| = \?) \| \d+ [÷×] 10[¹²³] =$"


def shift_exp_params(text, answer, pic, P):
    m = re.match(SHIFT_EXP_PATTERN, text)
    if not m:
        return {}
    a, p = m.group(1), "¹²³".index(m.group(3)) + 1
    return {"exp": 1, "op": m.group(2), "power": p, "key": None, "tier": min(len(a), 3) - 1 if m.group(2) == "÷" else 0}


ROUND5_PARAMS["fractions_dec_shift"] = shift_exp_params
ROUND6_RULES.append({"type": "fractions_dec_shift", "grades": "G5", "note": "round 6: × or ÷ by a power of 10 with an exponent", "pattern": SHIFT_EXP_PATTERN})


# ---------------------------------------------------------------- round 8 (r4, 18 Dec): missing parts, three-term sums, two-step stories
# fractions_missing, fractions_three, fractions_story2 (fractions.js ROUND 8). The sums are in the picture (stacked numbers:
# "3 1 4 + 8 = 3 7 8" is 3 1/4 + []/8 = 3 7/8), so these are PicRules; the stories are read from the words. Each reader
# gives the lesson's own tier from its own numbers, the way the solvers (strands/fractions8_test.js) rank a problem.
ROUND8_RULES = []
_ADD8 = ["sp", "si", "rp", "th", "rm", "ma", "ws", "wr", "nm", "nw"]
_SUB8 = ["sp", "si", "rp", "rn"]


def _terms8(s):
    """'3 1 4' -> (3, 1, 4); '2 3' -> (0, 2, 3); '10' -> (10, 0, 1); '' -> None"""
    t = s.split()
    if len(t) == 3:
        return int(t[0]), int(t[1]), int(t[2])
    if len(t) == 2:
        return 0, int(t[0]), int(t[1])
    if len(t) == 1:
        return int(t[0]), 0, 1
    return None


MISS8_WORDS = r"^Find the missing (numerator|fraction|mixed number|number|value)\. \|\s*$"
MISS8_PIC = r"^((?:\d+ ){0,2}\d+) ([+−]) (\d*) ?= ((?:\d+ ){0,2}\d+)$"
COLORS8_WORDS = r"^Look at the colors\. Complete the sum\. \|\s*$"
COLORS8_PIC = r"^(\d+) (\d+) = \d+(?: \+ \d+)+$"


def missing_params(text, answer, pic, P):
    pt = _pic_text(pic)
    m = re.match(COLORS8_WORDS, text)
    if m:
        c = re.match(COLORS8_PIC, pt)
        if not c:
            return {}
        n, d, k = int(c.group(1)), int(c.group(2)), pt.count("+") + 1
        return {"form": "colors", "tier": 2 if k == 3 else 1 if d >= 7 else 0, "key": None}
    m, s = re.match(MISS8_WORDS, text), re.match(MISS8_PIC, pt)
    if not m or not s:
        return {}
    a, c, L = _terms8(s.group(1)), _terms8(s.group(4)), s.group(3)
    sub = s.group(2) == "−"
    if sub:
        if not L:
            tid = "rn"
        else:
            L = int(L)
            tid = ("si" if a[1] > a[2] else "sp") if a[2] == L == c[2] and not a[0] else "rp"
        return {"op": "−", "tier": _SUB8.index(tid), "key": None}
    if not L:
        tid = "nw" if c[2] == 1 else "nm"
    elif m.group(1) == "mixed number":
        tid = "ws" if a[2] == int(L) == c[2] else "wr"
    else:
        L = int(L)
        if a[2] == L == c[2] and not a[0] and not c[0]:
            tid = "si" if c[1] > c[2] else "sp"
        elif a[0]:
            tid = "ma"
        elif a[2] == 10 and L == 100:
            tid = "th"
        elif c[0]:
            tid = "rm"
        else:
            tid = "rp"
    return {"tier": _ADD8.index(tid), "key": None}


THREE8_WORDS = r"^Find the (?:answer|missing part)\. \|\s*$"
THREE8_PIC = r"^((?:\d+ ){1,2}\d+) ([+−]) ((?:\d+ ){1,2}\d+) ([+−]) ((?:\d+ ){1,2}\d+) =$"


def three_params(text, answer, pic, P):
    s = re.match(THREE8_PIC, _pic_text(pic))
    if not re.match(THREE8_WORDS, text) or not s:
        return {}
    ds = [_terms8(s.group(i))[2] for i in (1, 3, 5)]
    ops = s.group(2) + s.group(4)
    if ops == "++":
        tier = 0 if len(set(ds)) == 1 else 1 if all(max(ds) % d == 0 for d in ds) else 2
    else:
        tier = 4 if ops == "−−" else 3
    return {"tier": tier, "key": None}


# fractions_decompose: "Complete. Use the bars." with the mixed number in the picture ("1 1 4 = 4 + 1 4": 1 1/4 = []/4 + 1/4)
DECOMP8_WORDS = r"^Complete\. Use the bars\. \|\s*$"
DECOMP8_PIC = r"^(\d+) (\d+) (\d+) = \3 \+ \2 \3$"


def decompose_params(text, answer, pic, P):
    if re.match(DECOMP8_WORDS, text) and re.match(DECOMP8_PIC, _pic_text(pic)):
        return {"tier": 3, "key": None}
    return {}


# fractions_story2: (pattern on the words, params); the tier from the story's own numbers
_D8 = r"(\d+(?:\.\d+)?)"
STORY8 = [
    (r"^%s has 10 \w+\. The 10 \w+ are 1 whole\.((?: %s gives \d+(?: \w+)? to %s\.)+) What fraction does %s have left\? \|" % (_NAME, _NAME, _NAME, _NAME), "G3", {"kind": "take", "num": "tenths"}),
    (r"^%s has 1 m of string \(100 cm\)\.((?: %s cuts \d+ cm for %s\.)+) How much string is left\? \| cm m$" % (_NAME, _NAME, _NAME), "G3", {"kind": "take", "num": "cm"}),
    (r"^A (?:bottle has %s L of juice|ribbon is %s m long)\. %s (?:drinks|cuts off) %s (?:L|m)\. Then (?:%s|she|he) (?:drinks|cuts off) %s (?:L|m)\. How (?:much juice is left|long is the ribbon now)\? \| (?:L|m)$" % (_D8, _D8, _NAME, _D8, _NAME, _D8), "G4", {"kind": "take", "num": "dec"}),
    (r"^(?:%s has %s (?:m|kg) of (?:ribbon|flour)|A ribbon is %s m long)\. %s (?:uses|cuts off) %s (?:m|kg)\. Then %s (?:uses|cuts off) %s (?:m|kg)\. Find how much is left\. \|\s*$" % (_NAME, _FX, _FX, _NAME, r"(\d+ \d+/\d+|\d+/\d+|\d+)", _NAME, _FX), "G4", {"kind": "take", "num": "frac"}),
    (r"^A tank is %s full\. %s uses %s of the tank\. Then (?:he|she|%s) adds %s of the tank\. Find how full it is now\. \|" % (_FX, _NAME, _FX, _NAME, _FX), "G5", {"kind": "take", "num": "frac", "tier": 4}),
    (r"^%s buys a book for QR \d+\.\d\d and a pen for QR \d+\.\d\d\. (?:She|He|%s) pays with QR \d+\. 1\. Find the total cost\. 2\. Find (?:her|his) change\. \|" % (_NAME, _NAME), "G4 G5", {"kind": "change", "tier": 0}),
    (r"^Comics cost QR \d+\.\d\d each\. %s buys \d+ comics\. %s pays with a QR \d+ note\. How much change does %s get\? \|" % (_NAME, _NAME, _NAME), "G5", {"kind": "change", "tier": 1}),
    (r"^Ribbon costs QR \d+\.\d\d for 1 m\. %s buys \d\.\d m\. (?:She|He|%s) pays with QR \d+\. How much change does (?:she|he|%s) get\? \| Cost: QR Change: QR$" % (_NAME, _NAME, _NAME), "G5", {"kind": "change", "tier": 2}),
    (r"^1\. Add (\d) kg and (\d) kg of rice\. 2\. Share it into 10 equal bags\. How much rice is in each bag\? \|\s*$", "G3", {"kind": "addsplit"}),
    (r"^%s has \d+ dh\. %s has \d+ dh\. 1\. Find the total in dirhams\. 2\. Divide by 100 to write it in riyals \(100 dh = QR 1\)\. \|" % (_NAME, _NAME), "G3", {"kind": "addsplit", "tier": 2}),
]


def story2_params(text, answer, pic, P):
    from fractions import Fraction
    for pat, grades, base in STORY8:
        m = re.match(pat, text)
        if not m:
            continue
        Q = dict(base, key=None)
        if "tier" in Q:
            return Q
        if Q["kind"] == "addsplit":
            Q["tier"] = 0 if int(m.group(1)) + int(m.group(2)) < 10 else 1
        elif Q["num"] == "tenths":
            Q["tier"] = min(2, len(re.findall(r" gives \d+", text)) - 1)
        elif Q["num"] == "cm":
            Q["tier"] = min(2, len(re.findall(r" cuts \d+ cm", text)) - 1)
        elif Q["num"] == "dec":
            S = m.group(1) or m.group(2)
            Q["tier"] = (_dp(S) - 1) if Fraction(S) < 1 else (_dp(S) + 1)
        else:
            fr = [x for x in m.groups() if x]
            (w0, n0, d0), y1, y2 = _parts(fr[0]), fr[1], _parts(fr[2])
            p1 = _parts(y1) if "/" in y1 else (int(y1), 0, 1)
            Q["tier"] = 3 if y2[2] != d0 else 1 if p1[2] == 1 else 2 if p1[0] else 0
        return Q
    return {}


ROUND5_PARAMS["fractions_missing"] = missing_params
ROUND5_PARAMS["fractions_three"] = three_params
ROUND5_PARAMS["fractions_story2"] = story2_params
ROUND5_PARAMS["fractions_decompose"] = decompose_params
NO_CHOICES.update({"fractions_missing", "fractions_three", "fractions_story2"})
ROUND8_RULES += [
    {"type": "fractions_missing", "grades": "G4 G5", "note": "round 8: the missing part of a fraction sum (in the picture)", "pattern": MISS8_WORDS, "pic": MISS8_PIC},
    {"type": "fractions_missing", "grades": "G4 G5", "note": "round 8: look at the colors, complete the sum", "pattern": COLORS8_WORDS, "pic": COLORS8_PIC},
    {"type": "fractions_three", "grades": "G4 G5", "note": "round 8: three fractions added and subtracted (in the picture)", "pattern": THREE8_WORDS, "pic": THREE8_PIC},
    {"type": "fractions_decompose", "grades": "G4", "note": "round 8: decompose a mixed number with the bars (in the picture)", "pattern": DECOMP8_WORDS, "pic": DECOMP8_PIC},
]
for _pat, _g, _b in STORY8:
    ROUND8_RULES.append({"type": "fractions_story2", "grades": _g, "note": "round 8: two-step story (" + _b["kind"] + ")", "pattern": _pat})


# ---- round 8, part 2: equivalent fractions, compare and order, × a whole number written 2 ways (the problem is in the picture)
FAM8_WORDS = (r"^(?:Split each part\. Complete the family|Use the fraction wall\. Read straight (?:down|up)|Use the fraction wall to complete the family|"
              r"Complete the family|Now split each \w+ into \d equal parts|Use the fraction wall\. Complete the equivalent fractions)\. \|\s*$")
FAM8_PIC = r"(?:^|.* )(\d+) (\d+) = (?:\d+ )?(\d+) = (\d+)$"


def family_params(text, answer, pic, P):
    s = re.match(FAM8_PIC, _pic_text(pic))
    if not re.match(FAM8_WORDS, text) or not s:
        return {}
    a, b, c, e = (int(x) for x in s.groups())
    if c < b:
        return {"tier": 4, "key": None}
    return {"tier": (0 if a == 1 else 2) + (1 if e // b == 4 else 0), "key": None}


TW8_WORDS = r"^(?:Use the (?:bars|number line)\. )?Write the answer 2 ways\. \|(?: \[PIC\])?\s*$"
TW8_PIC = r"(?:^|.* )((?:\d+ ){1,2}\d+ × \d+|\d+ × (?:\d+ ){1,2}\d+) = =$"


def twoways_params(text, answer, pic, P):
    s = re.match(TW8_PIC, _pic_text(pic))
    if not re.match(TW8_WORDS, text) or not s:
        return {}
    left, right = s.group(1).split(" × ")
    fr, k = (left, int(right)) if len(left.split()) > 1 else (right, int(left))
    t = [int(x) for x in fr.split()]
    if len(t) == 3:
        return {"tier": 3, "key": None}
    n, d = t
    return {"tier": 2 if n > 1 else 0 if d == 2 and k <= 5 else 1, "key": None}


EQUIV8_WORDS = (r"^(?:Split each (?:half|third|quarter|fifth) into \d(?: equal parts)?\.(?: Find a fraction equivalent to \d+/\d+\.| Complete\.)?|Use the number line\. Complete\.|"
                r"Look at the fraction wall\. Find a fraction equivalent to \d+/\d+\.|The denominator is \d+ times the numerator\. Complete\.) \|\s*$")
EQUIV8_PIC = r"(?:(?:^|.* )(\d+) (\d+) = (\d+)|^× × (\d+) (\d+) (\d+) =)$"


def equiv8_params(text, answer, pic, P):
    s = re.match(EQUIV8_PIC, _pic_text(pic))
    if not re.match(EQUIV8_WORDS, text) or not s:
        return {}
    if s.group(4):
        return {"tier": 6, "key": None}
    a, b, B = int(s.group(1)), int(s.group(2)), int(s.group(3))
    if B % b:
        return {}
    return {"tier": (0 if a == 1 else 2) + (0 if B // b == 2 else 1), "key": None}


CMP8_WORDS = r"^(?:Shade the bars\. (?:Then write <, > or =|Write < or >)|Make the denominators the same\. Then compare)\. \|\s*$"
CMP8_PIC = r"^(?:(\d+) (\d+) (\d+) (\d+) \1 \2 \3 \4|(\d+) (\d+) = (\d+) \5 \6 (\d+) \7)$"
CMP8_TEXT = r"^Which is greater: (\d+)/(\d+) or (\d+)/(\d+)\? Write <, > or =\. \|"


def compare8_params(text, answer, pic, P):
    m = re.match(CMP8_TEXT, text)
    if m:
        a, b, c, d = (int(x) for x in m.groups())
        if (a > b or c > d) and max(b, d) % min(b, d) == 0 and b != d:
            return {"tier": 6, "kind": "big", "key": None}
        return {}
    s = re.match(CMP8_PIC, _pic_text(pic))
    if not re.match(CMP8_WORDS, text) or not s:
        return {}
    if s.group(5):
        b, d = int(s.group(6)), int(s.group(7))
        return {"tier": 4 if max(b, d) % min(b, d) == 0 else 5, "kind": "rel" if max(b, d) % min(b, d) == 0 else "any", "key": None}
    a, b, c, d = (int(x) for x in s.groups()[:4])
    if b == d:
        return {"tier": 0, "kind": "den", "key": None}
    if a == c:
        return {"tier": 2, "kind": "num", "key": None}
    return {"tier": 4 if max(b, d) % min(b, d) == 0 else 5, "kind": "rel" if max(b, d) % min(b, d) == 0 else "any", "key": None}


ORD8_TEXT = r"^(?:Mark|Circle) (\d+)/(\d+), (\d+)/(\d+) and (\d+)/(\d+) on the line\. Write them in ascending order\. \|\s*$"
ORD8_WORDS = r"^Shade the bars\. Write the fractions in order, smallest first\. \|\s*$"
ORD8_PIC = r"^(\d+) (\d+) (\d+) (\d+) (\d+) (\d+) smallest → greatest < <$"


def order8_params(text, answer, pic, P):
    m = re.match(ORD8_TEXT, text)
    word = {"word": "order"} if m else {}
    if not m and re.match(ORD8_WORDS, text):
        m = re.match(ORD8_PIC, _pic_text(pic))
    if not m:
        return {}
    g = [int(x) for x in m.groups()]
    ns, ds = g[0::2], g[1::2]
    tier = 0 if len(set(ds)) == 1 else 2 if len(set(ns)) == 1 else 4
    return dict(word, tier=tier, dir="up", kind=["den", "", "num", "", "rel"][tier], key=None)


ROUND5_PARAMS["fractions_family"] = family_params
ROUND5_PARAMS["fractions_twoways"] = twoways_params
ROUND5_PARAMS["fractions_equiv"] = equiv8_params
ROUND5_PARAMS["fractions_compare"] = compare8_params
ROUND5_PARAMS["fractions_order"] = order8_params
NO_CHOICES.update({"fractions_family", "fractions_twoways"})
ROUND8_RULES += [
    {"type": "fractions_family", "grades": "G3 G4", "note": "round 8: complete a family of equivalent fractions (in the picture)", "pattern": FAM8_WORDS, "pic": FAM8_PIC},
    {"type": "fractions_twoways", "grades": "G4 G5", "note": "round 8: a fraction × a whole number, the answer 2 ways (in the picture)", "pattern": TW8_WORDS, "pic": TW8_PIC},
    {"type": "fractions_equiv", "grades": "G3 G4", "note": "round 8: an equivalent fraction (in the picture)", "pattern": EQUIV8_WORDS, "pic": EQUIV8_PIC},
    {"type": "fractions_compare", "grades": "G3 G4", "note": "round 8: compare two fractions (in the picture)", "pattern": CMP8_WORDS, "pic": CMP8_PIC},
    {"type": "fractions_compare", "grades": "G4", "note": "round 8: which is greater, two improper fractions", "pattern": CMP8_TEXT},
    {"type": "fractions_order", "grades": "G4", "note": "round 8: order three fractions (in the picture)", "pattern": ORD8_WORDS, "pic": ORD8_PIC},
    {"type": "fractions_order", "grades": "G4", "note": "round 8: mark three fractions, write them in ascending order", "pattern": ORD8_TEXT},
]


# ---- round 8, part 3: more two-step stories for fractions_story2 (rest: a fraction of a part or of what is left;
# whole: find the whole from what is left; perim: the perimeter of a rectangle or a triangle)
_F9 = r"\d+/\d+"
STORY9 = [
    (r"^A class has \d+ children\. %s of the children are boys\. %s of the boys wear glasses\. How many boys wear glasses\? \|\s*$" % (_F9, _F9), "G5", {"kind": "rest", "tier": 0}),
    (r"^%s has QR \d+\. (?:She|He) spends 1/\d+ of it\. Then (?:she|he) spends 1/\d+ of what is left\. How much does %s have now\? \|\s*$" % (_NAME, _NAME), "G5", {"kind": "rest", "tier": 1}),
    (r"^A school has \d+ students\. %s of them are girls\. %s of the boys play football\. How many boys play football\? \|\s*$" % (_F9, _F9), "G5", {"kind": "rest", "tier": 2}),
    (r"^A shop has \d+ boxes of \w+\. It sells %s of the boxes on \w+ and %s of the boxes on \w+\. How many boxes are left\? \|\s*$" % (_F9, _F9), "G4", {"kind": "rest", "tier": 3}),
    (r"^%s drinks %s of a bottle of juice\. There is \d+ ml left\. How much juice was in the full bottle\? \|\s*$" % (_NAME, _F9), "G4", {"kind": "whole", "tier": 0}),
    (r"^A school spends %s of its money on books\. It spends QR [\d,]+ on books\. How much money does the school have\? How much is left\? \|\s*$" % _F9, "G4", {"kind": "whole", "tier": 1}),
    (r"^%s spends %s of (?:her|his) money on a book\. (?:She|He) has QR \d+ left\. Find the cost of the book\. \|\s*$" % (_NAME, _F9), "G5", {"kind": "whole", "tier": 2}),
    (r"^A rectangle is (?:\d+ )?%s m long and %s m wide\. Find the perimeter\. \| Perimeter = m$" % (_F9, _F9), "G5", {"kind": "perim", "tier": 1}),
    (r"^A triangle has sides \d+ %s cm, \d+ %s cm and \d+ %s cm\. Find the perimeter\. \|\s*$" % (_F9, _F9, _F9), "G5", {"kind": "perim", "tier": 3}),
]
PERIM9_WORDS = r"^Find the perimeter of the rectangle\. \| (?:Perimeter = cm|\d+ \d+/\d+ \+ \d+ \d+/\d+ = m Perimeter = m)$"
PERIM9_PIC = r"^(?:\d+\.\d cm \d+\.\d cm|\d+ \d+ \d+ m \d+ \d+ \d+ m)$"


def story9_params(text, answer, pic, P):
    for pat, grades, base in STORY9:
        if re.match(pat, text):
            return dict(base, key=None)
    if re.match(PERIM9_WORDS, text):
        s = _pic_text(pic)
        if re.match(PERIM9_PIC, s):
            return {"kind": "perim", "tier": 0 if "." in s else 2, "key": None}
    return {}


def _story2_all(text, answer, pic, P):
    return story2_params(text, answer, pic, P) or story9_params(text, answer, pic, P)


ROUND5_PARAMS["fractions_story2"] = _story2_all
for _pat, _g, _b in STORY9:
    ROUND8_RULES.append({"type": "fractions_story2", "grades": _g, "note": "round 8: two-step story (" + _b["kind"] + ")", "pattern": _pat})
ROUND8_RULES.append({"type": "fractions_story2", "grades": "G4 G5", "note": "round 8: perimeter of a rectangle (in the picture)", "pattern": PERIM9_WORDS, "pic": PERIM9_PIC})


# fractions_addsub: same-denominator sums in the picture (G4 Add and subtract fractions, same denominator)
ADD9_WORDS = r"^(?:Use the bars\. Add|Add or subtract the numerators|Find the answers\. Write answers greater than 1 as mixed numbers)\. \|\s*$"
ADD9_PIC = r"^(\d+) (\d+) \+ (\d+) \2 = (?:\2 =|\d+ \d+ − \d+ \d+ =|\2 = \d+ (\d+) − \d+ \4 = \4 =)$"


def addsub9_params(text, answer, pic, P):
    if not re.match(ADD9_WORDS, text):
        return {}
    m = re.match(ADD9_PIC, _pic_text(pic))
    if not m:
        return {}
    return {"op": "+", "tier": 2 if int(m.group(1)) + int(m.group(3)) > int(m.group(2)) else 1, "key": None}


ROUND5_PARAMS["fractions_addsub"] = addsub9_params
ROUND8_RULES.append({"type": "fractions_addsub", "grades": "G4", "note": "round 8: add fractions with the same denominator (in the picture)", "pattern": ADD9_WORDS, "pic": ADD9_PIC})


# ======================================================================== ROUND 9 (r5, 18 Dec late)
ROUND9_RULES = []

# ---- bare choices: "Find 1/5 + 1/2. Circle the answer. | 2/7 7/10 2/10", "| 1/3 of 12 = ? Circle. 3 4 36" (no a) b) c) letters).
# The same problem with 3 (or 4) lettered choices (fractions.js toChoices), at the lesson's own tier.
_BV = r"(?:(?:\d+ )?\d+/\d+|\d{1,3}(?:,\d{3})*(?:\.\d+)?)"
_BARE = r"(?P<bare>" + _BV + r"(?: " + _BV + r"){2,3})$"
BARE9 = [
    ("fractions_addsub", "G4 G5", r"^Find (?:\d+ )?\d+/\d+ [+−] (?:\d+ )?\d+/\d+\. Circle the answer\. \| " + _BARE),
    ("fractions_of_amount", "G4 G5", r"^\| 1/\d+ of \d+ = \? Circle\. " + _BARE),
    ("fractions_dec_shift", "G4 G5", r"^\| \d+\.\d [×÷] 10{1,2} = \? Circle\. " + _BARE),
    ("fractions_dec_convert", "G4", r"^\| Write \d+/10{1,2} as a decimal\. Circle\. " + _BARE),
]
_DM9 = r"^Find (\d+)\.(\d) × 0\.\d\. Circle the answer\. \| a\) [\d.]+ b\) [\d.]+ c\) [\d.]+ d\) [\d.]+$"


def _bare_split(s):
    toks = re.findall(_BV, s)
    return toks if " ".join(toks) == s else None


def bare9_params(t, text):
    for typ, g, pat in BARE9:
        m = re.match(pat, text)
        if typ != t or not m:
            continue
        toks = _bare_split(m.group("bare"))
        if not toks or len(set(toks)) != len(toks):
            return {}
        Q = {"form": "choices", "key": None}
        if len(toks) == 3:
            Q["nch"] = 3
        core = text[:m.start("bare")]
        if t == "fractions_of_amount":
            Q["tier"] = 2  # 1/3 of 12: a unit fraction of 12 to 20, no picture
        elif t == "fractions_dec_shift":
            f = re.search(r"\d+\.\d ([×÷]) (10{1,2})", core)
            Q.update(op=f.group(1), power=len(f.group(2)) - 1, tier=0 if f.group(1) == "×" else 3)
        elif t == "fractions_dec_convert":
            Q["tier"] = 0 if re.search(r"/10 ", core) else 1
        else:
            import coverage_strands as cs  # noqa: E402
            Q["key"] = cs.size_key(core)
        return Q
    if t == "fractions_dec_muldiv":
        m = re.match(_DM9, text)
        if m:
            return {"op": "×", "tier": 5 if m.group(1) != "0" else 4, "key": None}
    return {}


for _t in ("fractions_addsub", "fractions_of_amount", "fractions_dec_shift", "fractions_dec_convert", "fractions_dec_muldiv"):
    ROUND9_PARAMS[_t] = (lambda tt: (lambda text, answer, pic, P: bare9_params(tt, text)))(_t)
for _typ, _g, _pat in BARE9:
    ROUND9_RULES.append({"type": _typ, "grades": _g, "note": "round 9: the lesson's bare choices (Circle the answer)", "pattern": _pat.replace("(?P<bare>", "(")})
ROUND9_RULES.append({"type": "fractions_dec_muldiv", "grades": "G5", "note": "round 9: a decimal × a decimal with lettered choices", "pattern": _DM9})


# ---- round 9 types (fractions.js ROUND 9): parts and whole (G1), how much more makes 1 whole (G2), three rows of × and ÷ by a
# power of 10 (G5), rounding bounds (G4), measures in order (G4). The tier is read from the lesson's own numbers (Same).
def _pw_tier(w):
    return 0 if w <= 5 else 1 if w <= 10 else 2 if w <= 20 else 3


PW9 = [  # (words, ask)
    (r"^\| Which number is the whole\? \[PIC\]$|^(?:Look at the bar model\. )?Which number is the whole\? \| The whole is \.$", "which"),
    (r"^Look at the bar model\. Complete\. \| The whole is \. The parts are and \.$", "both"),
    (r"^Tiny says \d+ is the whole\. Is Tiny right\? Circle Yes or No\. \| Yes No$", "claim"),
    (r"^Circle the whole\. \| \d+ \d+ \d+$", "circle"),
    (r"^Circle the greater part\. \| \d+ \d+ \d+$", "greater"),
]
PW9_PIC = r"^(\d+) (\d+) (\d+)$"


def partwhole_params(text, answer, pic, P):
    s = re.match(PW9_PIC, _pic_text(pic))
    ask = next((a for rx, a in PW9 if re.match(rx, text)), None)
    if not s or not ask:
        return {}
    w, a, b = (int(x) for x in s.groups())
    if a + b != w or a == b:
        return {}
    Q = {"ask": ask, "tier": _pw_tier(w), "key": None}
    if "<rect" in (getattr(pic, "svg", "") or "") and "<circle" not in (getattr(pic, "svg", "") or ""):
        Q["model"] = "bar"
    return Q


MW9 = [  # (words, ask)
    (r"^(?:1 (?:half|third|quarter) is shaded\. )?Shade more parts to make 1 whole\. \| I shade more (?:halves|thirds|quarters)\.$", "shade"),
    (r"^Shade more parts to make 1 whole\. \| (?:halves|thirds|quarters) and (?:halves|thirds|quarters) make 1 whole\.$", "and"),
    (r"^The (?:circle|square|bar) is cut into (?:halves|thirds|quarters)\. \d (?:half|halves|third|thirds|quarter|quarters) (?:is|are) shaded\. How many (?:halves|thirds|quarters) are not shaded\? \| (?:halves|thirds|quarters)$", "not"),
    (r"^A pizza is cut into (?:halves|thirds|quarters)\. \d (?:half|halves|third|thirds|quarter|quarters) ha(?:s|ve) olives\. How many (?:halves|thirds|quarters) have no olives\? \| (?:halves|thirds|quarters)$", "olives"),
    (r"^\d (?:half|halves|third|thirds|quarter|quarters) (?:is|are) shaded\. How much more makes 1 whole\? \| \d \w+ \d \w+ \d \w+$", "more"),
    (r"^A sandwich is cut into (?:halves|thirds|quarters)\. [A-Z][a-z]+ eats \d (?:half|halves|third|thirds|quarter|quarters)\. How much is left\? \| \d \w+ \d \w+ \d \w+$", "eat"),
]


def morewhole_params(text, answer, pic, P):
    ask = next((a for rx, a in MW9 if re.match(rx, text)), None)
    if not ask:
        return {}
    m = re.search(r"(\d) (?:half|halves|third|thirds|quarter|quarters) (?:is|are) shaded|eats (\d) |(\d) \w+ ha(?:s|ve) olives", text)
    if m:
        k = int(m.group(1) or m.group(2) or m.group(3))
    else:  # the shaded parts are only in the picture: the answer says ("Shade 2 more. 2 quarters and 2 quarters make 1 whole.")
        f = re.search(r"(\d) (?:halves|thirds|quarters) and (\d) (?:halves|thirds|quarters)|(\d) (?:half|third|quarter) and (\d)", answer or "")
        k = int(f.group(1) or f.group(3)) if f else 1
    out = {"ask": ask, "tier": 0 if k == 1 else 1, "key": None}
    svg = getattr(pic, "svg", "") or ""
    if ask != "eat" and svg:  # keep the lesson's model: circles stay circles, bars stay bars
        out["shape"] = "pie" if ("<circle" in svg or "<path" in svg) else "bar" if "<rect" in svg else None
        if not out["shape"]:
            del out["shape"]
    return out


EX9_WORDS = (r"^(?:Find \d+ × 10¹, \d+ × 10² and \d+ × 10³\. Count the zeros\. What is the pattern\? \| The exponent is the number of \.|"
             r"Complete\. Explain the pattern\. \| The exponent goes up by one each time\. The digits move one more place to the: left right|Complete\. \|)$")
EX9_PIC = r"^([\d,.]+) ([×÷]) 10 1 = \1 \2 10 2 = \1 \2 10 3 =$|^([\d,.]+) [×÷] 10 [123] = ([\d,.]+) [×÷] 10 [123] = ([\d,.]+) [×÷] 10 [123] =$"


def _dpn(s):
    return len(s.split(".")[1]) if "." in s else 0


def exprows_params(text, answer, pic, P):
    if not re.match(EX9_WORDS, text):
        return {}
    m = re.match(r"^Find (\d+) × 10¹, \1 × 10² and \1 × 10³\.", text)
    if m:
        return {"form": "pattern", "op": "×", "exp": 1, "tier": 0 if len(m.group(1)) == 1 else 1, "key": None}
    s = re.match(EX9_PIC, _pic_text(pic))
    if not s:
        return {}
    if s.group(1):
        x, op = s.group(1), s.group(2)
        u = float(x.replace(",", ""))
        if op == "×":
            tier = [0 if u < 10 else 1, 2, 3][_dpn(x)] if _dpn(x) <= 2 else None
        else:
            tier = 0 if u >= 1000 and u % 1000 == 0 else 1 if u >= 100 and u % 10 == 0 else 2 if u >= 100 and _dpn(x) == 0 else 3 if u >= 10 and _dpn(x) == 0 else None
        if tier is None:
            return {}
        return {"form": "pattern", "op": op, "exp": 1 if "Explain" in text else 0, "tier": tier, "key": None}
    xs = [s.group(3), s.group(4), s.group(5)]
    return {"form": "mixed", "tier": min(2, max(_dpn(x) for x in xs)), "key": None}


BD9 = r"^A number has (1|2) decimal places?\. It rounds to (\d+(?:\.\d)?)\. Find the smallest and the largest number it can be\. \| smallest: largest:$"


def bounds_params(text, answer, pic, P):
    m = re.match(BD9, text)
    if not m:
        return {}
    if m.group(1) == "1":
        return {"tier": 0 if len(m.group(2)) == 1 else 1, "key": None} if "." not in m.group(2) else {}
    return {"tier": 3 if m.group(2).endswith(".0") else 2, "key": None} if "." in m.group(2) else {}


MO9 = r"^Order the (masses|heights|distances)\. Start with the (smallest|shortest)\. \|\s*$"
MO9_PIC = r"^(\d\.\d+) (kg|m|km) (\d\.\d+) \2 (\d\.\d+) \2 (\d\.\d+) \2$"


def measorder_params(text, answer, pic, P):
    m, s = re.match(MO9, text), re.match(MO9_PIC, _pic_text(pic))
    if not m or not s:
        return {}
    vals = [s.group(i) for i in (1, 3, 4, 5)]
    dps = [_dpn(x) for x in vals]
    mx, mixed = max(dps), len(set(dps)) > 1
    tier = {(1, False): 0, (2, False): 1, (2, True): 2, (3, False): 3, (3, True): 4}.get((mx, mixed))
    if tier is None:
        return {}
    return {"word": m.group(1), "start": m.group(2), "unit": s.group(2), "tier": tier, "key": None}


ROUND9_PARAMS.update(fractions_partwhole=partwhole_params, fractions_morewhole=morewhole_params, fractions_exprows=exprows_params,
                     fractions_bounds=bounds_params, fractions_measorder=measorder_params)
NO_CHOICES.update({"fractions_partwhole", "fractions_morewhole", "fractions_exprows", "fractions_bounds", "fractions_measorder"})
ROUND9_RULES += [
    {"type": "fractions_partwhole", "grades": "K G1", "note": "round 9: parts and whole (which number is the whole)", "pattern": "|".join("(?:" + rx + ")" for rx, a in PW9), "pic": PW9_PIC},
    {"type": "fractions_morewhole", "grades": "G2", "note": "round 9: how much more makes 1 whole", "pattern": "|".join("(?:" + rx + ")" for rx, a in MW9)},
    {"type": "fractions_exprows", "grades": "G5", "note": "round 9: three rows of × and ÷ by 10¹, 10², 10³ (in the picture)", "pattern": EX9_WORDS, "pic": EX9_PIC},
    {"type": "fractions_exprows", "grades": "G5", "note": "round 9: 6 × 10¹, 6 × 10², 6 × 10³", "pattern": r"^Find (\d+) × 10¹, \1 × 10² and \1 × 10³\. Count the zeros\. What is the pattern\? \| The exponent is the number of \.$"},
    {"type": "fractions_bounds", "grades": "G4 G5", "note": "round 9: rounding, the smallest and the largest number", "pattern": BD9},
    {"type": "fractions_measorder", "grades": "G4 G5", "note": "round 9: order measures with units (in the picture)", "pattern": MO9, "pic": MO9_PIC},
]


# ---- fractions_times_whole: the tier from the lesson's own fraction (round 9). Before this the tier came from the size key
# only, so "Multiply 1 2/7 × 3." regenerated as 1/5 × 2 (a unit fraction) at Same. unit (picture: tier 0), non-unit under 1,
# more than 1 (tier 3), a mixed number of small numbers (2 1/5 × 3: tier 4), any mixed number (tier 5).
TW9_RX = r"(?<![\d/])(?:(\d+) )?(\d+)/(\d+) × (\d+)(?![\d/])|(?<![\d/])(\d+) × (?:(\d+) )?(\d+)/(\d+)(?![\d/])"
TW9_PIC = r"^(?:(\d+) )?(\d+) (\d+) × (\d+) =|^(\d+) × (?:(\d+) )?(\d+) (\d+) ="


def times9_params(text, answer, pic, P):
    m = re.search(TW9_RX, text)
    if m:
        g = m.groups()
        w, n, d, k = (g[0], g[1], g[2], g[3]) if g[2] else (g[5], g[6], g[7], g[4])
    else:
        s = re.match(TW9_PIC, _pic_text(pic))
        if not s:
            return {}
        g = s.groups()
        w, n, d, k = (g[0], g[1], g[2], g[3]) if g[2] else (g[5], g[6], g[7], g[4])
    w, n, d, k = int(w or 0), int(n), int(d), int(k)
    if n >= d or d < 2:
        return {}
    N = (w * d + n) * k
    if w:
        tier = 4 if d <= 5 and k <= 5 and w <= 3 else 5
    elif N > d:
        tier = 3
    elif n == 1:
        tier = 0 if "[PIC]" in text and k <= 4 else 1
    else:
        tier = 2
    return {"tier": tier, "key": None}


ROUND9_PARAMS["fractions_times_whole"] = times9_params
TW9_WORDS = (r"^(?:Use the bars\. \d+ \d+/\d+ × \d+\. Each color is \d+ \d+/\d+\. \| \d+ \d+/\d+ × \d+ =|"
             r"Multiply \d+ × \d+ \d+/\d+\. Write a mixed number\. \| \d+ × \d+ \d+/\d+ =)$")
ROUND9_RULES.append({"type": "fractions_times_whole", "grades": "G4 G5", "note": "round 9: a mixed number × a whole number (use the bars, write a mixed number)", "pattern": TW9_WORDS})
# fractions_twoways: "Find 2/5 × 4. Use the bars. Write the answer 2 ways." (the fraction stacked in the words, the sum in the picture)
TW9B_WORDS = r"^Find \d+ \d+ × \d+\. Use the bars\. Write the answer 2 ways\. \| \[PIC\]$"
ROUND9_RULES.append({"type": "fractions_twoways", "grades": "G4 G5", "note": "round 9: a fraction × a whole number, the answer 2 ways (find ... use the bars)", "pattern": TW9B_WORDS, "pic": TW8_PIC})


def twoways9_params(text, answer, pic, P):
    if not re.match(TW9B_WORDS, text):
        return {}
    return twoways_params("Write the answer 2 ways. |", answer, pic, P)


ROUND9_PARAMS["fractions_twoways"] = twoways9_params


# ---- round 9, part 2: equal intervals on a 0 to 1 number line (G3 to G5), the unit fraction circled (G1), "Then check." (G5)
def _iv_tier(d):
    return 0 if d <= 4 else 1 if d <= 7 else 2 if d <= 10 else 3


IV9 = [  # (words, ask)
    (r"^How many equal intervals from 0 to 1\? What is each interval\? \| There are equal intervals\. \[PIC\]$", "count"),
    (r"^\| How many equal intervals\? \[PIC\] intervals$", "howmany"),
    (r"^\| What fraction is each interval\? \[PIC\](?: \[PIC\])?$", "which"),
    (r"^Write the fraction over each interval\. \|\s*$", "over"),
    (r"^Count the marks between 0 and 1\. Then count the intervals\. \| Marks: Intervals:$", "marks"),
    (r"^You want \d+ equal intervals from 0 to 1\. How many marks do you draw between 0 and 1\? \| marks$", "need"),
    (r"^How many marks do you draw between 0 and 1\? \| \d+ equal intervals: marks \d+ equal intervals: marks$", "need2"),
    (r"^[A-Z][a-z]+ says the (?:dot|point) is (?:at )?\d+/\d+(?: because there are \d+ marks)?\. Is [A-Z][a-z]+ right\?(?: Circle Yes or No\.)? \| Yes No(?: \[PIC\])?$", "claim"),
]


def intervals_params(text, answer, pic, P):
    ask = next((a for rx, a in IV9 if re.match(rx, text)), None)
    if not ask:
        return {}
    if ask in ("need", "need2"):
        ds = [int(x) for x in re.findall(r"(\d+) equal intervals", text)]
        Q = {"ask": "need", "tier": _iv_tier(max(ds)), "key": None}
        if ask == "need2":
            if len(ds) != 2 or _iv_tier(ds[0]) != _iv_tier(ds[1]) and False:
                return {}
            Q["rows"] = 2
        return Q
    a = answer or ""
    m = re.search(r"(\d+) (?:equal )?intervals|1/(\d+)|^(\d+)$", a)
    if not m:
        return {}
    d = int(m.group(1) or m.group(2) or m.group(3))
    if ask == "claim":
        s = re.search(r"is (?:at )?(\d+)/(\d+)", text)
        if not s or int(s.group(2)) != d + 1:
            return {}  # only the "counted the marks" mistake
    return {"ask": ask, "tier": _iv_tier(d), "key": None}


CI9 = r"^Write the fraction that is circled\. \| parts 1$"


def circled_params(text, answer, pic, P):
    m = re.match(r"^(\d+) equal parts\. 1/\1 is circled\.$", answer or "")
    if not re.match(CI9, text) or not m:
        return {}
    n = int(m.group(1))
    return {"tier": 0 if n <= 4 else 1 if n <= 7 else 2, "key": None}


DU9 = r"^(?:Find how many (?:halves|thirds|quarters|fifths|sixths|eighths) are in \d+\. Then check\.|Complete\. Then check\.) \| \d+ ÷ 1/\d+ = × 1/\d+ = \d+$"


def divunit9_params(text, answer, pic, P):
    m = re.match(DU9, text)
    if not m:
        return {}
    return {"form": "check", "tier": 0 if "[PIC]" in text or getattr(pic, "svg", "").strip() else 1, "key": None}


ROUND9_PARAMS.update(fractions_intervals=intervals_params, fractions_circled=circled_params, fractions_div_unit=divunit9_params)
NO_CHOICES.update({"fractions_intervals", "fractions_circled"})
ROUND9_RULES += [
    {"type": "fractions_intervals", "grades": "G3 G4 G5", "note": "round 9: equal intervals on a number line from 0 to 1", "pattern": "|".join("(?:" + rx + ")" for rx, a in IV9)},
    {"type": "fractions_circled", "grades": "G1", "note": "round 9: write the unit fraction that is circled", "pattern": CI9},
    {"type": "fractions_div_unit", "grades": "G5", "note": "round 9: how many unit fractions in a whole number, then check", "pattern": DU9},
]


# ---- round 10 (r6, 19 Dec): circle one (fractions_which), circle the parts of a whole (fractions_wholeparts), and the
# teacher-checked draw / mark forms: draw counters or write digits in a place value chart (fractions_dec_pv), draw arrows
# or mark points on a decimal line (fractions_dec_numline), draw the marks of equal intervals (fractions_intervals), draw a
# line to split a shape, shade an improper fraction on bars, shade the bottom bar to find an equivalent fraction
# (fractions_shade), the unit fraction of circled groups (fractions_circled). The tier is read from the lesson's numbers.
ROUND10_RULES = []
_W10 = [  # (pattern, params); the kind's tier comes from the numbers (which10_params)
    (r"^\| In (\d\d), what is the (\d) worth\? Circle\. \d+ \d+ \d+$", {"kind": "worth", "q": "in"}),
    (r"^\| Circle the value of the (\d) in ([\d.]+)\. a\) [\d.]+ b\) [\d.]+ c\) [\d.]+$", {"kind": "worth", "q": "value", "letters": 1}),
    (r"^\| In ([\d.]+), what is the (\d) worth\? Circle it\. a\) \d (?:ones|tenths|hundredths) b\) \d (?:ones|tenths|hundredths) c\) \d (?:ones|tenths|hundredths)$", {"kind": "worth", "q": "in", "say": "words", "letters": 1}),
    (r"^\| What is the (\d) in ([\d.]+) worth\? Circle it\. a\) [\d.]+ b\) [\d.]+ c\) [\d.]+$", {"kind": "worth", "q": "what", "letters": 1}),
    (r"^\| Which digit of ([\d.]+) is in the (tenths|hundredths|thousandths) place\? Circle\. \d \d \d$", {"kind": "digit"}),
    (r"^\| Circle (\d) (tenths|hundredths|thousandths)\. [\d.]+ [\d.]+ [\d.]+$", {"kind": "find", "nch": 3}),
    (r"^Which is (\d) (tenths|hundredths|thousandths)\? Circle one\. \| [\d.]+ [\d.]+ [\d.]+ [\d.]+$", {"kind": "find", "q": "which"}),
    (r"^Which decimal is (1) (tenth|hundredth|thousandth)\? Circle it\. \| a\) [\d.]+ b\) [\d.]+ c\) [\d.]+ d\) [\d.,]+$", {"kind": "find", "q": "whichdec", "letters": 1}),
    (r"^Circle the word form of 0\.(0*)\d\. \| \d tenths \d hundredths$", {"kind": "wordform"}),
    (r"^Which number has \d ones and \d tenths\? Circle it\. \| a\) \d+ b\) [\d.]+ c\) [\d.]+ d\) [\d.]+$", {"kind": "parts", "letters": 1, "tier": 0}),
    (r"^(\d) squares are shaded\. Circle the decimal\. \| 0\.\d 0\.0\d$", {"kind": "squares", "tier": 0}),
    (r"^\| Is \d+\.(\d+) closer to \d+ or \d+\? Circle (it|the number)\. \d+ \d+$", {"kind": "closer"}),
    (r"^\| Circle the (numerator|denominator) of (\d+)/(\d+)\. \d+ \d+$", {"kind": "numden", "q": "of"}),
    (r"^\| In (\d+)/(\d+), which number is the (numerator|denominator)\? Circle\. \d+ \d+$", {"kind": "numden", "q": "in"}),
    (r"^\| (\d+)/(\d+): which number is the (numerator|denominator)\? Circle\. \d+ \d+$", {"kind": "numden", "q": "colon"}),
    (r"^\| Circle the (numerator|denominator)\.\[PIC\] (\d+) (\d+)$", {"kind": "numden", "q": "pic"}),
    (r"^\| Which number is the (numerator|denominator)\? \[PIC\] (\d+) (\d+)$", {"kind": "numden", "q": "picq"}),
    (r"^\| 10 (ones) make 1 ___\. Circle\. ten hundred tenth$", {"kind": "exch", "q": "make"}),
    (r"^\| 10 (hundredths) = \? Circle\. 1 tenth 10 tenths 1 whole$", {"kind": "exch", "q": "eq"}),
    (r"^\| (10 × 10 × 10) = \? Circle\. 30 100 1,000$", {"kind": "pow", "tier": 1}),
    (r"^Which is equal to 10(³)\? Circle it\. \| a\) 30 b\) 100 c\) 1,000 d\) 10,000$", {"kind": "pow", "q": "exp", "letters": 1, "tier": 1}),
    (r"^\| Circle (how many places) the digits move for [×÷] (10|100|1,000)\. 1 2 3$", {"kind": "moves", "q": "places"}),
    (r"^\| Circle (which way) the digits move for [×÷] (10|100|1,000)\. left right$", {"kind": "moves", "q": "way"}),
    (r"^\| Circle (what undoes) [×÷] (10|100|1,000)\. [×÷] [\d,]+ [×÷] [\d,]+ [×÷] [\d,]+$", {"kind": "moves", "q": "undo"}),
    (r"^\| What is the (tenths) digit in (\d+\.\d+)\? The tenths digit is$", {"kind": "digit", "write": 1, "q": "what", "tier": 0}),
    (r"^\| Write the (tenths) digit in (\d+\.\d+)\.$", {"kind": "digit", "write": 1, "tier": 0}),
]


def which10_params(text, answer, pic, P):
    for rx, base in _W10:
        m = re.match(rx, text)
        if not m:
            continue
        Q = dict(base, key=None)
        k = base["kind"]
        if k == "worth":
            num = m.group(1) if base["q"] != "what" and base["q"] != "value" else m.group(2)
            Q["tier"] = len(num.split(".")[1]) if "." in num else 0
        elif k == "digit" and not base.get("write"):
            Q["tier"] = {"tenths": 0, "hundredths": 1, "thousandths": 2}[m.group(2)]
        elif k == "find":
            Q["tier"] = {"tenth": 0, "hundredth": 1, "thousandth": 2}[m.group(2).rstrip("s")]
        elif k == "wordform":
            Q["tier"] = len(m.group(1))
        elif k == "exch":
            Q["tier"] = {"ones": 0, "tenths": 1, "hundredths": 2, "thousandths": 3}[m.group(1)]
        elif k == "moves":
            Q["tier"] = {"10": 0, "100": 1, "1,000": 2}[m.group(2)]
        elif k == "closer":
            Q["tier"] = len(m.group(1)) - 1
            if m.group(2) == "the number":
                Q["tail"] = "number"
        elif k == "numden":
            g = [x for x in m.groups() if x and x.isdigit()]
            w = next(x for x in m.groups() if x in ("numerator", "denominator"))
            n, d = int(g[0]), int(g[1])
            Q["w"] = w
            Q["tier"] = 2 if n > d else 0 if d <= 5 else 1
        return Q
    return {}


WP10_PAT = r"^(?:The (house|tree|car) is the whole\. Circle the parts(?: of the (?:house|tree|car))?\.|A (hand) is the whole\. Circle all the parts\.) \| ([a-z]+(?: [a-z]+){2,5})$"


def wholeparts10_params(text, answer, pic, P):
    m = re.match(WP10_PAT, text)
    if not m:
        return {}
    n = len(m.group(3).split())
    Q = {"tier": n - 3, "key": None}
    if m.group(2) or "Circle the parts." in text:
        Q["ask"] = "all"
    return Q


PV10 = r"^(?:Draw counters to show (\d+\.\d+)\. \|(?: tenths hundredths)?|Write (\d+\.\d+) in the chart\.( One digit in each column\.)? \|)$"


def pv10_tier(n):
    w, f = n.split(".")
    if len(w) > 1:
        return 4
    return 0 if len(f) == 1 else (2 if "0" in f else 1) if len(f) == 2 else 3


def pv10_params(text, answer, pic, P):
    m = re.match(PV10, text)
    if not m:
        return {}
    Q = {"form": "draw" if m.group(1) else "write", "tier": pv10_tier(m.group(1) or m.group(2)), "key": None}
    if m.group(3):
        Q["one"] = 1
    return Q


NL10 = r"^(?:Draw (?:an arrow|arrows) (to show |to )(\d+\.\d+(?:(?:, | and )\d+\.\d+){0,3})\.|Mark and label each point: ((?:[A-D] is \d+\.\d+\.(?: |$)){2,4})|Mark and label each point on the number line: ([A-D] \d+\.\d+(?:, [A-D] \d+\.\d+){1,3})) \|$"


def numline10_params(text, answer, pic, P):
    m = re.match(NL10.replace("(?: |$)", " ?"), text)
    if not m:
        return {}
    vals = re.findall(r"\d+\.\d+", text)
    dps = {len(v.split(".")[1]) for v in vals}
    if len(dps) != 1:
        return {}
    dp = dps.pop()
    if dp > 1 and len({v[:-1] for v in vals}) != 1:
        return {}  # hundredths (thousandths) on one line between two tenths (hundredths)
    ask = "label" if m.group(3) else "label2" if m.group(4) else "show" if m.group(1) == "to show " else "to"
    labels = _pic_text(pic).split()
    if dp == 1:
        if len({v.split(".")[0] for v in vals}) != 1:
            return {}
        tier = 0 if len(labels) == 3 else 2 if vals[0].split(".")[0] != "0" else 1
    else:
        tier = dp + 1
    return {"form": "mark", "ask": ask, "k": len(vals), "tier": tier, "key": None}


IV10 = r"^(?:Draw marks to split the line into (\d+) equal intervals\.( Use the dots\.)? \| I drew marks\.|1\. Split the line into (\d+) equal intervals\. 2\. Mark (\d+)/(\d+) as point A\. \|)$"


def intervals10_params(text, answer, pic, P):
    m = re.match(IV10, text)
    if not m:
        return {}
    d = int(m.group(1) or m.group(3))
    if m.group(3) and int(m.group(5)) != d:
        return {}
    Q = {"ask": "draw" if m.group(1) else "drawmark", "tier": _iv_tier(d), "key": None}
    if m.group(2):
        Q["dots"] = 1
    return Q


SH10 = [
    (r"^Draw a line to make 2 equal parts\. \|$", {"form": "line", "k": 1, "tier": 0}),
    (r"^Draw 1 line\. Split the (rectangle|square) into 2 equal parts\. \|$", {"form": "line", "tier": 0}),
    (r"^Draw 1 line\. Split the (rectangle|square) in half\. \|$", {"form": "line", "half": 1, "tier": 0}),
    (r"^Shade (\d+)/(\d+) on the bars\. Then convert\. \|$", {"form": "bars"}),
    (r"^Shade (\d+) (\d+)/(\d+) on the bars\. Then convert\. \|$", {"form": "bars", "dir": "toimp"}),
    (r"^Shade the bottom bar\. Find a fraction equivalent to (\d+)/(\d+)\. \|$", {"form": "same", "ask": "find"}),
]
_SAME_PAIRS = [[[2, 2], [3, 2], [2, 3]], [[4, 2], [3, 3], [2, 4]], [[5, 2], [4, 3], [6, 2], [3, 4]], [[5, 3], [4, 4], [6, 3]]]


def shade10_params(text, answer, pic, P):
    for rx, base in SH10:
        m = re.match(rx, text)
        if not m:
            continue
        Q = dict(base, key=None)
        if "rectangle" in text:
            Q["bar"] = "rectangle"
        if base["form"] == "bars":
            g = [int(x) for x in m.groups()]
            n, d = (g[0], g[1]) if len(g) == 2 else (g[0] * g[2] + g[1], g[2])
            nb = -(-n // d)
            if n % d == 0 or nb < 2 or nb > 4:
                return {}
            Q["tier"] = nb - 2
        if base["form"] == "same":
            a, b = int(m.group(1)), int(m.group(2))
            f = re.search(r"= (\d+)/(\d+)", answer or "")
            if not f or int(f.group(2)) % b:
                return {}
            pair = [b, int(f.group(2)) // b]
            t = next((i for i, ps in enumerate(_SAME_PAIRS) if pair in ps), None)
            if t is None:
                return {}
            Q["tier"] = t
        return Q
    return {}


CI10 = r"^1 group is circled\. Write the fraction that is circled\. \| groups 1$"


def circled10_params(text, answer, pic, P):
    m = re.match(r"^(\d+) equal groups\. 1/\1 is circled", answer or "")
    if not re.match(CI10, text) or not m:
        return {}
    n = int(m.group(1))
    return {"kind": "groups", "tier": 0 if n <= 4 else 1 if n <= 7 else 2, "key": None}


ROUND10_PARAMS.update(fractions_which=which10_params, fractions_wholeparts=wholeparts10_params, fractions_dec_pv=pv10_params,
                      fractions_dec_numline=numline10_params, fractions_intervals=intervals10_params, fractions_shade=shade10_params,
                      fractions_circled=circled10_params)
NO_CHOICES.update({"fractions_which", "fractions_wholeparts"})
ROUND10_RULES += [
    {"type": "fractions_which", "grades": "G3 G4 G5", "note": "round 10: circle the one (numerator or denominator, a digit's value, the decimal, the closer whole number)",
     "pattern": "|".join("(?:" + rx + ")" for rx, b in _W10)},
    {"type": "fractions_wholeparts", "grades": "G1", "note": "round 10: circle the parts of a whole", "pattern": WP10_PAT},
    {"type": "fractions_dec_pv", "grades": "G3 G4 G5", "note": "round 10: draw counters (teacher check) or write the digits in a place value chart", "pattern": PV10},
    {"type": "fractions_dec_numline", "grades": "G3 G4", "note": "round 10: draw arrows or mark and label points on a decimal line (teacher check)", "pattern": NL10.replace("(?: |$)", " ?")},
    {"type": "fractions_intervals", "grades": "G3", "note": "round 10: draw the marks of equal intervals (teacher check)", "pattern": IV10},
    {"type": "fractions_shade", "grades": "K G1 G4", "note": "round 10: draw a line to split a shape (teacher check), shade bars then convert, find an equivalent fraction", "pattern": "|".join("(?:" + rx + ")" for rx, b in SH10)},
    {"type": "fractions_circled", "grades": "G1", "note": "round 10: the unit fraction of circled groups", "pattern": CI10},
]


IW10_RULES = [
    (r"^There are (\d+) (halves|thirds|quarters|fifths|sixths|eighths|tenths) in 1 whole\. Find the \2 in (\d+) wholes\. \| \2$", {"ask": "there"}),
    (r"^[A-Z][a-z]+ has (\d+) cakes\. [A-Z][a-z]+ cuts each cake (in half|into (?:thirds|quarters|fifths|sixths))\. How many (?:halves|thirds|quarters|fifths|sixths) are there\? \|$", {"ask": "cut"}),
    (r"^\| (\d+) wholes\. Each whole is (\d+) parts\. Find how many parts\. \d+ × \d+ =$", {"ask": "parts"}),
    (r"^\| How many (halves|thirds|quarters|fifths|sixths|eighths|tenths) make one whole\?\[PIC\](?: \1)?$", {"ask": "one"}),
    (r"^\| Count the (halves|thirds|quarters|fifths|sixths|eighths|tenths) in 1 whole\. \[PIC\](?: \1)?$", {"ask": "one", "q": "count"}),
]
_IWD = {"halves": 2, "half": 2, "thirds": 3, "quarters": 4, "fifths": 5, "sixths": 6, "eighths": 8, "tenths": 10}


def inwholes10_params(text, answer, pic, P):
    for rx, base in IW10_RULES:
        m = re.match(rx, text)
        if not m:
            continue
        Q = dict(base, key=None)
        if base["ask"] == "one":
            d = _IWD[m.group(1)]
            Q["tier"] = 0 if d <= 4 else 1 if d <= 8 else 2
            return Q
        if base["ask"] == "there":
            t = int(m.group(1)) * int(m.group(3))
        elif base["ask"] == "cut":
            t = int(m.group(1)) * _IWD[m.group(2).split()[-1]]
        else:
            t = int(m.group(1)) * int(m.group(2))
        if t > 60:
            return {}
        Q["tier"] = 0 if t <= 12 else 1 if t <= 30 else 2
        return Q
    return {}


# lookbehind-free backreferences are not allowed in plain rules (the not_yet lookahead joins them): spell the words out
def _nobackref(rx):
    return rx.replace("in 1 whole\\. Find the \\2 in", "in 1 whole\\. Find the (?:halves|thirds|quarters|fifths|sixths|eighths|tenths) in").replace(" \\| \\2$", " \\| (?:halves|thirds|quarters|fifths|sixths|eighths|tenths)$").replace("(?: \\1)?", "(?: (?:halves|thirds|quarters|fifths|sixths|eighths|tenths))?")


ROUND10_PARAMS["fractions_inwholes"] = inwholes10_params
ROUND10_RULES.append({"type": "fractions_inwholes", "grades": "G3 G4 G5", "note": "round 10: how many halves (thirds ...) in some wholes",
                      "pattern": "|".join("(?:" + _nobackref(rx) + ")" for rx, b in IW10_RULES)})


# ---- round 10: fractions_tfrows (Circle True or False for each sentence)
_TF_F = r"\d+[ /]\d+"
_TF_D = r"\d[\d,]*(?:\.\d+)?"
_TF_W = r"\d (?:one|ones|tenths?|hundredths?|thousandths?)"
_TF_ROW = {
    "frac": rf"{_TF_F} (?:=|>|<|is greater than) {_TF_F}(?: \+ {_TF_F})*",
    "dec": rf"(?:\d+/\d+ = \d\.\d+|\d+\.\d+ = \d+\.\d+|\d+\.\d+ = {_TF_W}(?:(?:, | and ){_TF_W})*)",
    "pow": rf"{_TF_D} [×÷] 10[¹²³] = {_TF_D}",
    "divdec": rf"{_TF_D} ÷ 0\.\d+ = {_TF_D}",
    "subdec": rf"(?:1 (?:one|tenth|hundredth) = 1?0?0 (?:tenths|hundredths|thousandths)|\d\.\d+ − \d\.\d+ = \d\.\d+)",
}
TF10_PROMPT = r"(?:Circle True or False(?: for each one)?\.|True or false\? Circle\.)"
TF10 = {k: rf"^{TF10_PROMPT} \| (?:{row} True False ?){{2,3}}$" for k, row in _TF_ROW.items()}


def tfrows10_params(text, answer, pic, P):
    for kind, rx in TF10.items():
        if not re.match(rx, text):
            continue
        head, body = text.split(" | ", 1)
        rows = [x.strip() for x in body.split("True False") if x.strip()]
        q = "circle" if head.startswith("True or false") else "each" if "each one" in head else "tf"
        Q = {"kind": kind, "rows": len(rows), "q": q, "key": None}
        dps = [len(x.split(".")[1]) for x in re.findall(r"\d+\.\d+", body)]
        if kind == "frac":
            Q["tier"] = 1 if re.search(r"[ /]1000\b", body) else 0
        elif kind == "dec":
            words = [x for x in rows if re.search(r"[a-z]", x)]
            fr = any(re.match(r"^\d+/\d+ =", x) for x in rows)
            Q["mix"] = "zp" if words and not fr else "fz"
            if words:
                Q["tier"] = min(2, max(len(x.split(".")[1]) for x in re.findall(r"\d+\.\d+", words[0])) - 1)
            else:
                Q["tier"] = max(0, min(2, max(dps or [2]) - 2))
        elif kind == "pow":
            mul, div = "×" in body, "÷" in body
            Q["tier"] = 1 if mul and div else 0 if mul else 2
        elif kind == "divdec":
            Q["tier"] = 2 if re.search(r"÷ 0\.\d\d", body) else 1 if any(re.match(r"^\d+ ÷", x) for x in rows) else 0
        else:
            subs = [re.match(r"^(\d)\.(\d+) − (\d)\.(\d+)", x) for x in rows]
            subs = [m for m in subs if m]
            if not subs:
                return {}
            dp = max(len(m.group(2)) for m in subs)
            ex = any(any(int(a) < int(b) for a, b in zip(m.group(1) + m.group(2), m.group(3) + m.group(4))) for m in subs)
            Q["tier"] = 2 if dp >= 2 else 1 if ex else 0
        return Q
    return {}


ROUND10_PARAMS["fractions_tfrows"] = tfrows10_params
NO_CHOICES.add("fractions_tfrows")
ROUND10_RULES.append({"type": "fractions_tfrows", "grades": "G3 G4 G5", "note": "round 10: circle True or False for each sentence (fractions, decimals, powers of 10, divide and subtract decimals)",
                      "pattern": "|".join("(?:" + rx + ")" for rx in TF10.values())})


# ---- round 10 (part 3): fractions_which next / ivworth / gt, fractions_morewhole notc / howc (G1)
_W10B = [
    (r"^\| Count in tenths: (\d+\.\d), \d+\.\d, (\d+\.\d)\. What comes next\? Circle it\. a\) [\d.]+ b\) [\d.]+ c\) [\d.]+$", {"kind": "next", "letters": 1}),
    (r"^\| What comes after (\d+\.\d+)\? Circle it\. a\) [\d.]+ b\) [\d.]+ c\) [\d.]+$", {"kind": "next", "q": "after", "letters": 1}),
    (r"^A number line goes from (\d+) to \d+ in (\d+) equal intervals\. What is each interval worth\? Circle it\. \| a\) [\d.]+ b\) [\d.]+ c\) [\d.]+ d\) [\d.]+$", {"kind": "ivworth", "letters": 1}),
    (r"^Which is greater than (\d+)/(\d+)\? Circle\. \| a\) \d+/\d+ b\) \d+/\d+ c\) \d+/\d+ d\) \d+/\d+$", {"kind": "gt", "letters": 1}),
    (r"^\| Which is greater\? Circle\. (\d+)/(\d+) (\d+)/(\d+)$", {"kind": "gt", "q": "pair"}),
]


def which10b_params(text, answer, pic, P):
    for rx, base in _W10B:
        m = re.match(rx, text)
        if not m:
            continue
        Q = dict(base, key=None)
        k = base["kind"]
        if k == "next":
            last = m.group(2) if base.get("q") != "after" else m.group(1)
            dp = len(last.split(".")[1])
            Q["tier"] = 2 if dp == 2 else 1 if last.endswith("9") else 0
        elif k == "ivworth":
            n = int(m.group(2))
            Q["tier"] = 0 if n == 10 else 2 if n == 4 else 1
        elif k == "gt":
            if base.get("q") == "pair":
                a, b = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
                maxd = max(a[1], b[1])
                Q["tier"] = 0 if maxd == 100 and a[0] == b[0] else 1 if a[0] == b[0] else 2
            else:
                Q["tier"] = 0 if int(m.group(2)) == 10 else 1 if int(m.group(1)) == 1 else 2
        return Q
    return {}


_which10a = ROUND10_PARAMS["fractions_which"]
ROUND10_PARAMS["fractions_which"] = lambda text, answer, pic, P: _which10a(text, answer, pic, P) or which10b_params(text, answer, pic, P)
ROUND10_RULES.append({"type": "fractions_which", "grades": "G3 G4", "note": "round 10: circle what comes next, what each interval is worth, the greater fraction",
                      "pattern": "|".join("(?:" + rx + ")" for rx, b in _W10B)})

MW10 = [
    (r"^(\d) (quarters|parts) are shaded\. How much is not shaded\? Circle it\. \| a\) (one|two|three) (?:quarters?|half|whole) b\) (?:one|two|three) (?:quarters?|half|whole) c\) (?:one|two|three) (?:quarters?|half|whole)$", {"ask": "notc", "words": 1, "letters": 1}),
    (r"^How much is shaded\? Circle it\. \| one quarter two quarters one half one whole$", {"ask": "howc", "words": 1, "nch": 4, "tier": 0}),
]


def morewhole10_params(text, answer, pic, P):
    for rx, base in MW10:
        m = re.match(rx, text)
        if not m:
            continue
        Q = dict(base, key=None)
        if base["ask"] == "notc":
            k = int(m.group(1))
            if m.group(2) == "parts":
                Q["q"] = "parts"
            Q["tier"] = 0 if "half" in text and k == 1 and "quarter" not in text else 1 if k == 1 else 2
        return Q
    return {}


ROUND10_PARAMS["fractions_morewhole"] = morewhole10_params
ROUND10_RULES.append({"type": "fractions_morewhole", "grades": "G1", "note": "round 10: how much is (not) shaded? Circle the words",
                      "pattern": "|".join("(?:" + rx + ")" for rx, b in MW10)})


CA10_HINT = r"^\| (A unit fraction has 1 on top\. Circle the unit fractions\.|A non-unit fraction has more than 1 on top\. Circle them\.) (\d+/\d+(?: \d+/\d+){2,4})$"


def circleall10_params(text, answer, pic, P):
    m = re.match(CA10_HINT, text)
    if not m:
        return {}
    ds = [int(x.split("/")[1]) for x in m.group(2).split()]
    return {"kind": "ftype", "what": "unit" if m.group(1).startswith("A unit") else "nonunit", "hint": 1, "tier": 0 if max(ds) <= 4 else 1 if max(ds) <= 10 else 2, "key": None}


ROUND10_PARAMS["fractions_circleall"] = circleall10_params
ROUND10_RULES.append({"type": "fractions_circleall", "grades": "G3 G4", "note": "round 10: a unit (non-unit) fraction has ... on top: circle them", "pattern": CA10_HINT})


_W10C = [
    (r"^\| Is (\d+)\.(\d+) the same as \d+\.\d+\? Circle (it|Yes or No)\. Yes No$", {"kind": "same0"}),
    (r"^\| Is (\d+)/(\d+) (less|greater) than 1/2\?( Circle\.)? Yes No$", {"kind": "half"}),
    (r"^\| Circle a factor of (\d+)\. \d+ \d+ \d+ \d+$", {"kind": "factor"}),
    (r"^\| Circle a common factor of (\d+) and (\d+)\. \d+ \d+ \d+ \d+$", {"kind": "common"}),
    (r"^\| Circle the first common multiple of (\d+) and (\d+)\. \d+ \d+ \d+ \d+$", {"kind": "lcm"}),
    (r"^\| ([\d,]+) ([×÷]) (\d) = \? Circle\. [\d,]+ [\d,]+ [\d,]+$", {"kind": "calc"}),
    (r"^\| Which column is worth (0\.0*1)\? Ones Tenths Hundredths$", {"kind": "col"}),
    (r"^\| Wholes in (\d+)/(\d+)\? \d+ \d+ \d+$", {"kind": "wholes"}),
    (r"^\| Circle the (smallest|greatest)\. (\d+) \d+ \d+ \d+$", {"kind": "smallest"}),
    (r"^\| 10 (tenths|hundredths|thousandths) = 1 ___ [a-z]+ [a-z]+ [a-z]+$", {"kind": "exch", "q": "is"}),
]


def which10c_params(text, answer, pic, P):
    for rx, base in _W10C:
        m = re.match(rx, text)
        if not m:
            continue
        Q = dict(base, key=None)
        k = base["kind"]
        if k == "same0":
            sh = min(re.findall(r"\d+\.\d+", text), key=len)
            Q["tier"] = 2 if len(sh.split(".")[1]) >= 2 else 1 if len(sh.split(".")[0]) >= 2 else 0
            if m.group(3) == "Yes or No":
                Q["tail"] = "yn"
        elif k == "half":
            d = int(m.group(2))
            Q.update(rel=m.group(3), tier=0 if d <= 8 and d % 2 == 0 else 1 if d <= 9 else 2)
            if m.group(4):
                Q["tail"] = "circle"
        elif k == "factor":
            a = int(m.group(1))
            Q["tier"] = 0 if a <= 12 else 1 if a <= 30 else 2
        elif k == "common":
            b = max(int(m.group(1)), int(m.group(2)))
            Q["tier"] = 0 if b <= 10 else 1 if b <= 20 else 2
        elif k == "lcm":
            b = max(int(m.group(1)), int(m.group(2)))
            Q["tier"] = 0 if b <= 5 else 1 if b <= 8 else 2
        elif k == "calc":
            a, b = int(m.group(1).replace(",", "")), int(m.group(3))
            if m.group(2) == "×":
                Q.update(kind="mul", tier=2 if a >= 100 else 1 if b >= 6 else 0)
            else:
                Q.update(kind="div", tier=min(2, max(0, len(str(a // b)) - 2)))
        elif k == "col":
            Q["tier"] = len(m.group(1)) - 3
        elif k == "wholes":
            d = int(m.group(2))
            Q["tier"] = 0 if d <= 4 else 1 if d <= 8 else 2
        elif k == "smallest":
            Q["tier"] = min(2, max(0, len(m.group(2)) - 2))
            if m.group(1) == "greatest":
                Q["q"] = "greatest"
        elif k == "exch":
            Q["tier"] = {"tenths": 1, "hundredths": 2, "thousandths": 3}[m.group(1)]
        return Q
    return {}


_which10ab = ROUND10_PARAMS["fractions_which"]
ROUND10_PARAMS["fractions_which"] = lambda text, answer, pic, P: _which10ab(text, answer, pic, P) or which10c_params(text, answer, pic, P)
ROUND10_RULES.append({"type": "fractions_which", "grades": "G3 G4 G5", "note": "round 10: prerequisite circle-one (the same decimal, less than 1/2, a factor, the first common multiple, × and ÷ tens, the column, wholes, the smallest)",
                      "pattern": "|".join("(?:" + rx + ")" for rx, b in _W10C)})


# ---------------------------------------------------------------- the 22 Dec audit: the level by the idea, not by the size
# The size key put 2/5 + 1/5 on the level of 6/7 + 5/7, 2 3/5 + 5 on 1/2 + 1/3, 2/5 of 20 on 1/5 of 15 and "2/3 of a number
# is 18" on 1/3 of a number. When the lesson's own words (else its answer) give the numbers, the idea sets the level.
_FR22 = r"(?:(\d+) )?(\d+)/(\d+)"
_ADD22 = re.compile(r"(?<![\d/])" + _FR22 + r" ?([+−]) ?(?:" + _FR22 + r"|(\d+))(?![\d/])")


def _addsub22(s, Q):
    m = _ADD22.search(s)
    if not m or re.match(r" ?[+−] ?\d", s[m.end():]):
        return {}
    w1, n1, d1 = int(m.group(1) or 0), int(m.group(2)), int(m.group(3))
    add = m.group(4) == "+"
    if m.group(8):  # a mixed number and a whole number: the nearest level is the same denominator, no carry
        return dict(op=m.group(4), mix=1, rel="same", tier=7, key=None) if w1 else {}
    w2, n2, d2 = int(m.group(5) or 0), int(m.group(6)), int(m.group(7))
    f1, f2, one = n1 * d2, n2 * d1, d1 * d2
    rel = "same" if d1 == d2 else "tenhund" if {d1, d2} == {10, 100} else "related" if max(d1, d2) % min(d1, d2) == 0 else "any"
    if w1 or w2:
        if rel == "tenhund":
            rel = "related"
        tier = (8 if (f1 + f2 > one if add else f1 < f2) else 7) if rel == "same" else 9 if rel == "related" else 10
        return dict(op=m.group(4), mix=1, rel=rel, tier=tier, key=None)
    big = f1 + f2 > one if add else f1 > one
    tier = {"same": 1 + big, "related": 3 + big, "tenhund": 5, "any": 6}[rel]
    return dict(op=m.group(4), mix=0, rel=rel, tier=tier, key=None)


def idea_level(t, text, answer, pic, Q):
    s = text if _ADD22.search(text) else str(answer or "")
    if t == "fractions_addsub" and "form" not in Q:
        m = re.search(r"The whole is (\d+/\d+)\. One part is (\d+/\d+)", text)
        if m:
            return _addsub22(m.group(1) + " − " + m.group(2), Q)
        if text.startswith("Add three fractions."):  # the same denominator, more than 1
            return dict(op="+", mix=0, rel="same", tier=2, key=None)
        if re.search(r"= \d+/\d+ ×", text) or "(" in text:
            return {}
        return _addsub22(s, Q)
    if t == "fractions_of_amount":
        m = re.search(r"(?<![\d/])(\d+)/(\d+) of (\d[\d,]*)(?! ?[\d/])", text)
        two = re.findall(r"(?<![\d/])(\d+)/\d+ of \d", text)
        if m:
            a, b, n = int(m.group(1)), int(m.group(2)), int(m.group(3).replace(",", ""))
            if any(int(x) > 1 for x in two):  # "1/4 of 28 = [], 3/4 of 28 = []": the last step is the problem
                a = 2
            if a > 1:
                return dict(tier=5 if n <= 20 else 8 if n > 100 else 7 if Q.get("grade") == "G5" else 6, key=None)
            if n <= 100 or Q.get("grade") in ("G4", "G5"):
                return dict(tier=(0 if n <= 10 and b == 2 else 1 if b in (2, 4) else 2) if Q.get("grade") == "G1" else 2 if n <= 20 else 3 if Q.get("grade") == "G4" else 4, key=None)
    if t == "fractions_whole":
        m = re.search(r"(?<![\d/])(\d+)/(\d+) of (?:a number|an amount) is (\d+)", text)
        if m:
            a, b, n = (int(x) for x in m.groups())
            w = n * b // a
            return dict(tier=(6 if w > 100 else 4 if "bar model" in text else 5) if a > 1 else 3 if n * b > 20 and "bar model" not in text else 2, key=None)
    if t == "fractions_as_division" and re.search(r"decimal|Exchange", text):
        return dict(tier=4, key=None)
    if t == "fractions_div_whole":
        m = re.search(r"(?<![\d/])(\d+)/(\d+) ÷ (\d+)", text)
        if m:
            a, b, k = (int(x) for x in m.groups())
            return dict(tier=1 if a % k == 0 else 2 if a == 1 else 3, key=None)
    if t == "fractions_times_fraction":
        m = re.search(r"(?<![\d/ ])(\d+)/(\d+) × (\d+)/(\d+)", text)
        if m:
            a, b, c, d = (int(x) for x in m.groups())
            return dict(tier=1 if a == c == 1 else 3 if any(a * c % p == 0 and b * d % p == 0 for p in (2, 3, 5, 7)) else 2, key=None)
    if t == "fractions_times_whole" and re.search(r"Break apart the mixed number", text):
        return dict(order="xk", kind="mixed", tier=4, key=None)
    if t == "fractions_times_whole" and text.startswith("Write the answer as a mixed number"):
        return dict(order="xk", kind="non", tier=3, key=None)
    if t == "fractions_order":
        k = {}
        if "Start with the greatest" in text:
            k["dir"] = "down"
        if "Order 3/10, 1/5, 3/4." in text or "Order 2 1/5, 1 7/8, 4 3/4." in text:  # different denominators and numerators
            k.update(kind="rel", tier=4, key=None)
        return k
    return {}


_wording22 = wording


def wording(t, text, answer="", pic=(), P=None):
    Q = _wording22(t, text, answer, pic, P)
    Q.update(idea_level(t, text, answer, pic, dict(P or {}, **Q)))
    return Q
