"""Grade 5 · Division using factors.
Sources: WRM Y6 Autumn Block 2 (Addition, subtraction, multiplication and division) Step 10 teaching slides,
worksheet, answers, true or false, TA pre-teach and its Guide D teaching guide (Curriculum Hub). To divide by a
2-digit number, write it as a factor pair and divide by one factor, then divide that answer by the other
(390 ÷ 30 = 390 ÷ 10 ÷ 3). Any order works; pick the easier factor first. A factor pair multiplies (2 × 7 = 14);
a partition adds (10 + 4 = 14) and does not work. Pictures are our own: division chains with ÷ tags, a factor-pair
web and an array of counters. Test formats: multiple choice, "circle all that apply", True / False with "Explain",
"Who is correct?", a multi-step QR money problem with a working grid, option A calculation cells. Year build yb74."""
import svg
from defs._yb74 import (W, N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, pick, cq, nc, svgw, T,
                        INK, RED, YEL, BLU)

COL = lambda a, b: {"k": "column", "op": "÷", "a": a, "b": b, "mode": "steps", "layout": "short"}
ARR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
MC = lambda c: {"k": "multchart", "col": c, "upTo": 12}
ARROW = "#d23c2c"


def _arrow(x1, x2, y):
    return (f'<line x1="{x1:.1f}" y1="{y}" x2="{x2 - 10:.1f}" y2="{y}" stroke="{ARROW}" stroke-width="3.4"/>'
            f'<polygon points="{x2:.1f},{y} {x2 - 14:.1f},{y - 8} {x2 - 14:.1f},{y + 8}" fill="{ARROW}"/>')


def _step(x, y, d, a, fs):
    """arrow, a yellow ÷ tag, arrow, an answer box (a None = empty)."""
    b = _arrow(x, x + 36, y)
    x += 40
    tw = len(f"÷ {d}") * fs * 0.55 + 34
    b += (f'<polygon points="{x:.1f},{y - 26} {x + tw - 18:.1f},{y - 26} {x + tw:.1f},{y} {x + tw - 18:.1f},{y + 26} {x:.1f},{y + 26}" '
          f'fill="{YEL}" stroke="{INK}" stroke-width="2.2"/>')
    b += T(x + (tw - 12) / 2, y + fs * 0.32, f"÷ {d}", fs * 0.86)
    x += tw + 4
    b += _arrow(x, x + 36, y)
    x += 40
    bw = 120
    b += f'<rect x="{x:.1f}" y="{y - 28}" width="{bw}" height="56" rx="6" fill="white" stroke="{INK}" stroke-width="2.4"/>'
    if a is not None:
        b += T(x + bw / 2, y + fs * 0.36, f"{a:,}", fs, fill=BLU)
    return b, x + bw


def chain(start, divs, answers=None, fs=32, y0=40):
    """a division chain (WRM style), 1 step a row: the number → ÷ tag → box, then the box's answer → ÷ tag → box
    on the next row (an elbow arrow joins them). Answers None = empty boxes to write in."""
    answers = answers or [None] * len(divs)
    sw = len(f"{start:,}") * fs * 0.6 + 8
    body = T(6 + sw / 2, y0 + fs * 0.36, f"{start:,}", fs)
    x0 = 6 + sw + 6
    wmax = 0
    for i, (d, a) in enumerate(zip(divs, answers)):
        y = y0 + i * 80
        b, xe = _step(x0, y, d, a, fs)
        body += b
        wmax = max(wmax, xe)
        if i < len(divs) - 1:
            bx = xe - 60
            body += (f'<path d="M{bx:.1f},{y + 28} L{bx:.1f},{y + 40} L{x0 - 14:.1f},{y + 40} L{x0 - 14:.1f},{y + 80} L{x0:.1f},{y + 80}" '
                     f'fill="none" stroke="{ARROW}" stroke-width="3"/>')
    H = y0 + (len(divs) - 1) * 80 + 34
    return svgw(wmax + 6, H, body, write=any(a is None for a in answers))


