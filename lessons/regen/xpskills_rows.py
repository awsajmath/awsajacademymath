"""The lesson problems (I Do, We Do, You Do; with the Check and the Exit ticket) of every lesson in
lessons/intervention/pathways.json, as JSON on stdout, for build_xpskills.js (the Extra practice sheet's skill fit):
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

out = {}
d = json.loads((cs.ROOT / "lessons/intervention/pathways.json").read_text())
for s in d["strands"]:
    # (Counting and Place Value: coverage.py's own reader, which has no picture text)
    rows, _ = cs.cpv.rows() if s["id"] == "counting-place-value" else cs.strand_rows(s["id"])
    for r in rows:
        row = {"text": r["text"], "answer": r["answer"]}
        if "pictext" in r:
            row["pictext"] = str(r["pictext"])
        out.setdefault(r["lesson"], {})["%s-%d" % (r["part"], r["n"])] = row
json.dump(out, sys.stdout, ensure_ascii=False)
