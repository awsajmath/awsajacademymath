"""Shared drawings for the G2 W15 length lessons (WRM Y3 Spring Block 2 Steps 5 to 7): bar models of equal units
(1 m over 100 cm, 1 cm over 10 mm), a double number line (m over cm, cm over mm), a scale line with letter arrows,
a tower of cubes, and a "same unit first" picture. Arabic key words with the extras the word bank lacks.
Not a lesson (the leading underscore keeps it from auto-loading). Every picture uses svg._svg (width, height, viewBox)."""
import svg
from defs._wk14g2 import T, INK, RED, BLUE, WR

TOPF, BOTF = "#cfe3f5", "#fff3c4"


def bars(n, top, bot, show_top=True, show_bot=True, cw=None, h=54, W=600, fs=26):
    """n equal units in two rows: `top` in each top cell (e.g. "1 m"), `bot` in each bottom cell (e.g. "100 cm").
    show_top / show_bot = False leaves that row empty (students may write in it)."""
    cw = cw or min(150, (W - 12) / n)
    b = ""
    for i in range(n):
        x = 6 + i * cw
        b += f'<rect x="{x:.1f}" y="6" width="{cw:.1f}" height="{h}" fill="{TOPF}" stroke="{INK}" stroke-width="2"/>'
        b += f'<rect x="{x:.1f}" y="{6+h}" width="{cw:.1f}" height="{h}" fill="{BOTF}" stroke="{INK}" stroke-width="2"/>'
        if show_top:
            b += T(x + cw / 2, 6 + h / 2 + fs * 0.36, top, fs, "700", BLUE)
        if show_bot:
            b += T(x + cw / 2, 6 + h + h / 2 + fs * 0.36, bot, fs, "700")
    out = svg._svg(12 + n * cw, 12 + 2 * h, b)
    return out if (show_top and show_bot) else WR(out)


def dnl(top_unit, bot_unit, factor, n=10, blank_top=(), blank_bot=(), ring=None, ppu=58, fs=22):
    """a double number line: top labels 0..n in top_unit, bottom labels 0..n*factor in bot_unit.
    blank_top / blank_bot: indexes whose label is an empty box to write in. ring: index circled with a dashed line."""
    x0, y = 40, 78
    b = f'<line x1="{x0-10}" y1="{y}" x2="{x0+n*ppu+10}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for i in range(n + 1):
        x = x0 + i * ppu
        b += f'<line x1="{x}" y1="{y-14}" x2="{x}" y2="{y+14}" stroke="{INK}" stroke-width="2.4"/>'
        if i in blank_top:
            b += f'<rect x="{x-30}" y="{y-56}" width="60" height="38" rx="4" fill="#fff" stroke="{INK}" stroke-width="1.8"/>'
        else:
            b += T(x, y - 26, str(i), fs + 2, "700", BLUE)
        if i in blank_bot:
            b += f'<rect x="{x-26}" y="{y+20}" width="52" height="32" rx="4" fill="#fff" stroke="{INK}" stroke-width="1.8"/>'
        else:
            b += T(x, y + 44, f"{i*factor:,}", fs - 2 if i * factor >= 1000 else fs, "700")
    if ring is not None:
        x = x0 + ring * ppu
        b += f'<rect x="{x-30}" y="{y-60}" width="60" height="120" rx="26" fill="none" stroke="{RED}" stroke-width="2.6" stroke-dasharray="7 4"/>'
    xe = x0 + n * ppu + (44 if n * factor >= 1000 else 30)
    b += T(xe, y - 26, top_unit, fs + 2, "700", BLUE, "start") + T(xe, y + 44, bot_unit, fs, "700", INK, "start")
    out = svg._svg(xe + 50, y + 66, b)
    return WR(out) if (blank_top or blank_bot) else out


def scale_line(hi, minor, major, lab, arrows=(), ppu=None, W=640, fs=22):
    """a measuring line from 0 to hi (small units), a tick every `minor`, a long labelled tick every `major`
    (lab(v) gives the label). arrows = [(letter, value)] drawn above, pointing down."""
    n = hi // minor
    ppu = ppu or (W - 90) / n
    x0, y = 46, 104
    X = lambda v: x0 + v / minor * ppu
    b = f'<line x1="{x0-10}" y1="{y}" x2="{X(hi)+10:.1f}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    for k in range(n + 1):
        v, x = k * minor, X(k * minor)
        big = v % major == 0
        mid = not big and (v * 2) % major == 0
        t = 18 if big else 12 if mid else 8
        b += f'<line x1="{x:.1f}" y1="{y-t}" x2="{x:.1f}" y2="{y+t}" stroke="{INK}" stroke-width="{2.6 if big else 1.6}"/>'
        if big:
            b += T(x, y + 46, lab(v), fs, "700")
    for lt, v in arrows:
        x = X(v)
        b += (T(x, 26, lt, 26, "700", RED)
              + f'<line x1="{x:.1f}" y1="34" x2="{x:.1f}" y2="{y-24}" stroke="{RED}" stroke-width="3"/>'
              + f'<polygon points="{x-7:.1f},{y-30} {x+7:.1f},{y-30} {x:.1f},{y-18}" fill="{RED}"/>')
    return svg._svg(X(hi) + 50, y + 58, b)


