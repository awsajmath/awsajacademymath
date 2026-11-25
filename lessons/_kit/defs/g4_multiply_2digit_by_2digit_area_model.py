"""Grade 4 · Multiply a 2-digit number by a 2-digit number (area model).
Sources: WRM Y5 Spring Block 1 (Multiplication and division B) Step 2 teaching slides, worksheet and its Guide D
teaching guide (Curriculum Hub). Partition both numbers into tens and ones, find the 4 partial products in an area
model grid (tens × tens, tens × ones, ones × tens, ones × ones), then add all 4. A rectangle of squares split at the
tens shows why (area). Pictures are our own. CCSS test item (4.NBT.B.5): a 2-digit × 2-digit word problem. Test
formats: multiple choice, True / False with "Explain", missing number, a multi-step QR money problem with a working
grid. Year build yb72."""
from defs._yb72 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, cq, svgw, T, INK)

COLS = {"tt": "#9ed39a", "to": "#f6d77a", "ot": "#9ecbe8", "oo": "#f4a6a0"}


def _bx(x, y, w, h):
    return f'<rect x="{x + 10:.1f}" y="{y + 10:.1f}" width="{w - 20:.1f}" height="{h - 20:.1f}" rx="5" fill="white" stroke="#555" stroke-width="2.2"/>'


