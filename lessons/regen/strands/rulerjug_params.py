"""The lesson's own wording and picture, as params for the Measurement picture types (lessons/regen/strands/rulerjug.js).

coverage_strands.params_for calls wording(type, text, answer, pic) for rj_*: text is the row text ("prompt | work"), pic the
numbers the lesson's picture shows (coverage_strands.pic_numbers: its SVG labels, in order). The picture's numbers give
the lesson's own scale style (Tim, L4: the regenerated picture copies it):
    rj_ruler   unit (cm | in | mm | cmmm: "[] cm and [] mm"), lab ('mm': the ruler is numbered 0, 10, 20 ... in mm), rn (the ruler's last number),
               kind ('line' for "the green line"), ask (of | bare | howlong | starts | notzero | count), near, mid, st
    rj_jug     style ('g4': numbers only at 500 and 1,000 mL), max (500 | 1000), every (the step between numbers), ask
    rj_scale   unit (g | kg), max (the dial's full turn), every
    rj_thermo  hi (the last number), every
Every lesson problem matched is a digit-box problem, so af = 'box' (the Same rung of the answer ladder; Easier = choices,
Harder = a writing line), and a ruler that starts part way keeps st = 1 on every rung.
"""
import re


def _nums(pic):
    return [float(x.replace(",", "")) for x in pic or () if re.fullmatch(r"[\d,]+(?:\.\d+)?", x)]


def _step(ns):
    ds = sorted({round(b - a, 6) for a, b in zip(ns, ns[1:]) if b > a})
    return ds[0] if ds else None


def wording(t, text, answer="", pic=()):
    ns = _nums(pic)
    P = {"af": "box"}
    if t == "rj_ruler":
        tail = text.split("|")[-1].strip().split()[-1] if text.split("|")[-1].strip() else ""
        unit = "cmmm" if re.search(r"\| cm and mm$", text) else "mm" if re.search(r"in millimeters", text) or tail == "mm" else "in" if tail in ("inches", "in") else "cm"
        P["unit"] = unit
        if unit == "mm" and ns and _step(ns) == 10:
            P["lab"] = "mm"
        if ns:
            P["rn"] = int(max(ns))  # the ruler's last number (not "n": tiers_for drops a param named n)
        if re.search(r"\bline\b", text.split("|")[0]):
            P["kind"] = "line"
        if re.search(r"starts at \d", text):
            P["ask"] = "starts"
        elif re.search(r"does not start at 0\. Count", text):
            P["ask"] = "count"
        elif re.search(r"does not start at 0", text):
            P["ask"] = "notzero"
        elif re.search(r"How long is", text):
            P["ask"] = "howlong"
        elif re.search(r"Find the length\.", text):
            P["ask"] = "bare"
        else:
            P["ask"] = "of"
        P["mid"] = 1 if P["ask"] in ("starts", "notzero", "count") else 0
        P["st"] = P["mid"]
        if re.search(r"to the nearest", text):
            P["near"] = 1
    elif t == "rj_jug":
        if "1,000 mL" in " ".join(pic or ()) or (ns and set(ns) <= {500.0, 1000.0} and len(ns) == 2) or re.search(r"Read the pitcher", text):
            P["style"] = "g4"
        else:
            P["max"] = 500 if ns and max(ns) <= 500 else 1000
            P["every"] = int(_step(ns) or 200)
        P["ask"] = "full" if re.search(r"when full", text) else "jug" if re.search(r"Read the pitcher\.", text) else "liquid"
    elif t == "rj_scale":
        st = _step(ns) or 100
        if re.search(r"\bkg\b", text):
            P["unit"] = "kg"
        else:
            P["every"] = int(st)
            P["max"] = int(max(ns) + st) if ns else 1000
    elif t == "rj_thermo":
        if ns:
            P["hi"] = int(max(ns))
            P["every"] = int(_step(ns) or 10)
    return P
