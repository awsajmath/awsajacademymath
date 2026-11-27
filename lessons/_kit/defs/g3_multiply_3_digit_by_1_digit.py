"""G3 · Multiply a 3-digit number by a 1-digit number.
Sources: WRM Y4 Spring Block 1 Step 10 (teaching slides, worksheet Q1 to Q8, answers) and its Guide D teaching guide
(Curriculum Hub). Not yet × a 2-digit number. Pictures are our own: an H | T | O chart with the number drawn once for
each group as place value counters, and the column method printed on squares beside it (defs/_yb04.py).
Bare column calculations are option A cells (grid paper, the answer written on the grid)."""
import svg
from lessons import BOX, choices
from defs._yb04 import eqs, finish, N, guide, warm_guide, gd, W, vis, fr, big, eq, pv_rows, colwork, WR, INK

RECT = svg._svg(200, 124, f'<rect x="6" y="6" width="188" height="112" fill="#dff2d8" stroke="{INK}" stroke-width="3"/>')


def blank_col(top, mult):
    return WR(colwork(top, mult))


L = dict(
    id="G3_Multiply_a_3_digit_number_by_a_1_digit_number", warm_h=30, check_h=48,
    tools=["column", "pvchart", "multchart", "equalgroups"],
    grade="Grade 3",
    title="Multiply a 3-digit number by a 1-digit number",
    ican="I can multiply a 3-digit number by a 1-digit number: ones, then tens, then hundreds, and exchange.",
    ccss="4.NBT.B.5",
    wrm="WRM Year 4 · Spring Block 1 · Step 10",
    warm4=[
        W(big("305 − 128 ="), "177", "305 − 128 = ___", "Add and subtract", "fluency", calc=True),
        W(f'Complete.{big(f"3/4 = {BOX} eighths")}', "6 eighths (6/8)", "3/4 = ___ eighths", "Fractions", "last week"),
        W(f'Complete.{big(f"1 kg = {BOX} g")}', "1,000 g", "1 kg = ___ g", "Measurement", "last month"),
        W(f'Count the right angles.{vis(RECT)}{fr(f"{BOX} right angles")}', "4 right angles", "How many right angles does a rectangle have?",
          "Shapes", "last term"),
    ],
    prereq=[
        dict(q=eqs("34 × 3 = []", fs=34, bw=70, bh=50, split=False), a="102", slide="34 × 3 = ___"),
        dict(q=vis(eq(["7", "×", "6", "=", None], fs=34, bw=70, bh=50)), a="42", slide="7 × 6 = ___"),
        dict(q=eqs("10 tens = [] hundred", fs=30, bw=60, bh=46), a="1", slide="10 tens = ___ hundred"),
    ],
    intro=dict(
        vocab=[("exchange", "swap 10 ones for 1 ten, or 10 tens for 1 hundred"), ("column method", "line up ones under ones; start with the ones"),
               ("product", "the answer when we multiply")],
        svg=colwork(243, 4, 972, {1: 1, 2: 1}),
        rule="Multiply the ones, then the tens, then the hundreds. When a place has 10 or more, exchange 10 for 1 of the next place.",
        stem="___ ones × ___ = ___ ones. I exchange ___ ten.",
    ),
    ido=[
        dict(wide=True, prompt="Work out 243 × 4 with place value counters.", svg=pv_rows(2, 4, 3, 4), work=fr(f"243 × 4 = {BOX}"), a="972",
             notes="SAY: '243 × 4 is 4 groups of 243.' Ones: 12 ones. 'Exchange 10 ones for 1 ten: 2 ones left.' Tens: 16 tens and 1 more = 17 tens. "
                   "'Exchange 10 tens for 1 hundred: 7 tens left.' Hundreds: 8 and 1 more = 9. Read 972."),
        dict(wide=True, prompt="Work out 251 × 3. Use the column method.", svg=svg.side_by_side(pv_rows(2, 5, 1, 3, r=13), blank_col(251, 3), gap=24),
             work="", a="753 (3 ones; 15 tens: exchange 1 hundred, 5 tens; 6 + 1 = 7 hundreds)",
             notes="Point to the counters, then the same place in the column. 'Ones: 1 × 3 = 3.' 'Tens: 5 × 3 = 15 tens. Write 5, exchange 1 hundred: "
                   "write a small 1 under the hundreds.' 'Hundreds: 2 × 3 = 6, add the 1: 7.' 251 × 3 = 753."),
        dict(prompt="Tiny says 150 × 3 = 45. Is Tiny correct?", svg=pv_rows(1, 5, 0, 3, r=13),
             work=choices(["Yes", "No"]) + fr(f"150 × 3 = {BOX}"), a="No. 0 ones. 15 tens = 1 hundred and 5 tens. 3 + 1 = 4 hundreds. 450.",
             notes="ASK: 'How many ones?' (0.) 'We write 0 to hold the ones place.' Tens: 15 tens, exchange: 1 hundred, 5 tens. Hundreds: 3 + 1 = 4. "
                   "SAY: 'Tiny lost the 0. 150 × 3 = 450.'"),
    ],
    wedo=[
        dict(prompt="Work out 213 × 3 with place value counters.", svg=pv_rows(2, 1, 3, 3, r=13), work=fr(f"213 × 3 = {BOX}"), a="639 (no exchange)",
             notes="Partners: ones 3 × 3 = 9, tens 1 × 3 = 3, hundreds 2 × 3 = 6. ASK: 'Did any place have 10 or more?' (No.) 639."),
        dict(prompt="Work out 216 × 4 in the column method.", svg=blank_col(216, 4), work="", a="864 (24 ones: write 4, exchange 2 tens; 4 + 2 = 6 tens; 8 hundreds)",
             notes="Do it together. 'Ones: 6 × 4 = 24. Write 4, exchange 2 tens.' 'Tens: 1 × 4 = 4, add 2: 6.' 'Hundreds: 2 × 4 = 8.' 864."),
        dict(prompt="Moe works out 152 × 5 = 550. Is Moe correct?", svg=colwork(152, 5, 550, {1: 1, 2: 2}),
             work=choices(["Yes", "No"]) + fr(f"152 × 5 = {BOX}"), a="No. Moe did not add the exchanges. 152 × 5 = 760.",
             notes="ASK: 'Moe wrote the small 1 and 2. Did Moe add them?' (No.) Tens: 25 + 1 = 26: write 6, exchange 2. Hundreds: 5 + 2 = 7. 760."),
        dict(prompt="Estimate 247 × 4. Then work it out.", work=fr(f"Estimate: 250 × 4 = {BOX}") + big("247 × 4 ="), calc=False,
             a="Estimate 1,000. 247 × 4 = 988.",
             notes="SAY: '247 is close to 250. 250 × 4 = 1,000.' Then the column method: 28 ones (8, exchange 2), 16 + 2 = 18 tens (8, exchange 1), 8 + 1 = 9. "
                   "988 is close to 1,000: sensible."),
    ],
    youdo=[
        dict(stars=1, prompt="Work out 312 × 3 with place value counters.", svg=pv_rows(3, 1, 2, 3, r=13), work=fr(f"312 × 3 = {BOX}"), a="936"),
        dict(stars=1, prompt="", work=big("122 × 4 ="), calc=True, a="488"),
        dict(stars=1, prompt="", work=big("106 × 5 ="), calc=True, a="530"),
        dict(stars=2, prompt="", work=big("163 × 5 ="), calc=True, a="815"),
        dict(stars=2, prompt="Tiny says 301 × 3 = 933. Is Tiny correct?", svg=colwork(301, 3, 933),
             work=choices(["Yes", "No"]) + fr(f"301 × 3 = {BOX}"), a="No. 0 tens × 3 = 0 tens. 301 × 3 = 903."),
        dict(stars=2, prompt="Ron says 245 × 5 is greater than 1,000. Teddy says it ends in 5. Who is correct?",
             work=choices(["Ron", "Teddy", "Both", "Neither"]) + big("245 × 5 ="), calc=False, a="Both. 245 × 5 = 1,225."),
        dict(stars=3, multistep=True, prompt="A bus travels 156 km each day. Find the km in 3 days.", work=big("156 × 3 =") + fr(f"{BOX} km"), calc=False, a="468 km"),
        dict(stars=3, multistep=True, prompt="A school has 7 grades. Each grade has 112 students. Find the students.", work=big("112 × 7 =") + fr(f"{BOX} students"),
             calc=False, a="784 students"),
    ],
    exit=[
        dict(prompt="", work=big("214 × 4 ="), calc=True, a="856"),
        dict(prompt="Estimate 198 × 3. Then work it out.", work=fr(f"Estimate: 200 × 3 = {BOX}") + big("198 × 3 ="), calc=False,
             a="Estimate 600. 198 × 3 = 594."),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 1 · Step 10 · Multiply a 3-digit number by a 1-digit number"
L["guide_url"] = "https://drive.google.com/file/d/1y6ET81IvBcW-NKNfRFcjzSLv2wzluwwm/view"
L["student_intro"] = "In this lesson we will multiply a 3-digit number by a 1-digit number. We multiply the ones, the tens, then the hundreds."
L["guide"] = guide(
    one="A 3-digit number is multiplied one place at a time (ones, then tens, then hundreds), exchanging when a place reaches 10: “___ ones × ___ = ___ ones. I exchange ___ ten.”",
    dnm="add the exchange (Moe forgot), keep a 0 in an empty place (150 × 3 = 450, not 45), and 0 × 3 = 0 (301 × 3 = 903, not 933).",
    model="Place value counters in an H | T | O chart (the number once for each group), then the column method beside it with the same numbers.",
    avoid="The column method before the counters show the exchange. × a 2-digit number (a later step).",
    strands=["add and subtract", "fractions", "measurement", "shapes"],
    checks=["2-digit × 1-digit: 34 × 3 = 102.", "Facts: 7 × 6 = 42.", "Exchange: 10 tens = 1 hundred."],
    gate="if 2-digit × 1-digit with an exchange is not secure, stay there. Run the TA pre-teach with counters first.",
    vocab=[("exchange", "swap 10 ones for 1 ten, or 10 tens for 1 hundred"), ("column method", "line up ones under ones; start with the ones"),
           ("product", "the answer when we multiply")],
    words=["“Start with the ones. How many ones? Multiply.”", "“10 ones: exchange for 1 ten. Write it under the tens.”",
           "“0 × 3 is 0. The 0 stays.”", "“Estimate first: about how big?”"],
    routine="Estimate, then ones, tens, hundreds; exchange when a place has 10 or more; add the exchange; check against the estimate.",
    route=["243 × 4 with counters: exchange ones, then tens.", "251 × 3: counters beside the column method, same numbers.",
           "150 × 3: the 0 holds the ones place (Tiny wrote 45)."],
    ido_watch=["<b>Forgets to add the exchange:</b> “You wrote it. Now add it in.”", "<b>Drops the 0:</b> “Nothing in the ones? Write 0.”"],
    talk="Partner A says the place and multiplies; partner B says if there is an exchange; swap each place.",
    wedo_watch=["<b>Moe (152 × 5 = 550):</b> “Where did the exchanged tens and hundreds go? Add them.”",
                "<b>Columns not lined up:</b> one digit in each square, ones under ones."],
    stuck="Start with a no-exchange number (213 × 3) on counters, then one exchange (216 × 4).",
    indep="Check every student's first ★ problem within 2 minutes. Keep place value counters and the multiplication chart on the tables.",
    skip="Protect: counters, exchange, the matching column method. Leave the ★★★ word problems until the written method is secure.",
    exits=["214 × 4 = 856. Shows: multiply with an exchange, columns lined up.", "198 × 3: estimate 600, answer 594. Shows: estimates to check."],
    show="Show Moe's 152 × 5 = 550 (exchanges not added). “What did Moe forget? Fix it.” (760.)",
    stems="“___ ones × ___ = ___ ones. I exchange ___ ten.” “Zero times the number is zero.” “My estimate is about ___, so ___ is sensible.”",
    support="Place value counters, an H | T | O mat, grid paper and a multiplication chart (read down the columns).")
L["warm_guide"] = warm_guide(["add and subtract", "fractions", "measurement", "shapes"],
                             "Read the boxes aloud. Have grid paper, fraction strips, a 1 kg bag and shape cards.")
L["learn_guide"] = gd(intro="In this lesson we will multiply a 3-digit number by a 1-digit number.",
                      point="243 × 4 is 4 groups of 243. Multiply each place; 10 ones make 1 ten and 10 tens make 1 hundred, so we exchange.",
                      ell="Pre-teach 3 words: exchange, column method, product. Gesture: swap 10 small counters for 1 bigger one.",
                      student="“___ ones × ___ = ___ ones. I exchange ___ ten.” Rehearse: choral, partner, alone.",
                      tier2="Build the number with counters on an H | T | O mat, once for each group, before writing.")

COL = lambda a, b: {"k": "column", "op": "×", "a": a, "b": b, "mode": "steps"}
PV = lambda n: {"k": "pvchart", "digits": n}
MC = lambda c, r: {"k": "multchart", "col": c, "row": r}

finish(L, {
    "prereq": [
        N("In this problem we work out 34 × 3.", "Last step: multiply the ones, then the tens. 12 ones: exchange 1 ten. 9 + 1 = 10 tens = 100. 102.",
          ["Ones: 4 × 3 = 12. Write 2, exchange 1 ten.", "Tens: 3 × 3 = 9, add 1: 10 tens.", "Write 102."],
          "Frame: “4 ones × 3 = ___ ones.”", "Use counters for 34, three times.",
          "Writing 912. Response: “12 ones is 1 ten and 2 ones.”", tools=[COL(34, 3), PV(34)]),
        N("In this problem we recall 7 × 6.", "A fact we need for the column method: 7 × 6 = 42.",
          ["Find column 7 on the chart.", "Go down to row 6: 42."], "Choral: “7 times 6 is 42.”", "Use the multiplication chart.",
          "Writing 36 or 48. Response: “Count on 7 from 35.”", tools=[MC(7, 6)]),
        N("In this problem we exchange 10 tens.", "10 tens make 1 hundred. That is the exchange in the tens place.",
          ["Count 10 ten counters.", "Swap them for 1 hundred.", "Write 1."], "Frame: “10 tens = ___ hundred.”", "Swap 10 rods for 1 flat.",
          "Writing 10 or 100. Response: “How many hundreds did we get?”", tools=[PV(100), {"k": "bundles", "tens": 10, "ones": 0}],
          stuck="Gate: if exchange is not secure, run the TA pre-teach first."),
    ],
    "ido": [
        N("In this problem we work out 243 × 4 with counters.", "4 groups of 243. Multiply each place. 12 ones and 16 tens need an exchange. 972.",
          ["Ones: 3 × 4 = 12. Exchange 10 ones for 1 ten. 2 ones.", "Tens: 4 × 4 = 16, + 1 = 17. Exchange 1 hundred. 7 tens.",
           "Hundreds: 2 × 4 = 8, + 1 = 9.", "Read 972."],
          "Point to each place as you say it. Frame: “___ ones × 4 = ___ ones.”", "Build 243 four times with counters on a mat.",
          "Writing 81612 (each product side by side). Response: “One digit in each place. Exchange.”", tools=[PV(243), COL(243, 4)],
          say="“Ones first. 12 ones: exchange 10 for 1 ten.”", student="“243 × 4 = 972.”"),
        N("In this problem we work out 251 × 3 with counters and the column method.", "The small exchange digit in the column is the hundred we made from 10 tens.",
          ["Ones: 1 × 3 = 3.", "Tens: 5 × 3 = 15. Write 5, exchange 1 hundred.", "Hundreds: 2 × 3 = 6, + 1 = 7.", "Write 753."],
          "Point: counters, then the same place in the column. Frame: “I exchange ___ hundred.”", "Cover all places but the one you work on.",
          "Writing 653 (not adding the exchange). Response: “Add the 1 hundred you made.”", tools=[COL(251, 3), PV(251)]),
        N("In this problem we check Tiny: 150 × 3 = 45.", "There are 0 ones, so we write 0 to hold the ones place. 15 tens = 1 hundred and 5 tens. 450.",
          ["Ones: 0 × 3 = 0. Write 0.", "Tens: 5 × 3 = 15. Write 5, exchange 1 hundred.", "Hundreds: 1 × 3 = 3, + 1 = 4.", "450, not 45."],
          "Frame: “Tiny is not correct because ___.”", "Show the empty ones place on the chart.",
          "Agreeing with Tiny. Response: “Is 45 close to 150 × 3? Where are the hundreds?”", tools=[COL(150, 3), PV(150)]),
    ],
    "wedo": [
        N("In this problem we work out 213 × 3 with counters.", "No place reaches 10, so there is no exchange. 639.",
          ["Ones: 3 × 3 = 9.", "Tens: 1 × 3 = 3.", "Hundreds: 2 × 3 = 6.", "Write 639."],
          "Partners say each place.", "Build 213 three times.", "Writing 6 + 3 + 9. Response: “One digit in each place.”", tools=[PV(213), COL(213, 3)]),
        N("In this problem we work out 216 × 4 in the column method.", "24 ones: 4 ones and 2 tens to exchange. 4 + 2 = 6 tens. 864.",
          ["Ones: 6 × 4 = 24. Write 4, exchange 2 tens.", "Tens: 1 × 4 = 4, + 2 = 6.", "Hundreds: 2 × 4 = 8.", "Write 864."],
          "Frame: “I exchange ___ tens.”", "Use counters beside the column.",
          "Writing 24 in the ones. Response: “One digit in each square. Exchange 2 tens.”", tools=[COL(216, 4)]),
        N("In this problem we check Moe: 152 × 5 = 550.", "Moe wrote the exchanges but did not add them. 26 tens and 7 hundreds: 760.",
          ["Ones: 2 × 5 = 10. Write 0, exchange 1 ten.", "Tens: 5 × 5 = 25, + 1 = 26. Write 6, exchange 2.", "Hundreds: 1 × 5 = 5, + 2 = 7.", "760."],
          "Frame: “Moe forgot to ___.”", "Circle each small exchange digit and add it.",
          "Agreeing with Moe. Response: “Did Moe add the small digits?”", tools=[COL(152, 5)]),
        N("In this problem we estimate 247 × 4, then work it out.", "247 is close to 250, and 250 × 4 = 1,000, so the answer is about 1,000. 988 is sensible.",
          ["Round 247 to 250.", "250 × 4 = 1,000.", "Column method: 988.", "Check: 988 is close to 1,000."],
          "Pre-teach “estimate” = a close answer. Frame: “My estimate is about ___.”", "Count in 250s: 250, 500, 750, 1,000.",
          "Answering 9,808 and not checking. Response: “Is it close to your estimate?”", tools=[COL(247, 4)]),
    ],
    "youdo": [
        N("In this problem we work out 312 × 3 with counters.", "No exchange: 936.", ["Ones: 2 × 3 = 6.", "Tens: 1 × 3 = 3.", "Hundreds: 3 × 3 = 9."],
          "Frame: “___ ones × 3 = ___.”", "Build it with counters.", "Writing 6 3 9 out of order. Response: “Hundreds on the left.”",
          tell="“Start with the ones.”", tools=[PV(312), COL(312, 3)]),
        N("In this problem we work out 122 × 4.", "No exchange: 488.", ["Write 122 on the grid, ones under ones.", "Write × 4 under the ones.", "Multiply ones, tens, hundreds: 488."],
          "Frame: “2 ones × 4 = ___ ones.”", "Use counters.", "Multiplying only the ones. Response: “Every place gets multiplied.”",
          tell="“Line up the digits in the squares.”", tools=[COL(122, 4)]),
        N("In this problem we work out 106 × 5.", "30 ones: write 0, exchange 3 tens. 0 tens × 5 = 0, + 3 = 3 tens. 530.",
          ["Ones: 6 × 5 = 30. Write 0, exchange 3.", "Tens: 0 × 5 = 0, + 3 = 3.", "Hundreds: 1 × 5 = 5.", "Write 530."],
          "Frame: “I exchange ___ tens.”", "Use counters.", "Writing 500 (0 tens × 5 = 0, exchange lost). Response: “Add the 3 tens.”",
          tell="“0 × 5 is 0, then add the exchange.”", tools=[COL(106, 5)]),
        N("In this problem we work out 163 × 5.", "Two exchanges: 15 ones and 31 tens. 815.",
          ["Ones: 3 × 5 = 15. Write 5, exchange 1.", "Tens: 6 × 5 = 30, + 1 = 31. Write 1, exchange 3.", "Hundreds: 1 × 5 = 5, + 3 = 8.", "Write 815."],
          "Frame: “I exchange ___.”", "Cover all places but one.", "Writing 515. Response: “Add the 3 hundreds.”",
          tell="“Write each exchange under the next place.”", tools=[COL(163, 5)]),
        N("In this problem we check Tiny: 301 × 3 = 933.", "0 tens × 3 = 0 tens. The 0 stays. 903.",
          ["Ones: 1 × 3 = 3.", "Tens: 0 × 3 = 0.", "Hundreds: 3 × 3 = 9.", "903."],
          "Frame: “0 × 3 = ___.”", "Show 0 counters in the tens, three times.", "Agreeing with Tiny. Response: “What is 0 × 3?”",
          tell="“Zero times a number is zero.”", tools=[COL(301, 3), PV(301)]),
        N("In this problem we check Ron and Teddy for 245 × 5.", "Ron: 200 × 5 = 1,000, so the product is greater. Teddy: 5 × 5 = 25 ends in 5. Both. 1,225.",
          ["Ron: 200 × 5 = 1,000.", "Teddy: ones 5 × 5 = 25, ends in 5.", "Work it out: 1,225.", "Circle Both."],
          "Frame: “___ is correct because ___.”", "Read each speech aloud, one at a time.", "Circling only one. Response: “Check each one.”",
          tell="“Check Ron. Then check Teddy.”", tools=[COL(245, 5)], reveals="Estimates and checks the ones digit."),
        N("In this problem we find the km in 3 days.", "156 km each day for 3 days: 156 × 3 = 468.",
          ["Write 156 × 3.", "Ones: 18: write 8, exchange 1.", "Tens: 15 + 1 = 16: write 6, exchange 1.", "Hundreds: 3 + 1 = 4. 468 km."],
          "Pre-teach km = kilometer. Frame: “Each day is ___ km.”", "Draw 3 bars of 156.", "Adding 156 + 3. Response: “3 days of 156. Multiply.”",
          tell="“How many days? How far each day?”", tools=[COL(156, 3), {"k": "barmodel", "mode": "equal", "groups": 3, "each": 156, "total": "?"}],
          reveals="Uses the column method in a word problem."),
        N("In this problem we find the students in 7 grades.", "7 grades of 112: 112 × 7 = 784.",
          ["Write 112 × 7.", "Ones: 14: write 4, exchange 1.", "Tens: 7 + 1 = 8.", "Hundreds: 7. 784 students."],
          "Frame: “Each grade has ___ students.”", "Draw 7 bars of 112.", "Writing 119 (adding). Response: “Groups of: multiply.”",
          tell="“Find the number in each group first.”", tools=[COL(112, 7), {"k": "barmodel", "mode": "equal", "groups": 7, "each": 112, "total": "?"}]),
    ],
    "exit": [
        N("In this problem we work out 214 × 4.", "16 ones: exchange 1 ten. 856.",
          ["Ones: 16. Write 6, exchange 1.", "Tens: 4 + 1 = 5.", "Hundreds: 8. 856."], "Read it aloud once.", "Allow counters.",
          "Writing 846. Response: note who drops the exchange.", tools=[COL(214, 4)], reveals="Multiplies with an exchange."),
        N("In this problem we estimate 198 × 3, then work it out.", "200 × 3 = 600, so the answer is about 600: 594.",
          ["Round 198 to 200.", "200 × 3 = 600.", "Column method: 594."], "Point to “estimate”.", "No adult prompting.",
          "No estimate. Response: note it; practice rounding first tomorrow.", tools=[COL(198, 3)], reveals="Estimates to check."),
    ],
})
