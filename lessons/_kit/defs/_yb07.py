"""Shared helpers for year batch yb07 (G1 Odd and even numbers; G2 Break apart numbers to 1,000, Breaking apart in different ways,
Find 1, 10 or 100 more or less, Number line to 1,000, Roman numerals to 12; G3 Correspondence problems; and the
upgraded G2 Odd and even numbers, Reasoning about multiplication, The 4 times-table).
Not a lesson (name starts with _). Big, simple, uncluttered pictures for SPED / ELL students."""
from model_colors import PV as _PV, PV_TINT as _PVT, DEC as _DEC, DEC_TINT as _DECT  # one scheme with the tools
import svg
from lessons import BOX, SBOX, _gd
from defs._cc_b1 import w4, fr, frs, big, choices, vis, W, cstack, pv_table, b10  # noqa: F401
from defs._g2_numberline import nl  # noqa: F401

_F = 'font-family="Andika, sans-serif"'
INK = "#222"
RED, BLUE, GRN, YEL, ORG = "#e04a3a", "#2f86d6", "#3aa05a", "#f2c300", "#f08a24"
TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'
OE = '<p class="frame"><span class="pick">odd</span> <span class="pick">even</span></p>'


def ns(n, k=3, given=None):
    """number sentence n = ___ + ___ + ___ (given = {index: value} fills some parts)."""
    given = given or {}
    parts = [str(given[i]) if i in given else BOX for i in range(k)]
    return fr(f'{n} = ' + ' + '.join(parts))


def PV(n, show="hidden"):
    return {"k": "pvchart", "digits": n, "show": show}


def NLT(a, b, step, labels="ends", marks=None, jumps=None, answer=None):
    d = {"k": "numberline", "from": a, "to": b, "step": step, "labels": labels}
    if marks: d["marks"] = marks
    if jumps: d["jumps"] = jumps
    if answer is not None: d["answer"] = answer
    return d


def warm_guide(tier2):
    return _gd(intro="In this warm-up we practice 4 skills from before.",
               steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
               point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
               tier2=tier2)


def label(pic, text, fs=22):
    """a picture with a short label under it."""
    import re
    w = float(re.search(r'width="([\d.]+)"', pic).group(1))
    lab = svg._svg(round(max(w, len(text) * fs * 0.55)), fs + 10,
                   f'<text x="{max(w, len(text) * fs * 0.55) / 2:.0f}" y="{fs + 2}" {_F} font-size="{fs}" text-anchor="middle">{text}</text>')
    return cstack(pic, lab, gap=6)


