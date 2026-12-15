"""The lesson's own wording, as params for the Measurement types (lessons/regen/strands/measure.js) and the mean.

coverage_strands.params_for calls wording(type, text) for measure_* and stats_mean. Each type keeps the lesson's units,
question words and kind, and the size class of its own numbers (tier field s; af = 'box', the lesson's digit-box form, for
the answer-style ladder types), so Same stays the lesson problem's size and Easier / Harder step one tier from it.
    measure_convert   pairs [[from, to], ...], ask (convert | bare | complete | find | change | howmany), fr, s
    measure_join      pair [big, small], ask, and (False for "2 kg 300 g"), s
    measure_split     pair, ask, and, s, af
    measure_money     op (+ | − | change), ask (the | short), s, af
    measure_time24    dir (to24 | from24), k (am | pm | twelve), s, af
    measure_perimeter kind (rect | regular | side | width), unit, s
    measure_compare   pair [left unit, right unit] or money, ask (compare), s
    stats_mean        kind (mean | total), s

    wording(type, text) -> dict of params
"""
import re

UNIT = {"second": "s", "seconds": "s", "minute": "min", "minutes": "min", "hour": "h", "hours": "h", "day": "day", "days": "day",
        "week": "week", "weeks": "week", "month": "month", "months": "month", "year": "year", "years": "year",
        "mm": "mm", "cm": "cm", "m": "m", "km": "km", "g": "g", "kg": "kg", "mL": "mL", "L": "L", "dh": "dh", "QR": "QR",
        "millimeters": "mm", "centimeters": "cm", "meters": "m", "kilometers": "km", "grams": "g", "kilograms": "kg",
        "milliliters": "mL", "liters": "L", "dirhams": "dh", "riyals": "QR",
        "meter": "m", "centimeter": "cm", "millimeter": "mm", "inch": "inch", "inches": "inch", "foot": "ft", "feet": "ft",
        "yard": "yd", "yards": "yd", "ounce": "oz", "ounces": "oz", "pound": "lb", "pounds": "lb", "cup": "cup", "cups": "cup",
        "pint": "pt", "pints": "pt", "quart": "qt", "quarts": "qt", "gallon": "gal", "gallons": "gal"}
FACT = {("min", "s"): 60, ("h", "min"): 60, ("day", "h"): 24, ("week", "day"): 7, ("year", "month"): 12, ("year", "week"): 52,
        ("year", "day"): 365, ("cm", "mm"): 10, ("m", "cm"): 100, ("m", "mm"): 1000, ("km", "m"): 1000, ("kg", "g"): 1000,
        ("L", "mL"): 1000, ("QR", "dh"): 100, ("ft", "inch"): 12, ("yd", "ft"): 3, ("yd", "inch"): 36, ("lb", "oz"): 16,
        ("gal", "qt"): 4, ("gal", "pt"): 8, ("qt", "pt"): 2, ("pt", "cup"): 2, ("qt", "cup"): 4}
U = (r"(dh|seconds?|minutes?|hours?|days?|weeks?|months?|years?|mm|cm|m|km|g|kg|mL|L|inch(?:es)?|foot|feet|yards?|ounces?|pounds?"
     r"|cups?|pints?|quarts?|gallons?|meters?|centimeters?|millimeters?)\b")
N = r"(\d[\d,]*(?:\.\d+)?)"


def factor(a, b):
    return FACT.get((a, b)) or FACT.get((b, a))


def num(s):
    return float(s.replace(",", ""))


def conv_class(bign):
    """the measure_convert size class of a big-unit amount (CONV_SIZES): 2-5, 6-10, 11-20, 21-99, then 1 and 2 decimal places"""
    dp = len(str(bign).split(".")[1]) if "." in str(bign) and not float(bign).is_integer() else 0
    if dp:
        return 4 if dp == 1 else 5
    n = int(float(bign))
    return 0 if n <= 5 else 1 if n <= 10 else 2 if n <= 20 else 3


def money(s):
    m = re.fullmatch(r"QR (\d+) and (\d+) dh", s.strip())
    return int(m.group(1)) * 100 + int(m.group(2)) if m else None


