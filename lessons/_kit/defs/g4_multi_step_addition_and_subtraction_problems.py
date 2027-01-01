"""G4 · Multi-step addition and subtraction problems.
Sources: WRM Y5 Autumn Block 2 Step 6 (teaching slides, worksheet Q1 to Q8, answers, true or false) and its Guide D
teaching guide (Curriculum Hub). The column methods are known; this step is about finding the hidden step. Pictures are
our own bar models (parts and whole, and comparison bars), drawn to scale where it helps (defs/_yb04.py).
Money: Qatari riyals (QR), Tim 24 Nov."""
import svg
from lessons import BOX, choices
from defs._yb04 import eqs, finish, N, guide, warm_guide, gd, W, vis, fr, big, eq, bars, T, INK, F

BL, GR, YE, PK = "#cfe3f7", "#cdeac0", "#fff0a8", "#f9cfe0"


def rect_pic(w_cm, h_cm, u=26):
    W_, H_ = w_cm * u, h_cm * u
    b = (f'<rect x="60" y="40" width="{W_}" height="{H_}" fill="#e8def8" stroke="{INK}" stroke-width="3"/>'
         + T(60 + W_ / 2, 30, f"{w_cm} cm", 24) + T(52, 40 + H_ / 2 + 8, f"{h_cm} cm", 24, "700", INK, "end"))
    return svg._svg(W_ + 80, H_ + 52, b)


def table(head, rows, cw=(150, 170, 170), rh=60, fs=30):
    """a plain table: head = column titles, rows = lists of cells."""
    X = [4]
    for w in cw: X.append(X[-1] + w)
    b, y = "", 4
    for r, cells in enumerate([head] + rows):
        fill = "#e9eef4" if r == 0 else "#fff"
        for i, c in enumerate(cells):
            b += f'<rect x="{X[i]}" y="{y}" width="{cw[i]}" height="{rh}" fill="{fill}" stroke="{INK}" stroke-width="1.6"/>'
            b += T(X[i] + cw[i] / 2, y + rh / 2 + fs * .36, c, fs, "700" if r == 0 or i == 0 else "400")
        y += rh
    return svg._svg(X[-1] + 4, y + 4, b)


