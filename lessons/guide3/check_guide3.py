#!/usr/bin/env python3
"""Checker for the 3-line Guide (SAY / ASK / LOOK FOR) files in lessons/guide3/<slug>.json.

Usage (from the repo root):
    PYTHONDONTWRITEBYTECODE=1 python3 lessons/guide3/check_guide3.py            # every lessons/guide3/*.json
    PYTHONDONTWRITEBYTECODE=1 python3 lessons/guide3/check_guide3.py --grade g3  # only one grade (pk, k, g1 .. g5)
    PYTHONDONTWRITEBYTECODE=1 python3 lessons/guide3/check_guide3.py lessons/guide3/g3-thousands.json ...
    PYTHONDONTWRITEBYTECODE=1 python3 lessons/guide3/check_guide3.py --slides g3-thousands   # print the slides + answers
    PYTHONDONTWRITEBYTECODE=1 python3 lessons/guide3/check_guide3.py --coverage  # lessons done per grade

Exit code 0 when there are 0 failures. Rules: handoff/guide3/README.md.
"""
import glob
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
GDIR = os.path.join(ROOT, "lessons", "guide3")

# word limits per grade band: say, ask, right (per answer part), mistake
LIMITS = {
    "pk": dict(say=10, ask=8, right=12, mistake=12),
    "k": dict(say=10, ask=8, right=12, mistake=12),
    "g1": dict(say=14, ask=12, right=16, mistake=16),
    "g2": dict(say=14, ask=12, right=16, mistake=16),
    "g3": dict(say=18, ask=15, right=22, mistake=20),
    "g4": dict(say=18, ask=15, right=22, mistake=20),
    "g5": dict(say=18, ask=15, right=22, mistake=20),
}

UK_WORDS = r"""colour colours coloured colouring flavour favour favourite honour neighbour neighbours behaviour
centre centres centred metre metres kilometre kilometres centimetre centimetres millimetre millimetres litre litres
millilitre millilitres theatre fibre maths grey analogue catalogue programme cheque tyre aluminium whilst amongst
learnt spelt enrol travelled travelling labelled labelling modelled modelling cancelled totalled totalling fulfil
counterclockwise nought noughts eraser jumper trainers candies cookie cookies pupil pupils mum""".split()
ISE_OK = set("""rise rises arise arises wise otherwise likewise clockwise counterclockwise exercise exercises surprise
surprised precise promise promised noise raise raised praise praised advise revise compromise supervise devise
televise despise concise expertise merchandise franchise paradise premise enterprise lise denise louise""".split())

NUMWORDS = {w: str(i) for i, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
    "seventeen eighteen nineteen twenty".split())}
NUMWORDS.update({"thirty": "30", "forty": "40", "fifty": "50", "sixty": "60", "seventy": "70", "eighty": "80",
                 "ninety": "90", "hundred": "100"})

STOP = set("""the a an and or of to in on at is are be it its this that these those for with by as from what which
how many much does do did you we i they he she his her their our your one ones there here than then so not no yes
true false all each every both more less same answer about can will has have had was were look find write
say show draw count put make""".split())

LEAD = ("yes", "no", "true", "false")


# ---------------------------------------------------------------- reading the slides
def frac_text(h):
    """slide HTML -> plain text, with stacked fractions written n/d and mixed numbers 'w n/d'."""
    h = re.sub(r'<span class="fn">\s*([^<]*?)\s*</span>\s*<span class="fd">\s*([^<]*?)\s*</span>', r" \1/\2 ", h)
    h = re.sub(r"<br\s*/?>", " ", h)
    t = html.unescape(html.unescape(re.sub(r"<[^>]+>", "", h)))  # some answers are escaped twice (&amp;lt;)
    return re.sub(r"\s+", " ", t).strip()


