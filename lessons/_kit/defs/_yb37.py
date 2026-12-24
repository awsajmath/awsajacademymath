"""Shared helpers for year batch yb37 (G3 W17 related facts × ÷; G4 W17 decimals up to 2 places, fractions and
decimals (tenths), fraction of an amount, find the whole, fractions as operators; G5 W17 divide a fraction by an
integer, mixed questions with fractions; K W18 count within 20). Not a lesson (the leading underscore keeps it from
auto-loading). Re-exports the yb22 / yb24 sheet and note helpers and adds big, plain pictures: place value counter
arrays, bar models with stacked fraction labels, fraction bars split into equal parts. Every picture uses svg._svg."""
import svg
from lessons import BOX, SBOX, _gd, choices, lines, yes_no  # noqa: F401
from defs._yb09 import add_intros, add_tools  # noqa: F401
from defs._yb22 import tf_rows, mc, PV, COL, big_boxes, warm_guide  # noqa: F401
from defs._yb24 import finish, fwords  # noqa: F401

F = 'font-family="Andika, sans-serif"'
INK = "#222"
CFILL = {1: "#f8cfca", 10: "#fdeebd", 100: "#d6ecd0", 1000: "#e3d7f3"}
CRING = {1: "#e04a3a", 10: "#d69e00", 100: "#3f9b3a", 1000: "#7b4fb3"}
BAR, BAR2 = "#bfe0f5", "#ffd98a"

# ---------------------------------------------------------------- sheet bits
FBOX = f'<span class="sfrac fbox"><span class="fn">{BOX}</span><span class="fd">{BOX}</span></span>'


def fr(text):
    """one frame line: {B} = answer box, {F} = a stacked fraction answer (box over a bar over box)."""
    return f'<p class="frame">{text.replace("{B}", BOX).replace("{F}", FBOX)}</p>'


def frs(*t):
    return "".join(fr(x) for x in t)


def big(text):
    return f'<p class="big">{text.replace("{B}", BOX).replace("{F}", FBOX)}</p>'


def calc(expr, a, strand, when):
    """a bare calculation warm-up box (option A grid cell: the answer is written on the grid)."""
    return dict(q=f'<p class="big">{expr}</p>', a=a, slide=expr + " ___", strand=strand, when=when, calc=True)


def Wm(q, a, slide, strand, when, calc=False):
    return dict(q=q, a=a, slide=slide, strand=strand, when=when, calc=calc)


def vis(s):
    return f'<div class="vis">{s}</div>'


def W(s):
    """mark a picture students write into."""
    return s if 'data-write' in s[:160] else s.replace('<svg ', '<svg data-write="1" ', 1)


def pick(*words):
    return " ".join(f'<span class="pick">{w}</span>' for w in words)


def sf(n, d, w=None):
    """a stacked fraction in HTML text (never a/b)."""
    ww = f'<span class="mixw">{w}</span>' if w else ""
    return f'{ww}<span class="sfrac"><span class="fn">{n}</span><span class="fd">{d}</span></span>'


# ---------------------------------------------------------------- svg bits
def _t(x, y, s, fs=26, color=INK, weight="700", anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" {F} font-size="{fs}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def sfrac(x, y, n, d, fs=26, color=INK, w=None):
    """a stacked fraction drawn in SVG, centred on x; y = the fraction bar. w = whole number in front (mixed number)."""
    bw = max(len(str(n)), len(str(d))) * fs * 0.62 + 8
    out = ""
    if w is not None:
        out += _t(x - bw / 2 - fs * 0.38, y + fs * 0.36, w, fs * 1.1, color)
    out += _t(x, y - 6, n, fs, color) + _t(x, y + fs * 0.86, d, fs, color)
    out += f'<line x1="{x - bw / 2:.1f}" y1="{y:.1f}" x2="{x + bw / 2:.1f}" y2="{y:.1f}" stroke="{color}" stroke-width="2.4"/>'
    return out


def ctr(cx, cy, v, r=22, fs=None):
    """one place value counter labeled 1, 10, 100 or 1,000 (or a decimal label)."""
    key = v if v in CFILL else 1
    lab = f"{v:,}" if isinstance(v, int) else str(v)
    fs = fs or (r * 0.95 if len(lab) <= 2 else r * 0.72 if len(lab) <= 3 else r * 0.55)
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{CFILL[key]}" stroke="{CRING[key]}" stroke-width="2.6"/>'
            + _t(cx, cy + fs * 0.36, lab, fs))


def ctr_array(rows, cols, v=1, r=24, gap=14, ring_rows=False):
    """an array of place value counters: rows x cols, every counter worth v. ring_rows: a dashed ring around each row
    (equal groups for division)."""
    s = 2 * r + gap
    w, h = cols * s + gap, rows * s + gap
    body = ""
    for i in range(rows):
        if ring_rows:
            body += (f'<rect x="{gap / 2:.1f}" y="{gap / 2 + i * s + 2:.1f}" width="{cols * s:.1f}" height="{s - 4:.1f}" rx="{r + 4}" '
                     f'fill="none" stroke="#2f6fd1" stroke-width="2.2" stroke-dasharray="7,5"/>')
        for j in range(cols):
            body += ctr(gap + r + j * s, gap + r + i * s, v, r)
    return svg._svg(w, h, body)


