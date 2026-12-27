"""Match audit for the word-problem bank (L1, Tim 11 Dec).

A lesson word problem gets the bank's Regenerate buttons only when its schema is right. The schema comes from a HAND tag
(lessons/regen/banks/wp_tags.json), never from a regex. This audit checks that:

  1. every tag names a lesson problem that still exists, with the same words (the def was not edited under it);
  2. every tag names a bank cell: the schema is taught in that grade, the band exists, the unknown is one of the schema's,
     and the grade's frames ask for that unknown;
  3. the tag agrees with the wording's cue words (times as -> Times as many; more than, fewer, longer -> Compare;
     each, share, groups of -> Equal groups; left, away -> Take away or a missing part);
  4. lessons/player/regen_matches.json gives a bank type (wp_...) to tagged problems only, with the tag's own type,
     unknown and band;
  5. every Easier and Harder level of a bank problem's ladder is a word problem with the same routine (Tim, 11 Dec: "This
     does not seem to be a word problem so should not be on the Harder"): a wp_ type, 2 levels each way, and an edge tier
     (wp_style.json edges: within 3 and 5, Grade 1 pictures, small groups, Grade 6) keeps the problem's own schema.

It also lists the lesson word problems that have no tag, with the button they have now (none, or a skill type), so the
list can be read by a person. Exit code 1 when a check fails.

    python3 lessons/regen/wp_audit.py [--list]
"""
import json, re, sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import coverage as cpv            # noqa: E402  (read only)
import coverage_strands as cs     # noqa: E402  (read only)

STRANDS = ["addition-subtraction", "multiplication-division-operations", "counting-place-value", "measurement",
           "fractions-decimals-percentages", "operations-algebra", "statistics-data"]
CUES = [  # (pattern, schemas the wording allows)
    (r"\btimes as\b", {"wp_timesmany"}),
    (r"\bmore\b[^.?]*\bthan\b|\bfewer\b|\blonger\b|\btaller\b|\bwarmer\b|How many more [a-z]+ does", {"wp_compare"}),
    (r"\beach\b|\bshare|\bgroups? of\b|\bpacks? of\b|\bbags? of\b|\btowers? of\b|\bequal\b", {"wp_equalgroups"}),
    (r"\bleft\b|\baway\b|\bsold\b|\bpop\b|\bspends?\b", {"wp_takeaway", "wp_puttogether"}),
]


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def lesson_rows():
    """(lesson, part, n) -> the problem's words, for every lesson problem the strand readers see"""
    rows = {}
    for st in STRANDS:
        for r in cs.strand_rows(st)[0]:
            rows.setdefault((r["lesson"], r["part"], r["n"]), r["text"].split(" | ")[0])
    for r in cpv.rows()[0]:
        rows.setdefault((r["lesson"], r["part"], r["n"]), r["text"].split(" | ")[0])
    # and the lessons made in one file, which those readers skip (word problem lessons, mixed review days): the lesson list
    import contextlib, html, io
    sys.path.insert(0, str(cpv.KIT))
    with contextlib.redirect_stdout(io.StringIO()):
        import lessons as LS
    days = {d["id"] for d in json.loads((ROOT / "lessons" / "index.json").read_text(encoding="utf-8")).get("review_days", [])}
    for L in LS.LESSONS:
        for part in ("ido", "wedo", "youdo", "exit"):
            for n, p in enumerate(L.get(part) or []):
                k, t = (L["id"], part, n), html.unescape(re.sub(r"<[^>]+>", " ", cs._text(p.get("prompt"))))
                if L["id"] in days:
                    rows[k] = t
                else:
                    rows.setdefault(k, t)
    return rows


def word_problem(story):
    """the audit's own word-problem finder (the same test that built the hand list): two numbers, a How many / How much
    question, two sentences or more, and no picture, reasoning or remainder words"""
    if len(re.findall(r"\d[\d,]*(?:\.\d+)?", story)) != 2 or not re.search(r"\bHow (many|much)\b", story):
        return False
    if len(re.split(r"(?<=[.?!])\s+", story)) < 2:
        return False
    return not re.search(r"\[PIC\]|Tiny|true or false|Explain|Which|round|estimate|o.clock|minutes|hours|/|half|quarter|%"
                         r"|remainder|left over|\bdivide\b|\bmultiply\b|Circle|ways", story, re.I)


