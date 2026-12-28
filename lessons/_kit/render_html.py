"""Render each lesson as ONE self-contained HTML slide deck for the site.
Same slides as the pptx, plus built-in writing, highlighting and math tools."""
import math, os, re, sys, json, base64, html as H
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lessons import LESSONS, FRESH
import fit_letter_boxes
import grid_slides as GS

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

def all_svgs(s):
    """every complete top-level <svg>...</svg> in s, in order."""
    out = []
    while True:
        o = outer_svg(s)
        if not o: return out
        out.append(o); i = s.find(o); s = s[i + len(o):]

def _vb(v):
    return [float(n) for n in re.search(r'<svg\b[^>]*viewBox="([^"]+)"', v).group(1).split()]

def pics_side(svgs, W=1300, H=560, gap=24):
    """True when the pictures of one problem print at least a third bigger side by side than under each other."""
    ws, hs = [_vb(v)[2] for v in svgs], [_vb(v)[3] for v in svgs]; n = len(svgs) - 1
    return min(W / (sum(ws) + 2 * gap * n), H / max(hs)) > min(W / max(ws), H / (sum(hs) + gap * n)) * 4 / 3

def join_svgs(svgs, W=1300, H=560, gap=24):
    """several pictures of one problem (the picture, then an answer line drawn as a picture: "Each interval is [ ]", an
    empty table, a fraction with boxes) as ONE picture, so the page shows them all (Dec 23: it showed only the first).
    For a paper; a slide uses more_pics. Under each other, or side by side when that prints at least a third bigger on the slide."""
    if len(svgs) < 2: return svgs[0] if svgs else ""
    parts = [(*_vb(v), v) for v in svgs]
    side = pics_side(svgs, W, H, gap)
    tw = sum(p[2] for p in parts) + 2 * gap * (len(parts) - 1) if side else max(p[2] for p in parts)
    th = max(p[3] for p in parts) if side else sum(p[3] for p in parts) + gap * (len(parts) - 1)
    f = lambda n: f"{n:.2f}".rstrip("0").rstrip(".")
    at, body = 0, ""
    for x, y, w, h, v in parts:
        dx, dy = (at, (th - h) / 2) if side else ((tw - w) / 2, at)
        head = re.match(r"<svg\b[^>]*>", v).group(0)
        keep = re.sub(r'\s(?:x|y|width|height|xmlns)="[^"]*"', "", head[4:])
        body += f'<svg x="{f(dx)}" y="{f(dy)}" width="{f(w)}" height="{f(h)}"{keep}{v[len(head):]}'
        at += (w + 2 * gap) if side else (h + gap)
    return (f'<svg data-pics="{len(parts)}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(tw)} {f(th)}" '
            f'width="{f(tw)}" height="{f(th)}">{body}</svg>')

def more_svgs(p, work):
    """the pictures of a problem after its first one (a repeat of the svg is left out)."""
    first = p.get("svg") or ""
    rest = [v for v in all_svgs(work) if v != first]
    if p.get("img"): return []
    return rest if first else rest[1:]

def whole_svg(p, work):
    """a problem's picture for a paper: its svg and every picture in its work, joined."""
    first = p.get("svg") or outer_svg(work) or ""
    return first if p.get("img") else join_svgs([first] * bool(first) + more_svgs(p, work))

def more_pics(p, work):
    """<aw-more>: the other pictures of a slide's problem, after its first svg in the same .pvis / .evis. They stay in a
    <template> that player.js shows in the element's own (shadow) tree, so the Steps, the tools and Same/Easier/Harder
    still read one picture: the problem's own."""
    rest = more_svgs(p, work)
    if not rest: return ""
    first = p.get("svg") or outer_svg(work)
    side = " side" if pics_side([first] + rest) else ""
    return "".join(f'<aw-more class="pmore{side}"><template>{v}</template></aw-more>' for v in rest)

def strip_svgs(s):
    while True:
        o = outer_svg(s)
        if not o: return s
        s = s.replace(o, "", 1)

