"""Short tool-setup builders for the PK best-tools wave (set_best / set_support_tools blocks at the end of PK defs).
Each returns one tool setup dict for lessons/_kit/tools_catalog.py (built and planned keys). Brief:
handoff/team/BESTTOOLS.md (PK and K section). Planned keys here: countmat, flashdots, storymat, matchline, numeralwrite,
partmat, equationbalance, geoboard, partition, sharemat, pour, placescene."""


def _d(k, **kw):
    return dict({"k": k}, **{a: b for a, b in kw.items() if b is not None})


# ---------------------------------------------------------------- built
def TF(c, c2=None, five=None, **k):
    """ten frame (five=True: a five frame); c2 = second color."""
    return _d("tenframe", count=c, count2=c2, five=five, **k)


def FV(c, c2=None, **k):
    return TF(c, c2, five=True, **k)


def FG(n, **k): return _d("fingers", n=n, **k)


def DC(n, layout=None, parts=None, **k): return _d("dotcards", n=n, layout=layout, parts=parts, **k)


def DI(*v, **k):
    return _d("dice", n=1, value=v[0], **k) if len(v) == 1 else _d("dice", n=2, values=list(v), **k)


def NT(a, b, marker=None, hide=None, **k): return _d("numbertrack", **{"from": a}, to=b, marker=marker, hide=hide, **k)


def NC(a, b, hide=None, order=None, **k): return _d("numcards", **{"from": a}, to=b, hide=hide, order=order, **k)


def CT(*t, **k):
    """cube towers: CT(5) one tower of 5, CT(3, 4) two towers."""
    return _d("cube", n=t[0], **k) if len(t) == 1 else _d("cube", towers=list(t), **k)


def CN(n, rows=None, color=None, **k): return _d("counters", n=n, rows=rows, color=color, **k)


def OB(kind, n=None, color=None, **k): return _d("objects", kind=kind, n=n, color=color, **k)


def OBI(*items, **k):
    """picture counters, several kinds: OBI(("apple", 3, "red"), ("apple", 2, "green"))."""
    return _d("objects", items=[dict({"kind": i[0], "n": i[1]}, **({"color": i[2]} if len(i) > 2 else {})) for i in items], **k)


def PW(whole, parts, answer=None, **k): return _d("partwhole", whole=whole, parts=list(parts), answer=answer, **k)


def RK(show, beads=20): return _d("rekenrek", beads=beads, show=show)


def CMP(a, b, **k): return _d("compare", a=a, b=b, **k)


def BAL(left, right): return _d("scale", mode="balance", left=list(left), right=list(right))


def JUG(*levels): return _d("jug", scale=False, jugs=list(levels))


def S2(*shapes, show=None, hide=None, **k): return _d("shapes2d", shapes=list(shapes), show=show, hideNames=hide, **k)


def S3(*shapes, show=None, hide=None, **k): return _d("shapes3d", shapes=list(shapes), show=show, hideNames=hide, **k)


def PB(pieces=None, outline=None, big=None, **k): return _d("patternblocks", pieces=pieces, outline=outline, big=big, **k)


def TG(outline=None, **k): return _d("tangram", outline=outline, **k)


def PAT(pattern, items=None, blanks=None, mistake=None, repeats=None, **k):
    return _d("patternmaker", pattern=pattern, items=items, blanks=blanks, mistake=mistake, repeats=repeats, **k)


def POS(obj="teddy", hide=True): return _d("position", obj=obj, hide=hide)


def UM(*items, mode=None, unit=None, units=None, aligned=None):
    """unit measure: UM(("red", 8, "red"), ("blue", 5, "blue"), mode="height")."""
    return _d("unitmeasure", mode=mode, items=[{"name": i[0], "len": i[1], "color": i[2]} for i in items], unit=unit, units=units, aligned=aligned)


def SORT(items, groups, **k): return _d("sorter", items=list(items), groups=list(groups), **k)


def GMAP(**k): return _d("gridmap", **k)


def TALLY(cats, counts, **k): return _d("tally", cats=list(cats), counts=list(counts), **k)


# ---------------------------------------------------------------- planned (coming soon chips; setup keys from the catalogue)
def CM(n, kind=None, layout=None, **k):
    """countmat: tap each object once to count it (one-to-one + how many)."""
    return _d("countmat", n=n, kind=kind, layout=layout, **k)


def FD(n, style=None, seconds=2, parts=None, **k):
    """flashdots: flash a pattern, then hide it (subitising)."""
    return _d("flashdots", n=n, style=style, seconds=seconds, parts=parts, **k)


def SM(scene, item, start, change=None, action=None, show=None, **k):
    """storymat: act out a number story in a scene."""
    return _d("storymat", scene=scene, item=item, start=start, change=change, action=action, show=show, **k)


def ML(a, b, kind_a=None, kind_b=None, mode=None, spread=None, **k):
    """matchline: match two groups one to one (more, fewer, the same)."""
    return _d("matchline", a=a, b=b, kind_a=kind_a, kind_b=kind_b, mode=mode, spread=spread, **k)


def NW(n, amount=True, style=None): return _d("numeralwrite", n=n, show_amount=amount, style=style)


def MAT(whole, parts, **k):
    """partmat: counters dragged from the whole into the parts and back."""
    return _d("partmat", whole=whole, parts=list(parts), start=k.pop("start", "whole"), **k)


def EB(left, right, show="cubes", answer=None): return _d("equationbalance", left=left, right=right, show=show, answer=answer)


def GB(shapes=None, size=5, show=None, copy=None): return _d("geoboard", size=size, shapes=shapes, show=show, copy=copy)


def PART(shape, parts, **k): return _d("partition", shape=shape, parts=parts, **k)


def PF(shape="square", folds=None, parts=None, **k):
    """paperfold (planned): fold a paper square / strip, unfold, see the parts."""
    return _d("paperfold", shape=shape, folds=folds, parts=parts, **k)


def SH(n, groups=2, kind=None, **k):
    """sharemat (planned): share n things one at a time onto plates; equal, or 1 left over."""
    return _d("sharemat", n=n, groups=groups, kind=kind, **k)


def POUR(containers, levels=None, mode="pour", **k):
    """pour (planned): pour one container into another to compare capacity."""
    return _d("pour", containers=list(containers), levels=levels, mode=mode, **k)


def HUNT(objects, shapes=None, mode="3d", ask=None, **k):
    """shapehunt (planned): everyday objects sorted by the shape inside them (shape laid over the picture)."""
    return _d("shapehunt", mode=mode, shapes=shapes, objects=list(objects), overlay=True, ask=ask, **k)


def SEQ(set_, cards=None, ask=None, order="shuffle"):
    """sequence (planned): order picture cards (first, then, next; day and night)."""
    return _d("sequence", set=set_, cards=cards, ask=ask, order=order)


def PS(scene, items=None, ask=None, hide=True, **k):
    """placescene (planned): a picture scene to drag toys on, under, next to, between ...; from above as a map."""
    return _d("placescene", scene=scene, items=items, ask=ask, hide=hide, **k)
