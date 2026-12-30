"""Coverage of the strand plug-ins (Addition and Subtraction, Multiplication and
Division, Fractions, Measurement, Statistics and Data) on their lesson problems.

Same method as coverage.py (its lesson reader, copied with a guard for non-text fields): every lesson
problem (Check, I Do, We Do, You Do, Exit ticket; not the warm-up review) of the
strand's lessons (lessons/intervention/pathways.json, lessons/_kit/defs) is sorted
into one of the strand's generator types, or "not yet".

The rules come from each strand's own rules file, lessons/regen/strands/<name>_rules.json:
    {"strand": "<pathways strand id>",
     "not_yet": "<regex: problems never matched (word problems, reasoning ...)>",
     "rules": [{"type": "<registered type>", "pattern": "<regex>", "grades": "K G1 G2"}, ...]}
The first rule that matches (pattern and grade) wins. Patterns are case-insensitive.

    python3 lessons/regen/coverage_strands.py [--json handoff/regen-strands/coverage.json] [--samples N]
"""
import argparse, contextlib, html, importlib, io, json, re, sys
from pathlib import Path
from collections import Counter, defaultdict

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import coverage as cpv  # noqa: E402  (read only: KIT path; its reader is copied below)
sys.path.insert(0, str(HERE / "strands"))
import multdiv_params  # noqa: E402  (the Multiplication and Division types' own wording and size-class params)
import measure_params  # noqa: E402  (the Measurement types' and the mean's own wording and size-class params)
import clockmoney_params  # noqa: E402  (clock_read and money_count: the lesson's own question, frame and size)
import rulerjug_params  # noqa: E402  (the Measurement picture types: the lesson's wording and its ruler, pitcher, dial or thermometer style)
import compare_params  # noqa: E402  (the PK / K picture comparisons: the lesson's words, objects and Harder kind)
import charts_params  # noqa: E402  (the chart types' params, read from the lesson problem's own picture and words)
import data2_params  # noqa: E402  (the data types: the lesson's own table, line graph or chart, its question and answer form)
import balance_params  # noqa: E402  (the balance types: the lesson's own balance, read from its picture; heavier / lighter, cubes)
import timetable_params  # noqa: E402  (the schedule types: the lesson's own schedule or time line, its question and answer form)
import geometry_params  # noqa: E402  (the geometry types: every wording of the geometry lessons, its answer and its picture)
import heavy_params  # noqa: E402  (heavier / lighter without a balance: two pictures or a child's hands; the lesson's look and words)
import addsub_params  # noqa: E402  (the Addition and Subtraction round 3 types: the lesson's operation, form, kind and its own instruction)
import fractions_params  # noqa: E402  (the Fractions types: the lesson's lettered choices, its order and kind)

GRADE_ORDER = ["PK", "K", "G1", "G2", "G3", "G4", "G5"]


def strand_lessons(strand_id):
    d = json.loads((ROOT / "lessons/intervention/pathways.json").read_text())
    s = [x for x in d["strands"] if x["id"] == strand_id][0]
    return [(r["grade"], L) for r in s["rungs"] for st in r["steps"] for L in st["lessons"]]


def _text(v):
    if isinstance(v, str):
        return v
    if isinstance(v, (list, tuple)):
        return " ".join(_text(x) for x in v)
    return ""


def strand_rows(strand_id):
    """Same reader as coverage.rows() (copied, so that a non-text prompt field is skipped instead of failing)."""
    sys.path.insert(0, str(cpv.KIT))
    import tiny_names as TN
    defs = {}
    for f in sorted((cpv.KIT / "defs").glob("*.py")):
        for m in re.finditer(r'id="([A-Za-z0-9_]+)"', f.read_text()):
            defs.setdefault(m.group(1), f.stem)
    out, skipped = [], []
    for grade, lid in strand_lessons(strand_id):
        try:
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                importlib.import_module("defs")
                try:
                    L = importlib.import_module("defs." + defs[lid]).L
                except AttributeError:  # circular import: load every lesson through lessons.py, then read it
                    sys.modules.pop("defs." + defs[lid], None)
                    importlib.import_module("lessons")
                    L = sys.modules["defs." + defs[lid]].L
        except Exception as e:  # a lesson file that does not import on its own
            skipped.append((lid, type(e).__name__))
            continue
        for part in ["prereq", "ido", "wedo", "youdo", "exit"]:
            for k, p in enumerate(L.get(part) or []):
                if not isinstance(p, dict):
                    continue
                t = _text(p.get("prompt")) + " | " + _text(p.get("work") or p.get("q"))
                # a find-the-mistake problem's local name reads as "Tiny" (the rules and params know that one word)
                t = TN.canon_problem(L, part, k, t)
                svg = TN.canon_problem(L, part, k, _text(p.get("svg"))) + " " + " ".join(re.findall(r"<svg.*?</svg>", t, flags=re.S))
                pic = PicNums(pic_numbers(svg))
                pic.svg = svg
                t = re.sub(r"<svg.*?</svg>", "[PIC]", t, flags=re.S)
                t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t))).strip()
                ans = p.get("a")
                ans = TN.canon_problem(L, part, k, ans) if isinstance(ans, str) else ans
                out.append(dict(grade=grade, lesson=lid, part=part, n=k, text=t, answer="" if ans is None else html.unescape(_text(ans) if not isinstance(ans, (int, float)) else str(ans)),
                                pic=pic, pictext=PicText(pic_text(svg), svg)))
                out[-1]["pictext"].answer = out[-1]["answer"]
    return out, skipped


