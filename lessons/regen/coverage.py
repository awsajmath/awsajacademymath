"""Coverage of the Regenerate engine on the Counting and Place Value lessons.

Reads (never writes) the CPV lesson definitions in lessons/_kit/defs (the lesson
list comes from lessons/intervention/pathways.json) and sorts every lesson problem
(Check, I Do, We Do, You Do, Exit ticket; not the warm-up review) into one of the
engine's problem types, or "not yet" (word problems, true or false, drawing,
matching and other types that need a checked bank).

    python3 lessons/regen/coverage.py [--json OUT.json]
"""
import argparse, html, importlib, io, json, re, sys, contextlib
from pathlib import Path
from collections import Counter, defaultdict

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
KIT = ROOT / "lessons" / "_kit"

# Not safe to regenerate yet: reasoning, word problems, drawing, matching.
NOT_YET = re.compile(r"True or False|Tiny|Ron says|Explain|why|Draw|Build|fingers|Match|Sort|Colou?r |different way|pattern|"
                     r"Show me|Show \d|Say|Is .* correct|Find 2 |plates|Which one|odd|even|double|Throw|Flip|Roll|Put the|"
                     r"Who |How many gaps|How many now|Estimate|How many ones in|tens =|each bag|balloons|stickers|How many more|altogether|in all|left\?", re.I)
RULES = [  # first match wins
    ("times10", r"(×|÷) ?(10|100|1,000)\b|one-tenth|10 times (the size|greater)|times the size"),
    ("round", r"\bRound [\d,]+|rounds to|nearest (10|100|1,000)\b"),
    ("digitvalue", r"value of the \d|what is the \d worth"),
    ("sequence", r"Complete the number line|Fill in the number line|Fill the gaps"),
    ("numberline", r"arrow|number line|halfway"),
    ("order", r"smallest to greatest|greatest to smallest|in order|\bOrder\b"),
    ("compare", r"[<>]|or =|Which (number )?is (greater|less|bigger|smaller)|Circle the (bigger|greater|smaller)"),
    ("moreless", r"\b(1|10|100|1,000|10,000|100,000) (more|less)\b"),
    ("partition", r"\bPartition\b|expanded form|= \s*\+|Find the whole"),
    ("numwords", r"numeral for"),
    ("sequence", r"\bCount (on|back|in \d)\b|number track|What comes (after|before)|missing number|Keep counting|comes next"),
    ("tensones", r"Write the number shown|What number is shown\?|tens and .*ones|Write the number\.? \| \[PIC\]|How many .*(blocks|counters)\?|The number is"),
    ("count", r"How many|Count the|\bCount\.|Touch and count"),
]
RULES = [(t, re.compile(p, re.I)) for t, p in RULES]

# Matched by a rule above but not the generator's skill (handoff/regen-engine/MATCH_AUDIT.md, 4 Dec): these stay
# "not yet" (no corner button). The comment on each line says what the problems really are.
EXCLUDE = {
    "count": [
        r"each field|inside|outside|on the log|in the pool|other field|could each|hiding|The whole is|Count the whole|Circle the whole",  # part-whole
        r"Count each part|each tray|Count 5 and 5|other wing|in and out|\d+ here, \d+ there|How many blue make",                        # number bonds
        r"Do not count|Show how many|Circle how many (dots|candles)",                                                                 # subitizing
        r" gets \d+|now\?|swims away|drives away|taken away|take 1 out|not circled",                                                   # + and - stories
        r"Find zero|empty spaces|Count the gaps",                                                                                     # zero, bonds to 10
        r"tens\?|full tens|groups of ten|Count the tens|in the ten\b|ones in|how many tens|ones make|tens and \d+ is",                 # place value
        r"jumps|intervals|in (2|3|5|10)s\b|on each plate|points for each|\d+ = (10|20) \+|greatest first",                            # other skills
        r"Circle the words?\b|Write the numbers\.|could \w+ have|Jar B|more than \d+ cubes",                                          # words, sequences, reasoning
        r"How many \w+\? How many dots|1\. Count .* 2\. Find|Count the cars\. Count the counters",                                    # two counts to match
        r"Count the straws",                                                                                                         # bundles of ten (place value)
    ],
    "sequence": [
        r"Count on \d+\.|How many (cubes|crabs|pencils)|10 \+ = \d+|What number is shown|\d+ hundreds =",                             # count on n, count, place value
        r"Find .* on the number track|Circle the number \d|does not belong|in both counts|What do you see|interval|÷",                # find, reasoning, intervals
        r"What comes after ten thousands|Find the missing numbers\. \| \[PIC\]|^\| Count in (10|100)s\. \[PIC\]$|How many\? Count in", # names, parts, how many
        r"[+−] ?= \d|\d \+ \d+ =|in tenths|\bin \d*\.\d+s",                                                                        # 40 + [] = 100; decimals (audit, 22 Dec)
    ],
    "numberline": [
        r"^(?!.*arrow).*halfway|Which arrow|Circle the arrow|Where does \d+ go|could it be|could each arrow|can the number be|closer|left or right|close to",  # halfway, estimating
        r"Compare them|Circle the greater|smallest to greatest|Count in \d+s|missing numbers|1 more and 1 less|where do the numbers go|Is the arrow at|quarter turn|half turn|clockwise",      # other skills
    ],
    "order": [r"Write the numerals in order|Circle all the numbers that fit|ascending order\? Circle|missing digit|Use two cards|Make 3 different|Count each group"],
    "compare": [r"make (it|each one) true|Make \d+ > ___ true|Circle the sign|\d \+ \d|\+ \d"],
    "moreless": [r"(more|less) than is \d|digit (that )?changes?|digit changed|1 less each time|1 more each time|more ten than"],
    "partition": [r"in \d ways|\d ways to|new ways?|Break 1 ten|Exchange 1 hundred|= \+ \d[1-9]\b|Find the whole|^\| *= \d|\| \d+ \+ \d+ =|Use (2|all 3) cards"],
    "tensones": [r"in words|Exchange|broken into|Break|hidden|Use the cards|\d{2} tens|\d tens and 1\d ones|\d{2} ones",
                 r"\d+ is tens|\d+ has tens|is tens and|tens and ones in \d+|How many counters\? Write the number|space is empty"],
    "times10": [r"arrow|is times the size|Circle all|Is .* the same as|\| *[×÷] \d"],
    "round": [r"smallest and|greatest whole|What could the number be|digits that work|round to \d|rounds to [\d,]+ \(|rounds to [\d,]+ to the|Which (number )?rounds|Does \d",
              r"Round \d+\.\d|nearest (whole number|tenth|hundredth)\b|decimal place"],  # decimals: fractions_dec_round (audit, 22 Dec)
    "numwords": [r"numeral for [\d, +]+\.|numeral for each word"],  # K word pairs to 10: two asks, below the teens tier
}
EXCLUDE = {t: re.compile("|".join("(?:%s)" % p for p in v), re.I) for t, v in EXCLUDE.items()}
# the same, read from the lesson's own answer (match audit, 4 Dec): "0 tens and 9 ones" is a 1-digit number, not tens and ones
EXCLUDE_ANSWER = {"tensones": re.compile(r"^\s*0 tens", re.I)}


