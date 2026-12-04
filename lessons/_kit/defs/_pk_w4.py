"""Not a lesson (name starts with _). PK4 warm-up boxes for the 4-box warm-up (Tim, 24 Nov: PK uses the same 4 boxes in a
2x2 grid as other grades). Each function returns one warm-up box (picture-led, one short command, never a bare
calculation); w4(L, boxes) puts 4 boxes on a lesson and rewrites its warm-up notes to match."""
import re
from lessons import _gd
from defs._pk_a import (lettered, one, choose, side, stack, numcards, line_of, grid_of, hand, balance, container, pattern, pos,
                        fiveframe, pkpic, INK)
from defs._pk_b1 import bigsmall, target as _target
from defs._pk_b4 import W, F, die, sky, plate_of, qbox, shape
import svg

GRN = "#3f9b3a"
COLS = {"red": "#d33", "blue": "#2f6fd1", "yellow": "#f2c300", "green": "#3f9b3a"}


PAPER = "#fdfdfd"      # near-white: the sheet takes pure white outlined boxes for write-in cells


def _opts(kinds, s=80, cols=None, gap=22):
    """pictures side by side, each on its own near-white card (to circle one)."""
    cols = cols or [None] * len(kinds)
    return lettered(*[F(one(k, s, c), pad=8) for k, c in zip(kinds, cols)], gap=gap)


def _qbox(s=68):
    return svg._svg(s + 8, s + 8, f'<rect x="4" y="4" width="{s}" height="{s}" rx="10" fill="{PAPER}" stroke="#2f6fd1" stroke-width="3" stroke-dasharray="8 6"/>'
                                  f'<text x="{4+s/2}" y="{4+s*0.72}" font-family="Andika, Lexend, sans-serif" font-size="{s*0.6}" font-weight="700" fill="#2f6fd1" text-anchor="middle">?</text>')


def _pattern(kinds, s=62, gap=10):
    return side(svg._svg(len(kinds) * (s + gap), s + 8,
                "".join(pkpic(k, 4 + s / 2 + i * (s + gap), 4 + s / 2, s) for i, k in enumerate(kinds))), _qbox(s), gap=gap)


def _pl(kind):
    return kind[:-1] + "ies" if kind.endswith("y") and kind[-2] not in "aeiou" else kind + "s"


def _box(q, pic, a, slide, strand, when, topic, help_):
    b = W(q, pic, a, slide, strand, when)
    b["topic"], b["help"] = topic, help_
    return b


# ---------- fluency ----------
def dots(n):
    return _box("Count the dots.", die(n, s=130), str(n), "Count the dots.", "Number", "fluency",
                "counting dots", "touch each dot once; the last number says how many")


def fingers(n):
    # picture fixes (4 Dec): the approved hand set (handoff/mockups/hands/hands.js), not the old block hand
    from defs._hands import ahand
    return _box("Count the fingers.", ahand(n, 140), str(n), "Count the fingers.", "Number", "fluency",
                "counting fingers", "show the same fingers on your hand and count them")


def nextnum(seq):
    nx = seq[-1] + 1
    return _box("Find the next number.", side(numcards(seq, w=64, h=76, fs=50, gap=16, write=False), _qbox(68), gap=16),
                str(nx), f'{", ".join(map(str, seq))}, ... Find the next number.', "Number", "fluency",
                "the next number", "step along a floor number track: the next number is 1 more")


# ---------- before school ----------
def color(kind, colname, others, pos_=1):
    """Circle the <color> <kind>: 3 of the same picture in different colors; the asked color at index pos_."""
    cols = list(others)
    cols.insert(pos_, colname)
    where = ["on the left", "in the middle", "on the right"][pos_]
    return _box(f'Circle the <b>{colname}</b> {kind}.', _opts([kind] * 3, s=80, cols=[COLS[c] for c in cols]),
                f"the {colname} {kind} ({where})", f"Circle the {colname} {kind}.", "Colors", "earlier grade",
                "colors", "point to each color and say its name")


# ---------- matching and sorting (Block 1) ----------
def same(target, kinds, when="last month"):
    i = kinds.index(target)
    where = ["on the left", "in the middle", "on the right"][i] if len(kinds) == 3 else f"number {i + 1}"
    return _box("Circle the one that is the same.", stack(_target(target, 90), _opts(kinds, s=74), gap=26), f"the {target} ({where})",
                "Circle the one that is the same.", "Matching", when, "matching", "hold up a real object; compare its shape and color to find the match")


def more(kind, a, b, word="more", when="last month"):
    big = "left" if (a > b) == (word == "more") else "right"
    return _box(f'Circle the set with <b>{word}</b>.',
                # a compare question: the two sets ARE the choices, so they are circled in place, no letters (DESIGN_RULES 2)
                side(F(grid_of(kind, a, per=3, s=56, gap=12)), F(grid_of(kind, b, per=3, s=56, gap=12)), gap=30),
                f"the set on the {big} ({max(a, b) if word == 'more' else min(a, b)} {_pl(kind)})", f"Circle the set with {word}.",
                "Compare amounts", when, "compare amounts", "line the two sets up one to one: the set with some left over has more")


# ---------- size, mass, capacity (Block 2, Block 8) ----------
def big(kind, word="big", order="bs", when="last month"):
    left = (order == "bs") == (word == "big")
    return _box(f'Circle the <b>{word}</b> {kind}.', bigsmall(kind, big=130, small=64, order=order),
                f"the {word} {kind} (on the {'left' if left else 'right'})", f"Circle the {word} {kind}.", "Size", when,
                "big and small", "stand a big and a small real object side by side")


