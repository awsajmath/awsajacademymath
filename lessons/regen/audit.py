"""Match audit of coverage.py (report first, Tim 4 Dec): for every CPV lesson problem the rules match to a
generator, make one regenerated problem and compare it with the original:

- type:    is it the same skill? (WRONG lists the signs of a wrong match, written after reading all the matched
           problems by hand; the rule that matched is reported with each one)
- range:   is the regenerated number in the same band as the original's (1 to 5, 6 to 10, 11 to 20, 21 to 99,
           then by number of digits)?
- picture: does one have a picture and the other not?
- wording: does the original ask to choose (circle, point, a b c) or ask two things, where the regenerated
           problem asks one thing and is written in boxes? (A problem coverage.py gives params.form 'circle'
           is circled in place too, so it does not count as "choose".)

    python3 lessons/regen/audit.py [--json OUT.json] [--md OUT.md] [--section before|after]
"""
import argparse, json, re, subprocess, sys
from collections import Counter, defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import coverage as C  # noqa: E402

PART = {"prereq": "Check", "ido": "I Do", "wedo": "We Do", "youdo": "You Do", "exit": "Exit ticket"}

# Signs of a wrong match, by the type the rules gave: (pattern on the problem text, what the problem really is).
WRONG = {
    "count": [
        (r"each field|inside|outside|on the log|in the pool|other field|could each|hiding|The whole is|Count the whole|"
         r"Circle the whole|Count each part|each tray|Count 5 and 5|other wing|in and out|\d+ here, \d+ there|How many blue make", "part-whole or number bonds, not counting"),
        (r"Do not count|Show how many|Circle how many (dots|candles)|Subitis", "subitizing (see at a glance), not counting"),
        (r" gets \d+", "addition story, not counting"),
        (r"now\?|swims away|drives away|taken away|take 1 out", "take-away story, not counting"),
        (r"Find zero", "find zero (the empty set), not counting"),
        (r"tens\?|full tens|groups of ten|Count the tens|in the ten\b|ones in|how many tens|ones make|tens and \d+ is", "tens (place value), not counting objects"),
        (r"empty spaces|Count the gaps", "count the empty spaces (bonds to 10), not counting objects"),
        (r"jumps|intervals", "number line jumps or intervals, not counting objects"),
        (r"not circled", "count the rest (subtraction), not counting"),
        (r"Circle the words?\b", "number words or comparison words, not counting"),
        (r"Write the numbers\.", "count back (a sequence), not counting"),
        (r"could \w+ have|Jar B|more than \d+ cubes", "reasoning (more than, fewer than), not counting"),
        (r"in (2|3|5|10)s\b", "counting in steps (skip counting), not counting objects"),
        (r"on each plate", "equal groups, not counting"),
        (r"How many \w+\? How many dots|1\. Count .* 2\. Find|Count the cars\. Count the counters", "two counts to match, not one count"),
        (r"points for each", "word problem (groups of 10), not counting"),
        (r"\d+ = (10|20) \+", "break apart, not counting"),
        (r"greatest first", "order numbers, not counting"),
    ],
    "sequence": [
        (r"Count only", "count objects of one color, not a number track (the rule 'Count on' matched 'Count only')"),
        (r"Count on \d+\.", "count on a number of steps (addition), not a number track"),
        (r"How many (cubes|crabs|pencils)", "count objects, not a number track"),
        (r"10 \+ = \d+", "missing addend (10 + ? = 15), not a number track"),
        (r"What number is shown|\d+ hundreds =", "place value (hundreds), not a number track"),
        (r"Find .* on the number track|Circle the number \d", "find a number, not a number track"),
        (r"does not belong|in both counts|What do you see", "reasoning, not a number track"),
        (r"interval|÷", "number line: work out what each interval is worth"),
        (r"What comes after ten thousands", "place value names, not a number track"),
        (r"\[PIC\]\[PIC\]\[PIC\]\[PIC\] \|\| *$|Find the missing numbers\. \| \[PIC\]", "break apart (missing parts), not a number track"),
        (r"^\| Count in (10|100)s\. \[PIC\]$|How many\? Count in", "count a picture in tens or hundreds (how many), not a number track"),
    ],
    "numberline": [
        (r"^(?!.*arrow).*halfway", "halfway between two numbers, not reading an arrow"),
        (r"Which arrow|Circle the arrow|Where does \d+ go", "estimate: find the arrow for a number"),
        (r"could it be|could each arrow|can the number be|closer|left or right|close to", "estimate on a number line"),
        (r"Compare them|Circle the greater", "compare numbers, not reading an arrow"),
        (r"smallest to greatest", "order numbers, not reading an arrow"),
        (r"Count in \d+s", "count in steps, not reading an arrow"),
        (r"Fill in the number line|Fill the gaps|missing numbers", "fill in a number line (a sequence), not reading an arrow"),
        (r"1 more and 1 less", "1 more and 1 less, not reading an arrow"),
        (r"where do the numbers go|Is the arrow at", "reasoning about a number line, not reading an arrow"),
    ],
    "order": [
        (r"Circle all the numbers that fit|ascending order\? Circle|missing digit|Use two cards|Make 3 different", "reasoning or an open task, not ordering"),
        (r"Count each group", "count groups, then order (two skills)"),
    ],
    "compare": [
        (r"make (it|each one|\d+ > ___) true|Make \d+ > ___ true|that make it true", "find a missing number or digit to make it true, not compare"),
        (r"Circle the sign", "name a sign, not compare"),
        (r"\d \+ \d|\d \+ \d+ \d|\+ \d", "compare an expression with a number, not two numbers"),
    ],
    "moreless": [
        (r"(more|less) than is \d", "find the start number (inverse), not 1 more or 1 less"),
        (r"digit (that )?changes?|digit changed", "name the digit that changes (reasoning)"),
        (r"1 less each time|1 more each time", "count back or on (a sequence), not one step"),
        (r"1 less than is 1 more than", "reasoning, an open answer"),
        (r"more ten than", "1 more ten = 10 more, written as tens (the rule read it as 1 more)"),
    ],
    "partition": [
        (r"in \d ways|\d ways to|new way|Break 1 ten|Exchange 1 hundred|new ways|= \+ \d[1-9]\b", "different ways to break apart (not place value parts)"),
        (r"Find the whole|^\| *= \d|\| \d+ \+ \d+ =", "find the whole from its parts (inverse), not break apart"),
        (r"Use (2|all 3) cards", "an open task, not break apart"),
    ],
    "tensones": [
        (r"in words", "number words, not tens and ones"),
        (r"Exchange|broken into|Break", "exchange a ten (flexible), not tens and ones"),
        (r"hidden", "find the hidden pieces (missing part), not tens and ones"),
        (r"Use the cards", "an open task, not tens and ones"),
        (r"\d{2} tens|\d tens and 1\d ones|\d{2} ones", "more than 9 of a place (regroup), not tens and ones"),
        (r"\d+ is tens|\d+ has tens|is tens and|tens and ones in \d+", "say the tens and ones of a number (reverse), not write the number shown"),
        (r"How many counters\? Write the number|space is empty", "count objects, not tens and ones"),
    ],
    "times10": [
        (r"arrow", "number line: the number at the arrow, not × or ÷ 10"),
        (r"is times the size", "find the factor (inverse), not × or ÷ 10"),
        (r"Circle all|Is .* the same as", "reasoning, not × or ÷ 10"),
        (r"\| *[×÷] \d", "find the start number (inverse), not × or ÷ 10"),
    ],
    "round": [
        (r"smallest and|greatest whole|What could the number be|digits that work|round to \d|rounds to [\d,]+ \(|rounds to [\d,]+ to the|Which (number )?rounds|Does \d", "find a number that rounds to a given number (inverse), not round"),
    ],
    "digitvalue": [],
    "numwords": [
        (r"numeral for [\d, +]+\.", "expanded form to a numeral, not number words"),
    ],
}
WRONG = {k: [(re.compile(p, re.I), why) for p, why in v] for k, v in WRONG.items()}
CHOOSE = re.compile(r"Circle|\ba\)|Point to|card\b", re.I)
TWO = re.compile(r"\bThen\b|\b2\. |each number|each word|and in words|Write 1 (less|more) and|1 more and 1 less|Write the number shown\. Break apart|"
                 r"nearest 10, 100|Then to the nearest|What number\? \||How many \w+\? How many|at each arrow|at the arrows|arrows point|"
                 r"in each number|\. Round it", re.I)


