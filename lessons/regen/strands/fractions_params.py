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
    if m:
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
