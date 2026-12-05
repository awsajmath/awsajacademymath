"""Helpers for year batch yb22 (G4/G5 W07 decimals × ÷ 10, 100, 1,000; K W08 count in 10s, number line, part-whole, coins).
Not auto-loaded as a lesson (name starts with _)."""
from defs._yb09 import add_intros, add_tools  # noqa: F401
from lessons import BOX, SBOX


def tf_rows(*eqs):
    """True / false equations (test format): one row per equation, with True and False to circle."""
    return ''.join(f'<p class="frame">{e}&nbsp;&nbsp; <span style="white-space:nowrap"><span class="pick">True</span> <span class="pick">False</span></span></p>' for e in eqs)   # picture fixes G3: True and False never split


def mc(opts):
    """3 or 4 lettered options to circle (test format: a) b) c) d))."""
    return '<p class="choices">' + ''.join(f'<span class="ch">{"abcd"[i]}) {o}</span>' for i, o in enumerate(opts)) + '</p>'


def calc(q):
    """A bare calculation for an option A grid cell (no answer box: the answer is written on the grid)."""
    return f'<p class="big">{q}</p>'


def PV(d, cols=None, show=None):
    t = {"k": "pvchart", "digits": d}
    if cols: t["cols"] = cols
    if show: t["show"] = show
    return t


def COL(op, a, b, mode="steps"):
    return {"k": "column", "op": op, "a": a, "b": b, "mode": mode}


def set_guide(L, kind, i, **k):
    """Replace one problem's note (keeps the same _gd fields)."""
    from lessons import _gd
    L[kind][i]["guide"] = _gd(**k)


def big_boxes(L):
    """Answer boxes in frames: the full box (landscape, 1.5 x as wide as tall), not the small one."""
    for k in ("prereq", "ido", "wedo", "youdo", "exit"):
        for p in L[k]:
            for f in ("q", "work"):
                if isinstance(p.get(f), str):
                    p[f] = p[f].replace(SBOX, BOX).replace(' style="line-height:10mm"', '')
    for w in L.get("warm4", []):
        w["q"] = w["q"].replace(SBOX, BOX)


def warm_text(L, rotate):
    """The guide's Warm-up section in the new design (4 boxes, no ★ sides)."""
    L["guide"]["Warm-up"] = ("<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. "
                             f"Read every box aloud. Rotate: {rotate}.</p>")


def warm_guide(tier2):
    from lessons import _gd
    return _gd(intro="In this warm-up we practice 4 skills from before.",
               steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
               point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.", tier2=tier2)


def fix_prompts(L):
    """Command verbs from the fixed set: 'Work out' becomes 'Find'."""
    for k in ("prereq", "ido", "wedo", "youdo", "exit"):
        for p in L[k]:
            if p.get("prompt"): p["prompt"] = p["prompt"].replace("Work out", "Find").replace("work out", "find")


# ---------- K money (Qatari dirham coins, plain circles; K to G2 coins read "25 dh") ----------
def kcoins(*groups, gap=18, sep=40):
    """K coin row: plain gray circles labeled "25 dh" (lessons.coins_svg), groups drawn apart."""
    from lessons import coins_svg
    gs = [list(g) for g in groups] if groups and isinstance(groups[0], (list, tuple)) else [list(groups)]
    return coins_svg(gs, gap=gap, sep=sep, grade="Kindergarten").replace("min-height:14mm", "min-height:26mm")


def kmoney(notes=(), coins=()):
    from lessons import money_svg
    return money_svg(notes, coins, gap=18, grade="Kindergarten").replace("min-height:14mm", "min-height:26mm")


def kfr(t):
    """K frame: {B} = box."""
    return f'<p class="frame">{t.replace("{B}", BOX)}</p>'
