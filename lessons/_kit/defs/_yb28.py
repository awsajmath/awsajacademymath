"""Helpers for year batch yb28 (G3 W09: subtract two 4-digit numbers with more than one exchange, checking strategies;
G4 W09: growing shape patterns, emergent features, follow a rule, multiples of 10, 100 and 1,000; G5 W09: common
multiples, common factors, mental calculations and estimation, multiply and divide decimals in context).
Not a lesson (the leading underscore keeps it from auto-loading).

upgrade28(L, ...) brings an older lesson to the 24 Nov design in place: 4-box spaced warm-up (warm4), the student
line, an "Introduce" line first in every problem note, a Tools row with each problem's own numbers, landscape
answer boxes, and the guide's Warm-up / Sheet text for the new sheet. swap() replaces one problem and its note
(used to add the CCSS test formats: multiple choice, circle all that apply, true / false, explain why)."""
import html as _h
import json
from lessons import BOX, SBOX, _gd
from defs._yb09 import add_intros, add_tools  # noqa: F401
from defs._yb22 import tf_rows, mc, calc, PV, big_boxes  # noqa: F401
from defs._yb18 import finish_warm, Wm  # noqa: F401


def fr(t):
    """one sentence frame line; {B} = a landscape answer box."""
    return f'<p class="frame">{t.replace("{B}", BOX)}</p>'


def big(t):
    return f'<p class="big">{t.replace("{B}", BOX)}</p>'


def circ(items):
    """items to circle (circle all that apply): plain choice chips, no letters."""
    return '<p class="choices">' + ''.join(f'<span class="ch">{o}</span>' for o in items) + '</p>'


def note(tools=None, **k):
    """a full Guide D note (intro first) with an optional Tools row."""
    g = _gd(**k)
    if tools:
        g = f'<div class="gtools" data-tools="{_h.escape(json.dumps(tools))}"></div>' + g
    return g


def swap(L, sec, i, prob, **n):
    """replace problem i of a section, with its new note (n = _gd fields, tools=[...])."""
    prob = dict(prob)
    prob["guide"] = note(**n)
    L[sec][i] = prob


def learn_intro(L, line):
    g = L.get("learn_guide", "")
    if "<h4>Introduce</h4>" not in g:
        L["learn_guide"] = f"<h4>Introduce</h4><p>{line}</p>" + g


def upgrade28(L, warm4, student_intro, warm_tier2, intros, tools=None):
    """intros = {"prereq": [...], "ido": [...], ...} one student line per problem (problems already given a full
    note by swap() keep theirs); tools = {"prereq": [[tool, ...], ...], ...}."""
    finish_warm(L, warm4, warm_tier2)
    L["student_intro"] = student_intro
    add_intros(L, **intros)
    for sec, t in (tools or {}).items():
        add_tools(L, sec, t)
    learn_intro(L, student_intro)
    big_boxes(L)
    g = L.get("guide", {})
    if "Sheet" in g:
        g["Sheet"] = g["Sheet"].replace("warm-up (one side)", "the 4 warm-up boxes")
    for sec in ("prereq", "ido", "wedo", "youdo", "exit"):
        for p in L[sec]:
            if p.get("multistep") or p.get("work") is True:
                p["calc"] = False
    return L


def NL(a, b, step=None, jumps=None, **k):
    t = {"k": "numberline", "from": a, "to": b}
    if step: t["step"] = step
    if jumps: t["jumps"] = jumps
    t.update(k)
    return t


def MC(col=None, hit=None):
    t = {"k": "multchart"}
    if col: t["col"] = col
    if hit: t["hit"] = hit
    return t


def HS(**k):
    t = {"k": "hundred"}
    t.update(k)
    return t


COLT = lambda a, b, op="-": {"k": "column", "op": op, "a": a, "b": b, "mode": "steps"}
GRID = {"k": "grid"}


def fillpics(L, secs=("ido", "wedo", "youdo", "exit"), skip=()):
    """let write-in pictures (step tables, chains, tracks) grow to fill their cell like any picture: their cells are
    marked data-cell="0" so the sheet does not hold them at the number-space size (they stay big enough to write in)."""
    from defs._yb18 import nc
    for sec in secs:
        for i, p in enumerate(L[sec]):
            if (sec, i) in skip or not p.get("svg"):
                continue
            p["svg"] = nc(p["svg"]).replace(' data-write="1"', '')
