"""G2 · Subtract two numbers (no exchange). WRM Y3 Autumn Block 2 Step 12.
Sources: the step's teaching slides (flashback 79 − 24, 438 − 325 with base 10, 652 − 340 with place value counters,
missing digits, inverse) and worksheet, plus its Guide D teaching guide. Pictures (defs/g2_add_two_numbers_no_exchange.py):
only the first number is made in a Hundreds / Tens / Ones chart, the pieces taken away are crossed out, beside the
written column method. CCSS test formats: column (vertical) subtraction, true or false, circle all that apply,
explain, comparison bars for "difference", a 2-step word problem with a working grid."""
from lessons import BOX, choices, coins_svg
from defs._yb04 import finish, N, guide, warm_guide, gd, W, fr, big, vis
from defs._w07_g2 import eqn, eq, pick, frame, cmp
from defs.g2_add_two_numbers_no_exchange import model, cm, cv, col_tool, GR, slide_pics
import svg

M = "−"
TF = choices(["True", "False"])
sub_tool = lambda a, b: col_tool(a, b, "-")

L = dict(
    id="G2_Subtract_two_numbers_no_exchange", warm_h=30, check_h=48,
    tools=["pvchart", "column", "pv100", "pv10", "pv1"],
    grade=GR,
    title="Subtract two numbers (no exchange)",
    ican="I can subtract two numbers in columns. I start with the ones.",
    ccss="2.NBT.B.7",
    wrm="WRM Year 3 · Autumn Block 2 · Step 12",
    student_intro="In this lesson we will subtract two numbers in columns. We start with the ones.",
    warm4=[
        W(big("9 − 4 ="), "5", "9 − 4 = ___", "Subtract facts", "fluency", calc=True),
        W(big("41 + 36 ="), "77", "41 + 36 = ___", "Add in columns", "last week", calc=True),
        W(f'Count the money.{vis(coins_svg([25, 25, 10, 1], grade=GR))}{fr(BOX + " dirhams")}', "61 dirhams",
          "Count the money: 25, 25, 10 and 1 dirham.", "Money", "last month"),
        W(f'Write the number.{vis(svg.base10_hto(3, 0, 6))}{fr(BOX)}', "306", "Write the number: 3 hundreds, 0 tens, 6 ones.",
          "Place value", "last term"),
    ],
    prereq=[
        dict(q=big(f"769 has {BOX} tens."), a="6 tens", slide="769 has ___ tens."),
        dict(q=big("8 − 4 ="), a="4", slide="8 − 4 = ___", calc=True),
        dict(q=big("79 − 24 ="), a="55", slide="79 − 24 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("column method", "line up ones under ones, tens under tens"), ("subtract", "take away: −"),
               ("difference", "how much more one number is than the other")],
        svg=model([(4, 3, 8)], "438", "325", M, kind="b", cross={0: (3, 2, 5)}, ans="113"),
        rule="Make only the first number. Take away the ones first. Then the tens. Then the hundreds.",
        stem="___ ones minus ___ ones is equal to ___ ones.",
    ),
    ido=[
        dict(prompt="Use base 10. Make only 438. Work out 438 − 325.", wide=True,
             work=vis(model([(4, 3, 8)], "438", "325", M, kind="b", cross={0: (3, 2, 5)})) + eq("438 − 325 = {B}"),
             a="Ones: 8 − 5 = 3 · Tens: 3 − 2 = 1 · Hundreds: 4 − 3 = 1 · 113",
             notes="Make only 438. Ones: cross out 5 cubes. '8 ones minus 5 ones is equal to 3 ones.' ASK: 'Enough ones? Yes. No exchange.' Tens: cross out 2. Hundreds: cross out 3. 113."),
        dict(prompt="Use place value counters. Work out 652 − 340.", wide=True,
             work=vis(model([(6, 5, 2)], "652", "340", M, cross={0: (3, 4, 0)})) + eq("652 − 340 = {B}"),
             a="Ones: 2 − 0 = 2 · Tens: 5 − 4 = 1 · Hundreds: 6 − 3 = 3 · 312",
             notes="Same steps with counters. 0 ones to take: 2 ones stay. 5 − 4 = 1 ten. 6 − 3 = 3 hundreds. 312."),
    ],
    wedo=[
        dict(prompt="Work out 586 − 243.", svg=cm("586", "243", M), work="", a="343",
             notes="Partner A says the ones stem, partner B the tens; swap for hundreds. 6 − 3 = 3, 8 − 4 = 4, 5 − 2 = 3."),
        dict(prompt="Tiny says 476 − 52 = 956. Is Tiny right?", svg=cm("476", "52 ", M, ans="956"), work=choices(["Yes", "No"]),
             a="No. 52 goes under the tens and ones. 476 − 52 = 424",
             notes="ASK: 'Where is the 2 of 52?' Line up ones under ones. 6 − 2 = 4, 7 − 5 = 2, 4 hundreds stay. 424."),
        dict(prompt="Find the missing digits.", svg=cm("7?8", "43?", M, ans="325"), work="",
             a="Ones: 8 − 3 = 5, so 3 · Tens: ? − 3 = 2, so 5 · 758 − 433 = 325",
             notes="One column at a time. ASK: '8 − what is 5?' (3). '? − 3 = 2?' (5). Check: 7 − 4 = 3."),
        dict(prompt="Find the difference between 365 and 142.", wide=True,
             work=vis(cmp("142", 142, "365", 365, diff="?", W=420, lw=70)) + eq("365 − 142 = {B}"), a="223",
             notes="Point to the bars. SAY: 'The difference is the gap.' We subtract: 5 − 2 = 3, 6 − 4 = 2, 3 − 1 = 2. 223."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the column subtraction.", svg=cm("764", "231", M), work="", a="533"),
        dict(stars=1, prompt="Work out. Ones first.", work=eqn("58 − 23 = {B}") + eqn("697 − 254 = {B}"), a="35 · 443"),
        dict(stars=1, prompt="Complete the column subtraction.", svg=cm("975", "605", M), work="", a="370"),
        dict(stars=2, prompt="True or false?", work=big("849 − 36 = 813") + TF, a="True: 9 − 6 = 3, 4 − 3 = 1, 8 hundreds stay"),
        dict(stars=2, prompt="Circle all that need no exchange.", work=choices(["685 − 432", "571 − 238", "394 − 160", "462 − 147"]),
             a="685 − 432 and 394 − 160"),
        dict(stars=2, prompt="A rope is 386 cm. Ali cuts off 154 cm. How long is the rope now?", wide=True,
             work=vis(svg.bar_model([154, (232, "?")], whole=386, unit=1.0, h=50, fs=24)) + eq("386 − 154 = {B} cm"), a="232 cm"),
        dict(stars=3, prompt="Find the missing digits. Then check with addition.", svg=cm("8?7", "32?", M, ans="543"),
             work=eqn("543 + {B} = 8{B}7"), a="Ones: 7 − 4 = 3, so 4 · Tens: ? − 2 = 4, so 6 · 867 − 324 = 543 · 543 + 324 = 867"),
        dict(stars=3, work=True, multistep=True,
             prompt="A school has 486 books. 125 books are lent on Sunday. 140 books are lent on Monday. How many books are left?",
             a="486 − 125 = 361 · 361 − 140 = 221 books"),
    ],
    exit=[
        dict(wide=True, prompt="Work out 678 − 345 in columns.", svg=cm("678", "345", M), work="", a="333"),
        dict(wide=True, prompt="Explain why 579 − 236 needs no exchange.", work=eqn("579 − 236 = {B}") + '<div class="wline"></div>',
             a="343. Each top digit is bigger than the digit under it: 9 > 6, 7 > 3, 5 > 2."),
    ],
)
slide_pics(L)

L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 2 · Step 12 · Subtract two numbers (no exchange)"
L["guide_url"] = "https://drive.google.com/file/d/1ELgNo7VCOc7WFcuR_y24177YtNwTHIMS/view"
L["guide"] = guide(
    one="We subtract in columns, one place at a time, ones first: make only the first number and take away: “___ ones minus ___ ones is equal to ___ ones.”",
    dnm="make only the first number (we take away from it; we do not build the second). Line up ones under ones. Today every top digit is big enough, so there is no exchange. Ask “Enough ones?” anyway.",
    model="Base 10 or place value counters in a Hundreds / Tens / Ones chart (pieces crossed out), beside the column method.",
    avoid="Building both numbers. Any subtraction that needs an exchange (next steps). Taking the smaller digit from the bigger when it is on top.",
    strands=["subtract facts", "add in columns", "money", "place value"],
    checks=["Make 769 in a chart.", "Subtract within 10: 8 − 4.", "2-digit, no exchange: 79 − 24."],
    gate="if a student cannot make a 3-digit number with base 10 in the chart, stop. Run the instructional assistant pre-teach: build, name each column.",
    vocab=[("column method", "line up ones under ones"), ("subtract", "take away: −"), ("difference", "how much more one number is")],
    words=["“Which column first?” (the ones)", "“Make only the first number.”", "“Enough ones to take away? Yes: no exchange.”",
           "“Point to the pieces. Cross them out. Say it.”"],
    routine="Make the first number, cross out the ones and say the stem, write the digit; then tens, then hundreds. Choral, partner, alone.",
    route=["438 − 325 with base 10: cross out 5 ones, 2 tens, 3 hundreds.", "652 − 340 with counters: 0 ones to take.", "Record beside the chart in columns."],
    ido_watch=["<b>Builds 325 too:</b> “We take away from 438. Make only 438.”", "<b>Starts with the hundreds:</b> “Ones first, every time.”"],
    talk="Partner A points to a column and crosses out; partner B says the stem and writes the digit. Swap each column.",
    wedo_watch=["<b>52 under the hundreds</b> (Tiny): “Ones under ones. Where is the 2?”", "<b>Difference read as add:</b> “The difference is the gap. Subtract.”"],
    stuck="Cover all but the ones column. Try a 2-digit pair first (58 − 23), then go back.",
    indep="Check every student's first ★ problem within 2 minutes. Counters and a place value chart on the tables. Plain subtractions are on grid paper: one digit in each square.",
    skip="Protect: line up, ones first, then tens, then hundreds. Leave the ★★★ missing digits and the books problem until the column method is secure.",
    exits=["678 − 345 = 333. Shows: lines up and subtracts ones first.", "579 − 236 = 343, no exchange: each top digit is bigger."],
    show="Show 407 − 205. “There are 0 tens on top and 0 tens under. What goes in the tens?” (0, so 202.)",
    stems="“___ ones minus ___ ones is equal to ___ ones.” · “There is no exchange because each top digit is bigger.”",
    support="Base 10, place value counters and a Hundreds / Tens / Ones chart.")
L["warm_guide"] = warm_guide(["subtract facts", "add in columns", "money", "place value"],
                             "Read the boxes aloud. Have base 10 and play dirham coins (1, 10, 25 dh) on the table.")
L["learn_guide"] = gd(intro="In this lesson we will subtract two numbers in columns.",
    point="Each place is subtracted on its own because ones are taken from ones and tens from tens. We make only the number we take away from.",
    ell="Pre-teach 3 words: column method, subtract, difference. Gesture: cross out with a finger for “subtract”.",
    student="“___ ones minus ___ ones is equal to ___ ones.” Choral, partner, alone.",
    tier2="Model before procedure: make 438 with base 10, cross out pieces, then write the digits.",
    watch="Students who build both numbers. Response: “We take away from 438. Make only 438.”")

finish(L, {
    "prereq": [
        N("In this problem we find the tens in 769.", "Each digit has a place. This lets us subtract column by column.",
          ["Point to the 7: hundreds.", "Point to the 6: tens.", "Write 6."], "Frame: “769 is ___ hundreds, ___ tens and ___ ones.”",
          "Build 769 with base 10 in a chart.", "Writing 9 hundreds (reads from the right). Response: “Hundreds are on the left.”", tools=[cv(769)],
          stuck="Gate: if this is not secure, run the instructional assistant pre-teach first."),
        N("In this problem we find 8 − 4.", "Take away 4 from 8: 4 are left. Each column today is a small subtraction like this.",
          ["Start at 8.", "Count back 4: 7, 6, 5, 4.", "Write 4."], "Frame: “8 take away 4 is ___.”", "8 cubes: take 4 away.",
          "Writing 12 (adds). Response: “Take away: fewer.”", tools=[{"k": "tenframe", "count": 8}]),
        N("In this problem we find 79 − 24 in columns.", "2-digit subtraction, no exchange: ones then tens. Today we go up to hundreds the same way.",
          ["Ones: 9 − 4 = 5.", "Tens: 7 − 2 = 5.", "Write 55."], "Frame: “9 ones minus 4 ones is equal to ___ ones.”",
          "Build 79 with base 10. Cross out 4 cubes and 2 rods.", "Writing 103 (adds). Response: “The sign is minus.”", tools=[sub_tool(79, 24), cv(79)]),
    ],
    "ido": [
        N("In this problem we subtract 325 from 438 with base 10.", "Make only 438. Take away from each place: ones from ones, tens from tens.",
          ["Make 438.", "Ones: 8 − 5 = 3.", "Tens: 3 − 2 = 1.", "Hundreds: 4 − 3 = 1."], "Point to the cubes, cross out, then say the stem.",
          "Students cross out real base 10 next to the picture.", "Building 325 too. Response: “We take away from 438 only.”",
          tools=[cv(438), sub_tool(438, 325)], say="“Enough ones to take away? Yes. No exchange.”", student="“8 ones minus 5 ones is equal to 3 ones.”"),
        N("In this problem we subtract 340 from 652 with counters.", "0 ones to take away: the 2 ones stay. 0 is still a place.",
          ["Ones: 2 − 0 = 2.", "Tens: 5 − 4 = 1.", "Hundreds: 6 − 3 = 3.", "Read 312."], "Frame: “2 ones minus 0 ones is equal to ___ ones.”",
          "Cover the tens and hundreds while you do the ones.", "Writing 0 in the ones (2 − 0 = 0). Response: “Take nothing away. How many stay?”",
          tools=[cv(652), sub_tool(652, 340)], student="“5 tens minus 4 tens is equal to 1 ten.”"),
    ],
    "wedo": [
        N("In this problem we subtract 243 from 586 in columns.", "Each column is its own subtraction.",
          ["6 − 3 = 3.", "8 − 4 = 4.", "5 − 2 = 3.", "Read 343."], "Partners say the stem for each column.", "Counters in a chart.",
          "Starting with the hundreds. Response: “Ones first.”", tools=[sub_tool(586, 243)]),
        N("In this problem we check Tiny: 476 − 52 = 956.", "Tiny did not line up the digits and added. 52 is 5 tens and 2 ones: 476 − 52 = 424.",
          ["Line up: 2 under 6, 5 under 7.", "6 − 2 = 4.", "7 − 5 = 2.", "4 hundreds stay: 424. Circle No."], "Frame: “Tiny is not right because ___.”",
          "Make 476 with counters: take 5 tens and 2 ones.", "Agreeing with Tiny. Response: “Can the answer be bigger than 476?”", tools=[sub_tool(476, 52)]),
        N("In this problem we find the missing digits.", "Work one column at a time: 8 − ? = 5 so 3; ? − 3 = 2 so 5.",
          ["Ones: 8 − 3 = 5.", "Tens: 5 − 3 = 2.", "Hundreds: 7 − 4 = 3."], "Frame: “8 − ___ = 5.”", "Part-whole card for each column.",
          "Writing 13 for a digit. Response: “A digit is 0 to 9.”", tools=[sub_tool(758, 433)]),
        N("In this problem we find the difference between 365 and 142.", "The difference is the gap between the bars, so we subtract: 223.",
          ["Look at the gap.", "365 − 142.", "5 − 2, 6 − 4, 3 − 1: 223."], "Gesture the gap with two hands. Frame: “The difference is ___.”",
          "Line up two paper strips.", "Adding (507). Response: “Difference is the gap: subtract.”", tools=[sub_tool(365, 142)]),
    ],
    "youdo": [
        N("In this problem we subtract 231 from 764 in columns.", "Ones, tens, hundreds: 3, 3, 5.",
          ["1. 4 − 1 = 3.", "2. 6 − 3 = 3.", "3. 7 − 2 = 5. Read 533."], "Say the stem before each digit.", "Counters in a chart.",
          "Writing the digits right to left in the wrong order. Response: “Ones answer goes under the ones.”", tell="“Start with the ones.”", tools=[sub_tool(764, 231)]),
        N("In this problem we subtract 58 − 23 and 697 − 254 on grid paper.", "Write the numbers in columns, ones under ones, then subtract each place.",
          ["1. Write the top number. Write the other under it, ones under ones.", "2. Subtract the ones.", "3. Subtract the tens, then the hundreds."],
          "Point to each column and name it.", "Write H T O above the grid.", "697 − 254 = 453 (6 − 5 for tens). Response: “9 tens minus 5 tens?”",
          tell="“One digit in each square.”", tools=[sub_tool(58, 23), sub_tool(697, 254)]),
        N("In this problem we subtract 605 from 975.", "0 tens to take: 7 tens stay. 5 − 5 = 0 ones.",
          ["1. 5 − 5 = 0.", "2. 7 − 0 = 7.", "3. 9 − 6 = 3. Read 370."], "Frame: “5 ones minus 5 ones is equal to ___ ones.”", "Counters in a chart.",
          "Leaving the ones blank. Response: “0 ones. Write 0.”", tell="“0 is a digit. Write it.”", tools=[sub_tool(975, 605)]),
        N("In this problem we decide true or false: 849 − 36 = 813.", "36 has no hundreds. 9 − 6 = 3, 4 − 3 = 1, 8 hundreds stay: 813. True.",
          ["1. Line up 36 under 49.", "2. Subtract: 813.", "3. Circle True."], "Frame: “It is true because ___.”", "Work it out in columns first.",
          "Circling False (36 under 84). Response: “Ones under ones.”", tell="“Work it out first. Then decide.”", tools=[sub_tool(849, 36)]),
        N("In this problem we circle all the subtractions that need no exchange.", "No exchange when every top digit is the same or bigger than the digit under it.",
          ["1. Check the ones.", "2. Check the tens.", "3. Circle when both are big enough."], "Frame: “The top digit is bigger, so ___.”",
          "Cover all but one column at a time.", "Circling 571 − 238 (1 − 8). Response: “Can we take 8 from 1?”",
          tell="“More than one is right.”", tools=[sub_tool(685, 432)], reveals="Decides when an exchange is needed."),
        N("In this problem we find how long the rope is now.", "Cuts off means take away: 386 − 154 = 232 cm.",
          ["1. Cuts off: subtract.", "2. 386 − 154.", "3. Write 232 cm."], "Act out cutting a paper strip. Frame: “The rope is now ___ cm.”",
          "Bar model: whole 386, part 154.", "Adding (540). Response: “Is the rope longer or shorter now?”", tell="“Write cm.”", tools=[sub_tool(386, 154)]),
        N("In this problem we find the missing digits and check with addition.", "7 − 4 = 3 and 6 − 2 = 4. Add back: 543 + 324 = 867.",
          ["1. Ones: 7 − ? = 3, so 4.", "2. Tens: ? − 2 = 4, so 6.", "3. Check: 543 + 324 = 867."], "Frame: “7 − ___ = 3.”",
          "Part-whole cards.", "Writing 10 (7 + 3). Response: “7 take away what is 3?”", tell="“Addition checks subtraction.”",
          tools=[sub_tool(867, 324)], reveals="Uses the inverse to check."),
        N("In this problem we solve a 2-step word problem about books.", "Two subtractions: 486 − 125 = 361, then 361 − 140 = 221.",
          ["1. 486 − 125 = 361.", "2. 361 − 140 = 221.", "3. Write 221 books."], "Pre-teach “lent” and “left”. Frame: “After Sunday there are ___.”",
          "Bar model on the grid.", "Doing one step. Response: “What happens on Monday?”", tell="“2 steps. Use the grid.”",
          tools=[sub_tool(486, 125), sub_tool(361, 140)], reveals="Solves a 2-step problem."),
    ],
    "exit": [
        N("In this problem we subtract 345 from 678.", "Ones, tens, hundreds: 3, 3, 3.", ["8 − 5 = 3.", "7 − 4 = 3.", "6 − 3 = 3."],
          "Read the prompt aloud once.", "Counters allowed. This is the check.", "Starting with the hundreds. Note it.", tools=[sub_tool(678, 345)],
          reveals="Column subtraction, no exchange."),
        N("In this problem we explain why 579 − 236 needs no exchange.", "Each top digit is bigger than the digit under it, so we can take away in every column.",
          ["579 − 236 = 343.", "9 > 6, 7 > 3, 5 > 2."], "Frame: “No exchange because ___.”", "Accept one short reason.",
          "Writing only the answer. Note it: ask for the reason.", tools=[sub_tool(579, 236)], reveals="Explains no exchange."),
    ],
})


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W as Wn, warm, NL, BUN, PV, COL, CMP, TF, MONEY


def _cs(a, b, first=None):
    r = a - b
    ds = [(a // 100, b // 100, "hundreds"), (a // 10 % 10, b // 10 % 10, "tens"), (a % 10, b % 10, "ones")]
    cols = ", ".join(f"{n} {x} − {y} = {x - y}" for x, y, n in reversed(ds) if x or y)
    return S([first or f"Build {a} with base 10 on a place value chart.", f"Take away {b}, one column at a time: {cols}.", f"Count what is left: {r}."],
             [f"Draw {a} as squares, sticks and dots.", f"Cross out {b}. Count the rest: {r}."], "“Ones first, then tens, then hundreds. Each top digit is big enough.”",
             [PV(a), COL("-", a, b)])


sup(L, {
    "prereq": [
        S(["Build 769 with base 10.", "Count the rods: 6 tens."], ["Draw H T O. Write 7, 6, 9. Circle the tens digit."], "“The middle digit is the tens.”", [PV(769)]),
        S(["Put 8 counters in a ten frame. Take away 4.", "4 are left."], ["Draw 8 dots. Cross out 4."], "“8 take away 4 is 4.”", [TF(8), NL(0, 10, jumps=[[8, 4, "−4"]])]),
        _cs(79, 24),
    ],
    "ido": [_cs(438, 325, "Build only 438 with base 10."), _cs(652, 340, "Make 652 with place value counters.")],
    "wedo": [_cs(586, 243),
             S(["Build 476. Take away 52: 5 tens and 2 ones, not 5 hundreds.", "424 is left."], ["Write 52 under the tens and ones columns.", "476 − 52 = 424."],
               "“Line up the ones under the ones.”", [PV(476), COL("-", 476, 52)]),
             _cs(758, 433, "Build 758. Find each missing digit by taking away column by column."),
             S(["Build 365 and 142. Line them up by place value.", "Find the gap: 365 − 142 = 223."], ["Draw 2 bars: 365 and 142. The gap is 223."],
               "“Difference: subtract.”", [CMP("142", 142, "365", 365, answer=223), COL("-", 365, 142)])],
    "youdo": [_cs(764, 231),
              S(["Build 58. Take away 23: 35.", "Build 697. Take away 254: 443."], ["Draw each number. Cross out the part you take away."], "“Ones first.”",
                [COL("-", 58, 23), COL("-", 697, 254)]),
              _cs(975, 605),
              S(["Build 849. Take away 36: 3 tens and 6 ones.", "The 8 hundreds stay. 813: True."], ["Write 36 under the tens and ones. Subtract each column."],
                "“36 has no hundreds. The hundreds stay.”", [PV(849), COL("-", 849, 36)]),
              S(["Write each one in columns. Look at the top and bottom digits.", "685 − 432 and 394 − 160: every top digit is big enough."],
                ["Circle any column where the top digit is smaller: 1 − 8 and 2 − 7 need an exchange."], "“Top digit big enough in every column: no exchange.”",
                [COL("-", 685, 432), COL("-", 394, 160)]),
              S(["Cut a rope (or bar) of 386 cm. Cut off 154 cm.", "Measure what is left: 232 cm."], ["Draw a bar of 386. Cut off 154. The rest is 232."],
                "“Cuts off: subtract.”", [COL("-", 386, 154), PV(386)]),
              S(["Build 867. Take away digits to find 543: the bottom number is 324.", "Check: 543 + 324 = 867."], ["Write the column. Fill each missing digit. Add back to check."],
                "“Subtract, then add back to check.”", [COL("-", 867, 324), COL("+", 543, 324)]),
              S(["Build 486. Take away 125: 361.", "Take away 140: 221 books left."], ["Draw a bar of 486. Cut off 125, then 140. 221 is left."], "“One day at a time.”",
                [COL("-", 486, 125), COL("-", 361, 140)])],
    "exit": [_cs(678, 345),
             S(["Build 579. Take away 236.", "9 − 6, 7 − 3, 5 − 2: every top digit is big enough. 343."], ["Write the columns. Tick each column: top bigger than bottom."],
               "“No exchange because each top digit is bigger.”", [PV(579), COL("-", 579, 236)])],
})

warm(L, [
    Wn("In this box we subtract 4 from 9.", ["Start at 9.", "Count back 4: 8, 7, 6, 5.", "Write 5."], "Take away means count back.", "Frame: “9 take away 4 is ___.”",
       "Use 9 counters.", "Writing 13 (added). Response: “The sign is minus. Take away.”", [TF(9)],
       S(["Put 9 counters in a ten frame. Take away 4.", "Count: 5."], ["Jump back 4 from 9 on a number line."], "“9 take away 4 is 5.”",
         [TF(9), NL(0, 10, jumps=[[9, 5, "−4"]])])),
    Wn("In this box we add 41 and 36.", ["Ones: 1 + 6 = 7.", "Tens: 4 + 3 = 7.", "Write 77."], "Add the ones, then the tens.", "Frame: “4 tens and 3 tens is 7 tens.”",
       "Build both numbers with base 10.", "Writing 47 (added 6 only). Response: “36 has 3 tens.”", [COL("+", 41, 36)],
       S(["Build 41 and 36. Count the tens: 7. Count the ones: 7."], ["Draw sticks and dots for both. Count: 77."], "“Tens with tens. Ones with ones.”",
         [BUN(77), COL("+", 41, 36)])),
    Wn("In this box we count the money.", ["Start with 25: 25, 50.", "Count on: 60, 61.", "Write 61 dirhams."], "Count the biggest coins first, then count on.",
       "Frame: “There are ___ dirhams.”", "Real coins. Touch each one as you count.", "Writing 4 (coins). Response: “Read the value on each coin.”",
       [MONEY(coins=[25, 25, 10, 1])],
       S(["Lay out 25, 25, 10 and 1 dh.", "Count on: 25, 50, 60, 61."], ["Draw the coins. Jump on a number line: 25, 50, 60, 61."], "“Big coins first. Count on.”",
         [MONEY(coins=[25, 25, 10, 1]), NL(0, 65, 5, marks=[25, 50, 60, 61])])),
    Wn("In this box we write a number with 0 tens.", ["3 hundreds: write 3.", "0 tens: write 0.", "6 ones: write 6. 306."], "A 0 holds the tens place.",
       "Frame: “3 hundreds, 0 tens and 6 ones is ___.”", "Build it on a place value chart.", "Writing 36. Response: “Hold the tens place with 0.”", [PV(306)],
       S(["Put 3 flats and 6 cubes on a place value chart.", "The tens column is empty: 0."], ["Draw H T O. Write 3, 0, 6."], "“0 means no tens.”", [PV(306)])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Base-ten blocks first, then the column method (ones then tens), then the place value chart.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 9}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[9, 5, "−4"]]}, {"k": "partwhole", "whole": 9, "parts": [4, "?"], "answer": 5}],
        [{"k": "column", "op": "+", "a": 41, "b": 36}, {"k": "bundles", "tens": 7, "ones": 7}, {"k": "base10", "a": 41, "b": 36, "op": "+"}],
        [{"k": "coins", "coins": [25, 25, 10, 1]}, {"k": "numberline", "from": 0, "to": 65, "step": 5, "labels": "all", "marks": [25, 50, 60, 61]}, {"k": "pvchart", "digits": 25}],
        [{"k": "pvchart", "digits": 306}, {"k": "base10", "a": 306, "op": "show"}, {"k": "arrowcards", "n": 306, "split": True}],
    ],
    "prereq": [
        [{"k": "base10", "a": 769, "op": "show"}, {"k": "pvchart", "digits": 769}],
        [{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[8, 4, "−4"]]}, {"k": "tenframe", "count": 8}],
        [{"k": "base10", "a": 79, "b": 24, "op": "-"}, {"k": "column", "op": "-", "a": 79, "b": 24}, {"k": "pvchart", "digits": 79}],
    ],
    "ido": [
        [{"k": "base10", "a": 438, "b": 325, "op": "-"}, {"k": "column", "op": "-", "a": 438, "b": 325}, {"k": "pvchart", "digits": 438}],
        [{"k": "pvchart", "digits": 652}, {"k": "base10", "a": 652, "b": 340, "op": "-"}, {"k": "column", "op": "-", "a": 652, "b": 340}],
    ],
    "wedo": [
        [{"k": "base10", "a": 586, "b": 243, "op": "-"}, {"k": "column", "op": "-", "a": 586, "b": 243}, {"k": "pvchart", "digits": 586}],
        [{"k": "base10", "a": 476, "b": 52, "op": "-"}, {"k": "column", "op": "-", "a": 476, "b": 52}, {"k": "pvchart", "digits": 476}],
        [{"k": "base10", "a": 758, "b": 433, "op": "-"}, {"k": "column", "op": "-", "a": 758, "b": 433}, {"k": "pvchart", "digits": 758}],
        [{"k": "base10", "a": 365, "b": 142, "op": "-"}, {"k": "column", "op": "-", "a": 365, "b": 142}, {"k": "pvchart", "digits": 365}],
    ],
    "youdo": [
        [{"k": "column", "op": "-", "a": 764, "b": 231}, {"k": "base10", "a": 764, "b": 231, "op": "-"}, {"k": "pvchart", "digits": 764}],
        [{"k": "base10", "a": 58, "b": 23, "op": "-"}, {"k": "column", "op": "-", "a": 58, "b": 23}, {"k": "pvchart", "digits": 58}],
        [{"k": "column", "op": "-", "a": 975, "b": 605}, {"k": "base10", "a": 975, "b": 605, "op": "-"}, {"k": "pvchart", "digits": 975}],
        [{"k": "base10", "a": 849, "b": 36, "op": "-"}, {"k": "column", "op": "-", "a": 849, "b": 36}, {"k": "pvchart", "digits": 849}],
        [{"k": "base10", "a": 685, "b": 432, "op": "-"}, {"k": "column", "op": "-", "a": 685, "b": 432}, {"k": "pvchart", "digits": 685}],
        [{"k": "base10", "a": 386, "b": 154, "op": "-"}, {"k": "column", "op": "-", "a": 386, "b": 154}, {"k": "pvchart", "digits": 386}],
        [{"k": "base10", "a": 867, "b": 324, "op": "-"}, {"k": "column", "op": "-", "a": 867, "b": 324}, {"k": "pvchart", "digits": 867}],
        [{"k": "base10", "a": 486, "b": 125, "op": "-"}, {"k": "column", "op": "-", "a": 486, "b": 125}, {"k": "pvchart", "digits": 486}],
    ],
    "exit": [
        [{"k": "column", "op": "-", "a": 678, "b": 345}, {"k": "base10", "a": 678, "b": 345, "op": "-"}, {"k": "pvchart", "digits": 678}],
        [{"k": "base10", "a": 579, "b": 236, "op": "-"}, {"k": "column", "op": "-", "a": 579, "b": 236}, {"k": "pvchart", "digits": 579}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 9}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[9, 5, "−4"]]}),
        ([{"k": "base10", "a": 41, "b": 36, "op": "+"}, {"k": "pvchart", "digits": 41}], {"k": "bundles", "tens": 7, "ones": 7}),
        ({"k": "coins", "coins": [25, 25, 10, 1]}, {"k": "numberline", "from": 0, "to": 65, "step": 5, "labels": "all", "marks": [25, 50, 60, 61]}),
        ([{"k": "base10", "a": 306, "op": "show"}, {"k": "pvchart", "digits": 306}], {"k": "pvchart", "digits": 306}),
    ],
    "prereq": [
        ([{"k": "base10", "a": 769, "op": "show"}, {"k": "pvchart", "digits": 769}], {"k": "pvchart", "digits": 769}),
        ({"k": "tenframe", "count": 8}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[8, 4, "−4"]]}),
        ([{"k": "base10", "a": 79, "b": 24, "op": "-"}, {"k": "bundles", "tens": 7, "ones": 9}], {"k": "pvchart", "digits": 79}),
    ],
    "ido": [
        ([{"k": "base10", "a": 438, "b": 325, "op": "-"}, {"k": "pvchart", "digits": 438}], {"k": "pvchart", "digits": 438}),
        ({"k": "pvchart", "digits": 652}, {"k": "column", "op": "-", "a": 652, "b": 340}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 586, "b": 243, "op": "-"}, {"k": "pvchart", "digits": 586}], {"k": "pvchart", "digits": 586}),
        ([{"k": "base10", "a": 476, "b": 52, "op": "-"}, {"k": "pvchart", "digits": 476}], {"k": "pvchart", "digits": 476}),
        ([{"k": "base10", "a": 758, "b": 433, "op": "-"}, {"k": "pvchart", "digits": 758}], {"k": "pvchart", "digits": 758}),
        ([{"k": "base10", "a": 365, "b": 142, "op": "-"}, {"k": "pvchart", "digits": 365}], {"k": "barmodel", "mode": "compare", "bars": [{"label": "142", "value": 142}, {"label": "365", "value": 365}], "diff": "?", "answer": 223}),
    ],
    "youdo": [
        ([{"k": "base10", "a": 764, "b": 231, "op": "-"}, {"k": "pvchart", "digits": 764}], {"k": "pvchart", "digits": 764}),
        ([{"k": "base10", "a": 58, "b": 23, "op": "-"}, {"k": "bundles", "tens": 5, "ones": 8}], {"k": "column", "op": "-", "a": 58, "b": 23}),
        ([{"k": "base10", "a": 975, "b": 605, "op": "-"}, {"k": "pvchart", "digits": 975}], {"k": "pvchart", "digits": 975}),
        ([{"k": "base10", "a": 849, "b": 36, "op": "-"}, {"k": "pvchart", "digits": 849}], {"k": "column", "op": "-", "a": 849, "b": 36}),
        ({"k": "column", "op": "-", "a": 685, "b": 432}, {"k": "pvchart", "digits": 685}),
        ({"k": "pvchart", "digits": 386}, {"k": "barmodel", "mode": "partwhole", "whole": 386, "parts": [154, "?"], "answer": 232}),
        ([{"k": "base10", "a": 867, "b": 324, "op": "-"}, {"k": "pvchart", "digits": 867}], {"k": "column", "op": "-", "a": 867, "b": 324}),
        ([{"k": "base10", "a": 486, "b": 125, "op": "-"}, {"k": "pvchart", "digits": 486}], {"k": "barmodel", "mode": "partwhole", "whole": 486, "parts": [125, "?"], "answer": 361}),
    ],
    "exit": [
        ([{"k": "base10", "a": 678, "b": 345, "op": "-"}, {"k": "pvchart", "digits": 678}], {"k": "pvchart", "digits": 678}),
        ([{"k": "base10", "a": 579, "b": 236, "op": "-"}, {"k": "pvchart", "digits": 579}], {"k": "pvchart", "digits": 579}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 9 − 4 on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 41 + 36 with your number cards.', choices=[76, 77, 78], answer=77, correct_when='Shows 77 (the number cards): 77', tool={'k': 'bundles', 'tens': 7, 'ones': 7}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['51 dirhams', '61 dirhams', '71 dirhams'], answer='61 dirhams', correct_when='Points to or taps 61 dirhams: 61 dirhams', tool={'k': 'coins', 'coins': [25, 25, 10, 1]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[305, 306, 307], answer=306, correct_when='Shows 306 (number cards, arrow cards or base ten): 306', tool={'k': 'pvchart', 'digits': 306}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 tens (fingers or the 6 card): 6 tens', tool={'k': 'base10', 'a': 769, 'op': 'show'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 8 − 4 on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'jumps': [[8, 4, '−4']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 79 − 24 with your number cards.', choices=[54, 55, 56], answer=55, correct_when='Shows 55 (the number cards): 55', tool={'k': 'base10', 'a': 79, 'b': 24, 'op': '-'}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 438 − 325 with your number cards.', choices=[112, 113, 114], answer=113, correct_when='Shows 113 (number cards, arrow cards or base ten): Ones: 8 − 5 = 3 · Tens: 3 − 2 = 1 · Hundreds: 4 − 3 = 1 · 113', tool={'k': 'base10', 'a': 438, 'b': 325, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 652 − 340 with your number cards.', choices=[311, 312, 313], answer=312, correct_when='Shows 312 (number cards, arrow cards or base ten): Ones: 2 − 0 = 2 · Tens: 5 − 4 = 1 · Hundreds: 6 − 3 = 3 · 312', tool={'k': 'pvchart', 'digits': 652}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 586 − 243 with your number cards.', choices=[342, 343, 344], answer=343, correct_when='Shows 343 (number cards, arrow cards or base ten): 343', tool={'k': 'base10', 'a': 586, 'b': 243, 'op': '-'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 52 goes under the tens and ones. 476 − 52 = 424', tool={'k': 'base10', 'a': 476, 'b': 52, 'op': '-'}),
        dict(mode='say', prompt='Tell me the missing digits.', frame='The missing digits are ___ and ___.', correct_when='Says them (or holds up the digit cards): Ones: 8 − 3 = 5, so 3 · Tens: ? − 3 = 2, so 5 · 758 − 433 = 325', tool={'k': 'base10', 'a': 758, 'b': 433, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 365 − 142 with your number cards.', choices=[222, 223, 224], answer=223, correct_when='Shows 223 (number cards, arrow cards or base ten): 223', tool={'k': 'base10', 'a': 365, 'b': 142, 'op': '-'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[532, 533, 534], answer=533, correct_when='Shows 533 (number cards, arrow cards or base ten): 533', tool={'k': 'base10', 'a': 764, 'b': 231, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 58 − 23 with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 (the number cards): 35 · 443', tool={'k': 'base10', 'a': 58, 'b': 23, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[360, 370, 380], answer=370, correct_when='Shows 370 (number cards, arrow cards or base ten): 370', tool={'k': 'base10', 'a': 975, 'b': 605, 'op': '-'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True: 9 − 6 = 3, 4 − 3 = 1, 8 hundreds stay', tool={'k': 'base10', 'a': 849, 'b': 36, 'op': '-'}),
        dict(mode='point', prompt='Point to all that need no exchange.', correct_when='Points to 685 − 432 and 394 − 160', tool={'k': 'base10', 'a': 685, 'b': 432, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 386 − 154 with your number cards.', choices=[231, 232, 233], answer=232, correct_when='Shows 232 (number cards, arrow cards or base ten): 232 cm', tool={'k': 'base10', 'a': 386, 'b': 154, 'op': '-'}),
        dict(mode='say', prompt='Tell me the missing digits.', frame='The missing digits are ___ and ___.', correct_when='Says them (or holds up the digit cards): Ones: 7 − 4 = 3, so 4 · Tens: ? − 2 = 4, so 6 · 867 − 324 = 543 · 543 + 324 = 867', tool={'k': 'base10', 'a': 867, 'b': 324, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show how many books with your number cards.', choices=[220, 221, 222], answer=221, correct_when='Shows 221 books after the steps: 486 − 125 = 361 · 361 − 140 = 221 books', tool={'k': 'base10', 'a': 486, 'b': 125, 'op': '-'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 678 − 345 with your number cards.', choices=[332, 333, 334], answer=333, correct_when='Shows 333 (number cards, arrow cards or base ten): 333', tool={'k': 'base10', 'a': 678, 'b': 345, 'op': '-'}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): 343. Each top digit is bigger than the digit under it: 9 > 6, 7 > 3, 5 > 2.', tool={'k': 'base10', 'a': 579, 'b': 236, 'op': '-'}),
    ],
})
