"""The Addition and Subtraction types' own wording params (round 3, job 5b, 18 Dec), read by coverage_strands.params_for
like multdiv_params / measure_params: the lesson problem's operation, form, kind (a tier field, so Same keeps it) and its
own instruction as a template (params.lead: {a}, {b} ... are the regenerated problem's numbers, regen.js leadText), so
"Work out 754 + 66. How many exchanges?" regenerates as "Work out 638 + 85. How many exchanges?".

    wording(t, text, answer="") -> {op?, form?, k?, obj?, n?, style?, lead?}
"""
import re

MINUS = "−"
NUM = r"\d{1,3}(?:,\d{3})+|\d+"


def _first(text):
    bits = [b.replace("[PIC]", " ").strip() for b in text.split("|")]
    return re.sub(r"\s+", " ", bits[0] or (bits[1] if len(bits) > 1 else ""))


def _sign(s):
    a, b = re.search(r"\d \+ (?:\d|_)", s), re.search(r"\d − \d", s)
    return "+" if a and not b else MINUS if b and not a else None


def _tmpl(s, names):
    """the instruction with its numbers, in order, replaced by {names}; None when the count differs"""
    nums = re.findall(NUM, s)
    if len(nums) != len(names):
        return None
    it = iter(names)
    return re.sub(NUM, lambda m: "{" + next(it) + "}", s)


def _exch(a, b, op):
    n = c = 0
    for k in range(max(len(str(a)), len(str(b)))):
        x, y = a // 10 ** k % 10, b // 10 ** k % 10
        c = (1 if x + y + c >= 10 else 0) if op == "+" else (1 if x - c < y else 0)
        n += c
    return n


def _n(x):
    return int(x.replace(",", ""))


def calc_kind(a, op, b):
    """the kind of a calculation (the addsub_pick / addsub_exch tier field k): its size, and tens or ones only"""
    big, small = max(a, b), min(a, b)
    if op == "+" and a + b <= 10 or op == MINUS and a <= 10:
        return "w10"
    if op == "+" and a + b <= 20 or op == MINUS and a <= 20:
        return "w20"
    if big <= 99:
        return "2d1" if small < 10 else "2d10" if small % 10 == 0 else "2d2"
    D = len(str(big))
    if D >= 5:
        return "5d"
    if D == 4:
        return "4d"
    if small < 10:
        return "3d1"
    if small % 10 == 0 and small < 100:
        return "3d10"
    return "3d2" if small < 100 else "3d3"


TAKE_OBJ = r"counters|birds|frogs|children on the bus|balls|apples|cookies|cars"


