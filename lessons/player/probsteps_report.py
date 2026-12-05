"""Which lesson problems have a Steps button (lessons/player/probsteps.js), and which have no steps data yet.

Places the problems on each lesson page the way probsteps.js does (its places(): warm-up boxes, Check boxes, I Do / We Do
slides, You Do rows or slides, Exit boxes, Extra Practice slides; the page's L.guideProblems labels) and counts a problem
as "with steps" when it has any of:
  engine  a Regenerate match (lessons/player/regen_matches.json): its own steps when the engine can rebuild it, else a
          worked example of the same kind
  guide   the lesson guide's "How to do it" list for that problem
  paper   a warm-up / homework paper item (lessons/papers/<slug>/*.json) with steps whose words are the problem's words
Writes handoff/player-requests/probsteps_missing.md (counts by grade, then each problem without steps) unless --no-write.

    python3 lessons/player/probsteps_report.py [--no-write]
"""
import glob, html, json, re, sys
from collections import Counter, defaultdict
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "handoff" / "player-requests" / "probsteps_missing.md"
GRADES = ["PK", "K", "G1", "G2", "G3", "G4", "G5"]
QK = {"prereq": "pre", "ido": "ido", "wedo": "wedo", "youdo": "youdo", "exit": "exit"}


def norm(s):
    s = html.unescape(re.sub(r"<[^>]+>", " ", s or "")).replace("□", " ")
    s = s.replace("−", "-").replace("–", "-").replace("×", "x").replace("÷", "/")
    return re.sub(r"[ .]+$", "", re.sub(r"\s+", " ", s)).strip().lower()


def lesson_data(page):
    L, extra = {}, {}
    for ln in page.split("\n"):
        if ln.startswith("<script>window.LESSON = "):
            s = ln[len("<script>window.LESSON = "):]
            s = s[: s.rindex("</script>")].rstrip().rstrip(";")
            L = json.loads(s)
        elif ln.startswith("<script>Object.assign(window.LESSON, "):
            s = ln[len("<script>Object.assign(window.LESSON, "):]
            extra = json.loads(s[: s.rindex(");")])
    L.update(extra)
    return L


def places(soup, GP):
    secs = soup.select("#stage > section")
    at = {}
    bar = lambda s: (s.select_one(":scope > .bar").get_text(" ", strip=True) if s.select_one(":scope > .bar") else "")
    keys = lambda p: sorted(int(k.split("-")[1]) for k in GP if k.startswith(p + "-"))
    def num(k, pre):
        m = re.match("^" + pre + r" (\d+)", (GP.get(k) or {}).get("label", ""))
        return int(m.group(1)) - 1 if m else -1
    sl = lambda sec, f=None: [s for s in secs if s.get("data-sec") == sec and (f is None or f(s))]
    wm = sl("Warm-up", lambda s: s.select(".wcell") and not s.select(".aval"))
    wc = wm[0].select(".wcell") if wm else []
    if wc and len(wc) == len(keys("warm")):
        for i, n in enumerate(keys("warm")): at["warm-%d" % n] = wc[i]
    chk = sl("Check", lambda s: s.select(".ccell") and not s.select(".aval"))
    cells = chk[0].select(".cgrid > .ccell") if chk else []
    if cells and len(cells) == len(keys("pre")):
        for i, n in enumerate(keys("pre")): at["pre-%d" % n] = cells[i]
    for part, sec in [("ido", "I Do"), ("wedo", "We Do")]:
        ss = sl(sec, lambda s: s.select(":scope > .badge.pb"))
        if len(ss) == len(keys(part)):
            for i, n in enumerate(keys(part)): at["%s-%d" % (part, n)] = ss[i]
    yl = sl("You Do", lambda s: s.select(".ylist") and not s.select(".ylist.ans"))
    lis = yl[0].select(".ylist > li") if yl else []
    single = sl("You Do", lambda s: s.select(":scope > .badge.pb") and not bar(s).startswith("Extra Practice"))
    yd = [k for k in GP if k.startswith("youdo-") and re.match(r"^You Do \d+", GP[k].get("label", ""))]
    for k in yd:
        i = num(k, "You Do")
        if len(lis) == len(yd) and 0 <= i < len(lis): at[k] = lis[i]
        elif len(single) == len(yd) and 0 <= i < len(single): at[k] = single[i]
    ex = [k for k in GP if k.startswith("exit-") and re.match(r"^Exit \d+", GP[k].get("label", ""))]
    es = sl("Exit"); eb = es[0].select(".egrid > .ecell") if es else []
    if len(eb) == len(ex):
        for k in ex:
            i = num(k, "Exit")
            if 0 <= i < len(eb): at[k] = eb[i]
    extra = sl("You Do", lambda s: bar(s).startswith("Extra Practice"))
    xp = [k for k in GP if re.match(r"^Extra Practice \d+", GP[k].get("label", ""))]
    if len(extra) == len(xp):
        for k in xp:
            i = num(k, "Extra Practice")
            if k.split("-")[0] in ("youdo", "exit") and 0 <= i < len(extra): at[k] = extra[i]
    return at