def read_slides(slug):
    """The slides of lessons/<slug>/index.html, in the player's order (every <section> in #stage, top to bottom).
    Each slide: dict(n, sec, bar, answers=[(label, text)] or [], multi=bool, src=n of the slide the answers came from)."""
    path = os.path.join(ROOT, "lessons", slug, "index.html")
    s = open(path, encoding="utf-8").read()
    stage = s
    secs = re.findall(r"<section([^>]*)>(.*?)</section>", stage, re.S)
    out = []
    for i, (attrs, body) in enumerate(secs, 1):
        sec = (re.search(r'data-sec="([^"]*)"', attrs) or [None, "?"])[1]
        bar = re.search(r'class="bar"[^>]*><span>(.*?)</span>', body)
        bar = html.unescape(re.sub(r"<[^>]+>", "", bar.group(1))) if bar else ""
        answers, multi = [], False
        m = re.search(r'class="answer(?: [a-z]+)*"[^>]*>(.*?)</div>', body, re.S)
        if m:
            t = re.sub(r"^\s*Answer:\s*", "", frac_text(m.group(1)))
            ncell = body.count('class="ecell"')
            if sec == "Exit" and ncell > 1:
                parts = [p.strip() for p in t.split(" | ")]
                labels = re.findall(r'class="ecell"><b class="badge">([^<]*)</b>', body)
                if len(parts) == ncell and len(labels) == ncell:
                    answers, multi = list(zip(labels, parts)), True
                else:
                    answers = [("", t)]
            else:
                answers = [("", t)]
        elif "class=aval" in body or 'class="aval"' in body:
            for cell in re.findall(r'<div class="[ac]cell">(.*?)(?=<div class="[ac]cell">|$)', body, re.S):
                lab = re.search(r'class="badge">([^<]*)</b>', cell)
                av = re.search(r'class="?aval"?>(.*?)</div>', cell, re.S)
                if lab and av:
                    answers.append((lab.group(1).strip(), re.sub(r"^=\s*", "", frac_text(av.group(1)))))
            multi = True
        elif 'class="ylist ans"' in body:
            for li in re.findall(r"<li[^>]*>(.*?)</li>", body, re.S):
                lab = re.search(r'class="badge">([^<]*)</b>', li)
                a = re.search(r'<span class="a">(.*?)</span>(?=</li>|$)', li, re.S)
                if lab and a:
                    answers.append((lab.group(1).strip(), frac_text(a.group(1))))
            multi = True
        out.append(dict(n=i, sec=sec, bar=bar, answers=answers, multi=multi, src=i if answers else None))
    # a question slide (Warm-up, Check, You Do list) takes the answers of its answers slide, the next slide of
    # the same part whose bar says "answers"
    for j, sl in enumerate(out):
        if sl["answers"] or sl["sec"] not in ("Warm-up", "Check", "You Do"):
            continue
        for nx in out[j + 1:]:
            if nx["sec"] == sl["sec"] and "answers" in nx["bar"].lower() and nx["answers"]:
                sl["answers"], sl["multi"], sl["src"] = nx["answers"], nx["multi"], nx["n"]
                break
            if nx["sec"] != sl["sec"]:
                break
    return out


# ---------------------------------------------------------------- matching answers
def canon_num(x):
    x = x.replace(",", "")
    if "." in x and ":" not in x:
        a, b = x.split(".", 1)
        b = b.rstrip("0")
        a = a.lstrip("0") or "0"
        return a + ("." + b if b else "")
    if "/" in x:
        return x
    if ":" in x:
        return x
    return x.lstrip("0") or "0"


def norm(t):
    t = html.unescape(t).lower()
    t = t.replace("−", "-").replace("–", "-").replace(" ", " ")
    t = re.sub(r"\b(" + "|".join(NUMWORDS) + r")\b", lambda m: NUMWORDS[m.group(1)], t)
    return t


NUM_RE = re.compile(r"\d+(?:,\d{3})*(?:\.\d+)?(?:/\d+(?:,\d{3})*)?(?::\d\d)?|\.\d+")


def nums(t):
    return [canon_num(x) for x in NUM_RE.findall(norm(t))]


def words(t):
    ws = re.findall(r"[a-z]+", norm(t))
    return {w.rstrip("s") if len(w) > 3 else w for w in ws if len(w) >= 3 and w not in STOP}


