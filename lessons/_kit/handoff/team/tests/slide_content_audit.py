"""Slide content audit (coordinator, 4 Dec, from Tim's screenshot of G2 Compare numbers to 1,000). REPORT ONLY.
Reads every lessons/<lesson>/index.html (the slides as render_html.py wrote them) and counts content problems:
  1 answer slides that show no answers (on arrival the player hides every answer until it is clicked or stepped;
    an answer missing in the file; the question's answer box still empty beside the answer)
  2 You Do list rows that give only the instruction (the numbers are in a picture or work line that the row leaves out)
  3 inline choices run together as text ("328 is less than is greater than 344", "489 498 849 839": nothing to circle)
  4 stray choice letters under a picture ("A B") with no box to circle
  5 broken prompts: an answer box then an instruction after a colon ("38 [ ] 83: write < or >")
  6 "Which ...?" questions with no way to answer (no circle / write / tick instruction, no answer box, no choices)
  7 HTML codes shown as text ("401 &lt; 426"): an escaped entity escaped twice
  python3 lessons/_kit/handoff/team/tests/slide_content_audit.py
Writes handoff/slide-size-audit/content.json, content_shots.json, and the "Content problems" section of REPORT.md."""
import os, re, json, collections
from bs4 import BeautifulSoup

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../.."))
OUT = os.path.join(ROOT, "handoff", "slide-size-audit")
GR = ["pk", "k", "g1", "g2", "g3", "g4", "g5"]
PARTS = ["Warm-up", "Check", "Learn", "I Do", "We Do", "You Do", "Exit", "Extra Practice"]
CATS = {
    "1": "Answer slides that show no answers",
    "2": "You Do rows with only the instruction",
    "3": "Inline choices run together as text",
    "4": "Stray choice letters (\"A B\") with no box",
    "5": "Broken prompts (box, then \": write ...\")",
    "6": "\"Which ...?\" with no way to answer",
    "7": "HTML codes shown as text (&lt;)",
}
CHOOSE = re.compile(r"\b(circle|choose|tick|underline|colou?r|which\b.*\b(greatest|smallest|largest|biggest|most|least|longest|shortest|heaviest|lightest|odd one))", re.I)
HOW = re.compile(r"\b(circle|write|tick|point|colou?r|underline|draw|show|say|explain|label|match|shade|fill|use|tell|put|choose|order|find)\b", re.I)

def txt(el): return re.sub(r"\s+", " ", el.get_text(" ")).strip() if el else ""
def has_box(el): return bool(el and el.select(".sbox, .spick, .sch"))   # an answer box, or choice boxes to circle (cpv-lesson-fixes, 4 Dec)

