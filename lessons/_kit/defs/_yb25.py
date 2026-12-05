"""Helpers for year batch yb25 (G3 W08: divide a 1-digit number by 10, divide a 1- or 2-digit number by 100;
G4 W08: factors, common factors, common multiples, prime numbers; G5 W08: multiply and divide decimals).
Not a lesson (leading underscore). Every picture uses svg._svg (width, height, viewBox)."""
import svg
from lessons import BOX, SBOX  # noqa: F401
from defs._yb08 import dcounters, _ctr, DEC_COL, T, INK  # noqa: F401
from defs._yb21 import pvd, digits

ORANGE = "#e07b00"
C3 = ["O", "Tth", "Hth"]
C4 = ["T", "O", "Tth", "Hth"]


def mc(opts):
    """3 or 4 lettered options to circle (test format: a) b) c) d))."""
    return '<p class="choices">' + ''.join(f'<span class="ch">{"abcd"[i]}) {o}</span>' for i, o in enumerate(opts)) + '</p>'


def tf_rows(*eqs):
    """true / false equations, one row each."""
    return ''.join(f'<p class="frame">{e}&nbsp;&nbsp; <span style="white-space:nowrap"><span class="pick">True</span> <span class="pick">False</span></span></p>' for e in eqs)   # picture fixes G3: True and False never split


def split1(r=26):
    """1 one (red counter) = 10 tenths shared into 10 equal groups: 10 boxes (2 rows of 5), one 0.1 counter in each."""
    bw = 2 * r + 22
    x0 = 2 * r + 120
    b = _ctr(8 + r, 12 + bw, r + 6, "1", DEC_COL["o"])
    b += (f'<line x1="{2 * r + 30}" y1="{12 + bw}" x2="{x0 - 26}" y2="{12 + bw}" stroke="{ORANGE}" stroke-width="5"/>'
          f'<polygon points="{x0 - 8},{12 + bw} {x0 - 28},{bw} {x0 - 28},{24 + bw}" fill="{ORANGE}"/>'
          + T((2 * r + 30 + x0 - 26) / 2, bw - 4, "÷ 10", 22, fill=ORANGE))
    for i in range(10):
        rr, cc = divmod(i, 5)
        x, y = x0 + cc * (bw + 8), 6 + rr * (bw + 8)
        b += f'<rect x="{x}" y="{y}" width="{bw}" height="{bw}" rx="6" fill="white" stroke="{INK}" stroke-width="2"/>'
        b += _ctr(x + bw / 2, y + bw / 2, r, "0.1", DEC_COL["d"])
    return svg._svg(round(x0 + 5 * (bw + 8) + 2), round(12 + 2 * (bw + 8)), b)


def tenths_rows(n, r=17):
    """n rows of 10 tenths counters (each row = 1 one), the counters of one column ringed: n ÷ 10."""
    b = ""
    for i in range(n):
        for j in range(10):
            b += _ctr(6 + r + j * (2 * r + 6), 6 + r + i * (2 * r + 10), r, "0.1", DEC_COL["d"])
    x = 6 + r
    b += (f'<rect x="{x - r - 4}" y="2" width="{2 * r + 8}" height="{n * (2 * r + 10) - 2}" rx="{r}" fill="none" '
          f'stroke="{ORANGE}" stroke-width="4"/>')
    return svg._svg(round(12 + 10 * (2 * r + 6)), round(8 + n * (2 * r + 10)), b)


def chart(n, by=10, cols=None, show=False, cw=None, rh=None, fs=None):
    """n on a place value chart, the row under it (n ÷ by) blank or filled, arrows 1 or 2 places right."""
    cols = cols or (["O", "Tth"] if by == 10 else ["O", "Tth", "Hth"])
    k = 1 if by == 10 else 2
    cw, rh, fs = cw or (96 if k == 1 else 72), rh or (64 if k == 1 else 52), fs or (40 if k == 1 else 34)
    v = n / by
    s = f"{v:.{k}f}".rstrip("0").rstrip(".") if v != int(v) else str(int(v))
    if show:
        ans = digits(cols, s)
    else:
        ans = {c: None for c in cols if cols.index(c) >= cols.index("O")}
    return pvd(cols, [digits(cols, str(n)), ans], shift=(k, "right"), labels={1: f"÷ {by}"}, cw=cw, rh=rh, fs=fs)


