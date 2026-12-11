"""Rebuild "not_yet" in addsub_rules.json from "not_yet_base" and the rules marked "rescue": true.

coverage_strands.classify reads "not_yet" BEFORE the rules, and the base "not_yet" holds back whole families of wording
("Circle", "How many?", "Count them", word-problem nouns ...). A rule marked "rescue" is a narrow pattern for a lesson
problem that such wording would hold back although its type makes it right (a Check box "| Count the dots. [PIC]", a
K "Count. Write the answer." column sum). Its pattern goes in front of the base as a negative lookahead, so those problems
reach the rules (first match wins, grades as usual). Run after editing a rescue rule:

    python3 lessons/regen/strands/addsub_rules_build.py
"""
import json, re
from pathlib import Path

F = Path(__file__).resolve().parent / "addsub_rules.json"


def build():
    d = json.loads(F.read_text())
    if "not_yet_base" not in d:
        d["not_yet_base"] = d["not_yet"]
    rescue = [r["pattern"] for r in d["rules"] if r.get("rescue")]
    for p in rescue:
        re.compile(p)
    d["not_yet"] = ("^(?![\\s\\S]*?(?:" + "|".join("(?:%s)" % p for p in rescue) + "))" if rescue else "") + d["not_yet_base"]
    re.compile(d["not_yet"])
    order = ["strand", "not_yet", "not_yet_note", "not_yet_base", "rules"]
    d = {k: d[k] for k in order if k in d} | {k: v for k, v in d.items() if k not in order}
    F.write_text(json.dumps(d, indent=1, ensure_ascii=False))
    return len(rescue)


if __name__ == "__main__":
    print(f"addsub_rules.json: not_yet rebuilt with {build()} rescue rules")