class PicNums(list):
    """pic_numbers, and the picture itself (.svg) for the chart types, which read their params from it"""
    svg = ""


class PicText(str):
    answer = ""  # the lesson's answer (the geometry types read it: a line or a point, a flat shape or a 3D shape)
    """pic_text, and the picture itself (.svg): a chart rule's match stands only when the picture reads as a chart"""
    def __new__(cls, text, svg=""):
        o = str.__new__(cls, text)
        o.svg = svg
        return o


class PicRule:
    """a rule that also reads the lesson problem's picture: "pattern" on the words and "pic" on the picture's own text
    (its SVG labels in order, pic_text: "1 3 6 = × 2 × 2" for 1/3 = ?/6). Its search() on the words alone never matches,
    so a caller that has no picture (a paper problem) never gets it; classify(..., pic=row["pictext"]) does."""
    def __init__(self, pattern, pic):
        self.rx, self.pic = re.compile(pattern, re.I), re.compile(pic)

    def search(self, text):
        return None

    def match(self, text, pic):
        return bool(pic) and self.rx.search(text) is not None and self.pic.search(pic) is not None


def _rules(d):
    return [(r["type"], PicRule(r["pattern"], r["pic"]) if r.get("pic") else re.compile(r["pattern"], re.I),
             set(r.get("grades", " ".join(GRADE_ORDER)).split())) for r in d["rules"]]


def load_rules(f):
    """a strand's rules; an add-on rules file's ("addon_for": the chart types) go first in each strand it names"""
    d = json.loads(f.read_text())
    # a strand's extra rules files (strands/<name>_rules.part.json, "strand" the same): read with it, first, so a strand
    # keeps one rules file name (and one row) in every report while its picture families live in their own files
    for x in sorted(f.parent.glob("*_rules.part.json")):
        e = json.loads(x.read_text())
        if e.get("strand") == d.get("strand"):
            d = dict(d, rules=e["rules"] + d["rules"])
    nyet = re.compile(d["not_yet"], re.I) if d.get("not_yet") else None
    rules = _rules(d)
    for g in sorted(f.parent.glob("*_rules.json")):
        if g != f:
            e = json.loads(g.read_text())
            if d["strand"] in e.get("addon_for", ()):
                rules = _rules(e) + rules
    return d["strand"], nyet, rules


def rules_files(folder=None):
    """the strands' own rules files (an add-on rules file is read through load_rules of the strands it names)"""
    return [f for f in sorted((folder or HERE / "strands").glob("*_rules.json")) if not json.loads(f.read_text()).get("addon_for")]


# "Circle True or False for each one." (also "Circle True or False." with 2 to 4 lines): the checkall_* types (3 lines
# on one card, each with its own True and False). Each line is sorted into a kind; the card's kind is the kind of at least
# 2 lines, and the other lines are of that kind or a close one (a place value line on a compare card ...). Sums of one
# kind (a op b = c) and, from Tim's 5 Dec answer, statements: compare decimals (0.09 > 0.1), place value words
# (3 tenths = 0.03), a fraction of an amount (1/3 of 33 = 11, If 1/5 is 4, the whole is 20), fractions and decimals
# (1/4 = 0.25). Read before the strands' "not yet" rules, which leave out True or False problems.
_N = r"\d{1,3}(?:,\d{3})*"
_D = r"\d{1,3}(?:,\d{3})*(?:\.\d+)?"
_DP = r"\d{1,3}(?:,\d{3})*\.\d+"
_F = r"\d+/\d+"
_FS = r"(?:\d+ )?\d+(?:/| )\d+"          # a fraction as the lesson text reads it: 3/4, or stacked "3 4", or "1 2 10"
_PW = r"\d+ (?:ones?|tenths?|hundredths?|thousandths?)(?: and \d+ (?:ones?|tenths?|hundredths?|thousandths?))*"
LINE_KINDS = [
    ("checkall_addsub", rf"{_N} [+−] {_N} = {_N}", "K G1 G2 G3 G4"),
    ("checkall_multdiv", rf"{_N} [×÷] {_N} = {_N}", "G2 G3 G4 G5"),
    ("checkall_decimal", rf"(?:{_D}) [+−×÷] (?:{_D}) = (?:{_D})", "G3 G4 G5"),
    ("checkall_fraction", rf"{_F} [+−] {_F} = {_F}|(?:\d+ )?{_F} × \d+ = (?:\d+ )?{_F}|\d+ {_F}|{_F} ÷ \d+ = {_F}", "G4 G5"),
    ("checkall_compare", rf"(?=.*\d\.\d)(?:{_D}) [<>=] (?:{_D})", "G3 G4 G5"),
    ("checkall_pvwords", rf"(?:{_D}|{_PW}) = (?:{_D}|{_PW})", "G3 G4 G5"),
    ("checkall_fracof", rf"{_F} of {_N} = {_N}|If {_F} is {_N}, the whole is {_N}\.", "G3 G4 G5"),
    ("checkall_fracdec", rf"{_FS} = (?:\d+ ÷ \d+ = )?{_DP}|{_DP} = {_FS}", "G3 G4 G5"),
]
# a minority line of a close kind is fine (the card is about that topic); any other line leaves the card out
CLOSE = {"checkall_pvwords": {"checkall_compare"}, "checkall_compare": {"checkall_pvwords"}, "checkall_fracdec": {"checkall_compare"}}
_FD_CMP = re.compile(rf"(?:{_FS}) [<>] {_DP}|{_DP} [<>] (?:{_FS})")


