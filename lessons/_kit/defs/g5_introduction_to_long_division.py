"""Grade 5 · Introduction to long division.
Sources: WRM Y6 Autumn Block 2 Step 11 teaching slides, worksheet, answers, true or false, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). Long division by a 2-digit number, no remainders: list the multiples of the divisor,
then Divide, Multiply, Subtract, Bring down (DMSB), one place at a time. Pictures are our own: long division on
squared paper (bracket, quotient on top, the subtract rows, blue bring-down arrows), the expanded "chunking" layout
(× 40, then × 6) and a number track of the divisor's multiples. CCSS test item (5.NBT.B.6, NBT Q7): 578 ÷ 34 = 17 and
2,924 ÷ 68 = 43 with the bracket. Test formats: circle all that apply, multiple choice, True / False with "Explain",
multi-step word problems with a working grid, QR money. Year build yb74."""
import svg
from defs._yb74 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, cq, T, INK, RED, BLU, svgw)

GRIDC = "#b9d3ea"
QCOL = "#1f6fb2"


# ---------------------------------------------------------------- long division pictures
def ld_steps(dividend, dv):
    """the compact long division of dividend ÷ dv, place by place. Returns (qdig {col: digit}, rows, rem, first) where
    rows = [(kind, value, end_col, brought_cols)] in order: kind "p" = a multiple to subtract (with − and a line under),
    "r" = what is left with the next digit brought down."""
    ds = [int(c) for c in str(dividend)]
    n = len(ds)
    qdig, rows = {}, []
    r, started, first = 0, False, None
    pend = None                                   # index in rows of the "what is left" row being built
    for i, d in enumerate(ds):
        r = r * 10 + d
        if not started and r < dv and i < n - 1:
            continue
        if not started:
            started, first = True, i
        q = r // dv
        qdig[i] = q
        if q == 0:
            if i < n - 1:
                r_next = r * 10 + ds[i + 1]
                if pend is not None:
                    k, v, e, br = rows[pend]
                    rows[pend] = (k, r_next, i + 1, br + [i + 1])
                continue
            break
        p = q * dv
        rows.append(("p", p, i, []))
        r -= p
        if i < n - 1:
            rows.append(("r", r * 10 + ds[i + 1], i + 1, [i + 1]))
        else:
            rows.append(("r", r, i, []))
        pend = len(rows) - 1
    return qdig, rows, r, first


def ldiv(dividend, dv, show="all", upto=None, mult=0, mblank=(), cell=52, fs=32, spare=0, arrows=True, rbox=None):
    """long division on squared paper: dv in 2 squares on the left, the bracket over the dividend, the quotient on
    the top row. show: "all" (every digit), "none" (an empty grid to write in, the right size), "first" (only the first
    multiply and subtract shown). upto: show only the first `upto` work rows (and their quotient digits).
    mult: a number track of the first `mult` multiples of dv above (mblank = which multiples, 1-based, are blank).
    The remainder (if any) sits after the quotient as "r 7"; rbox forces the 2 "r" squares on (None = only if r > 0)."""
    s = str(dividend)
    n = len(s)
    qdig, rows, rem, first = ld_steps(dividend, dv)
    if show == "none":
        upto = 0
    elif show == "first":
        upto = 2
    nshow = len(rows) if upto is None else upto
    has_r = rem > 0 if rbox is None else rbox
    ncol = 2 + n + (2 if has_r else 0)
    nrow = 2 + len(rows) + spare
    top = 0
    body = ""
    tw = 0
    if mult:
        bw = max(cell * 1.25, len(str(dv * mult)) * fs * 0.62 + 16)
        th = cell * 1.05
        for k in range(1, mult + 1):
            x = 4 + (k - 1) * bw
            body += f'<rect x="{x:.1f}" y="4" width="{bw:.1f}" height="{th:.1f}" fill="#fff7d6" stroke="{INK}" stroke-width="2"/>'
            if k not in mblank:
                body += T(x + bw / 2, 4 + th / 2 + fs * 0.34, f"{dv * k:,}", fs * 0.9)
        tw = mult * bw + 8
        top = th + 22
    ox, oy = 4, 4 + top
    X = lambda c: ox + (2 + c) * cell          # left edge of dividend column c
    for r_ in range(nrow):
        for c_ in range(ncol):
            body += (f'<rect x="{ox + c_ * cell}" y="{oy + r_ * cell}" width="{cell}" height="{cell}" fill="white" '
                     f'stroke="{GRIDC}" stroke-width="1.5"/>')
    mid = lambda r_: oy + r_ * cell + cell / 2 + fs * 0.35
    # divisor, bracket, dividend
    for j, ch in enumerate(str(dv).rjust(2)):
        if ch.strip():
            body += T(ox + j * cell + cell / 2, mid(1), ch, fs)
    body += (f'<path d="M {X(0)} {oy + 2 * cell - 3} Q {X(0) + 9} {oy + 1.5 * cell} {X(0)} {oy + cell} L {X(n) + 2} {oy + cell}" '
             f'fill="none" stroke="#222" stroke-width="3.6"/>')
    for j, ch in enumerate(s):
        body += T(X(j) + cell / 2, mid(1), ch, fs)
    # quotient
    shown_cols = set()
    for k, (kind, v, e, br) in enumerate(rows[:nshow]):
        if kind == "p":
            shown_cols.add(e)
    if nshow >= len(rows) and show != "none":
        shown_cols = set(qdig)
    for c, q in qdig.items():
        if c in shown_cols:
            body += T(X(c) + cell / 2, mid(0), str(q), fs, fill=QCOL)
    if has_r:
        body += T(X(n) + cell / 2, mid(0), "r", fs, fill="#222")
        if rem > 0 and nshow >= len(rows) and show != "none":
            body += T(X(n + 1) + cell / 2, mid(0), str(rem), fs, fill=QCOL)
    # work rows
    for k, (kind, v, e, br) in enumerate(rows):
        rr = 2 + k
        if k >= nshow:
            continue
        txt = str(v)
        for j, ch in enumerate(txt):
            c = e - (len(txt) - 1) + j
            body += T(X(c) + cell / 2, mid(rr), ch, fs, fill=RED if kind == "p" else INK)
        if kind == "p":
            body += T(ox + 1.5 * cell, mid(rr), "−", fs, fill="#222")
            c0 = e - (len(txt) - 1)
            y = oy + (rr + 1) * cell
            body += f'<line x1="{X(c0) - 4}" y1="{y}" x2="{X(e + 1) + 4}" y2="{y}" stroke="#222" stroke-width="3"/>'
        if arrows and br:
            for c in br:
                xa = X(c) + cell - 9
                y1, y2 = oy + 2 * cell - 6, oy + rr * cell + 8
                body += (f'<line x1="{xa}" y1="{y1}" x2="{xa}" y2="{y2 - 8}" stroke="{BLU}" stroke-width="3"/>'
                         f'<polygon points="{xa},{y2} {xa - 6},{y2 - 12} {xa + 6},{y2 - 12}" fill="{BLU}"/>')
    Wd = max(ox + ncol * cell + 4, tw)
    Hd = oy + nrow * cell + 4
    return svgw(Wd, Hd, body, write=(nshow < len(rows) or show == "none" or bool(mblank)))