def chain(n, cw=92, rh=60, fs=38):
    """n, then ÷ 10, then ÷ 10 again, on one Ones | Tenths | Hundredths chart (rows 2 and 3 blank to write in)."""
    blank = {c: None for c in C3}
    return pvd(C3, [digits(C3, str(n)), dict(blank), dict(blank)], labels={1: "÷ 10", 2: "÷ 10"}, cw=cw, rh=rh, fs=fs)


# ---------------------------------------------------------------- upgrading an older lesson in place (24 Nov rules)
def up(L, warm4, student_intro, strands, tier2, learn_intro, **intro_lines):
    """4 spaced warm-up boxes, the student line, an 'Introduce' line on every note, landscape answer boxes."""
    from defs._yb05 import intros, fit_boxes, warm_guide
    L["warm4"] = warm4
    L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][2]), dict(low=L["warm4"][1], high=L["warm4"][3])]
    L["warm_domains"] = [w["strand"] for w in warm4]
    L["student_intro"] = student_intro
    warm_guide(L, strands, extra_tier2=tier2)
    g = L.get("guide", {})
    if "Sheet" in g:
        g["Sheet"] = g["Sheet"].replace("warm-up (one side)", "the 4 warm-up boxes")
    intros(L, learn=learn_intro, **intro_lines)
    fit_boxes(L)
    scan(L)
    return L


def scan(L):
    """report US money words and slash fractions left anywhere in the lesson (sheet, slides, notes)."""
    import re
    bad = re.compile(r"\$|¢|\bcents?\b|\bdollars?\b|\bquarters? \(|(?<![\w/<])\d+/\d+(?![\w/])")
    def walk(x, path):
        if isinstance(x, str):
            t = re.sub(r"<svg.*?</svg>", "", x, flags=re.S)
            t = re.sub(r"<[^>]+>", " ", t)
            for m in bad.finditer(t):
                print(f"  scan {L['id']} {path}: {t[max(0, m.start() - 30):m.end() + 20]!r}")
        elif isinstance(x, dict):
            for k, v in x.items():
                if k not in ("svg", "guide_url", "img"):
                    walk(v, f"{path}.{k}")
        elif isinstance(x, (list, tuple)):
            for i, v in enumerate(x):
                walk(v, f"{path}[{i}]")
    walk(L, "")


def boxes(n, lead="", per=2, sep=" "):
    """n write-in boxes in frame lines of `per` (so a list never runs past its cell); lead goes before the first box."""
    out, i = "", 0
    while i < n:
        k = min(per, n - i)
        out += f'<p class="frame">{lead if i == 0 else ""}{sep.join([BOX] * k)}</p>'
        i += k
    return out


def split_frames(L, kinds=("prereq", "ido", "wedo", "youdo", "exit"), min_boxes=2):
    """a frame line with min_boxes or more boxes is split so nothing runs past its cell: '&nbsp;' gaps start new lines,
    and the last ' = [box]' goes on its own line (Tim, 24 Nov: "= [box]" wraps onto its own line)."""
    import re
    fr = re.compile(r'<p class="frame"([^>]*)>(.*?)</p>', re.S)

    def one(m):
        attr, t = m.group(1), m.group(2)
        parts = [x.strip() for x in re.split(r'(?:&nbsp;\s*)+', t) if x.strip()]
        out = []
        for x in parts:
            if x.count('class="box') >= min_boxes and " = " in x:
                i = x.rindex(" = ")
                if 'class="box' in x[:i]:
                    out += [x[:i], x[i + 1:]]
                    continue
            out.append(x)
        return "".join(f'<p class="frame"{attr}>{x}</p>' for x in out)
    for k in kinds:
        for p in L[k]:
            for f in ("q", "work"):
                if isinstance(p.get(f), str):
                    p[f] = fr.sub(one, p[f])