# Problem families (lessons/regen/types/<family>_rules.json), checked BEFORE NOT_YET and RULES, because their
# wording ("True or False", "Tiny", "Match", "Sort", "Estimate") is what NOT_YET holds back. Each file:
#   {"rules": [{"type": t, "match": regex, "exclude"?: regex, "grades": "K G1 ...",
#               "number"?: regex with one group (the problem's own number, for its tier),
#               "params"?: {name: [regex, group, "int" | "str"]} (or a fixed value),
#               "answer"?: a regex the lesson's own answer must match,
#               "check"?: a name in CHECKS, a test on the problem and its answer (the parts are place values ...),
#               "soft"?: true when a match that fails its answer or check should let the rules below try}]}
FAMILY_RULES = []
for _f in sorted((Path(__file__).resolve().parent / "types").glob("*_rules.json")):
    for _r in json.loads(_f.read_text())["rules"]:
        FAMILY_RULES.append(dict(_r, family=_f.stem.replace("_rules", ""), match_rx=re.compile(_r["match"], re.I),
                                 exclude_rx=re.compile(_r["exclude"], re.I) if _r.get("exclude") else None,
                                 answer_rx=re.compile(_r["answer"], re.I) if _r.get("answer") else None))
# a rule marked "strands": true (the yesno family's routes to the strands' check_* types) is read for the strand lessons
# only (coverage.yesno_rule); the CPV lessons size their problems another way (key_number), so it is left out here
STRAND_ONLY_RULES = [r for r in FAMILY_RULES if r.get("strands")]
FAMILY_RULES = [r for r in FAMILY_RULES if not r.get("strands")]
FAMILY_BY_TYPE = {}
for _r in FAMILY_RULES:
    FAMILY_BY_TYPE.setdefault(_r["type"], []).append(_r)


def _nums(s):
    return [int(x.replace(",", "")) for x in re.findall(r"\d[\d,]*", s)]


def _place(n):
    """80 and 700 and 5,000 are place values (one digit, then zeros); 0 is not"""
    return n > 0 and str(n).rstrip("0") in "123456789" and len(str(n).rstrip("0")) == 1


def _eq_sides(text):
    """the work line '738 = 700 + + 8' or '10 + = 15' -> (the whole's numbers, the part terms, blanks among the parts)"""
    w = text.split(" | ")[-1].strip()
    if w.count("=") != 1:
        return None
    left, right = w.split("=", 1)
    if "+" in left and "+" not in right:
        left, right = right, left  # '10 + = 15': the whole is on the right
    terms = [x.strip() for x in right.split("+")]
    return _nums(left), [x for x in terms if x], sum(1 for x in terms if not x)


def place_whole(text, answer):
    """'50 + 9 =': distinct place values, biggest first, and the lesson's answer is their sum"""
    w = text.split(" | ")[-1].strip().rstrip("=").strip()
    parts = _nums(w)
    a = _nums(answer)
    return (len(parts) >= 2 and all(_place(p) for p in parts) and parts == sorted(parts, reverse=True)
            and len({len(str(p)) for p in parts}) == len(parts) and len(a) == 1 and a[0] == sum(parts))


def _missing(text, answer):
    e = _eq_sides(text)
    if not e:
        return None
    left, terms, blanks = e
    a = _nums(answer)
    if len(left) != 1 or blanks != 1 or len(a) != 1 or not all(re.fullmatch(r"[\d,]+", x) for x in terms):
        return None
    parts = [int(x.replace(",", "")) for x in terms]
    if left[0] != sum(parts) + a[0]:
        return None
    return left[0], parts, a[0]


