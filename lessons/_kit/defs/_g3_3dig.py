"""3-column (H T O) versions of the defs/_yb24.py pictures and tools, for the G3 add / subtract lessons restored and
adapted from 4-digit to 3-digit numbers (off-grade audit, 27 Nov; Tim: "as long as it does not add to our CCSS gaps";
3.NBT.A.2: add and subtract within 1,000). Import AFTER defs._yb24 so these names win:

    from defs._g3_3dig import colm, pvc, PVT, hto

colm / pvc take the same arguments as before but draw H T O only: carry / exch / gets / ring / cross / ghost columns
are given on the 4-column grid (col 0 = Th) as the lesson was written, and shifted here. hto(L) (call last) changes the
words of the finished lesson: "Th H T O" -> "H T O" (support cards from defs._g3gap included)."""
from defs import _yb24

_shift = lambda d: {k - 1: v for k, v in (d or {}).items() if k >= 1}


def colm(top, bot, op="+", ans=None, carry=None, exch=None, gets=(), n=3, **kw):
    return _yb24.colm(top, bot, op, ans=ans, carry=_shift(carry) or None, exch=_shift(exch) or None,
                      gets=tuple(g - 1 for g in gets if g >= 1), n=n, **kw)


def _cells(v):
    return tuple(v[1:]) if isinstance(v, (tuple, list)) and len(v) == 4 else v


def pvc(rows, n=3, sign="+", ring=(), cross=None, ghost=None, **kw):
    rows = [tuple(r[1:]) if len(r) == 4 else tuple(r) for r in rows]
    ring = [(r, c - 1) for r, c in ring if c >= 1]
    cross = {k: _cells(v) for k, v in (cross or {}).items()} or None
    ghost = {k: _cells(v) for k, v in (ghost or {}).items()} or None
    return _yb24.pvc(rows, n=n, sign=sign, ring=ring, cross=cross, ghost=ghost, **kw)


PVT = lambda v, cols=("H", "T", "O"): {"k": "pvchart", "cols": list(cols), "digits": v}

WORDS = [("a Th H T O chart", "an H T O chart"), ("Th H T O", "H T O"), ("Th | H | T | O", "H | T | O"),
         ("4-digit", "3-digit"), ("4-digit", "3-digit")]


def _fix(s):
    for a, b in WORDS:
        s = s.replace(a, b)
    return s


def hto(o):
    """change the words in every string of a finished lesson (dicts, lists, tuples), in place where possible."""
    if isinstance(o, dict):
        for k, v in list(o.items()):
            if k in ("id", "slug", "guide_url", "wrm", "guide_src"): continue
            o[k] = hto(v)
        return o
    if isinstance(o, list):
        for i, v in enumerate(o): o[i] = hto(v)
        return o
    if isinstance(o, tuple):
        return tuple(hto(v) for v in o)
    if isinstance(o, str):
        t = _fix(o)
        if t == o: return o
        if hasattr(o, "kw"):                     # keep a guide's fields (str subclass)
            n = type(o)(t)
            n.kw = o.kw
            return n
        return t
    return o