PARTS = {"half": 2, "halves": 2, "third": 3, "fourth": 4, "fifth": 5, "sixth": 6, "seventh": 7, "eighth": 8,
         "ninth": 9, "tenth": 10, "twelfth": 12, "hundredth": 100}


def as_fraction(t):
    """"36 hundredths" becomes 36/100, "2 and 1 fourth" becomes 2 1/4"""
    t = re.sub(r"(\d+) (" + "|".join(PARTS) + r")s?\b", lambda m: f"{m[1]}/{PARTS[m[2]]}", norm(t))
    return re.sub(r"\(1 over 10\)|(?<=\d) and (?=\d+/)", " ", t)


def match_one(r, a):
    """None when the LOOK FOR answer r agrees with the slide's answer a, said in words or as a fraction, else the reason."""
    r = re.sub(r"^(?!Yes|No:|True|False|Both|Exit)[A-Z][a-z]+: ", "", r)                     # Talk first (We Do 1): "Noor: 5 cubes" starts with who is right
    why = match_exact(r, a)
    return why and match_exact(as_fraction(r), as_fraction(a)) and why


def match_exact(r, a):
    rn, an = norm(r).strip(), norm(a).strip()
    lead_a = re.match(r"(yes|no|true|false)\b", an)
    if lead_a:
        if not re.match(lead_a.group(1) + r"\b", rn):
            return f'the slide answer starts "{lead_a.group(1)}"'
    sym_a = re.fullmatch(r"[<>=]", an)
    if sym_a:
        return None if an in rn else f'the slide answer is "{an}"'
    R, Aall = nums(r), nums(a)
    extra = [x for x in R if x not in Aall]
    if extra:
        return f"number(s) {extra} are not in the slide answer"
    # numbers only inside parentheses ("the circle (3rd)", "the 2 fish (bottom)") are hints, not the answer
    A = nums(re.sub(r"\([^)]*\)", " ", a))
    # the core of the answer: before any "(", ". " or "; " (what follows is often the reason, and may name
    # the other object or other numbers, e.g. "the letter. The letter is lighter than the hat.")
    core = re.split(r"\s*\(|\.\s|;\s", a.strip(), maxsplit=1)[0]
    cn = nums(core)
    if lead_a:
        return None
    sym_core = re.fullmatch(r"\s*([<>=])\s*", norm(core))
    if sym_core:
        return None if sym_core.group(1) in rn else f'the slide answer is "{sym_core.group(1)}"'
    m_choice = re.fullmatch(r"\s*([a-d])\)?\s*", core.lower())  # "a (b is 4, c is 6)" or "a) 5 tenths"
    if m_choice and not re.match(r"\s*" + m_choice.group(1) + r"\b", rn):
        return f'the slide answer is choice "{m_choice.group(1)}"'

    if cn:
        if not R:
            return "the slide answer has numbers; LOOK FOR names none"
        ok = {cn[0], cn[-1]} | ({A[0], A[-1]} if A else set())
        if not ok & set(R):
            return f"names none of {sorted(ok)} (first or last number of the slide answer)"
        return None
    wa, wr = words(core) or words(a), words(r)
    if wa and not (wa & wr) and not R:
        return "no key word of the slide answer is named"
    if wa and not (wa & wr) and A and not set(A) & set(R):
        return f"no key word of the slide answer is named, and none of its numbers {A}"
    return None


def split_labeled(r, labels):
    """'1: x · 2: y' -> ['x', 'y'] for the given labels, or None."""
    parts, pos = [], 0
    starts = []
    for k, lab in enumerate(labels):
        pat = (r"^\s*" if k == 0 else r"\s·\s") + re.escape(lab) + r":\s"
        m = re.compile(pat).search(r, pos)
        if not m or (k == 0 and m.start() != 0):
            return None
        starts.append((m.start(), m.end()))
        pos = m.end()
    for k, (s0, e0) in enumerate(starts):
        end = starts[k + 1][0] if k + 1 < len(starts) else len(r)
        parts.append(r[e0:end].strip())
    return parts