def place_part(text, answer):
    """'738 = 700 + + 8': the parts with the answer are the number's own place values"""
    m = _missing(text, answer)
    if not m:
        return False
    n, parts, a = m
    want = [int(d) * 10 ** i for i, d in enumerate(reversed(str(n))) if d != "0"]
    return sorted(parts + [a]) == sorted(want)


def flex_part(text, answer):
    """'53 = 40 + ': a way to break apart that is not the place-value one (one part took a ten or a hundred)"""
    m = _missing(text, answer)
    if not m:
        return False
    n, parts, a = m
    want = [int(d) * 10 ** i for i, d in enumerate(reversed(str(n))) if d != "0"]
    return sorted(parts + [a]) != sorted(want) and len(parts) + 1 <= len(str(n)) and all(_place(p) for p in parts)


CHECKS = {"place_whole": place_whole, "place_part": place_part, "flex_part": flex_part}


def _rule_ok(r, text, answer):
    """a rule's match, exclude, lesson answer and check (CHECKS) all hold (the grade is checked by the caller)"""
    if r["answer_rx"] and not r["answer_rx"].search(answer or ""):
        return False  # the rule also reads the lesson's own answer (part-whole: "40 · 8")
    if not r["match_rx"].search(text) or (r["exclude_rx"] and r["exclude_rx"].search(text)):
        return False
    return not r.get("check") or CHECKS[r["check"]](text, answer or "")


def family_rule(text, grade, answer=""):
    for r in FAMILY_RULES:
        if _rule_ok(r, text, answer):
            return r if grade in r["grades"].split() else None
    return None


def cpv_lessons():
    d = json.loads((ROOT / "lessons/intervention/pathways.json").read_text())
    cpv = [s for s in d["strands"] if s["id"] == "counting-place-value"][0]
    return [(r["grade"], L) for r in cpv["rungs"] for st in r["steps"] for L in st["lessons"]]


def rows():
    sys.path.insert(0, str(KIT))
    import tiny_names as TN
    defs = {}
    for f in sorted((KIT / "defs").glob("*.py")):
        for m in re.finditer(r'id="([A-Za-z0-9_]+)"', f.read_text()):
            defs.setdefault(m.group(1), f.stem)
    out, skipped = [], []
    for grade, lid in cpv_lessons():
        try:
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                importlib.import_module("defs")
                L = importlib.import_module("defs." + defs[lid]).L
        except Exception as e:  # a lesson file that does not import on its own
            skipped.append((lid, type(e).__name__))
            continue
        for part in ["prereq", "ido", "wedo", "youdo", "exit"]:
            for k, p in enumerate(L.get(part) or []):
                if not isinstance(p, dict):
                    continue
                t = (p.get("prompt") or "") + " | " + (p.get("work") or p.get("q") or "")
                t = re.sub(r"<svg.*?</svg>", "[PIC]", t, flags=re.S)
                t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t))).strip()
                ans = p.get("a")
                # a find-the-mistake problem's local name reads as "Tiny" (the rules and params know that one word)
                t = TN.canon_problem(L, part, k, t)
                ans = TN.canon_problem(L, part, k, ans) if isinstance(ans, str) else ans
                out.append(dict(grade=grade, lesson=lid, part=part, n=k, text=t, answer="" if ans is None else html.unescape(str(ans)),
                                pic=bool(p.get("svg")) or "[PIC]" in t))
    return out, skipped


GRADES = {"count": "PK K G1", "moreless": "K G1 G2 G3 G4 G5", "tensones": "K G1 G2 G3 G4 G5", "partition": "K G1 G2 G3 G4 G5",
          "compare": "PK K G1 G2 G3 G4 G5", "order": "K G1 G2 G3 G4 G5", "numberline": "PK K G1 G2 G3 G4 G5", "round": "G2 G3 G4 G5",
          "digitvalue": "G1 G2 G3 G4 G5", "times10": "G3 G4 G5", "sequence": "PK K G1 G2 G3 G4 G5", "numwords": "K G1 G2 G3 G4 G5"}


def classify(text, grade, answer=""):
    fr = family_rule(text, grade, answer)
    if fr:
        return fr["type"]
    if any(r["match_rx"].search(text) and not (r.get("check") or r.get("soft")) for r in FAMILY_RULES):
        return None  # a family's wording, but not its grade or excluded (a rule with a check, or "soft", lets the rules below try)
    if NOT_YET.search(text):
        return None
    for t, rx in RULES:
        if rx.search(text):
            if t in EXCLUDE and EXCLUDE[t].search(text):
                return None
            if t in EXCLUDE_ANSWER and EXCLUDE_ANSWER[t].search(answer or ""):
                return None
            return part_type(t, text, answer) or t if grade in GRADES[t].split() else None
    return None


# A decimal or a fraction is not a whole number (audit, 22 Dec): "Write <, > or =. | 0.63 0.7" gave "47 [] 74",
# "Round 4.7 to the nearest whole number" gave "Round 43 to the nearest 10". These go to the strand type of the same skill;
# params_for reads them the strand way (coverage_strands.params_for).
PART_TYPES = {"compare": ("fractions_dec_compare", "fractions_compare"), "round": ("fractions_dec_round", None),
              "digitvalue": ("fractions_dec_digit", None), "sequence": ("fractions_dec_sequence", None)}


def part_type(t, text, answer=""):
    dec, frac = PART_TYPES.get(t, (None, None))
    blob = text if t == "sequence" else text + " # " + (answer or "")
    if dec and re.search(r"\d\.\d", blob):
        return dec
    if frac and re.search(r"\bfractions?\b|\d ?/ ?\d", blob, re.I):
        return frac
    return None