def ints(s):
    return [int(x.replace(",", "")) for x in re.findall(r"\d[\d,]*\d|\d", s)]


def band(n):
    n = abs(n)
    return 0 if n <= 5 else 1 if n <= 10 else 2 if n <= 20 else 3 if n <= 99 else 2 + len(str(n))


def which_rule(text, grade):
    """the coverage rule that gave the type: (index, pattern, matched words)"""
    for i, (t, rx) in enumerate(C.RULES):
        m = rx.search(text)
        if m:
            return i, rx.pattern, m.group(0)
    return None, None, None


def wording_params(t, text):
    """the parameters the wording gives (no tier): what coverage.py's rules imply on their own"""
    P = {}
    if t == "moreless":
        m = re.search(r"\b(1|10|100|1,000|10,000|100,000) (more|less)\b", text)
        if m:
            P.update(delta=int(m.group(1).replace(",", "")), dir=m.group(2))
    elif t == "round":
        m = re.search(r"nearest (10|100|1,000|10,000|100,000)\b", text)
        P["place"] = int(m.group(1).replace(",", "")) if m else 10
    elif t == "times10":
        m = re.search(r"(×|÷) ?(10|100|1,000)\b", text)
        if m:
            P.update(op=m.group(1), power=len(m.group(2).replace(",", "")) - 1)
        elif re.search(r"one-?tenth|one tenth", text, re.I):
            P.update(op="÷", power=1)
        elif re.search(r"one-hundredth", text, re.I):
            P.update(op="÷", power=2)
        else:
            m = re.search(r"(10|100|1,000) times", text)
            P.update(op="×", power=len(m.group(1).replace(",", "")) - 1 if m else 1)
    elif t == "sequence":
        m = re.search(r"in ([\d,]+)s\b", text)
        P["step"] = int(m.group(1).replace(",", "")) if m else 1
    elif t == "order":
        P["dir"] = "down" if re.search(r"greatest to smallest|greatest first|most to least|heaviest|tallest", text, re.I) else "up"
    return P


