"""G3 · Divide by 10.
Sources: WRM Y4 Spring Block 1 Step 5 (teaching slides, worksheet Q1 to Q10, answers) and its Guide D teaching guide
(Curriculum Hub). Whole-number answers only (no tenths yet). Pictures are our own: arrays of rows of 10, base 10
(hundreds exchanged for tens), and an H | T | O chart with arrows that move every digit one place to the right
(defs/_yb04.py). Money: QR and 0.10 coins (10 dirhams), Tim 24 Nov."""
import math
import svg
from lessons import BOX, choices, coins_svg
from defs._yb04 import finish, N, guide, warm_guide, gd, W, vis, fr, big, pv_digits, F, INK


def hexagon(r=62):
    pts = " ".join(f"{70 + r * math.cos(math.pi / 3 * i):.1f},{68 + r * math.sin(math.pi / 3 * i):.1f}" for i in range(6))
    return svg._svg(140, 136, f'<polygon points="{pts}" fill="#d9ecf9" stroke="{INK}" stroke-width="3"/>')


def rows10(n, r=7, gap=19):
    """n rows of 10 dots: n groups of 10."""
    return svg.dot_array(n, 10, r=r, gap=gap)


def chart(num, write=True, label=None):
    """the number on an H | T | O chart, an empty row under it, and arrows one place right (÷ 10)."""
    s = f"{num:03d}"
    top = {"H": s[0], "T": s[1], "O": s[2]}
    bot = {"H": "", "T": None, "O": None} if write else {"H": "", "T": s[0], "O": s[1]}
    return pv_digits([top, bot], arrows=True, labels=label, cw=96, rh=64, fs=40)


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
        W(f'Subtract the fractions.{big(f"5/6 − 2/6 = {BOX}")}', "3/6", "5/6 − 2/6 = ___", "Fractions", "last week"),
        W(f'Count the sides.{vis(hexagon())}{fr(f"{BOX} sides")}', "6 sides", "How many sides does a hexagon have?", "Shapes", "last month"),
        W(f'Complete.{big(f"1 m = {BOX} cm")}', "100 cm", "1 m = ___ cm", "Measurement", "last term"),
    ],
    prereq=[
        dict(q=f'Complete.{big(f"100 = {BOX} tens")}', a="10", slide="100 = ___ tens"),
        dict(q=big(f"4 × 10 = {BOX}"), a="40", slide="4 × 10 = ___"),
        dict(q=f'Complete.{big(f"40 = {BOX} tens")}', a="4", slide="40 = ___ tens"),
    ],
    intro=dict(
        vocab=[("divide", "split into equal groups"), ("tens", "groups of 10"), ("place", "where a digit is: H, T, O")],
        svg=chart(350, write=False),
        rule="To divide by 10, count the tens. Every digit moves one place to the right.",
        stem="There are ___ tens in ___. ___ ÷ 10 = ___.",
    ),
    ido=[
        dict(prompt="Divide 60 by 10. Use the array.", svg=rows10(6, r=9, gap=24),
             work=fr(f"There are {BOX} groups of 10 in 60.") + fr(f"60 ÷ 10 = {BOX}"), a="6 groups of 10. 60 ÷ 10 = 6.",
             notes="SAY: 'Each row is a group of 10.' Count the rows with the class: 1, 2 … 6. 'There are 6 groups of 10 in 60. So 60 ÷ 10 = 6.'"),
        dict(prompt="Divide 220 by 10. Exchange the hundreds for tens.", svg=svg.base10_hto(2, 2, 0, s=9),
             work=fr(f"There are {BOX} tens in 220.") + fr(f"220 ÷ 10 = {BOX}"), a="22 tens. 220 ÷ 10 = 22.",
             notes="SAY: 'We need groups of 10. The hundreds are too big.' 'Exchange 1 hundred for 10 tens.' 2 hundreds = 20 tens. "
                   "'20 tens and 2 more tens: 22 tens.' Write 220 ÷ 10 = 22."),
        dict(prompt="Divide 350 by 10 on the place value chart.", svg=chart(350),
             work=fr(f"350 ÷ 10 = {BOX}"), a="35",
             notes="SAY: 'Dividing by 10 makes the number 10 times smaller.' Move each digit one place to the right: 3 hundreds become 3 tens, "
                   "5 tens become 5 ones. Write 35. ASK: 'Did every digit move?'"),
    ],
    wedo=[
        dict(prompt="Divide 70 by 10. Use the array.", svg=rows10(7, r=9, gap=24),
             work=fr(f"There are {BOX} groups of 10 in 70.") + fr(f"70 ÷ 10 = {BOX}"), a="7 groups of 10. 70 ÷ 10 = 7.",
             notes="Partners count the rows of 10 together. Both say: 'There are 7 groups of 10 in 70.'"),
        dict(prompt="Whitney divides 150 by 10. Complete.", svg=svg.base10_hto(1, 5, 0, s=9),
             work=fr(f"1 hundred = {BOX} tens") + fr(f"There are {BOX} tens in 150.") + fr(f"150 ÷ 10 = {BOX}"),
             a="1 hundred = 10 tens. 15 tens. 150 ÷ 10 = 15.",
             notes="ASK: 'Why does Whitney exchange the hundred?' (To have only tens.) '10 tens and 5 tens: 15 tens.' Write 15."),
        dict(prompt="Tiny says 250 ÷ 10 = 205. Is Tiny correct?", svg=pv_digits([{"H": "2", "T": "5", "O": "0"}, {"H": "2", "T": "0", "O": "5"}],
                                                                                 labels=["250", "Tiny"]),
             work=choices(["Yes", "No"]) + fr(f"250 ÷ 10 = {BOX}"), a="No. Tiny only moved the tens. Every digit moves: 25.",
             notes="ASK: 'Which digit did Tiny move?' (Only the 5.) 'The 2 hundreds must move too.' Move both: 2 tens, 5 ones = 25."),
        dict(prompt="Balloons come in bags of 10. Sara has 130 balloons. Find the bags.", svg=svg.base10_hto(1, 3, 0, s=9),
             work=fr(f"130 ÷ 10 = {BOX} bags"), a="13 bags",
             notes="ASK: 'How many balloons in 1 bag?' (10.) 'So we find the tens in 130.' 1 hundred = 10 tens, and 3 tens: 13 tens. 13 bags."),
    ],
    youdo=[
        dict(stars=1, prompt="", work=big("30 ÷ 10 ="), calc=True, a="3"),
        dict(stars=1, prompt="Divide 50 by 10. Use the array.", svg=rows10(5, r=9, gap=24),
             work=fr(f"There are {BOX} groups of 10 in 50.") + fr(f"50 ÷ 10 = {BOX}"), a="5 groups of 10. 50 ÷ 10 = 5."),
        dict(stars=1, prompt="Divide 230 by 10.", svg=svg.base10_hto(2, 3, 0, s=9),
             work=fr(f"230 = {BOX} hundreds + {BOX} tens") + fr(f"230 ÷ 10 = {BOX}"), a="2 hundreds + 3 tens. 230 ÷ 10 = 23."),
        dict(stars=2, prompt="Divide 410 by 10 on the place value chart.", svg=chart(410), work=fr(f"410 ÷ 10 = {BOX}"), a="41"),
        dict(stars=2, prompt="Complete.", work=fr(f"270 ÷ 10 = {BOX}") + fr(f"720 ÷ 10 = {BOX}"), a="27 and 72"),
        dict(stars=2, prompt="Find the missing number.", work=fr(f"{BOX} ÷ 10 = 52") + fr(f"{BOX} ÷ 10 = 9"), a="520 and 90"),
        dict(stars=3, prompt="Aisha has QR 3.40 in 0.10 coins. Find the coins.", svg=coins_svg([10], grade="Grade 3"),
             work=fr(f"QR 3.40 = {BOX} dirhams") + fr(f"{BOX} ÷ 10 = {BOX} coins"), a="340 dirhams. 340 ÷ 10 = 34 coins."),
        dict(stars=3, prompt="Divide by 10. Then divide by 3.", work=fr(f"360 ÷ 10 = {BOX}") + fr(f"{BOX} ÷ 3 = {BOX}"), a="36. 36 ÷ 3 = 12."),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=fr(f"480 ÷ 10 = {BOX}") + fr(f"840 ÷ 10 = {BOX}"), a="48 and 84"),
        dict(wide=True, prompt="Show 520 ÷ 10 on the chart. Write the digits.", svg=chart(520), work=fr(f"520 ÷ 10 = {BOX}"), a="52"),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 1 · Step 5 · Divide by 10"