def _decimal_tier(t, text, answer):
    """the tier (strands/fractions.js) of a decimal comparison or rounding, from the lesson's own numbers"""
    ds = re.findall(r"\d+(?:\.\d+)?", text if re.search(r"\d\.\d", text) else answer)
    if t == "fractions_dec_compare" and len(ds) >= 2:
        (a, fa), (b, fb) = [(x.split(".") + [""])[:2] for x in ds[:2]]
        if a != b:
            return 0
        diff = len(fa) != len(fb)
        n = max(len(fa), len(fb))
        first = next((i + 1 for i, (x, y) in enumerate(zip(fa.ljust(n, "0"), fb.ljust(n, "0"))) if x != y), 2)
        return (3 if first == 1 else 4) if diff else min(first, 2)
    if t == "fractions_dec_round" and ds:
        dp = len((ds[0].split(".") + [""])[1])
        to = 0 if "whole number" in text else 2 if re.search(r"hundredth|2 decimal", text) else 1
        if to == 2:
            return 6
        if to == 1:  # 4.96 to 5.0 goes past the whole number
            return 5 if re.search(r"\.9[5-9]", ds[0]) else 4
        return 3 if dp >= 2 else 1 if ds[0].endswith(".5") else 0
    return None


def _ints(s):
    return [int(x.replace(",", "")) for x in re.findall(r"\d[\d,]*\d|\d", s)]


def key_number(t, text, answer):
    """the lesson problem's own number, to pick its tier (the count, the start number, the number to round ...)"""
    m = None
    if t == "yn_equiv":  # the bigger denominator (yesno.js sizes by it)
        m = re.search(r"(\d+)/(\d+) equivalent to (\d+)/(\d+)", text)
        return max(int(m.group(2)), int(m.group(4))) if m else None
    if t == "est_half":  # the halfway number itself (the lesson's line is in its picture)
        n = _ints(answer)
        return n[0] if n else None
    for r in FAMILY_BY_TYPE.get(t, []):
        if r.get("number") and _rule_ok(r, text, answer):
            m = re.search(r["number"], text + " | " + (answer or ""), re.I)  # the text first, then the lesson's answer
            if m:
                return int(m.group(1).replace(",", ""))
    if t == "sequence" and "Find the jump" in text:  # the first of its tracks
        answer = re.split(r" · ", answer or "")[0]
    if t == "sequence":  # the track's own numbers, not the step ("Count back in 10s." is sized by its track, the answer)
        n = _ints(re.sub(r"\bin [\d,]+s\b", " ", text) + " " + (answer or ""))
        return max(n) if n else None
    if t == "moreless":
        m = re.search(r"than ([\d,]+)", text)
    elif t == "round":
        m = re.search(r"Round ([\d,]+)", text)
    elif t == "digitvalue":
        m = re.search(r" in ([\d,]+)", text)
    elif t == "partition":
        m = re.search(r"(?:Break apart|Write) ([\d,]+)", text)
    elif t == "times10":  # the start number of the first ask, decimals too: 4.7 in "4.7 × 100" (regen.js T.times10.tierOf reads it)
        N = r"([\d,]+(?:\.\d+)?)"
        m = re.search(r"\b(?:10|100|1,000) × " + N + "|(?:times|tenth|hundredth) the size of " + N + "|one[- ]tenth of " + N + "|" + N + r" ?[×÷] ?(?:10|100|1,000)\b", text, re.I)
        if m:
            x = float(next(g for g in m.groups() if g).replace(",", ""))
            return int(x) if x == int(x) else x
    if m:
        return int(m.group(1).replace(",", ""))
    if t == "numberline":  # "Between 40 and 50. It is 47.", "350 (between 300 and 400)": the number at the arrow
        m = re.search(r"\bIt is ([\d,]*\d)", answer or "")
        n = [int(m.group(1).replace(",", ""))] if m else _ints(re.sub(r"\(.*?\)", " ", answer or ""))
        if n:
            return max(n)
    m = t == "tensones" and re.search(r"(?:(\d+) hundreds?\W+)?(\d+) tens?\W+(?:and )?(\d+) ones?", answer)
    if m:  # "4 tens and 5 ones" is 45
        return 100 * int(m.group(1) or 0) + 10 * int(m.group(2)) + int(m.group(3))
    if t in ("count", "tensones", "numwords", "numberline"):
        n = _ints(answer)
        if n:
            return n[0] if t == "count" else max(n)
    n = _ints(text + " " + answer)
    return max(n) if n else None


# Lesson problems that ask to circle or point, on the types that have the circle form (params.form 'circle', Tim 4 Dec):
# the student circles one of 2 to 4 numbers in place instead of writing in boxes. A circle that is only a step
# ("Circle 13 and 19 on the line. Write <, > or =.") keeps the written answer.
CIRCLE_TYPES = ("count", "compare", "digitvalue")
CIRCLE = re.compile(r"\bCircle\b|\bPoint to\b", re.I)
CIRCLE_NOT = re.compile(r"Write <|Write the sign|or =", re.I)