def wording(t, text, answer="", svg=""):
    P, first = {}, _first(text)
    if t == "addsub_sentence":
        body = text.split(" | ", 1)[1] if " | " in text else ""
        if re.search(r"jumps", first):
            P["form"] = "jumps"
        elif MINUS in body:
            P["form"] = "take"
        elif re.match(r"= \+", body.strip()):
            P["form"] = "wf"
        elif re.search(r"= 10$", body.strip()):
            P["form"] = "ten"
        else:
            P["form"] = "add"
        m = re.match(r"(\d+) (red|counters) ?", first)
        if re.fullmatch(r"\d+ counters\. \d+ (?:are|is) taken away\. Write the subtraction\.", first):
            P["lead"] = "{a} counters. {b} {are} taken away. Write the subtraction."
        elif re.fullmatch(r"The parts are \d+ and \d+\. Write the number sentence\.", first):
            P["lead"] = "The parts are {a} and {b}. Write the number sentence."
        elif re.fullmatch(r"\d+ red (\w+)\. \d+ yellow \1\. How many \1 in all\?", first):
            P["lead"] = _tmpl(first, ["a", "b"])
        elif not re.search(r"\d", first):
            P["lead"] = first.replace("Count the green.", "Count the yellow.")  # the counters are red and yellow
    elif t == "addsub_cols":
        P.update(cols_params(text, answer, svg))
    elif t == "addsub_machine":
        P.update(machine_params(text, svg))
    elif t == "addsub_pk":
        P.update(pk_params(text, svg))
    elif t == "addsub_takenow":
        m = re.match(r"\d+ (" + TAKE_OBJ + r")\.", first)
        if m:
            P["obj"] = m.group(1)
        if first.startswith("First there were"):
            P["form"] = "first"
        elif re.search(r"\. Cross out \d+\. Count", first):
            P["form"] = "cross2"
        elif re.search(r"Cross out \d+ \w+\. Count", first):
            P["form"] = "cross"
        else:
            P["form"] = "sentence"
    elif t in ("addsub_exch", "addsub_pick"):
        ms = re.search(rf"({NUM}) ([+−]) ({NUM})", text)
        if ms:
            a, op, b = _n(ms.group(1)), ms.group(2), _n(ms.group(3))
            P["op"] = op
            P["k"] = calc_kind(a, op, b)
        if t == "addsub_pick":
            body = text.split(" | ", 1)[1] if " | " in text else text
            opts = re.findall(r"\b[a-d]\) ", body)
            pw = re.fullmatch(rf"Find (10|100|1,000|10,000) − ({NUM})\. Circle the answer\.", first)
            if pw:
                P["form"] = "from"  # Find 10,000 − 6,727: the complement of a power of 10
                P.pop("op", None)
                P["k"] = "comp" + str(len(pw.group(1).replace(",", "")))
            elif re.search(r"Which number is missing", text):
                P["form"] = "comp"
                P.pop("op", None)
                P["k"] = "comp" + str(len(re.findall(r"\d", text.split("=")[1].split(".")[0])))
            elif re.search(r"difference between", first):
                P["form"] = "diff"
                P["op"] = MINUS
                ds = [_n(x) for x in re.findall(NUM, first)]
                if len(ds) >= 2:
                    P["k"] = calc_kind(max(ds), MINUS, min(ds))
            P["style"] = "list" if opts else "circle"
            P["nc"] = len(opts) if opts else len(re.findall(NUM, body.split("?")[-1])) - (2 if re.search(rf"{NUM} [+−] {NUM}", body) else 0)
            P["nc"] = max(3, min(4, P["nc"]))
            if P.get("form") == "from":
                P["lead"] = _tmpl(first, ["w", "a"])
            elif P.get("form") == "comp":
                P["lead"] = _tmpl(first, ["a", "w"])
                if P["lead"]:
                    P["lead"] = P["lead"].replace("___", "[]")
            elif P.get("form") == "diff":
                P["lead"] = _tmpl(first, ["a", "b"])
            else:
                P["lead"] = _tmpl(first, ["a", "b"]) if re.search(rf"{NUM} [+−] {NUM}", first) else (first if not re.search(r"\d", first) else None)
        else:
            P["lead"] = _tmpl(first, ["a", "b"])
            if first.startswith("Circle how many exchanges"):
                P["lead"] = "Find {a} " + P["op"] + " {b}. How many exchanges?"  # boxes to write in, the answer first
        if not P.get("lead"):
            P.pop("lead", None)
    elif t == "addsub_doubleinv":
        if re.fullmatch(r"I double a number\. I get \d+\. Find the number\.", first):
            P["lead"] = "I double a number. I get {d}. Find the number."
    elif t == "addsub_same10":
        if text.count("is the same as") > 1:
            P["two"] = 1
    elif t == "addsub_units":
        m = re.search(r"\d+ (ones|tens|hundreds) ([+−]) \d+ \1", text)
        if m:
            P.update(u=m.group(1), op=m.group(2))
        if re.match(r"\| Add the tens\.", text):
            P["lead"] = "Add the tens."
    elif t == "addsub_nextten":
        P["form"] = "after" if "after" in first and "Find" not in first else "both" if first.startswith("Find the next 10") else "pick" if first.startswith("Circle") else "make"
    elif t == "addsub_pair":
        body = text.split(" | ", 1)[1] if " | " in text else ""
        m = re.match(r"(\d+) \+ (\d+) = (?:(\1 − \2)|(\2 \+ \1)|\d+ \+ \d+) =$", body)
        if m:
            a, b = int(m.group(1)), int(m.group(2))
            P["form"] = "pm" if m.group(3) else "swap" if m.group(4) else "two"
            a, b = max(a, b), min(a, b)
            ex = _exch(a, b, "+") + (_exch(a, b, MINUS) if P["form"] == "pm" else 0)
            P["k"] = ("2d10" if b % 10 == 0 else "2dx" if ex else "2d") if a < 100 else ("3dx" if ex else "3d")
        if not re.search(r"\d", first.replace("base 10", "")):
            P["lead"] = first
    elif t == "addsub_greater":
        P["form"] = "three" if "greatest" in first else "two"
        op = _sign(text)
        if op:
            P["op"] = op
    elif t == "addsub_adjust":
        m = re.search(r"([+−]) (9|99|999|9,999)\. (?:Round|Circle)", first)
        if m:
            P.update(op=m.group(1), k=int(m.group(2).replace(",", "")))
    elif t == "addsub_balance":
        m = re.search(rf"({NUM}) ([+−]) ({NUM}) = ", text)
        if m:
            P["op"] = m.group(2)  # "47 + 74 = 46 + []" stays an addition
    elif t == "addsub_numberline" and "number line" in first:
        m = re.search(r"(\d{3}) [+−] (\d0)\b", first)
        if m:
            P["unit"] = 10  # "Use the number line. Work out 560 + 90.": jumps of 10
    elif t == "addsub_estimate" and first.startswith("Circle the best estimate"):
        m = re.search(rf"({NUM}) ([+−]) ({NUM})", first)
        if m:
            D = len(m.group(1).replace(",", ""))
            P.update(op=m.group(2), D=D, u=1000 if D >= 4 else 100 if D == 3 else 10)
    elif t == "addsub_invpick":
        if "checks it" in first:
            P["ask"] = "checks"
    elif t == "addsub_pattern3":
        op = _sign(text)
        if op:
            P["op"] = op
    elif t == "check_addsub":
        if re.search(r"Circle Yes or No", text) and not re.search(r"True or False", text, re.I):
            P["ask"] = "yesno"  # "Max says: “17 + 5 = 21.” Circle Yes or No."
        ops = set(re.findall(r"\d ([+−]) \d", text))
        if len(ops) == 1:
            P["op"] = ops.pop()  # the lesson's own operation: "17 + 5 = 21" regenerates as an addition
        m = re.search(rf"({NUM}) ([+−]) ({NUM}) =", text)
        if m and 100 <= max(_n(m.group(1)), _n(m.group(3))) < 1000:  # its own exchange: 476 − 52 has none, 728 − 50 has one
            a, b = _n(m.group(1)), _n(m.group(3))
            P["k"] = "3dx" if _exch(a, b, m.group(2)) else "place" if len(str(b).strip("0")) == 1 else "3d"
    elif t == "addsub_tens":
        m = re.fullmatch(rf"Use base 10\. Work out {NUM} ([+−]) {NUM}\.", first)
        if m:
            P["lead"] = "Use base 10. Work out {a} " + m.group(1) + " {b}."
    elif t == "addsub_tiny":
        P.update(tiny_params(text))
    elif t == "addsub_digits":
        P.update(digits_params(text, answer, svg))
    elif t == "addsub_fill":
        P.update(fill_params(text))
    elif t == "addsub_xone":
        P.update(xone_params(text))
    elif t == "addsub_wp2":
        P.update(wp2_params(text, answer))
    elif t == "addsub_circleall":
        P.update(circleall_params(text, answer))
    elif t == "addsub_kparts":
        P.update(kparts_params(text, svg))
        m = re.search(r"whole is (\d+)|(\d+) is the whole", answer)
        if m:
            w = int(m.group(1) or m.group(2))
            P["lo"] = 2 if w <= 3 else 4 if w <= 5 else 6 if w <= 8 else 9  # the lesson's own whole (a tier field)
    return P


