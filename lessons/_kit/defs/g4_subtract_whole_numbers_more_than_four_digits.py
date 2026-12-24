"""Grade 4 · Subtract whole numbers with more than four digits.
Sources: WRM Y5 Autumn Block 2 (Addition and subtraction) Step 3 teaching slides, worksheet, answers, true or false,
TA pre-teach and its Guide D teaching guide (Curriculum Hub). The column method for subtraction: line up the digits
by place value, start at the ones, and when the top digit is too small exchange 1 from the next place (also across a
0). Pictures are our own: column subtraction in headed place value columns (colpic from the add lesson), exchanges
shown with the top digit crossed out and its new value small above it. CCSS test item (4.NBT.B.4, NBT Q6):
4,214 − 2,539 in columns. Test formats: column subtraction, multiple choice, "circle all that apply", True / False
with "Explain", a multi-step word problem with a working grid, QR money. Year build yb74."""
from defs._yb74 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, cq, choices)
from defs.g4_add_whole_numbers_more_than_four_digits import colpic

COL = lambda a, b: {"k": "column", "op": "-", "a": a, "b": b, "mode": "steps"}
PVC = lambda d: {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": d}
S = lambda a, b, **k: colpic(a, b, op="−", **k)

WARM4 = [
    calc("56 ÷ 7 =", "8", "Division facts", "fluency"),
    calc("472 + 365 =", "837", "Add", "last week"),
    Wm(wq("Round 67,450 to the nearest 10,000.") + big("{B}"), "70,000", "Round 67,450 to the nearest 10,000.", "Rounding", "last month"),
    Wm(wq("How many minutes are in 2 hours?") + big("{B} minutes"), "120", "2 hours = ___ minutes", "Time", "last term"),
]

L = dict(
    id="G4_Subtract_whole_numbers_more_than_four_digits", warm_h=30, check_h=46,
    tools=["column", "pvchart", "barmodel", "grid"],
    grade="Grade 4",
    title="Subtract whole numbers with more than four digits",
    ican="I can subtract numbers with more than 4 digits in columns.",
    ccss="4.NBT.B.4",
    wrm="WRM Year 5 · Autumn Block 2 · Step 3",
    prereq=[
        calc("5,841 − 1,920 =", "3,921", "Column subtraction", "check"),
        dict(q=wq("Complete.") + big("1 thousand =") + big("{B} hundreds"), a="10", slide="1 thousand = ___ hundreds"),
        dict(q=wq("Circle the ten thousands digit in 47,382.") + choices(["4", "7", "3"]), a="4", slide="Which digit is in the ten thousands place in 47,382?"),
    ],
    intro=dict(
        vocab=[("difference", "the answer when you subtract"), ("exchange", "swap 1 of a place for 10 of the next place"),
               ("column", "one place value line you subtract down")],
        svg=S(31534, 3274, answer=True, blanks=False, ex=True, cw=50, rh=56, fs=36),
        rule="Line up the digits by place value. Start with the ones. Top digit too small? Exchange 1 from the next column.",
        stem="There are not enough ___, so I exchange 1 ___ for 10 ___.",
    ),
    ido=[
        dict(prompt="Find 36,582 − 13,201. Start with the ones.", svg=S(36582, 13201), a="23,381 (no exchange)",
             notes="2 − 1 = 1, 8 − 0 = 8, 5 − 2 = 3, 6 − 3 = 3, 3 − 1 = 2. 23,381."),
        dict(prompt="Find 31,534 − 3,274. Line up the ones first.", svg=S(31534, 3274), a="28,260",
             notes="4 − 4 = 0. 3 − 7: exchange 1 hundred for 10 tens, 13 − 7 = 6. 4 − 2 = 2. 1 − 3: exchange 1 ten thousand, 11 − 3 = 8. 2. 28,260."),
        dict(prompt="Find 30,723 − 4,516. There is a 0. Exchange across it.", svg=S(30723, 4516), a="26,207",
             notes="3 − 6: exchange 1 ten, 13 − 6 = 7. 1 − 1 = 0. 7 − 5 = 2. 0 − 4: no thousands, so exchange 1 ten thousand for 10 thousands, 10 − 4 = 6. 2. 26,207."),
    ],
    wedo=[
        dict(prompt="Subtract. Use the columns.", svg=S(4214, 2539), a="1,675"),
        dict(prompt="Amir says 68,945 − 34,758 = 34,213. Circle True or False. Explain.",
             work=TF + fr("The difference is {B}"), a="False. Amir took the smaller digit from the larger. 68,945 − 34,758 = 34,187."),
        dict(prompt="A family has QR 22,658. They spend QR 3,600 on a holiday. How much money is left?", svg=S(22658, 3600),
             work=fr("QR {B}"), a="QR 19,058"),
        dict(prompt="Find 10,000 − 6,727. Circle the answer.", work=mc(["3,273", "4,273", "3,383", "4,383"]), a="a) 3,273"),
    ],
    youdo=[
        dict(stars=1, prompt="Subtract. Use the columns.", svg=S(57315, 22104), a="35,211"),
        dict(stars=1, prompt="Subtract. Is there an exchange?", svg=S(46832, 19024), a="27,808. Yes: exchange in the ones and in the thousands."),
        cq("Subtract.", "34,520 − 679 =", "33,841", stars=1),
        dict(stars=2, prompt="Subtract. Use the columns.", svg=S(245630, 128415), a="117,215"),
        dict(stars=2, prompt="Circle all the differences that are less than 20,000.",
             work=mc(["45,000 − 26,000", "63,200 − 41,100", "30,000 − 10,500", "52,800 − 31,900"]), a="a) 19,000 and c) 19,500"),
        dict(stars=2, prompt="Plane A flies 14,825 km. Plane B flies 9,968 km. How much farther does plane A fly?",
             work=fr("{B} km"), a="4,857", multistep=True),
        dict(stars=3, prompt="Talal scores 55,890 points. Jassim scores 36,475 fewer points than Talal. 1. Find Jassim's score. 2. Find the total score.",
             work=frs("Jassim: {B}", "Total: {B}"), a="Jassim: 19,415; total: 75,305", multistep=True),
        dict(stars=3, prompt="Reem says 45,541 − 25,865 = 20,324. Circle True or False. Explain.", svg=S(45541, 25865),
             work=TF + fr("The difference is {B}"), a="False. Reem took the smaller digit from the larger. 45,541 − 25,865 = 19,676."),
    ],
    exit=[
        dict(wide=True, prompt="Subtract. Use the columns.", svg=S(52413, 18265), a="34,148"),
        cq("Subtract. Use the column method.", "10,000 − 3,456 =", "6,544", wide=True),
    ],
)
L["student_intro"] = "In this lesson we will subtract numbers with more than 4 digits. We line up the columns and exchange when the top digit is too small."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, the column method for box 2, a number line in 10,000s for box 3 and a clock for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 2 · Step 3 · Subtract whole numbers with more than four digits"
L["guide_url"] = "https://drive.google.com/file/d/1m2crr29kf5PDZXZwUyXCiIUM0b6LMubZ/view"
L["guide"] = guide(
    one="We subtract numbers with more than 4 digits with the column method: line up by place value, start at the ones, and exchange when the top digit is too small.",
    dnm="always top digit subtract bottom digit. If the top digit is too small, exchange 1 from the next column (across a 0 too). Never take the smaller from the larger.",
    model="A place value chart with counters (TTh to O) beside the column method; the exchange shown on the chart and in the digits at the same time.",
    avoid="“Take the small number from the big one” in each column; digits not lined up; skipping the exchange across a 0. Say “exchange”, not “borrow”.",
    strands=["division facts (fluency)", "add (last week)", "rounding (last month)", "time (last term)"],
    checks=["5,841 − 1,920 = 3,921.", "1 thousand = 10 hundreds.", "The ten thousands digit in 47,382 is 4."],
    gate="if 4-digit column subtraction (5,841 − 1,920) is not secure, stop. Run the instructional assistant pre-teach with place value counters first.",
    vocab=[("difference", "the answer when you subtract"), ("exchange", "swap 1 of a place for 10 of the next place"),
           ("column", "one place value line you subtract down")],
    words=["“Line up the columns: ones under ones.”", "“Is the top digit big enough? Do we need to exchange?”",
           "“Exchange 1 ten for 10 ones.”", "“Show me the same move on the chart and in the numbers.”"],
    routine="Line up, start at the ones, ask “top big enough?”, exchange if not, subtract, move left.",
    route=["Line up the digits with headings.", "Start at the ones.", "Ask “Is the top digit big enough?”",
           "If not: cross out the next digit, write 1 less, put 10 more in this column.", "Subtract the column.",
           "Across a 0: go to the next column that is not 0, then exchange down."],
    ido_watch=["<b>Smaller from larger:</b> “Is the top big enough? If not, exchange.”", "<b>Stuck at a 0:</b> “There are no thousands. Exchange 1 ten thousand first.”"],
    talk="Partner A asks “Is the top digit big enough?” for each column. Partner B does the exchange on the chart and in the digits.",
    wedo_watch=["<b>Agrees with Amir:</b> “5 − 8: is the top digit big enough?”", "<b>Picks 4,273:</b> “Add it back to 6,727. Do you get 10,000?”"],
    stuck="Forced choice: “3 tens subtract 7 tens: exchange, yes or no?” Then move 1 counter on the chart.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Word problems have a grid to work on.",
    skip="Protect: line up, top subtract bottom, one clean exchange. Leave the points problem (★★★) until the method is secure.",
    exits=["52,413 − 18,265 = 34,148.", "10,000 − 3,456 = 6,544 (exchange across the zeros)."],
    show="Show Amir's working. “Which is wrong, and why? Fix it.”",
    stems="“___ ones subtract ___ ones is equal to ___.” “There are not enough ___, so I exchange 1 ___ for 10 ___.” “1 thousand equals 10 hundreds.”",
    support="Place value chart and counters, squared paper, the column method tool, a bar model.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: difference, exchange and column.",
                      point="We subtract each column, top subtract bottom. 3 tens subtract 7 tens: not enough, so we exchange 1 hundred for 10 tens. The value stays the same.",
                      ell="Point to the crossed digit: “exchange”. Point to the answer: “difference”. Students echo.",
                      student="“There are not enough tens, so I exchange 1 hundred for 10 tens.” Choral, partner, alone.",
                      tier2="Place value chart and counters: break 1 hundred counter into 10 tens, then take away.",
                      watch="Students who take 3 from 7. Response: “Top subtract bottom. Is the top big enough?”")

attach(L, {
    "prereq": [
        N("In this problem we subtract 4-digit numbers.", "Ones 1 − 0 = 1. Tens 4 − 2 = 2. Hundreds 8 − 9: exchange 1 thousand, 18 − 9 = 9. 4 − 1 = 3. 3,921.",
          ["Ones: 1.", "Tens: 2.", "Hundreds: exchange, 9.", "Thousands: 3."], "Frame: “There are not enough hundreds, so I exchange.”",
          "Place value counters.", "Writing 4,121 (9 − 8). Response: “Top subtract bottom.”", tools=[COL(5841, 1920)]),
        N("In this problem we exchange thousands.", "1 thousand counter swaps for 10 hundred counters: the same value.", ["Take 1 thousand.", "Swap for 10 hundreds."],
          "Frame: “1 thousand = 10 hundreds.”", "Counters: break 1 thousand into 10 hundreds.", "Writing 100. Response: “How many hundred counters?”",
          tools=[PVC(1000)]),
        N("In this problem we find the ten thousands digit.", "47,382 has 5 digits. Count from the ones: O, T, H, Th, TTh. The 4 is in the ten thousands.",
          ["Label the columns.", "Find TTh.", "Circle 4."], "Frame: “The ten thousands digit is ___.”", "Place value chart with labels.",
          "Circling 7. Response: “7 is in the thousands. Count again from the ones.”", tools=[PVC(47382)]),
    ],
    "ido": [
        N("In this problem we subtract with no exchange.", "Every top digit is big enough, so we subtract each column: 23,381.",
          ["Line up.", "Ones: 1.", "Tens: 8.", "Hundreds: 3.", "Thousands: 3.", "Ten thousands: 2."],
          "Frame: “___ ones subtract ___ ones is equal to ___.”", "Counters on the chart beside the columns.",
          "Starting on the left. Response: “Start with the smallest column.”", say="“Start with the smallest place value column.”",
          tools=[COL(36582, 13201)]),
        N("In this problem we subtract with exchanges.", "3 tens − 7 tens: exchange 1 hundred for 10 tens, 13 − 7 = 6. 1 thousand − 3: exchange 1 ten thousand, 11 − 3 = 8. 28,260.",
          ["Line up the ones.", "Ones: 0.", "Tens: exchange, 6.", "Hundreds: 2.", "Thousands: exchange, 8.", "Ten thousands: 2."],
          "Frame: “There are not enough tens, so I exchange 1 hundred for 10 tens.”", "Do each exchange on the chart.",
          "7 − 3 = 4 in the tens. Response: “Top subtract bottom. Is 3 big enough?”", tools=[COL(31534, 3274)]),
        N("In this problem we exchange across a 0.", "0 thousands − 4: there are no thousands, so exchange 1 ten thousand for 10 thousands. 10 − 4 = 6. 26,207.",
          ["Ones: exchange, 7.", "Tens: 0.", "Hundreds: 2.", "Thousands: exchange from the ten thousands, 6.", "Ten thousands: 2."],
          "Frame: “There are no thousands, so I exchange 1 ten thousand.”", "Counters: break the ten thousand.",
          "Writing 4 in the thousands. Response: “0 − 4: is the top big enough?”", tools=[COL(30723, 4516)]),
    ],
    "wedo": [
        N("In this problem we subtract 2,539 from 4,214.", "4 − 9: exchange, 14 − 9 = 5. 0 − 3: exchange, 10 − 3 = 7. 1 − 5: exchange, 11 − 5 = 6. 3 − 2 = 1. 1,675.",
          ["Ones: exchange, 5.", "Tens: exchange, 7.", "Hundreds: exchange, 6.", "Thousands: 1."], "Frame: “There are not enough ___, so I exchange.”",
          "Counters for each exchange.", "Writing 2,325 (smaller from larger). Response: “Top subtract bottom.”", tools=[COL(4214, 2539)]),
        N("In this problem we check Amir's answer.", "Amir did 8 − 5 in the ones. 5 − 8 needs an exchange. 68,945 − 34,758 = 34,187.",
          ["Ones: 5 − 8, exchange.", "Work it out: 34,187.", "Circle False."], "Frame: “Amir is wrong because ___.”", "Counters for the ones.",
          "Circling True. Response: “Which number is on top in the ones?”", tools=[COL(68945, 34758)]),
        N("In this problem we find the money left.", "Spend means take away: QR 22,658 − QR 3,600 = QR 19,058.", ["Line up the ones.", "Thousands: exchange.", "QR 19,058."],
          "Point to “left”. Frame: “They have QR ___ left.”", "Bar model: whole 22,658, part 3,600.",
          "Lining up 3,600 on the left. Response: “Ones under ones.”", tools=[{"k": "barmodel", "mode": "partwhole", "whole": 22658, "parts": [3600, "?"]}]),
        N("In this problem we subtract from 10,000.", "Count on from 6,727: + 3 = 6,730, + 70 = 6,800, + 200 = 7,000, + 3,000 = 10,000. 3,273.",
          ["Count on, or exchange across the zeros.", "3,273.", "Check: 6,727 + 3,273 = 10,000."], "Frame: “10,000 − 6,727 = ___.”",
          "Number line with jumps.", "Picking 4,273. Response: “Add it back. Do you get 10,000?”", tools=[COL(10000, 6727)]),
    ],
    "youdo": [
        N("In this problem we subtract with no exchange.", "Every top digit is big enough: 35,211.", ["Ones.", "Tens.", "Hundreds.", "Thousands.", "Ten thousands."],
          "Frame: “___ ones subtract ___ ones is equal to ___.”", "Cover all but 1 column.", "Starting on the left. Response: “Start at the ones.”",
          tell="“Start with the ones.”", tools=[COL(57315, 22104)]),
        N("In this problem we subtract with exchanges.", "2 − 4: exchange, 12 − 4 = 8. 2 − 2 = 0. 8 − 0 = 8. 6 − 9: exchange, 16 − 9 = 7. 3 − 1 = 2. 27,808.",
          ["Ones: exchange.", "Tens, hundreds.", "Thousands: exchange.", "Ten thousands."], "Frame: “There are not enough ___, so I exchange.”",
          "Counters for each exchange.", "Writing 4 in the ones (4 − 2). Response: “Top subtract bottom.”", tell="“Is the top digit big enough?”",
          tools=[COL(46832, 19024)]),
        N("In this problem we line up and subtract.", "679 has 3 digits: its 6 goes under the 5 hundreds. 34,520 − 679 = 33,841.",
          ["Write in columns, ones under ones.", "Subtract with exchanges.", "33,841."], "Frame: “34,520 − 679 = ___.”", "Grid paper: 1 digit per square.",
          "Lining up the left digits. Response: “Ones under ones.”", tell="“Line up the ones first.”", tools=[COL(34520, 679)]),
        N("In this problem we subtract 6-digit numbers.", "0 − 5: exchange, 5. 2 − 1 = 1. 6 − 4 = 2. 5 − 8: exchange, 7. 3 − 2 = 1. 2 − 1 = 1. 117,215.",
          ["Ones: exchange.", "Tens, hundreds.", "Thousands: exchange.", "Finish."], "Frame: “I exchange ___ times.”",
          "Write each exchange small.", "Forgetting the 1 less after an exchange. Response: “You took 1 from here. Cross it out.”",
          tell="“Cross out and write 1 less when you exchange.”", tools=[COL(245630, 128415)]),
        N("In this problem we circle all differences under 20,000.", "a) 19,000 and c) 19,500 are less. b) 22,100 and d) 20,900 are not.",
          ["Subtract each one.", "Compare with 20,000.", "Circle all that are less."], "Frame: “___ is less than 20,000.”",
          "Place value chart for 20,000.", "Circling only 1. Response: “Check every one.”", tell="“Check every difference.”"),
        N("In this problem we find how much farther.", "Farther means find the difference: 14,825 − 9,968 = 4,857 km.", ["Line up the ones.", "Subtract with exchanges.", "4,857 km."],
          "Point to “farther”. Frame: “Plane A flies ___ km farther.”", "Bar model: compare 2 bars.", "Adding. Response: “How much farther means find the difference.”",
          tell="“How much farther: subtract.”", tools=[COL(14825, 9968)]),
        N("In this problem we use 2 steps.", "Step 1: fewer means subtract: 55,890 − 36,475 = 19,415. Step 2: total means add: 55,890 + 19,415 = 75,305.",
          ["Subtract to find Jassim.", "Add to find the total.", "Check both."], "Frame: “Jassim scores ___. The total is ___.”",
          "Bar model: 2 bars, Jassim's is shorter.", "Using 36,475 as Jassim's score. Response: “36,475 is how many fewer, not Jassim's score.”",
          tell="“2 steps: subtract, then add.”", tools=[COL(55890, 36475)], reveals="Plans a multi-step problem."),
        N("In this problem we check Reem's answer.", "Reem did 5 − 1 in the ones. 1 − 5 needs an exchange. 45,541 − 25,865 = 19,676.",
          ["Ones: 1 − 5, exchange.", "Work it out: 19,676.", "Circle False."], "Frame: “Reem is wrong because ___.”", "Counters for each exchange.",
          "Circling True. Response: “Top subtract bottom. Which digit is on top?”", tell="“Top subtract bottom in every column.”",
          reveals="Spots smaller-from-larger."),
    ],
    "exit": [
        N("In this problem we subtract 18,265 from 52,413.", "Exchanges in the ones, tens and thousands. 34,148.", ["Line up.", "Subtract with exchanges.", "34,148."],
          "Read the question aloud.", "Read aloud; no prompting.", "Smaller from larger. Note it.", reveals="Line up and exchange."),
        N("In this problem we subtract from 10,000.", "Exchange across the zeros, or count on from 3,456. 6,544.", ["Exchange or count on.", "6,544."],
          "Read the question aloud.", "Read aloud.", "Writing 7,456 or 7,654. Note it.", reveals="Exchange across 0."),
    ],
})


# ---------- QA qw5 b07 (27 Nov): tools pre-loaded, Visual / concrete support cards, warm-up teacher wording ----------
from lessons import _gd as _gd0


def _qa(p, tools, concrete, visual, say, ideas=None):
    """this problem's pre-loaded tools first in its note, then the Visual / concrete support card."""
    import re as _re
    g = _re.sub(r'^<div class="gtools"[^>]*></div>', '', str(p.get("guide", "")))
    p["guide"] = _gd0(tools=tools) + g + _gd0(support=dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools))