def text_of(el):
    el = BeautifulSoup(str(el), "lxml")
    for b in el.select(".sbox, .jbox, .kd"): b.replace_with(" □ ")
    for x in el.select(".bar, .badge, .wtag, template, .answer, .aval, style, script, svg, .st, .lead, .say"): x.decompose()
    return el.get_text(" ", strip=True)


def paper_prompts(slug):
    out = set()
    for f in glob.glob(str(ROOT / "lessons" / "papers" / slug / "*.json")):
        if f.endswith("parts.json") or f.endswith("exit.json"): continue
        try: P = json.loads(Path(f).read_text())
        except Exception: continue
        items = P.get("items") or [i for s in P.get("sections", []) for i in s.get("items", [])]
        for it in items:
            if (it.get("steps") or it.get("steps_detail")) and re.search(r"\d", it.get("prompt") or ""): out.add(norm(it["prompt"]))
    return out


def main():
    write = "--no-write" not in sys.argv
    matches = json.loads((ROOT / "lessons/player/regen_matches.json").read_text())["lessons"]
    tot, withs, src_n, missing = Counter(), Counter(), defaultdict(Counter), defaultdict(list)
    for f in sorted(glob.glob(str(ROOT / "lessons" / "*" / "index.html"))):
        page = Path(f).read_text()
        if "window.LESSON = " not in page: continue
        try: L = lesson_data(page)
        except Exception: continue
        GP = L.get("guideProblems") or {}
        g, slug = L.get("grade", "?"), Path(f).parent.name
        if not GP: continue
        soup = BeautifulSoup(page, "lxml")
        at = places(soup, GP)
        ms = {QK[m[0]] + "-" + str(m[1]) for m in matches.get(L.get("id", ""), [])}
        pp = paper_prompts(slug)
        for q, el in at.items():
            tot[g] += 1
            h = (GP.get(q) or {}).get("html", "")
            m = re.search(r"<h4>How to do it</h4>\s*<ol>(.*?)</ol>", h, re.S)
            srcs = []
            if q in ms: srcs.append("engine")
            if m and "<li>" in m.group(1): srcs.append("guide")
            if pp and norm(text_of(el)) in pp: srcs.append("paper")
            if srcs:
                withs[g] += 1
                for s in srcs: src_n[g][s] += 1
            else:
                missing[g].append((slug, q, (GP.get(q) or {}).get("label", q), text_of(el)[:90]))
    rows = [g for g in GRADES if tot[g]] + [g for g in tot if g not in GRADES]
    print("grade  problems  with steps  without  (engine / guide / paper)")
    for g in rows:
        print(f"{g:5} {tot[g]:9} {withs[g]:11} {tot[g] - withs[g]:8}   ({src_n[g]['engine']} / {src_n[g]['guide']} / {src_n[g]['paper']})")
    T, W = sum(tot.values()), sum(withs.values())
    print(f"all   {T:9} {W:11} {T - W:8}")
    if not write: return
    md = ["# Problems with no steps yet (probsteps part 1)", "",
          "Made by `python3 lessons/player/probsteps_report.py`. A lesson problem gets a Steps button (lessons/player/probsteps.js)",
          "when it has steps data: a Regenerate match (the engine's own steps, else a worked example of the same kind), the lesson",
          "guide's \"How to do it\" list for it, or a warm-up / homework paper item with steps that is the same problem (same words and numbers). The problems",
          "below have none of these, so they have no Steps button for now.", "",
          "| Grade | Problems on the slides | With steps | Without steps | Engine | Guide | Paper |", "|---|---|---|---|---|---|---|"]
    for g in rows:
        md.append(f"| {g} | {tot[g]} | {withs[g]} | {tot[g] - withs[g]} | {src_n[g]['engine']} | {src_n[g]['guide']} | {src_n[g]['paper']} |")
    md.append(f"| All | {T} | {W} | {T - W} | {sum(c['engine'] for c in src_n.values())} | {sum(c['guide'] for c in src_n.values())} | {sum(c['paper'] for c in src_n.values())} |")
    md += ["", "Engine / Guide / Paper count each source a problem has (a problem can have more than one). The player uses the best",
           "one: the engine's own steps for this problem, then the paper, then the guide, then the engine's worked example.", ""]
    for g in rows:
        if not missing[g]: continue
        md += [f"## {g} ({len(missing[g])})", "", "| Lesson | Problem | Words on the slide |", "|---|---|---|"]
        for slug, q, label, t in missing[g]:
            md.append(f"| {slug} | {label} | {t.replace('|', '/')} |")
        md.append("")
    OUT.write_text("\n".join(md) + "\n")
    print("wrote", OUT.relative_to(ROOT))


if __name__ == "__main__":
    main()
