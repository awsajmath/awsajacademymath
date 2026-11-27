"""Short constructors for best-tool setups in PK lessons (best tools wave, list best_PK_b.txt; brief:
handoff/team/BESTTOOLS.md). Each returns one tool setup dict (keys: TOOLS_CATALOG.md). Used at the end of each def with
lessons.set_best and lessons.set_support_tools."""


def _d(k, **kw):
    return dict({"k": k}, **{a: b for a, b in kw.items() if b is not None})


# ---- counting and amounts
def OB(kind, n, color=None, size=None):                        # picture counters: one kind
    return {"k": "objects", "items": [{a: b for a, b in dict(kind=kind, n=n, color=color, size=size).items() if b is not None}]}


def OBS(*items):                                                # picture counters: (kind, n[, color[, size]]) ...
    out = []
    for it in items:
        d = dict(kind=it[0], n=it[1])
        if len(it) > 2 and it[2]: d["color"] = it[2]
        if len(it) > 3 and it[3]: d["size"] = it[3]
        out.append(d)
    return {"k": "objects", "items": out}


CM = lambda n, kind="counter", layout="line", **k: _d("countmat", n=n, kind=kind, layout=layout, **k)        # planned
CT = lambda n, rows=None, color="red": _d("counters", n=n, color=color, rows=rows)
TF = lambda n, n2=None, five=None: _d("tenframe", count=n, count2=n2, five=five)
TF5 = lambda n, n2=None: _d("tenframe", count=n, count2=n2, five=True)
FG = lambda n, hide=None: _d("fingers", n=n, hide=hide)
DC = lambda n, layout="dice", parts=None: _d("dotcards", n=n, layout=layout, parts=parts)
FD = lambda n, style="dice", parts=None, seconds=2: _d("flashdots", n=n, style=style, parts=parts, seconds=seconds)  # planned
DI = lambda *v, **k: _d("dice", n=len(v), values=list(v), **k)
NC = lambda a, b, hide=None, order=None: _d("numcards", **{"from": a}, to=b, hide=hide, order=order)
NT = lambda a, b, marker=None, hide=None: _d("numbertrack", **{"from": a}, to=b, marker=marker, hide=hide)
NW = lambda n, amount=True: _d("numeralwrite", n=n, show_amount=amount)                                       # planned
CU = lambda *t: {"k": "cube", "towers": list(t)}
RK = lambda show, beads=20: _d("rekenrek", beads=beads, show=show)
HU = lambda end=100, **k: _d("hundred", end=end, **k)
NL = lambda a, b, **k: _d("numberline", **{"from": a}, to=b, **k)
CS = lambda step=1, **k: _d("countingstick", step=step, **k)                                                  # planned

# ---- compare, part-whole, stories
ML = lambda a, b, ka="counter", kb=None, mode=None, spread=None: _d("matchline", a=a, b=b, kind_a=ka, kind_b=kb or ka, mode=mode, spread=spread)  # planned
CP = lambda a, b, towers=None: _d("compare", a=a, b=b, towers=towers)
PW = lambda whole, parts, answer=None: _d("partwhole", whole=whole, parts=list(parts), answer=answer)
PMAT = lambda whole, parts, **k: _d("partmat", whole=whole, parts=list(parts), **k)                            # planned
SM = lambda scene, item, start, change, action, show=None: _d("storymat", scene=scene, item=item, start=start, change=change, action=action, show=show)  # planned
EG = lambda groups, each, total=None, item=None, answer=None: _d("equalgroups", groups=groups, each=each, total=total, item=item, answer=answer)
BAR = lambda **k: _d("barmodel", **k)