def line_kinds(x):
    ks = {t for t, rx, g in LINE_KINDS if re.fullmatch(rx, x)}
    if "checkall_pvwords" in ks and not re.search(r"[a-z]", x):
        ks.discard("checkall_pvwords")  # 0.5 = 0.50 is a compare line
    if _FD_CMP.fullmatch(x):
        ks.add("checkall_compare")  # 94/200 > 0.37: a fraction and a decimal compared
    if "checkall_addsub" in ks or "checkall_multdiv" in ks:
        ks -= {"checkall_compare", "checkall_pvwords"}
    return ks


def for_each_lines(text):
    m = re.match(r"\s*(?:Circle True or False for each one\.|Circle True or False\.|True or false\? Circle\.) \| (.*)$", text)
    if not m:
        return None
    lines = [x.strip() for x in m.group(1).split("True False") if x.strip()]
    if not 2 <= len(lines) <= 4 or m.group(1).count("True False") != len(lines):
        return None
    return lines


def no_tier_for(t, lines, grade):
    """True when the card's sentences are of a kind its type has no tier for (they would regenerate as another kind)"""
    for x in lines:
        m = re.fullmatch(r"([\d,.]+) ([+−×÷]) ([\d,.]+) = ([\d,.]+)", x)
        if not m:
            continue
        a, op, b = float(m.group(1).replace(",", "")), m.group(2), m.group(3).replace(",", "")
        if t == "checkall_addsub" and a >= 100 and float(b) < 10:
            return True  # 367 + 5 across a 10: no tier adds ones to a 3-digit number with an exchange
        if t == "checkall_decimal" and op in "×÷" and b not in ("10", "100", "1000"):
            if op == "÷" and "." in b:
                return True  # 5.6 ÷ 0.7: no tier divides by a decimal
            if "." not in b and grade != "G5":
                return True  # a decimal × or ÷ a whole number: the G5 tier only
    return False


def for_each(text, grade):
    lines = for_each_lines(text)
    if not lines:
        return None
    kinds = [line_kinds(x) for x in lines]
    for t, rx, grades in LINE_KINDS:
        if grade not in grades.split() or t == "checkall_decimal" and not re.search(r"\d\.\d", " ".join(lines)):
            continue  # decimal sentences: at least one decimal
        n = sum(t in k for k in kinds)
        if n == len(lines) or (n >= 2 and n >= len(lines) - 1 and all(t in k or k & CLOSE.get(t, set()) for k in kinds)):
            return t if no_tier_for(t, [x for x, k in zip(lines, kinds) if t in k], grade) is False else None
    return None


# One-step multiply or divide word problems (multdiv_story, G2 to G5): two numbers in the story, one question, and the
# question says the kind. Only for lesson problems no other rule takes (read last), and only in the strand with the type.
STORY_NOT = re.compile(r"QR|\bleft\b|more|fewer|remainder|Draw|Explain|Which|times as|cost|minutes|hours|\b(?:km|cm|kg|ml|m)\b|\bof\b|"
                       r"Show|Write|\br\b|menu|combination|sandwich|meals|edges|Estimate|Round|\?.*\?|[×÷+−=]", re.I)
STORY_KINDS = [  # (kind, the story must say, the question)
    ("needed", r"", r"How many \w+(?: \w+)? (?:are|is) needed\?|How many \w+ do (?:we|you|they) need\?|How many \w+ does \w+ need"),
    ("full", r"", r"How many full \w+"),
    ("share", r"\b(?:shares?|equally|equal)\b", r"(?:in|on|at) each \w+\?$|does each \w+ get\?$|How many each\?$"),
    ("group", r"\b(?:(?:in|on|at) each|holds|takes|seats)\b", r"^How many \w+(?: can \w+ fill| does \w+ fill| are there)?\?$"),
    ("mul", r"\beach\b|\b(?:has|holds|seats) \d|\d \w+ in a \w+", r"in all\?$|altogether\?$|can go\?$|are in \d+ \w+\?$|do \d+ \w+ have\?$|^How many \w+ are there\?$"),
]


def story_kind(text, grade):
    story = re.split(r" \|(?: |$)", text)[0].strip()  # "... needed? |" (no answer frame) is a story too
    if grade not in ("G3", "G4", "G5") or STORY_NOT.search(story) or not story.endswith("?") or re.search(r"himself|herself", story):
        return None
    ns = [int(x.replace(",", "")) for x in re.findall(r"\d[\d,]*", re.sub(r"\b1 (?=\w+ (?:holds|seats|takes|has)\b)", "", story))]  # "1 box holds 18": each box
    if len(ns) != 2 or min(ns) < 2:
        return None
    big, small = max(ns), min(ns)
    q = re.split(r"(?<=[.!?])\s+", story)[-1]
    for kind, need, qrx in STORY_KINDS:
        if re.search(need, story) and re.search(qrx, q):
            if kind == "mul" and q.endswith("are there?") and not re.search(r"has \d+ (\w+)\. How many \1 are there\?$", story):
                return None  # "Each box has 8 pencils. How many pencils are there?" multiplies; "How many boxes are there?" does not
            if kind == "group" and big % small:
                kind = "full" if re.search(r"fill\?$", q) else None  # How many bags can Ron fill? (615 candies, 4 in each)
            if kind == "share" and big % small or kind in ("needed", "full") and not big % small:
                return None
            return kind
    return None