def agrid(a, b, show=None, cw=150, rh=88, fs=40, hw=110, rowbox=False):
    """area model grid for a × b: columns = tens and ones of a, rows = tens and ones of b. show: which cells have
    their product written (keys "tt", "to", "ot", "oo"; None = all; () = none). Hidden cells get a write-in box.
    a with no ones (a < 10) gets 1 column."""
    ta, oa = (a // 10) * 10, a % 10
    tb, ob = (b // 10) * 10, b % 10
    show = ("tt", "to", "ot", "oo") if show is None else show
    cols_ = [(ta, "t"), (oa, "o")] if ta else [(oa, "o")]
    rows_ = [(tb, "t"), (ob, "o")] if tb else [(ob, "o")]
    b_ = ""
    x0, y0 = 4, 4
    b_ += f'<rect x="{x0}" y="{y0}" width="{hw}" height="{rh}" fill="#e9eef4" stroke="#555" stroke-width="2.4"/>' + T(x0 + hw / 2, y0 + rh / 2 + fs * .36, "×", fs)
    for i, (v, k) in enumerate(cols_):
        x = x0 + hw + i * cw
        b_ += f'<rect x="{x}" y="{y0}" width="{cw}" height="{rh}" fill="{"#dbeaf7" if k == "t" else "#fde3c0"}" stroke="#555" stroke-width="2.4"/>'
        b_ += T(x + cw / 2, y0 + rh / 2 + fs * .36, f"{v:,}", fs)
    write = False
    for j, (u, kr) in enumerate(rows_):
        y = y0 + (j + 1) * rh
        b_ += f'<rect x="{x0}" y="{y}" width="{hw}" height="{rh}" fill="{"#dbeaf7" if kr == "t" else "#fde3c0"}" stroke="#555" stroke-width="2.4"/>'
        if rowbox:
            write = True
            b_ += _bx(x0, y, hw, rh)
        else:
            b_ += T(x0 + hw / 2, y + rh / 2 + fs * .36, f"{u:,}", fs)
        for i, (v, kc) in enumerate(cols_):
            x = x0 + hw + i * cw
            key = kr + kc
            b_ += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="white" stroke="#555" stroke-width="2.4"/>'
            if key in show:
                b_ += T(x + cw / 2, y + rh / 2 + fs * .36, f"{u * v:,}", fs, w="400")
            else:
                write = True
                b_ += _bx(x, y, cw, rh)
    return svgw(8 + hw + len(cols_) * cw, 8 + (len(rows_) + 1) * rh, b_, write)


def sqarea(a, b, s=16, fs=30):
    """a rectangle of a × b small squares (a across, b down), split at the tens of each number into up to 4 colored
    parts (tens × tens green, and so on); the lengths written above and to the left."""
    ta, tb = (a // 10) * 10, (b // 10) * 10
    lx, ty = 58, 50
    b_ = ""
    for r in range(b):
        for c in range(a):
            key = ("t" if r < tb else "o") + ("t" if c < ta else "o")
            b_ += f'<rect x="{lx + c * s}" y="{ty + r * s}" width="{s}" height="{s}" fill="{COLS[key]}" stroke="#666" stroke-width="0.6"/>'
    if ta and a > ta:
        b_ += f'<line x1="{lx + ta * s}" y1="{ty - 6}" x2="{lx + ta * s}" y2="{ty + b * s + 6}" stroke="{INK}" stroke-width="4"/>'
    if tb and b > tb:
        b_ += f'<line x1="{lx - 6}" y1="{ty + tb * s}" x2="{lx + a * s + 6}" y2="{ty + tb * s}" stroke="{INK}" stroke-width="4"/>'
    b_ += f'<rect x="{lx}" y="{ty}" width="{a * s}" height="{b * s}" fill="none" stroke="{INK}" stroke-width="3"/>'
    segs_a = [(0, ta), (ta, a)] if ta and a > ta else [(0, a)]
    segs_b = [(0, tb), (tb, b)] if tb and b > tb else [(0, b)]
    for p, q in segs_a:
        b_ += T(lx + (p + q) / 2 * s, ty - 14, str(q - p), fs)
    for p, q in segs_b:
        b_ += T(lx - 26, ty + (p + q) / 2 * s + fs * .36, str(q - p), fs)
    return svgw(lx + a * s + 10, ty + b * s + 8, b_)


AREA = lambda a, b: {"k": "array", "rows": b, "cols": a}
WARM4 = [
    calc("6 × 7 =", "42", "Multiplication facts", "fluency"),
    calc("2,123 × 3 =", "6,369", "Multiply 4-digit by 1-digit", "last week"),
    Wm(wq("Round 4,368 to the nearest 100.") + big("{B}"), "4,400", "Round 4,368 to the nearest 100.", "Rounding", "last month"),
    calc("246 + 178 =", "424", "Add 3-digit numbers", "last term"),
]

L = dict(
    id="G4_Multiply_2digit_by_2digit_area_model", warm_h=30, check_h=46,
    tools=["array", "grid", "multchart", "column"],
    grade="Grade 4",
    title="Multiply a 2-digit number by a 2-digit number (area model)",
    ican="I can multiply 2 two-digit numbers with an area model.",
    ccss="4.NBT.B.5",
    wrm="WRM Year 5 · Spring Block 1 · Step 2",
    prereq=[
        dict(q=wq("Add the 4 parts.") + big("200 + 100 + 60 + 30 = {B}"), a="390", slide="200 + 100 + 60 + 30 = ___"),
        calc("30 × 40 =", "1,200", "Multiply multiples of 10", "check"),
        dict(q=big("26 = 20 + {B}"), a="6", slide="26 = 20 + ___"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into tens and ones: 26 = 20 + 6"), ("partial product", "the answer in 1 part of the area model"),
               ("area model", "a grid with 4 parts: we multiply in each part, then add")],
        svg=agrid(26, 15),
        rule="Partition both numbers. Multiply in all 4 parts. Add the 4 partial products.",
        stem="The partial products are ___, ___, ___ and ___. The total is ___.",
    ),
    ido=[
        dict(prompt="Find 12 × 5. Split 12 into 10 and 2.", svg=sqarea(12, 5, s=26), a="50 + 10 = 60",
             notes="The rectangle is 12 by 5. The green part is 10 × 5 = 50. The yellow part is 2 × 5 = 10. 50 + 10 = 60."),
        dict(prompt="Find 26 × 15. Split both numbers.", svg=sqarea(26, 15, s=13), a="200 + 60 + 100 + 30 = 390",
             notes="20 × 10 = 200 (green), 6 × 10 = 60, 20 × 5 = 100, 6 × 5 = 30. Add all 4: 390."),
        dict(prompt="Find 14 × 21 in the area model.", svg=agrid(14, 21), a="200 + 80 + 10 + 4 = 294",
             notes="Columns 10 and 4, rows 20 and 1. 10 × 20 = 200, 4 × 20 = 80, 10 × 1 = 10, 4 × 1 = 4. 294."),
    ],
    wedo=[
        dict(prompt="Find 42 × 32. Complete the area model.", svg=agrid(42, 32, show=()), work=fr("Total: {B}"),
             a="1,200 + 60 + 80 + 4 = 1,344"),
        dict(prompt="Find 34 × 23. Complete the area model.", svg=agrid(34, 23, show=("tt",)), work=fr("Total: {B}"),
             a="600 + 90 + 80 + 12 = 782"),
        dict(prompt="Eva says 23 × 57 = 20 × 50 + 3 × 7. Circle True or False. Explain.", work=TF + fr("23 × 57 = {B}"),
             a="False. Eva missed 20 × 7 and 3 × 50. 1,000 + 140 + 150 + 21 = 1,311."),
        cq("Multiply.", "32 × 46 =", "1,472 (1,200 + 180 + 80 + 12)"),
    ],
    youdo=[
        dict(stars=1, prompt="Find 21 × 12. Complete the area model.", svg=agrid(21, 12, show=()), work=fr("Total: {B}"),
             a="200 + 10 + 40 + 2 = 252"),
        dict(stars=1, prompt="Find 13 × 24. Complete the area model.", svg=agrid(13, 24, show=("tt", "to")), work=fr("Total: {B}"),
             a="200 + 60 + 40 + 12 = 312"),
        dict(stars=1, prompt="Which part of 27 × 34 is 20 × 4? Circle it.", work=mc(["600", "80", "210", "28"]), a="b) 80"),
        cq("", "45 × 32 =", "1,440 (1,200 + 150 + 80 + 10)", stars=2),
        dict(stars=2, prompt="A hall has 32 rows of chairs. Each row has 26 chairs. How many chairs are there?",
             work=fr("{B} chairs"), a="832 chairs (32 × 26)"),
        cq("", "38 × 27 =", "1,026 (600 + 160 + 210 + 56)", stars=2),
        dict(stars=3, prompt="Find the missing number.", svg=agrid(23, 22, show=("tt", "to", "ot", "oo"), rowbox=True), work=big("23 × {B} = 506"),
             a="22"),
        dict(stars=3, prompt="A class buys 15 tickets at QR 24 each. Then it buys 12 drinks at QR 18 each. How much does it pay?",
             work=fr("QR {B}"), a="QR 576 (15 × 24 = 360; 12 × 18 = 216; 360 + 216 = 576)", multistep=True),
    ],
    exit=[
        dict(prompt="Find 26 × 31. Complete the area model.", svg=agrid(26, 31, show=(), cw=200, rh=120, fs=54, hw=150), work=fr("Total: {B}"),
             a="600 + 180 + 20 + 6 = 806"),
        dict(prompt="Tiny finds 23 × 57 with only 20 × 50 and 3 × 7. What is missing? Circle it.",
             work=mc(["20 × 7 and 3 × 50", "Nothing", "23 + 57"]), a="a) 20 × 7 and 3 × 50"),
    ],
)
L["student_intro"] = "In this lesson we will multiply 2 two-digit numbers. We split both numbers, multiply in an area model and add the 4 parts."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, the column method for boxes 2 and 4, and a number line in 100s for box 3.")

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 1 · Step 2 · Multiply a 2-digit number by a 2-digit number (area model)"
L["guide_url"] = "https://drive.google.com/file/d/1d2gczFqG4OH6IQYOlVFtzjgj7TBsh7id/view"
L["guide"] = guide(
    one="We multiply 2 two-digit numbers: partition both into tens and ones, find the 4 partial products in an area model, then add all 4.",
    dnm="there are always 4 partial products (tens × tens, tens × ones, ones × tens, ones × ones). Add every part.",
    model="An area model grid headed with the tens and ones of each number; a rectangle of squares split at the tens shows why.",
    avoid="The formal column method (a later step). Only 2 products (tens × tens and ones × ones). 30 × 40 = 120.",
    strands=["multiplication facts (fluency)", "multiply 4-digit by 1-digit (last week)", "rounding (last month)", "add 3-digit numbers (last term)"],
    checks=["200 + 100 + 60 + 30 = 390.", "30 × 40 = 1,200.", "26 = 20 + 6."],
    gate="if 30 × 40 = 1,200 is not secure, stop. Build 3 × 4 = 12, then 3 tens × 4 tens = 12 hundreds.",
    vocab=[("partition", "split a number into tens and ones: 26 = 20 + 6"), ("partial product", "the answer in 1 part of the area model"),
           ("area model", "a grid with 4 parts: we multiply in each part, then add")],
    words=["“How can we partition each number?”", "“What multiplications can you see in the grid?”",
           "“Did you fill all 4 parts?”", "“What do we do to find the total?”"],
    routine="Partition both numbers, draw the grid, multiply in each part (say it), add all 4, check.",
    route=["Connect: 12 × 5 = 10 × 5 + 2 × 5 on a rectangle of squares.", "26 × 15: the rectangle splits into 4 parts.",
           "Name each part as a product: 200, 60, 100, 30.", "Add all 4: 390.", "14 × 21 and 42 × 32 in the grid (numbers only).",
           "Reason: Eva missed 2 parts."],
    ido_watch=["<b>30 × 40 = 120:</b> “3 tens × 4 tens = 12 hundreds.”", "<b>Only 2 parts:</b> “Point to every part. Is it filled?”"],
    talk="Partner A points to a part and says the product (“20 × 5 = 100”). Partner B writes it, then both add.",
    wedo_watch=["<b>Agrees with Eva:</b> “Count the parts in the grid. How many did Eva use?”",
                "<b>Adds wrongly:</b> “Add the 4 parts in a column, ones under ones.”"],
    stuck="Give a pre-drawn grid with the headings. Ask “Which part is 20 × 7?” before open work.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Word problems have grid paper to work on.",
    skip="Protect: partition, 4 parts, add. Leave the ★★★ problems until the grid is secure.",
    exits=["26 × 31 = 806.", "Eva missed 20 × 7 and 3 × 50."],
    show="Show Eva's 23 × 57 = 20 × 50 + 3 × 7. “What has Eva missed? Show it in the grid.”",
    stems="“I split ___ into ___ and ___.” “The partial products are ___, ___, ___ and ___.” “I add all 4 parts: ___.”",
    support="Pre-drawn area model grids, squared paper, base 10, a multiplication chart, the array tool.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: partition, partial product and area model.",
                      point="26 × 15 is the area of a rectangle 26 by 15. Split it at the tens: 4 parts. Each part is a small multiplication. The parts add to the whole area.",
                      ell="Point to each part and say its multiplication: “20 × 10”. Students echo. Then say “partial product”.",
                      student="“The partial products are 200, 60, 100 and 30. The total is 390.” Choral, partner, alone.",
                      tier2="Use the rectangle of squares first; color each part, then write its product.",
                      watch="Students who multiply only tens × tens and ones × ones. Response: “Count the parts. There are 4.”")

attach(L, {
    "prereq": [
        N("In this problem we add 4 parts.", "200 + 100 = 300, + 60 = 360, + 30 = 390.", ["Add the hundreds.", "Add the tens."], "Frame: “The total is ___.”",
          "Column addition on grid paper.", "Writing 3,930. Response: “Line up the columns.”", tools=[{"k": "column", "op": "+", "a": 360, "b": 30, "mode": "steps"}]),
        N("In this problem we multiply tens by tens.", "30 × 40 is 3 tens × 4 tens = 12 hundreds = 1,200.", ["3 × 4 = 12.", "Tens × tens = hundreds.", "1,200."],
          "Frame: “3 tens × 4 tens = ___ hundreds.”", "Show 3 × 4, then × 10, then × 10.", "Writing 120. Response: “Tens × tens gives hundreds.”",
          tools=[{"k": "multchart"}]),
        N("In this problem we partition 26.", "26 is 2 tens and 6 ones: 20 + 6.", ["Read the tens: 20.", "Read the ones: 6."], "Frame: “26 = 20 + ___.”",
          "Base 10: 2 rods and 6 cubes.", "Writing 26 = 20 + 60. Response: “6 ones, not 6 tens.”"),
    ],
    "ido": [
        N("In this problem we split 1 number.", "12 × 5: the 12 by 5 rectangle splits into 10 × 5 = 50 and 2 × 5 = 10. 60 squares.",
          ["Split 12 into 10 and 2.", "10 × 5 = 50.", "2 × 5 = 10.", "Add: 60."], "Frame: “10 × 5 = ___ and 2 × 5 = ___.”",
          "Count the squares in each part.", "Writing 10 × 5 + 2 = 52. Response: “The 2 is also 5 rows: 2 × 5.”",
          say="“What other multiplications can you see?”", tools=[AREA(12, 5)]),
        N("In this problem we split both numbers.", "26 × 15: 4 colored parts. 20 × 10 = 200, 6 × 10 = 60, 20 × 5 = 100, 6 × 5 = 30. 390.",
          ["26 = 20 + 6.", "15 = 10 + 5.", "Find 4 products.", "Add: 390."], "Frame: “The partial products are ___.”",
          "Color each part, then write its product.", "Only 200 and 30. Response: “There are 4 colors. Find all 4.”", tools=[AREA(26, 15)]),
        N("In this problem we use the grid.", "14 × 21: 10 × 20 = 200, 4 × 20 = 80, 10 × 1 = 10, 4 × 1 = 4. Total 294.",
          ["Write the headings.", "Multiply each part.", "Add."], "Frame: “The total is ___.”", "Pre-drawn grid.",
          "4 × 20 = 8. Response: “4 × 2 tens = 8 tens = 80.”", tools=[AREA(14, 21)]),
    ],
    "wedo": [
        N("In this problem we complete the area model.", "42 × 32: 40 × 30 = 1,200, 2 × 30 = 60, 40 × 2 = 80, 2 × 2 = 4. 1,344.",
          ["Multiply each part.", "Add: 1,200 + 60 + 80 + 4."], "Frame: “40 × 30 = ___.”", "Multiplication chart for 4 × 3.",
          "1,200 written as 120. Response: “Tens × tens = hundreds.”", tools=[AREA(42, 32)]),
        N("In this problem we finish the grid.", "34 × 23: 600 is done. 4 × 20 = 80, 30 × 3 = 90, 4 × 3 = 12. Total 782.",
          ["Fill 3 parts.", "Add all 4."], "Frame: “The partial products are 600, ___, ___ and ___.”", "Cover the parts you have done.",
          "Adding only 3 parts. Response: “Add the 600 too.”"),
        N("In this problem we test Eva.", "23 × 57 has 4 parts. Eva used 2. She missed 20 × 7 = 140 and 3 × 50 = 150. 1,311.",
          ["Draw the grid.", "Find all 4 parts.", "Circle False."], "Frame: “Eva missed ___ and ___.”",
          "Draw the 2 × 2 grid and shade Eva's 2 parts.", "Circling True. Response: “How many parts are in the grid?”"),
        N("In this problem we multiply on the grid.", "32 × 46: 30 × 40 = 1,200, 2 × 40 = 80, 30 × 6 = 180, 2 × 6 = 12. 1,472.",
          ["Draw an area model.", "4 products.", "Add."], "Frame: “32 × 46 = ___.”", "Draw the grid on the grid paper.",
          "Missing 30 × 6. Response: “Check all 4 parts.”", tools=[AREA(32, 46)]),
    ],
    "youdo": [
        N("In this problem we complete the area model.", "21 × 12: 20 × 10 = 200, 1 × 10 = 10, 20 × 2 = 40, 1 × 2 = 2. 252.",
          ["Multiply each part.", "Add."], "Frame: “The total is ___.”", "Pre-drawn grid.", "Writing 20 × 2 = 4. Response: “2 tens × 2 = 4 tens = 40.”",
          tell="“Fill all 4 parts, then add.”", tools=[AREA(21, 12)]),
        N("In this problem we finish the grid.", "13 × 24: 200 and 60 are done. 10 × 4 = 40, 3 × 4 = 12. 312.",
          ["Fill 2 parts.", "Add all 4."], "Frame: “10 × 4 = ___.”", "Cover the done parts.", "Adding only 2 parts. Response: “Add all 4.”",
          tell="“Add the parts that are done too.”"),
        N("In this problem we find 1 part.", "27 × 34: the parts are 20 × 30, 7 × 30, 20 × 4 and 7 × 4. 20 × 4 = 80.",
          ["Find 20 × 4.", "2 tens × 4 = 8 tens.", "Circle 80."], "Frame: “20 × 4 = ___.”", "Draw the grid and point to the part.",
          "Picking 600. Response: “That is 20 × 30.”", tell="“2 tens × 4 = 8 tens.”"),
        N("In this problem we multiply on the grid.", "45 × 32: 40 × 30 = 1,200, 5 × 30 = 150, 40 × 2 = 80, 5 × 2 = 10. 1,440.",
          ["Draw the grid.", "4 products.", "Add."], "Frame: “45 × 32 = ___.”", "Pre-drawn grid.", "Missing a part. Response: “Count: 4 parts.”",
          tell="“Draw the area model first.”", tools=[AREA(45, 32)]),
        N("In this problem we find how many chairs.", "32 rows of 26: 30 × 20 = 600, 30 × 6 = 180, 2 × 20 = 40, 2 × 6 = 12. 832 chairs.",
          ["32 rows, 26 in each: 32 × 26.", "Area model.", "Add: 832."], "Point to “each”. Frame: “There are ___ chairs.”",
          "Draw the hall as a rectangle 26 by 32.", "Adding 32 + 26. Response: “Rows of the same size: multiply.”",
          tell="“Rows with the same number: multiply.”", tools=[AREA(26, 32)]),
        N("In this problem we multiply on the grid.", "38 × 27: 30 × 20 = 600, 8 × 20 = 160, 30 × 7 = 210, 8 × 7 = 56. 1,026.",
          ["Draw the grid.", "4 products.", "Add."], "Frame: “38 × 27 = ___.”", "Multiplication chart for 8 × 7.",
          "Adding 600 + 160 + 210 + 56 wrong. Response: “Add in columns.”", tell="“Estimate: 40 × 30 = 1,200.”", tools=[AREA(38, 27)]),
        N("In this problem we find the missing number.", "The parts are 400 + 60 = 460 and 40 + 6 = 46: 23 × 20 and 23 × 2. So 23 × 22 = 506.",
          ["400 = 20 × 20, so the row is 20.", "6 = 3 × 2, so the row is 2.", "20 + 2 = 22."], "Frame: “23 × ___ = 506.”", "Ask: “20 times what is 400? 3 times what is 6?”",
          "Writing 20. Response: “Add both row headings.”", tell="“Fill the row headings first.”"),
        N("In this problem we find the cost.", "15 × 24 = 360. 12 × 18 = 216. 360 + 216 = QR 576.", ["Tickets: 15 × 24 = 360.", "Drinks: 12 × 18 = 216.", "Add: 576."],
          "Frame: “The class pays QR ___.”", "Grid: 1 area model on each side.", "Stopping after 1 step. Response: “Find the drinks too, then add.”",
          tell="“3 steps: ×, ×, then +.”", reveals="Plans a multi-step problem."),
    ],
    "exit": [
        N("In this problem we complete the area model.", "26 × 31: 600, 180, 20, 6. Total 806.", ["4 products.", "Add."], "Read the question aloud.",
          "Read aloud; no prompting.", "Only 2 parts. Note it.", reveals="Finds all 4 partial products."),
        N("In this problem we find what is missing.", "23 × 57 needs 20 × 7 and 3 × 50 too.", ["Circle a)."], "Read the choices aloud.",
          "Read aloud.", "Circling b). Note it.", reveals="Knows the 4 parts."),
    ],
})