# "nearest 10,000", "nearest ten thousand", "Nearest hundred:" (audit, 22 Dec: "nearest 10,000" was read as nearest 10,
# "nearest 100,000" as nearest 100 and "nearest hundred" as nearest 10). The first place asked for, longest name first.
ROUND_PLACE = re.compile(r"nearest (1,000,000|100,000|10,000|1,000|100|10|hundred thousand|ten thousand|million|thousand|hundred|ten)(?![\w,]*\d|\w)", re.I)
PLACE_WORDS = {"ten": 10, "hundred": 100, "thousand": 1000, "ten thousand": 10000, "hundred thousand": 100000, "million": 1000000}


def round_place(text):
    m = ROUND_PLACE.search(text)
    if not m:
        return 10
    w = m.group(1).lower()
    return PLACE_WORDS.get(w) or int(w.replace(",", ""))


def _run(s):
    """the first numbers written one after the other ("300, 200,"; "16, 17, 18,"): their step (down is negative), else None"""
    m = re.search(r"(?<![\d.])(\d[\d,]*(?<!,)), (\d[\d,]*(?<!,))(?![\d.])", s)
    if not m:
        return None
    a, b = (int(x.replace(",", "")) for x in m.groups())
    return b - a or None


SEQ_STEPS = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 20, 25, 50, 100, 200, 250, 500, 1000, 10000, 100000, 1000000)


def seq_step(text, answer):
    """(step, back) of a number track or line whose words do not say "in 10s": from the numbers on the track, a × line,
    "multiples of 9", or the lesson's answer when all its numbers are tens, hundreds ... ("30, 40", "200 and 300")"""
    m = re.search(r"\bup in (?:steps of )?([\d,]+)s?\b", answer) or re.search(r"\bmultiples of (\d+)", text)
    if m:
        return int(m.group(1).replace(",", "")), False
    m = re.search(r"\d+ × (\d+) =", text)
    if m:
        return int(m.group(1)), False
    d = _run(text)
    if d and abs(d) in SEQ_STEPS:
        return abs(d), d < 0
    if re.search(r"Find the jump", text):  # the first track in the answer: "90, 80 · 330, 335, 340"
        d = _run(answer)
        if d and abs(d) in SEQ_STEPS:
            return abs(d), d < 0
    head = re.split(r"[(.]", answer)[0]
    n = _ints(head)
    if len(set(n)) >= 2 and "after" not in answer:
        for p in (1000000, 100000, 10000, 1000, 100, 10):
            if all(x % p == 0 for x in n):
                return p, False
    return 1, False


def _wording_params(t, text, answer=None):
    """the parameters the wording gives: 10 more, nearest 100, × 1,000, count in 5s, greatest first
    (with the lesson's answer, a family rule's answer test and check pick the rule, as in family_rule)"""
    P = {}
    for r in FAMILY_BY_TYPE.get(t, []):
        if r["match_rx"].search(text) if answer is None else _rule_ok(r, text, answer):
            for name, how in (r.get("params") or {}).items():
                if not isinstance(how, list):
                    P[name] = how
                    continue
                # a 4th item "answer": read the lesson's answer too (the PK picture problems name their things there:
                # "the set of 6 apples (bottom)")
                m = re.search(how[0], text + (" | " + answer if len(how) > 3 and answer else ""), re.I)
                if m:
                    v = m.group(how[1])
                    P[name] = int(v.replace(",", "")) if how[2] == "int" else v
            return ask_params(t, text, P)
    if t == "moreless":
        m = re.search(r"\b(1|10|100|1,000|10,000|100,000) (more|less)\b", text)
        if m:
            P.update(delta=int(m.group(1).replace(",", "")), dir=m.group(2))
    elif t == "round":
        P["place"] = round_place(text)
    elif t == "times10":  # the prompt's own words first, then its work line ("361 × 10 = 3,610. 361 × 100 =")
        prompt = text.split(" | ")[0]
        m = re.search(r"(×|÷) ?(10|100|1,000)\b", prompt)
        w = re.search(r"\b(10|100|1,000) times the size", prompt)
        if w and not m:
            P.update(op="×", power=len(w.group(1).replace(",", "")) - 1)
            return P
        if not m and re.search(r"one-?tenth|one tenth|one-hundredth", prompt, re.I):
            P.update(op="÷", power=2 if "hundredth" in prompt else 1)
            return P
        m = m or re.search(r"(×|÷) ?(10|100|1,000)\b", text)
        w = not m and re.search(r"\b(10|100|1,000) × [\d,]+ =", text)  # "100 × 35 =": the 100 comes first
        if w:
            P.update(op="×", power=len(w.group(1).replace(",", "")) - 1)
        elif m:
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
        w = re.search(r"\bin (twos|threes|fours|fives|tens|fifties|hundreds|thousands)\b", text, re.I)
        P["step"] = int(m.group(1).replace(",", "")) if m else STEP_WORDS[w.group(1).lower()] if w else None
        down = False
        if P["step"] is None:
            P["step"], down = seq_step(text, answer or "")
        # "Count back in tens. 150, 140, 130," counts back (not "Count on, then back" or "on and back": both ways)
        if down or re.search(r"\b(?:count|counts|counting) back(?:wards)?\b|\bbackwards\b|\bs back\b|\d+s back\b|What comes before", text, re.I) and not re.search(r"\bon,? (?:then|and) back|\b(?:count|counts) on\b", text, re.I):
            P["dir"] = "back"
    elif t == "order":
        P["dir"] = "down" if re.search(r"greatest to smallest|greatest first|most to least|heaviest|tallest", text, re.I) else "up"
    if t in CIRCLE_TYPES and CIRCLE.search(text) and not CIRCLE_NOT.search(text):
        # "Circle the number", "Circle the greater number", "Circle the value of the 6 in 462": circle in place (DESIGN_RULES 2)
        P["form"] = "circle"
        if t == "compare":
            P["which"] = "smaller" if re.search(r"smaller|less|fewer", text, re.I) else "greater"
    return P


