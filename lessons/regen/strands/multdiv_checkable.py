"""Which Multiplication and Division lesson problems have a checkable answer (Tim, 11 Dec: "80%" counts only those).

A lesson problem is NOT checkable when it is one of Tim's four kinds:
  draw     Draw, build, show, color or shade only: the student makes something and writes no number, sign or word to check
  explain  the student must explain or say why (Explain, How do you know, What mistake, Why ...)
  open     many right answers (the lesson's answer says "any", "for example", "e.g." or asks for 2 ways, 3 numbers between ...)
  pk_open  PK hands-on tasks (share, show, put, is it fair, make it fair) with no written or circled number
Everything else is checkable: a number, a sign, a circled choice, True or False, Yes or No, odd or even, a match or a sort,
a word problem.

    python3 lessons/regen/strands/multdiv_checkable.py [--rows rows.json] [--list draw|explain|open|pk_open]
        prints the split of the strand's lesson problems (and the covered share of each part, from coverage_strands.py).
"""
import argparse, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

EXPLAIN = re.compile(r"\bExplain\b|\bexplain\b|\bwhy\b|\bWhy\b|How do you know|What mistake|Find the mistake|Circle \w+'s mistake|"
                     r"Explain the mistake|What do you notice|Say your|Which way do you like|I like it because|"
                     r"because\s*(\||$)|Show that|Prove|How can we make it fair")
OPEN_ANS = re.compile(r"\b(any|Any)\b|\be\.g\.|[Ff]or example|\(an?y? ?other|many answers|\bEither\b|\beither\b")
OPEN_ASK = re.compile(r"Find (2|two|3|three) (different )?(ways|pairs|arrays)|in 2 ways|two ways|Write (2|two|3|three|5|five) (different )?"
                      r"(multiples|numbers|different multiplications|prime|even|odd)|What could|Choose how|Choose an efficient|"
                      r"Write 4 more facts|more facts I know|Show 3 × 3 three ways|any number")
DRAW = re.compile(r"^(?:\d\. )?(Draw|Build|Make|Color|Colou?r|Shade|Ring|Circle groups|Circle \d+ groups|Put|Use counters|Sieve|"
                  r"Ring groups)\b", re.I)
PK_OPEN = re.compile(r"\b(Show|Share|Put|Draw|fair|Compare the plates|What if|How can we|Is it fair|Match each card|"
                     r"loop|Color|Find the left over|Find what is left|Count the (cookies|teams|towers)|Any left over|Find: odd or even)\b", re.I)


def split(text):
    a, _, b = text.partition(" | ")
    return a.strip(), b.strip()


def blank_in_work(work):
    """the work line has a place to write a number or sign: '= ' with nothing after, '×  =', a trailing '=', 'r', '?'"""
    w = work.replace("[PIC]", " ")
    if re.search(r"^\s*[×÷+−]|There (are|is) |\bis \.|, ,|\bin each\b", w):
        return True
    return bool(re.search(r"=\s*$|=\s+[A-Za-z(]|[×÷+−]\s*=|=\s+[×÷+−]|\b(Yes No|True False|odd even|even odd|Agree Disagree|"
                          r"same different|more less|equal not equal)\b|\?|\br\b|\s[<>=]\s[<>=]", w)) or w.endswith(("=", "r"))


def kind(text, answer="", grade=""):
    """'check' or the reason it is not checkable (draw, explain, open, pk_open)"""
    ask, work = split(text)
    if grade == "PK":
        # PK: checkable only when a number is written or circled from a picture (Count the X, Circle the number, Double 3 is ___)
        if re.search(r"^(Count|Circle the number|Circle how many|Count \d+ and \d+|Find the number|Double \d|.*Double \d+ is ___|"
                     r"Circle the (group|domino|2 towers|plate|equal)|Circle even or odd|Circle odd or even|.*Circle (even|odd))",
                     ask + " " + work) and not re.search(r"\bDraw\b|\bShow\b|\bColor\b", ask):
            return "check"
        if PK_OPEN.search(ask) or not ask and not work:
            return "pk_open"
        return "check" if re.search(r"\d", answer) else "pk_open"
    if EXPLAIN.search(ask) or EXPLAIN.search(work):
        return "explain"
    if OPEN_ANS.search(answer) or OPEN_ASK.search(ask):
        return "open"
    if DRAW.search(ask) and not blank_in_work(work) and not re.search(r"\?", ask) and not re.search(
            r"(Complete|Write|Find|How many|Count|Circle (the|all|True|Yes|odd|even|A|a))", ask[5:] if ask else ""):
        return "draw"
    return "check"


def rows_from(path):
    return json.loads(Path(path).read_text())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rows", help="rows json with text, answer, grade, type (default: read the lessons with coverage_strands.py)")
    ap.add_argument("--list", help="print the problems of one kind")
    a = ap.parse_args()
    if a.rows:
        rs = rows_from(a.rows)
    else:
        sys.path.insert(0, str(HERE.parent))
        sys.dont_write_bytecode = True
        import coverage_strands as cs  # read only
        strand, nyet, rules = cs.load_rules(HERE / "multdiv_rules.json")
        rs, _ = cs.strand_rows(strand)
        for r in rs:
            r["type"] = cs.classify(r["text"], r["grade"], nyet, rules, r.get("pictext", ""))
    tot = {"check": 0, "draw": 0, "explain": 0, "open": 0, "pk_open": 0}
    cov = dict.fromkeys(tot, 0)
    for r in rs:
        k = kind(r["text"], r.get("answer", ""), r["grade"])
        tot[k] += 1
        cov[k] += 1 if r.get("type") else 0
        if a.list == k:
            print(f"  {r['grade']} {r['lesson']} {r['part']}{r['n'] + 1} [{r.get('type') or '-'}]: {r['text'][:150]} || {r.get('answer', '')[:50]}")
    n, c = len(rs), sum(cov.values())
    print(f"all lesson problems: {c} of {n} covered ({100 * c / n:.0f}%)")
    print(f"checkable problems:  {cov['check']} of {tot['check']} covered ({100 * cov['check'] / tot['check']:.0f}%)")
    print("not checkable: " + ", ".join(f"{k} {tot[k]} ({cov[k]} covered)" for k in tot if k != "check"))


if __name__ == "__main__":
    main()
