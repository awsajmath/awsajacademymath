"""Which lesson problems get the Regenerate corner buttons (lessons/player/regenbtns.js), and with what.

Reads (never writes) the Regenerate engine's coverage scripts:
  lessons/regen/coverage.py          Counting and Place Value lessons: rows(), classify(), params_for(), tiers_for()
  lessons/regen/coverage_strands.py  the other strands (Addition and Subtraction, Multiplication and Division, Fractions)
and writes ONE small data file for the player (no problem text):

  lessons/player/regen_matches.json
    {"v": 1, "lessons": {lessonId: [[part, n, type, params, hide], ...]}}
    lessonId = the lesson def's id (= window.LESSON.id on the lesson page)
    part     = "prereq" | "ido" | "wedo" | "youdo" | "exit";  n = the problem's index in that list of the def
    params   = the engine params: grade, the wording's parameters and tier (the lesson problem's own size: coverage.py
               params_for / tiers_for for CPV, coverage_strands.py params_for / tiers_for for the strands)
    hide     = "" or "e" (Regen.canEasier is false: no Easier button), "h" (Regen.canHarder is false: no Harder button), "eh"

Every match is generated once here (Same, Easier, Harder, and an 8-problem practice page, in node with the same engine
files the player loads); a match the engine cannot make is left out and counted.

It also checks where each match goes on the lesson's page (lessons/<slug>/index.html), the same way the player does
(regenbtns.js placeOf): Check slide boxes = prereq, I Do slides = ido, We Do slides = wedo, You Do list rows and
Extra Practice slides = youdo, Exit boxes = exit (the page's L.guideProblems labels say which You Do and Exit problems
are on the sheet and which went to Extra Practice). It prints matched / on screen / unmatched counts by grade.

    python3 lessons/player/build_regen_matches.py [--report OUT.json]
"""
import argparse, glob, html, json, os, re, subprocess, sys
from collections import Counter, defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
REGEN = ROOT / "lessons" / "regen"
sys.path.insert(0, str(REGEN))
import coverage as cpv            # noqa: E402  (read only)
import coverage_strands as cs     # noqa: E402  (read only)

OUT = HERE / "regen_matches.json"
PARTS = ["prereq", "ido", "wedo", "youdo", "exit"]

# node: load the engine as the player does, generate each match, return the ones that work
CHECK_JS = r"""
const path = require('path'), fs = require('fs');
const D = process.argv[1];
const R = require(path.join(D, 'regen.js'));
for (const dir of ['types', 'strands']) for (const f of fs.readdirSync(path.join(D, dir)).filter(f => /^[a-z0-9]+\.js$/.test(f)).sort()) require(path.join(D, dir, f));
let input = ''; process.stdin.on('data', d => input += d);
process.stdin.on('end', () => {
  const out = JSON.parse(input).map(it => {
    try {
      if (!R.TYPES[it.type]) return 'no type';
      const P = it.params, same = R.generate(it.type, P, 'same', 'v1');
      if (R.canEasier(same)) R.generate(it.type, Object.assign({}, P, { tier: same.tier }), 'easier', 'v1');
      if (R.canHarder(same)) R.generate(it.type, Object.assign({}, P, { tier: same.tier }), 'harder', 'v1');
      R.generate(it.type, P, 'same', 'v2');
      const pg = R.practicePage([{ type: it.type, params: P }], { count: 8, level: 'mixed' }, 'v1');
      if (pg.problems.length !== 8) return 'practice page';
      return { e: R.canEasier(it.type, P), h: R.canHarder(it.type, P) };
    } catch (e) { return String(e.message || e).slice(0, 80); }
  });
  process.stdout.write(JSON.stringify(out));
});
"""