def wording(t, text):
    ask, work = (text.split(" | ", 1) + [""])[:2]
    ask, work = ask.strip(), work.strip()
    if text.startswith("|"):
        # a warm-up: the question is in the work line ("| Complete. 1 week = days", "| How many cm are in 1 m? cm")
        body = text[1:].strip()
        m = re.match(r"(.*?[A-Za-z0-9][.?])(?:\s+(.*))?$", body)
        ask, work = (m.group(1).strip(), (m.group(2) or "").strip()) if m else ("", body)
    P = {}
    if t == "measure_convert":
        pairs, cls = [], 0
        for ln in re.finditer(rf"(?:(QR) )?{N}(?: {U})? = (?:(QR)|{U})", work):
            a = "QR" if ln.group(1) else UNIT.get(ln.group(3) or "", "")
            b = "QR" if ln.group(4) else UNIT.get(ln.group(5) or "", "")
            if not factor(a, b):
                continue
            pairs.append([a, b])
            n = num(ln.group(2))
            big = n if FACT.get((a, b)) else n / factor(a, b)
            cls = max(cls, conv_class(round(big, 3) if not float(big).is_integer() else int(big)))
        mk = re.search(r"How many dirhams make QR (\d+)", ask)
        if not pairs and mk:
            pairs, cls = [["QR", "dh"]], conv_class(int(mk.group(1)))
        if not pairs:
            m = re.search(rf"{N} {U} (?:to|in) (\w+)", ask) or re.search(rf"(\w+) (?:are )?in {N} {U}", ask)
            if m and re.match(r"\d", m.group(1)):
                a, b, n = UNIT.get(m.group(2)), UNIT.get(m.group(3)), num(m.group(1))
            elif m:
                a, b, n = UNIT.get(m.group(3)), UNIT.get(m.group(1)), num(m.group(2))
            if m and a and b and factor(a, b):
                pairs.append([a, b])
                big = n if FACT.get((a, b)) else n / factor(a, b)
                cls = conv_class(int(big) if float(big).is_integer() else round(big, 3))
        if pairs:
            P["pairs"] = pairs
        P["ask"] = ("none" if not ask else "units" if re.match(r"Convert [a-z]+ to [a-z]+\.", ask) else
                    "arein" if re.match(r"How many \w+ are in", ask) else "writehow" if re.match(r"Write how many", ask) else
                    "make" if re.match(r"How many dirhams make", ask) else
                    "convert" if re.match(r"Convert \d", ask) else "bare" if re.match(r"Convert\.", ask) else
                    "find" if re.match(r"Find the", ask) else "change" if re.match(r"Change", ask) else
                    "howmany" if re.match(r"How many", ask) else "complete")
        if not re.search(r"=", work):
            P["fr"] = "unit"
        P["s"] = cls
    elif t == "measure_join":
        m = re.search(r"QR (\d+) and (\d+) dh", text)
        if m:
            P["pair"] = ["QR", "dh"]
            a, b, f = int(m.group(1)), int(m.group(2)), 100
        else:
            m = re.search(rf"(\d+) {U}( and)? (\d[\d,]*) {U}", text)
            a, b = int(m.group(1)), int(m.group(4).replace(",", ""))
            P["pair"] = [UNIT[m.group(2)], UNIT[m.group(5)]]
            f = factor(*P["pair"])
            if not m.group(3):
                P["and"] = False
        P["ask"] = ("tounit" if re.match(r"Convert to", ask) else "bare" if re.match(r"Convert\.", ask) else "convert" if re.match(r"Convert", ask) else
                    "change" if re.match(r"Change", ask) else "howmany" if re.search(r"How many", ask) else "convert")
        zero = f >= 100 and b < f / 10
        P["s"] = 3 if a >= 10 else 2 if zero else 1 if a >= 4 else 0
    elif t == "measure_split":
        m = re.search(rf"(\d[\d,]*) (dh|{U[1:-3]}) = (QR|\[?\]?)", work) or re.search(rf"(\d[\d,]*) (dh|{U[1:-3]})", text)
        n, small = int(m.group(1).replace(",", "")), UNIT[m.group(2)]
        big = "QR" if small == "dh" else UNIT.get((re.search(rf"= {U} (?:and )?{U}$", work) or re.search(r"in (\w+) and", text) or re.search(r"to (\w+) and", text)).group(1), "")
        P["pair"] = [big, small]
        f = factor(big, small) or 1
        if re.search(rf"= {U} {U}$", work):
            P["and"] = False
        P["ask"] = ("bare" if re.match(r"Convert(?: to riyals and dirhams)?\.", ask) else "write" if re.match(r"Write", ask) else
                    "howmany" if re.match(r"How many", ask) else "change" if re.match(r"Change", ask) else "convert")
        a = n // f
        P["s"] = 2 if a >= 10 or (f >= 100 and n % f < f / 10) else 1 if a >= 4 else 0
        P["af"] = "box"
    elif t == "measure_money":
        ch = re.search(r"costs (QR \d+ and \d+ dh)\. You pay (?:with )?QR (\d+)\.", text)
        if ch:
            P["op"] = "change"
            price, pay = money(ch.group(1)), int(ch.group(2))
            P["s"] = 2 if pay >= 20 else 1 if price % 10 else 0
        else:
            m = re.search(r"(QR \d+ and \d+ dh) ([+−]) (QR \d+ and \d+ dh)", text)
            a, b, add = money(m.group(1)), money(m.group(3)), m.group(2) == "+"
            P["op"] = "+" if add else "−"
            x = (a % 100 + b % 100 >= 100) if add else (a % 100 < b % 100)
            P["s"] = 3 if x and max(a, b) >= 1000 else 2 if x else 1 if (a % 10 or b % 10) else 0
            if re.match(r"(Add|Subtract)\. QR", ask):
                P["ask"] = "short"
        P["af"] = "box"
    elif t == "measure_time24":
        m = re.search(r"Write (\d{1,2}):(\d\d) ([ap])\.m\. on the 24-hour clock", text)
        if m:
            P["dir"], h, pm = "to24", int(m.group(1)), m.group(3) == "p"
            P["k"] = "twelve" if h == 12 else "pm" if pm else "am"
        else:
            m = re.search(r"Write (\d\d):(\d\d) as a 12-hour time", text)
            P["dir"], H = "from24", int(m.group(1))
            P["k"] = "twelve" if H in (0, 12) else "pm" if H > 12 else "am"
        P["s"] = {"am": 0, "pm": 1, "twelve": 2}[P["k"]]
        P["af"] = "box"
    elif t == "measure_perimeter":
        u = re.search(r"\d+ (cm|m|mm|inches|feet)\b", text)
        if u and u.group(1) != "cm":
            P["unit"] = u.group(1)
        if re.match(r"A rectangle is", ask):
            P["kind"] = "rect"
            side = int(re.search(r"(\d+) \w+ long", ask).group(1))
        elif re.search(r"Find the width", ask):
            P["kind"] = "width"
            side = int(re.search(r"length is (\d+)", ask).group(1))
        elif re.search(r"Find the length of 1 side|How long is 1 side", ask):
            P["kind"] = "side"
            m = re.search(r"perimeter of (\d+)", ask)
            sides = {"triangle": 3, "square": 4, "pentagon": 5, "hexagon": 6, "octagon": 8}
            n = next((v for k, v in sides.items() if k in ask), 4)
            side = int(m.group(1)) // n
        else:
            P["kind"] = "regular"
            side = int(re.search(r"(?:Each side is|sides of) (\d+)", ask).group(1))
        P["s"] = 0 if side <= 5 else 1 if side <= 9 else 2 if side <= 15 else 3
    elif t == "measure_compare":
        if re.match(r"Compare\.", ask):
            P["ask"] = "compare"
        qd = re.findall(r"QR (\d+) and (\d+) dh", work)
        if len(qd) == 2:
            P["money"] = True
            (ra, da), (rb, db) = [(int(a), int(b)) for a, b in qd]
            P["s"] = 2 if ra != rb else 1 if (da * 10 == db or db * 10 == da) else 0
        else:
            m = re.fullmatch(rf"{N} {U} {N} {U}", work)
            x, a, y, b = num(m.group(1)), UNIT[m.group(2)], num(m.group(3)), UNIT[m.group(4)]
            P["pair"] = [a, b]
            if a == b:
                P["s"] = 0 if max(x, y) <= 10 else 1
            else:
                f = factor(a, b)
                bign, sm = (x, y) if FACT.get((a, b)) else (y, x)
                P["s"] = 3 if 0 < abs(sm - bign * f) < f else 2  # close amounts, or far apart
    elif t == "stats_mean":
        m = re.search(r"The mean of (\d+) numbers is (\d+)", text)
        if m:
            n, mm = int(m.group(1)), int(m.group(2))
            P["kind"] = "total"
            if re.search(r"their total", ask):
                P["ask"] = "their"
            P["s"] = 0 if n == 3 and mm <= 5 else 1 if n == 3 else 2 if n == 4 and mm <= 10 else 3 if n == 4 else 4
        else:
            xs = [int(x) for x in re.findall(r"\d+", ask)]
            n, mx = len(xs), max(xs) if xs else 0
            P["kind"] = "mean"
            if not work:
                P["fr"] = "bare"
            P["s"] = (0 if mx <= 10 else 1) if n <= 3 else (2 if mx <= 20 else 3) if n == 4 else 4
    return P