# ---------------------------------------------------------------- wording rules
def wcount(t):
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’.,:/×÷+=$%-]*", t))


def wording(t):
    errs = []
    if "—" in t or " -- " in t:
        errs.append("em dash")
    if re.search(r"\btest(s|ed|ing)?\b", t, re.I):
        errs.append('"test" (say "assessment", or "check" / "try" for the verb)')
    if re.search(r"\bTAs?\b", t):
        errs.append('"TA" (say "instructional assistant")')
    for w in re.findall(r"[A-Za-z]+", t):
        lw = w.lower()
        if lw in UK_WORDS:
            errs.append(f'UK spelling "{w}"')
        elif re.fullmatch(r"[a-z]+(is(e|es|ed|ing)|isation|isations)", lw) and lw not in ISE_OK \
                and not any(lw.startswith(k) for k in ISE_OK) and len(lw) > 6:
            errs.append(f'UK spelling "{w}"')
    if re.search(r"\b[23]\d{10}\b", t):
        errs.append("11-digit number starting with 2 or 3 (looks like an ID)")
    if "  " in t or t != t.strip():
        errs.append("extra spaces")
    return errs


def sentences(t):
    """number of sentences: split at . ! ? followed by a space and a capital or a quote (not inside numbers)."""
    t2 = re.sub(r"\b(a\.m\.|p\.m\.|e\.g\.|i\.e\.|etc\.)", "x", t)
    return len(re.findall(r'[.!?]["”’]?\s+["“‘]?[A-Z]', t2)) + 1


# ---------------------------------------------------------------- the check
def grade_of(slug):
    return slug.split("-", 1)[0]