STEP_WORDS = {"twos": 2, "threes": 3, "fours": 4, "fives": 5, "tens": 10, "fifties": 50, "hundreds": 100, "thousands": 1000}


def wording_params(t, text, answer=None):
    """the wording's parameters (_wording_params) and the lesson's own instruction (lead_params)"""
    P = _wording_params(t, text, answer)
    P.update(lead_params(t, text, P))
    return P


# The lesson's own instruction (round 2, 11 Dec): a type whose own prompt is a general one ("Complete.", "Find the missing
# part.", "Use the number line.") takes the lesson's instruction when it is one of these (params.lead; regen.js leadText).
# (lesson instruction, the lead): None keeps the lesson's words as they are; a template puts the regenerated problem's
# own numbers in ({w} the whole, {a} a part ...: the type's meta), so "Break apart 67 a different way." regenerates as
# "Break apart 37 a different way.". "op" limits a lead to the lesson's own operation.
LEADS = {
    "pv_missing": [(r"Break apart [\d,]+ a different way\.", "Break apart {n} a different way."),
                   (r"Break apart [\d,]+ a new way\.", "Break apart {n} a new way.")],
    "addsub_bond": [(r"Find the other part\.", None), (r"Find the part\.", None), (r"Complete the part-whole model\.", None),
                    (r"The whole is \d+\. One part is \d+\. Find the other part\.", "The whole is {w}. One part is {a}. Find the other part."),
                    (r"The whole is \d+\. \d+ is a part\. Find the other part\.", "The whole is {w}. {a} is a part. Find the other part."),
                    (r"Find the bond to \d+\.", "Find the bond to {w}."), (r"Find the missing bond to \d+\.", "Find the missing bond to {w}."),
                    (r"Find how many more make [\d,]+\.", "Find how many more make {w}.")],
    "addsub_numberline": [(r"Use the number line\. Complete the subtraction\.", None, "−"), (r"Use the number line\. Complete the addition\.", None, "+"),
                          (r"Count back on the number line\. Complete\.", None, "−"), (r"Count on on the number line\. Complete\.", None, "+"),
                          (r"Count on from \d+\. Find \d+ \+ \d+\.", "Count on from {a}. Find {a} + {b}.", "+"),
                          (r"Use the number line\. Find \d+ − \d+\.", "Use the number line. Find {a} − {b}.", "−"),
                          (r"Use the number line\. Find \d+ \+ \d+\.", "Use the number line. Find {a} + {b}.", "+"),
                          (r"Use the number line\. Work out [\d,]+ \+ [\d,]+\.", "Use the number line. Work out {a} + {b}.", "+"),
                          (r"Use the number line\. Work out [\d,]+ − [\d,]+\.", "Use the number line. Work out {a} − {b}.", "−")],
    "numwords": [(r"Write the numeral\.", None), (r"Write in digits\.", None), (r"Write the number in standard form\.", None),
                 (r"Write the numeral(?: for|:) [a-z ,-]+\.", "Write the numeral."), (r"Write [a-z ,-]+ in standard form\.", "Write the number in standard form."),
                 (r"Write [a-z ,-]+ in digits\.", "Write in digits.")],
    "multdiv_missing": [(r"Fill in the missing number\.", None), (r"Work out the missing value\.", None)],
    "fractions_dec_partwhole": [(r"Complete the part-whole model\.", None)],
    "multdiv_doublefact": [(r"Double, then double again: \d+ × 4\.", "Double, then double again: {a} × 4."),
                           (r"Use doubling\.", None), (r"Use doubling to find \d+ × \d+\.", "Use doubling to find {a} × {h2}."),
                           (r"Find \d+ × \d+\. Double it to find \d+ × \d+\.", "Find {a} × {h}. Double it to find {a} × {h2}."),
                           (r"Find \d+ × \d+\. Use a \d+s fact\.", "Find {a} × {h2}. Use a {h}s fact."),
                           (r"Double the \d+s fact\.", "Double the {h}s fact.")],
}


def lead_params(t, text, P=None):
    """{"lead": ...} when the lesson's instruction (the text before " | ") is one of LEADS[t], else {}"""
    bits = [b.replace("[PIC]", " ").strip() for b in text.split("|")]
    first = re.sub(r"\s+", " ", bits[0] or (bits[1] if len(bits) > 1 else ""))  # "| Find the other part. [PIC]": the words after the bar
    for x in LEADS.get(t, []):
        rx, tpl, op = (x + (None,))[:3]
        if re.fullmatch(rx, first) and (op is None or (P or {}).get("op", op) == op):
            return {"lead": tpl or first}
    return {}


# The shared Yes / No and True / False family (lessons/regen/types/yesno.js, rules in types/yesno_rules.json): read by
# family_rule() here like every family, and by coverage_strands.classify for the strand lessons (yesno_rule: only this
# family, after the strand's own rules found nothing), so a statement such as "Is 24 a multiple of 6?" is matched in
# whatever strand its lesson is.
YESNO_RULES = [r for r in FAMILY_RULES if r["family"] == "yesno"] + [r for r in STRAND_ONLY_RULES if r["family"] == "yesno"]