L = dict(
    id="G4_Multi_step_addition_and_subtraction_problems", warm_h=30, check_h=48,
    tools=["barmodel", "column", "numberline", "partwhole"],
    grade="Grade 4",
    title="Multi-step addition and subtraction problems",
    ican="I can solve a problem with 2 steps: I draw a bar model and find the hidden step first.",
    ccss="4.NBT.B.4, 4.OA.A.3",
    wrm="WRM Year 5 · Autumn Block 2 · Step 6",
    warm4=[
        W(big("9 × 6 ="), "54", "9 × 6 = ___", "Multiply and divide", "fluency", calc=True),
        W(f'Complete.{big(f"2/3 = {BOX} sixths")}', "4 sixths (4/6)", "2/3 = ___ sixths", "Fractions", "last week"),
        W(f'Complete the pattern.{eqs("25 , 50 , 75 , []", fs=40, bw=80, bh=56, split=False)}', "100", "25, 50, 75, ___", "Patterns", "last month"),
        W(f'Find the perimeter.{vis(rect_pic(6, 4))}{fr(f"{BOX} cm")}', "20 cm", "Find the perimeter of a 6 cm by 4 cm rectangle.", "Measurement", "last term"),
    ],
    prereq=[
        dict(q=eqs("7,114 − 2,009 = []", fs=34, bw=90, bh=50), a="5,105", slide="7,114 − 2,009 = ___"),
        dict(q=f'Find the difference between 45 and 30.{big(BOX)}', a="15", slide="Dana has 45. Talal has 30. Find how many more Dana has."),
        dict(q=f'Find the whole.{eqs("150 + 130 = []", fs=34, bw=70, bh=50, split=False)}', a="280", slide="The parts are 150 and 130. Find the whole."),
    ],
    intro=dict(
        vocab=[("total", "all the parts added together"), ("difference", "how many more or fewer"), ("bar model", "bars that show the parts and the whole")],
        svg=bars([("Monday", [(38, "38", BL)]), ("Tuesday", [(38, "38", GR), (6, "6", YE)])], 7, h=50, lw=120, total=True),
        rule="Read the problem. Draw a bar model. Find the hidden step first. Then answer the question.",
        stem="First I find ___. Then I find ___.",
    ),
    ido=[
        dict(wide=True, multistep=False, prompt="Eman reads 38 pages on Monday. On Tuesday Eman reads 6 pages more. Find the pages Eman reads altogether.",
             svg=bars([("Monday", [(38, "38", BL)]), ("Tuesday", [(38, "38", GR), (6, "6", YE)])], 8, h=50, lw=120, total=True),
             work=fr(f"Tuesday = {BOX}") + fr(f"Altogether = {BOX}"), a="Tuesday 44 pages. Altogether 82 pages.",
             notes="ASK: 'What do we know?' (Monday 38.) 'What is hidden?' (Tuesday.) SAY: 'First I find Tuesday: 38 + 6 = 44.' "
                   "'Then I find the total: 38 + 44 = 82.' Point to the bracket: that is the question."),
        dict(wide=True, multistep=False, prompt="652 people visit the museum on Monday. On Tuesday 304 fewer people visit. Find the people on both days.",
             svg=bars([("Monday", [(652, "652", BL)]), ("Tuesday", [(348, "?", GR), (304, "304", "#fff")])], 0.62, h=50, lw=120),
             work=fr(f"Tuesday = {BOX}") + fr(f"Both days = {BOX}"), a="Tuesday 348. Both days 1,000.",
             notes="SAY: '304 fewer: Tuesday's bar is shorter by 304.' 'First I find Tuesday: 652 − 304 = 348.' 'Then the total: 652 + 348 = 1,000.'"),
        dict(wide=True, multistep=False, prompt="There are 7,114 adults at a match. There are 2,009 fewer children than adults. Faisal says there are 9,123 people. Is Faisal correct?",
             svg=bars([("Adults", [(7114, "7,114", BL)]), ("Children", [(5105, "?", GR), (2009, "2,009", "#fff")])], 0.07, h=50, lw=130),
             work=choices(["Yes", "No"]) + fr(f"Children = {BOX}") + fr(f"All = {BOX}"),
             a="No. Children: 5,105. All: 12,219. Faisal added the two numbers.",
             notes="ASK: 'Is 2,009 the number of children?' (No: it is how many fewer.) 'First I find the children: 7,114 − 2,009 = 5,105.' "
                   "'Then everyone: 7,114 + 5,105 = 12,219.' SAY: 'Fewer than does not mean add the two numbers. Draw the bar.'"),
    ],
    wedo=[
        dict(multistep=False, prompt="Two numbers have a total of 2,900. One number is 800. Find the difference between the numbers.",
             svg=bars([("", [(800, "800", BL), (2100, "?", GR)])], 0.11, h=58, fs=28, lw=6, total=True, total_lab="2,900"),
             work=fr(f"Other number = {BOX}") + fr(f"Difference = {BOX}"), a="The other number is 2,100. Difference 1,300.",
             notes="ASK: 'What is hidden?' (The other number.) 2,900 − 800 = 2,100. 'Now the difference: 2,100 − 800 = 1,300.'"),
        dict(multistep=False, prompt="Mo has QR 1,000. Mo buys a TV for QR 349 and a game for QR 199. Can Mo buy a phone for QR 479?",
             svg=bars([("", [(349, "349", BL), (199, "199", GR), (452, "?", "#fff")])], 0.3, h=58, fs=26, lw=6, total=True, total_lab="1,000"),
             work=fr(f"Spent = QR {BOX}") + fr(f"Left = QR {BOX}") + choices(["Yes", "No"]), a="QR 548 spent, QR 452 left. No: 452 is less than 479.",
             notes="SAY: 'First I find the money spent: 349 + 199 = 548.' 'Then the money left: 1,000 − 548 = 452.' ASK: 'Is QR 452 enough for QR 479?' (No.)"),
        dict(multistep=False, prompt="There are 15,600 people at a soccer match. 9,050 are adults. The rest are children. Find how many more adults than children.",
             svg=bars([("Adults", [(9050, "9,050", BL)]), ("Children", [(6550, "?", GR)])], 0.03, h=56, fs=28, lw=120),
             work=fr(f"Children = {BOX}") + fr(f"More adults = {BOX}"), a="Children 6,550. 2,500 more adults.",
             notes="ASK: 'Do we know the children?' (No: hidden step.) 15,600 − 9,050 = 6,550. 'How many more adults?' 9,050 − 6,550 = 2,500."),
        dict(multistep=False, prompt="There are 1,200 students. There are 40 more girls than boys. Lulwa says 600 boys and 640 girls. True or false?",
             svg=bars([("Boys", [(580, "?", BL)]), ("Girls", [(580, "?", GR), (100, "40", YE)])], 0.4, h=54, fs=28, lw=90, total=True, total_lab="1,200"),
             work=choices(["True", "False"]) + fr(f"Boys = {BOX}") + fr(f"Girls = {BOX}"), a="False. 600 + 640 = 1,240. 1,200 − 40 = 1,160. 580 boys, 620 girls.",
             notes="ASK: 'Add 600 + 640. Is it 1,200?' (No, 1,240.) Take off the extra 40: 1,160. Two equal bars: 580 each. Boys 580, girls 580 + 40 = 620."),
    ],
    youdo=[
        dict(stars=1, multistep=False, prompt="A book has 123 pages. Sara reads 38 pages on Monday and 44 pages on Tuesday. Find the pages left.",
             svg=bars([("", [(38, "38", BL), (44, "44", GR), (41, "?", "#fff")])], 2.6, h=58, fs=28, lw=6, total=True, total_lab="123"),
             work=fr(f"Pages read = {BOX}") + fr(f"Pages left = {BOX}"), a="82 pages read. 41 pages left."),
        dict(stars=1, multistep=False, prompt="Ali has 250 stickers. Bilal has 75 more stickers than Ali. Find the stickers altogether.",
             svg=bars([("Ali", [(250, "250", BL)]), ("Bilal", [(250, "250", GR), (75, "75", YE)])], 0.8, h=54, fs=28, lw=80, total=True),
             work=fr(f"Bilal = {BOX}") + fr(f"Altogether = {BOX}"), a="Bilal 325. Altogether 575."),
        dict(stars=1, multistep=False, prompt="Find the missing part. Then find the difference between the parts.",
             svg=bars([("", [(350, "350", BL), (550, None, GR)])], 0.36, h=60, fs=28, lw=6, total=True, total_lab="900"),
             work=fr(f"Difference = {BOX}"), a="550. Difference 200."),
        dict(stars=2, wide=True, multistep=True, prompt="Each family has QR 1,800. Find which family has more money left. Find how much more.",
             svg=table(["", "Family A", "Family B"], [["Home", "QR 465", "QR 550"], ["Food", "QR 420", "QR 380"], ["Bills", "QR 120", "QR 135"]]),
             work=fr(f"A left = QR {BOX}") + fr(f"B left = QR {BOX}") + fr(f"Family {BOX} has QR {BOX} more."),
             a="A spends 1,005, left 795. B spends 1,065, left 735. Family A has QR 60 more."),
        dict(stars=2, multistep=False, prompt="A school has 1,450 students. 638 are girls. Find how many more boys than girls.",
             svg=bars([("Girls", [(638, "638", BL)]), ("Boys", [(812, "?", GR)])], 0.3, h=54, fs=28, lw=90, total=True, total_lab="1,450"),
             work=fr(f"Boys = {BOX}") + fr(f"More boys = {BOX}"), a="Boys 812. 174 more boys."),
        dict(stars=2, multistep=True, prompt="Two numbers have a total of 4,600. One number is 1,900. Find the difference.",
             work=fr(f"Other number = {BOX}") + fr(f"Difference = {BOX}"), a="The other number is 2,700. Difference 800."),
        dict(stars=3, wide=True, multistep=False, prompt="Jassim has 2 times as many stickers as Wafa. Amir has 100 fewer than Wafa. They have 900 stickers altogether. Find each.",
             svg=bars([("Wafa", [(250, "?", BL)]), ("Jassim", [(250, "?", GR), (250, "?", GR)]), ("Amir", [(150, "?", YE), (100, "100", "#fff")])],
                      0.9, h=44, lw=110),
             work=fr(f"Wafa {BOX}   Jassim {BOX}   Amir {BOX}"), a="900 + 100 = 1,000 = 4 equal bars of 250. Wafa 250, Jassim 500, Amir 150."),
        dict(stars=3, multistep=True, prompt="Two numbers have a difference of 1,200 and a total of 6,484. Find the two numbers.",
             svg=bars([("", [(2642, "?", BL)]), ("", [(2642, "?", GR), (1200, "1,200", YE)])], 0.075, h=54, fs=26, lw=6, total=True, total_lab="6,484"),
             work=fr(f"{BOX} and {BOX}"), a="5,284 ÷ 2 = 2,642. The numbers are 2,642 and 3,842."),
    ],
    exit=[
        dict(wide=True, multistep=True, prompt="Huda runs 45 laps on Monday. On Tuesday Huda runs 8 laps more. Find the laps altogether.",
             work=fr(f"Tuesday = {BOX}") + fr(f"Altogether = {BOX} laps"), a="Tuesday 45 + 8 = 53. Altogether 45 + 53 = 98 laps."),
        dict(wide=True, multistep=True, prompt="Two numbers have a total of 3,500. One number is 900. Find the difference between the numbers.",
             work=fr(f"Other number = {BOX}") + fr(f"Difference = {BOX}"), a="The other number is 2,600. Difference 2,600 − 900 = 1,700."),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 2 · Step 6 · Multi-step addition and subtraction problems"
L["guide_url"] = "https://drive.google.com/file/d/1IwWXFyCNSV2Pj3QWVsLmvkm6gwGy_I4G/view"
L["student_intro"] = "In this lesson we will solve problems with 2 steps. We draw a bar model and find the hidden step first."
L["guide"] = guide(
    one="A word problem can hide more than one step; a bar model shows what is known, what is hidden and which operation each step needs: “First I find ___. Then I find ___.”",
    dnm="“fewer than” or “more than” does not mean add the two numbers you see (7,114 + 2,009 is wrong). Find the hidden amount first. Answer the question that was asked.",
    model="Bar models: part-part-whole bars for “altogether”, and comparison bars for “more”, “fewer” and “difference”.",
    avoid="Keyword rules (“more means add”). Calculating before the bar is drawn.",
    strands=["multiply", "fractions", "patterns", "measurement"],
    checks=["Column subtraction: 7,114 − 2,009 = 5,105.", "“How many more” is a difference: 45 − 30 = 15.", "Find the whole from two parts: 150 + 130 = 280."],
    gate="if a student cannot solve a one-step problem from a bar model (the instructional assistant pre-teach eggs: 150 + 130), stay with one step first.",
    vocab=[("total", "all the parts added together"), ("difference", "how many more or fewer"), ("bar model", "bars that show the parts and the whole")],
    words=["“What do you know? What are you asked to find?”", "“What is the hidden step? What must we find first?”",
           "“Is the missing amount a part or the whole?”", "“Have we answered the question?”"],
    routine="Read it, draw the bar, say the hidden step, solve step 1, use it for step 2, check the question.",
    route=["Eman: find Tuesday (38 + 6), then the total.", "Museum: 304 fewer, find Tuesday (652 − 304), then the total.",
           "Match: 2,009 fewer children: subtract first, then add. Faisal's 9,123 is wrong."],
    ido_watch=["<b>Adds the two numbers given:</b> “Is 2,009 the children? Draw the shorter bar.”", "<b>Stops after step 1:</b> “Read the question again. What did it ask?”"],
    talk="Partner A says what is known and what is hidden; partner B says the two steps; both check the question.",
    wedo_watch=["<b>Splits 1,200 into 600 and 640:</b> “Add them: 1,240. Take off the extra 40 first.”", "<b>Wrong operation from a word:</b> “Missing part: subtract. Missing whole: add.”"],
    stuck="Use smaller numbers (38 and 6) and the eggs bar (150 + 130), then return to the bigger numbers.",
    indep="Check every student's first ★ problem within 2 minutes. Students draw or label the bar before any calculation.",
    skip="Protect: draw a bar, find the hidden step, check the question (★ and ★★). Leave the ★★★ problems until two-step problems are secure.",
    exits=["Huda: 45 + 8 = 53, 45 + 53 = 98 laps. Shows: finds the hidden step, then the total.", "3,500 − 900 = 2,600, 2,600 − 900 = 1,700. Shows: hidden part, then the difference."],
    show="“1,200 students, 40 more girls than boys, so 600 boys and 640 girls.” “True or false? Prove it with a bar.” (False: 580 and 620.)",
    stems="“First I find ___. Then I find ___.” “The difference between ___ and ___ is ___.” “Fewer than means I subtract to find the other part first.”",
    support="Bar model strips, mini whiteboards, place value counters and grid paper for the column method.")
L["warm_guide"] = warm_guide(["multiply", "fractions", "patterns", "measurement"],
                             "Read the boxes aloud. Have a multiplication chart, fraction strips, a 100 square and a ruler.")
L["learn_guide"] = gd(intro="In this lesson we will solve problems with 2 steps.",
                      point="A bar model shows what we know and what is hidden. The answer to step 1 goes into step 2.",
                      ell="Pre-teach 3 words: total, difference, bar model. Point to each bar and say “part” or “whole”.",
                      student="“First I find ___. Then I find ___.” Rehearse: choral, partner, alone.",
                      tier2="Give paper strips to build the bars. Cover step 2 until step 1 is done.")

PW = lambda whole, parts: {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts}
CM = lambda a, b, la, lb: {"k": "barmodel", "mode": "compare", "bars": [{"label": la, "value": a}, {"label": lb, "value": b}], "diff": "?"}
COL = lambda op, a, b: {"k": "column", "op": op, "a": a, "b": b}

finish(L, {
    "prereq": [
        N("In this problem we subtract 2,009 from 7,114.", "Column subtraction: ones first, exchange when needed. 5,105.",
          ["Line up ones under ones.", "Ones: 4 − 9: exchange 1 ten. 14 − 9 = 5.", "Tens: 0 − 0 = 0. Hundreds: 1 − 0 = 1.", "Thousands: 7 − 2 = 5."],
          "Frame: “I exchange 1 ___.”", "Use place value counters for the exchange.",
          "Writing 5,115 (9 − 4). Response: “The top number goes first. Exchange.”", tools=[COL("-", 7114, 2009)]),
        N("In this problem we find how many more Dana has.", "“How many more” is the difference: the gap between the bars. 45 − 30 = 15.",
          ["Look at the two bars.", "Find the gap.", "Subtract: 45 − 30 = 15."], "Frame: “Dana has ___ more.”", "Use cubes: 45 and 30, line them up.",
          "Adding: 75. Response: “How many more is the gap, not the total.”", tools=[CM(45, 30, "Dana", "Talal")]),
        N("In this problem we find the whole.", "Two parts make the whole: 150 + 130 = 280.",
          ["Find the parts: 150 and 130.", "Add: 280."], "Frame: “The whole is ___.”", "Point to each part, then the bracket.",
          "Subtracting: 20. Response: “Missing whole: add.”", tools=[PW("?", [150, 130])],
          stuck="Gate: if one-step bar problems are not secure, do the instructional assistant pre-teach first."),
    ],
    "ido": [
        N("In this problem we find the pages Eman reads altogether.", "Tuesday is hidden: 6 more than 38. The total needs Tuesday first.",
          ["Say: “First I find Tuesday.” 38 + 6 = 44.", "Say: “Then I find the total.” 38 + 44 = 82.", "Check: the question asks altogether: 82."],
          "Pre-teach “more than” with two cube towers. Frame: “First I find ___.”", "Build the bars with strips; cover the total until Tuesday is found.",
          "Adding 38 + 6 = 44 and stopping. Response: “Is 44 the answer to the question?”", tools=[CM(38, 44, "Monday", "Tuesday"), PW("?", [38, 44])],
          say="“What do we know? What is hidden?”", student="“First I find Tuesday. Then I find the total.”"),
        N("In this problem we find the museum visitors on both days.", "304 fewer: Tuesday's bar is shorter. Find Tuesday, then add both days.",
          ["Find Tuesday: 652 − 304 = 348.", "Add both days: 652 + 348 = 1,000.", "Check the question."],
          "Frame: “304 fewer means Tuesday is ___.”", "Shade the 304 gap on the bar.",
          "Adding 652 + 304. Response: “Is 304 the visitors on Tuesday?”", tools=[CM(652, 348, "Monday", "Tuesday"), COL("-", 652, 304)]),
        N("In this problem we check Faisal: 9,123 people at the match.", "2,009 is how many fewer children, not the children. Children: 5,105. Everyone: 12,219.",
          ["Find the children: 7,114 − 2,009 = 5,105.", "Add: 7,114 + 5,105 = 12,219.", "Faisal added the wrong numbers: No."],
          "Frame: “Faisal is not correct because ___.”", "Draw the shorter children bar first.",
          "Agreeing with Faisal. Response: “Draw the bars. Which bar is 2,009?”", tools=[CM(7114, 5105, "Adults", "Children"), COL("-", 7114, 2009)]),
    ],
    "wedo": [
        N("In this problem we find the difference between two numbers with a total of 2,900.", "The other number is hidden: 2,900 − 800 = 2,100. Then the difference: 1,300.",
          ["Find the other number: 2,900 − 800 = 2,100.", "Find the difference: 2,100 − 800 = 1,300."],
          "Frame: “The other number is ___.”", "Point to the known part, then the hidden part.",
          "Answering 2,100. Response: “The question asks for the difference.”", tools=[PW(2900, [800, "?"]), CM(2100, 800, "A", "B")]),
        N("In this problem we check if Mo can buy the phone.", "Find the money spent, then the money left, then compare with QR 479.",
          ["Spent: 349 + 199 = 548.", "Left: 1,000 − 548 = 452.", "452 is less than 479: No."],
          "Frame: “Mo has QR ___ left.”", "Use play QR notes.", "Subtracting only 349. Response: “Mo buys 2 things.”",
          tools=[PW(1000, [349, 199, "?"]), {"k": "coins", "bills": [100, 100, 100, 100, 50], "price": "QR 479"}]),
        N("In this problem we find how many more adults than children.", "The children are hidden: 15,600 − 9,050 = 6,550. Then compare: 2,500.",
          ["Children: 15,600 − 9,050 = 6,550.", "More adults: 9,050 − 6,550 = 2,500."], "Frame: “There are ___ children.”", "Cover step 2.",
          "Answering 6,550. Response: “Read the question again.”", tools=[PW(15600, [9050, "?"]), CM(9050, 6550, "Adults", "Children")]),
        N("In this problem we check Lulwa: 600 boys and 640 girls.", "600 + 640 = 1,240, not 1,200. Take off the extra 40, then split equally: 580 and 620.",
          ["Check: 600 + 640 = 1,240.", "1,200 − 40 = 1,160.", "1,160 ÷ 2 = 580 boys.", "Girls: 580 + 40 = 620."],
          "Frame: “It is false because ___.”", "Two equal strips plus one small strip of 40.",
          "Saying True. Response: “Add 600 + 640. Is it 1,200?”", tools=[CM(580, 620, "Boys", "Girls")]),
    ],
    "youdo": [
        N("In this problem we find the pages left.", "Pages read is hidden: 38 + 44 = 82. Then 123 − 82 = 41 left.",
          ["Add the pages read: 82.", "Subtract from 123: 41."], "Frame: “Sara reads ___ pages.”", "Label the bar parts.",
          "Answering 82. Response: “The question asks pages left.”", tell="“Find the pages read first.”", tools=[PW(123, [38, 44, "?"])]),
        N("In this problem we find the stickers altogether.", "Bilal is hidden: 250 + 75 = 325. Then 250 + 325 = 575.",
          ["Bilal: 250 + 75 = 325.", "Altogether: 250 + 325 = 575."], "Frame: “Bilal has ___.”", "Use the bars.",
          "Adding 250 + 75 only. Response: “Is that both children?”", tell="“75 more than Ali: find Bilal first.”", tools=[CM(250, 325, "Ali", "Bilal")]),
        N("In this problem we find the missing part, then the difference.", "900 − 350 = 550. Then 550 − 350 = 200.",
          ["Missing part: 900 − 350 = 550.", "Difference: 550 − 350 = 200."], "Frame: “The missing part is ___.”", "Point: part, part, whole.",
          "Adding 900 + 350. Response: “Missing part: subtract.”", tell="“Find the part first.”", tools=[PW(900, [350, "?"])]),
        N("In this problem we compare the money left for two families.", "Find each family's spending, then the money left, then compare: Family A has QR 60 more.",
          ["A spends 465 + 420 + 120 = 1,005. Left 795.", "B spends 550 + 380 + 135 = 1,065. Left 735.", "795 − 735 = 60."],
          "Pre-teach “bills”. Frame: “Family ___ has more left.”", "Do Family A first. Cover Family B.",
          "Comparing the spending. Response: “The question asks money left.”", tell="“Each family starts with QR 1,800.”",
          tools=[PW(1800, [465, 420, 120, "?"]), PW(1800, [550, 380, 135, "?"])]),
        N("In this problem we find how many more boys than girls.", "Boys are hidden: 1,450 − 638 = 812. Then 812 − 638 = 174.",
          ["Boys: 1,450 − 638 = 812.", "More boys: 812 − 638 = 174."], "Frame: “There are ___ boys.”", "Cover step 2.",
          "Answering 812. Response: “How many MORE?”", tell="“Find the boys first.”", tools=[PW(1450, [638, "?"]), CM(812, 638, "Boys", "Girls")]),
        N("In this problem we find the difference between two numbers.", "4,600 − 1,900 = 2,700. Then 2,700 − 1,900 = 800.",
          ["Other number: 2,700.", "Difference: 800."], "Frame: “The other number is ___.”", "Draw the bar yourself.",
          "Answering 2,700. Response: “The question asks for the difference.”", tell="“Draw a bar first.”", tools=[PW(4600, [1900, "?"])]),
        N("In this problem we find each person's stickers.", "Amir is 100 short of Wafa. Add the 100: 1,000 is 4 equal bars of 250.",
          ["Add 100: 900 + 100 = 1,000.", "4 equal bars: 1,000 ÷ 4 = 250.", "Wafa 250. Jassim 500. Amir 150."],
          "Frame: “Wafa has ___.”", "Use 4 equal strips and one gap of 100.",
          "Splitting 900 into 3. Response: “Jassim has 2 bars. Count all the bars.”", tell="“Wafa is 1 bar. Jassim is 2 bars.”",
          tools=[{"k": "barmodel", "mode": "equal", "groups": 4, "each": 250, "total": 1000}], reveals="Reasons with equal bars."),
        N("In this problem we find two numbers from the total and the difference.", "Take off the difference, then split equally: 2,642 and 3,842.",
          ["6,484 − 1,200 = 5,284.", "5,284 ÷ 2 = 2,642.", "2,642 + 1,200 = 3,842."],
          "Frame: “The numbers are ___ and ___.”", "Two strips, one longer by 1,200.",
          "Halving 6,484. Response: “Take off the extra first.”", tell="“Take off the difference first.”",
          tools=[CM(2642, 3842, "A", "B")], reveals="Uses the bar to work backward."),
    ],
    "exit": [
        N("In this problem we find Huda's laps altogether.", "Tuesday is hidden: 53. Then 98.", ["Tuesday: 45 + 8 = 53.", "Altogether: 45 + 53 = 98."],
          "Read it aloud once.", "Allow a bar sketch.", "Answering 53. Response: note who stops after step 1.",
          tools=[CM(45, 53, "Monday", "Tuesday")], reveals="Finds the hidden step, then the total."),
        N("In this problem we find the difference between two numbers.", "Hidden part 2,600. Difference 1,700.", ["3,500 − 900 = 2,600.", "2,600 − 900 = 1,700."],
          "Point to “difference”.", "No adult prompting.", "Answering 2,600. Response: note it; reteach the question check.",
          tools=[PW(3500, [900, "?"])], reveals="Hidden part, then the difference."),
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


STRIPS = "Cut paper strips for the bars. Write the numbers on them."
add_support(L, {
    "prereq": [
        SP(["Build 7,114 with place value counters.", "Take away 2,009: exchange 1 ten for 10 ones first.", "Count what is left: 5,105."], ["Draw a number line from 2,009 to 7,114.", "Jump +5,000 to 7,009, then +105 to 7,114: 5,105."],
           "“We exchange 1 ten for 10 ones. The amount does not change.”", [COL("-", 7114, 2009), {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 7114}]),
        SP(["Make a tower of 45 cubes and a tower of 30.", "Stand them side by side.", "Count the extra cubes on top: 15."], ["Draw 2 bars: 45 and 30.", "Shade the gap.", "45 − 30 = 15."],
           "“The difference is the gap between the bars.”", [CM(45, 30, "Dana", "Talal")]),
        SP(["Use a 150 strip and a 130 strip end to end.", "Measure the long strip: 280."], ["Draw 2 parts in one bar.", "Draw a bracket over both: the whole.", "150 + 130 = 280."],
           "“Part plus part makes the whole.”", [PW("?", [150, 130])]),
    ],
    "ido": [
        SP(["Cut a 38 strip for Monday.", "Cut a 38 strip and a 6 strip for Tuesday.", "Lay all the strips in one line: 82."], ["Draw the 2 bars.", "Write 44 next to Tuesday.", "Add both bars: 38 + 44 = 82."],
           "“We cannot add the days until we know Tuesday.”", [CM(38, 44, "Monday", "Tuesday"), PW("?", [38, 44])]),
        SP(["Cut a 652 strip for Monday.", "Fold off 304 for Tuesday: the rest is 348.", "Put both days together: 1,000."], ["Draw Monday's bar.", "Draw Tuesday's bar shorter by 304.", "652 − 304 = 348; 652 + 348 = 1,000."],
           "“Fewer means Tuesday's bar is shorter.”", [CM(652, 348, "Monday", "Tuesday"), COL("-", 652, 304)]),
        SP([STRIPS, "Make the children strip shorter than the adults strip by 2,009.", "Find the children: 5,105. Add both: 12,219."], ["Draw the adults bar: 7,114.", "Draw the children bar with a gap of 2,009.", "Compare 12,219 with Faisal's 9,123."],
           "“2,009 is the gap, not the children.”", [CM(7114, 5105, "Adults", "Children"), COL("+", 7114, 5105)]),
    ],
    "wedo": [
        SP(["Use a 2,900 strip.", "Mark off 800. The rest is 2,100.", "Lay the 800 strip on the 2,100 strip: the gap is 1,300."], ["Draw one bar of 2,900 with parts 800 and ?.", "Then draw 2 bars to compare: 2,100 and 800."],
           "“First the hidden number. Then the gap.”", [PW(2900, [800, "?"]), CM(2100, 800, "A", "B")]),
        SP(["Count out QR 1,000 in play notes.", "Pay QR 349 and QR 199.", "Count what is left: QR 452. Is it QR 479? No."], ["Draw a bar of 1,000: 349, 199, ?.", "Find the ? part: 452.", "Compare 452 and 479."],
           "“Find what is left. Then check if it is enough.”", [PW(1000, [349, 199, "?"]), {"k": "coins", "bills": [500, 200, 100, 100, 50, 50], "price": "QR 479"}]),
        SP([STRIPS, "Cut 15,600 into 9,050 and the rest: 6,550.", "Lay the 2 strips side by side: the gap is 2,500."], ["Draw the whole bar with 2 parts.", "Then the comparison bars.", "9,050 − 6,550 = 2,500."],
           "“We need the children before we can compare.”", [PW(15600, [9050, "?"]), CM(9050, 6550, "Adults", "Children")]),
        SP(["Make 2 equal strips and one small strip of 40.", "Take away the 40 from 1,200: 1,160.", "Share 1,160 into 2 equal strips: 580 each."], ["Draw boys and girls bars; girls 40 longer.", "Cover the 40: 2 equal bars make 1,160.", "Boys 580, girls 620."],
           "“Take away the extra first. Then the bars are equal.”", [CM(580, 620, "Boys", "Girls"), PW(1200, [580, 580, 40])]),
    ],
    "youdo": [
        SP(["Use 123 counters (or a 123 strip).", "Take away 38, then 44.", "Count what is left: 41."], ["Draw a bar of 123: 38, 44, ?.", "38 + 44 = 82; 123 − 82 = 41."], "“Find all the pages read, then the pages left.”", [PW(123, [38, 44, "?"])]),
        SP(["Cut a 250 strip for Ali.", "Cut a 250 strip and a 75 strip for Bilal.", "Lay all the strips in one line: 575."], ["Draw the 2 bars.", "Bilal = 325.", "250 + 325 = 575."], "“Find Bilal first.”", [CM(250, 325, "Ali", "Bilal"), PW("?", [250, 325])]),
        SP(["Use a 900 strip.", "Mark off 350: the rest is 550.", "Lay the 350 on the 550: the gap is 200."], ["Draw the bar: 350 and ? make 900.", "Then 2 bars: 550 and 350."], "“First the part, then the gap.”", [PW(900, [350, "?"]), CM(550, 350, "A", "B")]),
        SP(["Count out QR 1,800 in play notes for each family.", "Pay each family's 3 bills.", "Count what is left: 795 and 735."], ["Draw 2 bars of 1,800, one for each family.", "Write the 3 spent parts and the ? part.", "Compare the ? parts: 60."],
           "“Same start, different spending. Compare what is left.”", [PW(1800, [465, 420, 120, "?"]), PW(1800, [550, 380, 135, "?"])]),
        SP([STRIPS, "Cut 1,450 into 638 girls and the rest: 812 boys.", "Lay them side by side: the gap is 174."], ["Draw the whole bar: 638 and ?.", "Then 2 bars: 812 and 638.", "812 − 638 = 174."],
           "“Find the boys, then compare.”", [PW(1450, [638, "?"]), CM(812, 638, "Boys", "Girls")]),
        SP(["Use a 4,600 strip.", "Mark off 1,900: the rest is 2,700.", "Lay the 1,900 on the 2,700: the gap is 800."], ["Draw the bar: 1,900 and ? make 4,600.", "Then 2 bars: 2,700 and 1,900."], "“The other number first. Then the difference.”",
           [PW(4600, [1900, "?"]), CM(2700, 1900, "A", "B")]),
        SP(["Use 4 equal strips: 1 for Wafa, 2 for Jassim, 1 for Amir.", "Add the missing 100 to Amir: 900 + 100 = 1,000.", "Share 1,000 into 4 strips: 250 each."], ["Draw the 3 bars.", "Fill in Amir's gap of 100.", "Count the equal bars: 4. 1,000 ÷ 4 = 250."],
           "“When every bar is equal, we can share.”", [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 250, "total": 1000}]),
        SP(["Make 2 strips: one longer by 1,200.", "Cut the 1,200 off: 5,284 left in 2 equal strips.", "Each is 2,642; the long one is 3,842."], ["Draw 2 bars, one with an extra 1,200.", "6,484 − 1,200 = 5,284. 5,284 ÷ 2 = 2,642.", "2,642 + 1,200 = 3,842."],
           "“Take off the difference first. Then the 2 bars are equal.”", [CM(2642, 3842, "A", "B"), PW(6484, [2642, 2642, 1200])]),
    ],
    "exit": [
        SP(["Make a 45 cube tower and a 53 tower (45 + 8).", "Put them together: 98."], ["Draw Monday's bar and Tuesday's bar 8 longer.", "45 + 53 = 98."], "“Find Tuesday first.”", [CM(45, 53, "Monday", "Tuesday")]),
        SP(["Use a 3,500 strip.", "Mark off 900: the rest is 2,600.", "Lay the 900 on the 2,600: the gap is 1,700."], ["Draw the bar: 900 and ? make 3,500.", "Then compare 2,600 and 900."], "“Hidden number first. Then the difference.”",
           [PW(3500, [900, "?"]), CM(2600, 900, "A", "B")]),
    ],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 9 × 6.", steps=["Find the 9 column on the multiplication chart.", "Read down to 6: 54.", "Write 54."],
         point="9 × 6 is 9 groups of 6. 10 groups is 60; take 1 group away: 54.", ell="Frame: “9 times 6 is ___.”", tier2="Use an array of 9 rows of 6.",
         watch="Writing 56 or 45. Response: “10 × 6 = 60. Take away 6.”", tools=[{"k": "multchart", "col": 9, "hit": [6, 9]}],
         support=SP(["Make 9 rows of 6 counters.", "Count in 6s to 54."], ["Draw a 10 by 6 array.", "Cross out 1 row: 60 − 6 = 54."], "“9 sixes is 1 six less than 60.”", [{"k": "array", "rows": 9, "cols": 6, "showTotal": True}])),
    _gd0(intro="In this box we find 2/3 in sixths.", steps=["Show 2/3 on a fraction strip.", "Split each third into 2: sixths.", "Count the shaded sixths: 4."],
         point="Splitting each third into 2 equal parts makes sixths; the shaded amount stays the same, so 2/3 = 4/6.", ell="Frame: “2/3 is the same as ___ sixths.”", tier2="Lay a sixths strip under a thirds strip.",
         watch="Writing 3 or 5. Response: “Each third is 2 sixths. 2 thirds is…”", tools=[{"k": "fractionlines", "dens": [3, 6], "marks": ["2/3"]}, {"k": "fractionbar", "den": 6, "shaded": 4}],
         support=SP(["Lay a thirds fraction strip on a sixths strip.", "Cover 2 thirds.", "Count the sixths under it: 4."], ["Draw a bar in 3 parts, shade 2.", "Draw a line through each part: 6 parts, 4 shaded."],
                    "“Same amount, more, smaller parts.”", [{"k": "fractionbar", "den": 6, "shaded": 4}])),
    _gd0(intro="In this box we continue 25, 50, 75.", steps=["Find the jump: + 25.", "75 + 25 = 100.", "Write 100."],
         point="Each number is 25 more, like counting in quarters of 100.", ell="Frame: “The pattern adds ___.”", tier2="Count along a 0 to 100 number line in 25s.",
         watch="Writing 80 or 85. Response: “What is the jump each time?”", tools=[{"k": "numberline", "from": 0, "to": 100, "step": 25, "labels": "all", "jumps": [[0, 25, "+25"], [25, 50, "+25"], [50, 75, "+25"], [75, 100, "+25"]]}],
         support=SP(["Make towers of 25 cubes, one at a time.", "Count: 25, 50, 75, 100."], ["Draw a number line 0 to 100.", "Jump +25 four times."], "“Each jump is the same: 25.”",
                    [{"k": "numberline", "from": 0, "to": 100, "step": 25, "labels": "all", "marks": [100]}])),
    _gd0(intro="In this box we find the perimeter of a 6 cm by 4 cm rectangle.", steps=["Write all 4 sides: 6, 4, 6, 4.", "Add: 6 + 4 + 6 + 4 = 20.", "Write 20 cm."],
         point="Perimeter is the distance all the way around, so we add all 4 sides, not only the 2 we see labeled.", ell="Frame: “The perimeter is ___ cm.”", tier2="Walk a finger around the rectangle saying each side.",
         watch="Writing 10 (2 sides) or 24 (area). Response: “How many sides does it have?”", tools=[{"k": "grid", "cols": 8, "rows": 6}],
         support=SP(["Make the rectangle with 6 cm and 4 cm straws.", "Lay the straws in a line and measure: 20 cm."], ["Draw it on 1 cm grid paper.", "Count the edge lengths round: 20."], "“Go all the way around.”", [{"k": "grid", "cols": 8, "rows": 6}])),
]

# R7 (page cap: answer-sized boxes made the sheet longer; the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 9, "hit": [6, 9]}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 9}],
        [{"k": "fractionlines", "dens": [3, 6], "marks": ["2/3"]}, {"k": "fractionstrips", "dens": [1, 3, 6], "line": "2/3"}, {"k": "fractionbar", "den": 6, "shaded": 4}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 25, "labels": "all", "jumps": [[0, 25, "+25"], [25, 50, "+25"], [50, 75, "+25"], [75, 100, "+25"]]}, {"k": "hundred", "end": 100, "shade": [0, 25, 50, 75, 100], "window": [1, 100]}, {"k": "ruletable", "rule": "+ 25", "inputs": [0, 25, 50, 75], "outputs": [25, 50, 75, 100]}],
        [{"k": "grid", "cols": 8, "rows": 6}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "areatiles", "cols": 8, "rows": 6}],
    ],
    "prereq": [
        [{"k": "column", "op": "-", "a": 7114, "b": 2009}, {"k": "numberline", "from": 7000, "to": 8000, "step": 100, "labels": "ends", "marks": [7114]}, {"k": "base10", "a": 7114, "b": 2009, "op": "-"}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Dana", "value": 45}, {"label": "Talal", "value": 30}], "diff": "?"}, {"k": "barbuilder", "story": "Find the difference between 45 and 30.", "target": {"mode": "compare", "bars": [{"label": "Dana", "value": 45}, {"label": "Talal", "value": 30}], "diff": "?"}}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [150, 130]}, {"k": "barbuilder", "story": "Find the whole.", "target": {"mode": "partwhole", "whole": "?", "parts": [150, 130]}}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Monday", "value": 38}, {"label": "Tuesday", "value": 44}], "diff": "?"}, {"k": "barbuilder", "story": "Eman reads 38 pages on Monday. On Tuesday Eman reads 6 pages more. Find the pages Eman reads altogether.", "target": {"mode": "compare", "bars": [{"label": "Monday", "value": 38}, {"label": "Tuesday", "value": 44}], "diff": "?"}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Monday", "value": 652}, {"label": "Tuesday", "value": 348}], "diff": "?"}, {"k": "barbuilder", "story": "652 people visit the museum on Monday. On Tuesday 304 fewer people visit. Find the people on both days.", "target": {"mode": "compare", "bars": [{"label": "Monday", "value": 652}, {"label": "Tuesday", "value": 348}], "diff": "?"}}, {"k": "column", "op": "-", "a": 652, "b": 304}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Adults", "value": 7114}, {"label": "Children", "value": 5105}], "diff": "?"}, {"k": "barbuilder", "story": "There are 7,114 adults at a match. There are 2,009 fewer children than adults. Faisal says there are 9,123 people. Is Faisal correct?", "target": {"mode": "compare", "bars": [{"label": "Adults", "value": 7114}, {"label": "Children", "value": 5105}], "diff": "?"}}, {"k": "column", "op": "-", "a": 7114, "b": 2009}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "partwhole", "whole": 2900, "parts": [800, "?"]}, {"k": "barbuilder", "story": "Two numbers have a total of 2,900. One number is 800. Find the difference between the numbers.", "target": {"mode": "partwhole", "whole": 2900, "parts": [800, "?"]}}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 1000, "parts": [349, 199, "?"]}, {"k": "barbuilder", "story": "Mo has QR 1,000. Mo buys a TV for QR 349 and a game for QR 199. Can Mo buy a phone for QR 479?", "target": {"mode": "partwhole", "whole": 1000, "parts": [349, 199, "?"]}}, {"k": "coins", "bills": [100, 100, 100, 100, 50], "price": "QR 479"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 15600, "parts": [9050, "?"]}, {"k": "barbuilder", "story": "There are 15,600 people at a soccer match. 9,050 are adults. The rest are children. Find how many more adults than children.", "target": {"mode": "partwhole", "whole": 15600, "parts": [9050, "?"]}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Boys", "value": 580}, {"label": "Girls", "value": 620}], "diff": "?"}, {"k": "barbuilder", "story": "There are 1,200 students. There are 40 more girls than boys. Lulwa says 600 boys and 640 girls. True or false?", "target": {"mode": "compare", "bars": [{"label": "Boys", "value": 580}, {"label": "Girls", "value": 620}], "diff": "?"}}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "partwhole", "whole": 123, "parts": [38, 44, "?"]}, {"k": "barbuilder", "story": "A book has 123 pages. Sara reads 38 pages on Monday and 44 pages on Tuesday. Find the pages left.", "target": {"mode": "partwhole", "whole": 123, "parts": [38, 44, "?"]}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Ali", "value": 250}, {"label": "Bilal", "value": 325}], "diff": "?"}, {"k": "barbuilder", "story": "Ali has 250 stickers. Bilal has 75 more stickers than Ali. Find the stickers altogether.", "target": {"mode": "compare", "bars": [{"label": "Ali", "value": 250}, {"label": "Bilal", "value": 325}], "diff": "?"}}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 900, "parts": [350, "?"]}, {"k": "barbuilder", "story": "Find the missing part. Then find the difference between the parts.", "target": {"mode": "partwhole", "whole": 900, "parts": [350, "?"]}}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 1800, "parts": [465, 420, 120, "?"]}, {"k": "barbuilder", "story": "Each family has QR 1,800. Find which family has more money left. Find how much more.", "target": {"mode": "partwhole", "whole": 1800, "parts": [465, 420, 120, "?"]}}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 1450, "parts": [638, "?"]}, {"k": "barbuilder", "story": "A school has 1,450 students. 638 are girls. Find how many more boys than girls.", "target": {"mode": "partwhole", "whole": 1450, "parts": [638, "?"]}}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 4600, "parts": [1900, "?"]}, {"k": "barbuilder", "story": "Two numbers have a total of 4,600. One number is 1,900. Find the difference.", "target": {"mode": "partwhole", "whole": 4600, "parts": [1900, "?"]}}],
        [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 250, "total": 1000}, {"k": "barbuilder", "story": "Jassim has 2 times as many stickers as Wafa. Amir has 100 fewer than Wafa. They have 900 stickers altogether. Find each.", "target": {"mode": "equal", "groups": 4, "each": 250, "total": 1000}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "A", "value": 2642}, {"label": "B", "value": 3842}], "diff": "?"}, {"k": "barbuilder", "story": "Two numbers have a difference of 1,200 and a total of 6,484. Find the two numbers.", "target": {"mode": "compare", "bars": [{"label": "A", "value": 2642}, {"label": "B", "value": 3842}], "diff": "?"}}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Monday", "value": 45}, {"label": "Tuesday", "value": 53}], "diff": "?"}, {"k": "barbuilder", "story": "Huda runs 45 laps on Monday. On Tuesday Huda runs 8 laps more. Find the laps altogether.", "target": {"mode": "compare", "bars": [{"label": "Monday", "value": 45}, {"label": "Tuesday", "value": 53}], "diff": "?"}}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 3500, "parts": [900, "?"]}, {"k": "barbuilder", "story": "Two numbers have a total of 3,500. One number is 900. Find the difference between the numbers.", "target": {"mode": "partwhole", "whole": 3500, "parts": [900, "?"]}}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}),
        ([{"k": "fractionstrips", "dens": [1, 3, 6], "line": "2/3"}, {"k": "fractionbar", "den": 6, "shaded": 4}], {"k": "fractionbar", "den": 6, "shaded": 4}),
        ({"k": "numberline", "from": 0, "to": 100, "step": 25, "labels": "all", "marks": [100]}, {"k": "numberline", "from": 0, "to": 100, "step": 25, "labels": "all", "marks": [100]}),
        ({"k": "grid", "cols": 8, "rows": 6}, {"k": "grid", "cols": 8, "rows": 6}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 7114}, {"k": "numberline", "from": 7000, "to": 8000, "step": 100, "labels": "ends", "marks": [7114]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Dana", "value": 45}, {"label": "Talal", "value": 30}], "diff": "?"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Dana", "value": 45}, {"label": "Talal", "value": 30}], "diff": "?"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [150, 130]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [150, 130]}),
    ],
    "ido": [
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Monday", "value": 38}, {"label": "Tuesday", "value": 44}], "diff": "?"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Monday", "value": 38}, {"label": "Tuesday", "value": 44}], "diff": "?"}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Monday", "value": 652}, {"label": "Tuesday", "value": 348}], "diff": "?"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Monday", "value": 652}, {"label": "Tuesday", "value": 348}], "diff": "?"}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Adults", "value": 7114}, {"label": "Children", "value": 5105}], "diff": "?"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Adults", "value": 7114}, {"label": "Children", "value": 5105}], "diff": "?"}),
    ],
    "wedo": [
        ({"k": "barmodel", "mode": "partwhole", "whole": 2900, "parts": [800, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 2900, "parts": [800, "?"]}),
        ({"k": "coins", "bills": [500, 200, 100, 100, 50, 50], "price": "QR 479"}, {"k": "barmodel", "mode": "partwhole", "whole": 1000, "parts": [349, 199, "?"]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 15600, "parts": [9050, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 15600, "parts": [9050, "?"]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Boys", "value": 580}, {"label": "Girls", "value": 620}], "diff": "?"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Boys", "value": 580}, {"label": "Girls", "value": 620}], "diff": "?"}),
    ],
    "youdo": [
        ({"k": "barmodel", "mode": "partwhole", "whole": 123, "parts": [38, 44, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 123, "parts": [38, 44, "?"]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Ali", "value": 250}, {"label": "Bilal", "value": 325}], "diff": "?"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Ali", "value": 250}, {"label": "Bilal", "value": 325}], "diff": "?"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 900, "parts": [350, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 900, "parts": [350, "?"]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 1800, "parts": [465, 420, 120, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 1800, "parts": [465, 420, 120, "?"]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 1450, "parts": [638, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 1450, "parts": [638, "?"]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 4600, "parts": [1900, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 4600, "parts": [1900, "?"]}),
        ({"k": "barmodel", "mode": "equal", "groups": 4, "each": 250, "total": 1000}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 250, "total": 1000}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "A", "value": 2642}, {"label": "B", "value": 3842}], "diff": "?"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "A", "value": 2642}, {"label": "B", "value": 3842}], "diff": "?"}),
    ],
    "exit": [
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Monday", "value": 45}, {"label": "Tuesday", "value": 53}], "diff": "?"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Monday", "value": 45}, {"label": "Tuesday", "value": 53}], "diff": "?"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 3500, "parts": [900, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 3500, "parts": [900, "?"]}),
    ],
})
# ---- end best tools ----