def check_file(path):
    fails = []
    slug = os.path.splitext(os.path.basename(path))[0]

    def F(n, msg):
        fails.append(f"{slug} slide {n}: {msg}" if n else f"{slug}: {msg}")

    try:
        raw = open(path, encoding="utf-8").read()
        data = json.loads(raw)
    except Exception as e:  # noqa
        F(None, f"bad JSON ({e})")
        return fails
    if "\r" in raw:
        F(None, "CRLF line ends (use LF)")
    if set(data) != {"slug", "slides"}:
        F(None, f"top-level keys must be slug, slides (got {sorted(data)})")
    if data.get("slug") != slug:
        F(None, f'"slug" is {data.get("slug")!r}, file name says {slug!r}')
    if not os.path.exists(os.path.join(ROOT, "lessons", slug, "index.html")):
        F(None, "no lessons/<slug>/index.html")
        return fails
    g = grade_of(slug)
    lim = LIMITS.get(g)
    if not lim:
        F(None, f"unknown grade prefix {g!r}")
        return fails
    slides = read_slides(slug)
    entries = data.get("slides") or []
    if len(entries) != len(slides):
        F(None, f"{len(entries)} entries for {len(slides)} slides")
    for k, e in enumerate(entries, 1):
        n = e.get("n") if isinstance(e, dict) else None
        if n != k:
            F(k, f"n is {n!r}; entries must be numbered 1, 2, 3 ... in slide order")
        if not isinstance(e, dict):
            continue
        if set(e) != {"n", "say", "ask", "look_for"} or not isinstance(e.get("look_for"), dict) \
                or set(e["look_for"]) != {"right", "mistake"}:
            F(k, 'keys must be n, say, ask, look_for{right, mistake}')
            continue
        say, ask, lf = e["say"], e["ask"], e["look_for"]
        right, mis = lf["right"], lf["mistake"]
        for name, t in (("say", say), ("ask", ask), ("right", right), ("mistake", mis)):
            if not isinstance(t, str) or not t.strip():
                F(k, f"{name} is empty")
                continue
            for err in wording(t):
                F(k, f"{name}: {err}")
        if not all(isinstance(t, str) and t.strip() for t in (say, ask, right, mis)):
            continue
        # SAY: one sentence in the teacher's voice
        if sentences(say) != 1:
            F(k, f"say must be one sentence: {say!r}")
        if not re.search(r'[.!]["”]?$', say):
            F(k, f"say must end with . or !: {say!r}")
        if "?" in say:
            F(k, "say must not be a question (that is the ask line)")
        if wcount(say) > lim["say"]:
            F(k, f"say has {wcount(say)} words (max {lim['say']} for {g})")
        # ASK: one question
        if not ask.rstrip("”\"").endswith("?") or ask.count("?") != 1 or sentences(ask) != 1:
            F(k, f"ask must be one question ending in ?: {ask!r}")
        if wcount(ask) > lim["ask"]:
            F(k, f"ask has {wcount(ask)} words (max {lim['ask']} for {g})")
        if wcount(mis) > lim["mistake"]:
            F(k, f"mistake has {wcount(mis)} words (max {lim['mistake']} for {g})")
        if norm(mis).strip(" .") == norm(right).strip(" ."):
            F(k, "mistake is the same as right")
        # LOOK FOR right: matches the slide's own answer
        if k > len(slides):
            continue
        sl = slides[k - 1]
        if not sl["answers"]:
            if wcount(right) > lim["right"]:
                F(k, f"right has {wcount(right)} words (max {lim['right']} for {g})")
            continue
        if sl["multi"]:
            labels = [lab for lab, _ in sl["answers"]]
            parts = split_labeled(right, labels)
            if parts is None:
                want = " · ".join(f"{lab}: ..." for lab in labels)
                F(k, f'right must list every problem of slide {sl["src"]}: "{want}"; got {right!r}')
                continue
            for lab, p, (_, a) in zip(labels, parts, sl["answers"]):
                if not p:
                    F(k, f"right {lab}: empty")
                    continue
                why = match_one(p, a)
                if why:
                    F(k, f"right {lab}: {p!r} vs slide {sl['src']} answer {a!r}: {why}")
                if wcount(p) > lim["right"]:
                    F(k, f"right {lab} has {wcount(p)} words (max {lim['right']} for {g})")
        else:
            a = sl["answers"][0][1]
            why = match_one(right, a)
            if why:
                F(k, f"right {right!r} vs slide answer {a!r}: {why}")
            if wcount(right) > lim["right"]:
                F(k, f"right has {wcount(right)} words (max {lim['right']} for {g})")
    return fails


def lesson_slugs():
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, "lessons", "*", "index.html"))):
        s = open(f, encoding="utf-8").read()
        if "window.LESSON" in s and "<section" in s:
            out.append(f.split(os.sep)[-2])
    return out


def main(argv):
    if argv[:1] == ["--slides"]:
        for slug in argv[1:]:
            for sl in read_slides(slug):
                ans = " · ".join(f"{l}: {a}" if l else a for l, a in sl["answers"])
                src = f" (from slide {sl['src']})" if sl["src"] and sl["src"] != sl["n"] else ""
                print(f"{sl['n']:>2} {sl['sec']:<8} {sl['bar'][:28]:<28} {ans}{src}")
        return 0
    if argv[:1] == ["--coverage"]:
        allsl = lesson_slugs()
        done = {os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(GDIR, "*.json"))}
        for g in LIMITS:
            gs = [s for s in allsl if grade_of(s) == g]
            print(f"{g:>3}: {len([s for s in gs if s in done]):>4} of {len(gs):>4} lessons")
        return 0
    grade = None
    if argv[:1] == ["--grade"]:
        grade, argv = argv[1], argv[2:]
    files = argv or sorted(glob.glob(os.path.join(GDIR, "*.json")))
    if grade:
        files = [f for f in files if grade_of(os.path.basename(f)) == grade]
    fails, nslides = [], 0
    for f in files:
        fails += check_file(f)
        try:
            nslides += len(json.load(open(f, encoding="utf-8")).get("slides", []))
        except Exception:  # noqa
            pass
    for x in fails:
        print("FAIL", x)
    print(f"{len(files)} lessons, {nslides} slides checked: {len(fails)} failures")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