def tiny_params(text):
    """addsub_tiny (round 4): the statement's kind, the lesson's question (True / False or Yes / No), who speaks (Tiny
    stays Tiny), how many lines (rows) and the one operation; k for the "both sides" kind (a tier field, so Same keeps it)"""
    P, first = {}, _first(text)
    body = text.split(" | ", 1)[1] if " | " in text else ""
    nrows = max(len(re.findall(r"True False", body)), len(re.findall(r"Yes No", body)))
    if re.search(r"\bdouble \d+ is \d+", text, re.I):
        P["kind"] = "dbl"  # round 3: "Tiny says double 4 is 44."
    elif re.search(r"\b(?:1|10) (?:more|less) than [\d,]+ is [\d,]+", text):
        P["kind"] = "ml10"  # round 3: "10 more than 36 is 40."
        m = re.search(r"\b(1|10) (more|less) than ([\d,]+) is", text)
        P["k"] = "d1" if m.group(1) == "1" else "x100" if _n(m.group(3)) > 90 else "d10"
        P["op"] = "+" if m.group(2) == "more" else MINUS
    elif re.search(r"\d \+ \d = \d+, so [\d,]+ \+|If \d \+ \d = \d+, then [\d,]+ \+", text):
        P["kind"] = "so"  # round 3: "2 + 8 = 10, so 72 + 8 = 80." "If 3 + 1 = 4, then 30 + 10 = 400"
        m = re.search(r"(?:so|then) ([\d,]+) \+ ([\d,]+)", text)
        a, b = _n(m.group(1)), _n(m.group(2))
        P["k"] = "hund" if a % 100 == 0 and b % 100 == 0 else "tens" if a % 10 == 0 and b % 10 == 0 else "next"
    elif re.search(r"is about [\d,]+ True False|is a good estimate for", text):
        P["kind"] = "about"  # round 3: "4,821 + 3,109 is about 8,000." "So 2,000 is a good estimate for 7,151 − 5,957."
        m = re.search(rf"({NUM}) ([+−]) ({NUM}) is about|good estimate for ({NUM}) ([+−]) ({NUM})", text)
        A = m.group(1) or m.group(4)
        P["op"] = m.group(2) or m.group(5)
        if "good estimate" in text:
            P["form"] = "good"
        P["k"] = {2: "2d", 3: "3d", 4: "4d"}.get(len(A.replace(",", "")), "5d")
        P["ask"], P["who"] = "tf", "none"
        return P
    elif re.search(r"Check (?:it )?with (?:subtraction|addition)|Write an addition to check|[Ee]stimate(?: to check)?\.|Round to the nearest 10+ to check|says \d{1,3},\d{3} [+−] \d{1,3},\d{3} = [\d,]+\. Circle True or False", text) and re.search(rf"(?:{NUM}) [+−] (?:{NUM}) = (?:{NUM})", text):
        P["kind"] = "calc"  # round 3: check a whole calculation with the inverse or an estimate
        P["check"] = "inv" if re.search(r"Check (?:it )?with|addition to check", text) else "est" if re.search(r"[Ee]stimate|Round to the nearest", text) else None
        if P["check"] is None:
            del P["check"]
        m = re.search(rf"({NUM}) ([+−]) ({NUM}) = ({NUM})", text)
        D = len(m.group(1).replace(",", ""))
        P["k"] = {2: "2d", 3: "3d", 4: "4d"}.get(D, "5d")
        P["op"] = m.group(2)
        if not re.search(r"True or False", text):
            P["ask"] = "yesno"
    elif re.search(r"exchange", text):
        P["kind"] = "exch"
    elif re.search(r"Do they make", text):
        P["kind"] = "make"
    elif re.search(r"is a part\.|One part is", text):
        P["kind"] = "parts"
        if "One part is" in text:
            P["pform"] = "other"
    elif re.search(r"^\d+ \w+\. \d+ (?!is a part)[\w ]+\. \w+ says", text):
        P["kind"] = "story"
    elif re.search(rf"(?:{NUM}) [+−] (?:{NUM}) = (?:{NUM}) [+−] (?:{NUM})", text):
        P["kind"] = "two"
        m = re.search(rf"({NUM}) [+−] ({NUM}) = ({NUM}) [+−] ({NUM})", text)
        ns = [_n(x) for x in m.groups()]
        D = len(str(max(ns)))
        P["k"] = "c4" if D >= 4 else "c3" if D == 3 else "make10" if re.search(r"= 10 \+ \d\b", text) else "w20" if max(ns) <= 20 else "tens"
    elif re.search(rf"(?<![\d,] [+−] )\b(?:{NUM}) = (?:{NUM}) \+ (?:{NUM})", text):
        P["kind"] = "wf"
    else:
        P["kind"] = "eq"
    if nrows > 1:
        P["lines"] = nrows
    if re.search(r"True or False", text, re.I):
        P["ask"] = "tf"
    elif re.search(r"Yes or No|yes or no|Is \w+ (?:right|correct)\?|Yes No", text):
        P["ask"] = "yesno"
    who = re.match(r"(?:\d+ \w+\. \d+ [\w ]+\. )?(\w+) (says|writes|wrote)\b", first)
    P["who"] = "none" if not who else "tiny" if who.group(1) == "Tiny" else "name"
    if who and who.group(2) in ("writes", "wrote"):
        P["verb"] = "writes"
    ops = set(re.findall(r"\d ([+−]) \d", text))
    if P["kind"] == "story":
        ops = {"+"} if re.search(r"\d+ more\.", text) else {MINUS}
    if P["kind"] == "calc":
        return P
    if len(ops) == 1 and P["kind"] in ("eq", "exch", "story", "two"):
        P["op"] = ops.pop()
    if re.search(r"Are the two sides equal", text):
        P["lead"] = "Circle Yes or No. Are the two sides equal?"
    return P


