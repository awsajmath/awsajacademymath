"""G3 · Divide by 100 (support block).
Sources: WRM Y4 Spring Block 1 Step 6 (teaching slides, worksheet Q1 to Q10, answers, true or false) and its Guide D
teaching guide (Curriculum Hub). Whole-number answers only (no hundredths yet). Pictures are our own: place value
counters of 100 (in ten frames), counters of 1,000 exchanged for hundreds, and a Th | H | T | O chart with arrows that
move every digit 2 places to the right. Money: 100 dirhams = QR 1 (Tim, 24 Nov). Built by year batch yb30 in the new design."""
import math
import svg
from lessons import BOX, choices, yes_no, lines
from defs._yb04 import finish, N, guide, warm_guide, gd, W, vis, fr, big, T, PVF, PVN, ORANGE, INK, WR
from defs._yb30 import tf_rows, mc, calc

CF = {1000: "#e8def8", 100: "#d9ecf9"}
CS = {1000: "#7a4fb5", 100: "#2f6fd1"}


def counters(vals, r=34, gap=12, per_row=5, frame=False, minw=0):
    """place value counters (circles labeled 100 or 1,000), per_row in a row; frame=True draws ten frames behind them."""
    b = ""
    cell = 2 * r + gap
    n = len(vals)
    rows = (n + per_row - 1) // per_row
    for i, v in enumerate(vals):
        c, rr = i % per_row, i // per_row
        cx, cy = 4 + gap / 2 + c * cell + r, 4 + gap / 2 + rr * cell + r
        if frame:
            b += f'<rect x="{cx - r - gap / 2}" y="{cy - r - gap / 2}" width="{cell}" height="{cell}" fill="#fff" stroke="{INK}" stroke-width="2"/>'
        b += (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{CF[v]}" stroke="{CS[v]}" stroke-width="3"/>'
              + T(cx, cy + r * .3, f"{v:,}", r * (.62 if v < 1000 else .5)))
    if frame:   # empty cells to finish the ten frames
        for i in range(n, rows * per_row):
            c, rr = i % per_row, i // per_row
            x, y = 4 + c * cell, 4 + rr * cell
            b += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    w = 8 + min(n, per_row) * cell if not frame else 8 + per_row * cell
    if minw > w:   # room at the sides keeps a short row of counters from growing too tall on a slide
        b = f'<g transform="translate({(minw - w) / 2:.1f},0)">{b}</g>'
        w = minw
    return svg._svg(w, 8 + rows * cell, b)


def chart(num, write=True, cols=("Th", "H", "T", "O"), cw=104, rh=70, fs=44):
    """num on a Th | H | T | O chart, with an orange arrow from every digit to 2 places right (÷ 100) and an
    answer row under it (empty to write in when write=True)."""
    s = f"{num:0{len(cols)}d}"
    top = dict(zip(cols, s))
    ans = f"{num // 100:0{len(cols)}d}"
    lead = len(ans) - len(ans.lstrip("0"))
    bot = {k: ("" if i < lead else ans[i]) for i, k in enumerate(cols)}
    hh, band = 40, 46
    Wd = len(cols) * cw + 4
    y1 = 2 + hh
    y2 = y1 + rh + band
    H = y2 + rh + 4
    b = ""
    for i, k in enumerate(cols):
        x = 2 + i * cw
        b += f'<rect x="{x}" y="2" width="{cw}" height="{hh}" fill="{PVF[k]}" stroke="{INK}" stroke-width="1.8"/>' + T(x + cw / 2, 2 + hh / 2 + 6, PVN[k], 17)
        for y in (y1, y2):
            b += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="#fff" stroke="{INK}" stroke-width="1.8"/>'
        b += T(x + cw / 2, y1 + rh / 2 + fs * .36, top[k] if (i >= len(cols) - len(str(num))) else "", fs)
        if not write and bot[k]:
            b += T(x + cw / 2, y2 + rh / 2 + fs * .36, bot[k], fs, fill="#1f6fb2")
    # arrows: every digit that is not a placeholder zero moves 2 places right
    digits = str(num)
    nz = len(digits.rstrip("0"))
    first = len(cols) - len(digits)
    for j in range(nz):
        i = first + j
        if i + 2 >= len(cols): continue
        x0 = 2 + i * cw + cw / 2
        x1 = x0 + 2 * cw
        ya, yb = y1 + rh + 4, y2 - 4
        b += f'<line x1="{x0}" y1="{ya}" x2="{x1 - 8}" y2="{yb - 4}" stroke="{ORANGE}" stroke-width="3.5"/>'
        a = math.atan2(yb - ya, x1 - x0)
        p1 = (x1 - 15 * math.cos(a - .45), yb - 15 * math.sin(a - .45))
        p2 = (x1 - 15 * math.cos(a + .45), yb - 15 * math.sin(a + .45))
        b += f'<polygon points="{x1:.1f},{yb} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{ORANGE}"/>'
    out = svg._svg(Wd, H, b)
    return WR(out) if write else out


