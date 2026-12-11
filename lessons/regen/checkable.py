"""Which lesson problems have a checkable answer (Tim, 11 Dec: "80% counts only problems with a checkable answer").

A lesson problem is CHECKABLE when it has one right answer that a key can mark: a number, a few numbers, a choice
(Yes / No, True / False, a letter, a circled item, a sign, a word from the problem), or number words.
It is NOT checkable when it is:
  draw      a Draw / build / show / color / make / act task whose answer is the drawing or the action
            ("Draw 2 spoons." -> "2 spoons drawn"); a draw task that ends in a number ("Draw counters to fill the
            ten frame. 7 and __ make 10." -> 3) stays checkable
  explain   an Explain / why / what do you see task whose answer is the talk itself
            ("Count the dots. Explain what you see." -> "There are 6 here and 3 here ...");
            "Round 4,712,300. Explain how you know." -> "5,000,000: ..." stays checkable (the number is marked)
  open      many right answers: the key says any, accept, e.g., for example, "4 or 5", or the problem asks for the
            student's own choice ("Write 2 numbers between 10 and 15", "Partition 352 in 2 new ways", "What could it be?")
  pk_open   a PK talk or play task with no answer to mark ("Find the parts. The whole is 5." -> "2 is a part and 3 is a
            part"; "Find your partner: the same amount.")
  no_answer the lesson gives no answer

    is_checkable(text, answer) -> bool
    why_not(text, answer)      -> '' (checkable) or the reason above

CLI: both coverage numbers per strand, from coverage rows (CPV: coverage.py rows(); the other strands:
coverage_strands.py strand_rows(), read only):

    python3 lessons/regen/checkable.py [--strand cpv|addsub|multdiv|fractions|all] [--samples N] [--json OUT]

The text is the coverage scripts' row text ("prompt | work", pictures as [PIC]); the answer is the lesson's own `a`.
"""
import argparse, json, random, re, sys
from collections import Counter, defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent

# the answer starts with something a key can mark: a number, Yes / No, True / False, a letter choice, a sign
MARK = re.compile(r"^\W{0,3}(?:\d|Yes\b|No\b|yes\b|no\b|True\b|False\b|[A-D]\b|[a-d]\)|[<>=]|left\b|right\b|before\b|after\b|"
                  r"more\b|fewer\b|less\b|same\b|the same\b|greater\b|smaller\b|odd\b|even\b|double\b|not double\b|"
                  r"Always\b|Sometimes\b|Never\b|both\b|none\b|zero\b|\w+ is (?:the )?(?:greatest|smallest|more|right|wrong)\b)", re.I)
# number words: "three hundred eighty-four", "fifty-eight"
NUMWORD = r"(?:zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million)"
WORDS_ANS = re.compile(r"^\W{0,3}" + NUMWORD + r"\b", re.I)

# a Draw / build / show ... instruction: the verb starts a sentence ("Which place is empty?" and "the cards that show 2" are not)
DRAW = re.compile(r"(?:^|[.!?|:]\s*|\d\.\s*)(?:Draw|Build|Colou?r|Show|Make|Put|Act|Clap|Jump|Throw|Roll|Flip|Shake|Hold up|Stamp|Trace|"
                  r"Join|Pair|Match|Sort|Line up|Stand|Hop|Tap|Move|Count out|Give)\b")
# the answer IS the drawing / the action
DRAWN = re.compile(r"\b(?:drawn|drew|built|made|colou?red|shaded|lines? from|a ring|rings? round|counters? (?:on|in)|"
                   r"points? to|shows? \d+ fingers|fingers|arrow at|an arrow|arrows? (?:just|at|near)|placed|put on|sorted|"
                   r"matched|joined|lined up|stands?|hops?|claps?|taps?)\b", re.I)
EXPLAIN = re.compile(r"\bExplain\b|\bwhy\b|How do you know|What do you (?:see|notice)|How do you see|\bTell\b|\bTalk\b|"
                     r"Say (?:it|what|how|the)|How did you|Show that|Prove|Convince", re.I)
OPEN_ANS = re.compile(r"\b(?:any|accept|e\.g\.|for example|answers vary|many answers|other answers|or any|one of)\b|"
                      r"^\W{0,3}[\d,]+ or [\d,]+\b|\b\d+, \d+(?:, \d+)* or \d+\b|^\W{0,3}\d+ to \d+\b", re.I)
OPEN_TEXT = re.compile(r"\bWrite (?:a|an|2|two|3|three|any) numbers?\b(?! (?:before|after))|could (?:it|the number|\w+'?s? number|\w+) be|"
                       r"What could|How many .* could|could \w+ have|Find (?:a partner)|your own|Choose|Pick (?:a|any)|(?-i:Make) (?:a|your|\d) |"
                       r"all the digits that work", re.I)
# "a different way", "in 2 ways": open, unless the work line fixes the parts ("Partition 34 a different way. | 34 = 20 + __")
OPEN_WAYS = re.compile(r"\bin \d ways\b|\b\d ways to\b|(?:a|another|new|different) ways?\b|Find (?:another|a different|new)", re.I)
# a PK / K play or talk task: the answer is what the child says or does, with nothing to mark
TALK_ANS = re.compile(r"^\W{0,3}(?:“|\"|I |We |The child|Children|Each child|Touch|Point|Say|Show)", re.I)
HOWMANY = re.compile(r"How many|Circle (?:the number|how many)|What number|Write the number|Count", re.I)