def yesno_rule(text, grade, answer=None):
    """the type of the first yesno rule that matches (with its grade), else None. A strand row has no answer here
    (coverage_strands.classify reads the words only): then the rule's answer test is left out, and its words decide."""
    for r in YESNO_RULES:
        if _rule_ok(dict(r, answer_rx=None) if answer is None else r, text, answer):
            if grade in r["grades"].split():
                return r["type"]
    return None


def strand_words(t, text, P):
    """coverage_strands.params_for: the yesno rule's own params for a strand type it routes to (check_multdiv ...: Yes / No
    as the lesson asks), and the lesson's own instruction"""
    Q = {}
    for r in YESNO_RULES:
        if r["type"] == t and r["match_rx"].search(text):
            for name, how in (r.get("params") or {}).items():
                if not isinstance(how, list):
                    Q[name] = how
                    continue
                m = re.search(how[0], text, re.I)
                if m:
                    Q[name] = int(m.group(how[1]).replace(",", "")) if how[2] == "int" else m.group(how[1])
            break
    Q.update(lead_params(t, text, dict(P, **Q)))
    return Q


TF_RX = re.compile(r"True or False", re.I)
YN_RX = re.compile(r"\bIs \w+ (?:right|correct)\?|\bYes or No\b|\| Yes No\b")


def ask_params(t, text, P):
    """the lesson's own question (11 Dec, like the strands' check_* types): a Tiny's-mistake problem that asks
    "Circle True or False." keeps True / False (ask 'tf'), one that asks "Is Tiny right? Yes / No" keeps Yes / No
    (ask 'yesno'); without either it stays "Tiny is wrong. Write ...". A True or False type takes Yes / No the same way."""
    if t.startswith("tiny_"):
        if TF_RX.search(text):
            P["ask"] = "tf"
        elif YN_RX.search(text):
            P["ask"] = "yesno"
        if t == "tiny_count" and re.search(r"\bcounts back\b", text):
            P["back"] = True  # the lesson counts back, so every level does
    elif t.startswith("tf_") and YN_RX.search(text) and not TF_RX.search(text):
        P["ask"] = "yesno"
    elif t == "yn_equiv":
        m = re.search(r"(\d+)/(\d+) equivalent to (\d+)/(\d+)", text)
        if m and int(m.group(2)) > int(m.group(4)):
            P["dir"] = "down"  # the bigger fraction first: "Is 8/12 equivalent to 2/3?"
    return P


def est_tier(t, text, grade, answer):
    """the tier of an estimate problem from its own line (audit, 22 Dec: the size of one number alone put "Is 17 closer to 10
    or to 20?" on a 0 to 20 line, and every "halfway between 600 and 800" on 0 to 1,000). types/estimate.js tierList: for each
    line size s (0: to 10, 1: to 20, 2: to 100, 3: to 1,000 ...) the lines from 0, then the lines that start later (10 to 20,
    600 to 700). None: nothing to read, the size decides."""
    nums = lambda x: [int(v.replace(",", "")) for v in re.findall(r"\d[\d,]*\d|\d", x)]

    def at(s, start, kind):  # kind: the place in the tier list's kinds
        if t == "est_half":  # from 0: picture; later: picture, no picture
            return 0 if s == 0 else 1 + (s - 1) * 3 + (1 + kind if start else 0)
        return kind if s == 0 else 3 + (s - 1) * 6 + (3 if start else 0) + kind

    def line(a, b):
        if a == 0:
            return (0 if b <= 10 else 1 if b <= 20 else len(str(b - 1))), 0
        return (1, 1) if (a, b) == (10, 20) else (len(str(b - a)), 1)  # 40 to 50: a 100-size line, 600 to 700 or 600 to 800: 1,000

    if t == "est_half":
        m = re.search(r"([\d,]*\d)(?: and | to |, , )([\d,]*\d)", text)
        if m:
            a, b = nums(m.group(1))[0], nums(m.group(2))[0]
        else:
            n = nums(answer)
            if not n:
                return None
            h, p = n[0], 1
            while h % (p * 10) == 0 and h > p * 10:
                p *= 10
            if h == 5 * p or h == 10:
                a, b = 0, 2 * h                  # 5, 10, 50, 500: a line from 0
            elif h // p % 10 == 5:
                a, b = h - 5 * p, h + 5 * p      # 650: 600 to 700
            else:
                a, b = h - p, h + p              # 700: 600 to 800; 30: 20 to 40
        s, start = line(a, b)
        return at(s, start, 0)
    if t == "est_closer":
        m = re.search(r"Is ([\d,]+) closer to ([\d,]+) or (?:to )?([\d,]+)", text)
        if not m:
            return None
        n, a, b = (nums(x)[0] for x in m.groups())
        return at(*line(a, b), 1 if abs((n - a) / (b - a) - 0.5) <= 0.2 else 0)
    if t == "est_which":
        m = re.search(r"(?:shows|does) ([\d,]+)", text)
        n = nums(m.group(1))[0]
        k = 1 if re.search(r"\bA B C\b", text) else 0
        if n <= 10:
            return at(0, 0, k)
        if grade == "K":  # K: 10 to 20, a line of 10 (20 to 30), 0 to 100 for 90 and more
            return at(1, 1, k) if n < 20 else at(2, 1, 2 if k else 0) if n < 90 else at(2, 0, k)
        return at(len(str(n)), 0, k)
    if t == "est_arrow":
        ch = re.findall(r"\b[a-d]\) ([\d,]*\d)", text)
        if ch:  # 220,000, 250,000, 280,000: the line 200,000 to 300,000, close choices
            v = [nums(x)[0] for x in ch]
            same = len({str(x)[0] for x in v}) == 1 and len({len(str(x)) for x in v}) == 1
            return at(len(str(max(v))), 1, 2) if same else at(len(str(max(v))), 0, 1)
        m = re.search(r"[Aa]bout ([\d,]*\d)", answer) or re.search(r"close to ([\d,]*\d)", text)
        v = nums(m.group(1)) if m else nums(answer)
        if not v:
            return None
        if v[0] <= 10:
            return at(0, 0, 1)
        if grade == "K":
            return at(1, 1, 1) if v[0] <= 20 else at(2, 1, 1)
        return at(len(str(v[0])), 0, 1)
    return None


