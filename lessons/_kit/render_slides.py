import os, re, sys, subprocess, html
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from lessons import LESSONS, FRESH
REDRAW = os.environ.get('REDRAW') == '1'

B = os.path.dirname(os.path.abspath(__file__))
FONT = "Lexend"      # Google font: opens correctly in Google Slides
BODY = "Andika"

SEC = {"Warm-up": ("D9731A", "FCEBDC"), "Check": ("6A4C93", "EEE8F5"), "Learn": ("1E8C80", "E0F2EF"),
       "I Do": ("1F5FA8", "E3EDF8"), "We Do": ("2E7D32", "E4F1E5"), "You Do": ("C0392B", "F8E3E0"),
       "Exit": ("444444", "EDEDED")}
def sec_of(label):
    for k in SEC:
        if label.startswith(k) or (k == "Learn" and label.startswith("Let")): return SEC[k]
    return ("111111", "F0F0F0")

STY = {
    "A_Classic": dict(band=None, band_fg="111111", line="111111", badge="111111", badge_shape=MSO_SHAPE.RECTANGLE, panel=None, round=False),
    "B_Accent": dict(band="1F4E8C", band_fg="FFFFFF", line="1F4E8C", badge="1F4E8C", badge_shape=MSO_SHAPE.OVAL, panel="E8F0FA", round=False),
    "C_Soft": dict(band="ECECEC", band_fg="111111", line="9A9A9A", badge="444444", badge_shape=MSO_SHAPE.OVAL, panel="F4F4F4", round=True),
}

def rgb(h): return RGBColor.from_string(h)