def heavy(a, b, heavier="right", word="heavier", when="last term"):
    pick = heavier if word == "heavier" else ("left" if heavier == "right" else "right")
    name = b if pick == "right" else a
    return _box(f'Circle the <b>{word}</b> one.', balance(a, b, heavy=heavier),
                f"the {name} (its side is {'down' if word == 'heavier' else 'up'})", f"Circle the {word} one.", "Mass", when,
                "heavier and lighter", "hold one object in each hand: the heavier one pushes the pan down")


def full(kind="cup", word="full", when="last term"):
    ans = "left" if word == "full" else "right"
    return _box(f'Circle the <b>{word}</b> {kind}.', side(container(kind, 1.0, s=140), container(kind, 0.0, s=140), gap=50),
                f"the {word} {kind} (on the {ans})", f"Circle the {word} {kind}.", "Capacity", when,
                "full and empty", "pour water into a real cup up to the top: full")


# ---------- patterns (Block 2) ----------
def pattern_next(kinds, choices, ans, when="last month"):
    i = choices.index(ans)
    where = ["on the left", "in the middle", "on the right"][i]
    return _box("Circle what comes next.", stack(_pattern(kinds), _opts(choices, s=62), gap=22),
                f"the {ans} ({where})", f"{', '.join(kinds)}, ... Circle what comes next.", "Patterns", when,
                "patterns", "say the pattern aloud together and find the part that repeats")


# ---------- numbers ----------
def count(kind, n, nums, when="last month"):
    return _box(f'Count the {_pl(kind)}. Circle the number.',
                stack(line_of(kind, n, s=66, gap=18), numcards(nums, w=64, h=76, fs=50, gap=26, write=False), gap=22),
                str(n), f"Count the {_pl(kind)}. Circle the number.", "Number", when, "counting",
                "put a counter on each picture; the last number says how many")


def one_more(kind, n, nums, when="last week"):
    extra = svg._svg(86, 86, pkpic(kind, 43, 43, 66) +
                     f'<circle cx="43" cy="43" r="40" fill="none" stroke="{GRN}" stroke-width="4" stroke-dasharray="7 5"/>')
    pic = stack(side(line_of(kind, n, s=66, gap=14), extra, gap=34), numcards(nums, w=64, h=76, fs=50, gap=26, write=False), gap=22)
    return _box(f'Count the {_pl(kind)} and 1 more. Circle the number.', pic, str(n + 1),
                f"Count {n} {_pl(kind)} and 1 more. Circle the number.", "Number", when, "1 more",
                "put 1 more real counter and count on from the number you have")


def zero(kind="cookie", n=2, when="last month"):
    return _box("Circle the plate with <b>0</b>.", side(plate_of(n, kind, s=150), plate_of(0, s=150), gap=40),
                "the empty plate (on the right)", "Circle the plate with 0.", "Number", when, "zero",
                "show a real empty plate: nothing on it is 0")


# ---------- shapes, position, time ----------
def shape_pick(target, kinds, name, when="last month"):
    i = kinds.index(target)
    where = ["on the left", "in the middle", "on the right"][i]
    return _box(f'Circle the <b>{name}</b>.', side(*[F(shape(k, s=96)) for k in kinds], gap=24), f"the {name} ({where})",
                f"Circle the {name}.", "Shapes", when, "shapes", "trace each shape with a finger and count its corners")


def position(item, where, ref, other, word=None, when="last month", kind=None, s=None):
    """kind: the picture to draw when it is not the item's name (e.g. "catbody", a whole cat for "cat")."""
    word = word or where
    k = kind or item
    return _box(f'Circle the {item} <b>{word}</b> the {ref}.',
                side(F(pos(k, other, ref, W=170, H=140, s=s)), F(pos(k, where, ref, W=170, H=140, s=s)), gap=24),
                f"the second picture (the {item} is {word} the {ref})", f"Circle the {item} {word} the {ref}.", "Position",
                when, "position", f"put a real {item} {word} a {ref}")


def night(when="last month"):
    return _box("Circle the <b>night</b> picture.", side(sky(True, s=130), sky(False, s=130), gap=30),
                "the picture on the right (the moon)", "Circle the night picture.", "Time", when, "day and night",
                "talk about what we see in the sky at night")


# ---------- put the 4 boxes on a lesson ----------
def w4(L, boxes):
    """4 boxes, easy to hard; rewrites the guide's warm-up line and the warm-up note to match."""
    assert len(boxes) == 4
    out, labels, helps = [], [], []
    for b in boxes:
        b = dict(b)
        topic = b.pop("topic", None) or (b.get("strand") or "").lower()
        h = b.pop("help", None)
        labels.append(f'{topic} ({b.get("when")})' if b.get("when") else topic)
        if h: helps.append(h)
        b.setdefault("calc", False)
        # picture cards only (children circle, nothing is written in): near-white rects, so the sheet does not size the
        # box as a write-in cell and push it to a full row
        b["q"] = re.sub(r'(<rect\b[^>]*?)fill="(?:white|#fff|#ffffff)"', rf'\1fill="{PAPER}"', b["q"])
        out.append(b)
    L["warm4"] = out
    L.setdefault("guide", {})["Warm-up"] = ("<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. "
                                            f"4 minutes. Read every box aloud. Rotate: {', '.join(labels)}.</p>")
    tier = "Read every box aloud. Children point first, then circle. Help: " + "; ".join(helps) + "." if helps else \
        "Read every box aloud. Children point first, then circle."
    L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
                          steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
                          point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder. Ask “How do you know?” so children explain with the picture.",
                          tier2=tier)
    return L


def old(L, i, when):
    """box i made from the old warm rows (low side), for lessons that had no warm4 yet."""
    r = L["warm"][i]["low"]
    doms = L.get("warm_domains", [])
    return dict(r, strand=doms[i] if i < len(doms) else "", when=when, calc=False)