L["guide_url"] = "https://drive.google.com/file/d/1lmvJptI_LJasALb7a_B6b3KywS0jVaz0/view"
L["student_intro"] = "In this lesson we will divide by 10. We count the tens, and every digit moves one place to the right."
L["guide"] = guide(
    one="Dividing by 10 makes a number 10 times smaller, so every digit moves one place to the right: “There are ___ tens in ___. ___ ÷ 10 = ___.”",
    dnm="move EVERY digit, not only the tens (Tiny: 250 ÷ 10 = 205). Never teach “take off a zero”: it breaks with decimals later.",
    model="Rows of 10 (an array), then base 10 with hundreds exchanged for tens, then the H | T | O chart with arrows one place right.",
    avoid="“Take off the zero”, “move the decimal point”. Tenths and decimals (later steps).",
    strands=["add and subtract", "fractions", "shapes", "measurement"],
    checks=["100 = 10 tens.", "4 × 10 = 40 (÷ 10 is the inverse).", "40 = 4 tens."],
    gate="if “100 = 10 tens” and grouping are not secure, ÷ 10 becomes a trick. Run the TA pre-teach: group 20 counters into 10s, then share.",
    vocab=[("divide", "split into equal groups"), ("tens", "groups of 10"), ("place", "where a digit is: H, T, O")],
    words=["“How many groups of 10 are in this number?”", "“Exchange 1 hundred for 10 tens. How many tens now?”",
           "“Divide by 10: which way do the digits move?”", "“Move every digit one place to the right.”"],
    routine="Read it, show it (array, base 10 or chart), count the tens, say the stem, write it.",
    route=["Array: 60 is 6 rows of 10, so 60 ÷ 10 = 6.", "Base 10: exchange each hundred for 10 tens: 220 = 22 tens.",
           "Place value chart: 350 ÷ 10, every digit moves one place right: 35."],
    ido_watch=["<b>“Take off the zero”:</b> “Show it on the chart. Which way do the digits move?”",
               "<b>Moves digits left:</b> “Dividing makes it smaller. Smaller: move right.”"],
    talk="Partner A points to each digit and says its place; partner B moves it one place right; both say the stem.",
    wedo_watch=["<b>Moves only the tens (Tiny):</b> “Move the hundreds too. Every digit moves.”",
                "<b>Cannot exchange:</b> swap a real hundred flat for 10 rods."],
    stuck="Go back to a 2-digit number: 60 ÷ 10 with rows of 10. Then 310 ÷ 10 on the chart.",
    indep="Check every student's first ★ problem within 2 minutes. Keep the place value chart and base 10 on the tables.",
    skip="Protect: count the tens and move every digit one place right. Leave the ★★★ money and two-step problems until the chart move is secure.",
    exits=["480 ÷ 10 = 48 and 840 ÷ 10 = 84. Shows: divides multiples of 10 by 10.", "520 ÷ 10 = 52 on the chart. Shows: every digit moves one place right."],
    show="Show Tiny's chart for 370 ÷ 10 = 307. “What mistake did Tiny make? Fix it.” (Only the tens moved: 37.)",
    stems="“There are ___ tens in ___.” “___ ÷ 10 = ___.” “Every digit moves one place to the right.”",
    support="Base 10 (flats and rods), place value counters and an H | T | O chart.")