def chunk(dividend, dv, parts, cell=52, fs=32):
    """the expanded layout: dividend, then − dv × part (the multiple, with "(× 40)" beside it) and what is left, for each
    part. parts = [40, 6]. The answer is the sum of the parts (shown on top)."""
    s = str(dividend)
    n = len(s)
    nrow = 2 + 2 * len(parts)
    ncol = 2 + n
    ox, oy = 4, 4
    X = lambda c: ox + (2 + c) * cell
    mid = lambda r_: oy + r_ * cell + cell / 2 + fs * 0.35
    body = ""
    for r_ in range(nrow):
        for c_ in range(ncol):
            body += (f'<rect x="{ox + c_ * cell}" y="{oy + r_ * cell}" width="{cell}" height="{cell}" fill="white" '
                     f'stroke="{GRIDC}" stroke-width="1.5"/>')
    for j, ch in enumerate(str(dv).rjust(2)):
        if ch.strip():
            body += T(ox + j * cell + cell / 2, mid(1), ch, fs)
    body += (f'<path d="M {X(0)} {oy + 2 * cell - 3} Q {X(0) + 9} {oy + 1.5 * cell} {X(0)} {oy + cell} L {X(n) + 2} {oy + cell}" '
             f'fill="none" stroke="#222" stroke-width="3.6"/>')
    for j, ch in enumerate(s):
        body += T(X(j) + cell / 2, mid(1), ch, fs)
    ans = str(sum(parts)).rjust(n)
    for j, ch in enumerate(ans):
        if ch.strip():
            body += T(X(j) + cell / 2, mid(0), ch, fs, fill=QCOL)
    left = dividend
    for k, p in enumerate(parts):
        m = dv * p
        left -= m
        r1, r2 = 2 + 2 * k, 3 + 2 * k
        for j, ch in enumerate(str(m).rjust(n)):
            if ch.strip():
                body += T(X(j) + cell / 2, mid(r1), ch, fs, fill=RED)
        body += T(ox + 1.5 * cell, mid(r1), "−", fs, fill="#222")
        body += T(X(n) + 14, mid(r1), f"(× {p})", fs * 0.85, fill=BLU, anchor="start")
        y = oy + (r1 + 1) * cell
        body += f'<line x1="{X(0) - 4}" y1="{y}" x2="{X(n) + 4}" y2="{y}" stroke="#222" stroke-width="3"/>'
        for j, ch in enumerate(str(left).rjust(n)):
            if ch.strip():
                body += T(X(j) + cell / 2, mid(r2), ch, fs)
    return svgw(X(n) + 4 + fs * 2.9, oy + nrow * cell + 4, body)


def mtrack(dv, k=9, blanks=(), cell=60, fs=30, per=None):
    """a number track of the first k multiples of dv (per boxes a row); blanks (1-based) are empty to fill."""
    per = per or k
    bw = max(cell * 1.2, len(str(dv * k)) * fs * 0.62 + 18)
    h = cell * 1.1
    body = ""
    for i in range(1, k + 1):
        r_, c_ = divmod(i - 1, per)
        x, y = 4 + c_ * bw, 4 + r_ * (h + 14)
        body += f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{h:.1f}" fill="{"white" if i in blanks else "#fff7d6"}" stroke="{INK}" stroke-width="2.4"/>'
        if i not in blanks:
            body += T(x + bw / 2, y + h / 2 + fs * 0.35, f"{dv * i:,}", fs)
    nr = (k + per - 1) // per
    return svgw(8 + min(k, per) * bw, nr * (h + 14) - 6, body, write=bool(blanks))


def mlist(dv, k=9):
    return ", ".join(f"{dv * i:,}" for i in range(1, k + 1))


# ---------------------------------------------------------------- answers are checked here
for a_, b_, q_ in [(598, 13, 46), (589, 19, 31), (4320, 32, 135), (741, 13, 57), (578, 34, 17), (2924, 68, 43), (273, 13, 21),
                   (442, 13, 34), (943, 23, 41), (832, 16, 52), (3264, 32, 102), (589, 19, 31), (899, 31, 29), (2852, 23, 124),
                   (6480, 18, 360), (2730, 35, 78), (2418, 31, 78), (2088, 24, 87), (2142, 17, 126)]:
    assert a_ == b_ * q_, (a_, b_, q_)

COL = lambda a, b: {"k": "column", "op": "÷", "a": a, "b": b, "mode": "steps"}
DMSB = "Divide, Multiply, Subtract, Bring down."

WARM4 = [
    calc("72 ÷ 8 =", "9", "Division facts", "fluency"),
    calc("848 ÷ 4 =", "212", "Short division", "last week"),
    Wm(wq("Round 356,812 to the nearest 1,000.") + big("{B}"), "357,000", "Round 356,812 to the nearest 1,000.", "Rounding", "last month"),
    Wm(wq("A rectangle is 9 cm long and 6 cm wide. Find the area.") + big("Area = {B} cm²"), "54 cm²",
       "A rectangle is 9 cm by 6 cm. Find the area.", "Area", "last term"),
]