def collect():
    """[(grade, lesson, part, n, type, params, text)] for every matched lesson problem (CPV first; a strand row of the same
    problem is not added twice)"""
    out, seen = [], set()
    rows, skipped = cpv.rows()
    items = []
    for r in rows:
        t = cpv.classify(r["text"], r["grade"], r["answer"])
        if t:
            items.append((r, t, cpv.params_for(t, r["text"], r["grade"], r["answer"])))
    tiered = cpv.tiers_for([(t, P) for r, t, P in items])
    for (r, t, P), Q in zip(items, tiered):
        k = (r["lesson"], r["part"], r["n"])
        if k in seen:
            continue
        seen.add(k)
        out.append((r["grade"], r["lesson"], r["part"], r["n"], t, Q, r["text"]))
    for f in sorted((REGEN / "strands").glob("*_rules.json")):
        strand, nyet, rules = cs.load_rules(f)
        srows, sk = cs.strand_rows(strand)
        skipped += sk
        for r in srows:
            t = cs.classify(r["text"], r["grade"], nyet, rules)
            k = (r["lesson"], r["part"], r["n"])
            if not t or k in seen:
                continue
            seen.add(k)
            # the lesson problem's own level (coverage_strands.params_for: its wording and size; a CPV type in a strand's
            # rules reads its wording and number like the CPV lessons do)
            out.append((r["grade"], r["lesson"], r["part"], r["n"], t, cs.params_for(t, r["text"], r["grade"]), r["text"]))
    # one node call sets every strand problem's tier
    k = [i for i, it in enumerate(out) if "key" in it[5] or "n" in it[5]]
    for i, Q in zip(k, cs.tiers_for([(out[i][4], out[i][5]) for i in k])):
        out[i] = out[i][:5] + (Q,) + out[i][6:]
    return out, skipped


def check(items):
    req = [dict(type=t, params=P) for g, l, part, n, t, P, _ in items]
    res = subprocess.run(["node", "-e", CHECK_JS, str(REGEN)], input=json.dumps(req), capture_output=True, text=True, check=True)
    return json.loads(res.stdout)


# ---------------------------------------------------------------- where a match goes on the lesson page (mirrors regenbtns.js)
def lesson_pages():
    """lesson id -> index.html path"""
    m = {}
    for f in glob.glob(str(ROOT / "lessons" / "*" / "index.html")):
        with open(f, encoding="utf-8") as fh:
            g = re.search(r'window\.LESSON = \{"id": "([^"]+)"', fh.read())
        if g:
            m.setdefault(g.group(1), f)
    return m


def page_slots(path):
    """{(part, n): the element the buttons go on} for every problem the page shows (None: the page has no problem map)"""
    from bs4 import BeautifulSoup
    t = open(path, encoding="utf-8").read()
    gm = re.search(r"Object\.assign\(window\.LESSON, (\{.*?\})\);</script>", t, re.S)
    GP = json.loads(gm.group(1)).get("guideProblems", {}) if gm else {}
    if not GP:
        return None
    s = BeautifulSoup(t, "html.parser")
    secs = s.select("#stage > section") or s.select("#stage section")
    bar = lambda sec: (sec.select_one(":scope > .bar").get_text(" ", strip=True) if sec.select_one(":scope > .bar") else "")
    keys = lambda p: sorted(int(k.split("-")[1]) for k in GP if k.startswith(p + "-"))
    num = lambda k, pre: int(re.match(pre + r" (\d+)", GP[k]["label"]).group(1)) - 1
    at = {}
    # Check: the first Check slide with boxes and no answers; its boxes in order
    chk = [x for x in secs if x.get("data-sec") == "Check" and x.select(".ccell") and not x.select(".aval")]
    cells, pre = (chk[0].select(".cgrid > .ccell") if chk else []), keys("pre")
    if len(cells) == len(pre):
        for i, n in enumerate(pre): at[("prereq", n)] = cells[i]
    # I Do, We Do: one problem per slide, in order
    for part, sec in (("ido", "I Do"), ("wedo", "We Do")):
        sl, ks = [x for x in secs if x.get("data-sec") == sec and x.select(":scope > .badge.pb")], keys(part)
        if len(sl) == len(ks):
            for i, n in enumerate(ks): at[(part, n)] = sl[i]
    # You Do: the list's rows ("You Do 3" is row 3); a lesson built with one You Do problem per slide: those slides
    yl = [x for x in secs if x.get("data-sec") == "You Do" and x.select(".ylist") and not x.select(".ylist.ans")]
    lis = yl[0].select(".ylist > li") if yl else []
    single = [x for x in secs if x.get("data-sec") == "You Do" and x.select(":scope > .badge.pb") and not bar(x).startswith("Extra Practice")]
    yd = [k for k in GP if k.startswith("youdo-") and re.match(r"You Do \d+", GP[k]["label"])]
    for k in yd:
        i, n = num(k, "You Do"), int(k.split("-")[1])
        if len(lis) == len(yd): at[("youdo", n)] = [lis[i]] + yl[0].select("template.ypop")[i:i + 1]   # a row shows its prompt; its big copy has the rest
        elif len(single) == len(yd): at[("youdo", n)] = single[i]
    # Exit: the exit slide's boxes ("Exit 2" is box 2)
    ecs = [x for x in secs if x.get("data-sec") == "Exit"]
    ex = [k for k in GP if k.startswith("exit-") and re.match(r"Exit \d+", GP[k]["label"])]
    eb = ecs[0].select(".egrid > .ecell") if ecs else []
    if len(eb) == len(ex):
        for k in ex: at[("exit", int(k.split("-")[1]))] = eb[num(k, "Exit")]
    # Extra Practice slides (after the exit ticket): You Do and exit problems that did not fit on the sheet
    extra = [x for x in secs if x.get("data-sec") == "You Do" and bar(x).startswith("Extra Practice")]
    xp = [k for k in GP if re.match(r"Extra Practice \d+", GP[k]["label"])]
    if len(extra) == len(xp):
        for k in xp:
            part = k.split("-")[0]
            if part in ("youdo", "exit"): at[(part, int(k.split("-")[1]))] = extra[num(k, "Extra Practice")]
    return at


