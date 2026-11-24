"""Render each lesson as ONE self-contained HTML slide deck for the Awsaj site.
Same slides as the pptx, plus built-in writing, highlighting and math tools."""
import os, re, sys, json, base64, html as H
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lessons import LESSONS, FRESH

B = os.path.dirname(os.path.abspath(__file__))
REDRAW = os.environ.get("REDRAW") == "1"
SEC = {"Warm-up": "#D9731A", "Check": "#6A4C93", "Learn": "#1E8C80", "I Do": "#1F5FA8",
       "We Do": "#2E7D32", "You Do": "#C0392B", "Exit": "#444444", "Title": "#1F4E8C"}
ANS = "#1E7B34"

def b64(path, mime):
    return f"data:{mime};base64," + base64.b64encode(open(path, "rb").read()).decode()

def font_faces():
    out = ""
    for fam, f, w in (("Andika", "andika-latin-400-normal.woff", 400), ("Andika", "andika-latin-700-normal.woff", 700),
                      ("Lexend", "lexend-latin-400-normal.woff", 400), ("Lexend", "lexend-latin-700-normal.woff", 700)):
        out += f"@font-face{{font-family:{fam};src:url({b64(f'{B}/fonts/{f}', 'font/woff')});font-weight:{w}}}\n"
    return out


def outer_svg(s):
    """the first complete top-level <svg>...</svg> in s (handles svgs nested inside it), or None."""
    i = s.find("<svg")
    if i < 0: return None
    depth, j = 0, i
    for m in re.finditer(r"<svg\b|</svg>", s[i:]):
        depth += 1 if m.group() != "</svg>" else -1
        if depth == 0: return s[i:i + m.end()]
    return None

def strip_svgs(s):
    while True:
        o = outer_svg(s)
        if not o: return s
        s = s.replace(o, "", 1)