# ---------------------------------------------------------------- place value
def hto_chart(h, t, o, cw=110, ch=124, r=14, blank=False):
    """a big hundreds / tens / ones chart with place value counters (100, 10, 1), up to 9 in a column (3 x 3)."""
    cols = [("Hundreds", h, "H", "100"), ("Tens", t, "T", "10"), ("Ones", o, "O", "1")]
    body = ""
    for i, (head, n, col, lab) in enumerate(cols):
        x = 4 + i * cw
        body += (f'<rect x="{x}" y="4" width="{cw}" height="36" fill="{_PVT[col]}" stroke="{INK}" stroke-width="2"/>'
                 f'<text x="{x + cw / 2}" y="29" {_F} font-size="19" font-weight="700" text-anchor="middle">{head}</text>'
                 f'<rect x="{x}" y="40" width="{cw}" height="{ch}" fill="white" stroke="{INK}" stroke-width="2"/>')
        if blank:
            continue
        for j in range(n):
            cx = x + cw / 2 + (j % 3 - 1) * (2 * r + 6)
            cy = 40 + 8 + r + (j // 3) * (2 * r + 8)
            body += (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{_PV[col]}" stroke="{INK}" stroke-width="1.6"/>'
                     f'<text x="{cx}" y="{cy + 5}" {_F} font-size="{12 if lab == "100" else 13}" font-weight="700" fill="{"#222" if col == "T" else "white"}" text-anchor="middle">{lab}</text>')
    return svg._svg(8 + 3 * cw, 44 + ch, body)


def pw(whole, parts, r=34, fs=24):
    """part-whole model: the whole on top, 2 to 4 parts below (None = empty circle to write in)."""
    n = len(parts)
    gap = 22
    Wd = n * 2 * r + (n - 1) * gap + 8
    cx0 = Wd / 2
    top = 4 + r
    by = top + 2 * r + 40
    body = ""
    xs = [4 + r + i * (2 * r + gap) for i in range(n)]
    for x in xs:
        body += f'<line x1="{cx0}" y1="{top + r * .8}" x2="{x}" y2="{by - r * .8}" stroke="{INK}" stroke-width="2.4"/>'
    def circ(x, y, v):
        s = f'<circle cx="{x}" cy="{y}" r="{r}" fill="white" stroke="{INK}" stroke-width="2.6"/>'
        if v is not None:
            s += f'<text x="{x}" y="{y + fs * .36}" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{v}</text>'
        return s
    body += circ(cx0, top, whole)
    for x, v in zip(xs, parts):
        body += circ(x, by, v)
    out = svg._svg(round(Wd), round(by + r + 4), body)
    return W(out) if (whole is None or None in parts) else out


# ---------------------------------------------------------------- odd and even
def pairs(n, r=15, gap=8, color=BLUE, left_color=RED, per_row=None, ring=True):
    """n counters in pairs (2 in a column), left to right; a lone counter at the end is red and has no partner.
    ring=True draws a loop around each pair."""
    k = n // 2
    cw = 2 * r + gap + 10
    body = ""
    cols = k + (n % 2)
    per_row = per_row or (cols if cols <= 5 else (cols + 1) // 2)
    for i in range(k + (n % 2)):
        x = 6 + (i % per_row) * cw + r + 4
        y0 = 6 + (i // per_row) * (4 * r + 3 * gap + 16) + r + 4
        if i < k:
            if ring:
                body += (f'<rect x="{x - r - 4}" y="{y0 - r - 4}" width="{2 * r + 8}" height="{4 * r + gap + 8}" rx="{r + 4}" '
                         f'fill="none" stroke="#888" stroke-width="2" stroke-dasharray="5 4"/>')
            body += (f'<circle cx="{x}" cy="{y0}" r="{r}" fill="{color}" stroke="{INK}" stroke-width="1.6"/>'
                     f'<circle cx="{x}" cy="{y0 + 2 * r + gap}" r="{r}" fill="{color}" stroke="{INK}" stroke-width="1.6"/>')
        else:
            body += f'<circle cx="{x}" cy="{y0}" r="{r}" fill="{left_color}" stroke="{INK}" stroke-width="1.6"/>'
    rows = (k + (n % 2) + per_row - 1) // per_row
    return svg._svg(12 + min(per_row, k + n % 2) * cw, 12 + rows * (4 * r + 3 * gap + 16) - 10, body)


def loose(n, r=15, gap=12, color=BLUE, per_row=10):
    """n counters in a plain row (not yet paired), to pair up by drawing loops."""
    body = ""
    for i in range(n):
        x = 6 + r + (i % per_row) * (2 * r + gap)
        y = 6 + r + (i // per_row) * (2 * r + gap)
        body += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" stroke="{INK}" stroke-width="1.6"/>'
    rows = (n + per_row - 1) // per_row
    cols = min(n, per_row)
    return W(svg._svg(12 + cols * (2 * r + gap) - gap, 12 + rows * (2 * r + gap) - gap, body))


# ---------------------------------------------------------------- Roman numerals
ROMAN = {1: "I", 2: "II", 3: "III", 4: "IV", 5: "V", 6: "VI", 7: "VII", 8: "VIII", 9: "IX", 10: "X", 11: "XI", 12: "XII"}


def rclock(h=None, m=0, r=110, show=True, blanks=(), hands=True):
    """a clock face with Roman numerals I to XII. blanks: hours whose numeral is a small empty box (write it in).
    hands: draw the hour and minute hands for h:m (h None = no hands)."""
    import math
    c = r + 10
    body = (f'<circle cx="{c}" cy="{c}" r="{r}" fill="white" stroke="{INK}" stroke-width="4"/>')
    for i in range(60):
        a = math.radians(i * 6)
        long = i % 5 == 0
        r1 = r - (10 if long else 5)
        body += (f'<line x1="{c + r1 * math.sin(a):.1f}" y1="{c - r1 * math.cos(a):.1f}" x2="{c + (r - 2) * math.sin(a):.1f}" '
                 f'y2="{c - (r - 2) * math.cos(a):.1f}" stroke="{INK}" stroke-width="{2.4 if long else 1}"/>')
    fs = r * 0.155
    for hh in range(1, 13):
        a = math.radians(hh * 30)
        rr = r * 0.72
        x, y = c + rr * math.sin(a), c - rr * math.cos(a)
        if hh in blanks:
            bw, bh = fs * 2.1, fs * 1.3
            body += f'<rect x="{x - bw / 2:.1f}" y="{y - bh / 2:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="3" fill="white" stroke="{INK}" stroke-width="2"/>'
        elif show:
            body += f'<text x="{x:.1f}" y="{y + fs * .36:.1f}" font-family="Georgia, serif" font-size="{fs:.0f}" font-weight="700" text-anchor="middle">{ROMAN[hh]}</text>'
    if hands and h is not None:
        am = math.radians(m * 6)
        ah = math.radians((h % 12) * 30 + m * 0.5)
        body += (f'<line x1="{c}" y1="{c}" x2="{c + r * .52 * math.sin(ah):.1f}" y2="{c - r * .52 * math.cos(ah):.1f}" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
                 f'<line x1="{c}" y1="{c}" x2="{c + r * .8 * math.sin(am):.1f}" y2="{c - r * .8 * math.cos(am):.1f}" stroke="{BLUE}" stroke-width="5" stroke-linecap="round"/>'
                 f'<circle cx="{c}" cy="{c}" r="7" fill="{INK}"/>')
    out = svg._svg(2 * c, 2 * c, svg.lift_numbers(body))
    return W(out) if blanks else out


def rcards(items, w=86, h=64, gap=14, fs=34):
    """numeral cards in a row (strings); '' = empty card to write in."""
    body = ""
    for i, t in enumerate(items):
        x = 4 + i * (w + gap)
        body += f'<rect x="{x}" y="4" width="{w}" height="{h}" rx="8" fill="{"#fff8e1" if t else "white"}" stroke="{INK}" stroke-width="2.4"/>'
        if t:
            body += f'<text x="{x + w / 2}" y="{4 + h / 2 + fs * .36}" font-family="Georgia, serif" font-size="{fs}" font-weight="700" text-anchor="middle">{t}</text>'
    out = svg._svg(8 + len(items) * (w + gap) - gap, h + 8, body)
    return W(out) if "" in items else out


def rtable(nums, show_roman=True, show_num=True, cw=62, h=48, fs=24):
    """a 2-row table: Roman numerals on top, numbers below; set show_* False (or put None in nums) to leave boxes empty.
    nums: list of (n, show_roman, show_number)."""
    body = ""
    lab = 96
    body += (f'<rect x="4" y="4" width="{lab}" height="{h}" fill="#fdeebd" stroke="{INK}" stroke-width="2"/>'
             f'<text x="{4 + lab / 2}" y="{4 + h / 2 + 7}" {_F} font-size="18" font-weight="700" text-anchor="middle">Roman</text>'
             f'<rect x="4" y="{4 + h}" width="{lab}" height="{h}" fill="#d6ecd0" stroke="{INK}" stroke-width="2"/>'
             f'<text x="{4 + lab / 2}" y="{4 + h * 1.5 + 7}" {_F} font-size="18" font-weight="700" text-anchor="middle">Number</text>')
    blank = False
    for i, (n, sr, sn) in enumerate(nums):
        x = 4 + lab + i * cw
        body += (f'<rect x="{x}" y="4" width="{cw}" height="{h}" fill="white" stroke="{INK}" stroke-width="2"/>'
                 f'<rect x="{x}" y="{4 + h}" width="{cw}" height="{h}" fill="white" stroke="{INK}" stroke-width="2"/>')
        if sr:
            body += f'<text x="{x + cw / 2}" y="{4 + h / 2 + fs * .36}" font-family="Georgia, serif" font-size="{fs}" font-weight="700" text-anchor="middle">{ROMAN[n]}</text>'
        if sn:
            body += f'<text x="{x + cw / 2}" y="{4 + h * 1.5 + fs * .36}" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{n}</text>'
        blank = blank or not (sr and sn)
    out = svg._svg(8 + lab + len(nums) * cw, 8 + 2 * h, body)
    return W(out) if blank else out


# ---------------------------------------------------------------- correspondence (G3)
def item(kind, cx, cy, s, col):
    """simple objects for combination pictures: shirt, cap, bread, cup, scoop, circle (counter)."""
    h = s / 2
    if kind == "shirt":
        return (f'<path d="M{cx - h * .45},{cy - h} L{cx - h},{cy - h * .55} L{cx - h * .75},{cy - h * .15} L{cx - h * .5},{cy - h * .3} '
                f'L{cx - h * .5},{cy + h} L{cx + h * .5},{cy + h} L{cx + h * .5},{cy - h * .3} L{cx + h * .75},{cy - h * .15} '
                f'L{cx + h},{cy - h * .55} L{cx + h * .45},{cy - h} Z" fill="{col}" stroke="{INK}" stroke-width="2"/>')
    if kind == "cap":
        return (f'<path d="M{cx - h * .8},{cy + h * .3} A{h * .8},{h * .8} 0 0 1 {cx + h * .8},{cy + h * .3} Z" fill="{col}" stroke="{INK}" stroke-width="2"/>'
                f'<rect x="{cx - h * .1}" y="{cy + h * .2}" width="{h * 1.1}" height="{h * .22}" rx="3" fill="{col}" stroke="{INK}" stroke-width="2"/>')
    if kind == "cup":
        return (f'<path d="M{cx - h * .6},{cy - h * .7} L{cx + h * .6},{cy - h * .7} L{cx + h * .4},{cy + h * .8} L{cx - h * .4},{cy + h * .8} Z" '
                f'fill="{col}" stroke="{INK}" stroke-width="2"/>')
    if kind == "scoop":
        return (f'<path d="M{cx - h * .55},{cy} L{cx},{cy + h} L{cx + h * .55},{cy} Z" fill="#e8c38a" stroke="{INK}" stroke-width="2"/>'
                f'<circle cx="{cx}" cy="{cy - h * .15}" r="{h * .58}" fill="{col}" stroke="{INK}" stroke-width="2"/>')
    if kind == "bread":
        # a slice of bread: the rounded top, a crust round the edge, a few crumb holes (was a plain rounded box)
        x0, x1, yb, ym = cx - h * .72, cx + h * .72, cy + h * .78, cy - h * .15
        d = (f'M{x0:.1f},{yb:.1f} L{x0:.1f},{ym:.1f} C{x0 - h * .2:.1f},{ym - h * .62:.1f} {cx - h * .22:.1f},{cy - h * .98:.1f} {cx:.1f},{cy - h * .76:.1f} '
             f'C{cx + h * .22:.1f},{cy - h * .98:.1f} {x1 + h * .2:.1f},{ym - h * .62:.1f} {x1:.1f},{ym:.1f} L{x1:.1f},{yb:.1f} Z')
        holes = "".join(f'<circle cx="{cx + dx * h:.1f}" cy="{cy + dy * h:.1f}" r="{h * .05:.1f}" fill="#000" fill-opacity=".18"/>'
                        for dx, dy in ((-.3, -.1), (.25, .05), (-.05, .35), (.35, .45), (-.4, .5)))
        return (f'<path d="{d}" fill="{col}" stroke="#a5652b" stroke-width="{h * .16:.1f}" stroke-linejoin="round"/>' + holes
                + f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
    return f'<circle cx="{cx}" cy="{cy}" r="{h * .8}" fill="{col}" stroke="{INK}" stroke-width="2"/>'


def sets(groups, s=52, gap=12, sep=46, fs=20):
    """two or three sets side by side, each a labelled box of objects.
    groups: list of (title, [(kind, color, name), ...])."""
    body, x = "", 4
    H = 0
    for title, things in groups:
        w = len(things) * (s + gap) + gap
        w = max(w, len(title) * fs * 0.58 + 16)
        body += (f'<rect x="{x}" y="4" width="{w:.0f}" height="{s + 70}" rx="12" fill="#fbf7ee" stroke="#8a7a5a" stroke-width="2.4"/>'
                 f'<text x="{x + w / 2:.0f}" y="{4 + fs + 4}" {_F} font-size="{fs}" font-weight="700" text-anchor="middle">{title}</text>')
        x0 = x + (w - (len(things) * (s + gap) - gap)) / 2
        for i, (kind, col, name) in enumerate(things):
            cx = x0 + i * (s + gap) + s / 2
            body += item(kind, cx, 4 + fs + 12 + s / 2, s, col)
            if name:
                body += f'<text x="{cx:.0f}" y="{4 + fs + 12 + s + 22}" {_F} font-size="15" text-anchor="middle">{name}</text>'
        x += w + sep
        H = s + 78
    return svg._svg(round(x - sep + 4), round(H), body)


def combo_table(rows, cols, cw=118, rh=48, lw=104, fill=False, fs=18, corner=""):
    """a table: row heads down the left, column heads across; each cell is one combination.
    fill=True writes "row + col" in each cell; else cells are empty to write in."""
    body = (f'<rect x="4" y="4" width="{lw}" height="{rh}" fill="#eee" stroke="{INK}" stroke-width="2"/>'
            f'<text x="{4 + lw / 2}" y="{4 + rh / 2 + 6}" {_F} font-size="15" text-anchor="middle">{corner}</text>')
    for j, c in enumerate(cols):
        x = 4 + lw + j * cw
        body += (f'<rect x="{x}" y="4" width="{cw}" height="{rh}" fill="#cfe3f7" stroke="{INK}" stroke-width="2"/>'
                 f'<text x="{x + cw / 2}" y="{4 + rh / 2 + 7}" {_F} font-size="{fs + 1}" font-weight="700" text-anchor="middle">{c}</text>')
    for i, r_ in enumerate(rows):
        y = 4 + rh + i * rh
        body += (f'<rect x="4" y="{y}" width="{lw}" height="{rh}" fill="#fdeebd" stroke="{INK}" stroke-width="2"/>'
                 f'<text x="{4 + lw / 2}" y="{y + rh / 2 + 7}" {_F} font-size="{fs + 1}" font-weight="700" text-anchor="middle">{r_}</text>')
        for j, c in enumerate(cols):
            x = 4 + lw + j * cw
            body += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="white" stroke="{INK}" stroke-width="2"/>'
            if fill is True or (isinstance(fill, (set, list)) and (i, j) in fill):
                body += f'<text x="{x + cw / 2}" y="{y + rh / 2 + 6}" {_F} font-size="{fs - 2}" text-anchor="middle">{r_} + {c}</text>'
    out = svg._svg(8 + lw + len(cols) * cw, 8 + rh * (len(rows) + 1), body)
    return out if fill is True else W(out)


GUIDES = {}


def guide_url(grade, block, step):
    """the Drive link of the step's Guide D (from the site data)."""
    try:
        import fetch_step
        for f in fetch_step.step_files(grade, block, step)[1]:
            if f.get('k') == 'guide' and f.get('id'):
                return f'https://drive.google.com/file/d/{f["id"]}/view'
    except Exception:
        pass
    return ""


def _intro_html(text):
    return f'<h4>Introduce</h4><p>{text}</p>'


def add_intro(g, text):
    """put an Introduce line first in a built _gd note (after its tools row), as _gd(intro=...) does."""
    if not g or 'Introduce</h4>' in g:
        return g
    i = g.index('</div>') + 6 if g.startswith('<div class="gtools"') else 0
    return g[:i] + _intro_html(text) + g[i:]


def add_intros(L, intros, learn=None):
    """intros: {section: [student-facing line per problem]} for upgraded lessons whose notes have no intro yet."""
    for sec, lines in intros.items():
        assert len(lines) == len(L[sec]), (sec, len(lines), len(L[sec]))
        for p, t in zip(L[sec], lines):
            p["guide"] = add_intro(p.get("guide", ""), t)
    if learn:
        L["learn_guide"] = add_intro(L.get("learn_guide", ""), learn)


def curly(s):
    """straight single quotes round spoken words ('A pair is 2.') become curly double quotes; apostrophes stay."""
    import re
    return re.sub(r"(?<![A-Za-z0-9])'([^']*?[^\s'])'(?![A-Za-z0-9])", "“\\1”", s or "")


def upgrade_notes(L):
    for sec in ("ido", "wedo"):
        for p in L[sec]:
            if p.get("notes"):
                p["notes"] = curly(p["notes"])
