"""Step 1 of the NEW counting objects build (run by build_new_objects.js; reads, never writes, lessons/_kit).

The objects the CPV counting lessons use that the 26 in objects.js do not cover (MATCH_AUDIT.md, "Objects"):
pom-poms, beads, dots, straws, cups, bowls, spoons, candles, starfish, crabs, bears. Each is drawn with the
lessons' own drawing code where the lessons have one (defs/_pk_b6.pompom, _pk_b7.crab, _pk_b5._candle,
_pk_b2._bowl and _spoon, _pk_b9b._cup, _pk_a.pkpic dot), and otherwise here in the same style: flat lesson
colors, one #222 outline of 1.8 (the K stroke of defs/_k_addition), centered at (0, 0) and about 50 wide.
No K5 Learning art, no hands. Prints {kind: {one, many, body, src, uses}} as JSON.

    python3 lessons/regen/pictures/dump_new.py
"""
import contextlib, io, json, math, sys
from pathlib import Path

sys.dont_write_bytecode = True
KIT = Path(__file__).resolve().parents[2] / "_kit"
sys.path.insert(0, str(KIT))

with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
    import lessons  # noqa: F401  (loads every lesson once, so the shared drawing modules import cleanly)
    from defs._k_addition import K, BLU, BRN
    from defs._pk_a import pkpic, INK, PNK
    from defs._pk_b6 import pompom  # noqa: F401  (the lessons' pom-pom; pompom_soft keeps its look)
    from defs._pk_b7 import crab
    from defs._pk_b5 import _candle
    from defs._pk_b2 import _bowl, _spoon
    from defs._pk_b9b import _cup


def f(x):
    return f"{x:.2f}".rstrip("0").rstrip(".")


def pompom_soft():
    """a pom-pom: the lessons' soft-edged ball (defs/_pk_b6.pompom) with a rounder, fluffier edge (14 bumps), a few
    curls of yarn and a shine; the jagged edge of _pk_b6 read as a badge or a gear on the first sheet."""
    n, r = 14, 21.5
    pts = [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n)) for i in range(n)]
    br = r * math.sin(math.pi / n) * 1.3
    d = f"M{f(pts[0][0])},{f(pts[0][1])}" + "".join(f" A{f(br)},{f(br)} 0 0 1 {f(pts[i % n][0])},{f(pts[i % n][1])}" for i in range(1, n + 1))
    curls = "".join(f'<path d="M{f(a*math.cos(t))},{f(a*math.sin(t))} q{f(2*math.cos(t+1.2))},{f(2*math.sin(t+1.2))} '
                    f'{f(4*math.cos(t+0.4))},{f(4*math.sin(t+0.4))}" fill="none" stroke="#b8336f" stroke-width="1.3" stroke-linecap="round"/>'
                    for a, t in ((10, 0.3), (12, 2.0), (9, 3.4), (13, 4.6), (4, 5.6), (15, 1.1)))
    return (f'<path d="{d} Z" fill="{PNK}" {K} stroke-linejoin="round"/>' + curls +
            '<circle cx="-7" cy="-7" r="4" fill="white" opacity=".5"/>')


def bead():
    """a round bead with its hole, on a short piece of string (defs/_pk_b6.beads: a colored ball with a white
    hole; the string of defs/_pk_b2.beads)."""
    return (f'<line x1="-25" y1="0" x2="25" y2="0" stroke="#555" stroke-width="3" stroke-linecap="round"/>'
            f'<circle cx="0" cy="0" r="17" fill="{BLU}" {K}/>'
            f'<ellipse cx="-6.5" cy="-7" rx="4.5" ry="2.6" fill="white" opacity=".55"/>'
            f'<circle cx="0" cy="0" r="4.6" fill="#fff" stroke="{INK}" stroke-width="1.4"/>')


def straw():
    """a bendy drinking straw, standing: the yellow of defs/_yb12.straws with the #222 outline, a ribbed bend and
    a short top bent to the right."""
    c = "#f2c94c"
    top = (f'<g transform="rotate(40 0 -14)"><rect x="-4" y="-30" width="8" height="17" rx="1.5" fill="{c}" {K}/></g>')
    ribs = "".join(f'<line x1="-4" y1="{f(y)}" x2="4" y2="{f(y)}" stroke="{INK}" stroke-width="1.1"/>' for y in (-12, -9.5, -7))
    return (top + f'<rect x="-4" y="-15" width="8" height="40" rx="1.5" fill="{c}" {K}/>' + ribs +
            f'<rect x="-1.6" y="-3" width="2" height="26" fill="#fff" opacity=".45"/>')


def spoon():
    """defs/_pk_b2._spoon with the #222 outline round the handle too (the lesson's handle has none, so it fades
    in gray print)."""
    h = 25
    return (f'<line x1="{f(-h*0.85)}" y1="{f(h*0.7)}" x2="{f(h*0.2)}" y2="{f(-h*0.25)}" stroke="{INK}" '
            f'stroke-width="{f(h*0.16+3.6)}" stroke-linecap="round"/>' + _spoon(0, 0, h, None))


def candle():
    """defs/_pk_b5._candle (purple, a yellow flame) with a wick, so the flame sits on the candle."""
    return (f'<line x1="0" y1="-14" x2="0" y2="-21" stroke="{INK}" stroke-width="2"/>' + _candle(0, 26, 40))