def cube_tower(n, each="3 cm", s=72):
    """n cubes stacked in a tower; a bracket beside the bottom cube shows its height."""
    x0, y0 = 30, 10
    b = ""
    for i in range(n):
        y = y0 + i * s
        b += (f'<rect x="{x0}" y="{y}" width="{s}" height="{s}" rx="5" fill="#f4a261" stroke="{INK}" stroke-width="2.2"/>'
              f'<circle cx="{x0+s/2}" cy="{y+s/2}" r="{s*0.22}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    yb = y0 + n * s
    bx = x0 + s + 14
    b += (f'<path d="M{bx},{yb-s+2} L{bx+12},{yb-s+2} L{bx+12},{yb-2} L{bx},{yb-2}" fill="none" stroke="{RED}" stroke-width="2.6"/>'
          + T(bx + 20, yb - s / 2 + 9, each, 26, "700", RED, "start"))
    return svg._svg(bx + 20 + 16 * len(each) + 10, yb + 10, b)


def same_unit(a, b_, a2, sign):
    """the method picture: two length cards; the first is written again in the same unit as the second, then compared."""
    w, h, fs = 210, 56, 26
    xa, xb = 10, 330
    card = lambda x, y, t, fill="#fff3c4": (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
                                            + T(x + w / 2, y + h / 2 + fs * 0.36, t, fs, "700"))
    out = card(xa, 8, a) + card(xb, 8, b_)
    out += (f'<line x1="{xa+w/2}" y1="{8+h+4}" x2="{xa+w/2}" y2="{8+h+40}" stroke="{BLUE}" stroke-width="3"/>'
            f'<polygon points="{xa+w/2-8},{8+h+36} {xa+w/2+8},{8+h+36} {xa+w/2},{8+h+50}" fill="{BLUE}"/>'
            + T(xa + w / 2 + 14, 8 + h + 32, "same unit", 20, "700", BLUE, "start"))
    y2 = 8 + h + 54
    out += card(xa, y2, a2, "#d6ecd0") + card(xb, y2, b_, "#d6ecd0")
    out += T((xa + w + xb) / 2, y2 + h / 2 + 15, sign, 44, "700", RED)
    return svg._svg(xb + w + 10, y2 + h + 8, out)


# ---------------------------------------------------------------- Arabic key words
_EXTRA = {   # not in the word bank (or the bank's entry is for another idea): flagged for Tim
    "millimeter": "مليمتر (milimitr)",
    "equivalent": "متكافئ (mutakafi')",
    "shortest": "الأقصر (al-aqsar)",
    "tower": "برج (burj)",
}


def arabic(*words):
    """'Arabic: meter متر (mitr), ...' for the ell line (key words only)."""
    import wordbank as W
    out = []
    for w in words:
        v = _EXTRA.get(w)
        if not v:
            a, t = W.ar(w), W.translit(w)
            assert a, f"no Arabic for {w}"
            v = f"{a} ({t})"
        out.append(f"{w} {v}")
    return "Arabic: " + ", ".join(out) + "."


def learn_note3(words, point, say, student, tier2, watch, ar=()):
    """learn_note (defs/_cc_b5.py) with Arabic from the word bank and the flagged extras."""
    from lessons import _gd
    ell = "Say each word. Students repeat. Point to the picture." + (" " + arabic(*ar) if ar else "")
    return _gd(intro=f"In this part we learn 3 words: {', '.join(words)}.", point=point,
               steps=["Say each word. Students repeat it.", "Point to the picture for each word.", "Read the rule together.",
                      "Say the stem: choral, partner, alone."],
               say=say, student=student, ell=ell, tier2=tier2, watch=watch)


def lcards(items, w=200, h=56, fs=26):
    """a row of length cards, each with a letter above it (students order the letters)."""
    b = ""
    for i, t in enumerate(items):
        x = 6 + i * (w + 18)
        b += T(x + w / 2, 30, "ABCDEFG"[i], 26, "700", RED)
        b += (f'<rect x="{x}" y="42" width="{w}" height="{h}" rx="8" fill="#fff3c4" stroke="{INK}" stroke-width="2"/>'
              + T(x + w / 2, 42 + h / 2 + fs * 0.36, t, fs, "700"))
    return svg._svg(12 + len(items) * (w + 18) - 18, h + 48, b)