def audit(L):
    html = open(os.path.join(ROOT, "lessons", L, "index.html"), encoding="utf-8").read()
    soup = BeautifulSoup(html, "lxml")
    secs = soup.select("#stage > section")
    hits = []
    for n, s in enumerate(secs, 1):
        bar = s.select_one(".bar span"); bt = txt(bar)
        part = "Extra Practice" if bt.lower().startswith("extra practice") else s.get("data-sec")
        def hit(c, what): hits.append({"lesson": L, "slide": n, "part": part, "cat": c, "what": what[:120]})
        if part == "Title": continue
        ans_slide = "answers" in bt.lower()
        # 1 answer slides
        if ans_slide:
            vals = s.select(".aval, .ylist.ans .a")
            cells = s.select(".acell, .ccell, .ylist.ans li")
            empty = [c for c in cells if not txt(c.select_one(".aval, .a"))]
            boxq = [c for c in cells if has_box(c.select_one(".atxt, .ctxt, .q"))]
            why = []
            if vals: why.append(f"all {len(vals)} answers hidden until clicked")
            if empty: why.append(f"{len(empty)} with no answer in the file")
            if boxq: why.append(f"{len(boxq)} questions keep an empty answer box beside the answer")
            hit("1", f"{bt}: " + "; ".join(why))
        # 2 You Do rows: instruction only (the pop-up copy has the picture / work line the row leaves out)
        if s.select(".ylist"):
            pops = s.select("template.ypop")
            pop_html = [BeautifulSoup(t.decode_contents(), "lxml") for t in pops]
            rows = s.select(".ylist > li")
            bad = []
            for i, li in enumerate(rows):
                q = li.select_one(".q") or li
                body = pop_html[i] if i < len(pop_html) else None
                extra = body and body.select(".pvis, .frame, .bignum")
                if not body and ans_slide:     # the answers slide has no pop-ups: use the You Do slide's
                    yd = secs[n - 2] if n >= 2 else None
                    t = yd.select("template.ypop") if yd else []
                    extra = i < len(t) and BeautifulSoup(t[i].decode_contents(), "lxml").select(".pvis, .frame, .bignum")
                if extra and li.select(".yw, .ymini"): extra = None      # the row shows the problem itself (its work line or a small picture)
                if extra: bad.append(txt(q).replace("★", "").strip())
            if bad: hit("2", f"{len(bad)} of {len(rows)} rows, e.g. \"{bad[0]}\"")
        # problem-like units: (prompt text, work text, has picture, has box, element)
        units = []
        if s.select_one(".prompt"):
            units.append((txt(s.select_one(".prompt")), s.select_one(".frame"), bool(s.select(".pvis img, .pvis svg")), has_box(s), s))
        for c in s.select(".ecell"):
            units.append((txt(c.select_one(".etxt")), c.select_one(".frame"), bool(c.select(".evis img, .evis svg")), has_box(c), c))
        for c in s.select(".ccell"):
            units.append((txt(c.select_one(".ctxt")), None, bool(c.select(".cvis img, .cvis svg")), has_box(c.select_one(".ctxt")), c))
        for c in s.select(".wcell"):
            units.append((txt(c.select_one(".wtxt")), None, bool(c.select(".wvis img, .wvis svg")), has_box(c), c))
        for prompt, frame, pic, box, el in units:
            ft = txt(frame)
            # 3 choices as run-on text: a "circle / choose" prompt whose choices are a plain text line (no picture)
            if frame is not None and ft and not pic and CHOOSE.search(prompt) and not has_box(frame) and not re.fullmatch(r"([A-D]\s*)+", ft):
                hit("3", f"{prompt} | {ft}")
            # 4 stray letters
            if frame is not None and re.fullmatch(r"([A-D])(\s+[A-D])+", ft) and not has_box(frame):
                hit("4", f"{prompt} | {ft}" + (" (under a picture)" if pic else ""))
            # 5 broken prompt: box, then ": instruction"
            for t in (el.select(".ctxt, .wtxt, .etxt, .prompt, .frame") or [el]):
                if has_box(t) and re.search(r":\s*(write|circle|fill|use|choose|tick|put)\b", txt(t), re.I):
                    hit("5", txt(t)); break
            # 6 Which ...? with no way to answer
            if re.match(r"which\b", prompt, re.I) and not HOW.search(prompt) and not box and not (frame is not None and ft):
                hit("6", prompt + (" (picture only)" if pic else ""))
        # 7 entities escaped twice (visible text, the hidden answer, or a row's answer)
        raw = str(s)
        m = re.findall(r"&amp;(lt|gt|amp|le|ge|ne|times|divide|minus);", raw)
        if m: hit("7", f"{len(m)} x &{m[0]}; e.g. \"{txt(s.select_one('.answer, .a, .aval')) or ''}\"")
    return hits, len([s for s in secs if s.get('data-sec') != 'Title'])

lessons = sorted(d for d in os.listdir(os.path.join(ROOT, "lessons")) if re.match(r"(pk|k|g\d)-", d) and os.path.exists(os.path.join(ROOT, "lessons", d, "index.html")))
H, nslides = [], 0
for L in lessons:
    h, k = audit(L); H += h; nslides += k
json.dump(H, open(os.path.join(OUT, "content.json"), "w"), indent=0)

def grade(h): return h["lesson"].split("-")[0]
def table(key, order):
    c = collections.defaultdict(collections.Counter)
    for h in H: c[key(h)][h["cat"]] += 1
    rows = [[k] + [c[k][x] for x in CATS] for k in order if c[k]]
    return "| | " + " | ".join(f"{x}" for x in CATS) + " |\n|" + "---|" * (len(CATS) + 1) + "\n" + "".join("| " + " | ".join(map(str, r)) + " |\n" for r in rows)