def all_params(items):
    """before the fix: only the grade and the wording's parameters; after it: coverage.py's params_for and
    tiers_for (the tier from the problem's own number)"""
    if hasattr(C, "tiers_for"):
        return C.tiers_for([(t, C.params_for(t, r["text"], r["grade"], r["answer"])) for t, r in items])
    out = []
    for t, r in items:
        P = dict(grade=r["grade"])
        P.update(wording_params(t, r["text"]))
        out.append(P)
    return out


def key_number(t, r):
    """the original's number to compare ranges by (the same reading coverage.py uses for the tier)"""
    if hasattr(C, "key_number"):
        return C.key_number(t, r["text"], r["answer"])
    text, a = r["text"], r["answer"]
    m = None
    if t == "moreless":
        m = re.search(r"than ([\d,]+)", text)
    elif t == "round":
        m = re.search(r"Round ([\d,]+)", text)
    elif t == "digitvalue":
        m = re.search(r" in ([\d,]+)", text)
    elif t == "partition":
        m = re.search(r"(?:Break apart|Write) ([\d,]+)", text)
    if m:
        return int(m.group(1).replace(",", ""))
    m = t == "tensones" and re.search(r"(?:(\d+) hundreds?\W+)?(\d+) tens?\W+(?:and )?(\d+) ones?", a)
    if m:  # "4 tens and 5 ones" is 45
        return 100 * int(m.group(1) or 0) + 10 * int(m.group(2)) + int(m.group(3))
    if t in ("count", "tensones", "numwords", "numberline"):
        n = ints(a)
        if t == "count" and n:
            return n[0]
        if n:
            return max(n)
    n = ints(text + " " + a)
    return max(n) if n else None


