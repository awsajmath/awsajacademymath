"""Which Fractions, decimals and percentages lesson problems have a checkable answer (Tim, 11 Dec: "80% counts only
problems with a checkable answer"), and the strand's coverage of all problems and of the checkable ones.

Not checkable (left out of the checkable count):
  draw   Draw, build, colour, shade, mark, split ... with nothing to write or find ("Color 3/10 of the bar.")
  explain  Explain, why, how do you know, what mistake, what is the same / different
  open   many right answers: "Find 2 ways", "Write a number between", "Write one fraction equal to 4/6", an answer that
         says any / for example / e.g.
Everything else is checkable (one right answer: a number, a fraction, Yes / No, True / False, a circled choice).

    python3 lessons/regen/strands/fractions_checkable.py [--list KIND] [--json OUT]
Reads lessons with coverage_strands.py (read only); prints covered of all and covered of checkable, by grade.
"""
import argparse, json, re, sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import coverage_strands as cs  # noqa: E402  (read only)

RULES = HERE / "fractions_rules.json"

_EXPLAIN = re.compile(r"\bExplain|\bwhy\b|How do you know|What mistake|mistake did|What is the same|What is different|"
                      r"same\? What|odd one out|Talk about|Tell a partner|Prove", re.I)
_DRAW = re.compile(r"^(?:\d\. )?(?:Draw|Build|Make|Show|Colou?r|Shade|Mark|Split|Cut|Fold|Put|Partition the shape|Use counters|"
                   r"Circle \d+ |Cross out)\b", re.I)
# a draw task still has a checkable part when it also asks to write, find or count something
_WRITE = re.compile(r"\b(?:Write|Find|How many|How much|Count|Complete|Circle (?:the|all|yes|true|equal)|What|Which|Is |Are |"
                    r"Compare|Order|Add|Subtract|Multiply|Divide|Round)\b|[<>=]", re.I)
_OPEN_Q = re.compile(r"Find (?:2|two|3|three) ways|in (?:2|two) (?:different )?ways|another way|Write (?:a|one|two|three|"
                     r"2|3) (?:\w+ )?(?:numbers?|fractions?|decimals?) (?:between|equal|equivalent|greater|less|that)|"
                     r"Write a (?:unit|non-unit) fraction|Make (?:up )?your own|\bany (?:two|2|number)|"
                     r"Write a number (?:between|greater|less)|What could|could be", re.I)
_OPEN_A = re.compile(r"\b(?:any|Any|for example|For example|e\.g\.|answers? vary|Answers vary)\b")


def kind(text, answer):
    """'draw', 'explain', 'open' (not checkable) or 'check'"""
    q = text.split(" | ")[0] if text.split(" | ")[0].strip() else text.split(" | ", 1)[-1]
    frame = text.split(" | ", 1)[1] if " | " in text else ""
    # an Explain with a checkable core (Is Tiny right? Yes / No, True / False, a sum to fill in) is checkable: that core
    core = re.search(r"True False|Yes No|\bYes or No\b|True or False", text, re.I) or "=" in frame
    if _EXPLAIN.search(text) and not core:
        return "explain"
    # many right answers (a filled-in frame "0.235 = 0.2 + 0.03 + []" has one; a True / False or Yes / No answer has one;
    # "Break apart 0.35 in 2 ways" with half-filled models has one per model)
    yn = re.match(r"\s*(?:True|False|Yes|No)\b", answer or "", re.I)
    if (_OPEN_A.search(answer or "") and not yn) or (_OPEN_Q.search(text) and "=" not in frame and re.search(r"\bor\b", answer or "")):
        return "open"
    if _DRAW.search(q.strip()) and "=" not in frame:
        rest = _DRAW.sub("", q.strip(), count=1)
        if not _WRITE.search(rest):
            return "draw"
    return "check"


def report(json_out=None, list_kind=None):
    strand, nyet, rules = cs.load_rules(RULES)
    rows, _ = cs.strand_rows(strand)
    tot, by_grade = Counter(), {}
    listed = []
    for r in rows:
        t = cs.classify(r["text"], r["grade"], nyet, rules, r.get("pictext", ""))
        k = kind(r["text"], r["answer"])
        g = by_grade.setdefault(r["grade"], Counter())
        for c in (tot, g):
            c["all"] += 1
            c["covered"] += bool(t)
            c[k] += 1
            if k == "check":
                c["check_covered"] += bool(t)
        if t and k != "check":
            c = tot
            c["covered_not_checkable"] += 1
        if list_kind and (k == list_kind or list_kind == "uncovered" and k == "check" and not t):
            listed.append(f"{r['grade']} {r['lesson']} {r['part']} {r['n'] + 1}: {r['text'][:110]} => {r['answer'][:50]}")
    pct = lambda a, b: f"{100 * a / b:.0f}%" if b else "-"
    print(f"{strand}: all {tot['covered']} of {tot['all']} ({pct(tot['covered'], tot['all'])}); "
          f"checkable {tot['check_covered']} of {tot['check']} ({pct(tot['check_covered'], tot['check'])}); "
          f"not checkable: draw {tot['draw']}, explain {tot['explain']}, open {tot['open']} "
          f"({tot['covered_not_checkable']} of them have buttons)")
    for g in cs.GRADE_ORDER:
        if g in by_grade:
            c = by_grade[g]
            print(f"  {g}: all {c['covered']}/{c['all']} ({pct(c['covered'], c['all'])}), checkable {c['check_covered']}/{c['check']} "
                  f"({pct(c['check_covered'], c['check'])})")
    for x in listed:
        print("   ", x)
    if json_out:
        Path(json_out).write_text(json.dumps(dict(total=tot, by_grade=by_grade), indent=1))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", help="draw | explain | open | check | uncovered (checkable, not covered)")
    ap.add_argument("--json")
    a = ap.parse_args()
    report(a.json, a.list)