def plain(s):
    s = re.sub(r"<svg.*?</svg>", "", s, flags=re.S)
    s = re.sub(r'<span class="box[^"]*"></span>', " ___ ", s)
    s = re.sub(r'</p>', "\n", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    s = "\n".join(re.sub(r"[ \t]+", " ", ln).strip() for ln in s.split("\n"))
    return re.sub(r"\n+", "\n", s).strip()

_n = [0]
def svg_png(svgtxt):
    _n[0] += 1
    os.makedirs(f"{B}/vis", exist_ok=True)
    f = f"{B}/vis/v{_n[0]}.svg"; o = f[:-4] + ".png"
    open(f, "w").write(svgtxt)
    subprocess.run(["rsvg-convert", "-z", "4", "-o", o, f], check=True)
    return o

def visual_path(p):
    if REDRAW and p.get("img") and p["img"][:-4] in FRESH: return svg_png(FRESH[p["img"][:-4]])
    if p.get("img"): return f"{B}/img/{p['img']}"
    if p.get("svg"): return svg_png(p["svg"])
    m = re.search(r"<svg.*?</svg>", p.get("q", ""), re.S)
    return svg_png(m.group()) if m else None

def text(slide, x, y, w, h, t, size=24, bold=False, color="111111", align=PP_ALIGN.LEFT, font=BODY, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    lines = t if isinstance(t, list) else [t]
    for i, ln in enumerate(lines):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = align
        r = para.add_run(); r.text = ln
        r.font.size = Pt(size); r.font.bold = bold; r.font.name = font; r.font.color.rgb = rgb(color)
    return tb

def picture(slide, path, x, y, w, h):
    im = Image.open(path); iw, ih = im.size
    sc = min(w / iw, h / ih)
    pw, ph = iw * sc, ih * sc
    slide.shapes.add_picture(path, Inches(x + (w - pw) / 2), Inches(y + (h - ph) / 2), Inches(pw), Inches(ph))

def header(slide, S, label, title):
    c, t = sec_of(label)
    S = dict(S)
    if S["band"] == "1F4E8C": S["band"] = c                 # B: solid colour band
    elif S["band"]: S["band"] = t; S["band_fg"] = c          # C: tint band, coloured text
    if not S["band"]:                                         # A: coloured label + rule
        text(slide, 0.5, 0.25, 9, 0.7, label, 28, True, c, font=FONT)
        text(slide, 7.0, 0.32, 5.8, 0.6, title, 16, False, "555555", PP_ALIGN.RIGHT)
        ln = slide.shapes.add_connector(1, Inches(0.5), Inches(1.0), Inches(12.83), Inches(1.0))
        ln.line.color.rgb = rgb(c); ln.line.width = Pt(4)
        return
    if S["band"]:
        shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if S["round"] else MSO_SHAPE.RECTANGLE,
                                     Inches(0.35), Inches(0.25), Inches(12.63), Inches(0.75))
        shp.fill.solid(); shp.fill.fore_color.rgb = rgb(S["band"]); shp.line.fill.background()
        text(slide, 0.6, 0.27, 9, 0.7, label, 26, True, S["band_fg"], font=FONT, anchor=MSO_ANCHOR.MIDDLE)
        text(slide, 7.0, 0.27, 5.8, 0.7, title, 16, False, S["band_fg"], PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
    else:
        text(slide, 0.5, 0.25, 9, 0.7, label, 28, True, "111111", font=FONT)
        text(slide, 7.0, 0.32, 5.8, 0.6, title, 16, False, "555555", PP_ALIGN.RIGHT)
        ln = slide.shapes.add_connector(1, Inches(0.5), Inches(1.0), Inches(12.83), Inches(1.0))
        ln.line.color.rgb = rgb("111111"); ln.line.width = Pt(2.5)

def badge(slide, S, x, y, label):
    b = slide.shapes.add_shape(S["badge_shape"], Inches(x), Inches(y), Inches(0.5), Inches(0.5))
    b.fill.solid(); b.fill.fore_color.rgb = rgb(S["badge"]); b.line.fill.background()
    tf = b.text_frame; tf.margin_left = tf.margin_right = 0
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = str(label); r.font.size = Pt(18); r.font.bold = True; r.font.color.rgb = rgb("FFFFFF"); r.font.name = FONT

def workspace(slide, S, x=7.55, y=1.3, w=5.45, h=5.85):
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if S["round"] else MSO_SHAPE.RECTANGLE,
                                 Inches(x), Inches(y), Inches(w), Inches(h))
    box.fill.background(); box.line.color.rgb = rgb("BBBBBB"); box.line.width = Pt(1.25); box.line.dash_style = 4
    text(slide, x + 0.15, y + 0.08, 3, 0.4, "Work it out here", 12, False, "999999")

def notes(slide, t):
    slide.notes_slide.notes_text_frame.text = t


ANS = "1E7B34"   # answer text colour (dark green)

def warm_answer_slide(prs, S, L, side, label):
    s = prs.slides.add_slide(prs.slide_layouts[6]); header(s, S, f"Warm-up answers: {label}", L["title"])
    for i, r in enumerate(L["warm"]):
        q = r[side]
        x = 0.5 + (i % 2) * 6.3; y = 1.25 + (i // 2) * 3.05
        box = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if S["round"] else MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(6.1), Inches(2.9))
        box.fill.background(); box.line.color.rgb = rgb(sec_of("Warm-up")[0]); box.line.width = Pt(1.5)
        badge(s, S, x + 0.15, y + 0.15, i + 1)
        text(s, x + 0.8, y + 0.1, 5.1, 0.8, q["slide"], 26, True)
        m = re.search(r"<svg.*?</svg>", q["q"], re.S)
        if m and "Count the dots" not in q["slide"]:
            picture(s, svg_png(m.group()), x + 0.3, y + 0.95, 2.6, 1.3)
        text(s, x + 3.0, y + 1.95, 2.95, 0.8, "= " + q["a"], 30, True, ANS, PP_ALIGN.RIGHT)
    notes(s, f"Students check their {label} answers. Use the open space in each box to work a problem out on the board if students got it wrong.")

def check_answer_slide(prs, S, L):
    s = prs.slides.add_slide(prs.slide_layouts[6]); header(s, S, "Check answers", L["title"])
    for i, p in enumerate(L["prereq"]):
        x = 0.5 + i * 4.2
        badge(s, S, x, 1.35, chr(65 + i))
        text(s, x + 0.65, 1.3, 3.4, 1.2, p["slide"], 24, True)
        vp = visual_path(p)
        if vp: picture(s, vp, x + 0.2, 2.6, 3.7, 2.4)
        text(s, x, 5.4, 3.9, 1.4, p["a"], 30, True, ANS, PP_ALIGN.CENTER)
    notes(s, "Students check their Check answers. Anyone who missed one works with you during the I Do.")

def youdo_answer_slide(prs, S, L):
    s = prs.slides.add_slide(prs.slide_layouts[6]); header(s, S, "You Do answers", L["title"])
    n = len(L["youdo"]); gap = min(0.78, 5.8 / n)
    for i, p in enumerate(L["youdo"]):
        y = 1.3 + i * gap
        badge(s, S, 0.5, y + 0.05, i + 1)
        text(s, 1.15, y, 6.2, gap, "★" * p["stars"] + "  " + plain(p["prompt"]), 18, False, anchor=MSO_ANCHOR.MIDDLE)
        text(s, 7.4, y, 5.5, gap, p["a"], 22, True, ANS, anchor=MSO_ANCHOR.MIDDLE)
    notes(s, "Students mark their own You Do work with a colored pen. Circle any they got wrong and fix them.")

FRAME = {"G1_Recognise_tens_and_ones": "There are ___ tens and ___ ones.\nThe number is ___.",
         "G4_Multiples": "___ is a multiple of ___ because ___ × ___ = ___."}

def problem_slide(prs, S, L, label, n, p, stars=0):
    """Problem centered on the slide with open space all around for the teacher to write."""
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, S, label, L["title"])
    st = ("★" * stars + "  ") if stars else ""
    prompt = st + plain(p["prompt"])
    w = p.get("work", "")
    if "drawbox" in w or "I know because" in w or p.get("workspace"):
        # problem needs room to draw / explain: problem left, writing space right
        badge(s, S, 0.5, 1.3, n)
        text(s, 1.15, 1.25, 6.3, 1.0, prompt, 26, True)
        vp = visual_path(p) if (p.get("img") or p.get("svg")) else None
        if vp: picture(s, vp, 0.5, 2.35, 6.8, 3.0)
        txt = plain(w)
        if txt: text(s, 0.5, 5.45 if vp else 2.6, 6.9, 1.6, txt.split("\n"), 22, False, "333333")
        workspace(s, S)
        notes(s, p.get("notes", "") + f"\n\nANSWER: {p['a']}")
        return s
    badge(s, S, 0.5, 1.3, n)
    vp = visual_path(p) if (p.get("img") or p.get("svg")) else None
    if not vp and not p.get("big"):
        # text-only problem: fill the slide
        text(s, 1.2, 1.6, 10.9, 2.0, prompt, 44, True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        work = plain(p.get("work", ""))
        if work: text(s, 1.2, 4.0, 10.9, 2.6, work.split("\n"), 40, False, "333333", align=PP_ALIGN.CENTER)
        notes(s, p.get("notes", "") + f"\n\nANSWER: {p['a']}")
        return s
    text(s, 2.2, 1.3, 8.9, 0.9, prompt, 30, True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    if vp:
        picture(s, vp, 1.9, 2.3, 9.5, 3.35)
    if p.get("big"):
        text(s, 0.8, 2.6, 11.7, 3.0, p["big"], 60, True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    work = plain(p.get("work", ""))
    if work and not p.get("big"):
        text(s, 1.2, 5.75 if vp else 3.2, 10.9, 1.5, work.replace(" .", ".").split("\n"), 28, False, "333333", align=PP_ALIGN.CENTER)
    notes(s, p.get("notes", "") + f"\n\nANSWER: {p['a']}")
    return s

def build(L, key):
    S = STY[key]
    prs = Presentation(); prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]
    # 1 Title
    s = prs.slides.add_slide(blank)
    if S["band"]:
        shp = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(2.2), prs.slide_width, Inches(1.6))
        shp.fill.solid(); shp.fill.fore_color.rgb = rgb(S["band"]); shp.line.fill.background()
        text(s, 0.8, 2.3, 11.7, 1.4, L["title"], 54, True, S["band_fg"], PP_ALIGN.CENTER, FONT, MSO_ANCHOR.MIDDLE)
    else:
        text(s, 0.8, 2.3, 11.7, 1.4, L["title"], 54, True, "111111", PP_ALIGN.CENTER, FONT, MSO_ANCHOR.MIDDLE)
        ln = s.shapes.add_connector(1, Inches(2.5), Inches(3.8), Inches(10.83), Inches(3.8)); ln.line.color.rgb = rgb("111111"); ln.line.width = Pt(3)
    text(s, 0.8, 4.2, 11.7, 0.8, L["ican"], 30, True, "111111", PP_ALIGN.CENTER)
    text(s, 0.8, 6.6, 11.7, 0.5, f'{L["grade"]} · {L["wrm"]} · {L["ccss"]}', 14, False, "777777", PP_ALIGN.CENTER)
    notes(s, f'SAY: "Today we will learn: {L["ican"]}" Students repeat the I can statement together (choral, then partner).')
    # 2 Warm-up
    s = prs.slides.add_slide(blank); header(s, S, "Warm-up", L["title"])
    text(s, 0.6, 1.2, 5.9, 0.5, "★ Try this", 22, True, S["line"])
    text(s, 6.9, 1.2, 5.9, 0.5, "★★ Challenge", 22, True, S["line"])
    for i, r in enumerate(L["warm"]):
        y = 1.85 + i * 1.32
        for j, side in enumerate(("low", "high")):
            x = 0.5 + j * 6.3
            box = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if S["round"] else MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(6.1), Inches(1.18))
            box.fill.background() if not S["panel"] else (box.fill.solid(), setattr(box.fill.fore_color, "rgb", rgb("FFFFFF")))
            box.line.color.rgb = rgb(S["line"]); box.line.width = Pt(1.5)
            badge(s, S, x + 0.15, y + 0.34, i + 1)
            m = re.search(r"<svg.*?</svg>", r[side]["q"], re.S)
            tw = 5.2
            if m and "Count the dots" not in r[side]["slide"]:
                picture(s, svg_png(m.group()), x + 3.9, y + 0.12, 2.0, 0.94); tw = 3.1
            text(s, x + 0.8, y + 0.1, tw, 1.0, r[side]["slide"], 26, False, anchor=MSO_ANCHOR.MIDDLE)
    notes(s, "DO: Students do ONE side on page 1. ★ = easier, ★★ = challenge. 4 minutes. Then show answers.\nANSWERS: " +
          " | ".join(f'{i+1}: {r["low"]["a"]} / {r["high"]["a"]}' for i, r in enumerate(L["warm"])))
    warm_answer_slide(prs, S, L, "low", "★ Try this")
    warm_answer_slide(prs, S, L, "high", "★★ Challenge")
    # 3 Check
    s = prs.slides.add_slide(blank); header(s, S, "Check: what do I already know?", L["title"])
    for i, p in enumerate(L["prereq"]):
        x = 0.5 + i * 4.2
        badge(s, S, x, 1.35, chr(65 + i))
        vp = visual_path(p)
        if vp:
            text(s, x + 0.65, 1.3, 3.4, 1.2, p["slide"], 24, True)
            picture(s, vp, x + 0.1, 2.6, 3.9, 4.3)
        else:
            text(s, x + 0.1, 2.0, 3.9, 4.2, p["slide"], 40, True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    notes(s, f"DO: Students answer the {len(L['prereq'])} checks on page 1. Walk and look. If a student misses a check, sit with them for the I Do and use the support strip.\nANSWERS: " +
          " | ".join(f'{chr(65+i)}: {p["a"]}' for i, p in enumerate(L["prereq"])))
    check_answer_slide(prs, S, L)
    # 4 Learn
    I = L["intro"]
    s = prs.slides.add_slide(blank); header(s, S, "Let's learn", L["title"])
    for i, (w, m) in enumerate(I["vocab"]):
        y = 1.35 + i * 0.85
        chip = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(y), Inches(2.4), Inches(0.65))
        chip.fill.solid(); chip.fill.fore_color.rgb = rgb(S["panel"] or "FFFFFF"); chip.line.color.rgb = rgb(S["line"])
        tf = chip.text_frame; r = tf.paragraphs[0].add_run(); r.text = w; r.font.size = Pt(22); r.font.bold = True; r.font.name = FONT; r.font.color.rgb = rgb("111111")
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
        text(s, 3.05, y + 0.05, 3.8, 0.6, "= " + m, 20)
    picture(s, visual_path({"img": I["img"]}), 7.0, 1.3, 5.9, 3.3)
    text(s, 0.5, 4.95, 12.3, 0.8, "Rule: " + I["rule"], 28, True)
    text(s, 0.5, 5.9, 12.3, 0.8, "Say it: “" + I["stem"] + "”", 24, False, "333333")
    notes(s, "SAY each word. Students repeat (choral, then partner). Point to the picture as you say the rule. Students say the sentence frame twice.")
    # I Do / We Do
    for i, p in enumerate(L["ido"]): problem_slide(prs, S, L, "I Do", i + 1, p)
    for i, p in enumerate(L["wedo"]): problem_slide(prs, S, L, "We Do", i + 1, p)
    # You Do
    s = prs.slides.add_slide(blank); header(s, S, "You Do", L["title"])
    text(s, 0.5, 1.3, 12, 0.7, "Turn to page 3. Start at ★. Go as far as you can.", 28, True)
    for i, p in enumerate(L["youdo"]):
        y = 2.2 + i * 0.68
        badge(s, S, 0.6, y, i + 1)
        text(s, 1.3, y - 0.02, 11, 0.6, "★" * p["stars"] + "   " + plain(p["prompt"]), 22)
    notes(s, "DO: Students work on page 3. Check the first ★ problem of every student within 2 minutes. Fast finishers go to ★★★.\nANSWERS: " +
          " | ".join(f'{i+1}: {p["a"]}' for i, p in enumerate(L["youdo"])))
    youdo_answer_slide(prs, S, L)
    # Exit
    s = prs.slides.add_slide(blank); header(s, S, "Exit ticket", L["title"])
    for i, p in enumerate(L["exit"]):
        x = 0.5 + i * 6.4
        badge(s, S, x, 1.35, i + 1)
        text(s, x + 0.65, 1.3, 5.6, 1.1, plain(p["prompt"]), 24, True)
        vp = visual_path(p) if p.get("img") else None
        if vp: picture(s, vp, x, 2.6, 6.0, 2.8)
        else: text(s, x + 0.2, 2.5, 6.0, 3.4, plain(p["work"]).split("\n"), 40, False, "333333", align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 0.5, 6.4, 12.3, 0.6, "Then check:  ☐ I can do this.    ☐ I need one more day.", 22, False, "333333")
    notes(s, "DO: Students do page 4 alone, in silence. Collect. Sort into 'got it' / 'one more day' for tomorrow's groups.\nANSWERS: " +
          " | ".join(f'{i+1}: {p["a"]}' for i, p in enumerate(L["exit"])))
    return prs

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else f"{B}/out"
    for L in LESSONS:
        if REDRAW:
            build(L, "B_Accent").save(f"{out}/{L['id']} - Slides - B_Accent - REDRAWN.pptx"); continue
        for key in STY:
            build(L, key).save(f'{out}/{L["id"]} - Slides - {key}.pptx')
    print("done")
