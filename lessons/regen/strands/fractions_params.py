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

CHOICES = re.compile(r"\ba\) (.+?) b\) (.+?)(?: c\) (.+?))?(?: d\) (.+?))?\s*$")


# the types that answer with words or letters of their own (their build makes the choices): never the number choices form
NO_CHOICES = {"fractions_equal_shape"}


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
