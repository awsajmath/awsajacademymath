"""Slide fill audit, part 2: turn slide_fill_audit.js output (JSON lines) into handoff/slide-size-audit/REPORT.md,
a compact CSV of every slide, and the list of slides to screenshot (worst 30 + the G2 worked example).
  python3 lessons/_kit/handoff/team/tests/slide_fill_report.py <audit.jsonl>
REPORT ONLY: nothing in the lessons or renderers changes."""
import json, sys, os, csv, collections

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../.."))
OUT = os.path.join(ROOT, "handoff", "slide-size-audit")
G2 = "g2-compare-numbers-to-1000"
rows = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
rows = [r for r in rows if r["kind"] != "title"]
GR = ["pk", "k", "g1", "g2", "g3", "g4", "g5"]
PARTS = ["Warm-up", "Check", "Learn", "I Do", "We Do", "You Do", "Exit", "Extra Practice"]
FL = ["small", "small-in-box", "off-center", "tiny-text", "tiny-box"]
def grade(r): return r["lesson"].split("-")[0]
def any_size(r): return any(f in r["flags"] for f in ("small", "small-in-box", "off-center"))
def flagged(r): return any(f in r["flags"] for f in FL)

# which render_html.py code makes each kind, and the proposed fix
KINDS = {
    "warmup-grid": ("build(): warm-up cells + W4_CSS (render_html.py lines 187-194, 318-327); text sizes in player.css .wcell",
                    "Size the warm-up text from the cell: .wtxt to about 64-72 px (as .wcalc already is) and the picture max-height to the cell's free height; shrink only when the text is long (the player's fitBox already scales down overflow)."),
    "warmup-answers": ("build(): warm-up answer cells .acell (render_html.py 329-333, W4_CSS .w4ans)",
                       "Same as the warm-up grid: .atxt and .aval at 56-64 px, picture max-height 170 px; the answer boxes grow with the text (1.5em x 1em)."),
    "check-grid": ("build(): check_cells() (render_html.py 335-345); player.css .ccell .ctxt (34 px, or .huge 60 px with a 200 px top margin)",
                   "Center the problem vertically in each 700 px cell (flex column, justify-content:center) instead of the fixed 200 px top margin; .ctxt 44-50 px; pictures max-height about 380 px."),
    "check-answers": ("build(): check_cells(show=True) (render_html.py 345)", "As the check grid."),
    "learn": ("build(): Learn slide (render_html.py 346-356): .learn chips + picture, .rule, .say",
              "Mostly fills the slide; raise the Arabic gloss (.chip .arw i, 24 px) to 30 px; picture keeps its fit."),
    "problem-picture+lines": ("build(): prob() -> pbody() with a picture and work lines (render_html.py 357-368): .prompt 50 px, .pvis max 1250 x 470, .frame 40 px",
                              "Center the prompt + picture + lines as one block in the usable area (flex column, justify-content:center); let the picture grow to the free height; .frame at 56 px."),
    "problem-picture": ("build(): prob() -> pbody() picture only (.pvis max-height 470 px)",
                        "Center the block vertically; picture max-height = usable height minus the prompt (about 600 px)."),
    "problem-lines": ("build(): prob() -> pbody() with no picture: .frame.huge (66 px, fixed 150 px top margin)",
                      "The work text ('153 ☐ 160', '489 498 849 839') scales up to fill: font-size from the line length (about 100-140 px for a short line), centered in the space under the prompt; the answer boxes grow with it (1.5em x 1em)."),
    "problem-bignum": ("build(): prob() -> pbody() .bignum (100 px, 170 px top margin)", "Center vertically; 120-160 px for a short number line."),
    "problem-prompt-only": ("build(): prob() with no work and no picture: only the 50 px prompt",
                            "Many are 'Draw ...' or 'Explain ...' tasks, where the empty slide is in effect room to work but nothing marks it. Proposal: prompt at 64-72 px, and a marked room-to-work box under it (dashed, labeled) so the space reads as on purpose; a non-drawing prompt-only problem gets its prompt large and centered."),
    "youdo-list": ("build(): You Do list .ylist (render_html.py 369-380): rows 86 px tall, 32 px text, at the top",
                   "Rows share the usable height (flex column, each row 1/n of it); text 40-48 px; the list is centered; the pop-up (template.ypop) already shows each problem big."),
    "youdo-answers-list": ("build(): You Do answers .ylist.ans (render_html.py 381-382): 26 px question, 32 px answer",
                           "As the You Do list: rows share the height, question 36-40 px, answer 44 px; or 2 columns when there are more than 6 problems."),
    "exit-grid": ("build(): exit cells .egrid/.ecell (render_html.py 383-394): 560 px cells, .etxt 38 px, .frame 48 px with a 120 px top margin",
                  "Center the problem in each cell (flex column, justify-content:center); .etxt 44 px and .frame 64-80 px; with one exit problem, one cell across the full width."),
    "custom": ("Not from render_html.py build(): a hand-made slide in the lesson's def / lessons.py",
               "Look at each one; apply the same rule (scale the content block to the usable area)."),
}

