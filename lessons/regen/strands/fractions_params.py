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
    return Q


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
CLAIM_TAIL = r"(?:,? because [^|]*?|\. [A-Z][^|]*?)?\.?”?\.?"
CLAIM_ASK = (r"(?: (?:Is \w+ (?:right|correct|finished)\?|Is the answer finished\?|Circle (?:True or False|Yes or No|yes or no|Agree or Disagree)\.|"
             r"Do you agree\?|True or false\?|Explain(?: why)?\.|Write the next number\.))+")
CLAIM_PATTERN = "^" + CLAIM_LEAD + "(" + CLAIM_SENT_RX + ")" + CLAIM_TAIL + CLAIM_ASK + r" \| (?:True False|Yes No|Agree Disagree)\b(?!.*(?:True False|Yes No).*(?:True False|Yes No))"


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