def pentagon(r=70):
    pts = " ".join(f"{80 + r * math.cos(-math.pi / 2 + 2 * math.pi / 5 * i):.1f},{80 + r * math.sin(-math.pi / 2 + 2 * math.pi / 5 * i):.1f}" for i in range(5))
    return svg._svg(160, 150, f'<polygon points="{pts}" fill="#dff2d8" stroke="{INK}" stroke-width="3"/>')


L = dict(
    id="G3_Divide_by_100", warm_h=30, check_h=48,
    tools=["pvchart", "counters", "bundles", "equalgroups"],
    grade="Grade 3",
    title="Divide by 100",
    ican="I can divide by 100: every digit moves 2 places to the right.",
    ccss="4.NBT.A.1, 5.NBT.A.2",
    wrm="WRM Year 4 · Spring Block 1 · Step 6",
    student_intro="In this lesson we will divide by 100. We count the hundreds, and every digit moves 2 places to the right.",
    warm4=[
        W(calc("47 + 38 ="), "85", "47 + 38 = ___", "Add", "fluency", calc=True),
        W(calc("5,000 − 1,250 ="), "3,750", "5,000 − 1,250 = ___", "Subtract", "last week", calc=True),
        W(f'Circle the factor pair of 12.{choices(["3 and 4", "5 and 2", "6 and 3"])}', "3 and 4",
          "Which is a factor pair of 12: 3 and 4, 5 and 2, or 6 and 3?", "Factor pairs", "last month"),
        W(f'Count the sides.{vis(pentagon())}{fr(f"{BOX} sides")}', "5 sides", "How many sides does a pentagon have?", "Shapes", "last term"),
    ],
    prereq=[
        dict(q=f'Complete.{big(f"1,000 = {BOX} hundreds")}', a="10", slide="1,000 = ___ hundreds"),
        dict(q=calc("300 ÷ 10 ="), a="30", slide="300 ÷ 10 = ___", calc=True),
        dict(q=f'Complete.{big(f"800 = {BOX} hundreds")}', a="8", slide="800 = ___ hundreds"),
    ],
    intro=dict(
        vocab=[("divide", "split into equal groups"), ("hundred", "100: 10 tens"), ("exchange", "swap 1 thousand for 10 hundreds")],
        svg=chart(4300, write=False),
        rule="To divide by 100, count the hundreds. Every digit moves 2 places to the right. ÷ 100 is the same as ÷ 10, then ÷ 10.",
        stem="There are ___ hundreds in ___. ___ ÷ 100 = ___.",
    ),
    ido=[
        dict(prompt="How many hundreds are in 700? Divide 700 by 100.", svg=counters([100] * 7, frame=True),
             work=fr(f"700 ÷ 100 = {BOX}"), a="7 hundreds. 700 ÷ 100 = 7.",
             notes="SAY: “Each counter is 100. How many groups of 100 make 700?” Count: 1, 2 ... 7. “There are 7 hundreds in 700. 700 ÷ 100 = 7.”"),
        dict(prompt="Divide 2,100 by 100. Exchange the thousands.", svg=counters([1000, 1000, 100], minw=430),
             work=fr(f"2 thousands = {BOX} hundreds") + fr(f"2,100 ÷ 100 = {BOX}"), a="20 hundreds. 2,100 ÷ 100 = 21.",
             notes="SAY: “We need hundreds. 1 thousand is 10 hundreds.” 2 thousands = 20 hundreds. “20 hundreds and 1 more hundred: 21 hundreds.” 2,100 ÷ 100 = 21."),
        dict(prompt="Divide 4,300 by 100 on the place value chart.", svg=chart(4300),
             work=fr(f"4,300 ÷ 100 = {BOX}"), a="43",
             notes="SAY: “Dividing by 100 makes the number 100 times smaller. Every digit moves 2 places to the right.” 4 thousands become 4 tens. 3 hundreds become 3 ones. 43."),
    ],
    wedo=[
        dict(prompt="Dates come in boxes of 100. There are 900 dates. How many boxes?",
             work=fr(f"900 ÷ 100 = {BOX}"), a="9 boxes",
             notes="ASK: “How many dates in 1 box?” 100. “So we count the hundreds in 900.” 9 hundreds: 9 boxes."),
        dict(prompt="Divide 1,000 by 100.", svg=counters([100] * 10, frame=True),
             work=fr(f"1,000 = {BOX} hundreds") + fr(f"1,000 ÷ 100 = {BOX}"), a="10 hundreds. 1,000 ÷ 100 = 10.",
             notes="ASK: “How many counters of 100 fill the ten frame?” 10. “1 thousand = 10 hundreds. 1,000 ÷ 100 = 10.”"),
        dict(prompt="100 dirhams make QR 1. Noor has 600 dirhams. How many riyals?",
             work=fr(f"600 ÷ 100 = {BOX}"), a="6. Noor has QR 6.",
             notes="ASK: “How many dirhams make QR 1?” 100. “How many hundreds in 600?” 6. Noor has QR 6."),
        dict(prompt="Tiny says: “To find 100 × □ = 1,600, I multiply 1,600 by 100.” Is Tiny right?",
             svg=svg.speech("Tiny", "I multiply 1,600 by 100.", 260), work=yes_no() + fr(f"1,600 ÷ 100 = {BOX}"),
             a="No. Use the inverse: 1,600 ÷ 100 = 16. 100 × 16 = 1,600.",
             notes="ASK: “What undoes × 100?” ÷ 100. 1,600 ÷ 100 = 16. CHECK: 100 × 16 = 1,600. ✓ “Tiny multiplied again: that makes 160,000.”"),
    ],
    youdo=[
        dict(stars=1, prompt="", work=calc("500 ÷ 100 ="), calc=True, a="5"),
        dict(stars=1, prompt="Divide 1,300 by 100. Exchange the thousand.", svg=counters([1000, 100, 100, 100], minw=430),
             work=fr(f"1,300 = {BOX} hundreds") + fr(f"1,300 ÷ 100 = {BOX}"), a="13 hundreds. 1,300 ÷ 100 = 13."),
        dict(stars=1, prompt="Divide 2,500 by 100 on the chart. Write the digits.", svg=chart(2500),
             work=fr(f"2,500 ÷ 100 = {BOX}"), a="25"),
        dict(stars=2, prompt="Which is equal to 8,000 ÷ 100? Circle it.", work=mc(["8", "80", "800", "8,000"]), a="b) 80"),
        dict(stars=2, prompt="Circle True or False for each one.", work=tf_rows("600 ÷ 100 = 6", "3,000 ÷ 100 = 300", "4,700 ÷ 100 = 47"),
             a="True. False (3,000 ÷ 100 = 30). True.", wide=True),
        dict(stars=2, prompt="Find the missing numbers.", work=fr(f"{BOX} ÷ 100 = 52") + fr(f"100 × {BOX} = 1,800"), a="5,200 and 18"),
        dict(stars=3, prompt="Ali says: “7,000 ÷ 100 = 700.” Is Ali right? Explain why.", work=yes_no() + lines(1),
             a="No. 7,000 is 70 hundreds, so 7,000 ÷ 100 = 70. 700 is 7,000 ÷ 10: Ali moved the digits only 1 place."),
        dict(stars=3, wide=True, work=True, multistep=True,
             prompt="Each gem is worth 100 points. Sara has 4,300 points. Yousef has 800 points. How many gems do they have in total?",
             a="Sara: 4,300 ÷ 100 = 43 gems. Yousef: 800 ÷ 100 = 8 gems. 43 + 8 = 51 gems."),
    ],
    exit=[
        dict(wide=True, calc=False, prompt="Complete.", work=fr(f"2,300 ÷ 100 = {BOX}"), a="23"),
        dict(wide=True, prompt="Complete. Explain why the answers are different.", work=fr(f"600 ÷ 10 = {BOX}") + fr(f"600 ÷ 100 = {BOX}") + lines(1),
             a="60 and 6. ÷ 10 moves the digits 1 place; ÷ 100 moves them 2 places."),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 1 · Step 6 · Divide by 100"
L["guide_url"] = "https://drive.google.com/file/d/1ZMZt7rb2Jpsa5xEE6R5a1Qc4ygpNkSvD/view"
L["guide"] = guide(
    one="Dividing by 100 makes a number 100 times smaller (the same as ÷ 10, then ÷ 10), so every digit moves 2 places to the right: “There are ___ hundreds in ___. ___ ÷ 100 = ___.”",
    dnm="move EVERY digit 2 places, not 1 (7,000 ÷ 100 is 70, not 700). Never teach “take off two zeros”: it breaks with decimals later.",
    model="Counters of 100 in ten frames (how many hundreds?), then exchange thousands for hundreds, then the Th | H | T | O chart with arrows 2 places right.",
    avoid="“Take off two zeros”, “move the decimal point”. Hundredths and decimals (later steps).",
    strands=["add (fluency)", "subtract 4-digit numbers", "factor pairs", "shapes"],
    checks=["1,000 = 10 hundreds.", "300 ÷ 10 = 30 (÷ 10 moves 1 place).", "800 = 8 hundreds."],
    gate="if ÷ 10 and “1,000 = 10 hundreds” are not secure, ÷ 100 becomes a trick. Run the instructional assistant pre-teach: 2,100 ÷ 10 ÷ 10 on the chart.",
    vocab=[("divide", "split into equal groups"), ("hundred", "100: 10 tens"), ("exchange", "swap 1 thousand for 10 hundreds")],
    words=["“How many groups of 100 are in this number?”", "“Exchange 1 thousand for 10 hundreds. How many hundreds now?”",
           "“÷ 100 is the same as ÷ 10, then ÷ 10. How many places?”", "“Move every digit 2 places to the right.”"],
    routine="Read it, show it (counters, exchange or chart), count the hundreds, say the stem, write it.",
    route=["Counters of 100: 700 is 7 hundreds, so 700 ÷ 100 = 7.", "Exchange: 2,100 = 2 thousands + 1 hundred = 21 hundreds, so 21.",
           "Place value chart: 4,300 ÷ 100, every digit moves 2 places right: 43.", "Inverse: 100 × ? = 1,600, so 1,600 ÷ 100 = 16."],
    ido_watch=["<b>“Take off two zeros”:</b> “Show it on the chart. How many places do the digits move?”",
               "<b>Moves digits only 1 place:</b> “That is ÷ 10. ÷ 100 is ÷ 10 twice: 2 places.”"],
    talk="Partner A points to each digit and says its place; partner B moves it 2 places right; both say the stem.",
    wedo_watch=["<b>Multiplies to find a missing factor (Tiny):</b> “Use the inverse. What undoes × 100?”",
                "<b>Cannot exchange:</b> swap a 1,000 counter for 10 counters of 100 and count them."],
    stuck="Go back to 3-digit numbers: 400 ÷ 100 with counters of 100. Then do it as ÷ 10, then ÷ 10 on the chart.",
    indep="Check every student's first ★ problem within 2 minutes. Keep the place value chart and counters on the tables.",
    skip="Protect: count the hundreds and move every digit 2 places right. Leave the ★★★ explain and gem problems until the chart move is secure.",
    exits=["2,300 ÷ 100 = 23. Shows: divides by 100 with an exchange.",
           "600 ÷ 10 = 60 and 600 ÷ 100 = 6. Shows: tells ÷ 10 (1 place) from ÷ 100 (2 places)."],
    show="Show 100 × ? = 2,400 and Tiny: “I multiply 2,400 by 100.” “Do you agree? Use the inverse.” (2,400 ÷ 100 = 24.)",
    stems="“There are ___ hundreds in ___.” “___ ÷ 100 = ___.” “Every digit moves 2 places to the right.”",
    support="Place value counters (100 and 1,000), a Th | H | T | O chart, base 10.")
L["warm_guide"] = warm_guide(["add (fluency)", "subtract 4-digit numbers", "factor pairs", "shapes"],
                             "Grid paper for boxes 1 and 2; 12 counters to make arrays for box 3; a shape card to touch each side for box 4.")
L["learn_guide"] = gd(intro="In this lesson we will divide by 100.",
                      point="Dividing by 100 asks: how many hundreds? 1 thousand is 10 hundreds. Every digit moves 2 places to the right.",
                      ell="Pre-teach 3 words: divide, hundred, exchange. Gesture: sweep a hand to the right 2 times for ÷ 100.",
                      student="“There are ___ hundreds in ___. ___ ÷ 100 = ___.” Rehearse: choral, partner, alone.",
                      tier2="Build the number with counters of 1,000 and 100. Exchange each 1,000 for 10 hundreds. Count the hundreds.")

PV = lambda n, **k: dict({"k": "pvchart", "digits": n, "cols": ["Th", "H", "T", "O"]}, **k)
CT = lambda n: {"k": "counters", "n": n, "rows": 5}
EG = lambda g: {"k": "equalgroups", "groups": g, "each": 100}

finish(L, {
    "prereq": [
        N("In this problem we find the hundreds in 1,000.", "1 thousand is 10 hundreds. We use this to exchange.",
          ["Count in 100s to 1,000.", "Count the hundreds: 10.", "Write 10."], "Frame: “1,000 = ___ hundreds.”", "Count 10 counters of 100.",
          "Writing 100 or 1. Response: “Count in 100s: how many jumps to 1,000?”", tools=[PV(1000), CT(10)]),
        N("In this problem we divide 300 by 10.", "÷ 10 moves every digit 1 place to the right: 3 hundreds become 3 tens.",
          ["Put 300 on the chart.", "Move the 3 one place right.", "Read 30."], "Gesture: sweep right once.", "Slide a counter on the chart.",
          "Writing 3 (2 places). Response: “÷ 10 is 1 place. 3 hundreds become 3 tens.”", tools=[PV(300)]),
        N("In this problem we find the hundreds in 800.", "800 is 8 groups of 100, so 800 = 8 hundreds.",
          ["Count in 100s to 800.", "Count the hundreds: 8.", "Write 8."], "Frame: “800 = ___ hundreds.”", "Lay out counters of 100.",
          "Writing 80. Response: “How many counters of 100?”", tools=[CT(8), PV(800)],
          stuck="Gate: if this is not secure, run the instructional assistant pre-teach first."),
    ],
    "ido": [
        N("In this problem we find the hundreds in 700.", "÷ 100 asks: how many groups of 100? 7 counters of 100 make 700, so 700 ÷ 100 = 7.",
          ["Point to each counter: 100.", "Count the counters: 7.", "Say “7 hundreds in 700.”", "Write 700 ÷ 100 = 7."],
          "Frame: “There are ___ hundreds in 700.”", "Real place value counters in a ten frame.",
          "Writing 70 (÷ 10). Response: “Count the counters of 100.”", tools=[CT(7), EG(7)], student="“700 ÷ 100 = 7.”"),
        N("In this problem we divide 2,100 by 100 with an exchange.", "We need hundreds. Each thousand is 10 hundreds: 20 + 1 = 21 hundreds.",
          ["Exchange each 1,000 for 10 hundreds.", "2 thousands = 20 hundreds.", "Add the 1 hundred: 21.", "Write 2,100 ÷ 100 = 21."],
          "Say and swap: “1 thousand = 10 hundreds.”", "Swap real 1,000 counters for 10 counters of 100.",
          "Writing 2 (only the thousands) or 201. Response: “Count all the hundreds after the exchange.”", tools=[PV(2100), CT(21)],
          student="“There are 21 hundreds in 2,100.”"),
        N("In this problem we divide 4,300 by 100 on the chart.", "÷ 100 is ÷ 10, then ÷ 10, so every digit moves 2 places to the right.",
          ["Point to each digit and its place.", "Move 4 thousands 2 places: 4 tens.", "Move 3 hundreds 2 places: 3 ones.", "Read 43."],
          "Gesture: sweep right 2 times. Frame: “The ___ moves to the ___.”", "Counters on a real chart; slide them 2 columns.",
          "Writing 430 (1 place). Response: “That is ÷ 10. Move 1 more place.”", tools=[PV(4300)],
          say="“Every digit moves 2 places to the right.”", student="“4,300 ÷ 100 = 43.”"),
    ],
    "wedo": [
        N("In this problem we find the boxes of 100 dates.", "Boxes of 100: count the hundreds in 900. 9 hundreds, so 9 boxes.",
          ["1 box is 100 dates.", "Count the hundreds in 900: 9.", "Write 9 boxes."], "Pre-teach “box of 100” with a drawing.",
          "Count counters of 100.", "Answering 90 boxes. Response: “Each box is 100, not 10.”", tools=[CT(9), EG(9)]),
        N("In this problem we divide 1,000 by 100.", "10 counters of 100 fill the ten frame: 1,000 = 10 hundreds, so 1,000 ÷ 100 = 10.",
          ["Count the counters: 10.", "Write 10 hundreds.", "Write 1,000 ÷ 100 = 10."], "Partners say the stem together.", "Touch each counter.",
          "Writing 1 or 100. Response: “How many counters of 100?”", tools=[CT(10), PV(1000)]),
        N("In this problem we change 600 dirhams to riyals.", "QR 1 is 100 dirhams, so we count the hundreds: 600 ÷ 100 = 6. QR 6.",
          ["100 dirhams = QR 1.", "600 ÷ 100 = 6.", "Write QR 6."], "Pre-teach “dirham” and “riyal”. Frame: “___ dirhams make QR ___.”",
          "Count 6 groups of 100 counters.", "Writing QR 60. Response: “How many hundreds in 600?”",
          tools=[{"k": "coins", "bills": [1, 1, 1, 1, 1, 1], "price": "QR 6"}, PV(600)]),
        N("In this problem we check Tiny.", "The number is missing. The inverse of × 100 is ÷ 100: 1,600 ÷ 100 = 16.",
          ["The missing number × 100 = 1,600.", "Use the inverse: ÷ 100.", "1,600 ÷ 100 = 16.", "Check: 100 × 16 = 1,600."],
          "Frame: “Tiny is not right because ___.”", "Put 1,600 on the chart and move the digits 2 places right.",
          "Agreeing with Tiny. Response: “1,600 × 100 is huge. Does 100 × 160,000 give 1,600?”", tools=[PV(1600)]),
    ],
    "youdo": [
        N("In this problem we divide 500 by 100.", "500 is 5 hundreds, so 500 ÷ 100 = 5.", ["Count the hundreds in 500: 5.", "Write 5."],
          "Frame: “There are ___ hundreds in 500.”", "Use 5 counters of 100.", "Writing 50. Response: “÷ 100 is 2 places.”",
          tell="“How many hundreds in 500?”", tools=[CT(5), PV(500)]),
        N("In this problem we divide 1,300 by 100.", "1 thousand = 10 hundreds, and 3 more: 13 hundreds.",
          ["Exchange the 1,000 for 10 hundreds.", "Add 3 hundreds: 13.", "Write 13."], "Frame: “There are ___ hundreds in 1,300.”",
          "Swap the 1,000 counter for 10 counters of 100.", "Writing 3 or 103. Response: “The thousand is 10 hundreds too.”",
          tell="“Exchange the thousand first.”", tools=[PV(1300), CT(13)]),
        N("In this problem we divide 2,500 by 100 on the chart.", "Every digit moves 2 places right: 2 thousands become 2 tens, 5 hundreds become 5 ones.",
          ["Move the 2 to the tens.", "Move the 5 to the ones.", "Read 25."], "Frame: “The 2 moves to the ___.”", "Counters on a chart.",
          "Writing 250. Response: “Did the digits move 2 places?”", tell="“Follow each arrow 2 places.”", tools=[PV(2500)]),
        N("In this problem we choose the answer to 8,000 ÷ 100.", "8,000 is 80 hundreds, so 8,000 ÷ 100 = 80.",
          ["8 thousands move 2 places right.", "8 thousands become 8 tens: 80.", "Circle b."], "Read the 4 choices aloud.",
          "Check each choice × 100 on the chart.", "Circling 800 (÷ 10). Response: “Count the places: 2.”",
          tell="“Dividing makes it smaller. Count 2 places.”", tools=[PV(8000)]),
        N("In this problem we check if each equation is true.", "Count the places: 3,000 ÷ 100 is 30 (3 thousands become 3 tens), not 300.",
          ["Read one equation.", "Move the digits 2 places right.", "Same: True. Not the same: False."],
          "Teach True = right, False = not right. Frame: “It is false because ___.”", "One chart; check one line at a time.",
          "Calling 3,000 ÷ 100 = 300 true. Response: “300 is ÷ 10. Move 1 more place.”", tell="“Check every one on the chart.”",
          tools=[PV(3000), PV(4700)]),
        N("In this problem we find the missing numbers.", "× 100 undoes ÷ 100: 52 × 100 = 5,200. ÷ 100 undoes × 100: 1,800 ÷ 100 = 18.",
          ["Line 1: use the inverse, × 100.", "52 × 100 = 5,200.", "Line 2: use the inverse, ÷ 100.", "1,800 ÷ 100 = 18."],
          "Frame: “The inverse of ÷ 100 is ___.”", "Put each number on the chart; move 2 places.",
          "Writing 0.52 or 180,000. Response: “Check: put your number back in.”", tell="“Check each answer by doing the first step.”",
          tools=[PV(5200), PV(1800)]),
        N("In this problem we check Ali and explain why.", "7,000 is 70 hundreds, so 7,000 ÷ 100 = 70. Ali moved the digits only 1 place (÷ 10).",
          ["Put 7,000 on the chart.", "Move the 7 two places: 7 tens.", "Write No.", "Explain: Ali divided by 10."],
          "Frame: “Ali is not right because ___.”", "Slide a counter 2 columns on a real chart.",
          "Agreeing with Ali. Response: “How many places did Ali move the 7?”", tell="“Count the places on the chart.”",
          tools=[PV(7000)], reveals="Tells ÷ 10 from ÷ 100."),
        N("In this problem we find the gems in total.", "Two steps: change each number of points to gems (÷ 100), then add: 43 + 8 = 51.",
          ["Sara: 4,300 ÷ 100 = 43 gems.", "Yousef: 800 ÷ 100 = 8 gems.", "Add: 43 + 8 = 51.", "Write 51 gems."],
          "Pre-teach “worth” and “points”. Frame: “___ points is ___ gems.”", "Use the chart for each number.",
          "Adding points and stopping at 5,100. Response: “How many gems? Divide by 100.”", tell="“There are 2 steps. Use the grid.”",
          tools=[PV(4300), PV(800), PV(5100)], reveals="Uses ÷ 100 in a 2-step problem."),
    ],
    "exit": [
        N("In this problem we divide 2,300 by 100.", "2,300 is 23 hundreds: 23.", ["Move every digit 2 places right.", "Write 23."],
          "Read it aloud once.", "Allow the chart.", "Writing 230. Response: note who moves 1 place only.", tools=[PV(2300)],
          reveals="Divides by 100."),
        N("In this problem we divide 600 by 10 and by 100.", "÷ 10 moves the digits 1 place (60); ÷ 100 moves them 2 places (6).",
          ["600 ÷ 10: 1 place: 60.", "600 ÷ 100: 2 places: 6.", "Explain the difference out loud."], "Point to the boxes.", "No adult prompting.",
          "Writing 60 for both. Response: note it; reteach ÷ 10 twice tomorrow.", tools=[PV(600)], reveals="Tells ÷ 10 from ÷ 100."),
    ],
})

# layout: 1,000 = 10 hundreds is the check (A); the We Do ten frame of 1,000 is left out so more You Do fit on 5 pages
L["wedo"].pop(1)
L["wedo"][0]["calc"] = False
L["wedo"][1]["calc"] = False
# You Do order: the sheet keeps the first ★, ★★ and ★★★ and moves the rest from the end, so the small test-format
# items (multiple choice, true / false) come first and the big pictures later
_yd = L["youdo"]
_yd[3]["stars"] = 1
_yd[2]["stars"] = 2
L["youdo"] = [_yd[0], _yd[3], _yd[1], _yd[4], _yd[2], _yd[5], _yd[6], _yd[7]]

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wadd, wsub, PV, EG, MON, SH, ARR, c  # noqa: E402

TH = ["Th", "H", "T", "O"]


def h100(n, extra=None):
    """support card: a multiple of 100 divided by 100."""
    q = n // 100
    th = n // 1000
    st = [f"Build {c(n)} with place value counters."]
    if th: st.append(f"Exchange each thousand for 10 hundreds: {q} hundreds in all.")
    st.append(f"Count the hundreds: {q}. {c(n)} ÷ 100 = {q}.")
    return S(st, [f"Draw {c(n)} in a Th H T O chart.", "Divide by 100: every digit moves 2 places right.", f"Read: {q}."],
             f"“How many hundreds in {c(n)}? {q}.”", [PV(n, TH), EG(q, 100) if q <= 12 else PV(q, TH)], extra)


done(L, warm=[
    wadd(47, 38),
    wsub(5000, 1250),
    W("In this box we find a factor pair of 12.", ["Try each pair: multiply.", "3 × 4 = 12. 5 × 2 = 10. 6 × 3 = 18.", "3 and 4."],
      "A factor pair multiplies to make the number.", "Frame: “3 × 4 = 12, so 3 and 4 is a factor pair.”", "Make arrays with 12 counters.",
      "Choosing 5 and 2 (adds to 7) or 6 and 3. Response: “Multiply the pair. Is it 12?”", [{"k": "factorpairs", "n": 12}],
      S(["Take 12 counters. Make 3 rows of 4.", "Try 5 rows of 2: only 10. Try 6 rows of 3: you need 18."], ["Draw a 3 by 4 array.", "Count: 12."], "“3 rows of 4 is 12.”", [ARR(3, 4, showTotal=True), {"k": "factorpairs", "n": 12}])),
    W("In this box we count the sides of a pentagon.", ["Put a finger on one side.", "Count each side as you go round: 5.", "A pentagon has 5 sides."],
      "A pentagon has 5 straight sides.", "Frame: “A pentagon has ___ sides.”", "Make a pentagon with 5 straws.",
      "Counting a side twice. Response: “Put a dot on the side you start on.”", [SH("pentagon")],
      S(["Make a pentagon with 5 straws.", "Count the straws: 5."], ["Draw a pentagon. Tick each side as you count.", "5 ticks."], "“Penta means 5.”", [SH("pentagon")])),
], sup={
    "prereq": [
        S(["Count 10 hundred flats.", "Stack them: the same as 1 thousand cube."], ["Draw 1,000 in a Th H T O chart.", "Swap the thousand for 10 hundreds."], "“1 thousand is 10 hundreds.”", [PV(1000, TH)]),
        S(["Build 300 with 3 hundred flats.", "Swap each flat for 10 ten rods: 30 tens.", "Share 30 tens into 10 groups: 3 tens (30) in each."], ["Draw 300 in the chart.", "Divide by 10: each digit moves 1 place right: 30."], "“300 ÷ 10 = 30.”", [PV(300, TH)]),
        S(["Build 800 with hundred flats.", "Count the flats: 8."], ["Draw 800 in the chart.", "The 8 is in the hundreds."], "“800 is 8 hundreds.”", [PV(800, TH)]),
    ],
    "ido": [h100(700), h100(2100), h100(4300)],
    "wedo": [
        h100(900, "Each box is 100 dates: count the boxes."),
        S(["Count 600 dh in coins. Make piles of 100 dh.", "Swap each pile for a QR 1 note: 6 notes."], ["Draw 600 in the chart.", "600 ÷ 100 = 6."], "“100 dirhams make QR 1.”", [MON([1] * 6, []), PV(600, TH)]),
        S(["Build 1,600 with counters. Swap the thousand for 10 hundreds: 16 hundreds.", "100 × 16 = 1,600, so the missing number is 16."], ["Draw 1,600 in the chart.", "Use the inverse: 1,600 ÷ 100 = 16."],
          "“To find the missing number, divide.”", [PV(1600, TH)]),
    ],
    "youdo": [
        h100(500),
        h100(8000),
        h100(1300),
        S(["Build each number with counters. Count its hundreds.", "3,000 is 30 hundreds: 3,000 ÷ 100 = 30, not 3."], ["Draw each in the chart.", "Move each digit 2 places right."], "“Count the hundreds.”", [PV(3000, TH), PV(4700, TH)]),
        h100(2500),
        S(["? ÷ 100 = 52: the number has 52 hundreds. Build 52 hundred counters: 5,200.", "100 × ? = 1,800: how many hundreds in 1,800? 18."], ["Draw each in the chart.", "× 100: 2 places left. ÷ 100: 2 places right."],
          "“× 100 and ÷ 100 undo each other.”", [PV(5200, TH), PV(1800, TH)]),
        h100(7000, "Ali moved the digits only 1 place (that is ÷ 10)."),
        S(["Sara: 4,300 points is 43 hundreds: 43 gems.", "Yousef: 800 points is 8 hundreds: 8 gems.", "43 + 8 = 51 gems."], ["Draw both in the chart.", "÷ 100 for each, then add."],
          "“Each gem is 100 points: count the hundreds.”", [PV(4300, TH), PV(800, TH)]),
    ],
    "exit": [
        h100(2300),
        S(["Build 600 with 6 hundred flats.", "÷ 10: 60 (60 tens). ÷ 100: 6 (6 hundreds)."], ["Draw 600 in the chart twice.", "Move the digits 1 place, then 2 places."], "“÷ 10 is 1 place. ÷ 100 is 2 places.”", [PV(600, TH)]),
    ],
})

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Dividing by 100 with place value is Grade 4-5 (4.NBT.A.1, 5.NBT.A.2)."