def pct(x): return f"{round(100 * x)}%"
def tbl(head, data):
    s = "| " + " | ".join(head) + " |\n|" + "|".join("---" for _ in head) + "|\n"
    return s + "".join("| " + " | ".join(str(c) for c in d) + " |\n" for d in data)

def counts(key, order):
    c = collections.OrderedDict((k, collections.Counter()) for k in order)
    for r in rows:
        k = key(r)
        if k not in c: c[k] = collections.Counter()
        c[k]["slides"] += 1
        for f in FL + ["room-to-work"]:
            if f in r["flags"]: c[k][f] += 1
        if any_size(r): c[k]["any-size"] += 1
        if flagged(r): c[k]["any"] += 1
    return [[k, v["slides"], v["any-size"], v["small"], v["small-in-box"], v["off-center"], v["tiny-text"], v["tiny-box"], v["room-to-work"]]
            for k, v in c.items() if v["slides"]]
HEAD = ["", "slides", "too small or off-center", "small (slide)", "small in its box", "off-center", "tiny text", "tiny answer box", "room to work"]

# worst 30: the smallest content (score = smaller side of the content box, or of the median problem box), at most 2 per lesson
cand = sorted([r for r in rows if "small" in r["flags"] or "small-in-box" in r["flags"]], key=lambda r: (r["score"], r["lesson"], r["slide"]))
worst, per = [], collections.Counter()
for r in cand:
    if per[r["lesson"]] >= 2 or r["lesson"] == G2: continue
    per[r["lesson"]] += 1; worst.append(r)
    if len(worst) == 30: break
shots = []
for i, r in enumerate(worst):
    r["file"] = f"{i + 1:02d}-{r['lesson']}-s{r['slide']}.png"; shots.append(r)
g2 = [r for r in rows if r["lesson"] == G2]
for r in g2:
    r["file"] = f"g2/{G2}-s{r['slide']}.png"; shots.append(dict(r))
os.makedirs(os.path.join(OUT, "examples", "g2"), exist_ok=True)
json.dump([{"lesson": r["lesson"], "slide": r["slide"], "file": r["file"], "usable": r["usable"], "bb": r["bb"]} for r in shots],
          open(os.path.join(OUT, "shots.json"), "w"), indent=0)

