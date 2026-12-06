"""Which paper questions (warm-up, homework, exit papers) get Easier, Same, Harder and Practice page in their corner
button (lessons/player/probmenu.js; the paper player lessons/paper/paper.js), and with what.

The same sorting as the lesson problems (build_regen_matches.py): the Regenerate engine's coverage scripts
lessons/regen/coverage.py (Counting and Place Value) and coverage_strands.py (the other strands) read the question's
words (its prompt and its number sentence) and give the engine type and params (the question's own size: tier).
Every match is generated once in node with the engine files the player loads (Same, Easier, Harder, an 8-problem
practice page); a match the engine cannot make is left out and counted.

Writes one small data file per lesson (no question text; the paper player fetches only its own lesson's):
  lessons/player/paper_matches/<slug>.json
    {"v": 1, "papers": {"<file>": {"<item id>": [type, params, hide]}}}     file = warmup-core, homework-support, exit ...
    hide = "" or "e" (no Easier: already the easiest kind), "h" (no Harder), "eh"

    python3 lessons/player/build_paper_matches.py
"""
import glob, html, json, os, re, subprocess, sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
REGEN = ROOT / "lessons" / "regen"
sys.path.insert(0, str(REGEN)); sys.path.insert(0, str(HERE))
import coverage as cpv            # noqa: E402  (read only)
import coverage_strands as cs     # noqa: E402  (read only)
from build_regen_matches import CHECK_JS  # noqa: E402

OUT = HERE / "paper_matches"
FILES = ("warmup-core", "warmup-support", "homework-core", "homework-support", "exit")
TAG = re.compile(r"<[^>]+>")


def words(it):
    """the question's words as the lesson problems read them: the prompt, its number sentence (a box is a gap)"""
    t = str(it.get("prompt") or "")
    w = it.get("work")
    if isinstance(w, str) and w.strip():
        t += " " + w
    t = html.unescape(TAG.sub(" ", t)).replace("{B}", " ").replace("□", " ")
    return re.sub(r"\s+", " ", t).strip()


def items_of(d):
    if d.get("sections"):
        for s in d["sections"]:
            yield from s.get("items", [])
    else:
        yield from d.get("items", [])


def main():
    rules = [cs.load_rules(f) for f in sorted((REGEN / "strands").glob("*_rules.json"))]
    found, kinds = [], Counter()
    for f in sorted(glob.glob(str(ROOT / "lessons" / "papers" / "*" / "*.json"))):
        name = Path(f).stem
        if name not in FILES:
            continue
        slug = Path(f).parent.name
        try:
            d = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        grade = str(d.get("grade") or (d.get("grades") or [""])[0] or "").upper()
        if not grade:
            m = re.match(r"(pk|k|g\d)-", slug)
            grade = m.group(1).upper() if m else ""
        for it in items_of(d):
            if it.get("choices") or it.get("kind") in ("circle", "pick", "draw"):
                kinds["choices or drawing"] += 1
                continue
            text, ans = words(it), str(it.get("answer") or "")
            if not text or not it.get("id"):
                continue
            t = cpv.classify(text, grade, ans)
            if t:
                found.append((slug + "/" + name, it["id"], t, cpv.params_for(t, text, grade, ans), "cpv"))
                continue
            for strand, nyet, rl in rules:
                t = cs.classify(text, grade, nyet, rl)
                if t:
                    found.append((slug + "/" + name, it["id"], t, cs.params_for(t, text, grade), "strand"))
                    break
            else:
                kinds["no type"] += 1
    # one node call each sets the tiers
    ci = [i for i, x in enumerate(found) if x[4] == "cpv"]
    for i, Q in zip(ci, cpv.tiers_for([(found[i][2], found[i][3]) for i in ci])):
        found[i] = found[i][:3] + (Q,) + found[i][4:]
    si = [i for i, x in enumerate(found) if x[4] == "strand" and ("key" in x[3] or "n" in x[3])]
    for i, Q in zip(si, cs.tiers_for([(found[i][2], found[i][3]) for i in si])):
        found[i] = found[i][:3] + (Q,) + found[i][4:]
    req = [dict(type=t, params=P) for _, _, t, P, _ in found]
    res = json.loads(subprocess.run(["node", "-e", CHECK_JS, str(REGEN)], input=json.dumps(req), capture_output=True, text=True, check=True).stdout)
    data, bad = {}, Counter()
    for (pk, iid, t, P, _), e in zip(found, res):
        if isinstance(e, str):
            bad[e] += 1
            continue
        data.setdefault(pk, {})[iid] = [t, {k: v for k, v in P.items() if v is not None}, ("" if e["e"] else "e") + ("" if e["h"] else "h")]
    OUT.mkdir(exist_ok=True)
    for f in OUT.glob("*.json"):
        f.unlink()
    by = {}
    for pk in sorted(data):
        slug, name = pk.split("/")
        by.setdefault(slug, {})[name] = data[pk]
    for slug, v in by.items():
        (OUT / (slug + ".json")).write_text(json.dumps({"v": 1, "papers": v}, separators=(",", ":"), ensure_ascii=False) + "\n")
    n = sum(map(len, data.values()))
    kb = sum(f.stat().st_size for f in OUT.glob("*.json")) // 1024
    print(f"{n} paper questions with Easier / Same / Harder in {len(data)} papers of {len(by)} lessons -> {OUT.relative_to(ROOT)}/ ({kb} KB)")
    print(f"  the engine could not make {sum(bad.values())}: {dict(bad.most_common(4))}; left out: {dict(kinds)}")


if __name__ == "__main__":
    main()
