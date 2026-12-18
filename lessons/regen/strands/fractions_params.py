"""The lesson's own form, as params for the Fractions, decimals and percentages types (lessons/regen/strands/fractions.js).

coverage_strands.params_for reads the shared wording (op, dir ...) and the size key; these are the round 3 params (18 Dec):
    form 'choices', nch   the lesson answers by lettered choices ("Circle the answer. | a) 3.8 b) 4.2 c) 3.2 d) 4.8"):
                          the same problem with 3 or 4 lettered choices (fractions.js toChoices); the size key is read from
                          the problem without its choices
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