# CSV of every slide
with open(os.path.join(OUT, "slides.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["lesson", "slide", "part", "kind", "flags", "score", "fill_w", "fill_h", "center_dx", "center_dy", "box_fill", "min_text_px", "main_text_px", "tiny_boxes", "room_area", "prompt"])
    for r in rows:
        fl = r["fill"] or {}
        w.writerow([r["lesson"], r["slide"], r["part"], r["kind"], " ".join(r["flags"]), r["score"], fl.get("w"), fl.get("h"), fl.get("dx"), fl.get("dy"),
                    r["boxFill"], r["minFont"], r["mainFont"], r["tinyBoxes"], r["roomArea"], r["prompt"]])

def desc(r):
    fl = r["fill"]; bits = [f"content {pct(fl['w'])} wide x {pct(fl['h'])} tall"]
    if r["boxFill"] is not None: bits.append(f"in its box {pct(r['boxFill'])}")
    if abs(fl["dx"]) > .12 or abs(fl["dy"]) > .15: bits.append(f"center off by {pct(abs(fl['dx']))} / {pct(abs(fl['dy']))}" + (" (sits high)" if fl["dy"] < -.15 else " (sits low)" if fl["dy"] > .15 else ""))
    if r["minFont"] is not None and r["minFont"] < 28: bits.append(f"text {r['minFont']:.0f} px")
    if r["tinyBoxes"]: bits.append(f"{r['tinyBoxes']} small answer box(es) {r['tinyBoxPx']}")
    return "; ".join(bits)

N = len(rows); lessons = len({r["lesson"] for r in rows})
kc = collections.Counter(r["kind"] for r in rows)
L = []
L.append("# Slide size audit (report only)\n")
L.append("Tim, 4 Dec: *\"Many of the problems are small and don't take up the full space. Make them large and centered using the full space as a rule, unless we need to work things out, then give room for that.\"* Rule: DESIGN_RULES.md, \"Slides: problems fill the space\". **Nothing was changed**: this is the list for Tim to look at first.\n")
L.append("## How it was measured\n")
L.append(f"- Checker: `lessons/_kit/handoff/team/tests/slide_fill_audit.js` (Playwright). Every slide of every lesson ({lessons} lessons, {N} slides, title slides left out), in the player at 1366 x 768.")
L.append("- Usable area: under the bar, inside the slide margins (1500 x about 770 of the 1600 x 900 slide).")
L.append("- Problem content: text lines, pictures, answer boxes, table cells (not the bar, badges, box labels, hidden answers, the \"Then tick\" line).")
L.append("- **small**: the content's box covers under 45% of the usable width or height. **small in its box**: on grid slides (warm-up, check, exit), the median problem fills under 45% of its own box (the grid fills the slide, the problems inside do not). **off-center**: the content's center is more than 12% of the width or 15% of the height from the area's center (nearly always: sits high, empty space below).")
L.append("- **tiny text**: under 28 px on the slide shown 1366 wide (32.8 px of the 1600 slide). **tiny answer box**: under 40 px tall or 50 px wide on the 1366 slide.")
L.append("- **room to work**: a large empty bordered or shaded box (8% or more of the usable area). Those slides are not counted as small.")
L.append("- All numbers per slide: `handoff/slide-size-audit/slides.csv`. Screenshots: blue dashed = usable area, pink = the content's box (drawn by the checker, not on the real slide).\n")
tot = counts(lambda r: "All grades", ["All grades"])[0]
L.append("## Summary\n")
L.append(f"- {tot[2]} of {N} slides ({pct(tot[2] / N)}) are too small or off-center: {tot[3]} small, {tot[4]} small inside their box, {tot[5]} off-center.")
L.append(f"- {tot[6]} slides have text under 28 px; {tot[7]} have answer boxes under 40 px tall.")
L.append(f"- {tot[8]} slides have a room-to-work area.")
L.append("- The size is set by a handful of renderer functions, so a fix per kind (below) fixes every lesson at once after a re-render.\n")
L.append("## By grade\n"); L.append(tbl(["Grade"] + HEAD[1:], counts(grade, GR)))
L.append("## By part\n"); L.append(tbl(["Part"] + HEAD[1:], counts(lambda r: r["part"], PARTS)))
L.append("## By problem type (slide kind)\n")
kk = sorted(KINDS, key=lambda k: -kc.get(k, 0))
L.append(tbl(["Kind"] + HEAD[1:], [x for x in counts(lambda r: r["kind"], kk)]))
# problem features
L.append("By what is on the slide (a slide can have more than one):\n")
L.append(tbl(["Has"] + HEAD[1:], counts(lambda r: " + ".join(f for f in r["feats"] if f != "room-to-work") or "text only", [])))
L.append("## Which code makes each kind, and the proposed fix\n")
L.append("All in `lessons/_kit/render_html.py` `build()` (slides) and `lessons/player/player.css`. Proposed only, not done. Most kinds share one cause: the content is placed with fixed font sizes and fixed top margins, so it sits at the top at its set size whatever the free space; the player only ever scales **down** (fitSlide/fitBox), never up.\n")
L.append("**One fix for most kinds (proposal):** in the player, after fitSlide, scale the slide's content block **up** to the usable area (keep the margins, cap at about 2x, and center it), the mirror of today's shrink-to-fit; slides with a room-to-work area keep that area and grow the rest. Then the per-kind CSS below is only polish.\n")
for k in kk:
    if not kc.get(k): continue
    n = sum(1 for r in rows if r["kind"] == k and any_size(r)); t = sum(1 for r in rows if r["kind"] == k and "tiny-text" in r["flags"])
    L.append(f"### {k} ({kc[k]} slides; {n} too small or off-center; {t} tiny text)\n- Made by: {KINDS[k][0]}\n- Proposed fix: {KINDS[k][1]}\n")
L.append(f"## Worked example: G2 Compare numbers to 1,000 (`lessons/{G2}`)\n")
L.append("Tim named this lesson. Every slide (title left out):\n")
L.append(tbl(["Slide", "Part", "Kind", "Prompt", "Measured", "Flags", "Screenshot"],
             [[r["slide"], r["part"], r["kind"], r["prompt"][:50].replace("|", "/"), desc(r), ", ".join(r["flags"]) or "ok", f"[s{r['slide']}](examples/g2/{G2}-s{r['slide']}.png)"] for r in g2]))
L.append("What it shows: the problem slides put a 50 px prompt and a 66 px work line at the top (\"153 ☐ 160\" is 26% of the width, 44% of the height, its center 25% above the middle); the exit ticket fills a third of the height; the You Do list and answers are 26 px and 22 px text; the warm-up's \"3 × 5 = ☐\" is 36 px text in a 340 px box with a 54 x 36 answer box. With the proposed scale-up, \"153 ☐ 160\" would show at about 2x (the cap), centered.\n")
L.append("## Worst 30 (other lessons, at most 2 per lesson)\n")
L.append("Ranked by the smaller side of the content box (or of the median problem box on grid slides).\n")
L.append(tbl(["#", "Lesson", "Slide", "Part", "Kind", "Prompt", "Measured", "Screenshot"],
             [[i + 1, r["lesson"], r["slide"], r["part"], r["kind"], r["prompt"][:50].replace("|", "/"), desc(r), f"[png](examples/{r['file']})"] for i, r in enumerate(worst)]))
rooms = [r for r in rows if "room-to-work" in r["flags"]]
L.append(f"## Slides with a room-to-work area ({len(rooms)})\n")
L.append(("These keep their work space (not counted as small):\n\n" + "\n".join(f"- {r['lesson']} slide {r['slide']} ({r['part']}, {pct(r['roomArea'])} of the area)" for r in rooms[:60])
          + (f"\n- ... and {len(rooms) - 60} more (slides.csv)" if len(rooms) > 60 else "")) if rooms else
         "None found: no slide has a blank work area today. Students work on the sheet. If Tim wants room on the slide for some problems (for example the column method), that is a new look: 3 mockups first.")
L.append("\n## Questions for Tim\n")
L.append("1. Fix approach: one player-side scale-up (content grows to fill the usable area, capped at about 2x, centered) for every lesson at once, or per-kind CSS in render_html.py? **Recommendation: the player scale-up**, plus the You Do list and exit-ticket layout changes; it needs 3 mockups first (new look).")
L.append("2. You Do list (26-32 px text): grow rows to share the height, or 2 columns when there are many problems? **Recommendation: share the height**, 2 columns over 6 problems.")
L.append("3. Exit ticket with 2 cells: center each problem in its cell and make it larger? **Recommendation: yes.**")
L.append("4. Prompt-only slides (for example \"Draw tens and ones to show 42.\"): the space under the prompt is where the teacher works it out. Mark it as a room-to-work box, or leave it? **Recommendation: a marked box** (needs 3 mockups).")
open(os.path.join(OUT, "REPORT.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
print(f"{N} slides, {lessons} lessons; worst {len(worst)}; shots {len(shots)}")