def starfish():
    """a starfish: five fat arms with round tips and spots, orange (the lessons' starfish color, defs/_pk_b7),
    so it does not read as the yellow pointed star."""
    R, ri, rt = 24.0, 11.5, 5.2
    pts = []
    for k in range(5):
        a = -math.pi / 2 + k * 2 * math.pi / 5
        tx, ty = R * math.cos(a), R * math.sin(a)
        px, py = -math.sin(a), math.cos(a)                   # perpendicular
        bx, by = tx - rt * math.cos(a), ty - rt * math.sin(a)  # center of the round tip
        pts.append(((bx - px * rt, by - py * rt), (bx + px * rt, by + py * rt)))
    inner = [(ri * math.cos(-math.pi / 2 + (k + 0.5) * 2 * math.pi / 5), ri * math.sin(-math.pi / 2 + (k + 0.5) * 2 * math.pi / 5)) for k in range(5)]
    d = f"M{f(pts[0][1][0])},{f(pts[0][1][1])}"
    for k in range(5):
        nx = pts[(k + 1) % 5]
        ix, iy = inner[k]
        d += f" Q{f(ix*0.8)},{f(iy*0.8)} {f(nx[0][0])},{f(nx[0][1])}"
        d += f" A{f(rt)},{f(rt)} 0 0 1 {f(nx[1][0])},{f(nx[1][1])}"
    d += " Z"
    spots = "".join(f'<circle cx="{f(r*math.cos(-math.pi/2+k*2*math.pi/5))}" cy="{f(r*math.sin(-math.pi/2+k*2*math.pi/5))}" r="1.7" fill="#ffd9a0"/>'
                    for k in range(5) for r in (8, 14))
    return f'<path d="{d}" fill="#f28c28" {K} stroke-linejoin="round"/>' + spots + '<circle cx="0" cy="0" r="2.2" fill="#ffd9a0"/>'


def bear():
    """a counting bear (the class counting bears): one flat color, standing, with ears, arms and a face; the
    lessons' bear face (defs/_k_addition, kind 'bear') on a body."""
    c = BRN
    return (f'<ellipse cx="-12" cy="6" rx="5" ry="8" fill="{c}" {K} transform="rotate(30 -12 6)"/>'
            f'<ellipse cx="12" cy="6" rx="5" ry="8" fill="{c}" {K} transform="rotate(-30 12 6)"/>'
            f'<ellipse cx="-7" cy="21" rx="6.5" ry="4.5" fill="{c}" {K}/>'
            f'<ellipse cx="7" cy="21" rx="6.5" ry="4.5" fill="{c}" {K}/>'
            f'<ellipse cx="0" cy="9" rx="11" ry="12.5" fill="{c}" {K}/>'
            f'<ellipse cx="0" cy="11" rx="6" ry="7" fill="#c08a55"/>'
            f'<circle cx="-8.5" cy="-18.5" r="4.6" fill="{c}" {K}/>'
            f'<circle cx="8.5" cy="-18.5" r="4.6" fill="{c}" {K}/>'
            f'<circle cx="0" cy="-10" r="11" fill="{c}" {K}/>'
            f'<ellipse cx="0" cy="-6" rx="5" ry="3.8" fill="#c08a55"/>'
            f'<circle cx="-4" cy="-12.5" r="1.6" fill="{INK}"/><circle cx="4" cy="-12.5" r="1.6" fill="{INK}"/>'
            f'<ellipse cx="0" cy="-7.2" rx="2" ry="1.5" fill="{INK}"/>')


# kind -> (singular, plural, how it is drawn, the lesson slides that use it: grade, lesson, part and number)
NEW = {
    "pompom": ("pom-pom", "pom-poms", pompom_soft, "the soft ball of defs/_pk_b6.pompom with a rounder fluffy edge, pink"),
    "bead": ("bead", "beads", bead, "drawn here from defs/_pk_b6.beads and _pk_b2.beads (ball, hole, string)"),
    "dot": ("dot", "dots", lambda: pkpic("dot", 0, 0, 50), "defs/_pk_a.pkpic('dot') (lesson code)"),
    "straw": ("straw", "straws", straw, "drawn here; the yellow and outline of defs/_yb12.straws, with a bend"),
    "cup": ("cup", "cups", lambda: _cup(0, 0, 25, None), "defs/_pk_b9b._cup (lesson code)"),
    "bowl": ("bowl", "bowls", lambda: _bowl(0, 0, 25, None), "defs/_pk_b2._bowl (lesson code)"),
    "spoon": ("spoon", "spoons", spoon, "defs/_pk_b2._spoon (lesson code) with an outline on the handle"),
    "candle": ("candle", "candles", candle, "defs/_pk_b5._candle (lesson code) with a wick"),
    "starfish": ("starfish", "starfish", starfish, "drawn here (the lessons draw a plain star, the same as 'star')"),
    "crab": ("crab", "crabs", lambda: crab(0, 0, 50), "defs/_pk_b7.crab (lesson code)"),
    "bear": ("bear", "bears", bear, "drawn here: a counting bear, the face of defs/_k_addition 'bear'"),
}


def main():
    out = {}
    for kind, (one, many, draw, src) in NEW.items():
        out[kind] = {"one": one, "many": many, "body": draw(), "src": src}
    json.dump(out, sys.stdout)


if __name__ == "__main__":
    main()