def digits_params(text, answer, svg):
    """addsub_digits (round 4): the operation (the picture's sign), how many gaps (the picture's empty boxes) and, when the
    lesson's answer writes the whole calculation ("2 (214 + 256 = 470)"), its digits and exchanges (tier fields D, ex)"""
    P = {}
    op = re.findall(r">\s*([+−])\s*<", svg)
    if op:
        P["op"] = op[0]
    gaps = len(re.findall(r"<rect[^>]*\brx=", svg))
    if 1 <= gaps <= 3:
        P["miss"] = gaps
    ms = [m for m in re.finditer(rf"({NUM}) ([+−]) ({NUM}) = ({NUM})", answer) if _n(m.group(1)) >= 10]
    m = max(ms, key=lambda m: _n(m.group(1))) if ms else None  # the whole calculation, not "Ones: 2 + 3 = 5"
    if m:
        a, o, b = _n(m.group(1)), m.group(2), _n(m.group(3))
        P["D"], P["ex"] = len(str(max(a, _n(m.group(4))))), min(2, _exch(a, b, o))
    if re.match(r"What are the missing digits\?", text):
        P["lead"] = "What are the missing digits?"
    return P


def kparts_params(text, svg):
    """addsub_kparts (round 4): the lesson's picture (two hoops, two rows, a part-whole model), its kind of objects, a 0
    part, where the whole sits, numbers or objects in the parts, and its own words"""
    P, first = {}, _first(text)
    if re.search(r"whole is (at the bottom|on the side)|whole in the circle|counters in the whole", first):
        P["form"], P["ask"] = "model", "whole"
        P["orient"] = "bottom" if "bottom" in first else "side" if "side" in first else "top"
        if re.search(r"<text[^>]*>\s*\d+\s*</text>", svg):
            P["show"] = "numbers"
        elif re.search(r"bees|ant\b|dogs|cats", first):
            P["set"] = "animals"
        if "Draw counters" in first:
            P["draw"] = 1
        if "Write it." in first:
            P["lead"] = "The whole is at the bottom. Write it."
        return P
    P["form"] = "rows" if re.search(r"log|sky|pond|tree", first) else "hoops"
    P["set"] = ("log" if "log" in first else "sky" if "sky" in first else "fruit" if "fruit" in first else
                "animals" if re.search(r"dogs?|cats?|pets?", first) else "hoop" if "hoop" in first else "counters")
    if re.search(r"\b0 \w+ (are|is) out|not fruit|\b0\b", first):
        P["zero"] = 1
    if P["form"] == "rows":
        P["lead"] = first if "Find the parts" in first else first + " Find the parts and the whole."
    elif re.fullmatch(r"The children sort the fruit\.", first):
        P["lead"] = "The children sort the fruit. Find the parts and the whole."
    return P


PK_OBJ = {"apple": "apple", "bun": "cookie", "fish": "fish", "duck": "duck", "cookie": "cookie", "frog": "frog"}


def pk_params(text, svg):
    """addsub_pk (round 4): the PK form from its own words, the object, and the level from the whole (3 to 5, 6 to 8,
    9 or 10). The whole is the biggest number in the words and the cards, or the start and the more added together."""
    P, first = {}, _first(text)
    forms = [(r"^Draw an X on \d+", "xleft"), (r"^Draw \d+ more counters", "more"), (r"^Start with \d+\. Add", "start"),
             (r"yellow counters\. Circle how many were added", "added"), (r"empty circles", "taken"), (r"^Count all the counters", "all"),
             (r"Draw more \w+ to make", "tomake"), (r"^There (?:are|is) \d+ \w+\. Draw \d+ more", "objmore"),
             (r"[Cc]olor yellow counters to make|^Add yellow counters to make", "color"), (r"Draw an X on the ones taken away", "xtaken")]
    for rx, f in forms:
        if re.search(rx, first):
            P["form"] = f
            break
    m = re.search(r"\b(apple|bun|fish|duck|cookie|frog)s?\b", first)
    if m and P.get("form") in ("xleft", "tomake", "objmore"):
        P["obj"] = PK_OBJ[m.group(1)]
    nums = [int(x) for x in re.findall(r"\d+", first)]
    cards = [int(x) for x in re.findall(r"<text[^>]*>\s*(\d+)\s*</text>", svg or "")]
    if P.get("form") in ("start", "objmore") and len(nums) >= 2:
        w = nums[0] + nums[1]
    else:
        w = max(nums + [x for x in cards if x <= 10] + [0])
    if w:
        P["lo"] = 3 if w <= 5 else 6 if w <= 8 else 9
    return P


COLS_K = ["w5", "w10", "w20", "2d1", "10s", "2d10", "2d2", "3d1", "3d10", "3d2", "3d3", "4d", "5d"]


