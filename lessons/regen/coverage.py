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
    ("round", r"\bRound [\d,]+|rounds to|nearest (10|100|1,000)"),
    ("digitvalue", r"value of the \d|what is the \d worth"),
    ("sequence", r"Complete the number line"),
    ("numberline", r"arrow|number line|halfway"),
    ("order", r"smallest to greatest|greatest to smallest|in order|\bOrder\b"),
    ("compare", r"[<>]|or =|Which (number )?is (greater|less|bigger|smaller)|Circle the (bigger|greater|smaller)"),
    ("moreless", r"\b(1|10|100|1,000|10,000|100,000) (more|less)\b"),
    ("partition", r"\bPartition\b|expanded form|= \s*\+|Find the whole"),
    ("numwords", r"numeral for"),
    ("sequence", r"Count (on|back|in \d)|number track|What comes (after|before)|missing number|Keep counting|comes next"),
    ("tensones", r"Write the number shown|tens and .*ones|Write the number\.? \| \[PIC\]|How many .*(blocks|counters)\?|The number is"),
    ("count", r"How many|Count the|\bCount\.|Touch and count"),
]
RULES = [(t, re.compile(p, re.I)) for t, p in RULES]


def cpv_lessons():
    d = json.loads((ROOT / "lessons/intervention/pathways.json").read_text())
    cpv = [s for s in d["strands"] if s["id"] == "counting-place-value"][0]
    return [(r["grade"], L) for r in cpv["rungs"] for st in r["steps"] for L in st["lessons"]]


def rows():
    sys.path.insert(0, str(KIT))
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
                out.append(dict(grade=grade, lesson=lid, part=part, n=k, text=t, answer="" if ans is None else html.unescape(str(ans)),
                                pic=bool(p.get("svg")) or "[PIC]" in t))
    return out, skipped


GRADES = {"count": "PK K G1", "moreless": "K G1 G2 G3 G4 G5", "tensones": "K G1 G2 G3 G4 G5", "partition": "K G1 G2 G3 G4 G5",
          "compare": "PK K G1 G2 G3 G4 G5", "order": "K G1 G2 G3 G4 G5", "numberline": "PK K G1 G2 G3 G4 G5", "round": "G2 G3 G4 G5",
          "digitvalue": "G1 G2 G3 G4 G5", "times10": "G3 G4 G5", "sequence": "PK K G1 G2 G3 G4 G5", "numwords": "K G1 G2 G3 G4 G5"}


def classify(text, grade):
    if NOT_YET.search(text):
        return None
    for t, rx in RULES:
        if rx.search(text):
            return t if grade in GRADES[t].split() else None
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json")
    a = ap.parse_args()
    rs, skipped = rows()
    by_type, by_grade, total_grade, lessons = Counter(), defaultdict(Counter), Counter(), defaultdict(set)
    samples = defaultdict(list)
    for r in rs:
        t = classify(r["text"], r["grade"])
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