def params_for(t, text, grade, answer):
    """the regen params for one lesson problem: grade, the wording's parameters and n, its own number
    (tiers_for() turns n into params.tier)"""
    if t in [x for v in PART_TYPES.values() for x in v if x]:
        import coverage_strands as cs  # here, not at the top: coverage_strands imports this file
        # "| 1 3 1 5": two fractions written with their bars lost
        text = re.sub(r"\| (\d+) (\d+) (\d+) (\d+)\s*$", r"| \1/\2 \3/\4", text) if t == "fractions_compare" else text
        text = re.sub(r"(\d) / (\d)", r"\1/\2", text)
        P = cs.params_for(t, text, grade, answer or "")
        if t == "fractions_compare":
            P.setdefault("kind", "den")  # the fractions are in the picture
            P = {k: P[k] for k in ("grade", "kind", "key") if k in P}  # "a) 2/3 b) 2/9" writes the sign too
        tier = _decimal_tier(t, text, answer or "")
        if tier is not None:
            P.update(tier=tier, key=None)
        return P
    P = dict(grade=grade)
    P.update(wording_params(t, text, answer or ""))
    P["n"] = key_number(t, text, answer)
    # a rule with "nparam" (types/pk_rules.json): the lesson's number goes into that param and the type's own defaultTier
    # puts Same on the tier with that number (never the lowest or the highest), instead of Regen.tierFor's size bands
    r = next((r for r in FAMILY_BY_TYPE.get(t, []) if r.get("nparam") and _rule_ok(r, text, answer or "")), None)
    if r:
        if P["n"] is not None and r.get("number"):
            P[r["nparam"]] = P["n"]
        P["n"] = None
    if t == "nl_draw" and P.get("lv") == "m100" and any(x % 10 for x in _ints(text)):
        P["lv"] = "m1s"  # "Draw arrows to show 25, 29 and 30.": a line in ones (24 to 34), not in tens (audit, 22 Dec)
    if t.startswith("est_") and P.get("tier") is None:
        i = est_tier(t, text, grade, answer or "")
        if i is not None:
            P["tier"], P["n"] = i, None
    return P


def tiers_for(items):
    """items: [(type, params with n)] -> the same params with tier set from n (one node call for all)"""
    import subprocess
    req = [dict(type=t, params={k: v for k, v in P.items() if k not in ("n", "key")}, n=P.get("n"), key=P.get("key")) for t, P in items]
    out = json.loads(subprocess.run(["node", str(Path(__file__).resolve().parent / "tier_for.js")], input=json.dumps(req),
                                    capture_output=True, text=True, check=True).stdout)
    res = []
    for (t, P), tier in zip(items, out):
        Q = {k: v for k, v in P.items() if k not in ("n", "key")}
        if tier is not None:
            Q["tier"] = tier
        res.append(Q)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json")
    a = ap.parse_args()
    rs, skipped = rows()
    by_type, by_grade, total_grade, lessons = Counter(), defaultdict(Counter), Counter(), defaultdict(set)
    samples = defaultdict(list)
    wp = {k: v["type"] for k, v in json.loads((Path(__file__).resolve().parent / "banks" / "wp_tags.json").read_text(encoding="utf-8"))["tags"].items()}
    for r in rs:
        # a word problem tagged by hand (banks/wp_tags.json) counts once, under its bank type
        t = wp.get(f"{r['lesson']}|{r['part']}|{r['n']}") or classify(r["text"], r["grade"], r["answer"])
        total_grade[r["grade"]] += 1
        key = t or "not yet"
        by_type[key] += 1
        by_grade[r["grade"]][key] += 1
        if t:
            lessons[t].add(r["lesson"])
        if len(samples[key]) < 4:
            samples[key].append(r["grade"] + " " + r["lesson"] + " " + r["part"] + ": " + r["text"][:110])
    covered = sum(v for k, v in by_type.items() if k != "not yet")
    res = dict(problems=len(rs), covered=covered, lessons=len(cpv_lessons()), skipped_lessons=skipped,
               by_type=dict(by_type.most_common()), lessons_by_type={k: len(v) for k, v in lessons.items()},
               by_grade={g: dict(c) for g, c in by_grade.items()}, total_by_grade=dict(total_grade), samples=samples)
    print(f"{covered} of {len(rs)} CPV lesson problems ({100 * covered / len(rs):.0f}%) match a generator; {len(skipped)} lessons skipped")
    for k, v in by_type.most_common():
        print(f"  {k:12} {v:5}  lessons: {len(lessons.get(k, ()))}")
    if a.json:
        Path(a.json).write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