def chains(start, routes, fs=32):
    """2 chains for the same division, one under the other (any order gives the same answer)."""
    return W(svg.stack(*[chain(start, r, fs=fs) for r in routes], gap=26))


def pairs_web(n, pairs, ring=None, fs=30):
    """the number in a box with its factor pairs around it (1 and n greyed: no help). ring: the pair circled."""
    W_, H_ = 560, 200
    cx, cy = W_ / 2, 46
    b = f'<rect x="{cx - 46}" y="{cy - 30}" width="92" height="60" rx="6" fill="white" stroke="{INK}" stroke-width="2.6"/>' + T(cx, cy + fs * 0.36, str(n), fs)
    k = len(pairs)
    for i, (p, q) in enumerate(pairs):
        px = 70 + i * (W_ - 140) / max(1, k - 1)
        py = 160
        col = "#999" if p == 1 else INK
        b += f'<line x1="{cx}" y1="{cy + 30}" x2="{px:.1f}" y2="{py - 26}" stroke="#888" stroke-width="2" stroke-dasharray="5 4"/>'
        b += T(px, py + fs * 0.3, f"{p} and {q}", fs * 0.85, fill=col)
        if ring and (p, q) == tuple(ring):
            b += f'<ellipse cx="{px:.1f}" cy="{py}" rx="{fs * 2.2:.1f}" ry="{fs * 0.9:.1f}" fill="none" stroke="{BLU}" stroke-width="3.4"/>'
    return svgw(W_, H_, b)


def arr(rows, cols, r=16, gap=8):
    """an array of red counters (rows × cols) in a frame."""
    d = 2 * r + gap
    b = f'<rect x="4" y="4" width="{cols * d + 12}" height="{rows * d + 12}" rx="8" fill="#f7f9fc" stroke="{INK}" stroke-width="2.2"/>'
    for i in range(rows):
        for j in range(cols):
            b += f'<circle cx="{10 + r + j * d + gap / 2}" cy="{10 + r + i * d + gap / 2}" r="{r}" fill="{RED}" stroke="{INK}" stroke-width="1.6"/>'
    return nc(svg._svg(cols * d + 20, rows * d + 20, b))


WARM4 = [
    calc("8 × 7 =", "56", "Multiplication facts", "fluency"),
    calc("3,248 ÷ 4 =", "812", "Short division", "last week"),
    Wm(wq("Is 6 a factor of 24? Circle it.") + fr(pick("Yes", "No")), "Yes (6 × 4 = 24)", "Is 6 a factor of 24?", "Factors", "last month"),
    Wm(wq("Round 3,456,789 to the nearest 100,000.") + big("{B}"), "3,500,000", "Round 3,456,789 to the nearest 100,000.", "Rounding", "last term"),
]

