"""Grade 3 · 12 times-table and division facts.
Sources: WRM Y4 Autumn Block 4 (Multiplication and division A) Step 10 teaching slides, worksheet, answers, true or
false, TA pre-teach and its Guide D teaching guide (Curriculum Hub). 12 is 10 and 2, so n × 12 = n × 10 + n × 2; also
n × 12 is double n × 6. Division by 12 as grouping (how many 12s?) and sharing (how many in each?). Pictures are our
own: base 10 (1 ten rod and 2 ones per 12), place value counters in rows of 10, 1, 1, egg boxes of 12, bar models.
CCSS test item (3.OA.C.7, OA Q10): a mixed × and ÷ fact check to 12 × 12 in the exit ticket. Test formats: multiple
choice, "circle all that apply", True / False with "Explain", multi-step word problems with a working grid, QR
money. Year build yb74."""
import svg
from defs._yb74 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, cq, T, INK, RED, BLU,
                        nc)

YROD = "#f2c300"
TEN_C, ONE_C = "#f2c300", "#e04a3a"
MCH = lambda c: {"k": "multchart", "col": c}
EQG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e, "total": g * e}
ARR = lambda r, c: {"k": "array", "rows": r, "cols": c, "split": 10, "showTotal": True}
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)


# ---------------------------------------------------------------- pictures (this lesson only)
def rod(x, y, s=22):
    """a base 10 ten rod standing up: 10 small squares, top-left at (x, y)."""
    b = ""
    for i in range(10):
        b += f'<rect x="{x}" y="{y + i * s}" width="{s}" height="{s}" fill="{YROD}" stroke="{INK}" stroke-width="1.5"/>'
    return b


def cube1(x, y, s=22):
    return f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{ONE_C}" stroke="{INK}" stroke-width="1.5"/>'


def twelves(n, s=22, gap=34):
    """n lots of 12 in base 10: each 12 is 1 ten rod with 2 ones beside its foot."""
    gw = s * 2 + 8
    b = ""
    for k in range(n):
        x = 6 + k * (gw + gap)
        b += rod(x, 6, s)
        b += cube1(x + s + 8, 6 + 8 * s, s) + cube1(x + s + 8, 6 + 9 * s, s)
    return nc(svg._svg(12 + n * (gw + gap) - gap, 12 + 10 * s, b))


def ctr(cx, cy, r, v):
    fill, col = (TEN_C, INK) if v == 10 else (ONE_C, "white")
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="1.8"/>'
            + T(cx, cy + r * 0.36, str(v), r * (0.9 if v == 10 else 1.05), fill=col))