def main():
    show = "--list" in sys.argv
    banks = HERE / "banks"
    style = json.loads((banks / "wp_style.json").read_text(encoding="utf-8"))
    tags = json.loads((banks / "wp_tags.json").read_text(encoding="utf-8"))["tags"]
    frames = {}
    for t in style["schemas"]:
        d = json.loads((banks / (t + ".json")).read_text(encoding="utf-8"))
        frames[t] = d["frames"] if isinstance(d, dict) else d
    rows = lesson_rows()
    matches = json.loads((ROOT / "lessons/player/regen_matches.json").read_text(encoding="utf-8"))["lessons"]
    got = {(l, m[0], m[1]): m for l, ms in matches.items() for m in ms}
    fails, warns = [], []

    for key, tg in sorted(tags.items()):
        l, part, n = key.split("|")
        k = (l, part, int(n))
        g = "K" if l.startswith("K_") else l.split("_")[0]
        t, u, b = tg["type"], tg["unknown"], tg["band"]
        # 1. the lesson problem is still there, with the same words
        if k not in rows:
            fails.append(f"{key}: no such lesson problem")
        elif norm(rows[k]) != norm(tg["q"]):
            fails.append(f"{key}: the lesson's words changed: {rows[k][:70]!r}")
        # 2. a bank cell
        sc = style["schemas"].get(t)
        if not sc:
            fails.append(f"{key}: {t} is not a bank schema")
            continue
        cell = [f for f in frames[t] if f["grade"] == g and not f.get("edge")]
        if not cell:
            fails.append(f"{key}: {t} has no {g} frames")
            continue
        if u not in sc["unknowns"]:
            fails.append(f"{key}: {t} has no unknown {u!r}")
        if b not in {f["band"] for f in cell}:
            fails.append(f"{key}: {g} {t} has no band {b}")
        if u not in {f["unknown"] for f in cell}:
            fails.append(f"{key}: {g} {t} never asks for the {u}")
        elif u not in {f["unknown"] for f in cell if f["band"] == b}:
            warns.append(f"{key}: {g} {t} band {b} has no {u} frame (another band's frame is not lent; Same asks another unknown)")
        # 3. the wording's cue words
        q = tg["q"]
        if t == "wp_timesmany" and not re.search(r"\btimes as\b", q):
            fails.append(f"{key}: Times as many without 'times as': {q[:60]!r}")
        for pat, ok in CUES:
            if re.search(pat, q, re.I) and t not in ok:
                (fails if "wp_timesmany" in ok else warns).append(f"{key}: {t} but the words say {sorted(ok)}: {q[:60]!r}")
                break
        # 4. the player's match is this tag
        m = got.get(k)
        if not m:
            fails.append(f"{key}: not in regen_matches.json (run lessons/player/build_regen_matches.py)")
        elif m[2] != t or m[3].get("unknown") != u or m[3].get("tier") != b or m[3].get("grade") != g:
            fails.append(f"{key}: regen_matches.json has {m[2]} {m[3]}, the tag says {t} {u} band {b}")

    # 4. no bank type without a tag
    for k, m in got.items():
        if m[2].startswith("wp_") and "|".join(map(str, k)) not in tags:
            fails.append(f"{'|'.join(map(str, k))}: {m[2]} in regen_matches.json with no hand tag")

    # 5. the ladders of the bank problems: word problems all the way, the edge tiers in the problem's own schema
    specs = json.loads((ROOT / "lessons/player/regen_matches.json").read_text(encoding="utf-8")).get("specs", [])
    for k, m in got.items():
        if not m[2].startswith("wp_") or len(m) < 6 or not m[5]:
            continue
        lad, key = m[5], "|".join(map(str, k))
        if len(lad.get("p", [])) + lad.get("a", 0) < 2 or len(lad.get("e", [])) + 2 - lad.get("a", 0) < 2:
            fails.append(f"{key}: fewer than 2 levels below or above")
        for i in lad.get("p", []) + lad.get("e", []):
            sp = specs[i]
            if not sp[0].startswith("wp_"):
                fails.append(f"{key}: a ladder level is not a word problem: {sp[0]} ({sp[3]})")
            elif sp[1].get("edge") and (sp[0] != m[2] or sp[1]["edge"] not in style["edges"]):
                fails.append(f"{key}: edge level {sp[0]} {sp[1]['edge']} is not this problem's schema")

    # the untagged lesson word problems, with the button they have now
    untagged = Counter()
    lines = []
    for k, story in sorted(rows.items()):
        key = "|".join(map(str, k))
        if key in tags or not word_problem(story) or k[0].startswith("PK"):
            continue
        now = got[k][2] if k in got else "none"
        untagged[now] += 1
        lines.append(f"  {key}: {now}: {story[:90]}")
    by = Counter((("K" if k.startswith("K_") else k.split("_")[0]), v["type"][3:]) for k, v in tags.items())
    print(f"word-problem bank audit: {len(tags)} hand tags, {sum(1 for m in got.values() if m[2].startswith('wp_'))} bank buttons")
    print("  tags by grade and schema: " + ", ".join(f"{g} {s} {c}" for (g, s), c in sorted(by.items())))
    print(f"  untagged lesson word problems: {sum(untagged.values())} (their button now: {dict(untagged.most_common())})")
    if show:
        print("\n".join(lines))
    for w in warns:
        print("  note:", w)
    for f in fails:
        print("  FAIL:", f)
    print(f"{len(fails)} failed, {len(warns)} notes")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