# ---- patterns, sorting, matching
PM = lambda pattern, items="objects", repeats=None, blanks=None, mistake=None: _d("patternmaker", pattern=pattern, items=items, repeats=repeats, blanks=blanks, mistake=mistake)
_ACT = {"A": "clap", "B": "stamp", "C": "tap", "D": "jump", "E": "click"}
AP = lambda pattern, repeats=2, blanks=None, show=None, mistake=None, acts=None: _d("actionpattern", pattern=pattern, actions=list(acts) if acts else [_ACT[c] for c in pattern], repeats=repeats, blanks=blanks, show=show, mistake=mistake)  # planned
SO = lambda items, groups, sort=None, answers=None: _d("sorter", items=items, groups=groups, sort=sort, answers=answers)
VE = lambda rules, items, type="venn": _d("venn", rules=rules, items=items, type=type)                         # planned

# ---- shape and space
S2 = lambda *shapes, show=None, hide=None: _d("shapes2d", shapes=list(shapes), show=show, hideNames=hide)
S3 = lambda *shapes, show=None, hide=None: _d("shapes3d", shapes=list(shapes), show=show, hideNames=hide)
PB = lambda pieces=None, outline=None, big=None: _d("patternblocks", pieces=pieces, outline=outline, big=big)
TG = lambda outline=None: _d("tangram", outline=outline)
GB = lambda shapes, size=5, show=None: _d("geoboard", size=size, shapes=shapes, show=show)                      # planned
NETS = lambda shape="cube", **k: _d("nets", shape=shape, **k)                                                   # planned
POS = lambda obj="teddy", hide=None: _d("position", obj=obj, hide=hide)
TU = lambda turn="quarter", **k: _d("turns", turn=turn, **k)
GM = lambda **k: _d("gridmap", **k)
TV = lambda items, cols=4, rows=4, view="both", **k: _d("topview", items=items, cols=cols, rows=rows, view=view, **k)  # planned
SYM = lambda **k: _d("symmetry", **k)                                                                          # planned

# ---- measures and time
SC = lambda left, right: {"k": "scale", "mode": "balance", "left": list(left), "right": list(right)}
BAL = lambda left, right: {"k": "balance", "left": list(left), "right": list(right)}
EQB = lambda left, right, show="cubes", **k: _d("equationbalance", left=left, right=right, show=show, **k)     # planned
JG = lambda *levels: {"k": "jug", "scale": False, "jugs": list(levels)}
UM = lambda items, mode=None, unit="cubes", **k: _d("unitmeasure", mode=mode, items=[dict(name=a, len=b, color=c) for a, b, c in items], unit=unit, **k)
CL = lambda time, **k: _d("clock", time=time, **k)
CAL = lambda **k: _d("calendar", **k)
TM = lambda: {"k": "timer"}
SQ = lambda cards, mode=None, **k: _d("sequencecards", cards=list(cards), mode=mode, **k)                      # planned
RD = lambda rods=None, trains=None, **k: _d("numrods", rods=rods, trains=trains, **k)                          # planned


# ---- reuse a problem's own tool setups (already pre-loaded with its values): own() = the note's tools row,
#      card() = its support card's tools row. sec "warm" takes the warm-up box index.
def _note(L, sec, i):
    if sec == "warm":
        W = L.get("warm4") or []; wg = list(L.get("warm4_guides") or [])
        own_g = W[i].get("guide") if isinstance(W[i], dict) else ""
        return str(own_g or (wg[i] if i < len(wg) else "") or "")
    return str(L[sec][i].get("guide", ""))


def _row(html, sup):
    import json, html as H, tools_catalog as TC
    m = TC.GSUP_RE.search(html)
    src = (m.group(0) if m else "") if sup else TC.GSUP_RE.sub("", html)
    t = TC.GTOOLS_RE.search(src)
    return json.loads(H.unescape(t.group(1))) if t else []


def own(L, sec, i, j=0, **over):
    t = dict(_row(_note(L, sec, i), False)[j]); t.update(over); return t


def card(L, sec, i, j=0, **over):
    t = dict(_row(_note(L, sec, i), True)[j]); t.update(over); return t