def classify(text, grade, nyet, rules, pic=""):
    """the strand's own rules (_classify), then the shared Yes / No and True / False family (coverage.yesno_rule, L2 round 2)"""
    return _classify(text, grade, nyet, rules, pic) or cpv.yesno_rule(text, grade)


def _classify(text, grade, nyet, rules, pic=""):
    """pic: the picture's own text (row["pictext"]), for the rules with a "pic" pattern (read first: they are narrow, the
    words alone are only "Complete. [PIC]")"""
    fe = for_each(text, grade)
    if fe:
        return fe
    if pic:
        for t, rx, grades in rules:
            if isinstance(rx, PicRule) and grade in grades and rx.match(text, pic) and _chart_ok(t, text, pic):
                return t
    story = "multdiv_story" if any(t == "multdiv_story" for t, rx, g in rules) and story_kind(text, grade) else None
    if nyet and nyet.search(text):
        return story
    for t, rx, grades in rules:
        if t != "multdiv_story" and rx.search(text) and grade in grades and _chart_ok(t, text, pic):
            return t
    return story


def _chart_ok(t, text, pic):
    """a chart type's match stands only when its params read from the picture (a dual bar chart, a chart of one bar
    and a question the generator does not ask are left out)"""
    if t.startswith("bal_"):
        return balance_params.ok(t, text, getattr(pic, "svg", ""))  # one tipped (or level) balance of the lesson's own kind
    if t.startswith("tt_"):
        return timetable_params.ok(t, text, getattr(pic, "svg", ""))  # one of the lessons' schedules, or a time line
    if t.startswith("hv_"):
        return heavy_params.ok(t, text, getattr(pic, "svg", ""))  # no balance; hv_hands: the child holding two things
    if t.startswith("geo_"):
        return geometry_params.ok(t, text, pic)  # one of the lessons' own wordings, with an answer and a picture the type makes
    if t.startswith("data_"):
        return data2_params.ok(t, text, getattr(pic, "svg", ""))  # a table, line graph, chart or group of things of the lessons' own kind
    return not t.startswith("chart_") or bool(charts_params.wording(t, text, getattr(pic, "svg", "")))


# ---------------------------------------------------------------- level rules (like coverage.py params_for / tiers_for)
# A strand lesson problem regenerates at its own size: params_for reads the wording's parameters (an op, 1/10/100 more,
# greatest first ...) and the size key of its numbers; tiers_for turns the key into params.tier (Regen.tierForSize), so
# Same stays near the lesson problem's numbers and Easier / Harder step one tier from there.
NUM_RX = re.compile(r"\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?")
MINUS = "−"


def band(n):
    n = abs(n)
    return 0 if n <= 5 else 1 if n <= 10 else 2 if n <= 20 else 3 if n <= 99 else 2 + len(str(int(n)))


def pic_numbers(svg):
    """the numbers a lesson problem's picture shows (its SVG text labels: 3/10, 0.96, 5 ...), for a problem whose words have
    none ("What fraction is shaded?", a part-whole model)"""
    labels = re.findall(r"<text\b[^>]*>(.*?)</text>", svg or "", flags=re.S)
    return [x for lab in labels for x in NUM_RX.findall(html.unescape(re.sub(r"<[^>]+>", " ", lab)))]