L = dict(
    id="G5_Introduction_to_long_division", warm_h=30, check_h=46,
    tools=["column", "multchart", "pvchart", "grid"],
    grade="Grade 5",
    title="Introduction to long division",
    ican="I can divide by a 2-digit number with long division.",
    ccss="5.NBT.B.6",
    wrm="WRM Year 6 · Autumn Block 2 · Step 11",
    prereq=[
        dict(q=wq("Complete the multiples of 13.", mtrack(13, 8, blanks=(4, 5, 6, 7, 8), per=4)), a="52, 65, 78, 91, 104",
             slide="Multiples of 13: 13, 26, 39, ___, ___, ___, ___, ___"),
        calc("13 × 40 =", "520", "Multiply by tens", "check"),
        calc("846 ÷ 3 =", "282", "Short division", "check"),
    ],
    intro=dict(
        vocab=[("divisor", "the number we divide by"), ("multiple", "a number in the times table of the divisor"),
               ("long division", "Divide, Multiply, Subtract, Bring down (DMSB)")],
        svg=ldiv(589, 19, mult=6),
        rule="List the multiples of the divisor. Then Divide, Multiply, Subtract, Bring down. Repeat for each digit.",
        stem="___ tens divided by ___ is ___ with a remainder of ___. I exchange it into ___ ones.",
    ),
    ido=[
        dict(prompt="Find 598 ÷ 13. Take away 13 × 40, then 13 × 6.", svg=chunk(598, 13, [40, 6]), a="40 + 6 = 46",
             notes="13 × 40 = 520. 598 − 520 = 78. 13 × 6 = 78. 78 − 78 = 0. 40 + 6 = 46."),
        dict(prompt="Find 589 ÷ 19. Use the multiples of 19.", svg=ldiv(589, 19, mult=6), a="31",
             notes="58 tens ÷ 19 = 3 tens r 1. 19 × 3 = 57. 58 − 57 = 1. Bring down 9: 19. 19 ÷ 19 = 1. 0 left."),
        dict(prompt="Find 4,320 ÷ 32. Use the multiples of 32.", svg=ldiv(4320, 32, mult=6), a="135",
             notes="43 ÷ 32 = 1 r 11. Bring down 2: 112. 112 ÷ 32 = 3 r 16. Bring down 0: 160. 160 ÷ 32 = 5. 0 left."),
    ],
    wedo=[
        dict(prompt="Finish 741 ÷ 13. Multiples of 13: " + mlist(13, 7) + ".", svg=ldiv(741, 13, show="first"), a="57",
             notes="74 − 65 = 9. Bring down 1: 91. 13 × 7 = 91. 0 left. 741 ÷ 13 = 57."),
        dict(prompt="Divide 578 ÷ 34. Use long division. Multiples of 34: " + mlist(34, 8) + ".", svg=ldiv(578, 34, show="none"), a="17",
            notes="57 ÷ 34 = 1 r 23. Bring down 8: 238. 34 × 7 = 238. 0 left."),
        dict(prompt="Circle all the cards with the same answer.", work=mc(["2,730 ÷ 35", "2,088 ÷ 24", "2,418 ÷ 31"]),
             a="a) and c): both are 78 (2,088 ÷ 24 = 87)"),
        dict(prompt="Divide 2,924 ÷ 68. Use long division. Multiples of 68: " + mlist(68, 5) + ".", svg=ldiv(2924, 68, show="none"), a="43",
            notes="292 ÷ 68 = 4 r 20. Bring down 4: 204. 68 × 3 = 204. 0 left."),
    ],
    youdo=[
        dict(prompt="Divide 273 ÷ 13. Multiples of 13: " + mlist(13, 4) + ".", svg=ldiv(273, 13, show="none"), a="21", stars=1),
        dict(prompt="Divide 442 ÷ 13. Multiples of 13: " + mlist(13, 5) + ".", svg=ldiv(442, 13, show="none"), a="34", stars=1),
        dict(stars=1, prompt="Complete the multiples of 23.", svg=mtrack(23, 8, blanks=(4, 5, 6, 7, 8), per=4), a="92, 115, 138, 161, 184"),
        dict(prompt="Divide 943 ÷ 23. Multiples of 23: " + mlist(23, 5) + ".", svg=ldiv(943, 23, show="none"), a="41", stars=2),
        dict(stars=2, prompt="Khawla says 832 ÷ 16 = 52. Circle True or False. Explain.", work=TF + fr("16 × 52 = {B}"),
             a="True: 16 × 52 = 832"),
        dict(stars=2, prompt="A bus trip costs QR 3,264. 32 students share the cost equally. How much does each student pay?",
             work=fr("QR {B}"), a="QR 102 (3,264 ÷ 32)", multistep=True),
        dict(stars=3, prompt="A flag needs 19 stars and 31 hearts. Amir has 589 stars and 899 hearts. How many flags can Amir make?",
             work=fr("{B} flags"), a="29 flags (stars: 589 ÷ 19 = 31; hearts: 899 ÷ 31 = 29)", multistep=True),
        dict(stars=3, prompt="Find the missing number. 2,852 ÷ ___ = 124. Circle it.", work=mc(["21", "23", "32"]),
             a="b) 23 (124 × 23 = 2,852)"),
    ],
    exit=[
        dict(prompt="Divide 714 ÷ 42. Use long division.", svg=ldiv(714, 42, show="none"), a="17", wide=True),
        dict(wide=True, prompt="6,120 ÷ 17 = 360. Find the missing number. 6,480 ÷ ___ = 360.", work=fr("{B}"),
             a="18 (360 × 18 = 6,480)"),
    ],
)
# Extra Practice (Tim, 16 Dec): new problems that always go on the Extra Practice sheet
for a_, b_, q_ in [(352, 11, 32), (504, 12, 42), (864, 24, 36), (672, 28, 24), (3978, 17, 234)]:
    assert a_ == b_ * q_, (a_, b_, q_)
L["youdo"] += [
    dict(stars=1, extra=True, prompt="Divide 352 ÷ 11. Multiples of 11: " + mlist(11, 4) + ".", svg=ldiv(352, 11, show="none"), a="32"),
    dict(stars=1, extra=True, prompt="Divide 504 ÷ 12. Multiples of 12: " + mlist(12, 5) + ".", svg=ldiv(504, 12, show="none"), a="42"),
    dict(stars=2, extra=True, prompt="Divide 864 ÷ 24. Multiples of 24: " + mlist(24, 6) + ".", svg=ldiv(864, 24, show="none"), a="36"),
    dict(stars=2, extra=True, prompt="Hamad pays QR 672 for 28 football shirts. Each shirt costs the same. How much is 1 shirt?",
         work=fr("QR {B}"), a="QR 24 (672 ÷ 28)", multistep=True),
    dict(stars=3, extra=True, prompt="A ferry carries 3,978 people in 17 trips. The same number of people go on each trip. How many people go on each trip?",
         work=fr("{B} people"), a="234 people (3,978 ÷ 17)", multistep=True),
]
L["student_intro"] = "In this lesson we will divide by a 2-digit number. We use long division: Divide, Multiply, Subtract, Bring down."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, place value counters for box 2, a number line in 1,000s for box 3 and squared paper for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 2 · Step 11 · Introduction to long division"
L["guide_url"] = "https://drive.google.com/file/d/128fHcEHG-932qzG7dZ14-xRE8UCTWWhU/view"
L["guide"] = guide(
    one="We divide by a 2-digit number with long division: list the multiples of the divisor, then Divide, Multiply, Subtract, Bring down, one place at a time.",
    dnm="list the multiples first. Every step is D, M, S, B. Nothing is left at the end today (no remainders yet).",
    model="Long division on squared paper with a number track of the divisor's multiples above it; the expanded layout (× 40, then × 6) first.",
    avoid="Rushing to the compact layout before the expanded one is secure; guessing multiples; skipping the subtraction.",
    strands=["division facts (fluency)", "short division (last week)", "rounding (last month)", "area (last term)"],
    checks=["Multiples of 13: 52, 65, 78, 91, 104.", "13 × 40 = 520.", "846 ÷ 3 = 282."],
    gate="if students cannot list the multiples of 13 quickly, stop. Build the list together: add 13 each time, check with 13 × 10 = 130.",
    vocab=[("divisor", "the number we divide by"), ("multiple", "a number in the times table of the divisor"),
           ("long division", "Divide, Multiply, Subtract, Bring down (DMSB)")],
    words=["“Write the multiples of the divisor first. Which one fits?”", "“Divide, multiply, subtract, then bring the next digit down.”",
           "“How many tens? Multiply back. Subtract. What is left?”", "“Exchange the tens that are left into ones: bring down.”"],
    routine="List the multiples, D (which multiple fits?), M (write it), S (subtract), B (bring down the next digit), repeat, check: 0 left.",
    route=["List the multiples of 13.", "Expanded: 598 − 13 × 40 = 78, 78 − 13 × 6 = 0, so 46.", "Name the cycle: D, M, S, B.",
           "Compact layout with place value words: 589 ÷ 19.", "4-digit: 4,320 ÷ 32, one more place.", "Check: multiply back."],
    ido_watch=["<b>Wrong multiple:</b> “Look at the list. What is the biggest one that fits?”",
               "<b>No bring down:</b> “Follow the blue arrow. Bring the next digit down.”"],
    talk="Partner A says the step letter (“D”, “M”, “S”, “B”). Partner B does it on the squared paper. Swap each digit.",
    wedo_watch=["<b>Misaligned digits:</b> “1 digit in each square. Which column is this?”",
                "<b>Circles only 1 card:</b> “Check every card. Circle all with the same answer.”"],
    stuck="Give a forced choice: “34 × 7 or 34 × 8?” Cover all but the line you are on.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Word problems have a grid to work on.",
    skip="Protect: D, M, S, B on a 3-digit ÷ 2-digit (★). Leave the flags problem and the missing number (★★★) until the method is secure.",
    exits=["714 ÷ 42 = 17.", "6,480 ÷ 18 = 360."],
    show="Show a finished 589 ÷ 19. “Point to where we divided, multiplied, subtracted and brought down. Why does it end in 0?”",
    stems="“___ tens divided by ___ is ___ with a remainder of ___.” “The remainder is exchanged into ___ ones.” “There is 0 left, so it divides exactly.”",
    support="Squared paper, the multiples track, the column method tool (÷), place value counters.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: divisor, multiple and long division.",
                      point="589 ÷ 19: 58 tens ÷ 19 = 3 tens r 1. The 1 ten left is exchanged for 10 ones, so 19 ones. 19 ÷ 19 = 1. So 31.",
                      ell="Point to 19: “divisor”. Point to the track: “multiples”. Students echo “Divide, Multiply, Subtract, Bring down.”",
                      student="“58 tens divided by 19 is 3 tens with a remainder of 1.” Choral, partner, alone.",
                      tier2="Place value counters: exchange the 1 ten left for 10 ones, so they see why we bring down.",
                      watch="Students who write 3 above the 5. Response: “Is 5 big enough for 19? Use 58 tens.”")