# 2 examples per category: G2 Compare numbers to 1,000 first when it has one, then another lesson (another grade)
G2 = "g2-compare-numbers-to-1000"
ex, shots = {}, []
for c in CATS:
    hs = [h for h in H if h["cat"] == c]
    pick = [h for h in hs if h["lesson"] == G2][:1]
    others = [h for h in hs if h["lesson"] != G2 and grade(h) != "g2"] or [h for h in hs if h["lesson"] != G2]
    if others: pick.append(others[len(others) // 2])
    if len(pick) < 2: pick += [h for h in hs if h not in pick][:2 - len(pick)]
    ex[c] = pick
    for h in pick:
        h["file"] = f"content/{c}-{h['lesson']}-s{h['slide']}.png"
        shots.append({"lesson": h["lesson"], "slide": h["slide"], "file": h["file"], "raw": True})
json.dump(shots, open(os.path.join(OUT, "content_shots.json"), "w"), indent=0)

lessons_hit = {c: len({h["lesson"] for h in H if h["cat"] == c}) for c in CATS}
S = ["<!-- content-start -->", "## Content problems (report only)\n",
     f"Found by `lessons/_kit/handoff/team/tests/slide_content_audit.py` (reads the slide HTML of all {len(lessons)} lessons, {nslides} slides). "
     "Counts are slides (a slide is counted once per problem kind). Every hit: `handoff/slide-size-audit/content.json`. "
     "Screenshots show the slide as it opens in the player (answers not revealed).\n",
     "| # | Problem | Slides | Lessons |\n|---|---|---|---|\n" + "".join(f"| {c} | {CATS[c]} | {sum(1 for h in H if h['cat'] == c)} | {lessons_hit[c]} |\n" for c in CATS),
     "### By grade\n", table(grade, GR), "### By part\n", table(lambda h: h["part"], PARTS)]
NOTES = {
    "1": "Every answer slide (Warm-up answers, Check answers, You Do answers) opens with all answers hidden: the player hides `.aval` and the You Do `.a` (`player.js` STEP_SEL / stephide) until each is clicked or stepped with the arrows. That is by design (reveal one at a time), but it looks like answers are missing. On top of that the question keeps its empty answer box and the answer shows beside it (\"45 + 30 = ☐ ... = 75\"): render_html.py writes the question unchanged (`atxt`, `ctxt`, `q`) and adds the answer in `aval`. Proposed: write the answer into the box on answer slides (and keep step-reveal as an option).",
    "2": "render_html.py `build()` writes each You Do row from the prompt only (`plain(p['prompt'])`); the numbers are in the problem's picture or work line, which only the pop-up (`template.ypop`, `pbody()`) shows. The You Do answers rows repeat the same instruction. Proposed: add the work line (or a small copy of the picture) to the row, e.g. \"Write <, > or =.  295 ☐ 372\".",
    "3": "The def gives the choices as one text line in the work (`frame`), so the slide shows plain words or numbers with nothing to circle. Proposed: render choice lines as separate tappable chips (spaced, boxed), from a choices list in the def.",
    "4": "The def's work line is just the choice letters (\"A B\") under a picture with A and B in it. Proposed: drop the line (the letters are in the picture) or show them as large circle-able chips.",
    "5": "The check/warm-up `slide` text puts the instruction after the problem (\"38 ☐ 83: write < or >\"), and the answer box lands before the colon. Proposed: split into a prompt (\"Write < or >.\") and the problem (\"38 ☐ 83\"), like the I Do / We Do slides.",
    "6": "The question asks \"Which ...?\" but the slide gives no instruction (circle, write) and no answer box; on Check A the picture shows the two numbers with nothing to circle. Proposed: add \"Circle the greater number.\" (or a box) in the def's slide text.",
    "7": "Answers with < or > are escaped twice (`esc()` on text that the def already escaped), so the slide shows \"401 &lt; 426\". Mostly in the hidden Answer and the You Do answers. Proposed: unescape before `esc()` in render_html.py (or stop pre-escaping in the defs).",
}
for c in CATS:
    S.append(f"### {c}. {CATS[c]} ({sum(1 for h in H if h['cat'] == c)} slides)\n")
    S.append(NOTES[c] + "\n")
    for h in ex[c]:
        shot = f"[png](examples/{h['file']})" if os.path.exists(os.path.join(OUT, "examples", h["file"])) else "screenshot not taken yet"
        S.append(f"- {h['lesson']} slide {h['slide']} ({h['part']}): {h['what'].replace('|', '/')} ({shot})")
    S.append("")
S.append("<!-- content-end -->\n")
sec = "\n".join(S)
rp = os.path.join(OUT, "REPORT.md"); R = open(rp, encoding="utf-8").read()
if "<!-- content-start -->" in R: R = re.sub(r"<!-- content-start -->.*?<!-- content-end -->\n", lambda m: sec, R, flags=re.S)
else: R = R.replace("## Questions for Tim", sec + "\n## Questions for Tim")
open(rp, "w", encoding="utf-8").write(R)
print(len(H), "hits;", {c: sum(1 for h in H if h["cat"] == c) for c in CATS})