L = dict(
    id="G5_Division_using_factors", warm_h=30, check_h=46,
    tools=["column", "multchart", "array", "grid"],
    grade="Grade 5",
    title="Division using factors",
    ican="I can divide by a 2-digit number using a factor pair.",
    ccss="5.NBT.B.6, 3.OA.B.5",
    wrm="WRM Year 6 · Autumn Block 2 · Step 10",
    prereq=[
        dict(q=wq("Complete the factor pairs of 30.") + frs("2 × {B} = 30", "3 × {B} = 30", "5 × {B} = 30"), a="15, 10, 6",
             slide="Factor pairs of 30: 2 × ___, 3 × ___, 5 × ___"),
        dict(q=wq("Share 390 into 10 equal groups.") + fr("{B} in each group"), a="39 (390 ÷ 10)", slide="390 ÷ 10 = ___"),
        dict(q=wq("840 ÷ 2 = 420.") + big("840 ÷ 4 = {B}"), a="210", slide="840 ÷ 2 = 420. So 840 ÷ 4 = ___"),
    ],
    intro=dict(
        vocab=[("factor", "a number that divides another number exactly"), ("factor pair", "2 factors that multiply to make the number: 3 × 10 = 30"),
               ("divide", "split into equal groups")],
        svg=chain(390, [10, 3], [39, 13]),
        rule="30 = 10 × 3. To divide by 30, divide by 10. Then divide the answer by 3.",
        stem="___ = ___ × ___, so I divide by ___, then by ___.",
    ),
    ido=[
        dict(prompt="Find the factor pairs of 30. Which pair is easiest to use?", svg=arr(3, 10), work=frs("30 = {B} × {B}"),
             a="1 and 30, 2 and 15, 3 and 10, 5 and 6. Use 3 and 10.",
             notes="The array has 3 rows of 10: 3 × 10 = 30. Other pairs: 2 and 15, 5 and 6. 1 and 30 does not help."),
        dict(prompt="Find 390 ÷ 30. Divide by 10, then by 3.", svg=chain(390, [10, 3]), a="39, then 13. 390 ÷ 30 = 13",
             notes="390 ÷ 10 = 39. 39 ÷ 3 = 13. So 390 ÷ 30 = 13. Check: 13 × 30 = 390."),
        dict(prompt="Find 720 ÷ 24 in 2 ways. 24 = 6 × 4 and 24 = 12 × 2.", svg=chains(720, [[6, 4], [12, 2]]), a="120, 30 and 60, 30. 720 ÷ 24 = 30",
             notes="720 ÷ 6 = 120, 120 ÷ 4 = 30. 720 ÷ 12 = 60, 60 ÷ 2 = 30. Both give 30."),
    ],
    wedo=[
        dict(prompt="Complete. 20 = 10 × 2.", svg=chain(260, [10, 2]), work=big("260 ÷ 20 = {B}"), a="26, 13. 260 ÷ 20 = 13"),
        dict(prompt="Tiny says: “To find 2,100 ÷ 14, I divide by 10, then by 4.” Circle True or False. Explain.",
             work=TF + fr("14 = {B} × {B}") + fr("2,100 ÷ 14 = {B}"), a="False. 10 × 4 = 40, not 14. 14 = 2 × 7: 2,100 ÷ 2 = 1,050, 1,050 ÷ 7 = 150."),
        dict(prompt="Circle all the ways that find 5,440 ÷ 32.", work=choices(["5,440 ÷ 4 ÷ 8", "5,440 ÷ 16 ÷ 16", "5,440 ÷ 2 ÷ 4 ÷ 4", "5,440 ÷ 30 ÷ 2"]),
             a="5,440 ÷ 4 ÷ 8 and 5,440 ÷ 2 ÷ 4 ÷ 4 (4 × 8 = 32, 2 × 4 × 4 = 32). Answer 170."),
        cq("Use factors. 40 = 10 × 4.", "360 ÷ 40 =", "9 (360 ÷ 10 = 36, 36 ÷ 4 = 9)"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete. 30 = 10 × 3.", svg=chain(360, [10, 3]), work=big("360 ÷ 30 = {B}"), a="36, 12. 360 ÷ 30 = 12"),
        dict(stars=1, prompt="Complete. 24 = 4 × 6.", svg=chain(480, [4, 6]), work=big("480 ÷ 24 = {B}"), a="120, 20. 480 ÷ 24 = 20"),
        dict(stars=1, prompt="Complete. 60 = 10 × 6.", svg=chain(240, [10, 6]), work=big("240 ÷ 60 = {B}"), a="24, 4. 240 ÷ 60 = 4"),
        cq("Use factors. 25 = 5 × 5.", "625 ÷ 25 =", "25 (625 ÷ 5 = 125, 125 ÷ 5 = 25)", stars=2),
        cq("Use factors. 15 = 5 × 3.", "1,275 ÷ 15 =", "85 (1,275 ÷ 5 = 255, 255 ÷ 3 = 85)", stars=2),
        dict(stars=2, prompt="Circle all the ways that find 3,024 ÷ 36.", work=choices(["3,024 ÷ 6 ÷ 6", "3,024 ÷ 18 ÷ 18", "3,024 ÷ 9 ÷ 4", "3,024 ÷ 30 ÷ 6"]),
             a="3,024 ÷ 6 ÷ 6 and 3,024 ÷ 9 ÷ 4 (6 × 6 = 36, 9 × 4 = 36). Answer 84."),
        dict(stars=3, prompt="A school pays QR 7,200 for 18 laptops. Each laptop costs the same. 1. Find the cost of 1 laptop. 2. Find the cost of 3 laptops.",
             work=frs("1 laptop: QR {B}", "3 laptops: QR {B}"), a="QR 400 (7,200 ÷ 2 = 3,600, 3,600 ÷ 9 = 400); QR 1,200", multistep=True),
        dict(stars=3, prompt="Mo and Dora find 2,560 ÷ 16. Mo divides by 10, then by 6. Dora divides by 4, then by 4. Who is correct? Explain.",
             work=fr(pick("Mo", "Dora")) + fr("2,560 ÷ 16 = {B}"), a="Dora. 4 × 4 = 16, but 10 × 6 = 60. 2,560 ÷ 4 = 640, 640 ÷ 4 = 160."),
    ],
    exit=[
        cq("Use factors.", "720 ÷ 24 =", "30 (÷ 6, then ÷ 4; or ÷ 12, then ÷ 2)", wide=True),
        dict(wide=True, prompt="Tommy says: “To find 4,320 ÷ 15, I divide by 5, then by 10.” Is Tommy correct? Circle it.",
             work=mc(["Yes: 5 + 10 = 15", "No: 15 = 3 × 5, so divide by 3, then by 5", "No: divide by 15, then by 1"]),
             a="b) 15 = 3 × 5 (5 × 10 = 50). 4,320 ÷ 15 = 288"),
    ],
)
L["student_intro"] = "In this lesson we will divide by a 2-digit number. We use a factor pair: we divide by 1 factor, then by the other."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, the column method tool for box 2, cubes to make arrays for box 3 and a place value chart for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 2 · Step 10 · Division using factors"
L["guide_url"] = "https://drive.google.com/file/d/1kxubCdrXCXsw2U9mpg-nJxQAVCNq3SLf/view"
L["guide"] = guide(
    one="Dividing by a number is the same as dividing by one of its factors and then dividing the answer by the other: “30 = 10 × 3, so to divide by 30 I divide by 10, then by 3.”",
    dnm="use a factor PAIR (2 × 7 = 14), never a partition (10 + 4 = 14). Divide the ANSWER of step 1, do not add 2 answers.",
    model="An array of counters to find the factor pairs, then a division chain: the number, ÷ the first factor, the answer, ÷ the second factor.",
    avoid="Long division here; 1 and the number as the pair (it does not help); adding the 2 answers.",
    strands=["multiplication facts (fluency)", "short division (last week)", "factors (last month)", "rounding (last term)"],
    checks=["2 × 15, 3 × 10, 5 × 6 = 30.", "390 ÷ 10 = 39.", "840 ÷ 4 = 210 (halve, then halve again)."],
    gate="if children cannot list factor pairs of a 2-digit number, stop. Build arrays of 24 and 30 with counters first.",
    vocab=[("factor", "a number that divides another number exactly"), ("factor pair", "2 factors that multiply to make the number: 3 × 10 = 30"),
           ("divide", "split into equal groups")],
    words=["“What are the factor pairs of the number you divide by?”", "“Which factor is easier to divide by first? Why?”",
           "“Divide by 1 factor. Then divide that answer by the other.”", "“Is that a factor pair, or did you split it into parts that add?”"],
    routine="Find a factor pair of the divisor, choose the easier factor, divide, divide the answer by the other factor, check by multiplying.",
    route=["÷ 4 is halve, then halve again: 840 ÷ 2 ÷ 2.", "List the factor pairs of the divisor; cross out 1 and the number.",
           "Write the chain: ÷ 1 factor, then ÷ the other.", "Show 2 orders give the same answer.", "Choose the easier factor first.",
           "Compare a factor pair (2 × 7) with a partition (10 + 4)."],
    ido_watch=["<b>Partitions the divisor (14 = 10 + 4):</b> “Is 10 × 4 = 14? Use a factor pair: 2 × 7.”",
               "<b>Adds the 2 answers:</b> “Divide the answer again. It is one chain.”"],
    talk="Partner A names a factor pair of the divisor. Partner B says which factor to divide by first and why.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Multiply 10 × 4. Is it 14?”", "<b>Circles 5,440 ÷ 16 ÷ 16:</b> “16 × 16 is 256, not 32.”"],
    stuck="List the factor pairs first with an array or a multiplication chart, then return to the chain.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Word problems have a grid to work on.",
    skip="Protect: a factor pair, ÷ 1 factor, ÷ the other. Leave Mo and Dora (★★★) until the chain is secure.",
    exits=["720 ÷ 24 = 30 (÷ 6 ÷ 4, or ÷ 12 ÷ 2).", "Tommy is wrong: 5 × 10 = 50. Use 3 × 5."],
    show="Show Tiny: “2,100 ÷ 14: divide by 10, then by 4.” “Do you agree? Is 10 × 4 = 14? Which factor pair should Tiny use?” (2 and 7.)",
    stems="“The factor pairs of ___ are ___.” “___ = ___ × ___, so I divide by ___, then by ___.” “I divide by the easier factor first.” “It gives the same answer in either order.”",
    support="Counters for arrays, a multiplication chart, the column method tool, grid paper.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: factor, factor pair and divide.",
                      point="30 is 10 groups of 3. Sharing 390 into 30 groups is the same as sharing into 10 groups, then each of those into 3: 39, then 13.",
                      ell="Point to “÷ 10”, then “÷ 3”. Say “factor pair: 10 and 3”. Students echo. Gesture 2 steps with 2 fingers.",
                      student="“30 = 10 × 3, so I divide by 10, then by 3.” Choral, partner, alone.",
                      tier2="Build the 3 × 10 array of 30 counters. Show 10 × 3 = 30 before any dividing.",
                      watch="Students who split 30 into 20 + 10. Response: “Factor pairs multiply. 10 × 3 = 30.”")

