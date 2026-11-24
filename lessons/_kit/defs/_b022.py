"""Shared helpers for builder b022's G5 W16 lessons (WRM Y6 Autumn Block 3 Step 9, Block 4 Steps 1 and 2):
Multi-step problems, Multiply fractions by integers, Multiply fractions by fractions.
Not a lesson (the leading underscore keeps it from auto-loading). Builds on defs/_b021.py, defs/_b015.py and
defs/_cc_b5.py (imported, never edited).
New here: equal copies of one fraction bar (fraction x integer), an area model grid wrapper (fraction x fraction),
a few tool setups, and Arabic key words for this set."""
import svg
from lessons import BOX, SBOX, choices, _gd  # noqa: F401
from defs._b021 import (E, col, bar, tree, mxw, bubble, frame, vis, guide, finish5, warm_note, M, MIX, FB, NL, NLJ,  # noqa: F401
                        fbars, R, C1, C2, C3, AR4, rect_sides, nm, mixed)
from defs._b015 import lines, pwbar  # noqa: F401
from defs._wk14g5 import coord  # noqa: F401
from defs._cc_b5 import P as _P, area_rect

# Arabic key words (key words only). From the word bank where it has them (via defs/_b021.py AR4). The last four are not
# in the word bank yet: written here, flagged for Tim.
AR = dict(AR4)
AR.update({
    "simplest form": "أبسط صورة (absat sura)",
    "of": "من (min)",
    "calculation": "عملية حسابية ('amaliyya hisabiyya)",
    "area model": "نموذج المساحة (namudhaj al-misaha)",
})
import wordbank as _W
for _t in ["step", "missing", "altogether", "overlap", "half"]:
    if _W.ar(_t):
        AR[_t] = f"{_W.ar(_t)} ({_W.translit(_t)})"


def _arabic(ar):
    return "Arabic: " + ", ".join(f"{w} {AR[w]}" for w in ar) + "."


def P(intro, point, steps, say, student, ell, tier2, watch, tools, ar=(), tell=None, **kw):
    """_cc_b5.P with this set's Arabic list."""
    if ar:
        ell = ell.rstrip(".") + ". " + _arabic(ar)
    return _P(intro, point, steps, say, student, ell, tier2, watch, tools, tell=tell, **kw)


def learn_note(words, point, say, student, tier2, watch, ar=()):
    ell = "Say each word. Students repeat. Point to the picture."
    if ar:
        ell += " " + _arabic(ar)
    return _gd(intro=f"In this part we learn 3 words: {', '.join(words)}.", point=point,
               steps=["Say each word. Students repeat it.", "Point to the picture for each word.", "Read the rule together.",
                      "Say the stem: choral, partner, alone."],
               say=say, student=student, ell=ell, tier2=tier2, watch=watch)


# ---------------------------------------------------------------- pictures
def copies(n, k, d, unit=330, h=42, fs=30, write=False, label=True):
    """n equal copies of the fraction k/d, one bar under another (k/d x n). write=True: blank bars to shade."""
    rows = [R(d, 0 if write else k, lab=(k, d)) for _ in range(n)]
    return fbars(rows, unit=unit, h=h, gap=10, fs=fs, write=write, label=label)


def agrid(a, b, shade=True, W=250, H=250, fs=34):
    """area model: a 1 by 1 square split into a.denominator columns and b.denominator rows; the a x b part shaded
    (shade=False: students shade it). a labels the width, b the height."""
    return area_rect(a, b, shade=shade, W=W, H=H, fs=fs)


# ---------------------------------------------------------------- tools (TOOLS_SPEC.md)
def BM(whole, parts, answer=None, unit=""):
    d = {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": list(parts)}
    if answer is not None:
        d["answer"] = answer
    if unit:
        d["unit"] = unit
    return d


def BC(a_lab, a, b_lab, b, unit=""):
    d = {"k": "barmodel", "mode": "compare", "bars": [{"label": a_lab, "value": a}, {"label": b_lab, "value": b}], "diff": "?"}
    if unit:
        d["unit"] = unit
    return d


def FS(dens, shade=()):
    d = {"k": "fractionstrips", "dens": list(dens)}
    if shade:
        d["shade"] = list(shade)
    return d


def PG(cols, rows, shaded=None):
    """partition tool: a square split into cols columns and rows rows (an area model)."""
    d = {"k": "partition", "shape": "square", "dir": "grid", "parts": cols, "rows": rows}
    if shaded is not None:
        d["shaded"] = shaded
    return d


def MF(whole, num, den, show="both"):
    return {"k": "mixedfrac", "whole": whole, "num": num, "den": den, "show": show}


def MC(col, row=None):
    d = {"k": "multchart", "col": col}
    if row:
        d["row"] = row
    return d


def EG(groups, each):
    return {"k": "equalgroups", "groups": groups, "each": each}


def copies_row(n, k, d, bw=120, h=44, gap=18, write=False, lab=True, fs=22, fill=C1):
    """n equal copies of k/d side by side (one bar each, d parts, k shaded), the fraction under each bar.
    write=True: blank bars to shade (data-write)."""
    from defs._cc_b5 import fr_txt
    b = ""
    for i in range(n):
        x = 6 + i * (bw + gap)
        for j in range(d):
            f = fill if (j < k and not write) else "#fefefe"
            b += f'<rect x="{x + j * bw / d:.1f}" y="6" width="{bw / d:.1f}" height="{h}" fill="{f}" stroke="#222" stroke-width="1.8"/>'
        b += f'<rect x="{x}" y="6" width="{bw}" height="{h}" fill="none" stroke="#222" stroke-width="2.6"/>'
        if lab:
            b += fr_txt(x + bw / 2, 6 + h + fs + 8, k, d, fs)
    H = 6 + h + (fs * 2.3 + 12 if lab else 6)
    out = svg._svg(round(6 + n * (bw + gap) - gap + 6), round(H), b)
    return out.replace('<svg ', '<svg data-write="1" ', 1) if write else out