def cols_kind(a, op, b):
    if (a + b <= 5) if op == "+" else (a <= 5):
        return "w5"
    k = calc_kind(a, op, b)
    if k in ("2d10", "2d2") and (a % 10 == 0 or b % 10 == 0):
        return "10s" if a % 10 == 0 and b % 10 == 0 else "2d10"
    return k


def _svg_tokens(svg):
    out = [w for x in re.findall(r"<text[^>]*>([^<]*)</text>", svg or "") for w in x.split()]
    if out[-1:] == ["="] and out.count("=") == 1:
        out = out[:-1]  # the "=" drawn after the column (G5 Add and subtract integers): the column is before it
    return out[len(out) - out[::-1].index("="):] if "=" in out else out  # a sentence before the column: keep the column


def cols_params(text, answer, svg):
    """addsub_cols (round 4): the columns in the lesson picture (digits are drawn one by one, so each column's digits
    are split into two numbers whose answer is in the key), their signs, place headers, and the hardest kind"""
    P, toks = {}, _svg_tokens(svg)
    P["pv"] = 1 if any(x in ("T", "O", "H", "Th", "TTh") for x in toks) else 0
    toks = [x.replace(",", "") for x in toks if x not in ("T", "O", "H", "Th", "TTh", "=")]
    segs, cur, signs = [], [], []
    for x in toks:
        if x in ("+", MINUS):
            signs.append(x); segs.append(cur); cur = []
        else:
            cur.append(x)
    if cur and segs:
        if len(signs) == 1:
            segs[0] = segs[0] + cur
        # trailing digits after the last sign belong to that column (sign drawn between rows)
        else:
            segs[-1] = segs[-1] + cur
    ansn = [int(x.replace(",", "")) for x in re.findall(r"\d[\d,]*", answer)]
    kinds = []
    for seg, op in zip(segs, signs):
        best = None
        if len(seg) == 2 and all(len(x) > 1 for x in seg):
            cands = [(int(seg[0]), int(seg[1]))]
        else:
            dg = "".join(seg)
            cands = [(int(dg[:i]), int(dg[i:])) for i in range(len(dg) - 1, 0, -1) if dg.isdigit() and not (dg[i] == "0" and i < len(dg) - 1)]
        for a, b in sorted(cands, key=lambda c: -len(str(c[0]))):
            r = a + b if op == "+" else a - b
            if r >= 0 and r in ansn and len(str(a)) >= len(str(b)):
                best = (a, b)
                break
        if best:
            kinds.append(COLS_K.index(cols_kind(best[0], op, best[1])))
    P["cols"] = max(1, min(3, len(signs)))
    P["op"] = "mix" if len(set(signs)) > 1 else (signs[0] if signs else "+")
    if kinds:
        P["k"] = COLS_K[max(kinds)]
    return P


def machine_params(text, svg):
    """addsub_machine (round 4): out (what comes out), in (what went in) or steps; the rule's sign and size; across a
    hundred when a tens rule changes the hundreds"""
    P, first = {}, _first(text)
    toks = [w for x in re.findall(r"<text[^>]*>([^<]*)</text>", svg or "") for w in x.split()]
    rules = [(toks[i], int(toks[i + 1].replace(",", ""))) for i in range(len(toks) - 1) if toks[i] in ("+", MINUS) and re.fullmatch(r"[\d,]+", toks[i + 1])]
    P["form"] = "in" if "went in" in first else "steps" if len(rules) > 1 else "out"
    if rules:
        P["op"] = rules[0][0]
        m = re.match(r"([\d,]+)", first)
        a = int(m.group(1).replace(",", "")) if m else 0
        if P["form"] == "in":
            a = a - rules[0][1] if rules[0][0] == "+" else a + rules[0][1]
        cross, cur = False, a
        for op, k in rules:
            pl = 100 if k >= 100 else 10 if k >= 10 else 1
            d, mm = cur // pl % 10, k // pl
            cross = cross or (d + mm >= 10 if op == "+" else d < mm)
            cur = cur + k if op == "+" else cur - k
        if cross:
            P["k"] = "x"
        elif P["form"] == "steps":
            P["k"] = [1, 10, 100][min(2, len(rules) - 1)]
        else:
            P["k"] = 100 if rules[0][1] >= 100 else 10 if rules[0][1] >= 10 else 1
    return P


UNITS = ["ones", "tens", "hundreds", "thousands"]
UNIT1 = ["one", "ten", "hundred", "thousand"]


def _ui(w):
    return UNITS.index(w) if w in UNITS else UNIT1.index(w)


def _wk(n):
    return "w5" if n <= 5 else "w10" if n <= 10 else "w20"


