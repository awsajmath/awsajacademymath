"""Helpers for year batch yb09 (G5 W12 algebra and position, K W13 number lines, addition, fact families, length).
Not auto-loaded as a lesson (name starts with _)."""
import html as _h
from lessons import SBOX


def add_intros(L, **parts):
    """Put the student-facing 'Introduce' line first in each problem's Guide D note.
    add_intros(L, prereq=[...], ido=[...], wedo=[...], youdo=[...], exit=[...]); one string per problem, in order.
    The line goes after the Tools row (same place _gd(intro=...) puts it)."""
    for kind, lines in parts.items():
        probs = L[kind]
        assert len(lines) == len(probs), (L["id"], kind, len(lines), len(probs))
        for p, s in zip(probs, lines):
            g = p.get("guide", "")
            if "<h4>Introduce</h4>" in g:
                continue
            block = f"<h4>Introduce</h4><p>{s}</p>"
            if g.startswith('<div class="gtools"'):
                i = g.index("</div>") + 6
                p["guide"] = g[:i] + block + g[i:]
            else:
                p["guide"] = block + g


def add_tools(L, kind, tools):
    """Give each problem of one part a Tools row (a list per problem; None = leave as it is)."""
    import json
    for p, t in zip(L[kind], tools):
        if not t or p.get("guide", "").startswith('<div class="gtools"'):
            continue
        p["guide"] = f'<div class="gtools" data-tools="{_h.escape(json.dumps(t))}"></div>' + p.get("guide", "")


def pairf(label=""):
    """an ordered pair to write in: ( box , box ), with a label in front."""
    lab = f"<b>{label}</b> " if label else ""
    return f'<p class="frame">{lab}( {SBOX} , {SBOX} )</p>'


def labels_only(s):
    """A picture whose white boxes are labels (arrow names, given numbers), not write-in cells: mark it so the sheet
    does not size it up as if students wrote in those boxes (render_sheet2._cells reads data-cell)."""
    import re
    s = re.sub(r'(<circle\b[^>]*?)fill="(?:white|#fff|#ffffff)"', r'\1fill="#fffffe"', s)   # given numbers in circles: not write-in
    return s.replace('<svg ', '<svg data-cell="0" ', 1)