attach(L, {
    "prereq": [
        N("In this problem we list multiples of 13.", "Add 13 each time: 39 + 13 = 52, then 65, 78, 91, 104. The list is the times table of 13.",
          ["Start at 39.", "Add 13: 52.", "Keep adding 13."], "Frame: “The next multiple is ___.”", "Count on 10, then 3, on a number line.",
          "Adding 10 only. Response: “Add 13: 10 and 3.”", tools=[{"k": "numberline", "from": 0, "to": 110, "step": 1, "labels": [0, 13, 26, 39, 52, 65, 78, 91, 104]}]),
        N("In this problem we multiply by tens.", "13 × 40 is 13 × 4 = 52, then × 10 = 520.", ["13 × 4 = 52.", "× 10: 520."],
          "Frame: “13 × 40 = ___.”", "Place value chart: digits move 1 place left.", "Writing 52. Response: “That is × 4. Now × 10.”",
          tools=[{"k": "pvchart", "digits": 520}]),
        N("In this problem we use short division.", "8 hundreds ÷ 3 = 2 r 2. Exchange: 24 tens ÷ 3 = 8. 6 ÷ 3 = 2. 282.",
          ["8 ÷ 3 = 2 r 2.", "24 ÷ 3 = 8.", "6 ÷ 3 = 2."], "Frame: “___ ÷ 3 = ___ r ___.”", "Place value counters in 3 groups.",
          "Writing 2 r 2 and stopping. Response: “Exchange the 2 hundreds into tens.”", tools=[COL(846, 3)]),
    ],
    "ido": [
        N("In this problem we take away big multiples.", "598 ÷ 13: take away 40 thirteens (520), 78 is left. 78 is 6 thirteens. 40 + 6 = 46.",
          ["13 × 40 = 520.", "598 − 520 = 78.", "13 × 6 = 78.", "40 + 6 = 46."], "Frame: “I take away ___ groups of 13.”",
          "Use the multiples list; cover the rows you have not done.", "Adding 520 + 78. Response: “Count the groups: 40 and 6.”",
          say="“How many 13s can I take away? 40. What is left?”", tools=[COL(598, 13)]),
        N("In this problem we use long division.", "58 tens ÷ 19 = 3 tens r 1. Exchange the 1 ten: 19 ones. 19 ÷ 19 = 1. 589 ÷ 19 = 31.",
          ["D: 58 ÷ 19 = 3.", "M: 19 × 3 = 57.", "S: 58 − 57 = 1.", "B: bring down 9: 19.", "D: 19 ÷ 19 = 1."],
          "Frame: “58 tens divided by 19 is 3 tens with a remainder of 1.”", "Place value counters: exchange 1 ten for 10 ones.",
          "Writing 3 above the 5. Response: “5 is too small. Use 58 tens.”", say="“Divide, Multiply, Subtract, Bring down.”", tools=[COL(589, 19)]),
        N("In this problem we divide a 4-digit number.", "Same cycle, one more place. 43 ÷ 32 = 1 r 11. 112 ÷ 32 = 3 r 16. 160 ÷ 32 = 5. 135.",
          ["43 ÷ 32 = 1, 11 left.", "Bring down 2: 112. 32 × 3 = 96, 16 left.", "Bring down 0: 160. 32 × 5 = 160."],
          "Frame: “I subtract the multiple, then bring down the next digit.”", "Highlight the multiple used on the track each time.",
          "Stopping at 13. Response: “Are there more digits? Bring the next one down.”", tools=[COL(4320, 32)]),
    ],
    "wedo": [
        N("In this problem we finish a long division.", "74 − 65 = 9. Bring down 1: 91. 91 is 13 × 7. 0 left. 57.",
          ["S: 74 − 65 = 9.", "B: 91.", "D: 91 ÷ 13 = 7.", "M: 91. S: 0."], "Frame: “I bring down the ___.”",
          "Point to each step on a DMSB card.", "Forgetting to subtract. Response: “D, M, then S. Subtract first.”", tools=[COL(741, 13)]),
        N("In this problem we divide 578 by 34.", "57 ÷ 34 = 1, 23 left. Bring down 8: 238. 34 × 7 = 238. 578 ÷ 34 = 17.",
          ["List: 34, 68, 102, 136, 170 ... 238.", "D, M, S: 57 − 34 = 23.", "B: 238.", "238 ÷ 34 = 7."], "Frame: “There is 0 left, so it divides exactly.”",
          "Extend the multiples list together to 34 × 7.", "Choosing 34 × 6 = 204. Response: “What is left? 34. Does 34 fit once more? Yes: use 1 more.”",
          tools=[COL(578, 34)]),
        N("In this problem we circle all the cards with the same answer.", "Divide each: 2,730 ÷ 35 = 78, 2,088 ÷ 24 = 87, 2,418 ÷ 31 = 78. So a) and c).",
          ["Divide each card.", "Compare the answers.", "Circle all with the same answer."], "Frame: “___ and ___ both make ___.”",
          "Share the 3 cards across 3 partners.", "Mixing up 78 and 87. Response: “Read the digits in order: tens, then ones.”"),
        N("In this problem we divide 2,924 by 68.", "292 ÷ 68 = 4, 20 left. Bring down 4: 204. 68 × 3 = 204. 43.",
          ["29 is too small. Use 292.", "68 × 4 = 272. 20 left.", "B: 204. 68 × 3 = 204."], "Frame: “292 tens divided by 68 is 4 tens.”",
          "Multiples list of 68 on a card.", "Writing 4 above the 2 (hundreds). Response: “Which digit did you divide into? Write it above.”",
          tools=[COL(2924, 68)]),
    ],
    "youdo": [
        N("In this problem we divide 273 by 13.", "27 ÷ 13 = 2, 1 left. Bring down 3: 13. 13 ÷ 13 = 1. 21.",
          ["D: 27 ÷ 13 = 2.", "M: 26. S: 1.", "B: 13. D: 1."], "Frame: “27 tens divided by 13 is 2 tens.”",
          "Multiples track; cover all but the line you are on.", "Writing 2 r 1 and stopping. Response: “Bring the 3 down.”",
          tell="“Use the track. D, M, S, B.”", tools=[COL(273, 13)]),
        N("In this problem we divide 442 by 13.", "44 ÷ 13 = 3, 5 left. Bring down 2: 52. 52 = 13 × 4. 34.",
          ["D: 44 ÷ 13 = 3.", "M: 39. S: 5.", "B: 52. D: 4."], "Frame: “44 tens divided by 13 is 3 tens with 5 left.”",
          "Multiples track.", "Choosing 13 × 4 = 52 for 44. Response: “Is 52 more than 44? Use the one before.”",
          tell="“Pick the biggest multiple that fits.”", tools=[COL(442, 13)]),
        N("In this problem we list multiples of 23.", "Add 23 each time: 69 + 23 = 92, 115, 138, 161, 184.",
          ["Start at 69.", "Add 20, then 3.", "Write each one."], "Frame: “69 + 23 = ___.”", "Number line: jump 20, then 3.",
          "Adding 20 only. Response: “Add 23: 20 and 3.”", tell="“Add 23 each time. Check: 23 × 5 = 115.”"),
        N("In this problem we divide 943 by 23.", "94 ÷ 23 = 4, 2 left. Bring down 3: 23. 23 ÷ 23 = 1. 41.",
          ["D: 94 ÷ 23 = 4.", "M: 92. S: 2.", "B: 23. D: 1."], "Frame: “94 tens divided by 23 is 4 tens with 2 left.”",
          "Multiples track.", "Writing 4 r 2. Response: “There is still a digit. Bring it down.”", tell="“Keep going until no digits are left.”",
          tools=[COL(943, 23)]),
        N("In this problem we check with multiplication.", "Division and multiplication are inverses: 16 × 52 = 832, so 832 ÷ 16 = 52 is true.",
          ["Multiply 16 × 52.", "16 × 50 = 800. 16 × 2 = 32.", "800 + 32 = 832: True."], "Frame: “It is true because 16 × 52 = ___.”",
          "Area model for 16 × 52.", "Dividing again from the start. Response: “Multiply back. It is faster.”", tell="“Multiply back to check.”"),
        N("In this problem we share a cost.", "QR 3,264 shared by 32: 32 ÷ 32 = 1, 6 is too small (0), 64 ÷ 32 = 2. QR 102.",
          ["D: 32 ÷ 32 = 1.", "B: 6. 6 ÷ 32 = 0: write 0.", "B: 64 ÷ 32 = 2."], "Point to “equally”. Frame: “Each student pays QR ___.”",
          "Squared paper; write the 0 in the tens.", "Writing 12 (no 0). Response: “What did you write above the 6?”",
          tell="“Equally means divide. Write a 0 when it does not fit.”", tools=[COL(3264, 32)]),
        N("In this problem we find how many flags.", "Stars: 589 ÷ 19 = 31 flags. Hearts: 899 ÷ 31 = 29 flags. Hearts run out first, so 29 flags.",
          ["589 ÷ 19 = 31.", "899 ÷ 31 = 29.", "Pick the smaller: 29."], "Frame: “Stars make ___ flags. Hearts make ___ flags.”",
          "Grid: 1 division on each side.", "Answering 31. Response: “Are there enough hearts for 31 flags?”",
          tell="“2 divisions. Then pick the smaller.”", reveals="Plans a multi-step problem.", tools=[COL(899, 31)]),
        N("In this problem we find a missing divisor.", "124 × ___ = 2,852. Estimate: 120 × 20 = 2,400, 120 × 30 = 3,600: between. 124 × 23 = 2,852.",
          ["Estimate between 20 and 30.", "Try 124 × 23.", "2,852: circle b)."], "Frame: “124 × ___ = 2,852.”",
          "Try each choice with the column method tool.", "Picking 32. Response: “124 × 32 is more than 3,600. Too big.”",
          tell="“Multiply back to test each choice.”", reveals="Uses the inverse to reason."),
        N("In this problem we divide 352 by 11.", "35 ÷ 11 = 3, 2 left. Bring down 2: 22. 22 ÷ 11 = 2. 32.",
          ["D: 35 ÷ 11 = 3.", "M: 33. S: 2.", "B: 22. D: 2."], "Frame: “35 tens divided by 11 is 3 tens with 2 left.”",
          "Multiples track; cover all but the line you are on.", "Writing 3 r 2 and stopping. Response: “Bring the 2 down.”",
          tell="“Use the track. D, M, S, B.”", tools=[COL(352, 11)]),
        N("In this problem we divide 504 by 12.", "50 ÷ 12 = 4, 2 left. Bring down 4: 24. 24 = 12 × 2. 42.",
          ["D: 50 ÷ 12 = 4.", "M: 48. S: 2.", "B: 24. D: 2."], "Frame: “50 tens divided by 12 is 4 tens with 2 left.”",
          "Multiples track.", "Choosing 12 × 5 = 60 for 50. Response: “Is 60 more than 50? Use the one before.”",
          tell="“Pick the biggest multiple that fits.”", tools=[COL(504, 12)]),
        N("In this problem we divide 864 by 24.", "86 ÷ 24 = 3, 14 left. Bring down 4: 144. 24 × 6 = 144. 36.",
          ["D: 86 ÷ 24 = 3.", "M: 72. S: 14.", "B: 144. D: 144 ÷ 24 = 6."], "Frame: “86 tens divided by 24 is 3 tens with 14 left.”",
          "Multiples track.", "Subtracting 86 − 72 as 16. Response: “Check: 72 + 14 = 86.”", tell="“Subtract carefully. Then bring down.”",
          tools=[COL(864, 24)]),
        N("In this problem we share a cost.", "QR 672 shared by 28 shirts: 67 ÷ 28 = 2, 11 left. Bring down 2: 112. 28 × 4 = 112. QR 24.",
          ["D: 67 ÷ 28 = 2.", "M: 56. S: 11.", "B: 112. D: 4."], "Point to “each shirt costs the same”. Frame: “1 shirt costs QR ___.”",
          "Write the multiples of 28 on the grid first.", "Multiplying 672 × 28. Response: “We share the cost. Which operation?”",
          tell="“The same cost for each: divide.”", tools=[COL(672, 28)]),
        N("In this problem we divide a 4-digit number.", "3,978 ÷ 17: 39 ÷ 17 = 2, 5 left. Bring down 7: 57. 17 × 3 = 51, 6 left. Bring down 8: 68. 17 × 4 = 68. 234 people.",
          ["D: 39 ÷ 17 = 2. M: 34. S: 5.", "B: 57. D: 3. M: 51. S: 6.", "B: 68. D: 4. 0 left."], "Frame: “Each trip carries ___ people.”",
          "Write the multiples of 17 on the grid first.", "Stopping at 23. Response: “Are there more digits? Bring the next one down.”",
          tell="“List the multiples of 17 first.”", reveals="Uses long division in a word problem with a 3-digit answer.", tools=[COL(3978, 17)]),
    ],
    "exit": [
        N("In this problem we divide 714 by 42.", "71 − 42 = 29. Bring down 4: 294. 42 × 7 = 294. 17.", ["D, M, S.", "B: 294.", "D: 7."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 1 r 29. Note it.", reveals="The full DMSB cycle."),
        N("In this problem we reason from a known division.", "360 × 17 = 6,120. 6,480 − 6,120 = 360, so 360 × 18 = 6,480. The missing number is 18.",
          ["6,480 is 360 more.", "1 more group of 360.", "17 + 1 = 18."], "Read the question aloud.", "Read aloud.",
          "Writing 17. Note it.", reveals="Reasons with multiplication and division."),
    ],
})


# ---- 26 Nov additions: support card on every problem, warm-up guides, tools pre-loaded with each problem's numbers ----
from lessons import _gd as _gdl


def SC(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _support(L, cards, warm):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = getattr(g, "kw", None)
            if kw is not None:
                kw = dict(kw, support=s); kw.setdefault("tools", s["tools"])
                g2 = type(g)(_gdl(**kw)); g2.kw = kw; p["guide"] = g2
            else:
                p["guide"] = ("" if "gtools" in g else _gdl(tools=s["tools"])) + g + _gdl(support=s)
    assert len(warm) == 4
    L["warm4_guides"] = [_gdl(**w) for w in warm]
    for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

def _ld(n, d):
    q = n // d
    parts = []; r = n; 
    for pv in (1000, 100, 10, 1):
        k = (r // (d * pv)) * pv
        if k: parts.append(k); r -= k * d
    chunks = " + ".join(f"{d} × {k:,} = {d * k:,}" for k in parts)
    return SC([f"Show {n:,} with place value counters.", f"Take away groups of {d}, the biggest first: {chunks}.", f"Count the groups: {' + '.join(f'{k:,}' for k in parts)} = {q}."],
              [f"Write the multiples of {d}: {', '.join(f'{d * i:,}' for i in range(1, 6))} ...", f"Bar of {n:,} cut into chunks of {d} × {parts[0]:,}" + (f" and {d} × {parts[1]:,}" if len(parts) > 1 else "") + ".", f"Check: {q} × {d} = {n:,}."],
              "“Long division takes away the biggest groups of the divisor first, place by place. What is left is exchanged into the next place.”",
              [COL(n, d), {"k": "numberline", "from": 0, "to": d * 10, "step": d, "labels": "all"}])
def _mult(d, upto):
    return SC([f"Make sticks of {d} cubes (or {d // 10} ten rods and {d % 10} ones).", f"Add one more stick each time and count: {', '.join(str(d * i) for i in range(1, upto + 1))}."],
              [f"Number line from 0 to {d * upto}: jumps of {d}.", f"Each jump: + {d // 10 * 10}, then + {d % 10}."], f"“Multiples of {d} go up by {d} each time.”",
              [{"k": "numberline", "from": 0, "to": d * upto, "step": d, "labels": "all"}, {"k": "multchart", "upTo": 12}])
_support(L, {
    "prereq": [_mult(13, 8),
               SC(["Make 13 with 1 ten rod and 3 ones. Make 4 of them: 52.", "Make it 10 times bigger: every one becomes a ten, so 52 tens = 520."], ["Area model 13 by 40: 10 × 40 = 400 and 3 × 40 = 120.", "400 + 120 = 520."],
                  "“× 40 is × 4, then × 10.”", [{"k": "array", "rows": 13, "cols": 4, "showTotal": True}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 520}]),
               SC(["Show 846 with counters. Share into 3 groups.", "8 hundreds: 2 each, 2 left: exchange for 20 tens. 24 tens: 8 each. 6 ones: 2 each."], ["Bar of 846 in 3 equal parts: 282 each."],
                  "“Share each place. Exchange what is left into the next place.”", [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 846}, COL(846, 3)])],
    "ido": [_ld(598, 13), _ld(589, 19), _ld(4320, 32)],
    "wedo": [_ld(741, 13), _ld(578, 34),
             SC(["Divide each card with the column method tool, or count in 35s, 24s and 31s.", "Write each answer on a sticky note on the card."], ["Line up the 3 answers: 78, 87, 78.", "Same answer: a) and c)."],
                "“Read the answer digits carefully: 78 is not 87.”", [COL(2730, 35), COL(2088, 24), COL(2418, 31)]),
             _ld(2924, 68)],
    "youdo": [_ld(273, 13), _ld(442, 13), _mult(23, 8), _ld(943, 23),
              SC(["Make 16 × 52 as an area model with base-10 pieces: 10 × 50, 10 × 2, 6 × 50, 6 × 2.", "500 + 20 + 300 + 12 = 832."], ["Area model 16 by 52.", "832 = 832, so True."],
                 "“Multiply back to check a division.”", [{"k": "column", "op": "x", "a": 52, "b": 16}]),
              _ld(3264, 32),
              SC(["Make 31 star groups of 19 from 589 stars, and 29 heart groups of 31 from 899 hearts.", "Each flag needs both: hearts run out after 29 flags."],
                 ["Two bars: stars make 31 flags, hearts make 29.", "The shorter bar wins: 29."], "“We can only make as many flags as the part that runs out first.”",
                 [COL(589, 19), COL(899, 31)]),
              SC(["Try each card: build 124 × 21, 124 × 23, 124 × 32 with the column tool.", "Only 124 × 23 makes 2,852."], ["Number line: 124 × 20 = 2,480, 124 × 30 = 3,720. 2,852 is between: try 23."],
                 "“Division and multiplication undo each other.”", [{"k": "column", "op": "x", "a": 124, "b": 23}, COL(2852, 23)]),
              _ld(352, 11), _ld(504, 12), _ld(864, 24), _ld(672, 28), _ld(3978, 17)],
    "exit": [_ld(714, 42),
             SC(["360 groups of 17 make 6,120.", "6,480 is 360 more: one more of each group, so 18 in each."], ["Bar: 6,120 + 360 = 6,480.", "17 + 1 = 18."], "“Use what you know: one more in each of the 360 groups.”",
                [{"k": "barmodel", "mode": "partwhole", "whole": 6480, "parts": [6120, 360]}, COL(6480, 18)])],
}, [
    dict(intro="In this box we use a division fact.", point="72 ÷ 8 asks how many 8s make 72: 9 × 8 = 72, so 9.", steps=["Think: 8 × ___ = 72.", "8 × 9 = 72: 9."],
         ell="Frame: “72 divided by 8 is ___.”", tier2="Multiplication chart: find 72 in the 8 column.", watch="Writing 8 or 7. Response: “Count in 8s to 72.”",
         tools=[{"k": "multchart", "col": 8}],
         support=SC(["Take 72 counters. Make groups of 8.", "Count the groups: 9."], ["Array of 9 rows of 8."], "“Division undoes multiplication.”",
                    [{"k": "array", "rows": 9, "cols": 8, "showTotal": True}])),
    dict(intro="In this box we use short division.", point="Share each place: 8 hundreds ÷ 4 = 2, 4 tens ÷ 4 = 1, 8 ones ÷ 4 = 2: 212.", steps=["8 ÷ 4 = 2.", "4 ÷ 4 = 1.", "8 ÷ 4 = 2."],
         ell="Frame: “848 divided by 4 is ___.”", tier2="Place value counters in 4 groups.", watch="Writing 2,12. Response: “One digit for each place.”",
         tools=[COL(848, 4)],
         support=SC(["Show 848 with counters. Share into 4 groups.", "Each group: 2 hundreds, 1 ten, 2 ones."], ["Bar of 848 in 4 equal parts: 212."], "“Share each place equally.”",
                    [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 848}, COL(848, 4)])),
    dict(intro="In this box we round to the nearest thousand.", point="356,812 is between 356,000 and 357,000; 812 is past halfway (500), so 357,000.",
         steps=["Find the thousands on each side.", "Halfway is 356,500.", "356,812 is past halfway: 357,000."], ell="Frame: “356,812 rounds to ___.”", tier2="Number line 356,000 to 357,000.",
         watch="Writing 356,000 or 360,000. Response: “Nearest thousand: which is closer?”",
         tools=[{"k": "numberline", "from": 356000, "to": 357000, "step": 100, "labels": [356000, 356500, 357000], "marks": [356812]}],
         support=SC(["Show 356,812 on a place value chart.", "Look at the hundreds: 8 hundreds is more than 5 hundreds: round up."], ["Number line 356,000 to 357,000. Mark 356,812: nearer 357,000."],
                    "“Round to the closer thousand.”", [{"k": "numberline", "from": 356000, "to": 357000, "step": 100, "labels": [356000, 356500, 357000], "marks": [356812]}])),
    dict(intro="In this box we find the area of a rectangle.", point="6 rows of 9 squares: 9 × 6 = 54 cm².", steps=["9 × 6 = 54.", "Write cm²."], ell="Frame: “The area is ___ cm².”",
         tier2="Squared paper: draw 9 by 6.", watch="Writing 30 (the perimeter). Response: “Area is inside: multiply.”", tools=[{"k": "array", "rows": 6, "cols": 9, "showTotal": True}],
         support=SC(["Cover a 9 by 6 rectangle with 1 cm squares.", "6 rows of 9: 54."], ["Array 6 by 9: 54."], "“Area counts the squares inside.”",
                    [{"k": "array", "rows": 6, "cols": 9, "showTotal": True}])),
])

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# column areamodel numberline multchart pvchart (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8}, {"k": "array", "rows": 9, "cols": 8, "showTotal": True}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 8, "area": 72, "answer": 9}],
        [{"k": "column", "op": "÷", "a": 848, "b": 4, "mode": "steps"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 848}, {"k": "base10", "a": 848, "op": "show"}],
        [{"k": "numberline", "from": 356000, "to": 357000, "step": 100, "labels": [356000, 356500, 357000], "marks": [356812]}, {"k": "zoomline", "n": "356,812", "round": "1000"}, {"k": "pvchart", "digits": "356,812", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}],
        [{"k": "array", "rows": 6, "cols": 9, "showTotal": True}, {"k": "multchart", "col": 9, "hit": [6, 9]}, {"k": "areamodel", "a": 6, "b": 9, "split": [[6], [5, 4]]}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 110, "step": 1, "labels": [0, 13, 26, 39, 52, 65, 78, 91, 104]}, {"k": "multchart", "upTo": 12}],
        [{"k": "column", "op": "x", "a": "13", "b": "40", "mode": "steps"}, {"k": "areamodel", "a": 13, "b": 40, "split": "place"}, {"k": "numberline", "from": 500, "to": 600, "step": 10, "labels": "ends", "marks": [520]}],
        [{"k": "column", "op": "÷", "a": 846, "b": 3, "mode": "steps"}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 3, "area": 846, "answer": 282}, {"k": "numberline", "from": 800, "to": 900, "step": 10, "labels": "ends", "marks": [846]}],
    ],
    "ido": [
        [{"k": "column", "op": "÷", "a": 598, "b": 13, "mode": "steps"}, {"k": "numberline", "from": 0, "to": 130, "step": 13, "labels": "all"}, {"k": "pvchart", "digits": "598", "cols": ["H", "T", "O"]}],
        [{"k": "column", "op": "÷", "a": 589, "b": 19, "mode": "steps"}, {"k": "numberline", "from": 0, "to": 190, "step": 19, "labels": "all"}, {"k": "pvchart", "digits": "589", "cols": ["H", "T", "O"]}],
        [{"k": "column", "op": "÷", "a": 4320, "b": 32, "mode": "steps"}, {"k": "numberline", "from": 0, "to": 320, "step": 32, "labels": "all"}, {"k": "pvchart", "digits": "4320", "cols": ["Th", "H", "T", "O"]}],
    ],
    "wedo": [
        [{"k": "column", "op": "÷", "a": 741, "b": 13, "mode": "steps"}, {"k": "numberline", "from": 0, "to": 130, "step": 13, "labels": "all"}, {"k": "pvchart", "digits": "741", "cols": ["H", "T", "O"]}],
        [{"k": "column", "op": "÷", "a": 578, "b": 34, "mode": "steps"}, {"k": "numberline", "from": 0, "to": 340, "step": 34, "labels": "all"}, {"k": "pvchart", "digits": "578", "cols": ["H", "T", "O"]}],
        [{"k": "column", "op": "÷", "a": 2730, "b": 35, "mode": "steps"}, {"k": "pvchart", "digits": "2730", "cols": ["Th", "H", "T", "O"]}],
        [{"k": "column", "op": "÷", "a": 2924, "b": 68, "mode": "steps"}, {"k": "numberline", "from": 0, "to": 680, "step": 68, "labels": "all"}, {"k": "pvchart", "digits": "2924", "cols": ["Th", "H", "T", "O"]}],
    ],
    "youdo": [
        [{"k": "column", "op": "÷", "a": 273, "b": 13, "mode": "steps"}, {"k": "numberline", "from": 0, "to": 130, "step": 13, "labels": "all"}, {"k": "pvchart", "digits": "273", "cols": ["H", "T", "O"]}],
        [{"k": "column", "op": "÷", "a": 442, "b": 13, "mode": "steps"}, {"k": "numberline", "from": 0, "to": 130, "step": 13, "labels": "all"}, {"k": "pvchart", "digits": "442", "cols": ["H", "T", "O"]}],
        [{"k": "numberline", "from": 0, "to": 184, "step": 23, "labels": "all"}, {"k": "multchart", "upTo": 12}],
        [{"k": "column", "op": "÷", "a": 943, "b": 23, "mode": "steps"}, {"k": "numberline", "from": 0, "to": 230, "step": 23, "labels": "all"}, {"k": "pvchart", "digits": "943", "cols": ["H", "T", "O"]}],
        [{"k": "column", "op": "x", "a": 52, "b": 16}, {"k": "areamodel", "a": 52, "b": 16, "split": "place"}, {"k": "pvchart", "digits": "52", "cols": ["T", "O"]}],
        [{"k": "column", "op": "÷", "a": 3264, "b": 32, "mode": "steps"}, {"k": "numberline", "from": 0, "to": 320, "step": 32, "labels": "all"}, {"k": "pvchart", "digits": "3264", "cols": ["Th", "H", "T", "O"]}],
        [{"k": "column", "op": "÷", "a": 899, "b": 31, "mode": "steps"}, {"k": "pvchart", "digits": "899", "cols": ["H", "T", "O"]}],
        [{"k": "column", "op": "x", "a": 124, "b": 23}, {"k": "areamodel", "a": 124, "b": 23, "split": "place"}, {"k": "pvchart", "digits": "124", "cols": ["H", "T", "O"]}],
        [{"k": "column", "op": "÷", "a": 352, "b": 11, "mode": "steps"}, {"k": "numberline", "from": 0, "to": 110, "step": 11, "labels": "all"}, {"k": "pvchart", "digits": "352", "cols": ["H", "T", "O"]}],
        [{"k": "column", "op": "÷", "a": 504, "b": 12, "mode": "steps"}, {"k": "numberline", "from": 0, "to": 120, "step": 12, "labels": "all"}, {"k": "pvchart", "digits": "504", "cols": ["H", "T", "O"]}],
        [{"k": "column", "op": "÷", "a": 864, "b": 24, "mode": "steps"}, {"k": "numberline", "from": 0, "to": 240, "step": 24, "labels": "all"}, {"k": "pvchart", "digits": "864", "cols": ["H", "T", "O"]}],
        [{"k": "column", "op": "÷", "a": 672, "b": 28, "mode": "steps"}, {"k": "numberline", "from": 0, "to": 280, "step": 28, "labels": "all"}, {"k": "barmodel", "mode": "share", "total": 672, "groups": 28, "each": "?", "answer": 24}],
        [{"k": "column", "op": "÷", "a": 3978, "b": 17, "mode": "steps"}, {"k": "numberline", "from": 0, "to": 170, "step": 17, "labels": "all"}, {"k": "pvchart", "digits": "3978", "cols": ["Th", "H", "T", "O"]}],
    ],
    "exit": [
        [{"k": "column", "op": "÷", "a": 714, "b": 42, "mode": "steps"}, {"k": "numberline", "from": 0, "to": 420, "step": 42, "labels": "all"}, {"k": "pvchart", "digits": "714", "cols": ["H", "T", "O"]}],
        [{"k": "column", "op": "÷", "a": 6480, "b": 18, "mode": "steps"}, {"k": "pvchart", "digits": "6480", "cols": ["Th", "H", "T", "O"]}, {"k": "barbuilder", "story": "6,120 ÷ 17 = 360. Find the missing number. 6,480 ÷ ___ = 360.", "target": {"mode": "partwhole", "whole": 6480, "parts": [6120, 360], "k": "barmodel"}}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 72, "rows": 8}, {"k": "array", "rows": 9, "cols": 8, "showTotal": True}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 848}, {"k": "column", "op": "÷", "a": 848, "b": 4, "mode": "steps"}),
        ({"k": "pvchart", "digits": "356,812", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 356000, "to": 357000, "step": 100, "labels": [356000, 356500, 357000], "marks": [356812]}),
        ({"k": "counters", "n": 54, "rows": 9}, {"k": "array", "rows": 6, "cols": 9, "showTotal": True}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 0, "to": 104, "step": 13, "labels": "all"}, {"k": "multchart", "upTo": 12}),
        ({"k": "base10", "a": 520, "op": "show"}, {"k": "areamodel", "a": 13, "b": 40, "split": "place"}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 846}, {"k": "column", "op": "÷", "a": 846, "b": 3, "mode": "steps"}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": "598", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": 598, "b": 13, "mode": "steps"}),
        ({"k": "pvchart", "digits": "589", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": 589, "b": 19, "mode": "steps"}),
        ({"k": "pvchart", "digits": "4320", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "÷", "a": 4320, "b": 32, "mode": "steps"}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": "741", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": 741, "b": 13, "mode": "steps"}),
        ({"k": "pvchart", "digits": "578", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": 578, "b": 34, "mode": "steps"}),
        ({"k": "pvchart", "digits": "2730", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "÷", "a": 2730, "b": 35, "mode": "steps"}),
        ({"k": "pvchart", "digits": "2924", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "÷", "a": 2924, "b": 68, "mode": "steps"}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": "273", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": 273, "b": 13, "mode": "steps"}),
        ({"k": "pvchart", "digits": "442", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": 442, "b": 13, "mode": "steps"}),
        ({"k": "numberline", "from": 0, "to": 184, "step": 23, "labels": "all"}, {"k": "multchart", "upTo": 12}),
        ({"k": "pvchart", "digits": "943", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": 943, "b": 23, "mode": "steps"}),
        ({"k": "pvchart", "digits": "52", "cols": ["T", "O"]}, {"k": "areamodel", "a": 52, "b": 16, "split": "place"}),
        ({"k": "pvchart", "digits": "3264", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "÷", "a": 3264, "b": 32, "mode": "steps"}),
        ({"k": "pvchart", "digits": "589", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": 589, "b": 19, "mode": "steps"}),
        ({"k": "pvchart", "digits": "124", "cols": ["H", "T", "O"]}, {"k": "column", "op": "x", "a": 124, "b": 23}),
        ({"k": "pvchart", "digits": "352", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": 352, "b": 11, "mode": "steps"}),
        ({"k": "pvchart", "digits": "504", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": 504, "b": 12, "mode": "steps"}),
        ({"k": "pvchart", "digits": "864", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": 864, "b": 24, "mode": "steps"}),
        ({"k": "pvchart", "digits": "672", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": 672, "b": 28, "mode": "steps"}),
        ({"k": "pvchart", "digits": "3978", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "÷", "a": 3978, "b": 17, "mode": "steps"}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": "714", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": 714, "b": 42, "mode": "steps"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 6480, "parts": [6120, 360]}, {"k": "column", "op": "÷", "a": 6480, "b": 18, "mode": "steps"}),
    ],
})
