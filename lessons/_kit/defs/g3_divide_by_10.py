"""G3 · Divide by 10.
Sources: WRM Y4 Spring Block 1 Step 5 (teaching slides, worksheet Q1 to Q10, answers) and its Guide D teaching guide
(Curriculum Hub). Whole-number answers only (no tenths yet). Pictures are our own: arrays of rows of 10, base 10
(hundreds exchanged for tens), and an H | T | O chart with arrows that move every digit one place to the right
(defs/_yb04.py). Money: QR and 10 dh coins, no decimal point in G3 (Tim, 24 and 27 Nov)."""
import math
import svg
from lessons import BOX, choices, coins_svg
from defs._yb04 import eqs, finish, N, guide, warm_guide, gd, W, vis, fr, big, pv_digits, F, INK


def hexagon(r=62):
    pts = " ".join(f"{70 + r * math.cos(math.pi / 3 * i):.1f},{68 + r * math.sin(math.pi / 3 * i):.1f}" for i in range(6))
    return svg._svg(140, 136, f'<polygon points="{pts}" fill="#d9ecf9" stroke="{INK}" stroke-width="3"/>')


def rows10(n, r=7, gap=19):
    """n rows of 10 dots: n groups of 10."""
    return svg.dot_array(n, 10, r=r, gap=gap)


def chart(num, write=True, label=None):
    """the number on an H | T | O chart, an empty row under it, and the jumps one place right (÷ 10)."""
    s = f"{num:03d}"
    top = {"H": s[0], "T": s[1], "O": s[2]}
    bot = {"H": "", "T": None, "O": None} if write else {"H": "", "T": s[0], "O": s[1]}
    return pv_digits([top, bot], arrows=True, labels=label, cw=100, rh=60, fs=38)