def plain(s):
    s = strip_svgs(s)
    # a stacked fraction with an answer box as numerator or denominator ("[ ]/100") goes to "box/100" text too, so the
    # slide stacks it again with the box in place (picture fixes G3, audit rows 240 and 248: "[ ] 100" read as 2 numbers)
    _fx = r'\s*(<span class="box[^"]*"[^>]*></span>|\d{1,3}(?:,\d{3})+|\d+)\s*'   # "1,000" too (picture fixes G5: "[ ] 1,000")
    s = re.sub(rf'<span class="sfrac(?: fbox)?"><span class="fn">{_fx}</span><span class="fd">{_fx}</span></span>',
               lambda m: f'{m.group(1)}/{m.group(2)}' if 'box' in m.group(0) else m.group(0), s)
    s = re.sub(r'<span class="box[^"]*"[^>]*></span>', _box_mark, s)
    # a "<" that cannot open a tag is a sign ("Circle <, > or =.", choices(["<", ">", "="])): keep it as text, or the
    # tag strip below eats it up to the next ">" (G1 read, 4 Dec: slides showed "Circle or =.")
    s = re.sub(r"<(?![A-Za-z/!?])", "&lt;", s)
    # a stacked fraction in the work goes back to "n/d" text, so the slide stacks it again (stack_fracs), not "1 4"
    s = re.sub(r'<span class="mixw">(\d+)</span>\s*(?=<span class="sfrac)', r"\1 ", s)
    s = re.sub(r'<span class="sfrac"><span class="fn">\s*(\d+)\s*</span><span class="fd">\s*(\d+)\s*</span></span>', r"\1/\2", s)
    s = re.sub(r"</p>", "\n", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = H.unescape(s)
    s = "\n".join(re.sub(r"[ \t]+", " ", ln).strip() for ln in s.split("\n"))
    # no space between an answer box and the comma or mark after it ("35, [box], 45", not "35, [box] , 45"; M13, Tim 10 Dec)
    s = re.sub(r"(\u27e7|_{3,}) +(?=[,.;:?!])", r"\1", s)
    return re.sub(r"\n+", "\n", s).strip()

# ---------- joined answer boxes on the slides (Tim, 4 Dec; DESIGN_RULES section 1, Option 2): the same boxes as the
# paper (render_sheet2.digit_strip), one digit space per digit inside ONE box with a thick outer border and light gray
# dashed dividers; a comma or decimal point sits on a divider. plain() turns a box that knows its number answer (data-an,
# render_sheet2.annotate_answers) into a marker; slide() draws the marker. Size by grade, relative to the slide text.
GRADE = None                                           # the lesson being built (set by build)
# digit space: 1.5 x the text (G3 to G5), 1.75 (G1, G2), 2 (PK4, K), never smaller than 70, 85 or 100 px on the
# 1600 x 900 stage (the paper's 12 : 15 : 20 mm), never larger than 2 x that
SLIDE_BOX = {"PK4": (2, 100), "Kindergarten": (2, 100), "Grade 1": (1.75, 85), "Grade 2": (1.75, 85)}   # G3 to G5: (1.5, 70)
# Tim, 4 Dec: commas are bold printed commas, at least 40% of the digit height, on the baseline between the digit spaces.
# A decimal answer shows a blank circle (about 0.27 x the box, 40%+ of the digit height) on EVERY divider, so the place
# of the point is not given away; the student fills one in. Answer slides (and the Answer step) fill the right one red.
JBOX_CSS = (".jbox{display:inline-flex;vertical-align:middle;border:4px solid #111;border-radius:8px;background:#fff;"
            "margin:.14em .12em;white-space:nowrap;line-height:1}.jbox>.jd{display:inline-block;width:var(--js);height:var(--js);"
            "position:relative}.jbox>.jd+.jd,.jbox>.js+.jd,.jbox>.jp+.jd{border-left:3px dashed #888}.jbox>.js,.jbox>.jp{display:inline-block;"
            "width:0;position:relative;z-index:1}.jbox>.js::after{content:attr(data-c);position:absolute;left:calc(var(--js) * -.13);"
            "bottom:calc(var(--js) * .12);font:900 calc(var(--js) * .8)/1 Andika,sans-serif;color:#111}"
            ".jbox>.jp::after{content:'';position:absolute;width:calc(var(--js) * .42);height:calc(var(--js) * .42);"
            "left:calc(var(--js) * -.21);bottom:calc(var(--js) * .05);border-radius:50%;border:3px solid #333;background:#fff;"
            "box-sizing:border-box}.jbox>.jp.on::after,section:has(.answer:not([hidden])) .jbox>.jp.ans::after{background:#c62828;"
            "border-color:#c62828}.jbox .kd{position:absolute;inset:0;display:flex;align-items:center;"
            "justify-content:center;color:#c62828;font-weight:700}"
            # the Answer step fills the digits in red; the answer card goes when the boxes show the whole answer
            ".jbox .kd.ans{visibility:hidden}section:has(.answer:not([hidden])) .jbox .kd.ans{visibility:visible}"
            ".answer.inbox{position:absolute!important;left:-9999px!important;right:auto!important}")
MARK_RE = re.compile(r"\u27e6(!?)([\d,.:]+)\u27e7")          # "!": an answer slide, the digits in red


def is_num_answer(a):
    """a number answer (digits with commas, a decimal point or a colon): it gets one digit space per digit."""
    a = str(a or "").strip()
    return bool(re.fullmatch(r"\d[\d,.:]*", a)) and a[-1].isdigit()


def _box_mark(m):
    an = re.search(r'data-an="([^"]*)"', m.group(0))
    return f" \u27e6{an.group(1)}\u27e7 " if an and is_num_answer(an.group(1)) else " ___ "


def jbox(an, key=False, dec=False):
    """the slide's joined answer box for the number an (key: the digits in red). A decimal answer: a circle on every
    divider (not a printed point), the right one red on an answer slide and when the answer is shown."""
    # Tim, 5 Dec evening: decimal circles only in a box whose answer has a decimal point (dec, decimals elsewhere in the
    # problem, no longer gives a whole-number answer circles)
    if "." in an:
        ds = [c for c in an if c.isdigit()]
        at = len(an.split(".")[0].replace(",", "")) if "." in an else -1   # the point comes after this many digits
        cells = ""
        for i, c in enumerate(ds):
            if i: cells += f'<span class="jp{" on" if key and i == at else ""}{" ans" if i == at else ""}"></span>'
            cells += f'<span class="jd"><span class="kd{"" if key else " ans"}">{c}</span></span>'
    else:
        cells = "".join(f'<span class="js" data-c="{c}"></span>' if not c.isdigit() else
                        f'<span class="jd"><span class="kd{"" if key else " ans"}">{c}</span></span>' for c in an)
    return f'<span class="jbox" data-an="{an}" style="--js:clamp({SLIDE_BOX.get(GRADE, (1.5, 70))[1]}px, {SLIDE_BOX.get(GRADE, (1.5, 70))[0]}em, {2 * SLIDE_BOX.get(GRADE, (1.5, 70))[1]}px)">{cells}</span>'


def gside(prompt_div, body):
    """a problem slide's prompt and body; a coordinate grid goes big on the right with the question on the left (grid_slides.py)."""
    side = GS.side(prompt_div, body)
    return side if side else prompt_div + body


def fitwrap(body):
    """a problem slide's body. The player's slide fill (player.js, on by default) makes it fill the slide, so no wrapper."""
    return body


# an answer with a letter for the unknown: "x + 5 = 9", "2x + 3 = 11", "4c = 12" (not units: "5 m", "2 h"; not "3 x 4")
ALGEBRA = re.compile(r"(?:^|[=+\-−×÷(]\s*)\d*[a-fi-kn-qt-z](?![A-Za-z.])\s*[+\-−×÷=]|\d[a-fi-kn-qt-z](?![A-Za-z])")


def map_blanks(t, a):
    """the number for each "___" in the text t, read from the answer a by the words around each blank (Tim, 4 Dec:
    "78 is between ___ and ___. 78 rounds to ___" with "78 is between 70 and 80. ... 78 rounds to 80." gives 70, 80, 80).
    None if a blank cannot be matched to a number."""
    parts = re.split(r"_{3,}", t or ""); a = H.unescape(a or ""); pos = 0; out = []
    # an equation with a letter for the unknown ("2x + 3 = 11" for "___ = 11"): the blank holds the expression, not a
    # number, so no blank gets a number ("3" was read from "+ 3 = 11"; check_answer_boxes, merge with main 11 Dec)
    if ALGEBRA.search(a): return None
    words = lambda s: re.sub(r"[^\w]+", " ", s.lower()).split()
    num = r"(\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?)"
    for i in range(len(parts) - 1):
        found = None
        b = words(parts[i])[-3:]
        if b:
            m = re.compile(r"\b" + r"\W+".join(map(re.escape, b)) + r"\W+" + num, re.I).search(a, pos)
            if m: found, pos = m.group(1), m.end()
        if found is None:
            f = words(parts[i + 1])[:3]
            if f:
                m = re.compile(num + r"\W+" + r"\W+".join(map(re.escape, f)) + r"\b", re.I).search(a, pos)
                if m: found, pos = m.group(1), m.end(1)
        if found is None: return _blank_fallback(parts, a)
        out.append(found)
    return out


def _blank_fallback(parts, a):
    """one blank: the answer's own number ("33,000 (look at the hundreds)"); more: the answer's numbers that are not in
    the sentence itself, in order, when there is exactly one per blank ("35,000 · 30,000")."""
    n = len(parts) - 1
    if n == 1 and num_of(a): return [num_of(a)]
    # a decimal is one number ("0.56", not "0" for the box after "56/100 ="; merge with main, 11 Dec)
    num = r"(?<![\w.,])(\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?)(?![\w,.]\d)"
    have = set(re.findall(num, " ".join(parts)))
    ns = [x for x in re.findall(num, a) if x not in have]
    return ns if len(ns) == n else None


def annotated(p):
    """p with data-an on its answer boxes (render_sheet2.annotate_answers), or p unchanged. Boxes it leaves without a
    number get one from the answer's words when every blank can be matched (map_blanks)."""
    try:
        import render_sheet2 as R2
        p = R2.annotate_answers(p)
    except Exception:
        pass
    w = p.get("work") if isinstance(p.get("work"), str) else ""
    bx = list(re.finditer(r'<span class="box[^"]*"(?![^>]*data-an)[^>]*></span>', w))
    if bx and 'data-an' not in w:
        t = plain(strip_svgs(w))
        if t.count("___") == len(bx):
            ns = map_blanks(t, p.get("a"))
            if ns and all(is_num_answer(n) for n in ns):
                it = iter(ns)
                w = re.sub(r'<span class="box[^"]*"(?![^>]*data-an)[^>]*></span>',
                           lambda m: m.group(0)[:-len("></span>")] + f' data-an="{next(it)}"></span>', w)
                p = dict(p, work=w)
    return p


def slide_box_below(text, p, key=False, strict=False):
    """the joined box for a Check or warm-up slide whose text has no blank while the paper has one number box
    ("Round 583 to the nearest 100." [ ][ ][ ]): the slide shows the same box, under the text."""
    if re.search(r"_{3,}|\u27e6", text): return ""
    q = annotated(dict(p))
    ans = re.findall(r'data-an="([^"]*)"', "".join(v for v in (q.get("q"), q.get("work")) if isinstance(v, str)))
    if len(ans) != 1 or not is_num_answer(ans[0]): return ""
    a = H.unescape(str(p.get("a", ""))).strip()
    if strict and ("/" in a or not re.match(re.escape(ans[0]) + r"(?![\d,.:/])", a)   # warm-ups: the answer is that number,
                   or re.search(r"fraction|shaded", plain(text), re.I)): return ""          # never a fraction's part
    return f'<div class="sbelow" style="text-align:center;font-size:44px;margin-top:10px">\u27e6{"!" if key else ""}{ans[0]}\u27e7</div>'


def fill_blanks(text, p, key=False):
    """a slide line with "___" blanks (warm-up and Check slides): each blank whose answer is a number becomes a joined
    box marker. The answers come from the sheet's boxes (p's q / work, annotated), else from p['a'] for one blank."""
    pat = r"(?<![\w>])_{3,}(?![\w])"
    n = len(re.findall(pat, text))
    if not n: return text
    q = annotated(dict(p))
    ans = re.findall(r'data-an="([^"]*)"', "".join(v for v in (q.get("q"), q.get("work")) if isinstance(v, str)))
    if len(ans) != n:
        ans = [str(p.get("a", "")).strip()] if n == 1 else (map_blanks(text, p.get("a")) or [])
    if len(ans) != n: return text
    it = iter(ans)
    k = "!" if key else ""
    return re.sub(pat, lambda m: (lambda a: f"\u27e6{k}{a}\u27e7" if is_num_answer(a) else m.group(0))(next(it)), text)


_HAND = re.compile(r'<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)" stroke="(#222|#1f4e8c)" stroke-width="(6|4)" stroke-linecap="round"/>')
def warm_clock(v):
    """a warm-up picture that is one old small clock (svg.clock): the shared clock (clock.py, blue hour, red minute) at
    70% of the warm-up card (Tim, 4 Dec). Anything else: unchanged."""
    svgs = re.findall(r"<svg\b.*?</svg>", v or "", re.S)
    if len(svgs) != 1 or 'stroke="#1f4e8c" stroke-width="4"' not in svgs[0]: return v
    hands = {w: (float(a), float(b), float(c), float(d)) for a, b, c, d, col, w in _HAND.findall(svgs[0])}
    if set(hands) != {"6", "4"}: return v
    ang = lambda x1, y1, x2, y2: (math.degrees(math.atan2(x2 - x1, y1 - y2)) + 360) % 360
    m = round(ang(*hands["4"]) / 6) % 60
    h = int(((ang(*hands["6"]) - m * 0.5) % 360 + 15) // 30) % 12 or 12
    import clock as _C
    return v.replace(svgs[0], _C.clock_svg(h, m, size="238px")).replace('class="wvis"', 'class="wvis wclock"').replace('class="avis"', 'class="avis wclock"')


WSIDE_CSS = ('.wside{display:flex;align-items:center;justify-content:center;gap:28px}'
             '.wside>.wtxt{display:flex;flex-direction:column;align-items:center;gap:10px;margin:0}.wside .sch{display:block}'
             '.wside>.sbelow{margin:0!important}.w4grid .wvis.wclock svg{height:190px;max-height:none;width:auto}.wside>.wtxt{font-size:34px}')
def warm_side(c):
    """a warm-up cell with a picture and an answer part (the choices to circle, or the box under a word problem): the
    answer part goes beside the picture, so the picture keeps its size (the clock: 70% of the card, Tim, 4 Dec)."""
    vis = re.search(r'<div class="wvis[^"]*">(?:(?!<div).)*?</div>', c, re.S)
    txts = list(re.finditer(r'<div class="wtxt">(?:(?!</div>).)*</div>', c, re.S))
    ans = re.search(r'<div class="sbelow"[^>]*>.*?</div>', c, re.S) or next((t for t in txts[1:] if 'class="sch"' in t.group(0)), None)
    if not vis or not ans: return c
    c = c.replace(ans.group(0), '', 1)
    return c.replace(vis.group(0), f'<div class="wside">{vis.group(0)}{ans.group(0)}</div>', 1)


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

def esc(t): return H.escape(H.unescape(t))      # text that already holds "&gt;" shows ">" (not "&gt;"): CPV fix, Tim, 4 Dec
# choices on slides (CPV fix, Tim, 4 Dec): the work keeps its choices as marks through plain(), then lines_html draws them
# like the sheet: words and letters to circle ("A" "B", "is less than" "is greater than") in their own boxes, and a
# list of numbers to circle ("489 498 849 839") spread out with even gaps, never run together.
_CH0, _CH1, _PK0, _PK1 = "\x01", "\x02", "\x03", "\x04"
def key_words_text(L):
    """key_words as plain text for the player's guide panel (it shows text): "more than (>)", never "(&gt;)"."""
    return [dict(k, w=H.unescape(k["w"]), m=H.unescape(k["m"])) for k in key_words(L)]
def mark_choices(s):
    # a stacked fraction inside a choice ("a) 3/4") goes back to "n/d" text first, so the lazy match below does not stop
    # at the fraction's own </span> (picture fixes G5, audit row 175: "a) 3 4 b) 75 100" read as whole numbers)
    s = re.sub(r'<span class="mixw">(\d+)</span>\s*(?=<span class="sfrac)', r"\1 ", s or "")
    s = re.sub(r'<span class="sfrac"><span class="fn">\s*(\d+)\s*</span><span class="fd">\s*([\d,]+)\s*</span></span>', r"\1/\2", s)
    s = re.sub(r'<span class="ch">(.*?)</span>', lambda m: _CH0 + re.sub(r"<[^>]+>", "", m.group(1)) + _CH1, s or "", flags=re.S)
    return re.sub(r'<span class="pick">(.*?)</span>', lambda m: _PK0 + re.sub(r"<[^>]+>", "", m.group(1)) + _PK1, s, flags=re.S)
def lines_html(t):
    out = "<br>".join(esc(x) for x in t.split("\n"))
    out = re.sub(_CH0 + r"\s*(.*?)\s*" + _CH1 + r"\s*", lambda m: f'<span class="sch">{m.group(1)}</span>', out)
    return re.sub(_PK0 + r"\s*(.*?)\s*" + _PK1, lambda m: f'<span class="spick">{m.group(1)}</span>', out)


# "Circle A or B." with A and B named in the picture (Tim, 4 Dec): the letters beside the options get the choice box,
# and the separate "A B" line under the picture goes (on the slides; the sheet keeps its boxes)
def letters_only(w):
    t = plain(mark_choices(w or "")).replace(_PK0, " ").replace(_PK1, " ").replace(_CH0, " ").replace(_CH1, " ")
    t = t.split()
    return t if t and len(t) <= 4 and all(re.fullmatch(r"[A-D]", x) for x in t) else None
def box_letters(v, letters):
    """draw a choice box round each <text> in the picture that is exactly one of the letters; None if not all found."""
    found = set()
    def rep(m):
        a, L = m.group(1), m.group(2)
        if L not in letters: return m.group(0)
        g = lambda k, d=0.0: float((re.search(k + r'="([-0-9.]+)"', a) or [None, d])[1])
        x, y, fs = g("x"), g("y"), g("font-size", 24)
        w, h = fs * 0.72 + 12, fs * 1.05 + 8
        x0 = x - w / 2 if 'text-anchor="middle"' in a else max(1.5, x - 6)
        found.add(L)
        return (f'<rect x="{x0:.1f}" y="{y - fs * 0.8 - 5:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{fs * 0.3:.1f}" fill="#fff" '
                f'stroke="#9aa3ad" stroke-width="2.5"/>' + m.group(0))
    out = re.sub(r'<text([^>]*)>\s*([A-D])\s*</text>', rep, v)
    return re.sub(r'<svg\b.*</svg>', lambda m: fit_letter_boxes.fit(m.group(0)), out, flags=re.S) if found == set(letters) else None


# Check and warm-up slide text (slide content fixes, Tim, 4 Dec; handoff/slide-size-audit/REPORT.md "Content problems"):
#  - "38 ___ 83: write < or >" becomes the instruction "Write < or >." over the problem "38 ___ 83";
#  - a "Which ...?" with no way to answer gets one: "Which is greater: 46 or 64?" becomes "Which is greater? Circle."
#    over the 2 numbers in boxes (or over the picture that shows them).
_HOW = re.compile(r"\b(circle|write|check|point|colou?r|underline|draw|show|say|explain|label|match|shade|fill|use|tell|put|choose|order|find)\b", re.I)
def _opts(t):
    """'10, 15 or 555' -> ['10', '15', '555'] (None if it does not look like a short list of choices)."""
    o = [x.strip(" .") for x in re.split(r",\s*|\s+or\s+", t.strip()) if x.strip(" .")]
    return o if 2 <= len(o) <= 5 and all(len(x) <= 14 for x in o) else None
def _boxes(o): return "".join(f'<span class="sch">{esc(x)}</span>' for x in o)
def slide_text(t, has_pic):
    """a Check / Warm-up slide line -> (instruction HTML, problem HTML or "")."""
    t = H.unescape(t or "")
    m = re.match(r"^(.*?_{3,}.*?)\s*:\s*((?:write|circle|fill|use|choose|check|put)\b.*)$", t, re.I)
    if m:
        ins, pr = m.group(2).strip(), esc(m.group(1).strip())
        c = re.match(r"(?:circle|choose)\s+(.+)$", ins, re.I)
        o = _opts(c.group(1)) if c else None
        if o: return "Circle.", pr + "<br>" + _boxes(o)          # "5 + 5 + 5 = ___: circle 10, 15 or 555."
        ins = ins[0].upper() + ins[1:]
        return esc(ins if ins[-1] in ".?!" else ins + "."), pr     # "38 ___ 83: write < or >"
    m = re.match(r"^((?:circle|choose|check)\b[^:?]*?)\s*:\s*(.+?)\s*[.?]?$", t, re.I)
    if m and "___" not in t:                                     # "Circle the time: 2 o'clock or half past 2?" (Tim, 4 Dec)
        o = _opts(m.group(2))
        # a list with "or", or a comma list ("Circle the greatest: 0.6, 0.06, 0.66.", "Circle the greater number: 17, 13.";
        # Tim's feedback #6, 18 Dec: the slide showed the numbers as one line of text, nothing to circle)
        if o and (re.search(r"\bor\b", m.group(2)) or "," in m.group(2)): return esc(m.group(1)) + ".", _boxes(o)
    if re.match(r"which\b", t, re.I) and not _HOW.search(t) and "___" not in t:
        m = re.match(r"^(Which\b[^:?]*?)\s*:\s*(.+?)\?$", t) or re.match(r"^(Which\b[^:?]*?),\s*(.+\bor\b.+?)\?$", t)
        if m:
            q, o = esc(m.group(1)) + "? Circle.", _opts(m.group(2))
            if has_pic or not o: return (q if o or has_pic else esc(t) + " Write it: ___"), ""
            return q, _boxes(o)
        return esc(t) + (" Circle." if has_pic else " Write it: ___"), ""
    return esc(t), ""


def which_prompt(prompt, has_pic, has_work):
    """an I Do / We Do / exit prompt "Which ...?" with a picture and nothing to write: add "Circle." (Tim, 4 Dec)."""
    if has_pic and not has_work and re.match(r"which\b", prompt, re.I) and not _HOW.search(prompt) and "?" in prompt:
        return prompt + " Circle."
    return prompt

def bar(label, title, sec):
    return f'<div class="bar" style="background:{SEC[sec]}"><span>{esc(label)}</span><small>{esc(title)}</small></div>'

# ---------- stacked fractions (teacher rule: never "4/6"; numerator over a bar over denominator, same size as the text)
VULGAR = {"½": (1, 2), "⅓": (1, 3), "⅔": (2, 3), "¼": (1, 4), "¾": (3, 4), "⅕": (1, 5), "⅖": (2, 5), "⅗": (3, 5), "⅘": (4, 5),
          "⅙": (1, 6), "⅚": (5, 6), "⅐": (1, 7), "⅛": (1, 8), "⅜": (3, 8), "⅝": (5, 8), "⅞": (7, 8), "⅑": (1, 9), "⅒": (1, 10)}
FRAC_RE = re.compile(r"(?<![\w/.:\-])(?:(\d+)\s+)?(\d+)\s*/\s*(\d{1,3}(?:,\d{3})+|\d+)(?![\w/])|([" + "".join(VULGAR) + r"])")  # 1/1,000: the comma stays in the denominator
FRAC_CSS = (".sfrac{display:inline-block;vertical-align:middle;text-align:center;line-height:1.05;margin:0 .08em}"
            ".sfrac>.fn,.sfrac>.fd{display:block;padding:0 .12em}.sfrac>.fd{border-top:.07em solid currentColor}"
            ".sfrac.fbox>.fn,.sfrac.fbox>.fd{padding:.06em .1em}.mixw{margin-right:.06em}")


def frac_html(n, d, whole=None):
    w = f'<span class="mixw">{whole}</span>' if whole else ""
    return f'{w}<span class="sfrac"><span class="fn">{n}</span><span class="fd">{d}</span></span>'


SVG_FRAC = re.compile(r'<text\b([^>]*)>\s*(?:(\d+)\s+)?(\d+)\s*/\s*(\d+)\s*</text>')


def _attr(attrs, name, default=None):
    m = re.search(r'\b' + name + r'="([^"]*)"', attrs)
    return m.group(1) if m else default


def svg_fracs(svg):
    """Fraction labels drawn in a picture ("<text>3/4</text>", "<text>1 1/4</text>") become stacked fractions: the
    numerator above a short bar, the denominator below, centred where the label was. Only a <text> whose whole content
    is a fraction (or a mixed number) is changed, and only when it has plain numeric x and y."""
    def one(m):
        attrs, whole, n, d = m.groups()
        try:
            x, y = float(_attr(attrs, 'x')), float(_attr(attrs, 'y'))
            fs = float(re.sub(r'[^0-9.]', '', _attr(attrs, 'font-size', '16') or '16') or 16)
        except (TypeError, ValueError):
            return m.group(0)
        anchor = _attr(attrs, 'text-anchor', 'start')
        f2 = fs * .78
        wfrac = max(len(n), len(d)) * f2 * .6 + f2 * .3
        wwhole = len(whole) * fs * .6 + fs * .2 if whole else 0
        total = wwhole + wfrac
        left = x - total / 2 if anchor == 'middle' else (x - total if anchor == 'end' else x)
        cx = left + wwhole + wfrac / 2
        base = re.sub(r'\s(?:x|y|text-anchor|font-size|dominant-baseline)="[^"]*"', '', attrs)
        out = ''
        if whole:
            out += f'<text{base} x="{left + wwhole / 2:.1f}" y="{y:.1f}" font-size="{fs:.1f}" text-anchor="middle">{whole}</text>'
        out += (f'<text{base} x="{cx:.1f}" y="{y - fs * .38:.1f}" font-size="{f2:.1f}" text-anchor="middle">{n}</text>'
                f'<line x1="{cx - wfrac / 2 + 1:.1f}" y1="{y - fs * .3:.1f}" x2="{cx + wfrac / 2 - 1:.1f}" y2="{y - fs * .3:.1f}" stroke="currentColor" stroke-width="{max(1.2, fs * .07):.1f}"/>'
                f'<text{base} x="{cx:.1f}" y="{y + fs * .48:.1f}" font-size="{f2:.1f}" text-anchor="middle">{d}</text>')
        return out
    return SVG_FRAC.sub(one, svg)


def stack_fracs(html):
    """Every "4/6", "1 1/4" and "¾" in the visible text of html becomes a stacked fraction. Tags, attributes, <svg>,
    <style>, <script>, <template> attributes and URLs are left alone (SVG pictures draw their own fractions)."""
    if not html or not (("/" in html) or any(c in html for c in VULGAR)): return html
    out, i = [], 0
    skip = re.compile(r"<(svg|style|script)\b.*?</\1>|<[^>]+>|https?://\S+", re.S | re.I)
    for m in skip.finditer(html):
        g = m.group(0)
        if g[:4].lower() == '<svg': g = svg_fracs(g)                  # fraction labels inside pictures: stacked too
        out.append(_frac_text(html[i:m.start()])); out.append(g); i = m.end()
    out.append(_frac_text(html[i:]))
    return "".join(out)


def _frac_text(t):
    def one(m):
        if m.group(4): n, d = VULGAR[m.group(4)]; return frac_html(n, d)
        return frac_html(m.group(2), m.group(3), m.group(1))
    return FRAC_RE.sub(one, t)


def frac_box(html, answer):
    """A single answer box whose answer is a fraction becomes a stacked pair: box over a bar over box."""
    a = str(answer or "").strip()
    if not re.fullmatch(r"\d+\s*/\s*\d+|[" + "".join(VULGAR) + r"]", a): return html
    if len(BOXRE.findall(html)) != 1: return html
    return BOXRE.sub(lambda m: f'<span class="sfrac fbox"><span class="fn">{m.group(0)}</span><span class="fd">{m.group(0)}</span></span>', html)


BOXRE = re.compile(r'<span class="box[^"]*"[^>]*></span>')
CALC_LINE = re.compile(r'^\s*\(?\s*[\d.,]+(?:\s*[+−\-×÷x]\s*\(?[\d.,]+\)?)+\s*=\s*□\s*$')


def is_calc(item, text_key="q"):
    """A bare calculation ("57 + 26 = [ ]", "8 × 7 = [ ]"): no picture, one answer box at the end. calc=True forces it,
    calc=False turns it off (Tim, 24 Nov, Q3: these cells are grid paper with the problem across the top, option A)."""
    if item.get("calc") is not None: return bool(item["calc"])
    h = item.get(text_key, "") if text_key else item.get("prompt", "") + " " + item.get("work", "")
    if "<svg" in h or "<img" in h or item.get("img") or item.get("svg") or "drawbox" in h: return False
    if len(BOXRE.findall(h)) != 1: return False
    t = H.unescape(re.sub(r"<[^>]+>", " ", BOXRE.sub(" □ ", h))).replace("\xa0", " ")
    return bool(CALC_LINE.match(re.sub(r"\s+", " ", t)))


def calc_text(item, text_key="q"):
    """The printed problem of a bare calculation without its answer box: "57 + 26 =" (HTML, inline tags kept)."""
    h = item.get(text_key, "") if text_key else item.get("prompt", "") + " " + item.get("work", "")
    h = BOXRE.sub("", h)
    h = re.sub(r"</?(p|div|span)\b[^>]*>", " ", h)
    return re.sub(r"\s+", " ", h).strip()


def warm4(L):
    """The warm-up as 4 boxes, easy to hard (Tim, 24 Nov, Q1, Q2, Q11): L["warm4"] if the lesson has it, else made from
    the old warm rows (row 1 ★, row 2 ★, row 3 ★★, row 4 ★★), so every lesson shows the new layout."""
    out = []
    if L.get("warm4"):
        for w in L["warm4"][:4]: out.append(dict(w))
    else:
        rows, doms = L.get("warm", []), L.get("warm_domains", [])
        for i, r in enumerate(rows[:4]):
            side = r.get("low" if i < 2 else "high") or r.get("low") or r.get("high")
            w = dict(side); w.setdefault("strand", doms[i] if i < len(doms) else "")
            out.append(w)
    for w in out:
        w.setdefault("slide", plain(w.get("q", ""))); w.setdefault("a", ""); w.setdefault("strand", "")
        w["calc"] = is_calc(w)
    return out


# warm-up slide: 2 x 2 big boxes (the player's .wcell keeps its picking; these rules only size the 4-box grid)
W4_CSS = ('<style>.w4grid{display:grid;grid-template-columns:1fr 1fr;gap:18px 24px;margin-top:16px}'
          '.w4grid .wcell{position:relative;height:340px;flex-direction:column;justify-content:center;gap:12px;padding:20px 26px}'
          '.w4grid .wcell.span2{grid-column:1 / 3}.w4grid .wcell .badge{position:absolute;left:16px;top:16px}'
          '.w4grid .wtag{position:absolute;right:18px;top:14px;font:400 22px Lexend;color:#8a6a4a}'
          '.w4grid .wtxt{flex:none;font-size:42px;text-align:center;margin:0 40px}.w4grid .wcalc .wtxt{font-size:72px;font-weight:700}'
          '.w4grid .wvis svg,.w4grid .wvis img{max-height:170px;max-width:640px}'
          + WSIDE_CSS +
          '.w4ans .acell{height:340px}.w4ans .avis svg,.w4ans .avis img{max-height:120px;max-width:520px}</style>')


# ---------- teacher wording (Tim, 24 Nov, Q9): the student-facing line first, then Say, Do, Watch for, ELL / Tier 2,
# one short line each. Built from the problem's Guide D note (lessons._gd) and its old notes.
def guide_parts(g):
    """{heading: text} from a Guide D note (<h4>Heading</h4><p>..</p> or <ol><li>..</li></ol>)."""
    out = {}
    for m in re.finditer(r"<h4[^>]*>(.*?)</h4>\s*(.*?)(?=<h4|<details|$)", g or "", re.S):
        body = m.group(2)
        items = re.findall(r"<li>(.*?)</li>", body, re.S)
        txt = " ".join(f"{k + 1}. {plain(x)}" for k, x in enumerate(items)) if items else plain(body)
        out[plain(m.group(1))] = re.sub(r"\s+", " ", txt).strip()
    return out


def _short(t, n=170):
    t = re.sub(r"\s+", " ", t or "").strip()
    if len(t) <= n: return t
    cut = t[:n].rsplit(" ", 1)[0]
    return cut.rstrip(",;:") + " ..."


def notes_text(intro="", say="", do="", watch="", ell="", tier2=""):
    lines = []
    if intro: lines.append(f"STUDENTS: {_short(intro, 200)}")
    if say: lines.append(f"SAY: {_short(say)}")
    if do: lines.append(f"DO: {_short(do, 220)}")
    if watch: lines.append(f"WATCH FOR: {_short(watch)}")
    acc = " | ".join(x for x in (f"ELL: {_short(ell, 110)}" if ell else "", f"Tier 2: {_short(tier2, 110)}" if tier2 else "") if x)
    if acc: lines.append(f"ELL / TIER 2: {acc}")
    return "\n".join(lines)


def student_line(p):
    """The student-facing line of a problem note: _gd(intro=...) ("In this problem we ...")."""
    return guide_parts(p.get("guide", "")).get("Introduce", "")


def teacher_notes(p, fallback=""):
    """Slide notes for one problem in Tim's order: student line, Say, Do, Watch for, ELL / Tier 2."""
    g = guide_parts(p.get("guide", ""))
    do = g.get("How to do it") or p.get("notes", "") or fallback
    say = g.get("Teacher words") or g.get("Tell students") or g.get("Students say", "")
    return notes_text(g.get("Introduce", ""), say, do, g.get("Watch for", ""), g.get("ELL access", ""), g.get("Tier 2-3 access") or g.get("Tier 2 access", ""))  # label renamed 29 Nov


def key_words(L):
    """The Learn words with their Arabic and an English-letter transliteration (Tim, Q10: key words only, never
    sentences): [{"w", "m", "ar", "tr"}]; ar and tr are "" when the word bank has no Arabic for the word."""
    try:
        import wordbank as WB
    except Exception:
        WB = None
    out = []
    for w, m in L["intro"]["vocab"]:
        ar = tr = ""
        if WB:
            # exact lookup on the whole chip; the meaning and L["senses"] pick the sense of a word with two meanings
            # ("left": direction or remaining); "left (direction)" picks it in the chip and shows as "left"
            try:
                r = WB.resolve(w, m, L.get("senses"))
                if r: ar, tr = r
                w = WB.label(w)
            except Exception: pass
        out.append({"w": w, "m": m, "ar": ar, "tr": tr})
    return out


SBOX = ('<span class="sbox" style="display:inline-block;width:1.5em;height:1em;border:3px solid #111;border-radius:4px;'
        'vertical-align:middle;margin:0 .12em;background:#fff"></span>')


def _wk(p):
    """a problem's work HTML ("" when work=True, the multi-step flag)."""
    w = p.get("work", "")
    return w if isinstance(w, str) else ""


# slide choices (CPV fix, Tim, 4 Dec): word and letter boxes like the sheet's, and numbers to circle with even gaps
CHOICE_CSS = (".spick{display:inline-block;border:3px solid #9aa3ad;border-radius:14px;padding:.02em .4em;margin:.1em .22em;"
              "line-height:1.25;background:#fff;white-space:nowrap}"
              ".sch{display:inline-block;border:3px solid #9aa3ad;border-radius:14px;padding:.02em .3em;margin:.1em .22em;"
              "line-height:1.25;background:#fff;white-space:nowrap}"
              ".frame:has(.sch),.frame:has(.spick){white-space:nowrap}")   # the choices stay on one line, side by side
def num_of(answer):
    """the number of an answer ("268", "1,000", "268 (2 hundreds)"), or None (two numbers, a fraction, a sum...)."""
    m = re.match(r"\s*(\d{1,3}(?:,\d{3})+|\d+)\b(?!\s*[/.:]\d|,\s*\d|\s+(?:and|or)\b|\s*[-+×÷=<>])", H.unescape(answer or ""))
    return m.group(1) if m else None


def mark_inline(it):
    """A picture students write the answer in (svg data-write: its own answer boxes, e.g. a fraction's top and bottom
    boxes) with no answer space in the words: the picture is the answer place, so the paper prints no second answer box
    (inline_answer; Tim, 5 Dec, night). lessons/paper/paper.js reads it."""
    svg, work = it.get("svg") or "", it.get("work") or ""
    if 'data-write="1"' in svg and not re.search(r'class="box|_{3,}|\{B\}|class="(pick|ch)"', work) and not it.get("choices"):
        it["inline_answer"] = True
    return it


def exit_paper(L, slug):
    """The lesson's Exit ticket as an awsaj-paper/1 file (handoff/assessment-player/PAPER_ITEM_FORMAT.md), so the part bar
    can open it as a paper deck (coordinator, 4 Dec). Key-only fields: answer, paper_answer, answer_full."""
    items = []
    for n, p in enumerate(L.get("exit", []), 1):
        w = _wk(p); g = guide_parts(p.get("guide", ""))
        pic = whole_svg(p, w)
        work = strip_svgs(w) if p.get("svg") or outer_svg(w) else w
        one = len(re.findall(r'class="box|_{3,}|\{B\}', work)) == 1 and not re.search(r'class="(pick|ch)"', work)
        num = num_of(p.get("a")) if one else None; prompt = plain(p["prompt"])
        it = {"id": f'{L["id"]}-exit-{n}', "n": n, "prompt": prompt, "kind": "number" if num else "text",
              "answer_line": plain(work), "read_aloud": f'Say: "{prompt}"' + (" Point to the picture." if pic else ""),
              "ccss": L.get("ccss", ""), "source_lesson": {"title": L.get("title", ""), "url": f"lessons/{slug}/", "problem": f"Exit {n}"},
              "answer": H.unescape(p.get("a", "")), "answer_full": H.unescape(p.get("a", ""))}
        if pic: it["svg"] = pic
        if work.strip(): it["work"] = work
        mark_inline(it)
        if num: it["boxes"] = sum(c.isdigit() for c in num)
        if p.get("img"): it["image"] = f'lessons/{slug}/img/{p["img"]}'
        t = {k2: g[k1] for k1, k2 in (("Introduce", "introduce"), ("Teacher words", "say"), ("ELL access", "ell"),
                                      ("Tier 2-3 access", "tier2"), ("If stuck", "if_stuck")) if g.get(k1)}
        if t: it["teacher"] = t
        items.append(it)
    gid = {"PK4": "PK", "Kindergarten": "K"}.get(L.get("grade"), "G" + "".join(c for c in str(L.get("grade", "")) if c.isdigit()))
    return {"format": "awsaj-paper/1",
            "paper": {"kind": "exit-ticket", "title": "Exit ticket", "subtitle": L.get("title", ""), "grade": gid, "minutes": 4,
                      "teacher": {"launch": ["Say: \"Show me what you learned today. Work alone.\""],
                                  "access": "Point, say or write: every answer counts.",
                                  "going_over": "Go over each answer with Show answer.",
                                  "next": ["A student misses a problem: use its If stuck reteach tomorrow."]}},
            "items": items}


# You Do rows show the problem itself, not only the instruction: its work line, or a small copy of its picture
# the answers slide of a mixed review day: 4 rows of the same height (a picture row has no height of its own)
YR_CSS = '<style>.ylist.rv{height:100%}.ylist.rv li{flex:1 1 0!important;min-height:0!important;font-size:38px!important;line-height:1.12!important;border-top:2px solid #e3ddd0}.ylist.rv li:first-child{border-top:0}.ylist.rv .st{display:none}.ylist.rv .q{flex:1;min-width:0}.ylist.rv .yw{font-size:1em!important;white-space:normal}.ylist.rv .jbox{--js:56px!important}.ylist.rv .sbox{height:56px!important}.ylist.rv li.ypicw .q,.ylist.rv li.ypic .q{flex-direction:row;gap:24px;justify-content:flex-start}.ylist.rv li.ypic .ymini,.ylist.rv li.ypicw .ymini{flex:1 0 250px;height:100%;margin:0}.ylist.rv li.ypic .yq,.ylist.rv li.ypicw .yq{flex:0 1 auto;text-align:left}.ylist.rv li .ymini svg,.ylist.rv li .ymini img{height:calc(100cqh - 12px)!important;max-width:100%!important}.ylist.rv .a{font-size:42px!important;width:400px!important;line-height:1.1!important}</style>'
YD_CSS = ("<style>.ylist .yw{margin-left:.7em;color:#222;white-space:nowrap;font-size:1.45em}.ylist .ymini{display:inline-flex;align-items:center;margin-left:.7em;vertical-align:middle}"
          ".ylist .ymini svg,.ylist .ymini img{height:3.2em;width:auto;max-width:16em}.ylist .yw .sbox{height:.9em}"
          # a row with a picture (coordinator, 4 Dec): the prompt, then the picture (with its number choices) centered under it,
          # as tall as the row allows; the row is a size container, so the picture takes the row's height (cqh) less the prompt
          ".ylist li.ypic{container-type:size}.ylist li.ypic .q{flex:1;align-self:stretch;display:flex;flex-direction:column;align-items:center;justify-content:center;min-width:0}"
          ".ylist li.ypic .ymini{margin:.1em 0 0;flex:1;min-height:0;display:flex;align-items:center;justify-content:center;width:100%}"
          ".ylist li.ypic .ymini svg,.ylist li.ypic .ymini img{height:calc(100cqh - 2.1em);max-height:none;width:auto;max-width:100%}"
          # a wide picture (wider than 3 x its height) stays beside the prompt and takes the row's height
          ".ylist li.ypicw{container-type:size}.ylist li.ypicw .q{flex:1;align-self:stretch;display:flex;align-items:center;min-width:0}"
          ".ylist li.ypicw .ymini{flex:1;min-width:0;height:100%;display:flex;align-items:center;justify-content:center}"
          ".ylist li.ypicw .ymini svg,.ylist li.ypicw .ymini img{height:calc(100cqh - .4em);width:auto;max-width:100%}</style>")


def slide(sec, inner, notes="", answer=""):
    # a fraction with an answer space ("___/4", "3/___", "___/___"): stacked, with the box as numerator or denominator
    def _fb(m):
        n, d = m.group(1), m.group(2)
        return frac_html(SBOX if n.startswith('_') else n, SBOX if d.startswith('_') else d)
    inner = re.sub(r"(?<![\w/])(_{3,}|\d+|\u27e6!?[\d,.:]+\u27e7)\s*/\s*(_{3,}|\d{1,3}(?:,\d{3})+(?![\d,])|\d+|\u27e6!?[\d,.:]+\u27e7)(?![\w/])",
                   lambda m: _fb(m) if '_' in m.group(0) or '\u27e6' in m.group(0) else m.group(0), inner)
    # answer spaces ("___") show as landscape boxes, like the sheet (Tim, Q4 change: width 1.5 x height)
    inner = re.sub(r"(?<![\w>])_{3,}(?![\w])", SBOX, inner) if "<style>" not in inner else re.sub(
        r"(<style>.*?</style>)|_{3,}", lambda m: m.group(1) or SBOX, inner, flags=re.S)
    # "___, ___" at the start of the work line: the first space is a box too, not a line beside boxes (23 Dec)
    inner = re.sub(r'(<div class="frame">)_{3,}(?=, *(?:<span class="sbox"|_{3,}))', lambda m: m.group(1) + SBOX, inner)
    dec = bool(re.search(r"\d\.\d", re.sub(r"<[^>]+>", " ", re.sub(r"<svg\b.*?</svg>|<style\b.*?</style>", " ", inner, flags=re.S))))
    inner = MARK_RE.sub(lambda m: jbox(m.group(2), key=bool(m.group(1)), dec=dec), inner)
    if 'class="jbox"' in inner: inner = f"<style>{JBOX_CSS}</style>" + inner
    if 'class="jbox"' in inner or 'class="sbox"' in inner:     # a line with answer boxes never wraps (fill shrinks it to fit)
        inner = "<style>.frame:has(.jbox),.frame:has(.sbox),.ctxt:has(.jbox),.wtxt:has(.jbox){white-space:nowrap}</style>" + inner
    try:                                      # given decimals: a bold point (Tim, 4 Dec), the chart point bigger
        import answer_boxes as _AB
        inner = _AB.given_points(inner)
        if 'class="gdp"' in inner: inner = "<style>b.gdp{display:inline;font-weight:700;font-size:1.45em;line-height:0;margin:0 -.055em}</style>" + inner
    except (ImportError, AttributeError):
        pass
    # the card goes when every number of the answer is in a joined box of the slide (the boxes then show it)
    nums = re.findall(r"\d[\d,]*(?:\.\d+)?", str(answer or ""))
    inbox = bool(nums) and all(f'data-an="{x}"' in inner for x in nums) and not re.search(r"[A-Za-z]{3,}", str(answer or ""))
    a = f'<div class="answer{" inbox" if inbox else ""}" hidden>Answer: {esc(answer)}</div>' if answer else ""
    inner, a = stack_fracs(inner), stack_fracs(a)
    if "sfrac" in inner + a: inner = f"<style>{FRAC_CSS}</style>" + inner
    if 'class="sch"' in inner or 'class="spick"' in inner: inner = f"<style>{CHOICE_CSS}</style>" + inner
    notes = stack_fracs(H.escape(H.unescape(notes or ""), quote=False))          # notes are HTML now: fractions stacked there too
    return dict(html=f'<section data-sec="{sec}">{inner}{a}</section>', notes=notes, has_answer=bool(answer))

def enrich_badge(L):
    """L['enrichment'] (True, or the reason as text): a small ENRICHMENT badge on the title slide. Tim, 27 Nov 2026:
    a lesson beyond the K-5 CCSS stays published but is off the grade's calendar and unit tests; the site lists it
    under "Enrichment (beyond CCSS)" (patch_site_enrich.py)."""
    e = L.get("enrichment")
    if not e: return ""
    why = e if isinstance(e, str) else "Beyond CCSS: not on the grade's calendar or unit assessments."
    return (f'<div class="enrbadge" title="{esc(why)}" style="position:absolute;top:26px;right:30px;font:700 20px/1 system-ui,sans-serif;'
            f'letter-spacing:.08em;color:#5B2A86;background:#EFE6F8;border:2px solid #C6A9E3;border-radius:8px;padding:8px 14px">'
            f'ENRICHMENT · BEYOND CCSS</div>')


def aval_eq(w):
    """"= " before a warm-up answer: only for a number, or when the card itself ends with "= box" (never "= <" or "= yes")."""
    a = str(w["a"]).strip()
    if not re.match(r"[<>=A-Za-z]", a): return "= "
    return "= " if re.search(r"=\s*(?:___|\{B\}|$)", str(w["slide"]).strip()) and not re.match(r"[<>=]|yes\b|no\b", a, re.I) else ""


def pbody(p):
    if p.get("lc_body"): return p["lc_body"]          # a challenge problem (lesson_challenge/build.py) has its slide ready
    v = visual(p, "pvis") if (p.get("img") or p.get("svg")) else ""
    if not v and outer_svg(_wk(p)): v = f'<div class="pvis">{outer_svg(_wk(p))}</div>'   # a picture inside the work
    work = plain(mark_choices(_wk(p)))
    lt = letters_only(_wk(p)) if v else None
    if lt:
        bv = box_letters(v, lt)
        if bv: v, work = bv, ""
    if v and more_pics(p, _wk(p)): v = v[:-len("</div>")] + more_pics(p, _wk(p)) + "</div>"   # the other pictures inside the work
    if "\u27e6" in work or "___" in work:   # a sentence with answer boxes: one clause per line (Tim, 4 Dec)
        work = re.sub(r"(\u27e7|_{3,})[ \t\u00a0]+([.,?!])", r"\1\2", work)
        work = re.sub(r"(?<!\b0)([.?!])[ \t\u00a0]+(?=[A-Z0-9\u27e6_])", r"\1\n", work)   # never inside "0. ___"
    if work.strip() == "___" and num_of(p.get("a")):
        work = "\x05"                       # replaced by the joined box below (after escaping)
    if p.get("big"):
        return f'<div class="bignum">{esc(p["big"])}</div>'
    jb = lambda t: t.replace("\x05", f"\u27e6{num_of(p.get('a'))}\u27e7")   # drawn by slide() (MARK_RE) as the joined box
    if v:
        return v + (f'<div class="frame">{jb(lines_html(work))}</div>' if work else "")
    return f'<div class="frame huge">{jb(lines_html(work))}</div>' if work else ""


def xp_slide(p, n, T, kind="youdo"):
    """the Extra Practice slide of problem p, numbered n + 1 (T: the small title in the bar)"""
    p = annotated(p); st = "★" * p.get("stars", 0) + " " if p.get("stars") and kind == "youdo" else ""
    return slide("You Do", bar("Extra Practice", T, "You Do") + f'<b class="badge pb">{n + 1}</b>' + gside(f'<div class="prompt">{esc(st)}{which_prompt(plain(p["prompt"]), bool(p.get("img") or p.get("svg") or outer_svg(_wk(p))), bool(plain(strip_svgs(_wk(p))) or p.get("big")))}</div>', fitwrap(pbody(p))),
                 teacher_notes(p, "Extra Practice sheet, problem " + str(n + 1) + ". For early finishers or another day."), p["a"])


def build(L, youdo=None, extra=None, exits=None):
    """youdo: indexes of the You Do problems on the main sheet (default all); extra: indexes of the ones on the
    Extra Practice sheet (an index of a You Do problem, or a pair (kind, index), kind 'wedo', 'youdo' or 'exit').
    Those get an "Extra Practice" section at the end, after the exit ticket, one slide each, in the order and with the
    numbers of extra.pdf. exits: indexes of the exit problems on the sheet; the exit slide shows only those."""
    global GRADE
    GRADE = L.get("grade")
    T = L["title"]; S = []
    yk = list(range(len(L["youdo"]))) if youdo is None else list(youdo)
    ys = [L["youdo"][i] for i in yk]
    # title
    S.append(slide("Title", f'<div class="titlebox{" xlong" if len(T) > 60 else " long" if len(T) > 32 else ""}" style="background:{SEC["Title"]}">{esc(T)}</div>'
                   f'<div class="ican">{L["ican"]}</div><div class="meta">{" · ".join(esc(x) for x in (L["grade"], "" if L.get("wrm", "").startswith("WRM ") else L.get("wrm", ""), L.get("ccss", "")) if x)}</div>'
                   + enrich_badge(L),
                   notes_text(L.get("student_intro") or "In this lesson we will " + L["ican"][6:].rstrip(".") + "." if L["ican"].startswith("I can ") else L.get("student_intro", ""),
                              say=f'"Today we will learn: {L["ican"]}"', do="Students repeat it (choral, then partner).")))
    def _opening():                          # warm-up, Where we are, Check, Learn (a review day has none of them)
        # warm-up (Tim, 24 Nov, Q1 and Q2): ONE set of 4 large boxes in a 2 x 2 grid, 1 and 2 easier, 3 and 4 harder.
        # A box takes a whole row only when its picture needs the width. The slide shows the same 4 as the sheet.
        W4 = warm4(L)
        def _wt(w, v):
            ins, pr = slide_text(w["slide"], bool(v))
            return f'<div class="wtxt">{ins}</div>' + (f'<div class="wtxt">{pr}</div>' if pr else "")
        cells = ""
        for i, w in enumerate(W4):
            v = warm_clock(visual(w, "wvis"))
            big = " wcalc" if w.get("calc") else ""
            span = " span2" if w.get("full") else ""
            cells += warm_side(f'<div class="wcell{big}{span}"><b class="badge">{i + 1}</b><span class="wtag">{esc(w.get("strand", ""))}</span>'
                               f'{fill_blanks(_wt(w, v), w)}{v}{slide_box_below(_wt(w, v), w, strict=True)}</div>')
        S.append(slide("Warm-up", W4_CSS + bar("Warm-up", T, "Warm-up") + f'<div class="w4grid">{cells}</div>',
                       notes_text(intro=f"In this warm-up we will practice {len(W4)} problems from earlier lessons.",
                                  do=("Students do box 1, then try box 2." if len(W4) <= 2 else "Students do all 4 boxes on page 1: 1 and 2 first, then 3 and 4. 4 minutes."),
                                  watch="Anyone stuck on box 1 or 2: work it with them on the board.")))
        acells = "".join(f'<div class="acell"><b class="badge">{i + 1}</b><div class="atxt">{fill_blanks(" ".join(x for x in slide_text(w["slide"], bool(visual(w, "avis"))) if x), w, key=True)}'
                         f'{slide_box_below(" ".join(x for x in slide_text(w["slide"], bool(visual(w, "avis"))) if x), w, key=True, strict=True)}</div>'
                         f'{warm_clock(visual(w, "avis"))}'
                         f'<div class="aval">{aval_eq(w)}{esc(w["a"])}</div></div>' for i, w in enumerate(W4))
        S.append(slide("Warm-up", W4_CSS + bar("Warm-up answers", T, "Warm-up") + f'<div class="agrid w4ans">{acells}</div>',
                       notes_text(intro="Let's check the warm-up.", do="Students check each box. Work any missed problem out in its box.")))
        # Where we are (M15, Tim): Last lesson -> Today -> Next, right after the warm-up; the same slide where_we_are.py adds to
        # published lessons (where_we_are_html.py). Its entry has 'ww': the Guide's note for render_site's guideSlides.
        import where_we_are_html as WW
        _I = L.get("intro") or {}
        S.append(WW.for_render(L, visual({k: _I[k] for k in ("img", "svg") if _I.get(k)}, "lvis"), SEC["Title"]))
        # check + answers
        def check_cells(show):
            out = ""
            for i, p in enumerate(L["prereq"]):
                v = visual(p, "cvis")
                ins, pr = slide_text(p["slide"], bool(v))
                txt = (f'<div class="ctxt {"" if v else "huge"}">{ins}</div>' if not pr else
                       f'<div class="ctxt">{ins}</div><div class="ctxt huge" style="margin-top:{"30" if v else "150"}px">{pr}</div>')
                # Tim, 4 Dec: Check problems are numbered on from the warm-up (5, 6, 7), so choices can be lettered A, B, C
                out += (f'<div class="ccell"><b class="badge">{len(W4) + 1 + i}</b>'
                        f'{fill_blanks(txt, p, key=show)}{v}{slide_box_below(txt, p, key=show)}'
                        f'{f"<div class=aval>{esc(p[chr(97)])}</div>" if show else ""}</div>')
            return out
        S.append(slide("Check", bar("Check: what do I already know?", T, "Check") + f'<div class="cgrid">{check_cells(False)}</div>',
                       notes_text("Let's see what we already know.", do=f"Students answer the {len(L['prereq'])} checks on page 1. Note anyone who misses one.")))
        S.append(slide("Check", bar("Check answers", T, "Check") + f'<div class="cgrid">{check_cells(True)}</div>', notes_text(do="Students check their answers.")))
        # learn
        I = L["intro"]
        # vpics (rewrite-wordprob, Tim 6 Dec): a small picture FIRST, then the word, for lessons that give one per word
        vp = I.get("vpics") or {}
        chips = "".join(f'<div class="chip">'
                        + (f'<span class="vpic" style="display:inline-block;vertical-align:middle;width:96px;height:58px;margin-right:12px">{vp[k["w"]]}</span>' if vp.get(k["w"]) else "")
                        + f'<b>{esc(k["w"])}</b> = {esc(k["m"])}'
                        + (f'<div class="arw"><span lang="ar" dir="rtl">{esc(k["ar"])}</span> <i>({esc(k["tr"])})</i></div>' if k["ar"] else "")
                        + '</div>' for k in key_words(L))
        chips = ('<style>.chip .arw{margin:6px 0 0 4px;font-size:30px;color:#1E6F66}.chip .arw span{font-family:"Noto Naskh Arabic","Geeza Pro",'
                 '"Segoe UI","DejaVu Sans",sans-serif;font-size:34px}.chip .arw i{font-size:24px;color:#555}</style>' + chips)
        # the key words and the picture are two blocks, so the player's picture rule sizes the picture on its own (job 1d-2, M8)
        S.append(slide("Learn", bar("Let's learn", T, "Learn") +
                       f'<div class="learn lsplit"><div class="chips">{chips}</div></div>{visual({k: I[k] for k in ("img", "svg") if I.get(k)}, "lvis")}'
                       f'<div class="rule">Rule: {I["rule"]}</div><div class="say">Say it: “{esc(I["stem"])}”</div>',
                       notes_text(L.get("student_intro", ""), say="Say each word; students repeat. Then the Arabic word, if it helps.",
                                  do="Point to the picture as you say the rule.")))
    rv = bool(L.get("review"))              # a mixed review day (defs/_mixed_review.py): problems 1 to 4 together, 5 to 8 alone
    y0 = len(L["wedo"]) if rv else 0        # its You Do numbers go on from the We Do
    if not rv: _opening()
    # problems
    def prob(sec, n, p, stars=0):
        p = annotated(p)                      # number answers print as joined digit boxes, like the paper
        st = "★" * stars + " " if stars else ""
        body = pbody(p)
        pr = which_prompt(plain(p["prompt"]), bool(p.get("img") or p.get("svg") or outer_svg(_wk(p))), bool(plain(strip_svgs(_wk(p))) or p.get("big")))
        return slide(sec, bar(sec, T, sec) + f'<b class="badge pb">{n}</b>' + gside(f'<div class="prompt">{esc(st)}{pr}</div>', fitwrap(body)),
                     teacher_notes(p), p["a"])
    for i, p in enumerate(L["ido"]): S.append(prob("I Do", i + 1, p))
    for i, p in enumerate(L["wedo"]):
        S.append(prob("We Do", i + 1, p))
        if i == 0 and p.get("talk"):          # Talk first (Tim, 25 Dec): two students' answers under the problem
            import talk_first; S[-1]["html"] = talk_first.section(S[-1]["html"], p["talk"]["slug"], p["talk"])
    def yrow(p):                            # the problem itself after the instruction (Tim, 4 Dec)
        if p.get("lc_body"): return ""
        if p.get("big"): return f'<span class="yw">{esc(p["big"])}</span>'
        w = lines_html(plain(mark_choices(_wk(p)))).replace("<br>", " &nbsp; ")
        if w: return f'<span class="yw">{w}</span>'
        v = visual(p, "ymini") if (p.get("img") or p.get("svg")) else ""     # the first picture only: the row shows the answer
        if not v and outer_svg(_wk(p)): v = f'<div class="ymini">{outer_svg(_wk(p))}</div>'
        return v.replace('<div class="ymini">', '<span class="ymini">').replace("</div>", "</span>") if v.endswith("</div>") else v
    def _yc(r):                             # a picture row: tall pictures go under the prompt, wide ones beside it
        if 'class="ymini"' not in r: return ""
        m = re.search(r'viewBox="[-0-9.]+ [-0-9.]+ ([0-9.]+) ([0-9.]+)"', r)
        wide = m and float(m.group(1)) > 3 * float(m.group(2))
        return ' class="ypicw"' if wide else ' class="ypic"'
    items = "".join(f'<li{_yc(r)}><b class="badge">{i+1}</b><span class="st">{"★"*p["stars"]}</span><span class="q">{plain(p["prompt"])}{r}</span></li>' for i, p in enumerate(ys) for r in [yrow(p)])
    # one big copy of each You Do problem, for the player's pop-up (click a problem on the presentation)
    ys = [annotated(p) for p in ys]           # the pop-ups show the joined boxes too
    pops = "".join(f'<template class="ypop"><b class="badge pb">{i+1}</b><div class="prompt"><span class="st">{"★"*p["stars"]}</span> {plain(p["prompt"])}</div>{pbody(p)}</template>'
                   for i, p in enumerate(ys))
    # one You Do problem per slide, large and centered with its picture (Tim, 4 Dec, Simplify item 7); the first one's notes
    # carry the start line ("Turn to page 3 ..."; render_site writes the real page)
    for i, p in enumerate(ys):
        st = "★" * p.get("stars", 0) + " " if p.get("stars") and not rv else ""
        pr = which_prompt(plain(p["prompt"]), bool(p.get("img") or p.get("svg") or outer_svg(_wk(p))), bool(plain(strip_svgs(_wk(p))) or p.get("big")))
        nt = teacher_notes(p)
        if i == 0 and rv: nt = notes_text(f"Now you try {y0 + 1} to {y0 + len(ys)} on your own.", do="Walk around. Help with the first step only.") + "\n" + nt
        elif i == 0: nt = notes_text("Now you try. Turn to page 3. Start at ★. Go as far as you can.", do="Check every student's first ★ problem within 2 minutes.") + "\n" + nt
        S.append(slide("You Do", bar("You Do", T, "You Do") + f'<b class="badge pb">{y0 + i + 1}</b>' + gside(f'<div class="prompt">{esc(st)}{pr}</div>', pbody(p)), nt, p["a"]))
    items = "".join(f'<li{_yc(r)}><b class="badge">{y0+i+1}</b><span class="st">{"" if rv else "★"*p["stars"]}</span><span class="q">{plain(p["prompt"])}{r}</span><span class="a">{esc(p.get("lc_row") or p["a"])}</span></li>' for i, p in enumerate(ys) for r in [yrow(p)])
    S.append(slide("You Do", bar("You Do answers", T, "You Do") + YD_CSS + (YR_CSS if rv else "") + f'<ol class="ylist ans{" rv" if rv else ""}">{items}</ol>', notes_text(do="Students mark their own work with a colored pen.")))
    if rv: return S                         # no exit ticket and no Extra Practice on a review day
    def exit_body(p):                       # the exit slide shows the picture (img, svg, or a picture in the work) and the lines
        p = annotated(p)
        v = visual(p, "evis") if (p.get("img") or p.get("svg")) else ""
        o = outer_svg(_wk(p)) if not v else None
        if o: v = f'<div class="evis">{o}</div>'
        if v and more_pics(p, _wk(p)): v = v[:-len("</div>")] + more_pics(p, _wk(p)) + "</div>"
        work = plain(mark_choices(_wk(p)))
        return v + (f'<div class="frame">{lines_html(work)}</div>' if work else "")
    ex = ""; xs = [L["exit"][i] for i in (range(len(L["exit"])) if exits is None else exits)]
    for i, p in enumerate(xs):
        ex += f'<div class="ecell"><b class="badge">{i+1}</b><div class="etxt">{which_prompt(plain(p["prompt"]), bool(p.get("img") or p.get("svg") or outer_svg(_wk(p))), bool(plain(strip_svgs(_wk(p)))))}</div>{exit_body(p)}</div>'
    S.append(slide("Exit", bar("Exit ticket", T, "Exit") + f'<div class="egrid">{ex}</div><div class="tick">Then check: ☐ I can do this. &nbsp; ☐ I need more practice.</div>',
                   notes_text("Show me what you learned today.", do="Students work alone. ANSWERS: " + " | ".join(p["a"] for p in xs)),
                   " | ".join(p["a"] for p in xs)))
    # Extra Practice: the You Do problems that did not fit on the sheet (they are on extra.pdf), one slide each
    for n, x in enumerate(extra or []):
        kind, i = ("youdo", x) if isinstance(x, int) else x
        S.append(xp_slide(L[kind][i], n, T, kind))
    return S

TEMPLATE = open(os.path.join(B, "deck_template.html"), encoding="utf-8").read()

def render(L):
    S = build(L)
    page = (TEMPLATE.replace("/*FONTS*/", font_faces() + FRAC_CSS)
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
