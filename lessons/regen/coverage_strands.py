"""Coverage of the strand plug-ins (Addition and Subtraction, Multiplication and
Division, Fractions) on their lesson problems.

Same method as coverage.py (it reuses coverage.py's lesson reader): every lesson
problem (Check, I Do, We Do, You Do, Exit ticket; not the warm-up review) of the
strand's lessons (lessons/intervention/pathways.json, lessons/_kit/defs) is sorted
into one of the strand's generator types, or "not yet".

The rules come from each strand's own rules file, lessons/regen/strands/<name>_rules.json:
    {"strand": "<pathways strand id>",
     "not_yet": "<regex: problems never matched (word problems, reasoning ...)>",
     "rules": [{"type": "<registered type>", "pattern": "<regex>", "grades": "K G1 G2"}, ...]}
The first rule that matches wins. Patterns are case-insensitive.

    python3 lessons/regen/coverage_strands.py [--json handoff/regen-strands/coverage.json] [--samples N]
"""
import argparse, json, re, sys
from pathlib import Path
from collections import Counter, defaultdict

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import coverage as cpv  # noqa: E402  (read only: its lesson reader)

GRADE_ORDER = ["PK", "K", "G1", "G2", "G3", "G4", "G5"]


def strand_lessons(strand_id):
    d = json.loads((ROOT / "lessons/intervention/pathways.json").read_text())
    s = [x for x in d["strands"] if x["id"] == strand_id][0]
    return [(r["grade"], L) for r in s["rungs"] for st in r["steps"] for L in st["lessons"]]


def strand_rows(strand_id):
    cpv.cpv_lessons = lambda: strand_lessons(strand_id)  # point the reader at this strand
    return cpv.rows()


def load_rules(f):
    d = json.loads(f.read_text())
    nyet = re.compile(d["not_yet"], re.I) if d.get("not_yet") else None
    rules = [(r["type"], re.compile(r["pattern"], re.I), set(r.get("grades", " ".join(GRADE_ORDER)).split())) for r in d["rules"]]
    return d["strand"], nyet, rules


def classify(text, grade, nyet, rules):
    if nyet and nyet.search(text):
        return None
    for t, rx, grades in rules:
        if rx.search(text):
            return t if grade in grades else None
    return None


def run(f, nsamples):
    strand, nyet, rules = load_rules(f)
    rs, skipped = strand_rows(strand)
    by_type, by_grade, total_grade, lessons = Counter(), defaultdict(Counter), Counter(), defaultdict(set)
    samples = defaultdict(list)
    for r in rs:
        t = classify(r["text"], r["grade"], nyet, rules)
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
    for f in sorted((HERE / "strands").glob("*_rules.json")):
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