L = dict(
    id="G3_Divide_by_10", warm_h=30, check_h=48,
    tools=["pvchart", "array", "bundles", "equalgroups"],
    grade="Grade 3",
    title="Divide by 10",
    ican="I can divide by 10: every digit moves one place to the right.",
    ccss="4.NBT.A.1, 5.NBT.A.2",
    wrm="WRM Year 4 · Spring Block 1 · Step 5",
    warm4=[
        W(big("83 − 47 ="), "36", "83 − 47 = ___", "Add and subtract", "fluency", calc=True),
        W(f'Find half.{big(f"Half of 18 = {BOX}")}', "9", "Half of 18 = ___", "Fractions", "last week"),
        W(f'Count the sides.{vis(hexagon())}{fr(f"{BOX} sides")}', "6 sides", "How many sides does a hexagon have?", "Shapes", "last month"),
        W(f'Complete.{big(f"1 m = {BOX} cm")}', "100 cm", "1 m = ___ cm", "Measurement", "last term"),
    ],
    prereq=[
        dict(q=eqs("100 = [] tens", fs=34, bw=64, bh=48, split=False), a="10", slide="100 = ___ tens"),
        dict(q=eqs("4 × 10 = []", fs=34, bw=64, bh=48, split=False), a="40", slide="4 × 10 = ___"),
        dict(q=f'Complete.{big(f"40 = {BOX} tens")}', a="4", slide="40 = ___ tens"),
    ],
    intro=dict(
        vocab=[("divide", "split into equal groups"), ("tens", "groups of 10"), ("place", "where a digit is: H, T, O")],
        svg=chart(350, write=False),
        rule="To divide by 10, count the tens. Every digit moves one place to the right.",
        stem="There are ___ tens in ___. ___ ÷ 10 = ___.",
    ),
    ido=[
        dict(prompt="Divide 220 by 10. Exchange the hundreds for tens.", svg=svg.base10_hto(2, 2, 0, s=6),
             work=fr(f"220 = {BOX} tens") + fr(f"220 ÷ 10 = {BOX}"), a="22 tens. 220 ÷ 10 = 22.",
             notes="SAY: 'We need groups of 10. The hundreds are too big.' 'Exchange 1 hundred for 10 tens.' 2 hundreds = 20 tens. "
                   "'20 tens and 2 more tens: 22 tens.' Write 220 ÷ 10 = 22."),
        dict(prompt="Divide 350 by 10 on the place value chart.", svg=chart(350),
             work=fr(f"350 ÷ 10 = {BOX}"), a="35",
             notes="SAY: 'Dividing by 10 makes the number 10 times smaller.' Move each digit one place to the right: 3 hundreds become 3 tens, "
                   "5 tens become 5 ones. Write 35. ASK: 'Did every digit move?'"),
    ],
    wedo=[
        dict(prompt="Divide 70 by 10. Use the array.", svg=rows10(7, r=6, gap=16),
             work=fr(f"70 = {BOX} tens") + fr(f"70 ÷ 10 = {BOX}"), a="7 groups of 10. 70 ÷ 10 = 7.",
             notes="Partners count the rows of 10 together. Both say: 'There are 7 groups of 10 in 70.'"),
        dict(prompt="Wafa divides 150 by 10. Complete.", svg=svg.base10_hto(1, 5, 0, s=6),
             work=fr(f"1 hundred = {BOX} tens") + fr(f"150 = {BOX} tens") + fr(f"150 ÷ 10 = {BOX}"),
             a="1 hundred = 10 tens. 15 tens. 150 ÷ 10 = 15.",
             notes="ASK: 'Why does Wafa exchange the hundred?' (To have only tens.) '10 tens and 5 tens: 15 tens.' Write 15."),
        dict(prompt="Lulwa says 250 ÷ 10 = 205. Is Lulwa correct?", svg=pv_digits([{"H": "2", "T": "5", "O": "0"}, {"H": "2", "T": "0", "O": "5"}],
                                                                                 labels=["250", "Lulwa"]),
             work=choices(["Yes", "No"]) + fr(f"250 ÷ 10 = {BOX}"), a="No. Lulwa only moved the tens. Every digit moves: 25.",
             notes="ASK: 'Which digit did Lulwa move?' (Only the 5.) 'The 2 hundreds must move too.' Move both: 2 tens, 5 ones = 25."),
        dict(prompt="Balloons come in bags of 10. Sara has 130 balloons. Find the bags.", svg=None,
             work=fr(f"130 ÷ 10 = {BOX} bags"), a="13 bags",
             notes="ASK: 'How many balloons in 1 bag?' (10.) 'So we find the tens in 130.' 1 hundred = 10 tens, and 3 tens: 13 tens. 13 bags."),
    ],
    youdo=[
        dict(stars=1, prompt="Divide by 10.", work=big(f"30 ÷ 10 = {BOX}"), calc=False, a="3"),
        dict(stars=1, prompt="Divide 50 by 10. Use the array.", svg=rows10(5, r=6, gap=16),
             work=fr(f"50 = {BOX} tens") + fr(f"50 ÷ 10 = {BOX}"), a="5 groups of 10. 50 ÷ 10 = 5."),
        dict(stars=1, prompt="Divide 230 by 10.", svg=svg.base10_hto(2, 3, 0, s=6),
             work=fr(f"230 = {BOX} hundreds + {BOX} tens") + fr(f"230 ÷ 10 = {BOX}"), a="2 hundreds + 3 tens. 230 ÷ 10 = 23."),
        dict(stars=2, prompt="Divide 410 by 10 on the place value chart.", svg=chart(410), work=fr(f"410 ÷ 10 = {BOX}"), a="41"),
        dict(stars=2, prompt="Divide by 10.", work=fr(f"270 ÷ 10 = {BOX}") + fr(f"720 ÷ 10 = {BOX}"), a="27 and 72", calc=False),
        dict(stars=2, prompt="Find the missing number.", work=fr(f"{BOX} ÷ 10 = 52") + fr(f"{BOX} ÷ 10 = 9"), a="520 and 90"),
        dict(stars=3, multistep=True, prompt="Aisha has QR 3 and 40 dh in 10 dh coins. How many coins?", svg=coins_svg([10], grade="Grade 2"),
             work=fr(f"QR 3 and 40 dh = {BOX} dh") + fr(f"{BOX} ÷ 10 = {BOX} coins"), a="340 dh. 340 ÷ 10 = 34 coins."),
        dict(stars=3, prompt="Divide by 10. Then divide by 3.", work=fr(f"360 ÷ 10 = {BOX}") + fr(f"{BOX} ÷ 3 = {BOX}"), a="36. 36 ÷ 3 = 12."),
    ],
    exit=[
        dict(prompt="Divide by 10.", work=fr(f"480 ÷ 10 = {BOX}") + fr(f"840 ÷ 10 = {BOX}"), a="48 and 84", calc=False),
        dict(prompt="Find the missing number.", work=fr(f"{BOX} ÷ 10 = 36"), a="360"),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 1 · Step 5 · Divide by 10"
L["guide_url"] = "https://drive.google.com/file/d/1lmvJptI_LJasALb7a_B6b3KywS0jVaz0/view"
L["student_intro"] = "In this lesson we will divide by 10. We count the tens, and every digit moves one place to the right."
L["guide"] = guide(
    one="Dividing by 10 makes a number 10 times smaller, so every digit moves one place to the right: “There are ___ tens in ___. ___ ÷ 10 = ___.”",
    dnm="move EVERY digit, not only the tens (Lulwa: 250 ÷ 10 = 205). Never teach “take off a zero”: it breaks with decimals later.",
    model="Rows of 10 (an array), then base 10 with hundreds exchanged for tens, then the H | T | O chart with arrows one place right.",
    avoid="“Take off the zero”, “move the decimal point”. Tenths and decimals (later steps).",
    strands=["add and subtract", "fractions", "shapes", "measurement"],
    checks=["100 = 10 tens.", "4 × 10 = 40 (÷ 10 is the inverse).", "40 = 4 tens."],
    gate="if “100 = 10 tens” and grouping are not secure, ÷ 10 becomes a trick. Run the instructional assistant pre-teach: group 20 counters into 10s, then share.",
    vocab=[("divide", "split into equal groups"), ("tens", "groups of 10"), ("place", "where a digit is: H, T, O")],
    words=["“How many groups of 10 are in this number?”", "“Exchange 1 hundred for 10 tens. How many tens now?”",
           "“Divide by 10: which way do the digits move?”", "“Move every digit one place to the right.”"],
    routine="Read it, show it (array, base 10 or chart), count the tens, say the stem, write it.",
    route=["Check: 40 is 4 rows of 10, so 40 = 4 tens.", "Base 10: exchange each hundred for 10 tens: 220 = 22 tens.",
           "Place value chart: 350 ÷ 10, every digit moves one place right: 35."],
    ido_watch=["<b>“Take off the zero”:</b> “Show it on the chart. Which way do the digits move?”",
               "<b>Moves digits left:</b> “Dividing makes it smaller. Smaller: move right.”"],
    talk="Partner A points to each digit and says its place; partner B moves it one place right; both say the stem.",
    wedo_watch=["<b>Moves only the tens (Lulwa):</b> “Move the hundreds too. Every digit moves.”",
                "<b>Cannot exchange:</b> swap a real hundred flat for 10 rods."],
    stuck="Go back to a 2-digit number: 60 ÷ 10 with rows of 10. Then 310 ÷ 10 on the chart.",
    indep="Check every student's first ★ problem within 2 minutes. Keep the place value chart and base 10 on the tables.",
    skip="Protect: count the tens and move every digit one place right. Leave the ★★★ money and two-step problems until the chart move is secure.",
    exits=["480 ÷ 10 = 48 and 840 ÷ 10 = 84. Shows: divides multiples of 10 by 10.", "___ ÷ 10 = 36: 360. Shows: uses the inverse (× 10)."],
    show="Show Lulwa's chart for 370 ÷ 10 = 307. “What mistake did Lulwa make? Fix it.” (Only the tens moved: 37.)",
    stems="“There are ___ tens in ___.” “___ ÷ 10 = ___.” “Every digit moves one place to the right.”",
    support="Base 10 (flats and rods), place value counters and an H | T | O chart.")
L["warm_guide"] = warm_guide(["add and subtract", "fractions", "shapes", "measurement"],
                             "Read the boxes aloud. Have a 100 square, 18 counters to share, shape cards and a meter stick.")
L["learn_guide"] = gd(intro="In this lesson we will divide by 10.",
                      point="Dividing by 10 asks: how many tens? Each hundred is 10 tens, so every digit moves one place to the right.",
                      ell="Pre-teach 3 words: divide, tens, place. Gesture: sweep a hand to the right for ÷ 10.",
                      student="“There are ___ tens in ___. ___ ÷ 10 = ___.” Rehearse: choral, partner, alone.",
                      tier2="Build the number in base 10. Exchange each flat for 10 rods. Count the rods.")

PV = lambda n: {"k": "pvchart", "digits": n}
AR = lambda r: {"k": "array", "rows": r, "cols": 10, "showTotal": True}
BU = lambda t: {"k": "bundles", "tens": t, "ones": 0}
EG = lambda g: {"k": "equalgroups", "groups": g, "each": 10}

_NOTES = {
    "prereq": [
        N("In this problem we find the tens in 100.", "1 hundred is 10 tens. We will use this to exchange.",
          ["Show 1 hundred flat.", "Lay 10 rods on it.", "Write 10."], "Frame: “100 = ___ tens.”", "Count 10 rods onto a flat.",
          "Writing 100 or 1. Response: “Count the rods that make the flat.”", tools=[BU(10), PV(100)]),
        N("In this problem we work out 4 × 10.", "4 groups of 10 is 40. Dividing by 10 undoes multiplying by 10.",
          ["Count in 10s four times.", "Write 40."], "Choral count in 10s.", "Use 4 rods.",
          "Writing 14. Response: “4 groups of 10. Count in 10s.”", tools=[EG(4), BU(4)]),
        N("In this problem we find the tens in 40.", "40 is 4 groups of 10, so 40 = 4 tens.",
          ["Count in 10s to 40: 10, 20, 30, 40.", "Count the 10s: 4.", "Write 4."], "Frame: “40 = ___ tens.”", "Lay out rods: 10, 20, 30, 40.",
          "Writing 40. Response: “How many rods? Count the tens.”", tools=[BU(4), AR(4)],
          stuck="Gate: if this is not secure, run the instructional assistant pre-teach first."),
    ],
    "ido": [
        N("In this problem we divide 220 by 10 with base 10.", "We need tens. Each hundred is 10 tens, so 2 hundreds = 20 tens. 20 + 2 = 22 tens.",
          ["Exchange each hundred for 10 tens.", "2 hundreds = 20 tens.", "Add the 2 tens: 22 tens.", "Write 220 ÷ 10 = 22."],
          "Say and swap: “1 hundred = 10 tens.” Frame: “There are ___ tens in 220.”", "Swap real flats for rods. Count all the rods.",
          "Writing 2 (only the hundreds) or 202. Response: “Count all the tens after the exchange.”", tools=[BU(22), PV(220)],
          student="“There are 22 tens in 220.”"),
        N("In this problem we divide 350 by 10 on the place value chart.", "÷ 10 makes the number 10 times smaller: every digit moves one place to the right.",
          ["Point to each digit and its place.", "Move 3 hundreds to the tens.", "Move 5 tens to the ones.", "Read 35."],
          "Gesture: sweep right. Frame: “The ___ moves to the ___.”", "Use counters on a real chart and slide them.",
          "Writing 305 (moving one digit). Response: “Did every digit move?”", tools=[PV(350), BU(35)],
          say="“Every digit moves one place to the right.”", student="“350 ÷ 10 = 35.”"),
    ],
    "wedo": [
        N("In this problem we divide 70 by 10 with an array.", "7 rows of 10 make 70, so 70 ÷ 10 = 7.",
          ["Count the rows of 10: 7.", "Write 70 ÷ 10 = 7."], "Partners say the stem together.", "Touch each row.",
          "Writing 70. Response: “How many groups?”", tools=[AR(7)]),
        N("In this problem we help Wafa divide 150 by 10.", "Wafa exchanges the hundred so there are only tens: 10 tens + 5 tens = 15 tens.",
          ["Exchange 1 hundred for 10 tens.", "Add the 5 tens: 15 tens.", "Write 150 ÷ 10 = 15."],
          "Frame: “1 hundred = ___ tens.”", "Swap a flat for 10 rods.",
          "Writing 5 (ignoring the hundred). Response: “The hundred is 10 tens too.”", tools=[BU(15), PV(150)]),
        N("In this problem we check Lulwa: 250 ÷ 10 = 205.", "Lulwa moved only the tens. Every digit moves one place to the right: 25.",
          ["Look at Lulwa's chart.", "Which digit moved? Only the 5.", "Move the 2 hundreds too.", "Write 25."],
          "Frame: “Lulwa is not correct because ___.”", "Slide counters on a real chart.",
          "Agreeing with Lulwa. Response: “Where did the 2 hundreds go?”", tools=[PV(250)]),
        N("In this problem we find the bags of 10 balloons in 130.", "Bags of 10: count the tens in 130. 13 tens, so 13 bags.",
          ["Exchange 1 hundred for 10 tens.", "Add 3 tens: 13 tens.", "Write 13 bags."],
          "Pre-teach “bag of 10” with a drawing. Frame: “130 ÷ 10 = ___ bags.”", "Draw bags of 10.",
          "Answering 3 bags. Response: “The hundred makes 10 more bags.”", tools=[BU(13), EG(13)]),
    ],
    "youdo": [
        N("In this problem we divide 30 by 10.", "30 is 3 tens, so 30 ÷ 10 = 3.", ["Count the tens in 30: 3.", "Write 3."],
          "Frame: “There are ___ tens in 30.”", "Use 3 rods.", "Writing 30 or 300. Response: “Divide makes it smaller.”",
          tell="“How many tens in 30?”", tools=[BU(3)]),
        N("In this problem we divide 50 by 10 with an array.", "5 rows of 10 make 50.",
          ["Count the rows of 10: 5.", "Write 50 ÷ 10 = 5."], "Frame: “There are ___ groups of 10.”", "Touch each row.",
          "Counting dots. Response: “Count the rows.”", tell="“Each row is 10.”", tools=[AR(5)]),
        N("In this problem we divide 230 by 10 with base 10.", "2 hundreds = 20 tens. 20 + 3 = 23 tens.",
          ["Write the hundreds and tens: 2 and 3.", "Exchange: 2 hundreds = 20 tens.", "Add: 23 tens.", "Write 23."],
          "Frame: “There are ___ tens in 230.”", "Swap flats for rods.",
          "Writing 3. Response: “The hundreds are tens too.”", tell="“Exchange the hundreds first.”", tools=[BU(23), PV(230)]),
        N("In this problem we divide 410 by 10 on the chart.", "Every digit moves one place right: 4 hundreds become 4 tens, 1 ten becomes 1 one.",
          ["Move the 4 to the tens.", "Move the 1 to the ones.", "Read 41."],
          "Frame: “The 4 moves to the ___.”", "Use counters on a chart.",
          "Writing 401. Response: “Did the 1 move?”", tell="“Move every digit. Look at the arrows.”", tools=[PV(410)]),
        N("In this problem we divide 270 and 720 by 10.", "Same digits, different places: 27 tens and 72 tens.",
          ["Count the tens in 270: 27.", "Count the tens in 720: 72."],
          "Frame: “There are ___ tens in ___.”", "Use the chart for each.",
          "Writing 72 for both. Response: “Read the digits in order.”", tell="“Check the order of the digits.”", tools=[PV(270), PV(720)]),
        N("In this problem we find the number before ÷ 10.", "× 10 undoes ÷ 10: 52 × 10 = 520, 9 × 10 = 90.",
          ["Use the inverse: × 10.", "52 × 10 = 520.", "9 × 10 = 90."],
          "Frame: “___ ÷ 10 = 52.”", "Put 52 on the chart. Move each digit one place left.",
          "Writing 52 or 5,200. Response: “Which number has 52 tens?”", tell="“Multiply by 10 to go back.”", tools=[PV(520), PV(90)]),
        N("In this problem we find the 10 dh coins in QR 3 and 40 dh.", "QR 3 and 40 dh is 340 dh. Each coin is 10 dh, so we count the tens in 340: 340 ÷ 10 = 34 coins.",
          ["Write QR 3 and 40 dh as 340 dh.", "Each coin is 10 dh.", "340 ÷ 10 = 34.", "Write 34 coins."],
          "Pre-teach: “QR 1 = 100 dh.” Frame: “QR 3 and 40 dh = ___ dh.”", "Use play 10 dh coins: 10 coins make QR 1.",
          "Writing 3 or 340. Response: “How many groups of 10 dh?”", tell="“QR 1 = 100 dh.”",
          tools=[{"k": "coins", "coins": [10, 10, 10], "bills": [1, 1, 1], "price": "340 dh", "grade": "Grade 2"}, PV(340)], reveals="Uses ÷ 10 with money."),
        N("In this problem we divide by 10, then by 3.", "Two steps: 360 ÷ 10 = 36. Then 36 ÷ 3 = 12.",
          ["Divide 360 by 10: 36.", "Write 36 in the box.", "Divide 36 by 3: 12."],
          "Frame: “First ___. Then ___.”", "Use 36 counters in 3 equal groups.",
          "Stopping at 36. Response: “There is a second step.”", tell="“Do the first line first.”",
          tools=[PV(360), {"k": "equalgroups", "groups": 3, "each": 12}], reveals="Uses ÷ 10 in a two-step calculation."),
    ],
    "exit": [
        N("In this problem we divide 480 and 840 by 10.", "Count the tens: 48 tens and 84 tens.",
          ["Move every digit one place right.", "Write 48 and 84."], "Read it aloud once.", "Allow the chart.",
          "Writing 408 or 804. Response: note who moves one digit only.", tools=[PV(480), PV(840)], reveals="Divides by 10."),
        N("In this problem we find the number before ÷ 10.", "× 10 undoes ÷ 10: 36 tens is 360, so 360 ÷ 10 = 36.",
          ["Use the inverse: 36 × 10.", "Every digit moves one place to the left: 360.", "Write 360."], "Read it aloud once.", "No adult prompting.",
          "Writing 36 or 3.6. Note it; reteach with the chart tomorrow.", tools=[PV(360)], reveals="Knows ÷ 10 and × 10 are inverses."),
    ],
}

# Visual / concrete support card for every problem (27 Nov), in the order of the lists above.
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)


def _HT(n, ideas):
    """support for n ÷ 10 (n a multiple of 10 up to 990): base 10, exchange the hundreds, count the tens."""
    h, t = divmod(n // 10, 10)
    con = ([f"Make {n} with {h} hundred flats and {t} ten rods." if h else f"Make {n} with {t} ten rods.",
            f"Exchange each flat for 10 rods: {h * 10} + {t} = {n // 10} rods." if h else f"Count the rods: {t}.",
            f"{n} ÷ 10 = {n // 10}."])
    vis_ = ["Draw a place value chart: H, T, O.", f"Write {n}.", "Draw an arrow from each digit one place to the right.", f"Read {n // 10}."]
    return S(con, vis_, f"“How many tens in {n}? Every digit moves one place to the right.”", ideas, [BU(n // 10), PV(n)])


_SUP = {
    "prereq": [
        S(["Lay 10 ten rods on a hundred flat.", "Count the rods: 10."], ["Draw a hundred square.", "Ring each row of 10.", "Count the rows: 10."],
          "“1 hundred is 10 tens.”", "Count in 10s to 100 on fingers.", [BU(10)]),
        S(["Make 4 groups of 10 counters.", "Count in 10s: 10, 20, 30, 40."], ["Draw 4 ten rods.", "Count in 10s."],
          "“4 × 10 is 4 groups of 10.”", "Say “4 tens is 40.”", [EG(4)]),
        S(["Take 40 straws in bundles of 10.", "Count the bundles: 4."], ["Draw 4 rows of 10 dots.", "Count the rows."],
          "“40 is 4 tens.”", "Count in 10s to 40 with a finger for each ten.", [BU(4), AR(4)]),
    ],
    "ido": [_HT(220, "Do 20 ÷ 10 first: 2 tens."), _HT(350, "Slide real counters on a chart, one column to the right.")],
    "wedo": [
        S(["Make 7 rows of 10 counters.", "Count the rows: 7."], ["Draw 7 ten rods.", "Count the rods."], "“70 is 7 groups of 10.”", "Count in 10s to 70.", [AR(7)]),
        _HT(150, "Swap 1 real flat for 10 rods, then count 15 rods."),
        _HT(250, "Put Lulwa's 205 next to 25: which shows 25 tens?"),
        S(["Make 130 with 1 flat and 3 rods.", "Exchange the flat for 10 rods.", "Each rod is 1 bag of 10: 13 bags."],
          ["Draw 13 bags.", "Write 10 in each bag.", "Count in 10s to 130."], "“Bags of 10: count the tens in 130.”", "Start with 30 balloons: 3 bags.", [BU(13), EG(13)]),
    ],
    "youdo": [
        S(["Make 30 with 3 rods.", "Count the rods: 3."], ["Draw 3 ten rods."], "“How many tens in 30?”", "Count in 10s on fingers.", [BU(3)]),
        S(["Make 5 rows of 10 counters.", "Count the rows: 5."], ["Draw 5 ten rods."], "“Each row is 10. Count the rows.”", "Touch each row and say “10”.", [AR(5)]),
        _HT(230, "Write the hundreds and tens first, then exchange."),
        _HT(410, "Cover the 0 in the ones: it moves off the chart."),
        S(["Make 270 and 720 with flats and rods.", "Exchange the flats for rods.", "Count: 27 rods, 72 rods."], ["Put each number on a chart.", "Move every digit one place right."],
          "“Same digits, different places. Read the digits in order.”", "Do 270 first, then 720.", [PV(270), PV(720)]),
        S(["Put 52 rods out: that is 520.", "Put 9 rods out: that is 90."], ["Put 52 on a chart.", "Move each digit one place left: 520."],
          "“× 10 undoes ÷ 10.”", "Ask: “What has 52 tens?”", [PV(520), PV(90)]),
        S(["Use play money: QR 3 (3 groups of 100 dh) and 4 coins of 10 dh.", "Change each QR 1 for 10 coins of 10 dh.", "Count all the 10 dh coins: 34."],
          ["Draw 3 squares of 100 dh and 4 circles of 10 dh.", "Each 100 is 10 tens.", "30 + 4 = 34 coins."],
          "“QR 1 is 100 dh: that is 10 coins of 10 dh.”", "Start with QR 1: 10 coins.", [{"k": "coins", "coins": [10, 10, 10, 10], "bills": [1, 1, 1], "grade": "Grade 2"}, BU(34)]),
        S(["Make 360 with flats and rods. Exchange: 36 rods.", "Share 36 counters into 3 groups: 12 in each."], ["Put 360 on a chart and move the digits: 36.", "Draw 3 circles. Share 36 dots."],
          "“2 steps: ÷ 10, then ÷ 3.”", "Do step 1 and check it before step 2.", [PV(360), {"k": "equalgroups", "groups": 3, "each": 12}]),
    ],
    "exit": [_HT(480, "Exit ticket: support only after the student tries alone."), S(["Put 36 rods out: 36 tens.", "Exchange 30 rods for 3 flats: 3 hundreds and 6 tens = 360."], ["Put 36 on a chart.", "Move each digit one place left: 360."], "“What number has 36 tens?”", "Exit ticket: support only after the student tries alone.", [BU(36), PV(360)])],
}
_SUP["exit"][0]["say"] = "“How many tens in 480? In 840?”"
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
finish(L, _NOTES)

# Warm-up teacher wording, tools and support for each of the 4 boxes (27 Nov).
L["warm4_guides"] = [
    gd(intro="In this box we subtract.", steps=["Write 83 − 47 in columns.", "Ones: 3 − 7? Exchange 1 ten for 10 ones.", "13 − 7 = 6.", "7 tens − 4 tens = 3 tens: 36."],
       point="We exchange 1 ten for 10 ones when there are not enough ones.", ell="Frame: “83 − 47 = ___.”", tier2="Give base 10 blocks to make 83.",
       watch="Writing 44 (7 − 3 in the ones). Response: “Top number first: 3 − 7. Exchange a ten.”", tools=[{"k": "column", "op": "-", "a": 83, "b": 47}],
       support=S(["Make 83 with 8 tens and 3 ones.", "Exchange 1 ten for 10 ones.", "Take away 4 tens and 7 ones.", "Count: 36."],
                 ["Draw a number line.", "Jump back 40 from 83 to 43.", "Jump back 7 to 36."], "“Not enough ones: exchange a ten.”", "Try 83 − 40 first.",
                 [{"k": "numberline", "from": 30, "to": 90, "step": 5, "marks": [83], "jumps": [[83, 43, "−40"], [43, 36, "−7"]]}])),
    gd(intro="In this box we find half.", steps=["Half means 2 equal parts.", "Share 18 into 2 equal groups.", "Write 9."],
       point="Half of 18 is one of 2 equal parts: 9 + 9 = 18.", ell="Frame: “Half of 18 is ___.”", tier2="Give 18 counters to share.",
       watch="Writing 36 (double). Response: “Half is smaller. Share into 2 equal parts.”", tools=[{"k": "barmodel", "mode": "share", "total": 18, "groups": 2, "each": "?", "answer": 9}],
       support=S(["Take 18 counters.", "Share them into 2 groups, 1 at a time.", "Count 1 group: 9."], ["Draw a bar for 18.", "Split it into 2 equal parts."],
                 "“Half means 2 equal parts.”", "Halve 10 and halve 8: 5 + 4.", [{"k": "counters", "n": 18}])),
    gd(intro="In this box we count the sides of a shape.", steps=["Put a finger on 1 side.", "Count each side once, going around.", "Write 6 sides."],
       point="A hexagon has 6 straight sides.", ell="Frame: “A hexagon has ___ sides.”", tier2="Give a hexagon pattern block to trace.",
       watch="Counting a side twice (7). Response: “Mark the side you start on.”", tools=[{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}],
       support=S(["Hold a hexagon pattern block.", "Run a finger along each side and count."], ["Draw the hexagon.", "Number each side 1 to 6."],
                 "“Count each side once. Start at a mark.”", "Compare with a square: 4 sides.", [{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}])),
    gd(intro="In this box we change meters to centimeters.", steps=["Read 1 m = ___ cm.", "A meter stick has 100 cm.", "Write 100."],
       point="1 meter is 100 centimeters.", ell="Frame: “1 m = ___ cm.”", tier2="Show a meter stick.",
       watch="Writing 10. Response: “Count the 10s on the meter stick: 10 groups of 10 cm.”", tools=[{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}],
       support=S(["Lay a meter stick on the floor.", "Count in 10s along it: 10, 20 ... 100 cm."], ["Draw a long bar.", "Mark 10 cm parts: 10 parts."],
                 "“1 m is 100 cm.”", "Line up 10 rulers of 10 cm.", [{"k": "ruler", "unit": "cm", "length": 30}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Dividing 3-digit numbers by 10 with place value (350 ÷ 10) is Grade 4-5 (4.NBT.A.1, 5.NBT.A.2); Grade 3 divides within 100 (3.OA.C.7)."