attach(L, {
    "prereq": [
        N("In this problem we find factor pairs of 30.", "A factor pair multiplies to 30: 2 × 15, 3 × 10, 5 × 6.", ["2 × ? = 30: 15.", "3 × ? = 30: 10.", "5 × ? = 30: 6."],
          "Frame: “2 and 15 is a factor pair of 30.”", "Make arrays of 30 counters.", "Writing 28 (30 − 2). Response: “Multiply, not add.”", tools=[ARR(3, 10)]),
        N("In this problem we divide by 10.", "Each digit moves 1 place right: 390 ÷ 10 = 39.", ["Hundreds become tens.", "39."], "Frame: “390 ÷ 10 = ___.”",
          "Place value chart: move the digits.", "Writing 3,900. Response: “Dividing makes it smaller.”", tools=[{"k": "pvchart", "digits": 390}]),
        N("In this problem we halve twice.", "4 = 2 × 2, so ÷ 4 is ÷ 2, then ÷ 2 again: 420 ÷ 2 = 210.", ["840 ÷ 2 = 420.", "420 ÷ 2 = 210."],
          "Frame: “Halve, then halve again.”", "Share 20 counters into 2, then each half into 2.", "Writing 420. Response: “That is ÷ 2. Halve again.”"),
    ],
    "ido": [
        N("In this problem we find factor pairs with an array.", "3 rows of 10 make 30, so 3 and 10 is a factor pair. 10 is easy to divide by.",
          ["Count rows and columns: 3 × 10.", "Find 2 × 15 and 5 × 6.", "Choose 3 and 10."], "Frame: “The factor pairs of 30 are ___.”",
          "Real counters: rebuild 30 as 2 rows, 5 rows.", "Including 20 and 10. Response: “Does 20 × 10 make 30?”", say="“Which pair makes it easiest?”",
          tools=[ARR(3, 10)]),
        N("In this problem we divide 390 by 30.", "390 ÷ 10 = 39, then 39 ÷ 3 = 13. 13 × 30 = 390, so it checks.",
          ["30 = 10 × 3.", "÷ 10: 39.", "÷ 3: 13.", "Check: 13 × 30 = 390."], "Frame: “30 = 10 × 3, so I divide by 10, then by 3.”",
          "Cover the second tag until step 1 is done.", "Dividing 390 by 3 as well. Response: “Divide the ANSWER, 39.”", tools=[COL(39, 3)]),
        N("In this problem we divide 720 by 24 in 2 ways.", "720 ÷ 6 = 120, 120 ÷ 4 = 30. 720 ÷ 12 = 60, 60 ÷ 2 = 30. Any factor pair gives 30.",
          ["Route 1: ÷ 6, then ÷ 4.", "Route 2: ÷ 12, then ÷ 2.", "Compare: both 30."], "Frame: “It gives the same answer in either order.”",
          "Multiplication chart for the facts.", "Using 3 and 8 and getting stuck. Response: “Which pair is easier for 720?”", tools=[MC(6)]),
    ],
    "wedo": [
        N("In this problem we divide 260 by 20.", "20 = 10 × 2. 260 ÷ 10 = 26, 26 ÷ 2 = 13.", ["÷ 10: 26.", "÷ 2: 13."], "Frame: “260 ÷ 20 = ___.”",
          "Place value chart for ÷ 10.", "Writing 26 as the answer. Response: “There is a second step: ÷ 2.”", tools=[COL(26, 2)]),
        N("In this problem we test Tiny's method.", "10 × 4 = 40, not 14. Tiny split 14 into 10 + 4. Use 2 × 7: 2,100 ÷ 2 = 1,050, ÷ 7 = 150.",
          ["Multiply Tiny's factors: 40.", "Circle False.", "Use 2 × 7.", "1,050, then 150."], "Frame: “Tiny is wrong because 10 × 4 = ___.”",
          "Write 10 + 4 and 10 × 4 side by side.", "Circling True. Response: “Do 10 and 4 multiply to 14?”", tools=[COL(1050, 7)]),
        N("In this problem we circle all the ways.", "4 × 8 = 32 and 2 × 4 × 4 = 32 work. 16 × 16 = 256 and 30 × 2 = 60 do not.",
          ["Multiply the divisors in each way.", "Is it 32?", "Circle every one that is."], "Read each way aloud.", "Multiplication chart.",
          "Circling only 1. Response: “Check every one.”", tools=[MC(8)]),
        N("In this problem we use factors on the grid.", "40 = 10 × 4. 360 ÷ 10 = 36, 36 ÷ 4 = 9.", ["÷ 10: 36.", "÷ 4: 9."], "Frame: “360 ÷ 40 = ___.”",
          "Grid: write each step on its own line.", "Writing 36. Response: “Now ÷ 4.”", tools=[COL(36, 4)]),
    ],
    "youdo": [
        N("In this problem we divide 360 by 30.", "360 ÷ 10 = 36, 36 ÷ 3 = 12.", ["÷ 10: 36.", "÷ 3: 12."], "Frame: “360 ÷ 30 = ___.”",
          "Place value chart for ÷ 10.", "Stopping at 36. Response: “2 tags, 2 steps.”", tell="“Fill both boxes.”", tools=[COL(36, 3)]),
        N("In this problem we divide 480 by 24.", "480 ÷ 4 = 120, 120 ÷ 6 = 20.", ["÷ 4: 120.", "÷ 6: 20."], "Frame: “480 ÷ 24 = ___.”",
          "Halve twice for ÷ 4.", "Writing 12. Response: “Is 480 ÷ 4 really 12?”", tell="“÷ 4 is halve, then halve.”", tools=[COL(480, 4)]),
        N("In this problem we divide 240 by 60.", "240 ÷ 10 = 24, 24 ÷ 6 = 4.", ["÷ 10: 24.", "÷ 6: 4."], "Frame: “240 ÷ 60 = ___.”",
          "Multiplication chart for 24 ÷ 6.", "Writing 24. Response: “Now ÷ 6.”", tell="“Divide the answer again.”", tools=[MC(6)]),
        N("In this problem we use factors on the grid.", "25 = 5 × 5. 625 ÷ 5 = 125, 125 ÷ 5 = 25.", ["Factor pair: 5 × 5.", "÷ 5: 125.", "÷ 5: 25."],
          "Frame: “25 = ___ × ___.”", "Column method tool, short division.", "Using 20 + 5. Response: “Factor pairs multiply.”", tell="“Write the factor pair first.”",
          tools=[COL(625, 5)]),
        N("In this problem we use factors on the grid.", "15 = 5 × 3. 1,275 ÷ 5 = 255, 255 ÷ 3 = 85.", ["÷ 5: 255.", "÷ 3: 85.", "Check: 85 × 15 = 1,275."],
          "Frame: “I divide by ___, then by ___.”", "Short division on the grid.", "Using 10 and 5. Response: “10 × 5 = 50, not 15.”", tell="“Check: is it a factor pair?”",
          tools=[COL(1275, 5)]),
        N("In this problem we circle all the ways.", "6 × 6 = 36 and 9 × 4 = 36 work. 18 × 18 and 30 × 6 do not make 36.",
          ["Multiply the divisors.", "Is it 36?", "Circle each one that is."], "Read each way aloud.", "Multiplication chart.",
          "Circling 3,024 ÷ 18 ÷ 18. Response: “18 × 18 is not 36.”", tell="“There is more than 1 answer.”", tools=[MC(9)]),
        N("In this problem we find the cost of 1, then 3 laptops.", "18 = 2 × 9. 7,200 ÷ 2 = 3,600, 3,600 ÷ 9 = 400. 3 laptops: 3 × 400 = QR 1,200.",
          ["÷ 2: 3,600.", "÷ 9: 400.", "× 3: 1,200."], "Point to “each”. Frame: “1 laptop costs QR ___.”", "Grid: 1 step on each line.",
          "Stopping after step 1. Response: “Now find 3 laptops.”", tell="“2 questions: answer both.”", tools=[COL(3600, 9)], reveals="Plans a multi-step problem."),
        N("In this problem we decide who is correct.", "Dora: 4 × 4 = 16, a factor pair. Mo: 10 × 6 = 60, not 16. 2,560 ÷ 4 = 640, 640 ÷ 4 = 160.",
          ["Multiply each person's divisors.", "Circle Dora.", "Work out 160."], "Frame: “___ is correct because ___ × ___ = 16.”", "Multiplication chart.",
          "Circling Mo. Response: “Does 10 × 6 make 16?”", tell="“Multiply the 2 divisors. Do they make 16?”", reveals="Factor pair versus partition."),
    ],
    "exit": [
        N("In this problem we use factors.", "24 = 6 × 4: 720 ÷ 6 = 120, 120 ÷ 4 = 30.", ["Pick a factor pair.", "Divide twice."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 120. Note it.", reveals="Chooses a factor pair and chains the divisions."),
        N("In this problem we check Tommy.", "5 × 10 = 50, not 15. 15 = 3 × 5.", ["Multiply 5 × 10.", "Circle b)."], "Read the choices aloud.", "Read aloud.",
          "Circling a). Note it.", reveals="Factor pair versus partition."),
    ],
})
