"""Is an Addition and Subtraction lesson problem checkable? (Tim, 11 Dec: the 80% Regenerate target counts only problems
with a checkable answer.)

A problem is NOT checkable when its answer is a drawing, a model the student builds or colors, an explanation, one of
many right answers, or an open PK task. Everything else (a number, a sign, True or False, Yes or No, a circled choice,
word problems too) is checkable. Small on purpose: a shared classifier for every strand comes later.

    checkable(text, answer, grade) -> True / False
    python3 lessons/regen/strands/addsub_checkable.py      the A/S lesson problems: all, checkable, covered of each
"""
import re

# the answer is the student's own work or reasoning, not one number
EXPLAIN = re.compile(r"\bExplain\b|\bwhy\b|Say how|Tell the story|Talk about", re.I)
# one of many right answers ("Any 2 bonds", "e.g.", "or" between whole answers)
OPEN_ANSWER = re.compile(r"^\s*Any\b|\be\.g\.|for example|answers vary|many answers|\bor\b \d+ \+ \d+|, or \d|\(or ", re.I)
OPEN_ASK = re.compile(r"\b\d (different )?ways\b|Find \d+ ways|Write \d+ different|"
                      r"Make your own|your number|Use (two|2|3) of the cards|Use the cards|Find one number that works|Find two pairs", re.I)
# drawing, building or coloring only: the task's verb, and an answer that is the drawing itself
MAKE_VERB = re.compile(r"^\W*(Draw|Build|Make|Show|Color|Shake|Throw|Sort|Cross out|Put)\b|\b(Draw|Color|Build) (the|an?|\d+|counters|more|jumps)\b", re.I)
MAKE_ANSWER = re.compile(r"\b(drawn|colored|colou?red|built|shown|crossed|circled)\b|^\s*X on|^\s*\d+ (counters|apples|ducks|dots) drawn", re.I)
NUMBER_ASK = re.compile(r"How many|Find|Complete|Write (the|how)|Circle how many|Say how many|= ?$|\bis \.|\[\]|=\s*\|?$", re.I)
# PK tasks done with fingers, objects or the body
PK_OPEN = re.compile(r"fingers|Show me|Act out|Move|Clap|Jump|Hold up|Say ", re.I)


def checkable(text, answer="", grade=""):
    t, a = text or "", answer or ""
    if EXPLAIN.search(t):
        return False
    if OPEN_ASK.search(t) or OPEN_ANSWER.search(a) and not re.match(r"\W*(Yes|No|True|False)\b", a, re.I):
        return False
    if MAKE_VERB.search(t) and MAKE_ANSWER.search(a) and not re.search(r"\d+ (are|were) (left|added|taken)|\bnow\b.*\d|; \d+", a):
        return False  # "Draw 4 more counters." answered by the drawing ("4 counters drawn; 9" still has a number to check)
    if grade == "PK" and PK_OPEN.search(t) and not re.search(r"Circle how many|How many", t):
        return False
    if not re.search(r"\d", a) and not re.search(r"\b(True|False|Yes|No|add|subtract|ones|tens|hundreds)\b|^[a-d]\)|[<>=+−]", a, re.I):
        return False  # no number, no choice: a model or picture is the answer
    return True


if __name__ == "__main__":
    import json, sys
    from pathlib import Path
    sys.dont_write_bytecode = True
    HERE = Path(__file__).resolve().parent
    sys.path.insert(0, str(HERE.parent))
    import coverage_strands as cs
    strand, nyet, rules = cs.load_rules(HERE / "addsub_rules.json")
    rs, _ = cs.strand_rows(strand)
    n = ck = cov = covck = 0
    for r in rs:
        t = cs.classify(r["text"], r["grade"], nyet, rules, r.get("pictext", ""))
        c = checkable(r["text"], r["answer"], r["grade"])
        n += 1; ck += c; cov += bool(t); covck += bool(t) and c
    print(f"addition-subtraction: covered {cov} of {n} ({100 * cov / n:.0f}%); checkable {ck}; covered checkable {covck} of {ck} "
          f"({100 * covck / ck:.0f}%); covered but not checkable {cov - covck}")