def pvc12(n, r=22, gap=8, head=True):
    if n > 4:
        a, c = pvc12((n + 1) // 2, r, gap, head), pvc12(n // 2, r, gap, head)
        wa = float(a.split('viewBox="0 0 ')[1].split()[0])
        ha = float(a.split('viewBox="0 0 ')[1].split()[1].rstrip('"'))
        ia, ic = a[a.index('>') + 1:a.rindex('</svg>')], c[c.index('>') + 1:c.rindex('</svg>')]
        return nc(svg._svg(round(2 * wa + 30), round(ha), ia + f'<g transform="translate({wa + 30:.0f},0)">{ic}</g>'))
    """n rows of place value counters for 12: a 10 counter, then two 1 counters (column heads Tens | Ones)."""
    d = 2 * r + gap
    top = 40 if head else 6
    x10, x1 = 8 + r + 30, 8 + r + 30 + d + 40
    b = ""
    if head:
        b += T(x10, 28, "Tens", 24) + T(x1 + d / 2, 28, "Ones", 24)
        b += f'<line x1="{x10 + r + 20}" y1="6" x2="{x10 + r + 20}" y2="{top + n * d}" stroke="#7a8794" stroke-width="2" stroke-dasharray="6 5"/>'
    for k in range(n):
        cy = top + r + k * d
        b += ctr(x10, cy, r, 10) + ctr(x1, cy, r, 1) + ctr(x1 + d, cy, r, 1)
    return nc(svg._svg(round(x1 + d + r + 38), round(top + n * d + 4), b))


def loose_pvc(tens, ones, r=24, gap=10, per=6):
    """tens 10-counters on top and ones 1-counters below, in rows (students circle groups of 12)."""
    d = 2 * r + gap
    b = ""
    for k in range(tens):
        b += ctr(8 + r + k * d, 8 + r, r, 10)
    for k in range(ones):
        rr, cc = divmod(k, per)
        b += ctr(8 + r + cc * d, 8 + r + d + 14 + rr * d, r, 1)
    rows = 1 + (ones + per - 1) // per
    return nc(svg._svg(round(16 + max(tens, min(ones, per)) * d), round(16 + rows * d + 14), b))


def eggbox(k, eggs=12, label=False):
    """k egg boxes, each with `eggs` eggs in 2 rows of 6."""
    ew, eh, bw = 30, 38, 6 * 34 + 20
    b = ""
    for j in range(k):
        x0 = 6 + (j % 2) * (bw + 26)
        y0 = (j // 2) * 130
        b += f'<rect x="{x0}" y="{6 + y0}" width="{bw}" height="{2 * 44 + 22}" rx="14" fill="#c9d6c8" stroke="{INK}" stroke-width="2.4"/>'
        for e in range(eggs):
            rr, cc = divmod(e, 6)
            b += f'<ellipse cx="{x0 + 10 + 17 + cc * 34}" cy="{y0 + 6 + 14 + 22 + rr * 46}" rx="{ew / 2}" ry="{eh / 2}" fill="#fbe7b2" stroke="{INK}" stroke-width="1.6"/>'
        if label:
            b += T(x0 + bw / 2, 6 + 2 * 44 + 22 + 30, "12 eggs", 24)
    nr = (k + 1) // 2
    return nc(svg._svg(12 + min(k, 2) * (bw + 26) - 26, (nr - 1) * 130 + 6 + 2 * 44 + 22 + (44 if label else 8), b))


def barm(total, parts, val, w=640, h=52, fs=26, name=None):
    """a bar model: the whole on top, `parts` equal parts below, each labeled `val` (None = empty)."""
    x0 = 46 if name else 6
    b = f'<rect x="{x0}" y="4" width="{w}" height="{h}" fill="#cfe6fa" stroke="{INK}" stroke-width="2.4"/>'
    b += T(x0 + w / 2, 4 + h / 2 + fs * 0.36, str(total), fs)
    pw = w / parts
    for i in range(parts):
        b += f'<rect x="{x0 + i * pw:.1f}" y="{8 + h}" width="{pw:.1f}" height="{h}" fill="#ffe3a3" stroke="{INK}" stroke-width="2"/>'
        if val is not None:
            b += T(x0 + i * pw + pw / 2, 8 + h + h / 2 + fs * 0.36, str(val), fs * (0.85 if parts > 9 else 1))
    if name:
        b += T(20, 8 + h + fs * 0.36, name, fs * 1.1, fill=BLU)
    return svg._svg(x0 + w + 6, 2 * h + 14, b)


def bars3(specs, total=84, w=600, h=44, fs=26):
    """the whole bar (total) on top, then option bars A, B, C under it, the same length: parts × each."""
    x0 = 50
    b = f'<rect x="{x0}" y="4" width="{w}" height="{h}" fill="#cfe6fa" stroke="{INK}" stroke-width="2.4"/>'
    b += T(x0 + w / 2, 4 + h / 2 + fs * 0.36, str(total), fs)
    y = 4 + h + 16
    for name, (parts, val) in zip("ABC", specs):
        pw = w / parts
        for i in range(parts):
            b += f'<rect x="{x0 + i * pw:.1f}" y="{y}" width="{pw:.1f}" height="{h}" fill="#ffe3a3" stroke="{INK}" stroke-width="2"/>'
            b += T(x0 + i * pw + pw / 2, y + h / 2 + fs * 0.33, str(val), fs * (0.85 if parts > 9 else 1))
        b += T(22, y + h / 2 + fs * 0.4, name, fs * 1.1, fill=BLU)
        y += h + 10
    return nc(svg._svg(x0 + w + 6, y, b))


def track(nums, blanks=(), cw=62, h=56, fs=26, ring=()):
    """a number track (one row of cells); blanks = indexes left empty; ring = indexes circled."""
    b = ""
    for i, v in enumerate(nums):
        x = 6 + i * cw
        b += f'<rect x="{x}" y="6" width="{cw}" height="{h}" fill="white" stroke="{INK}" stroke-width="2"/>'
        if i not in blanks:
            b += T(x + cw / 2, 6 + h / 2 + fs * 0.36, str(v), fs)
        if i in ring:
            b += f'<circle cx="{x + cw / 2}" cy="{6 + h / 2}" r="{h / 2 - 3}" fill="none" stroke="{RED}" stroke-width="3"/>'
    return svg._svg(12 + len(nums) * cw, h + 12, b)


def tracks_6_12():
    """the 6s track over the 12s track: 3 × 6 = 18 links to 3 × 12 = 36 (double)."""
    a = track([6 * k for k in range(1, 7)], ring=(2,), cw=78)
    c = track([12 * k for k in range(1, 7)], ring=(2,), cw=78)
    ia = a[a.index('>') + 1:a.rindex('</svg>')]
    ic = c[c.index('>') + 1:c.rindex('</svg>')]
    b = (T(30, 44, "6s", 26, fill=BLU) + f'<g transform="translate(60,0)">{ia}</g>'
         + T(30, 154, "12s", 26, fill=RED) + f'<g transform="translate(60,110)">{ic}</g>'
         + f'<line x1="{60 + 6 + 2.5 * 78}" y1="64" x2="{60 + 6 + 2.5 * 78}" y2="110" stroke="{RED}" stroke-width="3"/>'
         + f'<polygon points="{60 + 6 + 2.5 * 78},{116} {60 + 6 + 2.5 * 78 - 8},{102} {60 + 6 + 2.5 * 78 + 8},{102}" fill="{RED}"/>'
         + T(60 + 6 + 2.5 * 78 + 70, 95, "double", 24, fill=RED))
    return svg._svg(60 + 12 + 6 * 78, 178, b)


WARM4 = [
    calc("4 × 7 =", "28", "Multiplication facts", "fluency"),
    Wm(wq("Write the number.", None, "10 more than 485 = {B}"), "495", "10 more than 485 = ___", "Place value", "last week"),
    calc("356 + 247 =", "603", "Add 3-digit numbers", "last month"),
    Wm(wq("Round 467 to the nearest 10.") + big("{B}"), "470", "Round 467 to the nearest 10.", "Rounding", "last term"),
]

L = dict(
    id="G3_12_times_table_and_division_facts", warm_h=30, check_h=46,
    tools=["multchart", "counters", "equalgroups", "barmodel", "pvchart"],
    grade="Grade 3",
    title="12 times-table and division facts",
    ican="I can multiply and divide by 12.",
    ccss="3.OA.B.6, 3.OA.C.7",
    wrm="WRM Year 4 · Autumn Block 4 · Step 10",
    prereq=[
        calc("7 × 10 =", "70", "Multiply by 10", "check"),
        calc("7 × 2 =", "14", "Multiply by 2", "check"),
        dict(q=big("double 18 = {B}"), a="36", slide="Double 18 = ___"),
    ],
    intro=dict(
        vocab=[("dozen", "12 things"), ("partition", "split a number into parts: 12 = 10 + 2"),
               ("double", "2 equal groups: double 6 is 12")],
        svg=pvc12(3),
        rule="12 is 10 and 2. To find 3 × 12, find 3 × 10 and 3 × 2. Then add: 30 + 6 = 36.",
        stem="___ × 12 = ___ × 10 + ___ × 2 = ___ + ___ = ___",
    ),
    ido=[
        dict(prompt="Find 3 × 12. Each 12 is 1 ten and 2 ones.", svg=twelves(3), work=fr("3 × 12 = {B}"), a="36",
             notes="3 tens = 30. 6 ones = 6. 30 + 6 = 36."),
        dict(prompt="Find 6 × 12. Break apart 12 into 10 and 2.", svg=pvc12(6), work=frs("6 × 10 = {B}", "6 × 2 = {B}", "60 + 12 = {B}"),
             a="60, 12, 72", notes="6 tens = 60. 12 ones = 12. 60 + 12 = 72. So 6 × 12 = 72."),
        dict(prompt="1 box holds 12 eggs. How many boxes for 24 eggs?", svg=eggbox(2), work=big("24 ÷ 12 = {B}"), a="2 boxes",
             notes="Grouping: how many 12s make 24? 2 × 12 = 24, so 24 ÷ 12 = 2."),
    ],
    wedo=[
        dict(prompt="12s are double 6s. Use 3 × 6 to find 3 × 12.", svg=tracks_6_12(), work=fr("3 × 6 = {B}&emsp;&emsp;3 × 12 = {B}"),
             a="18, 36 (double 18 = 36)"),
        dict(wide=True, prompt="Which bar model shows 84 ÷ 12 as groups of 12? Circle it.",
             svg=bars3([(12, 12), (7, 12), (6, 12)]), work=mc(["A", "B", "C"]),
             a="B: 7 groups of 12 make 84, so 84 ÷ 12 = 7."),
        dict(prompt="Circle groups of 12. Each group is 1 ten and 2 ones.", svg=loose_pvc(4, 8, per=8),
             work=fr("48 ÷ 12 = {B}"), a="4"),
        dict(prompt="Rania says 7 × 12 = 7 × 10 + 2. Circle True or False. Explain.", work=TF + frs("7 × 12 = 70 + {B}", "= {B}"),
             a="False. Both parts get 7: 7 × 10 + 7 × 2 = 70 + 14 = 84."),
    ],
    youdo=[
        cq("", "5 × 12 =", "60 (50 + 10)", stars=1),
        dict(stars=1, prompt="Find 4 × 12. Use the counters.", svg=pvc12(4, r=20, head=False),
             work=frs("4 × 10 = {B}", "4 × 2 = {B}", "4 × 12 = {B}"), a="40, 8, 48"),
        dict(stars=1, prompt="1 box holds 12 eggs. How many boxes for 36 eggs?", svg=eggbox(3),
             work=big("36 ÷ 12 = {B}"), a="3 boxes"),
        dict(stars=2, wide=True, prompt="Circle all the facts that equal 96.", work=mc(["8 × 12", "12 × 8", "9 × 12", "10 × 12"]),
             a="a) 8 × 12 and b) 12 × 8"),
        dict(stars=2, prompt="Complete. Break apart 12 into 10 and 2.", work=frs("9 × 12 = 9 × 10 + 9 × 2", "= {B} + {B} = {B}"),
             a="90 + 18 = 108"),
        dict(stars=2, prompt="1 pack has 12 pens. The teacher buys 6 packs. The teacher gives 20 pens to Class A. How many pens are left?",
             work=fr("{B} pens"), a="52 pens (6 × 12 = 72, 72 − 20 = 52)", multistep=True),
        dict(stars=3, wide=True, prompt="Use Luay's method: 13 × 12 = 13 × 10 + 13 × 2.", work=fr("13 × 12 = {B} + {B} = {B}"),
             a="130 + 26 = 156"),
        dict(stars=3, prompt="1 notebook costs QR 12. Ali buys 3 notebooks. Ali pays with QR 50. How much change does Ali get?",
             work=fr("QR {B}"), a="QR 14 (3 × 12 = 36, 50 − 36 = 14)", multistep=True),
    ],
    exit=[
        dict(prompt="Multiply or divide.", work=frs("5 × 7 = {B}&emsp;24 ÷ 8 = {B}", "12 × 10 = {B}&emsp;90 ÷ 9 = {B}"),
             a="35, 3, 120, 10"),
        dict(prompt="Find 11 × 12. Break apart 12 into 10 and 2.", work=frs("11 × 10 + 11 × 2", "= {B} + {B} = {B}"),
             a="110 + 22 = 132"),
    ],
)
L["student_intro"] = "In this lesson we will multiply and divide by 12. 12 is 10 and 2, so we use the 10s and the 2s."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a place value chart for box 2, the column method for box 3 and a number line in 10s for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 4 · Step 10 · 12 times-table and division facts"
L["guide_url"] = "https://drive.google.com/file/d/1kKvVMOf9sDBUwWc5fu05sl0vzVBpIqyc/view"
L["guide"] = guide(
    one="We find 12 × facts from facts we know: 12 is 10 and 2, so n × 12 = n × 10 + n × 2 (or double n × 6), and we use them to divide by 12.",
    dnm="both parts get n: 7 × 12 is 7 × 10 + 7 × 2 = 84, not 7 × 10 + 2. Build it, do not just recite the table.",
    model="Base 10 and place value counters in rows of 10, 1, 1; egg boxes of 12 for dividing; a bar model for grouping.",
    avoid="Formal written division; counting up 12, 24, 36 ... to reach a fact; splitting 12 into hard parts like 5 and 7.",
    strands=["multiplication facts (fluency)", "place value (last week)", "add 3-digit numbers (last month)", "rounding (last term)"],
    checks=["7 × 10 = 70.", "7 × 2 = 14.", "Double 18 = 36."],
    gate="if × 10 and × 2 are not secure, the 10 + 2 strategy will not work. Practice them with counters first.",
    vocab=[("dozen", "12 things"), ("partition", "split a number into parts: 12 = 10 + 2"), ("double", "2 equal groups: double 6 is 12")],
    words=["“How can you split 12 to make it easier?”", "“What is 6 groups of 10? And 6 groups of 2?”",
           "“You know 3 × 6. How does that help with 3 × 12?”", "“Is this grouping or sharing? How many 12s?”"],
    routine="Build n rows of 10, 1, 1. Say “n tens and n twos.” Write n × 10 + n × 2. Add.",
    route=["Build 3 × 12 with base 10: 3 tens and 6 ones.", "Name it: 3 × 10 + 3 × 2 = 36.", "Show 6 × 12 with counters: 60 + 12 = 72.",
           "Turn it around: 24 eggs, 12 in a box, how many boxes? 24 ÷ 12 = 2.", "Show the second way: × 12 is double × 6."],
    ido_watch=["<b>n × 10 + 2:</b> “Every row has 2 ones. How many rows?”", "<b>Counts up in 12s:</b> “Start from 10s and 2s. You know those.”"],
    talk="Partner A builds rows of 10, 1, 1. Partner B says “___ tens and ___ twos” and writes the fact.",
    wedo_watch=["<b>Picks bar A:</b> “12 parts of 12 is 144. We need 84.”", "<b>Says True for Rania:</b> “7 rows, each with 2 ones. Is that 2 or 14?”"],
    stuck="Give the counters. Cover all but 1 row: “1 ten and 2 ones is 12.” Then add rows.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Word problems have a grid to work on.",
    skip="Protect: n × 10 + n × 2 and ÷ 12 as grouping. Leave 13 × 12 and the change problem (★★★) until the facts are secure.",
    exits=["5 × 7 = 35, 24 ÷ 8 = 3, 12 × 10 = 120, 90 ÷ 9 = 10.", "11 × 12 = 110 + 22 = 132."],
    show="Show 7 × 12. “Show me 2 ways: break apart and double.” (70 + 14 = 84; double 42 = 84.)",
    stems="“12 is 10 and 2.” “___ groups of 12 = ___ groups of 10 + ___ groups of 2.” “12s are double 6s.” “There are ___ 12s in ___.”",
    support="Place value counters, base 10, a multiplication chart, egg boxes, grid paper.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: dozen, break apart and double.",
                      point="Each row is 1 ten and 2 ones, so 3 rows are 3 tens and 3 twos: 30 + 6 = 36. We build 12s from facts we know.",
                      ell="Point to the 10 counter: “ten”. Point to the 1 counters: “2 ones”. Students echo “12 is 10 and 2.”",
                      student="“3 × 12 = 3 × 10 + 3 × 2 = 30 + 6 = 36.” Choral, partner, alone.",
                      tier2="Real counters: build 1 row (12), then 2 rows, then 3. Count the tens, then the ones.",
                      watch="Students who add only 2 at the end. Response: “Every row has 2 ones. Count them.”")

_NOTES = {
    "prereq": [
        N("In this problem we multiply by 10.", "7 tens are 70: the 7 moves to the tens place.", ["Say “7 tens.”", "Write 70."],
          "Frame: “7 × 10 = ___.”", "Show 7 ten rods.", "Writing 17. Response: “7 groups of 10, not 7 + 10.”", tools=[MCH(10)]),
        N("In this problem we multiply by 2.", "7 × 2 is double 7: 14.", ["7 and 7 more.", "14."], "Frame: “Double 7 is ___.”",
          "Count 7 counters, then 7 more.", "Writing 9. Response: “× 2 is 2 groups of 7, not 7 + 2.”", tools=[MCH(2)]),
        N("In this problem we double.", "Double 18: double 10 is 20, double 8 is 16. 20 + 16 = 36.", ["Double the tens: 20.", "Double the ones: 16.", "Add: 36."],
          "Frame: “Double 18 is ___.”", "Base 10: 2 rows of 1 ten and 8 ones.", "Writing 26. Response: “Double the 8 too: 16.”", tools=[{"k": "bundles", "tens": 1, "ones": 8}, EQG(2, 18)]),
    ],
    "ido": [
        N("In this problem we find 3 × 12 with base 10.", "Each 12 is 1 ten and 2 ones. 3 tens = 30, 6 ones = 6. 30 + 6 = 36.",
          ["Point to each 12: “1 ten, 2 ones.”", "Count the tens: 30.", "Count the ones: 6.", "Add: 36."], "Frame: “3 × 12 = 30 + 6 = ___.”",
          "Build it with real base 10.", "Counting 1, 2, 3 ... 36 one by one. Response: “Count the tens first.”",
          say="“12 is 10 and 2. 3 groups of 12 is 3 groups of 10 and 3 groups of 2.”", tools=[EQG(3, 12)]),
        N("In this problem we find 6 × 12.", "6 rows of 10, 1, 1. 6 tens = 60. 6 twos = 12. 60 + 12 = 72.",
          ["6 × 10 = 60.", "6 × 2 = 12.", "60 + 12 = 72."], "Frame: “6 × 12 = 6 × 10 + 6 × 2.”",
          "Cover the ones column, then the tens column.", "Writing 60 + 2. Response: “6 rows each have 2 ones.”", tools=[MCH(12)]),
        N("In this problem we divide by 12 by grouping.", "How many 12s make 24? 2 boxes of 12 make 24, so 24 ÷ 12 = 2.",
          ["Read: 24 eggs, 12 in a box.", "Ask: “How many 12s?”", "2 × 12 = 24.", "24 ÷ 12 = 2."], "Point to “box”. Frame: “There are ___ 12s in 24.”",
          "Real eggs or counters into boxes of 12.", "Writing 12. Response: “12 is in each box. How many boxes?”",
          tools=[{"k": "barmodel", "mode": "group", "total": 24, "each": 12, "groups": "?", "answer": 2}]),
    ],
    "wedo": [
        N("In this problem we double the 6s.", "12 is double 6, so 3 × 12 is double 3 × 6. 3 × 6 = 18. Double 18 = 36.",
          ["3 × 6 = 18.", "Double 18: 36.", "3 × 12 = 36."], "Frame: “12s are double 6s.”", "Point down the 2 tracks with a finger.",
          "Writing 18 for 3 × 12. Response: “That is 3 × 6. Now double it.”", tools=[MCH(6)]),
        N("In this problem we choose a bar model.", "84 ÷ 12 as grouping: groups of 12 that make 84. 7 × 12 = 84, so bar B.",
          ["Check each bar: parts × 12.", "A: 12 × 12 = 144.", "B: 7 × 12 = 84.", "Circle B."], "Frame: “Bar ___ is correct because ___ × 12 = 84.”",
          "Use the bar model tool.", "Picking A (12 parts). Response: “12 parts of 12 is 144. Is that 84?”",
          tools=[{"k": "barmodel", "mode": "group", "total": 84, "each": 12, "groups": "?", "answer": 7}]),
        N("In this problem we circle groups of 12.", "Each 12 is 1 ten and 2 ones. 4 tens and 8 ones make 4 groups: 48 ÷ 12 = 4.",
          ["Circle 1 ten and 2 ones.", "Again until none are left.", "Count the groups: 4."], "Frame: “There are ___ 12s in 48.”",
          "Real counters: move each group.", "Circling 10 + 1. Response: “12 is 10 and 2.”", tools=[{"k": "pvchart", "cols": ["T", "O"], "digits": 48}]),
        N("In this problem we check Rania's work.", "7 rows of 10, 1, 1: 7 tens and 7 twos. 70 + 14 = 84. Rania added only 2.",
          ["7 × 10 = 70.", "7 × 2 = 14.", "Write 70 + 14 = 84.", "84 is not 72, so False."], "Frame: “Rania is wrong because ___.”",
          "Build 7 rows of counters.", "Circling True. Response: “How many ones are there in 7 rows?”", tools=[ARR(7, 12)]),
    ],
    "youdo": [
        N("In this problem we multiply 5 by 12.", "5 × 10 = 50, 5 × 2 = 10. 50 + 10 = 60.", ["5 × 10 = 50.", "5 × 2 = 10.", "Add: 60."],
          "Frame: “5 × 12 = ___ + ___.”", "Counters in 5 rows.", "Writing 52. Response: “5 rows, each 2 ones.”",
          tell="“12 is 10 and 2.”", tools=[MCH(12)]),
        N("In this problem we use counters for 4 × 12.", "4 tens = 40. 4 twos = 8. 40 + 8 = 48.", ["Count the tens.", "Count the ones.", "Add."],
          "Frame: “4 × 12 = 40 + 8.”", "Point to each row.", "Writing 42. Response: “Count all the ones.”", tell="“Tens first, then ones.”", tools=[ARR(4, 12), EQG(4, 12)]),
        N("In this problem we divide eggs into boxes.", "How many 12s in 36? 3 × 12 = 36, so 3 boxes.", ["Ask: how many 12s?", "3 × 12 = 36.", "3 boxes."],
          "Frame: “There are ___ 12s in 36.”", "Counters into boxes of 12.", "Writing 12. Response: “How many boxes?”",
          tell="“How many 12s make 36?”", tools=[EQG(3, 12)]),
        N("In this problem we circle all facts that equal 96.", "8 × 12 = 80 + 16 = 96. 12 × 8 is the same. 9 × 12 = 108, 10 × 12 = 120.",
          ["Work out each fact.", "Circle every 96."], "Frame: “___ equals 96.”", "Multiplication chart.",
          "Circling only 1. Response: “12 × 8 and 8 × 12 have the same product.”", tell="“Check every fact.”", tools=[{"k": "multchart", "hit": [8, 12]}, ARR(8, 12)]),
        N("In this problem we break apart 9 × 12.", "9 × 10 = 90. 9 × 2 = 18. 90 + 18 = 108.", ["9 × 10.", "9 × 2.", "Add."],
          "Frame: “9 × 12 = ___ + ___ = ___.”", "Counters in 9 rows.", "Adding 90 + 2. Response: “9 × 2, not 2.”", tell="“Both parts are × 9.”", tools=[ARR(9, 12)]),
        N("In this problem we find the pens left.", "6 packs of 12: 60 + 12 = 72 pens. 72 − 20 = 52 pens left.",
          ["6 × 12 = 72.", "72 − 20 = 52."], "Point to “each” and “left”. Frame: “There are ___ pens left.”",
          "Bar model on the grid: 6 parts of 12.", "Stopping at 72. Response: “The teacher gives 20 away. Subtract.”", tell="“2 steps: ×, then −.”",
          tools=[EQG(6, 12)]),
        N("In this problem we use Luay's method for 13 × 12.", "13 × 10 = 130. 13 × 2 = 26. 130 + 26 = 156.", ["13 × 10 = 130.", "13 × 2 = 26.", "Add: 156."],
          "Frame: “13 × 12 = 130 + 26.”", "Write the 2 parts on the grid.", "Writing 130 + 2. Response: “13 × 2 is 26.”",
          tell="“× 10, × 2, then add.”", reveals="Uses the way to break apart beyond 12 × 12.", tools=[ARR(13, 12)]),
        N("In this problem we find the change.", "3 notebooks: 3 × 12 = QR 36. Change: 50 − 36 = QR 14.", ["3 × 12 = 36.", "50 − 36 = 14."],
          "Point to “change”. Frame: “Ali gets QR ___ change.”", "Money tool: QR notes.", "Writing QR 36. Response: “That is the cost. Find the change.”",
          tell="“Cost first, then change.”", tools=[{"k": "coins", "bills": [10, 10, 10, 10, 10]}]),
    ],
    "exit": [
        N("In this problem we check mixed facts.", "5 × 7 = 35. 24 ÷ 8 = 3 because 8 × 3 = 24. 12 × 10 = 120. 90 ÷ 9 = 10 because 9 × 10 = 90. ÷ undoes ×.",
          ["Read the sign first.", "For ÷, think of the × fact.", "Write each answer."], "Read each fact aloud.", "Read aloud.", "Multiplying for a ÷ sign. Note it.",
          reveals="Fluency with × and ÷ facts to 12 × 12.", tools=[MCH(8), MCH(12)]),
        N("In this problem we break apart 11 × 12.", "12 is 10 and 2, so 11 × 12 is 11 × 10 and 11 × 2: 110 + 22 = 132.", ["11 × 10 = 110.", "11 × 2 = 22.", "Add: 132."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 112 (adds only 2). Note it.", reveals="Uses the 10 + 2 way to break apart.",
          tools=[{"k": "array", "rows": 11, "cols": 12, "split": 10, "showTotal": True}]),
    ],
}

# Visual / concrete support card for every problem (27 Nov), in the order of the lists above.
_B = lambda t, e: {"k": "barmodel", "mode": "group", "total": t, "each": e, "groups": "?", "answer": t // e}
_SUP = {
    "prereq": [
        S(["Make 7 bundles of 10 straws.", "Count in 10s: 10, 20 ... 70."], ["Draw 7 ten rods.", "Count in 10s."],
          "“7 × 10 is 7 groups of 10: 7 tens is 70.”", "Count in 10s on fingers: 1 finger for each ten.", [{"k": "bundles", "tens": 7, "ones": 0}]),
        S(["Make 2 groups of 7 counters.", "Count all: 14."], ["Draw 2 rows of 7 dots.", "Count them."],
          "“× 2 is double. Double 7 is 14.”", "Start with double 5 = 10, then 2 more twos.", [EQG(2, 7)]),
        S(["Make 18 with 1 ten and 8 ones.", "Make 18 again.", "Put the tens together, then the ones: 20 + 16 = 36."],
          ["Draw 2 rows of 1 ten rod and 8 ones.", "Count the tens, then the ones."],
          "“Double 18: double the tens, double the ones, then add.”", "Double 8 first: 16.", [{"k": "bundles", "tens": 2, "ones": 16}]),
    ],
    "ido": [
        S(["Build 3 rows: 1 ten rod and 2 ones in each.", "Count the tens: 30. Count the ones: 6.", "30 + 6 = 36."],
          ["Draw 3 ten rods and 2 ones beside each.", "Ring the tens, then the ones."],
          "“Each 12 is 10 and 2. 3 tens and 3 twos.”", "Build 1 row first: 12. Then add rows.", [EQG(3, 12), ARR(3, 12)]),
        S(["Build 6 rows of 10, 1, 1 with place value counters.", "Cover the ones: 6 tens = 60.", "Cover the tens: 12 ones = 12.", "60 + 12 = 72."],
          ["Draw an array of 6 rows of 12.", "Draw a line after 10 columns.", "Find each part, then add."],
          "“6 × 12 is 6 × 10 and 6 × 2.”", "Do 3 × 12 first, then double it.", [ARR(6, 12)]),
        S(["Take 24 counters.", "Put 12 in a box (or cup). Put 12 in the next box.", "Count the boxes: 2."],
          ["Draw a bar of 24.", "Split it into parts of 12.", "Count the parts."],
          "“How many 12s make 24? We make groups of 12.”", "Count in 12s: 12, 24. Hold up a finger for each 12.", [_B(24, 12)]),
    ],
    "wedo": [
        S(["Make 3 groups of 6 counters: 18.", "Make 3 more groups of 6 beside them.", "Count all: 36."],
          ["Look at the 2 tracks.", "Find 18 on the 6s track.", "Go down to the 12s track: 36."],
          "“12 is double 6, so 3 × 12 is double 3 × 6.”", "Double 18: double 10 and double 8.", [EQG(3, 6), EQG(3, 12)]),
        S(["Take 84 counters (or 7 ten rods and 14 ones).", "Make groups of 12.", "Count the groups: 7."],
          ["Look at each bar.", "Count the parts and multiply by 12.", "Which bar makes 84?"],
          "“Each part is 12. The parts must make 84.”", "Check bar C first: 6 × 12 = 72. Too small.", [_B(84, 12)]),
        S(["Make 4 tens and 8 ones with place value counters.", "Move 1 ten and 2 ones into a group.", "Again until none are left: 4 groups."],
          ["Draw a ring around 1 ten and 2 ones.", "Ring again.", "Count the rings."],
          "“12 is 1 ten and 2 ones. How many 12s in 48?”", "Use 2 ones from the ones row for each ten.", [_B(48, 12), {"k": "pvchart", "cols": ["T", "O"], "digits": 48}]),
        S(["Build 7 rows of 10, 1, 1.", "Count the tens: 70.", "Count the ones: 14.", "70 + 14 = 84, not 72."],
          ["Draw an array of 7 rows of 12.", "Draw a line after 10 columns.", "Write 7 × 10 and 7 × 2."],
          "“Every row has 2 ones. 7 rows have 7 twos.”", "Build 2 rows first: 20 + 4.", [ARR(7, 12)]),
    ],
    "youdo": [
        S(["Build 5 rows of 10, 1, 1.", "Tens: 50. Ones: 10.", "50 + 10 = 60."], ["Draw 5 ten rods and 2 ones beside each.", "Count tens, then ones."],
          "“5 × 12 is 5 × 10 and 5 × 2.”", "5 × 2 is 10: count in 2s.", [ARR(5, 12)]),
        S(["Build 4 rows of 10, 1, 1 with counters.", "Count the tens: 40.", "Count the ones: 8.", "40 + 8 = 48."], ["Point to each row on the picture.", "Count the tens, then the ones."],
          "“4 tens and 4 twos.”", "Cover the ones first, then the tens.", [ARR(4, 12)]),
        S(["Take 36 counters.", "Put 12 in each box.", "Count the boxes: 3."], ["Draw a bar of 36.", "Split it into parts of 12.", "Count the parts."],
          "“How many 12s make 36?”", "Count in 12s: 12, 24, 36.", [_B(36, 12)]),
        S(["Build 8 rows of 10, 1, 1: 80 + 16 = 96.", "Turn the array: 12 rows of 8 is the same."], ["Draw an array of 8 rows of 12.", "Turn the page: 12 rows of 8."],
          "“8 × 12 and 12 × 8 are the same array.”", "Work out 8 × 12 first, then look for the same numbers.", [ARR(8, 12)]),
        S(["Build 9 rows of 10, 1, 1.", "Tens: 90. Ones: 18.", "90 + 18 = 108."], ["Draw an array of 9 rows of 12.", "Draw a line after 10 columns."],
          "“Both parts are × 9: 9 × 10 and 9 × 2.”", "9 × 2 is double 9: 18.", [ARR(9, 12)]),
        S(["Make 6 cups of 12 counters: 72.", "Take away 20 counters.", "Count what is left: 52."],
          ["Draw a bar with 6 parts of 12.", "Write 72 on top.", "Cross out 20. Write 52."],
          "“2 steps: find all the pens, then take away the pens given.”", "Do 6 × 12 first and check it before step 2.", [EQG(6, 12), {"k": "barmodel", "mode": "partwhole", "whole": 72, "parts": [20, "?"], "answer": 52}]),
        S(["Build 13 rows of 10, 1, 1.", "Tens: 130. Ones: 26.", "130 + 26 = 156."], ["Draw an array of 13 rows of 12.", "Draw a line after 10 columns."],
          "“Luay's method works for any number: × 10, × 2, add.”", "13 × 2 is double 13: 26.", [ARR(13, 12)]),
        S(["Use QR notes: 3 notebooks cost 3 × QR 12 = QR 36.", "Pay with 5 notes of QR 10.", "Count on from QR 36 to QR 50: QR 14."],
          ["Draw a bar of 50.", "Write 36 in one part.", "Find the other part: 14."],
          "“Cost first. Change is what we get back.”", "Count on: 36 to 40 is 4, 40 to 50 is 10.", [{"k": "barmodel", "mode": "partwhole", "whole": 50, "parts": [36, "?"], "answer": 14}]),
    ],
    "exit": [
        S(["Make 5 groups of 7 counters.", "Share 24 counters into 8 cups: 3 in each."], ["Use the multiplication chart: find 8 × 3 = 24.", "Read 9 × 10 = 90."],
          "“÷ undoes ×. Think of the × fact.”", "Exit ticket: support only after the student tries alone.", [MCH(8), EQG(8, 3)]),
        S(["Build 11 rows of 10, 1, 1.", "Tens: 110. Ones: 22.", "110 + 22 = 132."], ["Draw an array of 11 rows of 12.", "Draw a line after 10 columns."],
          "“12 is 10 and 2: 11 × 10 and 11 × 2.”", "Exit ticket: support only after the student tries alone.", [ARR(11, 12)]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
attach(L, _NOTES)

# Warm-up teacher wording, tools and support for each of the 4 boxes (27 Nov).
L["warm4_guides"] = [
    gd(intro="In this box we multiply.", steps=["Read 4 × 7.", "Think 4 groups of 7.", "Double 7 is 14. Double 14 is 28.", "Write 28."],
       point="4 × 7 is 4 groups of 7. × 4 is double, then double again.", ell="Frame: “4 × 7 = ___.”", tier2="Give a multiplication chart, 7s column.",
       watch="Writing 11 (4 + 7). Response: “4 groups of 7, not 4 + 7.”", tools=[{"k": "multchart", "hit": [4, 7]}, EQG(4, 7)],
       support=S(["Make 4 groups of 7 counters.", "Count in 7s: 7, 14, 21, 28."], ["Draw 4 rows of 7 dots.", "Count each row in 7s."],
                 "“4 × 7 is double double 7.”", "Start with 2 × 7 = 14.", [EQG(4, 7)])),
    gd(intro="In this box we find 10 more.", steps=["Read 10 more than 485.", "Find the tens digit: 8.", "1 more ten: 9 tens.", "Write 495."],
       point="10 more changes the tens digit. The hundreds and ones stay the same.", ell="Frame: “10 more than 485 is ___.”",
       tier2="Give base 10 blocks: 4 hundreds, 8 tens, 5 ones.", watch="Writing 486 (1 more). Response: “10 is 1 ten. Which digit is the tens?”",
       tools=[{"k": "pvchart", "digits": 485}, {"k": "numberline", "from": 470, "to": 510, "step": 5, "marks": [485], "jumps": [[485, 495, "+10"]]}],
       support=S(["Make 485 with base 10.", "Add 1 ten.", "Count: 4 hundreds, 9 tens, 5 ones: 495."], ["Draw a number line from 470 to 510.", "Jump 10 from 485."],
                 "“+ 10 is 1 more ten. The tens digit goes up by 1.”", "Do 85 + 10 first, then 485 + 10.", [{"k": "pvchart", "digits": 485}])),
    gd(intro="In this box we add 3-digit numbers.", steps=["Write 356 + 247 in columns.", "Ones: 6 + 7 = 13. Exchange 10 ones for 1 ten.", "Tens: 5 + 4 + 1 = 10. Exchange 10 tens for 1 hundred.", "Hundreds: 3 + 2 + 1 = 6: 603."],
       point="We exchange 10 ones for 1 ten and 10 tens for 1 hundred.", ell="Frame: “356 + 247 = ___.”", tier2="Give base 10 blocks and a place value chart.",
       watch="Writing 593 (no exchange). Response: “13 ones: exchange 10 ones for 1 ten.”", tools=[{"k": "column", "op": "+", "a": 356, "b": 247}],
       support=S(["Make 356 and 247 with base 10.", "Put the ones together: 13. Exchange 10 ones for 1 ten.", "Put the tens together: 10. Exchange for 1 hundred.", "Count: 603."],
                 ["Draw a place value chart.", "Draw the counters for both numbers.", "Ring 10 ones, then 10 tens."],
                 "“10 ones make 1 ten. 10 tens make 1 hundred.”", "Try 56 + 47 first.", [{"k": "pvchart", "digits": 356}])),
    gd(intro="In this box we round to the nearest 10.", steps=["Find the tens before and after: 460 and 470.", "Is 467 closer to 460 or 470?", "7 ones: round up.", "Write 470."],
       point="467 is between 460 and 470. It is 3 away from 470, so it rounds to 470.", ell="Frame: “467 rounds to ___.”", tier2="Give a number line from 460 to 470.",
       watch="Writing 460 (rounds down). Response: “Find 467 on the line. Which ten is closer?”", tools=[{"k": "numberline", "from": 460, "to": 470, "step": 1, "labels": "ends", "marks": [467]}],
       support=S(["Make a number line on the floor from 460 to 470.", "Stand on 467.", "Count the steps to 460 and to 470."], ["Draw a number line from 460 to 470.", "Mark 467.", "Circle the closer ten."],
                 "“Round to the closer ten. 5 or more ones rounds up.”", "Do 67 first: 60 or 70?", [{"k": "numberline", "from": 460, "to": 470, "step": 1, "labels": "ends", "marks": [467]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 4, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7}, {"k": "multchart", "hit": [4, 7]}],
        [{"k": "pvchart", "digits": 485}, {"k": "base10", "a": 485, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 485, "split": True}],
        [{"k": "base10", "a": 356, "b": 247, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "op": "+", "a": 356, "b": 247}, {"k": "pvchart", "digits": 356}],
        [{"k": "numberline", "from": 460, "to": 470, "step": 1, "labels": "ends", "marks": [467]}, {"k": "zoomline", "n": 467, "from": 460, "to": 470, "showHalf": True}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 467}],
    ],
    "prereq": [
        [{"k": "countingstick", "step": 10}, {"k": "multchart", "col": 10}, {"k": "hundred", "end": 100, "multiples": 10}],
        [{"k": "array", "rows": 2, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 2}, {"k": "multchart", "col": 2}],
        [{"k": "base10", "a": 18, "op": "show", "cols": ["T", "O"]}, {"k": "equalgroups", "groups": 2, "each": 18, "total": 36}, {"k": "barmodel", "mode": "group", "total": 36, "groups": 2, "each": 18}],
    ],
    "ido": [
        [{"k": "equalgroups", "groups": 3, "each": 12, "total": 36}, {"k": "array", "rows": 3, "cols": 12, "split": 10, "showTotal": True}, {"k": "countingstick", "step": 12}],
        [{"k": "array", "rows": 6, "cols": 12, "split": 10, "showTotal": True}, {"k": "countingstick", "step": 12}, {"k": "multchart", "col": 12}],
        [{"k": "barmodel", "mode": "group", "total": 24, "each": 12, "groups": "?", "answer": 2}, {"k": "array", "rows": 2, "cols": 12, "showTotal": True}, {"k": "sharemat", "total": 24, "each": 12, "mode": "group", "answer": 2}],
    ],
    "wedo": [
        [{"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6}, {"k": "multchart", "col": 6}],
        [{"k": "barmodel", "mode": "group", "total": 84, "each": 12, "groups": "?", "answer": 7}, {"k": "array", "rows": 7, "cols": 12, "showTotal": True}, {"k": "equalgroups", "groups": "?", "each": 12, "total": 84, "answer": 7}],
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 48}, {"k": "base10", "a": 48, "op": "show", "cols": ["T", "O"]}, {"k": "equalgroups", "groups": "?", "each": 12, "total": 48, "answer": 4}],
        [{"k": "array", "rows": 7, "cols": 12, "split": 10, "showTotal": True}, {"k": "countingstick", "step": 12, "ask": [7]}, {"k": "multchart", "col": 12, "hit": [7, 12]}],
    ],
    "youdo": [
        [{"k": "array", "rows": 5, "cols": 12, "split": 10, "showTotal": True}, {"k": "countingstick", "step": 12}, {"k": "multchart", "col": 12}],
        [{"k": "array", "rows": 4, "cols": 12, "split": 10, "showTotal": True}, {"k": "countingstick", "step": 12, "ask": [4]}, {"k": "multchart", "col": 12, "hit": [4, 12]}],
        [{"k": "barmodel", "mode": "group", "total": 36, "each": 12, "groups": "?", "answer": 3}, {"k": "array", "rows": 3, "cols": 12, "showTotal": True}, {"k": "sharemat", "total": 36, "each": 12, "mode": "group", "answer": 3}],
        [{"k": "array", "rows": 8, "cols": 12, "split": 10, "showTotal": True}, {"k": "countingstick", "step": 12, "ask": [8]}, {"k": "multchart", "hit": [8, 12]}],
        [{"k": "array", "rows": 9, "cols": 12, "split": 10, "showTotal": True}, {"k": "countingstick", "step": 12, "ask": [9]}, {"k": "multchart", "col": 12, "hit": [9, 12]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 72, "parts": [20, "?"], "answer": 52}, {"k": "barbuilder", "story": "1 pack has 12 pens. The teacher buys 6 packs. The teacher gives 20 pens to Class A. How many pens are left?", "target": {"mode": "partwhole", "whole": 72, "parts": [20, "?"], "answer": 52}}, {"k": "array", "rows": 6, "cols": 12, "showTotal": True}],
        [{"k": "array", "rows": 13, "cols": 12, "split": 10, "showTotal": True}, {"k": "countingstick", "step": 12}, {"k": "equalgroups", "groups": 13, "each": 12, "total": "?", "answer": 156}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 50, "parts": [36, "?"], "answer": 14}, {"k": "barbuilder", "story": "1 notebook costs QR 12. Ali buys 3 notebooks. Ali pays with QR 50. How much change does Ali get?", "target": {"mode": "partwhole", "whole": 50, "parts": [36, "?"], "answer": 14}}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "ends", "jumps": [[0, 36, "+36"], [36, 50, "+14"]]}],
    ],
    "exit": [
        [{"k": "array", "rows": 8, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 8}, {"k": "multchart", "col": 8}],
        [{"k": "array", "rows": 11, "cols": 12, "split": 10, "showTotal": True}, {"k": "countingstick", "step": 12}, {"k": "multchart", "col": 12, "hit": [11, 12]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 4, "each": 7, "total": 28}, {"k": "array", "rows": 4, "cols": 7, "showTotal": True}),
        ({"k": "pvchart", "digits": 485}, {"k": "numberline", "from": 470, "to": 510, "step": 5, "marks": [485], "jumps": [[485, 495, "+10"]]}),
        ({"k": "pvchart", "digits": 356}, {"k": "pvchart", "digits": 356}),
        ({"k": "numberline", "from": 460, "to": 470, "step": 1, "labels": "ends", "marks": [467]}, {"k": "numberline", "from": 460, "to": 470, "step": 1, "labels": "ends", "marks": [467]}),
    ],
    "prereq": [
        ({"k": "bundles", "tens": 7, "ones": 0}, {"k": "countingstick", "step": 10}),
        ({"k": "equalgroups", "groups": 2, "each": 7, "total": 14}, {"k": "array", "rows": 2, "cols": 7, "showTotal": True}),
        ({"k": "bundles", "tens": 2, "ones": 16}, {"k": "base10", "a": 18, "op": "show", "cols": ["T", "O"]}),
    ],
    "ido": [
        ({"k": "equalgroups", "groups": 3, "each": 12, "total": 36}, {"k": "array", "rows": 3, "cols": 12, "split": 10, "showTotal": True}),
        ({"k": "array", "rows": 6, "cols": 12, "split": 10, "showTotal": True}, {"k": "array", "rows": 6, "cols": 12, "split": 10, "showTotal": True}),
        ({"k": "barmodel", "mode": "group", "total": 24, "each": 12, "groups": "?", "answer": 2}, {"k": "barmodel", "mode": "group", "total": 24, "each": 12, "groups": "?", "answer": 2}),
    ],
    "wedo": [
        ({"k": "equalgroups", "groups": 3, "each": 6, "total": 18}, {"k": "array", "rows": 3, "cols": 6, "showTotal": True}),
        ({"k": "equalgroups", "groups": "?", "each": 12, "total": 84, "answer": 7}, {"k": "barmodel", "mode": "group", "total": 84, "each": 12, "groups": "?", "answer": 7}),
        ({"k": "pvchart", "cols": ["T", "O"], "digits": 48}, {"k": "base10", "a": 48, "op": "show", "cols": ["T", "O"]}),
        ({"k": "array", "rows": 7, "cols": 12, "split": 10, "showTotal": True}, {"k": "array", "rows": 7, "cols": 12, "split": 10, "showTotal": True}),
    ],
    "youdo": [
        ({"k": "array", "rows": 5, "cols": 12, "split": 10, "showTotal": True}, {"k": "countingstick", "step": 12}),
        ({"k": "array", "rows": 4, "cols": 12, "split": 10, "showTotal": True}, {"k": "countingstick", "step": 12, "ask": [4]}),
        ({"k": "barmodel", "mode": "group", "total": 36, "each": 12, "groups": "?", "answer": 3}, {"k": "barmodel", "mode": "group", "total": 36, "each": 12, "groups": "?", "answer": 3}),
        ({"k": "array", "rows": 8, "cols": 12, "split": 10, "showTotal": True}, {"k": "array", "rows": 8, "cols": 12, "split": 10, "showTotal": True}),
        ({"k": "array", "rows": 9, "cols": 12, "split": 10, "showTotal": True}, {"k": "array", "rows": 9, "cols": 12, "split": 10, "showTotal": True}),
        ({"k": "equalgroups", "groups": 6, "each": 12, "total": 72}, {"k": "barmodel", "mode": "partwhole", "whole": 72, "parts": [20, "?"], "answer": 52}),
        ({"k": "array", "rows": 13, "cols": 12, "split": 10, "showTotal": True}, {"k": "array", "rows": 13, "cols": 12, "split": 10, "showTotal": True}),
        ({"k": "coins", "bills": [10, 10, 10, 10, 10]}, {"k": "barmodel", "mode": "partwhole", "whole": 50, "parts": [36, "?"], "answer": 14}),
    ],
    "exit": [
        ({"k": "equalgroups", "groups": 8, "each": 3, "total": 24}, {"k": "array", "rows": 8, "cols": 3, "showTotal": True}),
        ({"k": "array", "rows": 11, "cols": 12, "split": 10, "showTotal": True}, {"k": "array", "rows": 11, "cols": 12, "split": 10, "showTotal": True}),
    ],
})