def pic_text(svg):
    """the picture's own text, its SVG labels in order ("1 3 6 = × 2 × 2"), for the rules with a "pic" pattern"""
    labels = re.findall(r"<text\b[^>]*>(.*?)</text>", svg or "", flags=re.S)
    return " ".join(x for x in (re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", lab))).strip() for lab in labels) if x)


# an addition or subtraction calculation (its second number may be the next one's first: "18 + 2 = 20 + 5")
CALC_RX = re.compile(r"(?<![\d,.])(\d[\d,]*) ([+−]) (?=(\d[\d,]*)(?![\d,]*[./]\d))")
CALC_TYPES = {"addsub_tens", "addsub_column", "addsub_objects", "addsub_numberline", "check_addsub", "addsub_balance", "addsub_add",
              "addsub_sub2", "addsub_double", "addsub_doubleis2"}


def main_calc(text, claim=False):
    """(a, op, b): the lesson problem's own calculation, the instruction's ("Find 18 + 7. | 18 + 2 = 20 + 5 =") or else the
    biggest one under it ("70 + 20 = 700 + 200 ="); None when there is none"""
    first, _, rest = text.partition(" | ") if " | " in text else (text.lstrip("| "), "", "")
    if not claim:
        first = re.sub(r"(?<![\d,])\d[\d,]* [+−] \d[\d,]* = \d[\d,]*", " ", first)  # a fact it gives, not the problem
    for s in (first, rest or text):
        cs_ = [(int(a.replace(",", "")), op, int(b.replace(",", ""))) for a, op, b in CALC_RX.findall(s)]
        cs_ = [c for c in cs_ if c[1] == "+" or c[0] >= c[2]]
        if cs_:
            return max(cs_, key=lambda c: c[0] + c[2] if c[1] == "+" else c[0])
    return None


def calc_key(text, claim=False):
    """"exchanges (0, 1, 2 or more) | band of the biggest number, the answer too" of that calculation (regen.js calcKey):
    a lesson on "418 + 7 across a 10" regenerates with an exchange, and "212 + 147, no exchange" without one"""
    c = main_calc(text, claim)
    if not c:
        return None
    top = c[0] + c[2] if c[1] == "+" else c[0]
    return f"{min(2, addsub_params._exch(c[0], c[2], c[1])) if top > 10 else 0}|{band(top)}"  # within 10 is never an exchange


def pic_calc(pictext, answer):
    """(a, op, b) of a column sum drawn as a picture, one digit in each box ("H T O 3 6 2 2 0 5 +", answer 567): the
    split of its digits that gives the answer"""
    m = re.fullmatch(r"(?:[A-Za-z]+ )*((?:\d[ ,]*)+)([+−])", (pictext or "").strip())
    nums = [int(x.replace(",", "")) for x in re.findall(r"\d[\d,]*", answer or "")]
    if not m or not nums:
        return None
    d, op = re.sub(r"\D", "", m.group(1)), m.group(2)
    for i in range(len(d) - 1, 0, -1):
        a, b = int(d[:i]), int(d[i:])
        if (a + b if op == "+" else a - b) in nums and a >= 10:
            return a, op, b
    return None


def size_key(text):
    """"band of the biggest number | most decimal places" of the lesson problem's numbers (regen.js sizeKey)"""
    tk = NUM_RX.findall(re.sub(r"\b1 whole\b", " ", text.replace("[PIC]", " ")))  # "1 whole" is the unit, not the size
    if not tk:
        return None
    mx = max(float(x.replace(",", "")) for x in tk)
    dp = max((len(x) - x.index(".") - 1 for x in tk if "." in x), default=0)
    return f"{band(mx)}|{dp}"


def _sign(text, plus="+", minus=MINUS):
    """the one operation the text uses, or None when it uses both or neither"""
    a = bool(re.search(r"\d\s*\+\s*\d|\badd\b", text, re.I))
    b = bool(re.search(r"\d\s*[−-]\s*\d|\bsubtract|take away", text, re.I))
    return plus if a and not b else minus if b and not a else None


def _fracs(text):
    return [(int(w) if w else 0, int(n), int(d)) for w, n, d in re.findall(r"(?:(\d+) )?(\d+)/(\d+)", text)]


def wording_params(t, text):
    P = {}
    first = text.split(" | ")[0] if text.split(" | ")[0].strip() else text
    if t == "addsub_moreless":
        m = re.search(r"\b(1|10|100) (more|less)\b", text)
        if m:
            P.update(d=int(m.group(1)), op=m.group(2))
    elif t in ("addsub_objects", "addsub_numberline", "addsub_column", "addsub_estimate", "addsub_tens"):
        op = _sign(first) or _sign(text)
        if op:
            P["op"] = op
        if t == "addsub_tens":
            m = re.search(r"[\d,]+ ?[+−-] ?([\d,]+)", text)
            if m:
                c = main_calc(text)
                b = str(c[2]) if c else m.group(1).replace(",", "")
                if len(b.strip("0")) == 1 and b.rstrip("0") == b.strip("0"):
                    P["unit"] = 10 ** (len(b) - len(b.rstrip("0")))
    elif t in ("fractions_addsub", "fractions_dec_addsub"):
        op = _sign(first) or _sign(text)
        if op:
            P["op"] = op
        fr = _fracs(text)
        if t == "fractions_addsub" and len(fr) >= 2:
            P["mix"] = 1 if any(w for w, n, d in fr[:2]) else 0
            a, b = fr[0][2], fr[1][2]
            P["rel"] = "same" if a == b else "tenhund" if {a, b} == {10, 100} else "related" if max(a, b) % min(a, b) == 0 else "any"
    elif t in ("multdiv_fact", "multdiv_tens", "fractions_dec_muldiv"):
        m = re.search(r"\d\s*(×|÷)\s*\d", text)
        if m:
            P["op"] = m.group(1)
    elif t == "multdiv_double":
        if re.search(r"\bhalve|\bhalf\b", text, re.I) and not re.search(r"\bdouble", text, re.I):
            P["op"] = "half"
    elif t == "fractions_dec_shift":
        m = re.search(r"(×|÷) ?(10|100|1,000)\b", text)
        if m:
            P.update(op=m.group(1), power=len(m.group(2).replace(",", "")) - 1)
    elif t in ("fractions_order", "fractions_dec_order"):
        if re.search(r"greatest to (smallest|least)|largest to smallest|greatest first|descending", text, re.I):
            P["dir"] = "down"
        if t == "fractions_order" and re.search(r"\b(?:ascending|descending) order", text, re.I):
            P["word"] = "order"  # keep the lesson's word: "Write the fractions in ascending order."
    elif t == "fractions_dec_convert":
        if re.search(r"as a fraction|to a fraction|fraction form", text, re.I):
            P["dir"] = "tofrac"
    elif t.startswith("check_") or t.startswith("checkall_"):
        # the lesson's own words (Tim, 5 Dec): "Is Tiny right?" regenerates as Yes / No, otherwise True or False
        if re.search(r"\bIs \w+ (right|correct)\?", text) and not re.search(r"True or False", text, re.I):
            P["ask"] = "yesno"
        elif t.startswith("check_as") and re.search(r"\bYes\b", text):
            P["ask"] = "yesno"  # "Are 18 and 92 complements to 100? | Yes / No"
        if t.endswith("_fraction") and re.search(r"\d+ \d+/\d+ × \d", text):
            P["k"] = "mixtimes"  # a mixed number times a whole number
        elif t.endswith("_fraction") and re.search(r"\d/\d+ ÷ \d", text):
            P["k"] = "divint"  # a fraction divided by a whole number
        elif t.endswith("_fraction") and re.search(r"\d/\d+ × \d|\d × \d+/\d", text):
            P["k"] = "times"  # a fraction times a whole number (the tier field k)
        if t.startswith("checkall_"):
            P.update(card_params(t, for_each_lines(text) or []))
        if t.endswith("_addsub"):
            # big sentences: place (add or take a ones, tens or hundreds number) or an exchange with D digits (tier field k)
            ss = [(int(a.replace(",", "")), int(b.replace(",", ""))) for a, b in re.findall(r"([\d,]+) [+\u2212] ([\d,]+) =", text)]
            if ss and max(max(a, b) for a, b in ss) >= 100:
                if all(len(str(b).strip("0")) == 1 for a, b in ss):
                    P["k"] = "place"
                else:
                    P["k"] = f"{len(str(max(max(a, b) for a, b in ss)))}dx"
    elif t == "multdiv_story":
        P["kind"] = story_kind(text, "G3")
    elif t == "fractions_dec_shaded":
        if re.search(r"as a fraction", text, re.I):
            P["as"] = "fraction"
    return P


def card_params(t, lines):
    """the 3-sentence card's own kind (tier field k) and its one operation (Tim, 5 Dec: a subtraction lesson gets only
    subtraction sentences)"""
    P, own = {}, [x for x in lines if t in line_kinds(x)]
    ops = {o for x in own for o in re.findall(r" ([+−×÷]) ", x)}
    if t == "checkall_addsub" and len(ops) == 1:
        P["op"] = ops.pop()
    if t == "checkall_decimal" and len(ops) == 1 and ops <= {"×", "÷"}:
        P["op"] = ops.pop()  # x or / only (the tiers keep that operation)
    sums = [re.fullmatch(r"([\d,.]+) ([+−×÷]) ([\d,.]+) = ([\d,.]+)", x) for x in own]
    sums = [(float(m.group(1).replace(",", "")), m.group(2), m.group(3).replace(",", "")) for m in sums if m]
    if t == "checkall_addsub" and sums and all(a % 10 == 0 and float(b) % 10 == 0 and max(a, float(b)) < 100 for a, o, b in sums):
        P["k"] = "tens"  # 20 + 70 = 90, 60 - 20 = 40
    if t == "checkall_multdiv" and sums:
        if all(a % 10 == 0 or float(b) % 10 == 0 for a, o, b in sums) and not all(max(a, float(b)) <= 12 for a, o, b in sums):
            P["k"] = "x10"  # 60 x 30, 4,800 / 60: multiples of 10 (the nearest tier: x by 10, 100, 1,000)
        elif all((o == "×" and a <= 12 and float(b) <= 12) or (o == "÷" and float(b) <= 12 and a <= 144) for a, o, b in sums):
            P["k"] = "f25" if all({a, float(b)} & {2, 5} for a, o, b in sums if o == "×") else "fact"
    if t == "checkall_decimal" and "op" not in P and sums and all(o in "×÷" and "." not in b and b not in ("10", "100", "1000") for a, o, b in sums):
        P["k"] = "dint"  # 0.12 x 9, 9.6 / 4: a decimal x or / a whole number
    if t == "checkall_compare":
        dps = [[len(d) for d in re.findall(r"\.(\d+)", x)] for x in own]
        m = max(max(d) for d in dps if d)
        mix = any(len(set(d + [0] * (2 - len(d)))) > 1 for d in dps if d)
        P["k"] = f"d{m - 1}{m}" if mix and m > 1 else f"d{m}"
    elif t == "checkall_pvwords":
        pl = [w for x in own for w in re.findall(r"\b(tenths?|hundredths?|thousandths?)\b", x)]
        P["k"] = ["tenths", "hundredths", "thousandths"][max(["ten", "hun", "tho"].index(w[:3]) for w in pl)] if pl else "hundredths"
    elif t == "checkall_fracof":
        if any("the whole is" in x for x in own):
            P["k"] = "whole"
        else:
            P["k"] = "unit" if all(re.match(r"1/", x) for x in own) else "nonunit"
    elif t == "checkall_fracdec":
        cat = []
        for x in own:
            m = re.search(r"(?:\d+ )?\d+(?:/| )(\d+)(?: =|$)", x)
            if m:
                d = int(m.group(1))
                cat.append("tenths" if d == 10 else "hundredths" if d == 100 else "halves" if d in (2, 4, 5) else "eighths" if d == 8 else None)
        cat = [c for c in cat if c]
        if cat:
            P["k"] = Counter(cat).most_common(1)[0][0]
    return P


def params_for(t, text, grade, answer="", pic=()):
    """grade, the wording's parameters and key (the lesson problem's size; tiers_for turns it into params.tier).
    When the words have no numbers (they live in the picture: "What fraction is shaded?", a part-whole model, a column
    sum drawn as an SVG), the size is read from the picture's numbers and the lesson's own answer, as CPV reads its
    answer (coverage.key_number) and as regen.js sizeKey falls back to a generated problem's answer."""
    P = dict(grade=grade)
    if t in cpv.GRADES or t.startswith("yn_"):  # a CPV type in a strand's rules (sequence, times10 ...) reads its wording like the CPV lessons do
        P.update(cpv.wording_params(t, text, answer or "") if t == "sequence" else cpv.wording_params(t, text))
        P["n"] = cpv.key_number(t, text, "" if re.search(r"\d", text) and t != "sequence" else answer or "")  # the answer only when the words have no number (a track: always, "Count in 4s." gives only the step)
        if t.startswith("yn_"):
            P["key"] = None  # sized by n (Regen.tierFor), as the CPV types are
        return P
    P.update(wording_params(t, text))
    if t.startswith("multdiv_"):
        P.update(multdiv_params.wording(t, text))  # h, m, factor/parts, op, dir and the size class (c, k, big)
    if t.startswith("chart_"):
        P.update(charts_params.wording(t, text, getattr(pic, "svg", ""), answer))  # the chart's look, values' scale, question
    if t.startswith("data_"):
        P.update(data2_params.wording(t, text, getattr(pic, "svg", "")))  # the lesson's own table or graph, its question and form
        P["key"] = None  # Same is always the lesson's level (tier 1)
        return P
    if t.startswith("measure_") or t == "stats_mean":
        P.update(measure_params.wording(t, text))  # units, question words, kind and the size class (s; af for the ladder types)
    if t in ("clock_read", "money_count", "clock_match", "time_words", "time_digital", "time_ampm"):
        P.update(clockmoney_params.wording(t, text, answer, pic))  # the lesson's question, answer frame and size (s, af)
    if t.startswith("rj_"):
        P.update(rulerjug_params.wording(t, text, answer, pic))  # the lesson's ruler, pitcher, dial or thermometer style; af, st
    if t.startswith("bal_"):
        P.update(balance_params.wording(t, text, answer, pic, grade))  # the lesson's balance style, question and tier
        P["key"] = None  # the tier is set here (no numbers to size it by)
        return P
    if t.startswith("tt_"):
        P.update(timetable_params.wording(t, text, answer, pic, grade))  # the lesson's schedule or time line, question, form tier
        P["key"] = None
        return P
    if t.startswith("geo_"):
        P.update(geometry_params.wording(t, text, answer, getattr(pic, "svg", ""), grade))  # the look, the size and the lesson's own instruction
        P["key"] = None  # the tier is set here
        return P
    if t.startswith("hv_"):
        P.update(heavy_params.wording(t, text, answer, pic, grade))  # the lesson's look (K boxes, PK lettered boxes, side by side), ask, tier
        P["key"] = None  # the tier is set here (no numbers to size it by)
        return P
    if t in ("cmp_length", "cmp_height", "cmp_capacity"):
        P.update(compare_params.wording(t, text, answer, pic, grade))  # the lesson's words, objects, K letters, Harder kind (tier)
    P.update(cpv.strand_words(t, text, P))  # a yesno rule's own params, the lesson's own instruction (L2 round 2)
    if t.startswith("addsub_") or t == "check_addsub":
        P.update(addsub_params.wording(t, text, answer, getattr(pic, "svg", "")))  # op, form, kind (tier field k) and the lesson's own instruction
    if t in ("fractions_compare", "fractions_order"):
        k = frac_kind(t, _fracs(text) if len(_fracs(text)) >= 2 else _fracs(answer or ""))
        if k:
            P["kind"] = k
    P["key"] = size_key(_size_text(t, text)) or size_key(" ".join(pic or ()) + " " + (answer or ""))
    ck = calc_key(text, t == "check_addsub") if t in CALC_TYPES else None
    if t == "addsub_column" and not ck:
        c = pic_calc(pic_text(getattr(pic, "svg", "")), answer)
        if c:
            P["key"], ck, P["op"] = f"{band(c[0])}|0", calc_key("%d %s %d" % c), c[1]
    if ck:
        P["key"] = (size_key(_size_text(t, text)) or P["key"]) + "|" + ck  # its exchanges and its answer's size too
    if t.startswith("multdiv_") or t == "check_multdiv":
        P.update(multdiv_params.own_tier(t, text, grade))  # the lesson's own two numbers (the size key sees only the bigger one)
        if "tier" in P:
            P["key"] = None
    if t == "fractions_dec_shaded" and answer:
        # the picture is the problem: its size is the answer's (a decimal, or a fraction when it asks for one), as
        # regen.js sizeKey reads a generated picture problem's answer; the words' "1 hundredth", "/100" are not its size
        toks = [x for x in NUM_RX.findall(re.sub(r"\(.*?\)", " ", answer))]
        dec = [x for x in toks if "." in x]
        frac = [x for x in re.findall(r"\d+/\d+", answer)]
        k = size_key(" ".join(frac)) if P.get("as") == "fraction" and frac else size_key(" ".join(dec)) if dec else None
        P["key"] = k or P["key"]
    if t.startswith("fractions_"):
        P.update(fractions_params.wording(t, text, answer, pic, P))  # lettered choices (form, nch, key), times_whole order / kind
    if t == "fractions_dec_sequence" and re.search(r"\bin tenths\.", text):  # one tenth at a time, the easiest level (audit, 22 Dec)
        P["tier"] = 0
    if t == "fractions_dec_round":  # the place the lesson rounds to is a tier field (audit, 22 Dec: "6.47 to the nearest whole number" kept)
        m = re.search(r"whole number|(\d) decimal places?|nearest (tenth|hundredth)", text)
        if m:
            P["to"] = int(m.group(1)) if m.group(1) else {"tenth": 1, "hundredth": 2}.get(m.group(2), 0)
    return P


def frac_kind(t, fr):
    """the kind of fractions compared or ordered (the tier field kind, so Same keeps it): the same denominator (3/10 and
    7/10), the same numerator (2/9, 2/7), related denominators (3/4 and 5/8), any, or (compare) more than 1. From the words'
    fractions, else the lesson's answer (a picture problem: "Use the bars. Write < or >.", answer 3/10 < 7/10)."""
    fr = fr[:2] if t == "fractions_compare" else fr
    if len(fr) < 2:
        return None
    if t == "fractions_compare" and any(w or n >= d for w, n, d in fr):
        return "big"
    if any(w for w, n, d in fr):
        return None
    ds, ns = {d for w, n, d in fr}, {n for w, n, d in fr}
    if len(ds) == 1:
        return "den"
    if len(ns) == 1:
        return "num"
    if all(max(ds) % d == 0 for d in ds):
        return "rel"
    return "any" if t == "fractions_compare" else None


# a whole-number fact or bond a decimal problem leans on ("I know 34 + 15 = 49. Use it to add. 0.34 + 0.15",
# "75 + [] = 100. 0.75 + [] = 1", "13 × 2 = [], 1.3 × 0.2 = []"): a help, not the problem's size
_WHOLE_SENTENCE = re.compile(r"(?<![\d.,])\d[\d,]*(?: [+−×÷] (?:\d[\d,]*(?![\d,]|\.\d))?)+ ?=(?: ?\d[\d,]*(?![\d,]|\.\d))?|\bbonds? to [\d,]+")


def _size_text(t, text):
    if t == "addsub_three":  # "5 + 9 + 1 = 15": sized by its numbers, not by a total the lesson shows
        m = re.search(r"\d+ \+ \d+ \+ \d+", text)
        if m:
            return m.group(0)
    text = re.sub(r"\b(?:next|missing|first|last) \d (?:terms|numbers)\b", " ", text)  # "Find the next 2 terms": a count, not a size
    if t.startswith("fractions_dec_") and re.search(r"\d\.\d", text):
        cut = _WHOLE_SENTENCE.sub(" ", text)
        if re.search(r"\d", cut):
            return cut
    return text


def tiers_for(items):
    """items: [(type, params with key or n)] -> the same params with tier set (one node call for all)"""
    import subprocess
    req = []
    for t, P in items:
        Q = {k: v for k, v in P.items() if k not in ("n", "key")}
        req.append(dict(type=t, params=Q, n=P.get("n"), key=P.get("key")))
    out = json.loads(subprocess.run(["node", str(HERE / "tier_for.js")], input=json.dumps(req), capture_output=True, text=True,
                                    check=True).stdout)
    res = []
    for r, tier in zip(req, out):
        Q = dict(r["params"])
        if tier is not None:
            Q["tier"] = tier
        res.append(Q)
    return res


def wp_tags():
    """lessonId|part|n -> the word-problem bank type of its hand tag (lessons/regen/banks/wp_tags.json)"""
    tags = json.loads((HERE / "banks" / "wp_tags.json").read_text(encoding="utf-8"))["tags"]
    return {k: v["type"] for k, v in tags.items()}


def run(f, nsamples):
    strand, nyet, rules = load_rules(f)
    rs, skipped = strand_rows(strand)
    by_type, by_grade, total_grade, lessons = Counter(), defaultdict(Counter), Counter(), defaultdict(set)
    samples = defaultdict(list)
    wp = wp_tags()
    for r in rs:
        # a word problem tagged by hand (banks/wp_tags.json) counts once, under its bank type, before the strand's rules
        t = wp.get(f"{r['lesson']}|{r['part']}|{r['n']}") or classify(r["text"], r["grade"], nyet, rules, r.get("pictext", ""))
        key = t or "not yet"
        total_grade[r["grade"]] += 1
        by_type[key] += 1
        by_grade[r["grade"]][key] += 1
        if t:
            lessons[t].add(r["lesson"])
        if len(samples[key]) < nsamples:
            samples[key].append(r["grade"] + " " + r["lesson"] + " " + r["part"] + " " + str(r["n"] + 1) + ": " + r["text"][:120])
    covered = sum(v for k, v in by_type.items() if k != "not yet")
    share = {g: f"{sum(v for k, v in by_grade[g].items() if k != 'not yet')} of {total_grade[g]}" for g in GRADE_ORDER if total_grade[g]}
    return dict(strand=strand, rules_file=str(f.relative_to(ROOT)), problems=len(rs), covered=covered,
                percent=round(100 * covered / len(rs)) if rs else 0, lessons=len(strand_lessons(strand)),
                skipped_lessons=skipped, by_type=dict(by_type.most_common()),
                lessons_by_type={k: len(v) for k, v in lessons.items()}, share_by_grade=share,
                by_grade={g: dict(by_grade[g]) for g in GRADE_ORDER if g in by_grade}, total_by_grade=dict(total_grade),
                samples=samples)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json")
    ap.add_argument("--samples", type=int, default=4)
    a = ap.parse_args()
    out = {}
    for f in rules_files():
        res = run(f, a.samples)
        out[res["strand"]] = res
        print(f"{res['strand']}: {res['covered']} of {res['problems']} lesson problems ({res['percent']}%) match a generator; "
              f"{len(res['skipped_lessons'])} lessons skipped")
        for k, v in res["by_type"].items():
            print(f"  {k:16} {v:5}  lessons: {res['lessons_by_type'].get(k, 0)}")
        print("  by grade: " + ", ".join(f"{g} {s}" for g, s in res["share_by_grade"].items()))
    if a.json:
        Path(a.json).parent.mkdir(parents=True, exist_ok=True)
        Path(a.json).write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
