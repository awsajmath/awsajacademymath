"""List guide3 lines that need a hand fix (read-only; prints a report).

Two kinds:
  SAY_GIVES_ANSWER  the SAY line names the slide's answer number, and that number is not in the slide's question
                    text (so the teacher would say the answer before students try).
  BARE_MISTAKE      a mistake line that is only an action and a value with no reason, e.g. "Writes 6." or
                    "Circles B." (it should say why: "Writes 6: counts one cube twice.").

Usage: PYTHONDONTWRITEBYTECODE=1 python3 lessons/guide3/sweep_guide3.py [--grade pk|k|g1..g5] [--tsv]
"""
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_guide3 as C  # noqa: E402

ROOT = C.ROOT
SINGLE = ("I Do", "We Do", "Exit", "You Do")
BARE = re.compile(r"^(?:[A-Z0-9]{1,2}:\s*)?(Writes|Writing|Circles|Circling|Says|Saying|Draws|Drawing|Picks|Picking|"
                  r"Chooses|Choosing|Colors|Coloring|Points to|Puts|Answers|Tick marks)\s+(?:the\s+)?[^\s:;,]+(?:\s+(?:or|and)\s+[^\s:;,]+)?\.?$")


def question_text(slug):
    """Visible text of each slide with the answer parts removed."""
    s = open(os.path.join(ROOT, "lessons", slug, "index.html"), encoding="utf-8").read()
    out = []
    for attrs, body in re.findall(r"<section([^>]*)>(.*?)</section>", s, re.S):
        body = re.sub(r'<div class="answer".*?</div>', " ", body, flags=re.S)
        body = re.sub(r'class="?aval"?>.*?</div>', ">", body, flags=re.S)
        body = re.sub(r'<span class="a">.*?</span>', " ", body, flags=re.S)
        body = re.sub(r"<(script|style)\b.*?</\1>", " ", body, flags=re.S)
        out.append(html.unescape(re.sub(r"<[^>]+>", " ", body)))
    return out


def core_nums(ans):
    core = re.split(r"\(|\. |; ", ans, maxsplit=1)[0]
    return C.nums(core)


def sweep(grade=None):
    rows = []
    for f in sorted(os.listdir(os.path.join(ROOT, "lessons", "guide3"))):
        if not f.endswith(".json"):
            continue
        slug = f[:-5]
        if grade and C.grade_of(slug) != grade:
            continue
        try:
            g = json.load(open(os.path.join(ROOT, "lessons", "guide3", f), encoding="utf-8"))
            slides = C.read_slides(slug)
            qtext = question_text(slug)
        except Exception as e:  # noqa: BLE001
            rows.append((slug, 0, "ERROR", str(e)))
            continue
        for e in g["slides"]:
            n = e["n"]
            mis = e["look_for"]["mistake"].strip()
            if BARE.match(mis):
                rows.append((slug, n, "BARE_MISTAKE", mis))
            if n - 1 >= len(slides):
                continue
            sl = slides[n - 1]
            if sl["multi"] or not sl["answers"] or sl["sec"] not in SINGLE:
                continue
            ans = sl["answers"][0][1]
            cn = core_nums(ans)
            if not cn:
                continue
            target = cn[-1]
            q = set(C.nums(qtext[n - 1]))
            say = set(C.nums(e["say"]))
            if target in say and target not in q:
                rows.append((slug, n, "SAY_GIVES_ANSWER", e["say"] + "  ||  answer: " + ans[:80]))
    return rows


def main(argv):
    grade = argv[argv.index("--grade") + 1] if "--grade" in argv else None
    rows = sweep(grade)
    if "--tsv" in argv:
        for r in rows:
            print("\t".join(str(x) for x in r))
    else:
        for r in rows:
            print(f"{r[0]} s{r[1]} {r[2]}: {r[3]}")
    by = {}
    for r in rows:
        k = (C.grade_of(r[0]), r[2])
        by[k] = by.get(k, 0) + 1
    print("\nCounts:", file=sys.stderr)
    for k in sorted(by):
        print(f"  {k[0]:>3} {k[1]}: {by[k]}", file=sys.stderr)


if __name__ == "__main__":
    main(sys.argv[1:])