def plain(s):
    s = strip_svgs(s)
    s = re.sub(r'<span class="box[^"]*"[^>]*></span>', " ___ ", s)
    s = re.sub(r"</p>", "\n", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = H.unescape(s)
    s = "\n".join(re.sub(r"[ \t]+", " ", ln).strip() for ln in s.split("\n"))
    return re.sub(r"\n+", "\n", s).strip()

def visual(p, cls="vis"):
    if p.get("img"):
        key = p["img"][:-4]
        if REDRAW and key in FRESH:
            return f'<div class="{cls}">{FRESH[key]}</div>'
        return f'<div class="{cls}"><img src="{b64(f"{B}/img/{p["img"]}", "image/png")}"></div>'
    if p.get("svg"):
        return f'<div class="{cls}">{p["svg"]}</div>'
    o = outer_svg(p.get("q", ""))
    return f'<div class="{cls}">{o}</div>' if o else ""

def esc(t): return H.escape(t)
def lines_html(t): return "<br>".join(esc(x) for x in t.split("\n"))

def bar(label, title, sec):
    return f'<div class="bar" style="background:{SEC[sec]}"><span>{esc(label)}</span><small>{esc(title)}</small></div>'

def slide(sec, inner, notes="", answer=""):
    a = f'<div class="answer" hidden>Answer: {esc(answer)}</div>' if answer else ""
    return dict(html=f'<section data-sec="{sec}">{inner}{a}</section>', notes=notes, has_answer=bool(answer))

def build(L, youdo=None, extra=None, exits=None):
    """youdo: indexes of the You Do problems on the main sheet (default all); extra: indexes of the ones on the
    Extra Practice sheet (an index of a You Do problem, or a pair (kind, index), kind 'wedo', 'youdo' or 'exit').
    Those get an "Extra Practice" section at the end, after the exit ticket, one slide each, in the order and with the
    numbers of extra.pdf. exits: indexes of the exit problems on the sheet; the exit slide shows only those."""
    T = L["title"]; S = []
    yk = list(range(len(L["youdo"]))) if youdo is None else list(youdo)
    ys = [L["youdo"][i] for i in yk]
    # title
    S.append(slide("Title", f'<div class="titlebox{" xlong" if len(T) > 60 else " long" if len(T) > 32 else ""}" style="background:{SEC["Title"]}">{esc(T)}</div>'
                   f'<div class="ican">{esc(L["ican"])}</div><div class="meta">{esc(L["grade"])} · {esc(L["wrm"])} · {esc(L["ccss"])}</div>',
                   f'SAY: "Today we will learn: {L["ican"]}" Students repeat it (choral, then partner).'))
    # warm-up (both columns)
    rows = ""
    for i, r in enumerate(L["warm"]):
        rows += "".join(f'<div class="wcell"><b class="badge">{i+1}</b><div class="wtxt">{esc(r[sd]["slide"])}</div>'
                        f'{visual(r[sd], "wvis") if "Count the dots" not in r[sd]["slide"] else ""}</div>' for sd in ("low", "high"))
    S.append(slide("Warm-up", bar("Warm-up", T, "Warm-up") +
                   f'<div class="wgrid"><div class="whead">★ Try this</div><div class="whead">★★ Challenge</div>{rows}</div>',
                   "Students do ONE side on page 1. 4 minutes."))
    for side, lab in (("low", "★ Try this"), ("high", "★★ Challenge")):
        cells = "".join(f'<div class="acell"><b class="badge">{i+1}</b><div class="atxt">{esc(r[side]["slide"])}</div>'
                        f'{visual(r[side], "avis") if "Count the dots" not in r[side]["slide"] else ""}'
                        f'<div class="aval">= {esc(r[side]["a"])}</div></div>' for i, r in enumerate(L["warm"]))
        S.append(slide("Warm-up", bar(f"Warm-up answers: {lab}", T, "Warm-up") + f'<div class="agrid">{cells}</div>',
                       f"Students check {lab}. Work any missed problem out in its box."))
    # check + answers
    def check_cells(show):
        out = ""
        for i, p in enumerate(L["prereq"]):
            v = visual(p, "cvis")
            out += (f'<div class="ccell"><b class="badge">{chr(65+i)}</b>'
                    f'<div class="ctxt {"" if v else "huge"}">{esc(p["slide"])}</div>{v}'
                    f'{f"<div class=aval>{esc(p[chr(97)])}</div>" if show else ""}</div>')
        return out
    S.append(slide("Check", bar("Check: what do I already know?", T, "Check") + f'<div class="cgrid">{check_cells(False)}</div>',
                   f"Students answer the {len(L['prereq'])} checks on page 1. Note anyone who misses one."))
    S.append(slide("Check", bar("Check answers", T, "Check") + f'<div class="cgrid">{check_cells(True)}</div>', "Students tick their answers."))
    # learn
    I = L["intro"]
    chips = "".join(f'<div class="chip"><b>{esc(w)}</b> = {esc(m)}</div>' for w, m in I["vocab"])
    S.append(slide("Learn", bar("Let's learn", T, "Learn") +
                   f'<div class="learn"><div class="chips">{chips}</div>{visual({k: I[k] for k in ("img", "svg") if I.get(k)}, "lvis")}</div>'
                   f'<div class="rule">Rule: {esc(I["rule"])}</div><div class="say">Say it: “{esc(I["stem"])}”</div>',
                   "Say each word; students repeat. Point to the picture as you say the rule."))
    # problems
    def pbody(p):
        v = visual(p, "pvis") if (p.get("img") or p.get("svg")) else ""
        work = plain(p.get("work", ""))
        if p.get("big"):
            return f'<div class="bignum">{esc(p["big"])}</div>'
        if v:
            return v + (f'<div class="frame">{lines_html(work)}</div>' if work else "")
        return f'<div class="frame huge">{lines_html(work)}</div>' if work else ""
    def prob(sec, n, p, stars=0):
        st = "★" * stars + " " if stars else ""
        body = pbody(p)
        return slide(sec, bar(sec, T, sec) + f'<b class="badge pb">{n}</b><div class="prompt">{esc(st)}{plain(p["prompt"])}</div>{body}',
                     p.get("notes", ""), p["a"])
    for i, p in enumerate(L["ido"]): S.append(prob("I Do", i + 1, p))
    for i, p in enumerate(L["wedo"]): S.append(prob("We Do", i + 1, p))
    items = "".join(f'<li><b class="badge">{i+1}</b><span class="st">{"★"*p["stars"]}</span>{plain(p["prompt"])}</li>' for i, p in enumerate(ys))
    # one big copy of each You Do problem, for the player's pop-up (click a problem on the presentation)
    pops = "".join(f'<template class="ypop"><b class="badge pb">{i+1}</b><div class="prompt"><span class="st">{"★"*p["stars"]}</span> {plain(p["prompt"])}</div>{pbody(p)}</template>'
                   for i, p in enumerate(ys))
    S.append(slide("You Do", bar("You Do", T, "You Do") + f'<div class="lead">Turn to page 3. Start at ★. Go as far as you can.</div><ol class="ylist">{items}</ol>' + pops,
                   "Check every student's first ★ problem within 2 minutes."))
    items = "".join(f'<li><b class="badge">{i+1}</b><span class="st">{"★"*p["stars"]}</span><span class="q">{plain(p["prompt"])}</span><span class="a">{esc(p["a"])}</span></li>' for i, p in enumerate(ys))
    S.append(slide("You Do", bar("You Do answers", T, "You Do") + f'<ol class="ylist ans">{items}</ol>', "Students mark their own work with a colored pen."))
    ex = ""; xs = [L["exit"][i] for i in (range(len(L["exit"])) if exits is None else exits)]
    for i, p in enumerate(xs):
        v = visual(p, "evis") if p.get("img") else ""
        ex += f'<div class="ecell"><b class="badge">{i+1}</b><div class="etxt">{plain(p["prompt"])}</div>{v or ("<div class=frame>" + lines_html(plain(p["work"])) + "</div>" if p.get("work") else "")}</div>'
    S.append(slide("Exit", bar("Exit ticket", T, "Exit") + f'<div class="egrid">{ex}</div><div class="tick">Then tick: ☐ I can do this. &nbsp; ☐ I need one more day.</div>',
                   "Students work alone. ANSWERS: " + " | ".join(p["a"] for p in xs), " | ".join(p["a"] for p in xs)))
    # Extra Practice: the You Do problems that did not fit on the sheet (they are on extra.pdf), one slide each
    for n, x in enumerate(extra or []):
        kind, i = ("youdo", x) if isinstance(x, int) else x
        p = L[kind][i]; st = "★" * p.get("stars", 0) + " " if p.get("stars") and kind == "youdo" else ""
        S.append(slide("You Do", bar("Extra Practice", T, "You Do") + f'<b class="badge pb">{n + 1}</b><div class="prompt">{esc(st)}{plain(p["prompt"])}</div>{pbody(p)}',
                       p.get("notes", "") or "Extra Practice sheet, problem " + str(n + 1) + ". For early finishers or another day.", p["a"]))
    return S

TEMPLATE = open(os.path.join(B, "deck_template.html"), encoding="utf-8").read()

def render(L):
    S = build(L)
    page = (TEMPLATE.replace("/*FONTS*/", font_faces())
            .replace("<!--TITLE-->", esc(L["title"]) + " · " + esc(L["grade"]))
            .replace("<!--SLIDES-->", "\n".join(s["html"] for s in S))
            .replace("/*NOTES*/[]", json.dumps([s["notes"] for s in S]))
            .replace("/*DECKID*/", json.dumps(L["id"] + ("-redrawn" if REDRAW else "")))
            .replace('/*LESSONTOOLS*/["hundred"]', json.dumps(L.get("tools", ["hundred"]))))
    return page

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else f"{B}/out"
    for L in LESSONS:
        fn = f'{out}/{L["id"]} - Slides{" - REDRAWN" if REDRAW else ""}.html'
        open(fn, "w", encoding="utf-8").write(render(L))
        print(fn, os.path.getsize(fn) // 1024, "KB")