def gen_number(t, g):
    if t in ("count", "tensones", "numwords", "numberline", "est_half"):  # the answer, not the line's end
        n = ints(g.get("answer", ""))
        return max(n) if n else None
    return g.get("max")


def audit():
    rs, skipped = C.rows()
    items = []
    for r in rs:
        t = C.classify(r["text"], r["grade"], r["answer"])
        if t:
            items.append((t, r))
    req = [{"type": t, "params": P} for (t, r), P in zip(items, all_params(items))]
    gen = json.loads(subprocess.run(["node", str(HERE / "audit_gen.js")], input=json.dumps(req), capture_output=True, text=True, check=True).stdout)
    res = []
    for (t, r), q, g in zip(items, req, gen):
        ri, pat, hit = which_rule(r["text"], r["grade"])
        row = dict(type=t, grade=r["grade"], lesson=r["lesson"], where=f"{PART[r['part']]} {r['n'] + 1}", text=r["text"], answer=r["answer"],
                   rule=pat, rule_hit=hit, params=q["params"], regenerated=g, issues=[])
        wrong = next((why for rx, why in WRONG.get(t, []) if rx.search(r["text"])), None)
        if g.get("error"):
            row["issues"].append(("error", g["error"]))
        if wrong:
            row["wrong"] = wrong
        else:
            kn, gn = key_number(t, r), gen_number(t, g)
            # a number line arrow anywhere from 1 to 10 sits on the same 0 to 10 line
            same_line = t == "numberline" and kn is not None and gn is not None and max(kn, gn) <= 10
            if kn is not None and gn is not None and band(kn) != band(gn) and not same_line:
                row["issues"].append(("range", f"original {kn:,}, regenerated {gn:,}"))
            if r["pic"] != bool(g.get("pic")):
                row["issues"].append(("picture", "original has a picture, regenerated has none" if r["pic"] else "regenerated has a picture, original has none"))
            if TWO.search(r["text"]) or re.search(r";| · ", r["answer"]):
                row["issues"].append(("two asks", "the original asks for more than one answer; regenerated asks one"))
            elif (CHOOSE.search(r["text"]) or re.match(r"\s*[a-d]\)", r["answer"])) and q["params"].get("form") != "circle":
                # a problem given the circle form (coverage.py: params.form 'circle') is circled in place, so it is not "choose"
                row["issues"].append(("choose", "the original asks to circle or point; regenerated asks to write in boxes"))
            if t == "count":
                m = re.search(r"(?:Count the|How many|Touch and count the) ([a-z-]+)", r["text"], re.I)
                if m and g.get("obj") and m.group(1).lower() not in NOUNS and m.group(1).lower() not in ("counters", "cubes"):
                    row["issues"].append(("object", f"'{m.group(1)}' is not in the picture set"))
        res.append(row)
    return rs, res


def _nouns():
    try:
        src = (HERE / "pictures" / "objects.js").read_text()
        return set(re.findall(r'"many":"([^"]+)"', src))
    except OSError:
        return set()


NOUNS = _nouns()


def summary(rs, res):
    by = defaultdict(Counter)
    for r in res:
        k = r["type"]
        by[k]["matched"] += 1
        if "wrong" in r:
            by[k]["wrong type"] += 1
            continue
        kinds = {i[0] for i in r["issues"]}
        if not kinds - {"object"}:
            by[k]["right"] += 1
        for i in kinds:
            by[k][i] += 1
    return by


