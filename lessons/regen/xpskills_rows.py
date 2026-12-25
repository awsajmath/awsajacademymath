"""The lesson problems (I Do, We Do, You Do; with the Check and the Exit ticket) of every lesson in
lessons/intervention/pathways.json, and of the GRADE_ONLY lessons below, as JSON on stdout, for build_xpskills.js (the Extra practice sheet's skill fit):
    {"<lesson id>": {"ido-0": {"text": ..., "answer": ..., "pictext": ...}, ...}, ...}
Read only: the same reader as coverage_strands.py.
    python3 lessons/regen/xpskills_rows.py > rows.json
"""
import json, sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import coverage_strands as cs  # noqa: E402

# lessons that are on a grade's calendar only, in no Intervention strand (the 6 new lessons of 25 Dec)
GRADE_ONLY = [("G1", "G1_Find_the_missing_number_within_20"), ("G1", "G1_Word_problems_join_and_take_away"),
              ("G1", "G1_Word_problems_put_together_and_take_apart"), ("G1", "G1_Word_problems_how_many_more_how_many_fewer"),
              ("G2", "G2_Add_within_20_pick_a_fast_way"), ("G2", "G2_Subtract_within_20_think_of_the_add_fact")]
in_strand = cs.strand_lessons
cs.strand_lessons = lambda sid: GRADE_ONLY if sid == "grade-only" else in_strand(sid)

out = {}
d = json.loads((cs.ROOT / "lessons/intervention/pathways.json").read_text())
for s in d["strands"] + [{"id": "grade-only"}]:
    # (Counting and Place Value: coverage.py's own reader, which has no picture text)
    rows, _ = cs.cpv.rows() if s["id"] == "counting-place-value" else cs.strand_rows(s["id"])
    for r in rows:
        row = {"text": r["text"], "answer": r["answer"]}
        if "pictext" in r:
            row["pictext"] = str(r["pictext"])
        out.setdefault(r["lesson"], {})["%s-%d" % (r["part"], r["n"])] = row
json.dump(out, sys.stdout, ensure_ascii=False)
