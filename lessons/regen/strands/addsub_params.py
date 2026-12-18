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


def wording(t, text, answer=""):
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
        m = re.search(r"([+−]) (9|99|999|9,999)\. Round", first)
        if m:
            P.update(op=m.group(1), k=int(m.group(2).replace(",", "")))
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
    elif t == "addsub_tens":
        m = re.fullmatch(rf"Use base 10\. Work out {NUM} ([+−]) {NUM}\.", first)
        if m:
            P["lead"] = "Use base 10. Work out {a} " + m.group(1) + " {b}."
    return P
