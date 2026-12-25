"""Grade 4 · Multiply a 2-digit number by a 2-digit number (area model).
Sources: WRM Y5 Spring Block 1 (Multiplication and division B) Step 2 teaching slides, worksheet and its Guide D
teaching guide (Curriculum Hub). Break apart both numbers into tens and ones, find the 4 partial products in an area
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
    calc("46 × 3 =", "138", "Multiply 2-digit by 1-digit", "last week"),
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
        rule="Break apart both numbers. Multiply in all 4 parts. Add the 4 partial products.",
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
        dict(prompt="Eman says 23 × 57 = 20 × 50 + 3 × 7. Circle True or False. Explain.", work=TF + fr("23 × 57 = {B}"),
             a="False. Eman missed 20 × 7 and 3 × 50. 1,000 + 140 + 150 + 21 = 1,311."),
        cq("Multiply.", "32 × 46 =", "1,472 (1,200 + 180 + 80 + 12)"),
    ],
    youdo=[
        dict(stars=1, prompt="Find 21 × 12. Complete the area model.", svg=agrid(21, 12, show=()), work=fr("Total: {B}"),
             a="200 + 10 + 40 + 2 = 252"),
        dict(stars=1, prompt="Find 13 × 24. Complete the area model.", svg=agrid(13, 24, show=("tt", "to")), work=fr("Total: {B}"),
             a="200 + 60 + 40 + 12 = 312"),
        dict(stars=1, prompt="Which part of 27 × 34 is 20 × 4? Circle it.", work=mc(["600", "80", "210", "28"]), a="b) 80"),
        cq("", "45 × 32 =", "1,440 (1,200 + 150 + 80 + 10)", stars=2),
        dict(stars=2, prompt="A hall has 32 rows of chairs. Each row has 26 chairs. Find how many chairs there are.",
             work=fr("{B} chairs"), a="832 chairs (32 × 26)", multistep=True),
        cq("", "38 × 27 =", "1,026 (600 + 160 + 210 + 56)", stars=2),
        dict(stars=3, prompt="Find the missing number.", svg=agrid(23, 22, show=("tt", "to", "ot", "oo"), rowbox=True), work=big("23 × {B} = 506"),
             a="22"),
        dict(stars=3, prompt="A class buys 15 tickets at QR 24 each. Then it buys 12 drinks at QR 18 each. Find how much it pays.",
             work=fr("QR {B}"), a="QR 576 (15 × 24 = 360; 12 × 18 = 216; 360 + 216 = 576)", multistep=True),
    ],
    exit=[
        dict(prompt="Find 26 × 31. Complete the area model.", svg=agrid(26, 31, show=(), cw=200, rh=120, fs=54, hw=150), work=fr("Total: {B}"),
             a="600 + 180 + 20 + 6 = 806"),
        dict(prompt="Fatima finds 34 × 26 with only 30 × 20 and 4 × 6. Circle what is missing.",
             work=mc(["30 × 6 and 4 × 20", "Nothing", "34 + 26"]), a="a) 30 × 6 and 4 × 20"),
    ],
)
L["student_intro"] = "In this lesson we will multiply 2 two-digit numbers. We split both numbers, multiply in an area model and add the 4 parts."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, base 10 for box 2, the column method for box 4, and a number line in 100s for box 3.")

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 1 · Step 2 · Multiply a 2-digit number by a 2-digit number (area model)"
L["guide_url"] = "https://drive.google.com/file/d/1d2gczFqG4OH6IQYOlVFtzjgj7TBsh7id/view"
L["guide"] = guide(
    one="We multiply 2 two-digit numbers: break apart both into tens and ones, find the 4 partial products in an area model, then add all 4.",
    dnm="there are always 4 partial products (tens × tens, tens × ones, ones × tens, ones × ones). Add every part.",
    model="An area model grid headed with the tens and ones of each number; a rectangle of squares split at the tens shows why.",
    avoid="The formal column method (a later step). Only 2 products (tens × tens and ones × ones). 30 × 40 = 120.",
    strands=["multiplication facts (fluency)", "multiply 2-digit by 1-digit (last week)", "rounding (last month)", "add 3-digit numbers (last term)"],
    checks=["200 + 100 + 60 + 30 = 390.", "30 × 40 = 1,200.", "26 = 20 + 6."],
    gate="if 30 × 40 = 1,200 is not secure, stop. Build 3 × 4 = 12, then 3 tens × 4 tens = 12 hundreds.",
    vocab=[("partition", "split a number into tens and ones: 26 = 20 + 6"), ("partial product", "the answer in 1 part of the area model"),
           ("area model", "a grid with 4 parts: we multiply in each part, then add")],
    words=["“How can we break apart each number?”", "“What multiplications can you see in the grid?”",
           "“Did you fill all 4 parts?”", "“What do we do to find the total?”"],
    routine="Break apart both numbers, draw the grid, multiply in each part (say it), add all 4, check.",
    route=["Connect: 12 × 5 = 10 × 5 + 2 × 5 on a rectangle of squares.", "26 × 15: the rectangle splits into 4 parts.",
           "Name each part as a product: 200, 60, 100, 30.", "Add all 4: 390.", "14 × 21 and 42 × 32 in the grid (numbers only).",
           "Reason: Eman missed 2 parts."],
    ido_watch=["<b>30 × 40 = 120:</b> “3 tens × 4 tens = 12 hundreds.”", "<b>Only 2 parts:</b> “Point to every part. Is it filled?”"],
    talk="Partner A points to a part and says the product (“20 × 5 = 100”). Partner B writes it, then both add.",
    wedo_watch=["<b>Agrees with Eman:</b> “Count the parts in the grid. How many did Eman use?”",
                "<b>Adds wrongly:</b> “Add the 4 parts in a column, ones under ones.”"],
    stuck="Give a pre-drawn grid with the headings. Ask “Which part is 20 × 7?” before open work.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Word problems have grid paper to work on.",
    skip="Protect: break apart, 4 parts, add. Leave the ★★★ problems until the grid is secure.",
    exits=["26 × 31 = 806.", "Fatima missed 30 × 6 and 4 × 20 (34 × 26)."],
    show="Show Eman's 23 × 57 = 20 × 50 + 3 × 7. “What has Eman missed? Show it in the grid.”",
    stems="“I split ___ into ___ and ___.” “The partial products are ___, ___, ___ and ___.” “I add all 4 parts: ___.”",
    support="Pre-drawn area model grids, squared paper, base 10, a multiplication chart, the array tool.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: break apart, partial product and area model.",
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
          tools=[{"k": "multchart", "col": 3, "hit": [4, 3]}]),
        N("In this problem we break apart 26.", "26 is 2 tens and 6 ones: 20 + 6.", ["Read the tens: 20.", "Read the ones: 6."], "Frame: “26 = 20 + ___.”",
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
        N("In this problem we test Eman.", "23 × 57 has 4 parts. Eman used 2 and missed 20 × 7 = 140 and 3 × 50 = 150. 1,311.",
          ["Draw the grid.", "Find all 4 parts.", "Circle False."], "Frame: “Eman missed ___ and ___.”",
          "Draw the 2 × 2 grid and shade Eman's 2 parts.", "Circling True. Response: “How many parts are in the grid?”"),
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
        N("In this problem we find what is missing.", "34 × 26 has 4 parts: Fatima also needs 30 × 6 and 4 × 20.", ["Circle a)."], "Read the choices aloud.",
          "Read aloud.", "Circling b). Note it.", reveals="Knows the 4 parts."),
    ],
})


# ---- 26 Nov: visual / concrete support card on every problem, warm-up wording + tools (def-only)
from lessons import _gd as _gd0


def SP(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, d):
    for sec, lst in d.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            if "gsupport" not in g:
                p["guide"] = g + _gd0(support=s)


def AM(a, b):
    """support card for a × b with the area model: base 10 on a grid, then the 4 parts."""
    ta, oa, tb, ob = a // 10 * 10, a % 10, b // 10 * 10, b % 10
    parts = [ta * tb, oa * tb, ta * ob, oa * ob]
    return SP([f"On squared paper, mark a rectangle {a} squares across and {b} down.", f"Cut it at the tens: {ta} + {oa} across, {tb} + {ob} down.",
               "Count each part with base 10 flats (100), rods (10) and cubes (1).", f"Add the 4 parts: {a * b:,}."],
              [f"Draw the 2 by 2 grid: {ta} and {oa} on top, {tb} and {ob} at the side.",
               f"Write {ta} × {tb} = {parts[0]:,}, {oa} × {tb} = {parts[1]:,}, {ta} × {ob} = {parts[2]:,}, {oa} × {ob} = {parts[3]:,}.",
               f"Add: {parts[0]:,} + {parts[1]:,} + {parts[2]:,} + {parts[3]:,} = {a * b:,}."],
              "“Every part of the rectangle is counted once. 4 parts add up to the whole area.”", [AREA(a, b), {"k": "grid", "cols": a, "rows": b}])


add_support(L, {
    "prereq": [
        SP(["Show 200, 100, 60 and 30 with base 10: 3 flats, 9 rods.", "Count: 300, 360, 390."], ["Draw a place value chart.", "Add the hundreds, then the tens."], "“Add the hundreds, then the tens.”",
           [{"k": "column", "op": "+", "a": 360, "b": 30}, {"k": "pvchart", "digits": 390}]),
        SP(["Make 3 × 4 = 12 with cubes.", "Swap each cube for a 100 flat: 3 tens × 4 tens is 12 hundreds."], ["Draw a 30 by 40 rectangle split into 10 by 10 squares.", "Count the squares of 100: 12."],
           "“Tens times tens makes hundreds.”", [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [4, 3]}]),
        SP(["Show 26 with 2 rods and 6 cubes.", "The rods are 20. The cubes are 6."], ["Draw 26 as a bar split into 20 and 6."], "“26 is 2 tens and 6 ones.”", [{"k": "pvchart", "cols": ["T", "O"], "digits": 26}]),
    ],
    "ido": [AM(12, 5), AM(26, 15), AM(14, 21)],
    "wedo": [AM(42, 32), AM(34, 23),
             SP(["Draw 23 × 57 on squared paper and cut it into 4 parts.", "Put a counter on the 2 parts Eman used.", "2 parts have no counter: 20 × 7 and 3 × 50."],
                ["Draw the grid: 50 and 7 on top, 20 and 3 at the side.", "Shade Eman's 2 parts.", "Find the unshaded parts: 140 and 150."], "“The area has 4 parts. Eman counted only 2.”", [AREA(57, 23)]),
             AM(32, 46)],
    "youdo": [AM(21, 12), AM(13, 24),
              SP(["Draw 27 × 34 as a grid: 20 and 7 on top, 30 and 4 at the side.", "Put a finger on the 20 column and the 4 row.", "20 × 4 = 80."],
                 ["Shade the part where 20 and 4 meet.", "2 tens × 4 = 8 tens = 80."], "“Find the column and the row. They meet at the part.”", [AREA(27, 34)]),
              AM(45, 32),
              SP(["Draw the hall: 32 rows of 26 chairs on squared paper.", "Cut it at the tens: 30 + 2 rows, 20 + 6 chairs.", "Add the 4 parts: 832."],
                 ["Grid: 20 and 6 on top, 30 and 2 at the side.", "600 + 180 + 40 + 12 = 832."], "“Equal rows: multiply rows by chairs in a row.”", [AREA(26, 32)]),
              AM(38, 27),
              SP(["Use base 10: show the parts 400, 60, 40 and 6.", "Ask: 20 × what = 400? 3 × what = 6?", "The rows are 20 and 2: 22."], ["Write 20 and 2 in the row boxes.", "Check: 400 + 60 + 40 + 6 = 506."],
                 "“The parts tell us the row numbers.”", [AREA(23, 22)]),
              SP(["Count out 15 tickets of QR 24 with play notes: QR 360.", "Count 12 drinks of QR 18: QR 216.", "Put all the money together: QR 576."], ["Draw 2 area models: 15 × 24 and 12 × 18.", "Add the 2 totals."],
                 "“2 costs, then the total.”", [AREA(24, 15), AREA(18, 12)])],
    "exit": [AM(26, 31),
             SP(["Draw 34 × 26 on squared paper; cut into 4 parts.", "Put a counter on Fatima's 2 parts.", "The 2 empty parts are missing."], ["Grid: 30 and 4 on top, 20 and 6 at the side.", "Shade 30 × 20 and 4 × 6.", "The other parts: 30 × 6, 4 × 20."],
                "“4 parts every time.”", [AREA(34, 26)])],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 6 × 7.", steps=["Find the 6 column on the multiplication chart.", "Read down to 7: 42.", "Write 42."],
         point="6 × 7 is 6 groups of 7: 5 sevens (35) and 1 more seven make 42.", ell="Frame: “6 times 7 is ___.”", tier2="Use an array of 6 rows of 7.",
         watch="Writing 48 or 36. Response: “5 × 7 = 35. Add 7.”", tools=[{"k": "multchart", "col": 6, "hit": [7, 6]}],
         support=SP(["Make 6 rows of 7 counters.", "Count 5 rows (35), then 1 more row: 42."], ["Draw a 6 by 7 array split after 5 rows."], "“5 sevens and 1 more seven.”", [{"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}])),
    _gd0(intro="In this box we multiply 46 × 3.", steps=["Split 46 into 40 and 6.", "40 × 3 = 120 and 6 × 3 = 18.", "120 + 18 = 138."],
         point="Breaking apart works because 3 groups of 46 are 3 groups of 40 and 3 groups of 6.", ell="Frame: “46 times 3 is ___.”", tier2="Build 3 groups of 46 with base 10.",
         watch="Writing 128 (no exchange). Response: “18 ones: exchange 10 ones for 1 ten.”", tools=[{"k": "column", "op": "x", "a": 46, "b": 3}],
         support=SP(["Build 46 three times with rods and cubes.", "Put the rods together: 12 tens = 120. The cubes: 18.", "120 + 18 = 138."], ["Draw an area model: 40 and 6 on top, 3 at the side.", "120 + 18 = 138."],
                    "“3 groups of 40 and 3 groups of 6.”", [{"k": "array", "rows": 3, "cols": 46, "split": 40, "showTotal": True}])),
    _gd0(intro="In this box we round 4,368 to the nearest 100.", steps=["The hundreds either side: 4,300 and 4,400.", "4,368 is past halfway, 4,350.", "Write 4,400."],
         point="4,368 is 32 from 4,400 and 68 from 4,300, so 4,400 is the nearest hundred.", ell="Frame: “4,368 is nearer to ___.”", tier2="Mark it on a 4,300 to 4,400 number line.",
         watch="Writing 4,300. Response: “Is 68 past halfway (50)?”", tools=[{"k": "numberline", "from": 4300, "to": 4400, "step": 10, "labels": [4300, 4350, 4400], "marks": [4368]}],
         support=SP(["Lay a 4,300 to 4,400 number line on the floor.", "Stand on 4,368. Which end is nearer?"], ["Draw the line with halfway 4,350.", "Mark 4,368 past halfway."], "“Nearer to 4,400.”",
                    [{"k": "numberline", "from": 4300, "to": 4400, "step": 10, "labels": [4300, 4350, 4400], "marks": [4368]}])),
    _gd0(intro="In this box we add 246 + 178.", steps=["Ones: 6 + 8 = 14. Write 4, exchange 1 ten.", "Tens: 4 + 7 + 1 = 12. Write 2, exchange 1 hundred.", "Hundreds: 2 + 1 + 1 = 4. Write 424."],
         point="10 ones make 1 ten and 10 tens make 1 hundred, so we exchange when a column has 10 or more.", ell="Frame: “246 plus 178 is ___.”", tier2="Use base-10 blocks.",
         watch="Writing 3,114 (no exchange). Response: “14 ones: exchange 10 of them.”", tools=[{"k": "column", "op": "+", "a": 246, "b": 178}],
         support=SP(["Build 246 and 178 with base 10.", "Swap 10 ones for 1 ten, 10 tens for 1 hundred.", "Count: 424."], ["Draw a number line from 246.", "Jump +100 to 346, +70 to 416, +8 to 424."],
                    "“We exchange; we do not lose any.”", [{"k": "column", "op": "+", "a": 246, "b": 178}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 6, "hit": [7, 6]}, {"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 6}],
        [{"k": "column", "op": "x", "a": 46, "b": 3}, {"k": "areamodel", "a": 46, "b": 3, "split": "place"}, {"k": "array", "rows": 3, "cols": 46, "split": 40, "showTotal": True}],
        [{"k": "numberline", "from": 4300, "to": 4400, "step": 10, "labels": [4300, 4350, 4400], "marks": [4368]}, {"k": "pvchart", "digits": 4368}],
        [{"k": "column", "op": "+", "a": 246, "b": 178}, {"k": "base10", "a": 246, "b": 178, "op": "+"}, {"k": "pvchart", "digits": "246"}],
    ],
    "prereq": [
        [{"k": "column", "op": "+", "a": 360, "b": 30, "mode": "steps"}, {"k": "base10", "a": 360, "b": 30, "op": "+"}, {"k": "pvchart", "digits": 390}],
        [{"k": "areamodel", "a": 30, "b": 40, "split": "place"}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "grid", "cols": 4, "rows": 3}],
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 26}, {"k": "arrowcards", "n": 26, "split": True}, {"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": "ends", "marks": [26]}],
    ],
    "ido": [
        [{"k": "areamodel", "a": 12, "b": 5, "split": "place"}, {"k": "array", "rows": 5, "cols": 12}, {"k": "grid", "cols": 12, "rows": 5}],
        [{"k": "areamodel", "a": 26, "b": 15, "split": "place"}, {"k": "array", "rows": 15, "cols": 26}, {"k": "grid", "cols": 26, "rows": 15}],
        [{"k": "areamodel", "a": 14, "b": 21, "split": "place"}, {"k": "array", "rows": 21, "cols": 14}, {"k": "grid", "cols": 14, "rows": 21}],
    ],
    "wedo": [
        [{"k": "areamodel", "a": 42, "b": 32, "split": "place"}, {"k": "array", "rows": 32, "cols": 42}, {"k": "grid", "cols": 42, "rows": 32}],
        [{"k": "areamodel", "a": 34, "b": 23, "split": "place"}, {"k": "array", "rows": 23, "cols": 34}, {"k": "grid", "cols": 34, "rows": 23}],
        [{"k": "areamodel", "a": 23, "b": 57, "split": "place"}, {"k": "array", "rows": 23, "cols": 57}, {"k": "grid", "cols": 57, "rows": 23}],
        [{"k": "areamodel", "a": 46, "b": 32, "split": "place"}, {"k": "array", "rows": 46, "cols": 32}, {"k": "grid", "cols": 32, "rows": 46}],
    ],
    "youdo": [
        [{"k": "areamodel", "a": 21, "b": 12, "split": "place"}, {"k": "array", "rows": 12, "cols": 21}, {"k": "grid", "cols": 21, "rows": 12}],
        [{"k": "areamodel", "a": 13, "b": 24, "split": "place"}, {"k": "array", "rows": 24, "cols": 13}, {"k": "grid", "cols": 13, "rows": 24}],
        [{"k": "areamodel", "a": 27, "b": 34, "split": "place"}, {"k": "array", "rows": 34, "cols": 27}, {"k": "grid", "cols": 27, "rows": 34}],
        [{"k": "areamodel", "a": 32, "b": 45, "split": "place"}, {"k": "array", "rows": 32, "cols": 45}, {"k": "grid", "cols": 45, "rows": 32}],
        [{"k": "areamodel", "a": 32, "b": 26, "split": "place"}, {"k": "array", "rows": 32, "cols": 26}, {"k": "grid", "cols": 26, "rows": 32}],
        [{"k": "areamodel", "a": 27, "b": 38, "split": "place"}, {"k": "array", "rows": 27, "cols": 38}, {"k": "grid", "cols": 38, "rows": 27}],
        [{"k": "areamodel", "a": 22, "b": 23, "split": "place"}, {"k": "array", "rows": 22, "cols": 23}, {"k": "grid", "cols": 23, "rows": 22}],
        [{"k": "areamodel", "a": 15, "b": 24, "split": "place"}, {"k": "array", "rows": 15, "cols": 24}, {"k": "grid", "cols": 24, "rows": 15}],
    ],
    "exit": [
        [{"k": "areamodel", "a": 26, "b": 31, "split": "place"}, {"k": "array", "rows": 31, "cols": 26}, {"k": "grid", "cols": 26, "rows": 31}],
        [{"k": "areamodel", "a": 34, "b": 26, "split": "place"}, {"k": "array", "rows": 26, "cols": 34}, {"k": "grid", "cols": 34, "rows": 26}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}, {"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}),
        ({"k": "array", "rows": 3, "cols": 46, "split": 40, "showTotal": True}, [{"k": "areamodel", "a": 46, "b": 3, "split": "place"}, {"k": "array", "rows": 3, "cols": 46, "split": 40, "showTotal": True}]),
        ({"k": "numberline", "from": 4300, "to": 4400, "step": 10, "labels": [4300, 4350, 4400], "marks": [4368]}, {"k": "numberline", "from": 4300, "to": 4400, "step": 10, "labels": [4300, 4350, 4400], "marks": [4368]}),
        ([{"k": "base10", "a": 246, "b": 178, "op": "+"}, {"k": "pvchart", "digits": "246"}], {"k": "numberline", "from": 246, "to": 424, "open": True, "jumps": [[246, 424, "+178"]]}),
    ],
    "prereq": [
        ([{"k": "base10", "a": 360, "b": 30, "op": "+"}, {"k": "pvchart", "digits": 390}], {"k": "pvchart", "digits": 390}),
        ({"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "grid", "cols": 4, "rows": 3}),
        ({"k": "pvchart", "cols": ["T", "O"], "digits": 26}, {"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": "ends", "marks": [26]}),
    ],
    "ido": [
        ({"k": "grid", "cols": 12, "rows": 5}, {"k": "grid", "cols": 12, "rows": 5}),
        ({"k": "grid", "cols": 26, "rows": 15}, {"k": "grid", "cols": 26, "rows": 15}),
        ({"k": "grid", "cols": 14, "rows": 21}, {"k": "grid", "cols": 14, "rows": 21}),
    ],
    "wedo": [
        ({"k": "grid", "cols": 42, "rows": 32}, {"k": "grid", "cols": 42, "rows": 32}),
        ({"k": "grid", "cols": 34, "rows": 23}, {"k": "grid", "cols": 34, "rows": 23}),
        ({"k": "grid", "cols": 57, "rows": 23}, {"k": "grid", "cols": 57, "rows": 23}),
        ({"k": "grid", "cols": 32, "rows": 46}, {"k": "grid", "cols": 32, "rows": 46}),
    ],
    "youdo": [
        ({"k": "grid", "cols": 21, "rows": 12}, {"k": "grid", "cols": 21, "rows": 12}),
        ({"k": "grid", "cols": 13, "rows": 24}, {"k": "grid", "cols": 13, "rows": 24}),
        ({"k": "array", "rows": 34, "cols": 27}, {"k": "column", "op": "x", "a": "27", "b": "34"}),
        ({"k": "grid", "cols": 45, "rows": 32}, {"k": "grid", "cols": 45, "rows": 32}),
        ({"k": "grid", "cols": 26, "rows": 32}, {"k": "grid", "cols": 26, "rows": 32}),
        ({"k": "grid", "cols": 38, "rows": 27}, {"k": "grid", "cols": 38, "rows": 27}),
        ({"k": "array", "rows": 22, "cols": 23}, [{"k": "areamodel", "a": 22, "b": 23, "split": "place"}, {"k": "array", "rows": 22, "cols": 23}]),
        ({"k": "array", "rows": 15, "cols": 24}, [{"k": "areamodel", "a": 15, "b": 24, "split": "place"}, {"k": "array", "rows": 15, "cols": 24}]),
    ],
    "exit": [
        ({"k": "grid", "cols": 26, "rows": 31}, {"k": "grid", "cols": 26, "rows": 31}),
        ({"k": "grid", "cols": 34, "rows": 26}, {"k": "grid", "cols": 34, "rows": 26}),
    ],
})
# ---- end best tools ----