def nums(s):
    return {x.replace(",", "") for x in re.findall(r"\d[\d,]*\d|\d", s)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report")
    a = ap.parse_args()
    items, skipped = collect()
    errs = check(items)
    bad = Counter(e for e in errs if isinstance(e, str))
    pages = lesson_pages()
    slots = {}
    by = defaultdict(Counter)
    data = defaultdict(list)
    for (g, l, part, n, t, P, text), e in zip(items, errs):
        if isinstance(e, str):
            by[g]["engine"] += 1
            continue
        by[g]["matched"] += 1
        if l not in slots:
            slots[l] = page_slots(pages[l]) if l in pages else None
        el = (slots[l] or {}).get((part, n))
        if el is None:
            why = "no page" if l not in pages else "no map" if slots[l] is None else "not placed"
            by[g][why] += 1
            continue
        # the problem on the page is this def problem: its own numbers are on screen (a page built from an older def is left out)
        bits = text.split(" | ")
        want = nums(bits[0] + " " + bits[-1].replace("[PIC]", " "))
        have = set().union(*(nums(x.get_text(" ")) for x in (el if isinstance(el, list) else [el])))
        if len(want - have) > len(want) // 2:
            by[g]["text differs"] += 1
            continue
        by[g]["on screen"] += 1
        # the 5th item: what to hide ("e": no Easier, the lesson problem is already the easiest kind; "h": no Harder)
        data[l].append([part, n, t, {k: v for k, v in P.items() if v is not None}, ("" if e["e"] else "e") + ("" if e["h"] else "h")])
    OUT.write_text(json.dumps({"v": 1, "lessons": {k: data[k] for k in sorted(data)}}, separators=(",", ":"), ensure_ascii=False) + "\n")
    order = ["PK", "K", "G1", "G2", "G3", "G4", "G5"]
    tot = Counter()
    print(f"{sum(map(len, data.values()))} problems with buttons in {len(data)} lessons -> {OUT.relative_to(ROOT)} ({OUT.stat().st_size // 1024} KB);"
          f" {len(skipped)} lessons skipped (their def does not import alone)")
    print(f"  the engine could not make {sum(bad.values())}: {dict(bad.most_common(4))}")
    for g in order:
        if g in by:
            tot.update(by[g])
            un = by[g]["not placed"] + by[g]["text differs"] + by[g]["no page"] + by[g]["no map"]
            print(f"  {g:3} matched {by[g]['matched']:5}  on screen {by[g]['on screen']:5}  unmatched {un:4}"
                  f" (count off {by[g]['not placed']}, numbers differ {by[g]['text differs']}, no page {by[g]['no page']},"
                  f" no problem map {by[g]['no map']})  engine failed {by[g]['engine']}")
    print(f"  all: matched {tot['matched']}  on screen {tot['on screen']}  count off {tot['not placed']}  numbers differ {tot['text differs']}"
          f"  no page {tot['no page']}  no map {tot['no map']}  engine failed {tot['engine']}")
    if a.report:
        Path(a.report).write_text(json.dumps({g: dict(by[g]) for g in order if g in by}, indent=1))


if __name__ == "__main__":
    main()