L["warm_guide"] = warm_guide(["add and subtract", "fractions", "shapes", "measurement"],
                             "Read the boxes aloud. Have a 100 square, fraction strips, shape cards and a meter stick.")
L["learn_guide"] = gd(intro="In this lesson we will divide by 10.",
                      point="Dividing by 10 asks: how many tens? Each hundred is 10 tens, so every digit moves one place to the right.",
                      ell="Pre-teach 3 words: divide, tens, place. Gesture: sweep a hand to the right for ÷ 10.",
                      student="“There are ___ tens in ___. ___ ÷ 10 = ___.” Rehearse: choral, partner, alone.",
                      tier2="Build the number in base 10. Exchange each flat for 10 rods. Count the rods.")

PV = lambda n: {"k": "pvchart", "digits": n}
AR = lambda r: {"k": "array", "rows": r, "cols": 10, "showTotal": True}
BU = lambda t: {"k": "bundles", "tens": t, "ones": 0}
EG = lambda g: {"k": "equalgroups", "groups": g, "each": 10}

finish(L, {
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
          stuck="Gate: if this is not secure, run the TA pre-teach first."),
    ],
    "ido": [
        N("In this problem we divide 60 by 10 with an array.", "Each row is a group of 10. 6 rows, so 60 ÷ 10 = 6.",
          ["Touch each row of 10.", "Count the rows: 6.", "Write 60 ÷ 10 = 6."],
          "Point to one row and say “a group of 10”. Frame: “There are ___ groups of 10 in 60.”", "Give 6 rods to lay in rows.",
          "Counting dots. Response: “Count the groups, not the dots.”", tools=[AR(6), EG(6)],
          say="“There are 6 groups of 10 in 60. So 60 ÷ 10 = 6.”", student="“60 ÷ 10 = 6.”"),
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
        N("In this problem we help Whitney divide 150 by 10.", "Whitney exchanges the hundred so there are only tens: 10 tens + 5 tens = 15 tens.",
          ["Exchange 1 hundred for 10 tens.", "Add the 5 tens: 15 tens.", "Write 150 ÷ 10 = 15."],
          "Frame: “1 hundred = ___ tens.”", "Swap a flat for 10 rods.",
          "Writing 5 (ignoring the hundred). Response: “The hundred is 10 tens too.”", tools=[BU(15), PV(150)]),
        N("In this problem we check Tiny: 250 ÷ 10 = 205.", "Tiny moved only the tens. Every digit moves one place to the right: 25.",
          ["Look at Tiny's chart.", "Which digit moved? Only the 5.", "Move the 2 hundreds too.", "Write 25."],
          "Frame: “Tiny is not correct because ___.”", "Slide counters on a real chart.",
          "Agreeing with Tiny. Response: “Where did the 2 hundreds go?”", tools=[PV(250)]),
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
          "Writing 5.2 or 52. Response: “Which number has 52 tens?”", tell="“Multiply by 10 to go back.”", tools=[PV(520), PV(90)]),
        N("In this problem we find the 0.10 coins in QR 3.40.", "QR 3.40 is 340 dirhams. Each coin is 10 dirhams, so 340 ÷ 10 = 34 coins.",
          ["Write QR 3.40 as 340 dirhams.", "Each coin is 10 dirhams.", "340 ÷ 10 = 34.", "Write 34 coins."],
          "Pre-teach: “100 dirhams = QR 1.” Frame: “QR 3.40 = ___ dirhams.”", "Use play 0.10 coins: 10 coins make QR 1.",
          "Writing 3 or 340. Response: “How many groups of 10 dirhams?”", tell="“QR 1 = 100 dirhams.”",
          tools=[{"k": "coins", "coins": [10, 10, 10], "price": "QR 3.40"}, PV(340)], reveals="Uses ÷ 10 with money."),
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
        N("In this problem we show 520 ÷ 10 on the chart.", "Every digit moves one place to the right: 52.",
          ["Move the 5 to the tens.", "Move the 2 to the ones.", "Write 52."], "Point to the arrows.", "No adult prompting.",
          "Writing 502. Response: note it; reteach with counters tomorrow.", tools=[PV(520)], reveals="Every digit moves one place right."),
    ],
})