def _f(n):
    return f"{n:,}"


def _sub(a, b, ex=True):
    """support for a − b in columns: place value counters and a counting-on number line, its own numbers."""
    d = a - b
    return ([COL(a, b), PVC(_f(a))],
            [f"Make {_f(a)} with place value counters.", "Take away " + _f(b) + ", ones first.",
             "Not enough in a column? Exchange 1 counter from the next column for 10." if ex else "Every column has enough: no exchange.",
             f"Count what is left: {_f(d)}."],
            [f"Draw a bar: whole {_f(a)}, one part {_f(b)}.", "The other part is the difference.", f"Check: {_f(b)} + {_f(d)} = {_f(a)}."],
            "“Top subtract bottom in every column. If the top is too small, we exchange. The value stays the same.”")


def _bar(whole, part, ans):
    return {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": [part, "?"], "answer": ans}


_SUP = {
    "prereq": [
        _sub(5841, 1920),
        ([PVC("1,000"), {"k": "bundles", "tens": 10, "ones": 0}],
         ["Take 1 thousand counter.", "Exchange it for hundred counters.", "Count them: 10 hundreds."],
         ["Draw a thousand cube as 10 flats.", "Count the flats: 10.", "1 thousand = 10 hundreds."],
         "“1 thousand is the same as 10 hundreds. We exchange, the value stays the same.”"),
        ([PVC("47,382")],
         ["Make 47,382 on a place value chart.", "Read the column names from the ones: O, T, H, Th, TTh.", "The TTh column has 4 counters."],
         ["Write 47,382 in a labeled chart.", "Point to TTh.", "Circle the 4."],
         "“The ten thousands place is the 5th place from the ones.”"),
    ],
    "ido": [_sub(36582, 13201, ex=False), _sub(31534, 3274), 
            ([COL(30723, 4516), PVC("30,723")],
             ["Make 30,723 with counters.", "Ones: exchange 1 ten for 10 ones.", "Thousands: there are none. Exchange 1 ten thousand for 10 thousands.", "Take away 4,516. Count: 26,207."],
             ["Draw 30,723 in a chart.", "Draw an arrow for each exchange.", "Check: 4,516 + 26,207 = 30,723."],
             "“There are no thousands, so we exchange 1 ten thousand for 10 thousands.”")],
    "wedo": [_sub(4214, 2539),
             ([COL(68945, 34758), PVC("68,945")],
              ["Make 68,945 with counters.", "Ones: 5 − 8? Exchange 1 ten for 10 ones: 15 − 8 = 7.", "Finish the columns: 34,187.", "Amir got 34,213: he took 5 from 8."],
              ["Write both numbers in columns.", "Circle each column where the top is too small.", "Exchange there. Compare with Amir."],
              "“Top subtract bottom. Amir took the smaller digit from the bigger one.”"),
             ([_bar(22658, 3600, 19058), COL(22658, 3600)],
              ["Make QR 22,658 with place value counters.", "Take away QR 3,600: exchange 1 ten thousand for 10 thousands.", "Count: QR 19,058."],
              ["Draw a bar: whole 22,658, part 3,600.", "The other part is what is left.", "22,658 − 3,600 = 19,058."],
              "“Spend means take away. Line up the ones: 3,600 has 4 digits.”"),
             ([COL(10000, 6727), {"k": "numberline", "from": 6700, "to": 10000, "step": 100, "labels": [6727, 7000, 10000], "open": True,
                                  "jumps": [[6727, 6730, "+ 3"], [6730, 6800, "+ 70"], [6800, 7000, "+ 200"], [7000, 10000, "+ 3,000"]]}],
              ["Make 10,000 with 1 ten thousand counter.", "Exchange down: 9 thousands, 9 hundreds, 9 tens, 10 ones.", "Take away 6,727: 3,273."],
              ["Draw an open number line from 6,727 to 10,000.", "Jump + 3, + 70, + 200, + 3,000.", "Add the jumps: 3,273."],
              "“We can count on from 6,727 to 10,000. The jumps make the difference.”")],
    "youdo": [_sub(57315, 22104, ex=False), _sub(46832, 19024), _sub(34520, 679), _sub(245630, 128415),
              ([COL(45000, 26000), COL(30000, 10500), PVC("20,000")],
               ["Work out each difference with counters or columns.", "a) 19,000, b) 22,100, c) 19,500, d) 20,900.", "Keep the ones less than 20,000."],
               ["Draw a number line 18,000 to 23,000.", "Mark each difference.", "Circle the ones left of 20,000."],
               "“Work out every difference, then compare with 20,000.”"),
              ([{"k": "barmodel", "mode": "compare", "bars": [{"label": "Plane A", "value": 14825}, {"label": "Plane B", "value": 9968}], "diff": "?", "unit": "km"}, COL(14825, 9968)],
               ["Lay 2 strips: plane A long, plane B shorter.", "The extra part of A is how much farther.", "14,825 − 9,968 = 4,857 km."],
               ["Draw 2 bars, one above the other.", "Mark the difference.", "Subtract: 4,857 km."],
               "“Farther: find the difference between the 2 distances.”"),
              ([{"k": "barmodel", "mode": "compare", "bars": [{"label": "Talal", "value": 55890}, {"label": "Jassim", "value": 19415}], "diff": 36475}, COL(55890, 36475)],
               ["Talal: 55,890 counters as a strip.", "Jassim has 36,475 fewer: take that much off: 19,415.", "Put both strips end to end: 75,305."],
               ["Draw Talal's bar and a shorter bar for Jassim.", "Label the difference 36,475.", "Jassim = 55,890 − 36,475. Total = 55,890 + 19,415."],
               "“Fewer means subtract to find Jassim. Total means add.”"),
              ([COL(45541, 25865), PVC("45,541")],
               ["Make 45,541 with counters.", "Ones: 1 − 5? Exchange 1 ten: 11 − 5 = 6.", "Exchange in each column that is too small: 19,676.", "Reem took the smaller digit from the bigger."],
               ["Write both numbers in columns.", "Circle each column where the top is too small.", "Exchange there. Compare with Reem."],
               "“Top subtract bottom, every column. Reem did not exchange.”")],
    "exit": [_sub(52413, 18265),
             ([COL(10000, 3456), {"k": "numberline", "from": 3400, "to": 10000, "step": 100, "labels": [3456, 3500, 4000, 10000], "open": True,
                                  "jumps": [[3456, 3460, "+ 4"], [3460, 3500, "+ 40"], [3500, 4000, "+ 500"], [4000, 10000, "+ 6,000"]]}],
              ["Make 10,000 with 1 ten thousand counter.", "Exchange down: 9 thousands, 9 hundreds, 9 tens, 10 ones.", "Take away 3,456: 6,544."],
              ["Draw an open number line from 3,456 to 10,000.", "Jump + 4, + 40, + 500, + 6,000.", "Add the jumps: 6,544."],
              "“The zeros cannot give, so we exchange from the ten thousand.”")],
}
for _k, _rows in _SUP.items():
    for _p_, (_t, _c, _v, _s) in zip(L[_k], _rows):
        _qa(_p_, _t, _c, _v, _s)

L["warm4_guides"] = [
    _gd0(intro="In this box we recall a division fact.", steps=["Read 56 ÷ 7.", "Think: 7 × ___ = 56.", "Write 8."],
         point="Division is the inverse of multiplication: 7 × 8 = 56, so 56 ÷ 7 = 8.",
         ell="Frame: “56 divided by 7 is ___.”", tier2="Multiplication chart: column 7, down to 56.",
         watch="Writing 9 or 49. Response: “7 times what is 56?”", tools=[{"k": "multchart", "col": 7, "hit": [8, 7]}],
         support=dict(concrete=["Take 56 counters.", "Make groups of 7.", "Count the groups: 8."],
                      visual=["Draw a bar of 56 in parts of 7.", "Count in 7s: 7, 14, ... 56.", "8 parts."],
                      say="“How many 7s make 56?”", tools=[{"k": "equalgroups", "groups": 8, "each": 7, "total": 56}])),
    _gd0(intro="In this box we add with the column method.", steps=["Ones: 2 + 5 = 7.", "Tens: 7 + 6 = 13. Exchange 10 tens for 1 hundred.", "Hundreds: 4 + 3 + 1 = 8. Answer 837."],
         point="Add each place. 10 tens make 1 hundred, so we exchange.",
         ell="Frame: “472 plus 365 is ___.”", tier2="Grid paper with place value headings.",
         watch="Writing 7,137 (no exchange). Response: “13 tens. Exchange 10 tens for 1 hundred.”",
         tools=[{"k": "column", "op": "+", "a": "472", "b": "365"}],
         support=dict(concrete=["Make 472 and 365 with base 10.", "Put the ones, tens, hundreds together.", "Exchange 10 tens for 1 hundred: 837."],
                      visual=["Draw a number line from 472.", "Jump + 300 to 772, + 60 to 832, + 5 to 837.", "Write 837."],
                      say="“13 tens is 1 hundred and 3 tens.”", tools=[{"k": "pvchart", "digits": 472, "cols": ["H", "T", "O"]}])),
    _gd0(intro="In this box we round to the nearest 10,000.", steps=["67,450 is between 60,000 and 70,000.", "Look at the thousands: 7.", "5 or more: round up to 70,000."],
         point="67,450 is past the halfway point 65,000, so it is closer to 70,000.",
         ell="Frame: “67,450 rounds to ___.”", tier2="Number line 60,000 to 70,000.",
         watch="Writing 60,000 or 67,000. Response: “Which ten thousand is closer?”",
         tools=[{"k": "numberline", "from": 60000, "to": 70000, "step": 1000, "labels": [60000, 65000, 70000], "marks": [67450]}],
         support=dict(concrete=["Make 67,450 with place value counters.", "Look at the thousands: 7 counters.", "7 is 5 or more: round up."],
                      visual=["Draw a number line 60,000 to 70,000.", "Mark 65,000 halfway.", "Mark 67,450: closer to 70,000."],
                      say="“67,450 is closer to 70,000 than to 60,000.”",
                      tools=[{"k": "numberline", "from": 60000, "to": 70000, "step": 1000, "labels": [60000, 65000, 70000], "marks": [67450]}])),
    _gd0(intro="In this box we change hours to minutes.", steps=["1 hour = 60 minutes.", "2 hours = 60 + 60.", "Write 120."],
         point="Every hour is 60 minutes, so 2 hours is 2 lots of 60.",
         ell="Frame: “2 hours = ___ minutes.”", tier2="Clock: move the minute hand around 2 times.",
         watch="Writing 100 or 200. Response: “An hour is 60 minutes, not 100.”", tools=[{"k": "convert", "pair": "h-min", "rows": [1, 2]}],
         support=dict(concrete=["Set a clock to 1:00.", "Turn the minute hand all the way around 2 times: 60, 120.", "It is 3:00: 120 minutes later."],
                      visual=["Draw a time line 1:00 to 3:00.", "Draw 2 jumps of 60 minutes.", "60 + 60 = 120."],
                      say="“1 hour is 60 minutes. 2 hours is 120 minutes.”", tools=[{"k": "clock", "time": "1:00", "to": "3:00"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]):   # render_site.py reads each warm-up box's note from warm4[i]["guide"]
    _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "hit": [8, 7]}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}, {"k": "equalgroups", "groups": 8, "each": 7, "total": 56}],
        [{"k": "column", "op": "+", "a": "472", "b": "365"}, {"k": "base10", "a": 472, "b": 365, "op": "+"}, {"k": "pvchart", "digits": 472, "cols": ["H", "T", "O"]}],
        [{"k": "numberline", "from": 60000, "to": 70000, "step": 1000, "labels": [60000, 65000, 70000], "marks": [67450]}, {"k": "pvchart", "digits": 67450}],
        [{"k": "convert", "pair": "h-min", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "h"}, "bottom": {"from": 0, "to": 120, "step": 60, "label": "min"}}, {"k": "ratiotable", "rows": ["h", "min"], "pairs": [[1, 60], [2, 120]]}],
    ],
    "prereq": [
        [{"k": "column", "op": "-", "a": 5841, "b": 1920, "mode": "steps"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "5,841"}, {"k": "barmodel", "mode": "partwhole", "whole": 5841, "parts": [1920, "?"], "answer": 3921}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "1,000"}, {"k": "numberline", "from": 1000, "to": 2000, "step": 100, "labels": "ends", "marks": [1000]}, {"k": "arrowcards", "n": 1000, "split": True}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "47,382"}, {"k": "numberline", "from": 40000, "to": 50000, "step": 1000, "labels": "ends", "marks": [47382]}, {"k": "arrowcards", "n": 47382, "split": True}],
    ],
    "ido": [
        [{"k": "column", "op": "-", "a": 36582, "b": 13201, "mode": "steps"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "36,582"}, {"k": "barmodel", "mode": "partwhole", "whole": 36582, "parts": [13201, "?"], "answer": 23381}],
        [{"k": "column", "op": "-", "a": 31534, "b": 3274, "mode": "steps"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "31,534"}, {"k": "barmodel", "mode": "partwhole", "whole": 31534, "parts": [3274, "?"], "answer": 28260}],
        [{"k": "column", "op": "-", "a": 30723, "b": 4516, "mode": "steps"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "30,723"}, {"k": "barmodel", "mode": "partwhole", "whole": 30723, "parts": [4516, "?"], "answer": 26207}],
    ],
    "wedo": [
        [{"k": "column", "op": "-", "a": 4214, "b": 2539, "mode": "steps"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "4,214"}, {"k": "barmodel", "mode": "partwhole", "whole": 4214, "parts": [2539, "?"], "answer": 1675}],
        [{"k": "column", "op": "-", "a": 68945, "b": 34758, "mode": "steps"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "68,945"}, {"k": "barmodel", "mode": "partwhole", "whole": 68945, "parts": [34758, "?"], "answer": 34187}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 22658, "parts": [3600, "?"], "answer": 19058}, {"k": "pvchart", "digits": "22658"}, {"k": "barbuilder", "story": "A family has QR 22,658. They spend QR 3,600 on a holiday. How much money is left?", "target": {"mode": "partwhole", "whole": 22658, "parts": [3600, "?"], "answer": 19058}}],
        [{"k": "column", "op": "-", "a": 10000, "b": 6727, "mode": "steps"}, {"k": "pvchart", "digits": "10000"}, {"k": "barmodel", "mode": "partwhole", "whole": 10000, "parts": [6727, "?"], "answer": 3273}],
    ],
    "youdo": [
        [{"k": "column", "op": "-", "a": 57315, "b": 22104, "mode": "steps"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "57,315"}, {"k": "barmodel", "mode": "partwhole", "whole": 57315, "parts": [22104, "?"], "answer": 35211}],
        [{"k": "column", "op": "-", "a": 46832, "b": 19024, "mode": "steps"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "46,832"}, {"k": "barmodel", "mode": "partwhole", "whole": 46832, "parts": [19024, "?"], "answer": 27808}],
        [{"k": "column", "op": "-", "a": 34520, "b": 679, "mode": "steps"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "34,520"}, {"k": "barmodel", "mode": "partwhole", "whole": 34520, "parts": [679, "?"], "answer": 33841}],
        [{"k": "column", "op": "-", "a": 245630, "b": 128415, "mode": "steps"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "245,630"}, {"k": "barmodel", "mode": "partwhole", "whole": 245630, "parts": [128415, "?"], "answer": 117215}],
        [{"k": "column", "op": "-", "a": 45000, "b": 26000, "mode": "steps"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "20,000"}, {"k": "barmodel", "mode": "partwhole", "whole": 45000, "parts": [26000, "?"], "answer": 19000}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Plane A", "value": 14825}, {"label": "Plane B", "value": 9968}], "diff": "?", "unit": "km"}, {"k": "pvchart", "digits": "14825"}, {"k": "barbuilder", "story": "Plane A flies 14,825 km. Plane B flies 9,968 km. How much farther does plane A fly?", "target": {"mode": "compare", "bars": [{"label": "Plane A", "value": 14825}, {"label": "Plane B", "value": 9968}], "diff": "?", "unit": "km"}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Talal", "value": 55890}, {"label": "Jassim", "value": 19415}], "diff": 36475}, {"k": "pvchart", "digits": "55890"}, {"k": "barbuilder", "story": "Talal scores 55,890 points. Jassim scores 36,475 fewer points than Talal. 1. Find Jassim's score. 2. Find the total score.", "target": {"mode": "compare", "bars": [{"label": "Talal", "value": 55890}, {"label": "Jassim", "value": 19415}], "diff": 36475}}],
        [{"k": "column", "op": "-", "a": 45541, "b": 25865, "mode": "steps"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "45,541"}, {"k": "barmodel", "mode": "partwhole", "whole": 45541, "parts": [25865, "?"], "answer": 19676}],
    ],
    "exit": [
        [{"k": "column", "op": "-", "a": 52413, "b": 18265, "mode": "steps"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "52,413"}, {"k": "barmodel", "mode": "partwhole", "whole": 52413, "parts": [18265, "?"], "answer": 34148}],
        [{"k": "column", "op": "-", "a": 10000, "b": 3456, "mode": "steps"}, {"k": "pvchart", "digits": "10000"}, {"k": "barmodel", "mode": "partwhole", "whole": 10000, "parts": [3456, "?"], "answer": 6544}],
    ],
})
_sst(L, {
    "warm": [
        ([{"k": "sharemat", "total": 56, "groups": 7, "mode": "share", "answer": 8}, {"k": "equalgroups", "groups": 8, "each": 7, "total": 56}], {"k": "barmodel", "mode": "share", "total": 56, "groups": 7, "each": "?", "answer": 8}),
        ([{"k": "base10", "a": 472, "b": 365, "op": "+"}, {"k": "pvchart", "digits": 472, "cols": ["H", "T", "O"]}], {"k": "numberline", "from": 472, "to": 837, "open": True, "jumps": [[472, 837, "+365"]]}),
        ({"k": "pvchart", "digits": 67450}, {"k": "numberline", "from": 60000, "to": 70000, "step": 1000, "labels": [60000, 65000, 70000], "marks": [67450]}),
        ({"k": "clock", "time": "1:00", "to": "3:00"}, [{"k": "timeline", "start": "1:00", "end": "3:00", "ticks": 5}, {"k": "clock", "time": "1:00", "to": "3:00"}]),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "5,841"}, {"k": "barmodel", "mode": "partwhole", "whole": 5841, "parts": [1920, "?"], "answer": 3921}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "1,000"}, {"k": "bundles", "tens": 10, "ones": 0}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "47,382"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "47,382"}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "36,582"}, {"k": "barmodel", "mode": "partwhole", "whole": 36582, "parts": [13201, "?"], "answer": 23381}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "31,534"}, {"k": "barmodel", "mode": "partwhole", "whole": 31534, "parts": [3274, "?"], "answer": 28260}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "30,723"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "30,723"}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "4,214"}, {"k": "barmodel", "mode": "partwhole", "whole": 4214, "parts": [2539, "?"], "answer": 1675}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "68,945"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "68,945"}),
        ({"k": "pvchart", "digits": "22658"}, {"k": "barmodel", "mode": "partwhole", "whole": 22658, "parts": [3600, "?"], "answer": 19058}),
        ({"k": "pvchart", "digits": "10000"}, {"k": "numberline", "from": 6700, "to": 10000, "step": 100, "labels": [6727, 7000, 10000], "open": True, "jumps": [[6727, 6730, "+ 3"], [6730, 6800, "+ 70"], [6800, 7000, "+ 200"], [7000, 10000, "+ 3,000"]]}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "57,315"}, {"k": "barmodel", "mode": "partwhole", "whole": 57315, "parts": [22104, "?"], "answer": 35211}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "46,832"}, {"k": "barmodel", "mode": "partwhole", "whole": 46832, "parts": [19024, "?"], "answer": 27808}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "34,520"}, {"k": "barmodel", "mode": "partwhole", "whole": 34520, "parts": [679, "?"], "answer": 33841}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "245,630"}, {"k": "barmodel", "mode": "partwhole", "whole": 245630, "parts": [128415, "?"], "answer": 117215}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "20,000"}, {"k": "numberline", "from": 20000, "to": 30000, "step": 1000, "labels": "ends", "marks": [20000]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Plane A", "value": 14825}, {"label": "Plane B", "value": 9968}], "diff": "?", "unit": "km"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Plane A", "value": 14825}, {"label": "Plane B", "value": 9968}], "diff": "?", "unit": "km"}),
        ({"k": "pvchart", "digits": "55890"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Talal", "value": 55890}, {"label": "Jassim", "value": 19415}], "diff": 36475}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "45,541"}, {"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "45,541"}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "52,413"}, {"k": "barmodel", "mode": "partwhole", "whole": 52413, "parts": [18265, "?"], "answer": 34148}),
        ({"k": "pvchart", "digits": "10000"}, {"k": "numberline", "from": 3400, "to": 10000, "step": 100, "labels": [3456, 3500, 4000, 10000], "open": True, "jumps": [[3456, 3460, "+ 4"], [3460, 3500, "+ 40"], [3500, 4000, "+ 500"], [4000, 10000, "+ 6,000"]]}),
    ],
})
# ---- end best tools ----