def _has_number(s):
    return re.search(r"\d", s) is not None


def why_not(text, answer):
    """'' when the problem has a checkable answer, else the reason (draw, explain, open, pk_open, no_answer)"""
    t, a = text or "", (answer or "").strip()
    if not a or a in ("-", "—", "?"):
        return "no_answer"
    marks = bool(MARK.search(a)) or bool(WORDS_ANS.search(a))
    if OPEN_ANS.search(a) or OPEN_TEXT.search(t):
        return "open"
    if OPEN_WAYS.search(t) and "=" not in t.split(" | ", 1)[-1]:
        return "open"
    # a draw or talk task that also asks how many ("Draw 1 fish in the box. Circle how many in all." -> "6 in all")
    if HOWMANY.search(t) and _has_number(a) and not TALK_ANS.search(a) and not re.search(r"^\W{0,3}\d+ \w+ (?:drawn|colou?red)\W*$", a):
        return ""
    if DRAW.search(t) and not marks and (DRAWN.search(a) or not _has_number(a)):
        return "draw"
    if DRAW.search(t) and DRAWN.search(a):
        return "draw"  # "Draw the same amount of balls." -> "3 balls drawn": the drawing is the answer
    if EXPLAIN.search(t) and not marks:
        return "explain"
    if TALK_ANS.search(a):
        # a talk answer that still gives the asked number ("How many in all?" -> "... There are 8 in all.") is checkable
        if HOWMANY.search(t) and _has_number(a):
            return ""
        return "pk_open"
    return ""


def is_checkable(text, answer):
    return why_not(text, answer) == ""


# ---------------------------------------------------------------- CLI: coverage of all and of checkable problems
def strand_tables(which):
    """[(strand name, [(row, covered)])] from the coverage scripts (read only)"""
    sys.path.insert(0, str(HERE))
    out = []
    if which in ("cpv", "all"):
        import coverage as cpv
        rows, _ = cpv.rows()
        out.append(("Counting and place value", [(r, bool(cpv.classify(r["text"], r["grade"], r["answer"]))) for r in rows]))
    if which != "cpv":
        import coverage_strands as cs
        for f in sorted((HERE / "strands").glob("*_rules.json")):
            strand, nyet, rules = cs.load_rules(f)
            if which not in ("all", f.stem.replace("_rules", "")):
                continue
            rows, _ = cs.strand_rows(strand)
            out.append((strand, [(r, bool(cs.classify(r["text"], r["grade"], nyet, rules, r.get("pictext", "")))) for r in rows]))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--strand", default="cpv", help="cpv, addsub, multdiv, fractions or all")
    ap.add_argument("--samples", type=int, default=0, help="print N random problems of each reason (to audit the classifier)")
    ap.add_argument("--json")
    a = ap.parse_args()
    res = {}
    for name, rows in strand_tables(a.strand):
        n = len(rows)
        cov = sum(c for _, c in rows)
        chk = [(r, c) for r, c in rows if is_checkable(r["text"], r["answer"])]
        cchk = sum(c for _, c in chk)
        reasons = Counter(why_not(r["text"], r["answer"]) or "checkable" for r, _ in rows)
        covered_not = sum(1 for r, c in rows if c and not is_checkable(r["text"], r["answer"]))
        by_grade = defaultdict(lambda: [0, 0, 0, 0])
        for r, c in rows:
            g = by_grade[r["grade"]]
            g[0] += c; g[1] += 1
            if is_checkable(r["text"], r["answer"]):
                g[2] += c; g[3] += 1
        print(f"{name}: covered {cov} / {n} all ({100 * cov / max(1, n):.0f}%); "
              f"{cchk} / {len(chk)} checkable ({100 * cchk / max(1, len(chk)):.0f}%)")
        print("  not checkable: " + ", ".join(f"{k} {v}" for k, v in reasons.most_common() if k != "checkable") +
              (f"  ({covered_not} of them covered anyway)" if covered_not else ""))
        print("  by grade (all | checkable): " + "  ".join(f"{g} {v[0]}/{v[1]} | {v[2]}/{v[3]}" for g, v in
                                                          sorted(by_grade.items(), key=lambda x: ["PK", "K", "G1", "G2", "G3", "G4", "G5"].index(x[0]) if x[0] in ["PK", "K", "G1", "G2", "G3", "G4", "G5"] else 9)))
        res[name] = dict(problems=n, covered=cov, checkable=len(chk), covered_checkable=cchk, reasons=dict(reasons),
                         by_grade={g: dict(covered=v[0], problems=v[1], covered_checkable=v[2], checkable=v[3]) for g, v in by_grade.items()})
        if a.samples:
            rnd = random.Random(7)
            for k in [k for k in reasons if k != "checkable"] + ["checkable"]:
                pool = [r for r, _ in rows if (why_not(r["text"], r["answer"]) or "checkable") == k]
                print(f"  -- {k} ({len(pool)}):")
                for r in rnd.sample(pool, min(a.samples, len(pool))):
                    print(f"     {r['grade']} {r['text'][:100]} => {r['answer'][:50]}")
    if a.json:
        Path(a.json).write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