def arrays_row(*svgs, labels=None, gap=40, fs=24):
    """pictures side by side with a label under each."""
    import re
    dims = []
    for s in svgs:
        m = re.search(r'width="([\d.]+)" height="([\d.]+)"', s)
        dims.append((float(m.group(1)), float(m.group(2))))
    H = max(h for _, h in dims) + (fs + 16 if labels else 0)
    W_ = sum(w for w, _ in dims) + gap * (len(svgs) - 1)
    body, x = "", 0
    for (w, h), s, i in zip(dims, svgs, range(len(svgs))):
        inner = re.sub(r'^<svg[^>]*>|</svg>$', '', s.strip())
        body += f'<g transform="translate({x:.1f},0)">{inner}</g>'
        if labels:
            body += _t(x + w / 2, H - 8, labels[i], fs)
        x += w + gap
    return svg._svg(W_, H, body)


def bar_model(parts, total=None, part_lab=None, shade=0, w=520, h=64, fs=28, top_frac=None, write=False, ask_part=None):
    """a bar split into `parts` equal parts. total: label over the whole bar (number, '?' or None).
    part_lab: label in each part (a number, '?' or None); ask_part: index of one part labeled '?'.
    shade: how many parts are shaded (from the left). top_frac: (n, d) stacked fraction under the shaded parts."""
    x0, y0 = 14, 56 if total is not None else 12
    pw = (w - 2 * x0) / parts
    body = ""
    if total is not None:
        body += (f'<path d="M{x0},{y0 - 10} v-12 H{w - x0} v12" fill="none" stroke="{INK}" stroke-width="2.4"/>'
                 + (f'<rect x="{w / 2 - 34}" y="2" width="68" height="40" rx="5" fill="white" stroke="#555" stroke-width="2"/>'
                    if total == "?" else _t(w / 2, y0 - 28, total, fs)))
    for i in range(parts):
        fill = BAR if i < shade else "white"
        body += f'<rect x="{x0 + i * pw:.1f}" y="{y0}" width="{pw:.1f}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="2.4"/>'
        lab = "?" if ask_part == i else part_lab
        if lab is not None and lab != "":
            if lab == "?":
                bw = min(pw - 14, 62)
                body += f'<rect x="{x0 + i * pw + (pw - bw) / 2:.1f}" y="{y0 + 10}" width="{bw:.1f}" height="{h - 20}" rx="4" fill="white" stroke="#555" stroke-width="2"/>'
            else:
                body += _t(x0 + i * pw + pw / 2, y0 + h / 2 + fs * 0.36, lab, fs)
    hh = y0 + h + 8
    if top_frac:
        n, d = top_frac
        xs = x0 + shade * pw / 2 if shade else w / 2
        body += (f'<path d="M{x0},{y0 + h + 8} v10 H{x0 + max(shade, 1) * pw:.1f} v-10" fill="none" stroke="{INK}" stroke-width="2.2"/>'
                 + sfrac(xs, y0 + h + 50, n, d, fs))
        hh = y0 + h + 50 + fs + 10
    s = svg._svg(w, hh, body)
    return W(s) if (write or total == "?" or part_lab == "?" or ask_part is not None) else s


def frac_bar(d, shade=0, w=520, h=70, split=1, lab=None, fs=26, shade2=0):
    """a fraction bar of d equal parts, `shade` shaded; split: each part cut again into `split` smaller parts (dashed).
    lab: (n, d) stacked fraction label under the bar. shade2: extra parts shaded in the second color."""
    x0, y0 = 10, 10
    pw = (w - 2 * x0) / d
    body = ""
    for i in range(d):
        fill = BAR if i < shade else BAR2 if i < shade + shade2 else "white"
        body += f'<rect x="{x0 + i * pw:.1f}" y="{y0}" width="{pw:.1f}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="2.6"/>'
        for k in range(1, split):
            xx = x0 + i * pw + k * pw / split
            body += f'<line x1="{xx:.1f}" y1="{y0}" x2="{xx:.1f}" y2="{y0 + h}" stroke="{INK}" stroke-width="1.6" stroke-dasharray="6,4"/>'
    hh = y0 + h + 8
    if lab:
        body += sfrac(w / 2, y0 + h + 40, lab[0], lab[1], fs)
        hh = y0 + h + 40 + fs + 12
    out = svg._svg(w, hh, body)
    return svg.whole_ring(out, x0, y0, w - 2 * x0, h) if d > 1 and shade >= d else out


def stack_svgs(*svgs, gap=12):
    return svg.stack(*svgs, gap=gap)


def scat_pics(kind, n, w=460, h=200, s=40, seed=11):
    """n pictures spread out in a box (not in rows), on a jittered grid so none overlap (count a scattered set)."""
    import random
    from defs._k_w10 import kpic
    rnd = random.Random(seed)
    cols = max(1, round((n * w / h) ** 0.5))
    rows = (n + cols - 1) // cols
    cw, ch = (w - 16) / cols, (h - 16) / rows
    cells = [(c, r) for r in range(rows) for c in range(cols)]
    rnd.shuffle(cells)
    body = f'<rect x="2" y="2" width="{w}" height="{h}" rx="12" fill="#f3f8f1" stroke="#888" stroke-width="1.6"/>'
    for c, r in cells[:n]:
        jx, jy = rnd.uniform(-0.2, 0.2) * cw, rnd.uniform(-0.2, 0.2) * ch
        body += kpic(kind, 10 + c * cw + cw / 2 + jx, 10 + r * ch + ch / 2 + jy, min(s, cw * 0.8, ch * 0.8))
    return svg._svg(w + 4, h + 4, body)