def fill_params(text):
    """addsub_fill (round 3, regen-80): the form (swap, diff, jumps, sides, more10, bridge, unit, has, regroup, seq), the
    lesson's own way of asking, and its own level (the tier field k), so Same is the lesson's level"""
    m = re.search(r"(Find|What is) ([\d,]+) (more|less) than ([\d,]+)[.?]$", text)
    if m:
        A, B = _n(m.group(2)), _n(m.group(4))
        P = {"form": "nmore", "k": {2: "2d", 3: "3d"}.get(len(str(B)), "4d")}
        if m.group(1) == "What is":
            P["ask"] = "what"
        if m.group(3) == "less":
            P["op"] = MINUS
        P["u"] = 100 if A % 100 == 0 and B >= 100 else 50 if A % 50 == 0 and B >= 100 else 10
        if B >= 100 and B % 100 == 0:
            P["round"] = 1
        return P
    P, first = {}, _first(text)
    m = re.match(r"(\d+) \+ (\d+) = (\d+)\. Swap the parts", text)
    if m:
        w = int(m.group(3))
        return dict(form="swap", k="w3" if w <= 4 else _wk(w))
    m = re.search(r"The difference between (\d+) and (\d+) is", text)
    if m and first == "Find the difference.":
        return dict(form="diff", k=_wk(int(m.group(1))))
    m = re.search(r"(Count|Draw) the jumps from (\d+) (?:back )?to (\d+)", text)
    if m:
        P = dict(form="jumps", k=_wk(int(m.group(2))))
        if m.group(1) == "Draw":
            P["draw"] = 1
        return P
    m = re.search(r"Make both sides the same\. \| (\d+) \+ (\d+) = (\d+) \+", text)
    if m:
        s0 = int(m.group(1)) + int(m.group(2))
        return dict(form="sides", k="w10" if s0 <= 10 else "w20" if s0 <= 20 else "2d")
    m = re.findall(r"\b(1|10|100) (?:more|less) than (?:([\d,]+) is|is ([\d,]+))", text)
    if first == "Complete the sentences." and m:
        d = m[0][0]
        nums = [_n(x[1] or x[2]) for x in m]
        P = dict(form="more10", k="d1" if d == "1" else "d100" if d == "100" else "x100" if max(nums) > 90 else "d10")
        if len(m) == 4:
            P["lines"] = 4
        return P
    m = re.match(r"Find ([\d,]+) \+ (\d)\. \|", text)
    if m:
        a = _n(m.group(1))
        return dict(form="bridge", k="teen" if a < 10 else "2d" if a < 100 else "3d")
    m = re.search(r"How many (\w+) make 1 (\w+)\?", text)
    if m:
        return dict(form="unit", ask="how", k=_ui(m.group(1)))
    m = re.search(r"\b1 (ten|hundred|thousand) = (ones|tens|hundreds)\b", text)
    if m:
        return dict(form="unit", ask="eq", k=_ui(m.group(2)))
    m = re.match(r"\| ([\d,]+) = (tens|hundreds)$", text)
    if m:
        v = _n(m.group(1))
        return dict(form="unit", ask="num", k=2 if m.group(2) == "hundreds" else 0 if v < 100 else 1)
    m = re.search(r"([\d,]+) has (ones|tens|hundreds)\b", text) or re.search(r"Write how many (ones|tens|hundreds) are in ([\d,]+)", text)
    if m:
        num, place = (m.group(1), m.group(2)) if m.group(1)[0].isdigit() else (m.group(2), m.group(1))
        P = dict(form="has", place=place, k="teen" if 11 <= _n(num) <= 19 else str(len(str(_n(num)))) + "d")
        if "[PIC]" in text:
            P["pic"] = 1
        if text.startswith("| Write how many"):
            P["ask"] = "write"
        return P
    m = re.search(r"(\d+) (ones|tens|hundreds) (is 1 \w+ and|= \w+ and|= \w+ \+)", text)
    if m:
        return dict(form="regroup", ask="and" if m.group(3).startswith("is") else "plus" if "+" in m.group(3) else "two", k=_ui(m.group(2)))
    m = re.search(r"Count (back|on|in 10s)(?: in (tens|10s))?(?: from \d+)?[.:] ([\d, ]+\d)", text)
    if m:
        nums = [_n(x) for x in m.group(3).split(", ")]
        st = abs(nums[1] - nums[0])
        P = dict(form="seq", dir="back" if nums[1] < nums[0] else "on")
        top = max(nums) + (st if P["dir"] == "on" else 0)
        cross = (nums[-1] // 100) != ((nums[-1] + (st if P["dir"] == "on" else -st)) // 100)
        P["k"] = ("1w5" if top <= 5 else "1w10" if top <= 10 else "1w20") if st == 1 else "100" if st == 100 else "10x" if cross else "10"
        if "Circle the next number" in text:
            P["circle"] = 1
        return P
    return P


def circleall_params(text, answer):
    """addsub_circleall (round 3, regen-80): the kind (from the lesson's question), its one operation, how many cards are
    right in the lesson (the lesson's answer) and the size (tier field D)"""
    first = _first(text)
    body = text.split(" | ", 1)[1] if " | " in text else ""
    N1 = rf"(?:{NUM})"
    cards = [m.group(0) for m in re.finditer(rf"{N1}(?: [+−] {N1})+(?: = {N1})?", body)]
    kinds = [("cross a 10", "cross10"), ("cross a hundred", "cross100"), ("need no exchange", "noexch"), ("only the tens digit", "tensonly"),
             ("that are true", "true"), ("make ", "make"), ("equal to", "eq"), ("that are (?:greater|less) than", "gt"), ("an answer greater than", "cmp")]
    kind = next(k for w, k in kinds if re.search(w, first))
    P = dict(kind=kind)
    letters = re.findall(r"\b([a-d])\)", answer.split(".")[0])
    right = len(letters) if letters else len(re.split(r", | and ", answer.split(". ")[0]))
    if right == 3:
        P["right"] = 3
    ops = set(re.findall(r" ([+−]) ", " ".join(cards)))
    if kind == "cmp":
        ops = set(re.findall(r" ([+−]) ", first))
    if len(ops) == 1:
        P["op"] = ops.pop()
    firsts = [len(str(_n(c.split(" ")[0]))) for c in cards] or [2]
    if kind == "make":
        N = _n(re.search(rf"make ((?:{NUM}))", first).group(1))
        P["D"] = 1 if N <= 10 else 2 if N <= 20 else 3
    elif kind == "eq":
        N = _n(re.search(rf"equal to ((?:{NUM}))", first).group(1))
        P["D"] = 4 if N >= 100 else 3 if cards and cards[0].count("+") == 2 else 2
    elif kind == "gt":
        m = re.search(rf"(greater|less) than ((?:{NUM}))", first)
        P["D"] = len(str(_n(m.group(2))))
        if m.group(1) == "less":
            P["dir"] = "less"
    elif kind == "cmp":
        P["D"] = len(str(_n(re.search(rf"greater than ((?:{NUM}))", first).group(1))))
        if first.startswith("Circle all with"):
            P["short"] = 1
    else:
        P["D"] = max(firsts)
    return P


def wp2_params(text, answer):
    """addsub_wp2 (round 3, regen-80): two-step word problems. The kind from the story's shape, the operations in
    order, the lesson's working lines (frame), steps of ones/tens/hundreds (u), round numbers, money, a place, and
    the size (k) from the largest number in the story and the answer."""
    P = {}
    story, _, body = text.partition(" | ")
    body = body.strip()
    nums = [int(x.replace(",", "")) for x in re.findall(NUM, story)]
    s = story
    if re.search(r"\b(?:QR|dh|riyals)\b", s):
        P["money"] = 1
    if re.search(r"Two numbers have a total of|The rest are|\d+ are (?:girls|boys|adults|children)\. Find how many more", s):
        P["kind"] = "diff"
        if not s.startswith("Two numbers"):
            P["ctx"] = "people"
    elif re.search(r"my number|from a number\. \w+ gets|to a number\. \w+ gets", s):
        P["kind"] = "think"
        m = re.search(r"I (add|subtract) [\d,]+ (?:to|from) my number|([\d,]+) (more|less) than my number|(adds|subtracts) [\d,]+ (?:to|from) a number", s)
        P["form"] = {"subtract": "sub"}.get(m.group(1), m.group(1)) or m.group(3) or m.group(4)
        if m.group(2) and int(m.group(2).replace(",", "")) <= 2:
            P["small"] = 1
    elif re.search(r"^(\w+) has (?:QR )?\d+[^.]*\. \w+ has (?:QR )?\d+ more (?:\w+ )?than \1\. \w+ has (?:QR )?\d+ (?:less|fewer \w+) than \1\.", s):
        P["kind"] = "cmp2"
        dd = re.findall(r"has (?:QR )?(\d+) (?:more|less|fewer)", s)
        if len(set(dd)) == 1 and dd[0] in ("10", "100"):
            P["d"] = int(dd[0])
    elif re.search(r"has \d+ (?:less|more) than \w+\. \w+ has \d+ (?:more|less) than \w+\.", s):
        P["kind"], P["ctx"] = "chain", "cmp"
        w = re.findall(r"has \d+ (less|more) than", s)
        P["ops"] = "".join("+" if x == "more" else MINUS for x in w[:2])
    elif re.search(r"\bneeds \d+", s):
        P["kind"] = "need"
    elif re.search(r"^(\w+) has \d+ \w+\. \1 has \d+ more than (\w+)\. How many", s):
        P["kind"], P["ask"], P["frame"] = "cmp1", "start", "labels"
    elif re.search(r"^\w+ has \d+ \w+\. \w+ has \d+ \w+\. (?:How many (?:more|fewer) does|Find the difference)", s):
        P["kind"], P["ask"] = "cmp1", "diff"
        if "How many fewer" in s:
            P["op"] = MINUS
        if "Find the difference" in s:
            P["find"] = 1
        dif, has = "The difference between" in body, re.search(r"(?:more|fewer) than", body)
        P["_f"] = "both" if dif and has else "diff" if dif else "has" if has else "short"
    elif re.search(r"^\w+ has \d+ \w+\. \w+ has \d+ (?:more|fewer)(?: than \w+)?\. Find how many \w+ has\.", s):
        P["kind"], P["ask"] = "cmp1", "res"
        P["op"] = MINUS if "fewer" in s else "+"
        if not re.search(r"(?:more|fewer) than", s):
            P["short"] = 1
        if int(re.findall(r"\d+", s)[1]) <= 2:
            P["small"] = 1
    elif re.search(r"(?:more|fewer|less)(?: \w+)? than |visit the museum|\d+ (?:\w+ )?(?:more|fewer)\.|\d+ (?:\w+ )?less\.|more than that", s) and not re.search(r"\bThen\b", s):
        P["kind"] = "cmp"
        P["op"] = MINUS if re.search(r"\b(?:fewer|less)\b", s) else "+"
        if re.search(r"on Monday\. On Tuesday|Tuesday \d+ fewer|visit the museum on Monday", s):
            P["days"] = 1
    elif re.search(r"\d+ \w+(?: \w+)?, \d+ \w+(?: \w+)? and \d+ \w+|\d+ red \w+ and \d+ blue \w+\. Then|\d+ red and \d+ yellow|3 matches|packs \d+\. B packs", s):
        P["kind"] = "three"
    else:
        P["kind"] = "chain"
        steps = re.findall(r"(gets|buys|bakes|gives? (?:her )?\d+ more|pours in|more|eats|gives|sells|spends|lent|lost|pop|uses|reads|buys a)", s)
        signs = []
        for sent in re.split(r"(?<=[.?]) ", s)[1:]:
            if re.search(r"\?|^Find|^Write|^\d\.", sent):
                continue
            if re.search(r"\b(?:gets|bakes|pours in|more cakes|gives her \d+ more|buys \d+ books)\b", sent):
                signs.append("+")
            elif re.search(r"\b(?:eats|gives|sells|spends|lent|lost|pops?|uses|reads|buys a)\b|\bin the morning\b", sent):
                signs.append(MINUS)
        if re.search(r" on Monday and \d+ \w+ on Tuesday| \d+ on Monday and \d+ on Tuesday", s):
            P["sold"] = 1
        elif re.search(r"in the morning and \d+ in the afternoon", s):
            P["ops"] = MINUS + MINUS
        elif len(signs) == 2:
            P["ops"] = "".join(signs)
        elif re.search(r"reads \d+ pages, then \d+ pages", s):
            P["ops"] = MINUS + MINUS
        if re.search(r"fewer \w+ \w+ than \w+ and \w+ together", s):
            P["ops"] = "+" + MINUS
        if re.match(r"(?:A|The) (?:shop|school|farm|library|bakery)", s):
            P["place"] = 1
        give = [int(x.replace(",", "")) for x in re.findall(NUM, s)]
        if len(give) >= 3 and not P.get("sold"):
            a, b = give[1], give[2]
            if a <= 2 and b <= 2 and max(nums) <= 20:
                P["small"] = 1
            for u in (100, 10, 1):
                if a % u == 0 and b % u == 0 and a // u <= 9 and b // u <= 9 and give[0] >= (10 if u == 1 else u) and (u == 1 or give[0] % u) and max(nums) > 20:
                    P["u"] = u
                    break
    vals = [int(x.replace(",", "")) for x in re.findall(NUM, story)]
    if vals and "u" not in P:
        for rd in (100, 10):
            if all(v % rd == 0 for v in vals if v > 9) and len([v for v in vals if v > 9]) >= 2 and all(v > 9 for v in vals[:2]):
                P["round"] = rd
                break
    # the size: the largest number in the story or found on the way (not the final total of a "more than" story)
    big = max(nums) if nums else 0
    if P["kind"] == "three" and len(nums) >= 3:
        big = max(big, nums[-3] + nums[-2] + nums[-1])
    elif P["kind"] == "cmp" and len(nums) >= 2:
        a, d = nums[-2], nums[-1]
        big = max(big, a + d if P.get("op") == "+" else a)
    elif P["kind"] == "chain" and len(nums) >= 3 and P.get("ops"):
        v = nums[0]
        for o, x in zip(P["ops"], nums[1:3]):
            v = v + x if o == "+" else v - x
            big = max(big, v)
    P["k"] = "w10" if big <= 10 else "w20" if big <= 20 else "2d" if big <= 99 else "3d" if big <= 999 else "4d" if big <= 9999 else "5d"
    if not body or re.fullmatch(r"(?:[a-z ]+|QR|\w+ left|in all)", body):
        P["frame"] = "none"
    elif re.fullmatch(r"\d+ − =", body):
        P["frame"] = "none"
    elif re.search(r" = [A-Za-z]| =$|^\w+: Total:$", body) and not re.search(r"\d+ [+−] \d+ =", body):
        P["frame"] = "labels"
    elif re.fullmatch(r"\d+ − =", body):
        P["frame"] = "none"
    else:
        P["frame"] = "steps"
    if P["kind"] == "diff":
        P["frame"] = "labels"
    if P["kind"] == "think":
        P["frame"] = "eq" if re.search(r"^\[?\]? ?[+−] [\d,]+ = [\d,]+$|^[+−] [\d,]+ = [\d,]+$", body) else "labels" if body.startswith("Start:") else "none"
        nums2 = [int(x.replace(",", "")) for x in re.findall(NUM, s)]
        if len(nums2) >= 2:
            a, b = nums2[-2], nums2[-1]
            x = b - a if P["form"] in ("add", "more", "adds") else b + a
            big = max(a, b, x)
            P["k"] = "w10" if big <= 10 else "w20" if big <= 20 else "2d" if big <= 99 else "3d" if big <= 999 else "4d" if big <= 9999 else "5d"
    if P["kind"] == "cmp1":
        if P["ask"] == "start":
            P["frame"] = "labels"
        elif P["ask"] == "diff":
            P["frame"] = P["_f"]
        else:
            P["frame"] = "steps" if re.search(r"\d+ [+−] \d+ =", body) else "none"
        P.pop("_f", None)
        if P["k"] == "w10" and big <= 5:
            P["k"] = "w5"
    return P


def xone_params(text):
    """addsub_xone (round 3, regen-80): which card has the exchange, how many exchanges, a claim about exchanges, does it
    need one; the operation, the number of cards and the digits (D)."""
    P = {}
    nums = [int(x.replace(",", "")) for x in re.findall(NUM, text)]
    big = max([x for x in nums if x > 2] or [100])
    P["D"] = max(2, min(4, len(str(big))))
    if MINUS in text:
        P["op"] = MINUS
    if text.startswith("Which"):
        P["form"] = "which"
        P["cond"] = "two" if "2 exchanges" in text else "ones" if re.search(r"in the ones|Look at the ones", text) else "none" if "no exchange" in text else "tens"
        body = text.split(" | ", 1)[1] if " | " in text else ""
        P["n"] = max(2, len(re.findall(rf"(?:{NUM}) [+−] (?:{NUM})", body)) - (1 if re.search(r"= *$", body) else 0))
        if re.search(r"\ba\) ", body):
            P["letters"] = 1
        if "Circle it." in text:
            P["it"] = 1
    elif text.startswith("How many exchanges"):
        P["form"] = "count"
    elif re.search(r"^Does .* need an exchange", text):
        P["form"] = "need"
        if re.search(r"\| yes no", text):
            P["lower"] = 1
    else:
        P["form"] = "claim"
        P["claim"] = "onesonly" if "only has an exchange in the ones" in text else "notens" if "no exchange in the tens" in text else "one"
        if text.startswith("True or false?"):
            P["who"] = "none"
    return P