def md_section(title, rs, res, full):
    by = summary(rs, res)
    tot = Counter()
    for c in by.values():
        tot.update(c)
    out = [f"## {title}", "",
           f"{tot['matched']:,} matched problems of {len(rs):,} CPV lesson problems. **Wrong type: {tot['wrong type']}**. "
           f"Right type with nothing to fix: {tot['right']}. Right type but: range off {tot['range']}, picture differs {tot['picture']}, "
           f"asks to choose {tot['choose']}, asks more than one thing {tot['two asks']}, object not in the picture set {tot['object']}, "
           f"engine could not make it {tot['error']}.", "",
           "| Type | Matched | Wrong type | Right, nothing to fix | Range off | Picture differs | Choose (circle) | Two or more asks |",
           "|---|---|---|---|---|---|---|---|"]
    for k in sorted(by, key=lambda k: -by[k]["matched"]):
        c = by[k]
        out.append(f"| {k} | {c['matched']} | {c['wrong type']} | {c['right']} | {c['range']} | {c['picture']} | {c['choose']} | {c['two asks']} |")
    out.append("")
    if not full:
        return out
    out += ["### Every wrong match", "", "Grouped by the rule that matched it. Each line: grade, lesson, part and number, the problem, what it really is.", ""]
    groups = defaultdict(list)
    for r in res:
        if "wrong" in r:
            groups[(r["type"], r["rule"])].append(r)
    for (t, pat), rows in sorted(groups.items(), key=lambda kv: (-len(kv[1]), kv[0][0])):
        out.append(f"**{t}** rule `{pat}` ({len(rows)}):")
        out.append("")
        for r in rows:
            txt = r["text"].replace("|", "/").strip(" /")[:110]
            out.append(f"- {r['grade']} {r['lesson']}, {r['where']}: \"{txt}\" (matched \"{r['rule_hit']}\"): {r['wrong']}.")
        out.append("")
    out += ["### Right type, but different (examples, 3 per kind and type)", ""]
    ex = defaultdict(list)
    for r in res:
        if "wrong" in r:
            continue
        for kind, why in r["issues"]:
            if kind != "object" and len(ex[(kind, r["type"])]) < 3:
                ex[(kind, r["type"])].append(f"- {kind}, {r['type']}: {r['grade']} {r['lesson']}, {r['where']}: \"{r['text'].strip(' |')[:80]}\": {why}.")
    for k in sorted(ex):
        out += ex[k]
    objs = Counter(why for r in res for kind, why in r["issues"] if kind == "object")
    if objs:
        out += ["", "Counting objects the lessons use that are not in the picture set: " + ", ".join(f"{w.split(chr(39))[1]} ({n})" for w, n in objs.most_common()) + "."]
    out.append("")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json")
    ap.add_argument("--md")
    ap.add_argument("--section", default="before")
    a = ap.parse_args()
    rs, res = audit()
    by = summary(rs, res)
    tot = Counter()
    for c in by.values():
        tot.update(c)
    print(f"{tot['matched']} matched; wrong type {tot['wrong type']}; right {tot['right']}; range {tot['range']}; picture {tot['picture']}; "
          f"choose {tot['choose']}; two asks {tot['two asks']}; object {tot['object']}; error {tot['error']}")
    if a.json:
        Path(a.json).write_text(json.dumps(dict(problems=len(rs), summary={k: dict(v) for k, v in by.items()}, rows=res), indent=1))
    if a.md:
        title = "Before the fix" if a.section == "before" else "After the fix"
        sec = md_section(title + f" ({a.section})" if a.section not in ("before", "after") else title, rs, res, full=True)
        p = Path(a.md)
        old = p.read_text() if p.exists() else ""
        marker = f"<!-- {a.section} -->"
        block = marker + "\n" + "\n".join(sec) + "\n" + marker.replace("<!-- ", "<!-- end ")
        if marker in old:
            old = re.sub(re.escape(marker) + r".*?" + re.escape(marker.replace("<!-- ", "<!-- end ")), lambda m: block, old, flags=re.S)
            p.write_text(old)
        else:
            p.write_text(old + ("\n" if old else "") + block + "\n")


if __name__ == "__main__":
    main()
