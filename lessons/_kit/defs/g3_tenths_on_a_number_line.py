"""Grade 3 · Tenths on a number line.
Sources: WRM Y4 Spring Block 4 (Decimals A) Step 4 teaching slides, worksheet, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). Between 2 whole numbers a number line splits into equal intervals, usually 10 tenths, so each mark is
0.1 more: 0.1, 0.2 ... 0.9, then 1 (never 0.10); the same jumps work from any whole (4.1, 4.2 ...). Find the start,
the end and the size of 1 interval before labeling: some lines count in 0.2 or 0.3. Then place a number using the
midpoint. Pictures are our own number lines. Test formats practiced: multiple choice, "circle all that apply", True /
False with "Explain", and the CCSS test item "mark and label points on a 0 to 1 number line". Year build yb67."""
from defs._yb67 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, hops, W)

NL = lambda a, b, s=0.1, **k: dict({"k": "numberline", "from": a, "to": b, "step": s}, **k)
DG = lambda n: {"k": "decimalgrid", "grid": 10, "shaded": n}

WARM4 = [
    calc("7 × 8 =", "56", "Multiplication facts", "fluency"),
    Wm(wq("2 ones and 3 tenths. Write the number.") + fr("{B}"), "2.3", "Write 2 ones and 3 tenths as a decimal.", "Tenths", "last week"),
    Wm(wq("Complete.") + fr("1 hour = {B} minutes"), "60", "How many minutes in 1 hour?", "Time", "last month"),
    dict(q='<p class="big">504 − 238</p>', a="266", slide="504 − 238 = ___ (column method)", strand="Subtract 3-digit numbers", when="last term", calc=True),
]

L = dict(
    id="G3_Tenths_on_a_number_line", warm_h=30, check_h=46,
    tools=["numberline", "decimalgrid", "pvchart"],
    grade="Grade 3",
    title="Tenths on a number line",
    ican="I can count in tenths on a number line. I find what each interval is worth.",
    ccss="3.NF.A.2, 4.NF.C.6",
    wrm="WRM Year 4 · Spring Block 4 · Step 4",
    prereq=[
        dict(q=wq("Count in tenths: 0.6, 0.7, 0.8. What comes next? Circle it.") + mc(["0.9", "0.10", "1.8"]), a="a) 0.9", slide="Count in tenths: 0.6, 0.7, 0.8, ___"),
        dict(q=wq("What comes after 0.9? Circle it.") + mc(["0.10", "1", "1.9"]), a="b) 1", slide="What comes after 0.9?"),
        dict(q=wq("Write as a decimal.") + fr("3/10 = {B}"), a="0.3", slide="3 tenths as a decimal"),
    ],
    intro=dict(
        vocab=[("interval", "1 equal jump between 2 marks"), ("tenths", "1 whole split into 10 equal parts"),
               ("number line", "numbers in order on a line, with equal jumps")],
        svg=hops(0, 1, 0.1),
        rule="Find the start and the end. Count the intervals. Each interval is worth the same. Count on in that amount.",
        stem="The start is ___. The end is ___. The line counts up in ___.",
    ),
    ido=[
        dict(wide=True, prompt="Complete the number line.", svg=hops(0, 1, 0.1, boxes=[0.3, 0.6, 0.8]), a="0.3; 0.6; 0.8",
             notes="Start 0, end 1, 10 equal intervals. Each interval is 1 tenth: 0.1, 0.2, 0.3 ... After 0.9 comes 1."),
        dict(wide=True, prompt="Complete the number line.", svg=hops(4, 5, 0.1, boxes=[4.3, 4.7]), a="4.3; 4.7",
             notes="Same jumps, new start. 4 to 5 in tenths: 4.1, 4.2, 4.3 ... The whole number stays 4 until we reach 5."),
        dict(wide=True, prompt="Find what each interval is worth. Then write the number at the arrow.", svg=hops(0, 1, 0.2, label_list=[0, 1], arrows=[(0.6, None)]),
             work=fr("Each interval is {B}."), a="0.2; 0.6",
             notes="0 to 1 has only 5 intervals. 10 tenths shared into 5 jumps: 2 tenths each. Count 0.2, 0.4, 0.6."),
    ],
    wedo=[
        dict(wide=True, prompt="Write the number at the arrow.", svg=hops(2, 3, 0.1, label_list=[2, 3], arrows=[(2.4, "")]), work=fr("{B}"), a="2.4"),
        dict(wide=True, prompt="Complete the number line.", svg=hops(1.5, 2.5, 0.1, boxes=[1.9, 2, 2.1]), a="1.9; 2; 2.1"),
        dict(prompt="Nouf says: “After 1.9 comes 1.10.” Circle True or False. Explain.", work=TF + fr("After 1.9 comes {B}."),
             a="False. 10 tenths make 1 whole, so after 1.9 comes 2."),
        dict(prompt="A number line goes from 0 to 1 in 5 equal intervals. What is each interval worth? Circle it.",
             work=mc(["0.1", "0.2", "0.5", "5"]), a="b) 0.2"),
    ],
    youdo=[
        dict(wide=True, stars=1, prompt="Complete the number line.", svg=hops(0, 1, 0.1, boxes=[0.2, 0.5, 0.9]), a="0.2; 0.5; 0.9"),
        dict(wide=True, stars=1, prompt="Write the number at the arrow.", svg=hops(0, 1, 0.1, label_list=[0, 0.5, 1], arrows=[(0.7, "")]), work=fr("{B}"), a="0.7"),
        dict(wide=True, stars=1, prompt="Complete the number line.", svg=hops(6, 7, 0.1, boxes=[6.4, 6.8]), a="6.4; 6.8"),
        dict(stars=2, prompt="Find what each interval is worth. Then write the number at the arrow.",
             svg=hops(0, 1.5, 0.3, label_list=[0, 1.5], arrows=[(0.9, None)]), work=fr("Each interval is {B}."), a="0.3; 0.9"),
        dict(stars=2, prompt="Circle all the numbers between 2 and 3.", work=choices(["2.5", "3.2", "2.9", "1.3"]), a="2.5 and 2.9"),
        dict(wide=True, stars=2, prompt="Draw an arrow to show 1.6.", svg=W(hops(1, 2, 0.1, label_list=[1, 2])), work="", a="An arrow on the 6th mark after 1."),
        dict(stars=3, prompt="The red mark is the midpoint. Write the number at the arrow.",
             svg=hops(2, 3, 0.1, label_list=[2, 3], arrows=[(2.5, "")], mark=[2.5]), work=fr("{B}"), a="2.5 (halfway between 2 and 3)"),
        dict(stars=3, wide=True, prompt="Mark and label each point: A is 0.4. B is 0.9. C is 0.1.", svg=W(hops(0, 1, 0.1, label_list=[0, 1], w=760)),
             work="", a="A on the 4th mark, B on the 9th mark, C on the 1st mark."),
    ],
    exit=[
        dict(wide=True, prompt="Complete the number line.", svg=hops(1, 2, 0.1, boxes=[1.3, 1.4, 1.5]), a="1.3; 1.4; 1.5"),
        dict(wide=True, prompt="The line goes from 4 to 5 in 5 equal intervals. Find what each interval is worth. Then complete the box.",
             svg=hops(4, 5, 0.2, label_list=[4, 5], boxes=[4.4]), work=fr("Each interval is {B}."), a="0.2; 4.4"),
    ],
)
L["student_intro"] = "In this lesson we will count in tenths on a number line. We find what each interval is worth."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a place value chart for box 2, a clock for box 3 and base ten for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 4 · Step 4 · Tenths on a number line"
L["guide_url"] = "https://drive.google.com/file/d/1gr0rr0XuqRIbZyL7xKSYYN-fosihFdPo/view"
L["guide"] = guide(
    one="Between 2 whole numbers a number line splits into equal intervals of tenths, so each mark is 1 tenth more than the last: “The start is ___, the end is ___, the line counts up in ___.”",
    dnm="after 1.9 comes 2, never 1.10 (10 tenths make 1 whole). Check the interval before labeling: it is not always 0.1.",
    model="A 0 to 1 number line in tenths, then lines between other wholes (4 to 5); a ruler (1 mm is 0.1 cm) as a second line.",
    avoid="Hundredths; negative numbers; labeling before checking the interval size.",
    strands=["multiplication facts (fluency)", "tenths (last week)", "time (last month)", "subtract 3-digit numbers (last term)"],
    checks=["0.6, 0.7, 0.8, 0.9.", "After 0.9 comes 1.", "3 tenths = 0.3."],
    gate="if counting 0.1 to 1 (and back) is not fluent, count it together on a 0 to 1 line first: cover a number, “which is missing? How do you know?”",
    vocab=[("interval", "1 equal jump between 2 marks"), ("tenths", "1 whole split into 10 equal parts"),
           ("number line", "numbers in order on a line, with equal jumps")],
    words=["“What is the start? What is the end?”", "“How many intervals? What is each jump worth?”",
           "“Where is the midpoint? Which side does the number go?”", "“What comes after 1.9?”"],
    routine="Read the start and the end. Count the intervals (jumps, not marks). Find 1 interval. Count on. Label. Check the end.",
    route=["Count in tenths: 0.1 to 1, as fractions and decimals.", "Label a 0 to 1 line in tenths.", "Past 1: 10 tenths make 1, then 1.1, 1.2.",
           "Lines between other wholes (4 to 5).", "Find the interval from the labels: 0.2, 0.3.", "Place a number using the midpoint."],
    ido_watch=["<b>Writes 0.10 after 0.9:</b> “10 tenths make 1 whole. After 0.9 comes 1.”", "<b>Counts the marks, not the jumps:</b> “Count the jumps between 0 and 1.”"],
    talk="Partner A says the start, the end and the interval. Partner B counts on and labels. Swap.",
    wedo_watch=["<b>Writes 1.10 after 1.9:</b> “What do 10 tenths make?”", "<b>Circles 0.1 for 5 intervals:</b> “10 tenths in 5 jumps: how many each?”"],
    stuck="Give a 0 to 1 line in tenths to lay above the problem; count each jump with a finger.",
    indep="Check every student's first ★ problem within 2 minutes. Read each question aloud.",
    skip="Protect: label and read tenths on a 0.1 line. Leave lines in 0.2 and 0.3 (★★ 4) and the midpoint (★★★ 7) until 0.1 lines are secure.",
    exits=["1.3, 1.4, 1.5 (counts in tenths from 1).", "0.2 each; 4.4 (finds the interval first)."],
    show="Show a 4 to 5 line in tenths with 1 mark blank. “What is the start, the end, the interval? What is the missing number?”",
    stems="“The start is ___. The end is ___.” “The line counts up in ___.” “Each interval is worth ___.” “The missing number is ___ because ___.”",
    support="A 0 to 1 number line strip in tenths, a ruler in cm and mm, a 10-part decimal grid, place value counters.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: interval, tenths and number line.",
                      point="0 to 1 is split into 10 equal intervals, so each one is 1 tenth. Every mark is 0.1 more than the last, and 10 tenths make 1 whole: that is why the end is 1, not 0.10.",
                      ell="Slide a finger along 1 interval: “interval”. Count the jumps together: “1 tenth, 2 tenths ...”. Students echo.",
                      student="“The start is 0. The end is 1. The line counts up in tenths.” Choral, partner, alone.",
                      tier2="Fold a paper strip into 10 equal parts and label each fold 0.1, 0.2 ...",
                      watch="Students who count the marks (11) instead of the jumps (10). Response: “Count the jumps.”")

attach(L, {
    "prereq": [
        N("In this problem we count in tenths.", "Each step is 1 tenth more: 0.9.", ["0.6, 0.7, 0.8, 0.9."], "Choral count in tenths.",
          "Place value counters: add 1 tenth each time.", "Circling 0.10. Response: “After 8 tenths comes 9 tenths.”", tools=[NL(0, 1)]),
        N("In this problem we find what comes after 0.9.", "10 tenths make 1 whole, so after 0.9 comes 1.", ["0.9 + 0.1 = 1.", "Circle b)."],
          "Frame: “10 tenths make 1 whole.”", "Decimal grid: fill the 10th column.", "Circling 0.10. Response: “What do 10 tenths make?”", tools=[DG(9)]),
        N("In this problem we write a fraction as a decimal.", "3 tenths is 0.3: 0 ones and 3 tenths.", ["3 tenths.", "Write 0.3."],
          "Frame: “3 tenths is 0.3.”", "Place value chart: 3 in the tenths.", "Writing 3.0 or 0.03. Response: “3 tenths goes in the tenths place.”",
          tools=[{"k": "pvchart", "cols": ["O", "t"], "digits": "0.3"}]),
    ],
    "ido": [
        N("In this problem we label a 0 to 1 line.", "10 equal jumps from 0 to 1: each is 0.1. Count 0.1, 0.2, 0.3 ... to fill the boxes.",
          ["Start 0, end 1.", "Count the jumps: 10.", "Each is 0.1: count on."], "Frame: “The line counts up in tenths.”",
          "Finger jump along the line.", "Writing 0.6 in the 0.3 box (counted marks wrong). Response: “Count from 0 again.”",
          say="“What is the start? What is the end?”", tools=[NL(0, 1)]),
        N("In this problem the line starts at 4.", "The same 10 jumps, starting at 4: 4.1, 4.2, 4.3 ... 4.9, then 5.", ["Start 4, end 5.", "Count 4.1, 4.2, 4.3.", "4.7."],
          "Frame: “4 and 3 tenths is 4.3.”", "Lay the 0 to 1 strip on top: 4 + 0.3.", "Writing 0.3 (dropped the 4). Response: “We started at 4.”",
          tools=[NL(4, 5)]),
        N("In this problem the interval is not 0.1.", "0 to 1 has 5 jumps. 10 tenths shared into 5: 2 tenths each. 0.2, 0.4, 0.6.",
          ["Count the jumps: 5.", "10 tenths ÷ 5 = 2 tenths.", "Count 0.2, 0.4, 0.6."], "Frame: “Each interval is 0.2.”",
          "Fold a 10-tenths strip in 5.", "Writing 0.3 (counted in 0.1). Response: “Is each jump 0.1 or 0.2?”", tools=[NL(0, 1, 0.2)]),
    ],
    "wedo": [
        N("In this problem we read an arrow.", "2 to 3 in tenths. The arrow is 4 jumps after 2: 2.4.", ["Each jump is 0.1.", "Count 2.1, 2.2, 2.3, 2.4."],
          "Frame: “The arrow points to ___.”", "Finger jumps from 2.", "Writing 0.4. Response: “We started at 2.”", tools=[NL(2, 3)]),
        N("In this problem we cross a whole number.", "1.9, then 10 tenths make 2, then 2.1.", ["1.8, 1.9.", "Then 2.", "Then 2.1."],
          "Frame: “After 1.9 comes 2.”", "Decimal grid: 19 tenths, add 1.", "Writing 1.10. Response: “10 tenths make 1 whole.”", tools=[NL(1.5, 2.5)]),
        N("In this problem we check Nouf's idea.", "1.9 + 0.1 = 2, because 10 tenths make a whole. 1.10 is not the next number.",
          ["1.9 and 1 more tenth.", "10 tenths = 1 whole: 2.", "Circle False."], "Frame: “After 1.9 comes 2.”",
          "Count on the number line.", "Circling True. Response: “What do 10 tenths make?”"),
        N("In this problem we find the interval.", "10 tenths in 5 equal jumps: 2 tenths each, 0.2.", ["10 ÷ 5 = 2.", "2 tenths: 0.2.", "Circle b)."],
          "Frame: “Each interval is 0.2.”", "Draw 0 to 1 with 5 jumps.", "Circling 5. Response: “5 is the number of jumps.”", tools=[NL(0, 1, 0.2)]),
    ],
    "youdo": [
        N("In this problem we label a 0 to 1 line.", "Each jump is 0.1: 0.2, 0.5, 0.9.", ["1. Start 0, end 1.", "2. Each jump 0.1.", "3. Count to each box."],
          "Frame: “The line counts up in tenths.”", "Finger jumps.", "Writing 0.10 before 1. Response: “10 tenths make 1.”",
          tell="“Count the jumps from 0.”", tools=[NL(0, 1)]),
        N("In this problem we read an arrow.", "The arrow is 2 jumps after 0.5: 0.7.", ["1. Find 0.5.", "2. Count on 0.6, 0.7.", "3. 0.7."],
          "Frame: “The arrow points to ___.”", "Count from 0 with a finger.", "Writing 0.6. Response: “Count again from 0.5.”",
          tell="“Start from the nearest number.”", tools=[NL(0, 1)]),
        N("In this problem the line starts at 6.", "6.1, 6.2, 6.3, 6.4 ... 6.8.", ["1. Start 6.", "2. Count in tenths.", "3. 6.4 and 6.8."],
          "Frame: “6 and 4 tenths is 6.4.”", "Lay the 0 to 1 strip on top.", "Writing 0.4. Response: “The line starts at 6.”",
          tell="“Keep the whole number.”", tools=[NL(6, 7)]),
        N("In this problem the interval is 0.3.", "0 to 1.5 in 5 jumps. 15 tenths ÷ 5 = 3 tenths each. Count 0.3, 0.6, 0.9.",
          ["1. Count the jumps: 5.", "2. 15 tenths ÷ 5 = 3 tenths.", "3. 0.3, 0.6, 0.9."], "Frame: “Each interval is 0.3.”",
          "Count in 3s: 3, 6, 9, then say tenths.", "Writing 0.3 (counted 1 jump). Response: “Count the jumps to the arrow.”",
          tell="“Find the interval first.”", tools=[NL(0, 1.5, 0.3)]),
        N("In this problem we circle all between 2 and 3.", "2.5 and 2.9 have 2 ones, so they are between 2 and 3. 3.2 and 1.3 are not.",
          ["1. Look at the ones digit.", "2. 2 ones: between 2 and 3.", "3. Circle 2 numbers."], "Frame: “2.5 is between 2 and 3.”",
          "Find each on a 1 to 4 line.", "Circling 3.2. Response: “Is 3.2 more than 3?”", tell="“There may be more than 1.”", tools=[NL(1, 4)]),
        N("In this problem we draw an arrow.", "1.6 is 6 jumps after 1.", ["1. Start at 1.", "2. Count 6 jumps.", "3. Draw the arrow."],
          "Frame: “1.6 is 6 tenths after 1.”", "Finger jumps.", "Arrow on the 5th or 7th mark. Response: “Count the jumps, not the marks.”",
          tell="“Count jumps from 1.”", tools=[NL(1, 2)]),
        N("In this problem we use the midpoint.", "The red mark is halfway: 5 jumps from 2. 2.5.", ["1. Halfway between 2 and 3.", "2. 5 tenths after 2.", "3. 2.5."],
          "Frame: “Halfway between 2 and 3 is 2.5.”", "Fold the 2 to 3 strip in half.", "Writing 2.05 or 2.2. Response: “How many jumps to the middle?”",
          tell="“Halfway is 5 tenths.”", tools=[NL(2, 3)], reveals="Uses the midpoint."),
        N("In this problem we mark and label points.", "Each jump is 0.1. A is 4 jumps, B is 9 jumps, C is 1 jump from 0.",
          ["1. Each jump is 0.1.", "2. Count to 0.4, 0.9, 0.1.", "3. Mark and write the letters."], "Frame: “A is 0.4: 4 jumps from 0.”",
          "Write all the tenths in pencil first.", "B at 0.8 (counted marks). Response: “Count jumps from 0.”",
          tell="“Count jumps from 0 for each letter.”", tools=[NL(0, 1)], reveals="Places tenths on a 0 to 1 line."),
    ],
    "exit": [
        N("In this problem we label tenths from 1.", "1.1, 1.2, 1.3, 1.4, 1.5.", ["Count in tenths from 1."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 0.3, 0.4, 0.5. Note it.", reveals="Counts in tenths from a whole."),
        N("In this problem we find the interval.", "10 tenths in 5 jumps: 0.2. 2nd mark: 4.4.", ["0.2 each.", "4.2, 4.4."], "Read the question aloud.",
          "Read aloud.", "Writing 4.2 (in 0.1s). Note it.", reveals="Finds the interval before labeling."),
    ],
})

# ---------- 27 Nov gap fix: warm-up box notes, a support card and tools on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wsub, PV, DG, NL, CLK  # noqa: E402


def NLD(a, b, step=0.1, marks=()):
    return NL(a, b, step, decimals=1, labels="ends", marks=list(marks))


def line(a, b, marks, step=0.1, extra=None):
    """support card: complete or read a number line from a to b counting in step."""
    st = "tenths" if step == 0.1 else f"steps of {step}"
    return S([f"Make a floor line from {a} to {b}. Put a sticky note at each mark.", f"Count on in {st} from {a}, one step for each mark.", "Write the number on each note: " + ", ".join(str(m) for m in marks) + "."],
             [f"Draw the line. Write {a} and {b} at the ends.", f"Count the intervals. Each one is {step}."], "“Count the jumps, not the marks.”", [NLD(a, b, step, marks)], extra)


def size(a, b, n, marks, extra=None):
    st = round((b - a) / n, 1); tot = round((b - a) * 10)
    return S([f"Make a floor line from {a} to {b} with {n} equal steps.", f"{n} steps cover {tot} tenths: each step is {st}.", "Count on in " + str(st) + "s: " + ", ".join(f"{round(a + st * k, 1):g}" for k in range(1, n + 1)) + "."],
             [f"Draw the line. Draw {n} jumps.", f"Split {tot} tenths into {n} equal jumps: {tot // n} tenths each."], "“Find what each interval is worth first.”", [NLD(a, b, st, marks)], extra)


done(L, warm=[
    wmul(7, 8),
    W("In this box we write 2 ones and 3 tenths.", ["Write 2 in the ones.", "Write 3 in the tenths.", "2.3."],
      "The point goes between the ones and the tenths.", "Frame: “2 ones and 3 tenths is ___.”", "Put 2 one counters and 3 tenth counters in a chart.",
      "Writing 23 or 0.23. Response: “Where does the point go?”", [PV("2.3", ["O", "t"])],
      S(["Put 2 one counters and 3 tenth counters in an O t chart.", "Read: 2.3."], ["Draw the chart. Write 2 and 3.", "Put the point after the ones."], "“Ones, point, tenths.”", [PV("2.3", ["O", "t"])])),
    W("In this box we find the minutes in 1 hour.", ["The minute hand goes all the way around once.", "Count in 5s: 5, 10 … 60.", "60 minutes."],
      "1 hour is 60 minutes.", "Frame: “1 hour is ___ minutes.”", "Count in 5s around a real clock.",
      "Writing 100 or 12. Response: “Count the minutes around the clock in 5s.”", [CLK("3:00", "4:00")],
      S(["Turn the minute hand of a real clock once around.", "Count in 5s on each number: 60."], ["Draw a clock face. Write 5, 10 … by each number.", "The last one is 60."], "“1 hour is 60 minutes.”", [CLK("3:00", "4:00")])),
    wsub(504, 238),
], sup={
    "prereq": [
        line(0, 1, [0.6, 0.7, 0.8, 0.9]),
        S(["Fold a strip into 10 parts. Shade 9: 0.9.", "Shade 1 more: 10 tenths fill the strip: 1."], ["Draw a 0 to 1 line in tenths.", "After 0.9 comes 1."], "“10 tenths make 1 whole.”", [DG(9, grid=10), NLD(0, 1, 0.1, [0.9, 1])]),
        S(["Fold a strip into 10 parts. Shade 3.", "3 tenths: 0.3."], ["Draw an O t chart: 0, 3.", "Read: 0.3."], "“3 tenths is 0.3.”", [PV("0.3", ["O", "t"])]),
    ],
    "ido": [line(0, 1, [0.3, 0.6, 0.8]), line(4, 5, [4.3, 4.7]), size(0, 1, 5, [0.2, 0.6])],
    "wedo": [
        line(2, 3, [2.4]), line(1.5, 2.5, [1.9, 2, 2.1]),
        S(["Make a floor line from 1 to 2.5 in tenths. Walk 1.7, 1.8, 1.9.", "1 more tenth: 10 tenths make 1 whole: 2."], ["Draw the line. Write 1.9, then 2.", "1.10 is not on this line."], "“After 1.9 comes 2.”", [NLD(1, 2.5, 0.1, [1.9, 2])]),
        size(0, 1, 5, [0.2]),
    ],
    "youdo": [
        line(0, 1, [0.2, 0.5, 0.9]), line(0, 1, [0.7]), line(6, 7, [6.4, 6.8]),
        size(0, 1.5, 5, [0.3, 0.9]),
        S(["Make a floor line from 1 to 4. Put notes on 2 and 3.", "Stand on each number: is it between the notes?"], ["Draw the line. Mark 2 and 3.", "Circle the numbers between them."], "“Between 2 and 3.”", [NLD(1, 4, 0.1, [2, 3])]),
        line(1, 2, [1.6]),
        S(["Make a floor line from 2 to 3. Fold it in half: the midpoint.", "Halfway from 2 to 3 is 2.5."], ["Draw the line. Mark the midpoint.", "5 tenths after 2: 2.5."], "“Halfway is 5 tenths.”", [NLD(2, 3, 0.1, [2.5])]),
        line(0, 1, [0.4, 0.9, 0.1]),
    ],
    "exit": [line(1, 2, [1.3, 1.4, 1.5]), size(4, 5, 5, [4.4])],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 7, "cols": 8, "showTotal": True}, {"k": "countingstick", "step": 8, "ask": [7]}, {"k": "multchart", "col": 8, "hit": [7, 8]}],
        [{"k": "pvchart", "digits": "2.3", "cols": ["O", "t"]}, {"k": "numberline", "from": 2, "to": 3, "decimals": 1, "labels": "ends", "marks": [{"at": 2.3, "show": "?", "answer": "2.3"}]}, {"k": "zoomline", "n": 2.3, "from": 2, "to": 3, "levels": 1}],
        [{"k": "clock", "time": "3:00", "to": "4:00"}, {"k": "timeline", "start": "3:00", "end": "4:00", "ticks": 5, "clock": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 0, "show": "?", "answer": 0}], "label": "Minutes past the hour"}],
        [{"k": "base10", "a": 504, "b": 238, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": 504, "b": 238, "mode": "steps"}, {"k": "pvchart", "digits": 504}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1}, {"k": "zoomline", "n": 0.6, "from": 0, "to": 1, "levels": 1}, {"k": "decimalgrid", "grid": 10, "shaded": 6}],
        [{"k": "decimalgrid", "grid": 10, "shaded": 9}, {"k": "fractionbar", "den": 10, "shaded": 9, "labelParts": True}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [0.9, 1]}],
        [{"k": "pvchart", "cols": ["O", "t"], "digits": "0.3"}, {"k": "decimalgrid", "grid": 10, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 0.3, "show": "?", "answer": "0.3"}]}],
    ],
    "ido": [
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1}, {"k": "zoomline", "n": 0.3, "from": 0, "to": 1, "levels": 1}, {"k": "decimalgrid", "grid": 10, "shaded": 3}],
        [{"k": "numberline", "from": 4, "to": 5, "step": 0.1}, {"k": "zoomline", "n": 4.3, "from": 4, "to": 5, "levels": 1}, {"k": "pvchart", "cols": ["O", "t"], "digits": "4.3"}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.2}, {"k": "zoomline", "n": 0.2, "from": 0, "to": 1, "levels": 1}, {"k": "decimalgrid", "grid": 10, "shaded": 2}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 2, "to": 3, "step": 0.1}, {"k": "zoomline", "n": 2.4, "from": 2, "to": 3, "levels": 1}, {"k": "pvchart", "cols": ["O", "t"], "digits": "2.4"}],
        [{"k": "numberline", "from": 1.5, "to": 2.5, "step": 0.1}, {"k": "zoomline", "n": 1.9, "from": 1, "to": 2, "levels": 1}, {"k": "pvchart", "cols": ["O", "t"], "digits": "1.9"}],
        [{"k": "numberline", "from": 1, "to": 2.5, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [1.9, 2]}, {"k": "zoomline", "n": 1.9, "from": 1, "to": 2, "levels": 1}, {"k": "pvchart", "cols": ["O", "t"], "digits": "1.9"}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.2}, {"k": "zoomline", "n": 0.2, "from": 0, "to": 1, "levels": 1}, {"k": "decimalgrid", "grid": 10, "shaded": 2}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1}, {"k": "zoomline", "n": 0.2, "from": 0, "to": 1, "levels": 1}, {"k": "decimalgrid", "grid": 10, "shaded": 2}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1}, {"k": "zoomline", "n": 0.7, "from": 0, "to": 1, "levels": 1}, {"k": "decimalgrid", "grid": 10, "shaded": 7}],
        [{"k": "numberline", "from": 6, "to": 7, "step": 0.1}, {"k": "zoomline", "n": 6.4, "from": 6, "to": 7, "levels": 1}, {"k": "pvchart", "cols": ["O", "t"], "digits": "6.4"}],
        [{"k": "numberline", "from": 0, "to": 1.5, "step": 0.3}, {"k": "zoomline", "n": 0.3, "from": 0, "to": 1, "levels": 1}, {"k": "decimalgrid", "grid": 10, "shaded": 3}],
        [{"k": "numberline", "from": 1, "to": 4, "step": 0.1}, {"k": "compare", "a": 2, "b": 3, "towers": True}],
        [{"k": "numberline", "from": 1, "to": 2, "step": 0.1}, {"k": "zoomline", "n": 1.6, "from": 1, "to": 2, "levels": 1}, {"k": "pvchart", "cols": ["O", "t"], "digits": "1.6"}],
        [{"k": "numberline", "from": 2, "to": 3, "step": 0.1}, {"k": "zoomline", "n": 2.5, "from": 2, "to": 3, "levels": 1}, {"k": "pvchart", "cols": ["O", "t"], "digits": "2.5"}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1}, {"k": "zoomline", "n": 0.4, "from": 0, "to": 1, "levels": 1}, {"k": "decimalgrid", "grid": 10, "shaded": 4}],
    ],
    "exit": [
        [{"k": "numberline", "from": 1, "to": 2, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [1.3, 1.4, 1.5]}, {"k": "zoomline", "n": 1.3, "from": 1, "to": 2, "levels": 1}, {"k": "pvchart", "cols": ["O", "t"], "digits": "1.3"}],
        [{"k": "numberline", "from": 4, "to": 5, "step": 0.2, "decimals": 1, "labels": "ends", "marks": [4.4]}, {"k": "zoomline", "n": 4.4, "from": 4, "to": 5, "levels": 1}, {"k": "pvchart", "cols": ["O", "t"], "digits": "4.4"}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 8, "showTotal": True}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True}),
        ({"k": "pvchart", "digits": "2.3", "cols": ["O", "t"]}, {"k": "pvchart", "digits": "2.3", "cols": ["O", "t"]}),
        ({"k": "clock", "time": "3:00", "to": "4:00"}, {"k": "clock", "time": "3:00", "to": "4:00"}),
        ({"k": "base10", "a": 504, "b": 238, "op": "-", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 504}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 0, "to": 1, "step": 0.1}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 9}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [0.9, 1]}),
        ({"k": "pvchart", "digits": "0.3", "cols": ["O", "t"]}, {"k": "pvchart", "cols": ["O", "t"], "digits": "0.3"}),
    ],
    "ido": [
        ({"k": "numberline", "from": 0, "to": 1, "step": 0.1}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1}),
        ({"k": "numberline", "from": 4, "to": 5, "step": 0.1}, {"k": "numberline", "from": 4, "to": 5, "step": 0.1}),
        ({"k": "numberline", "from": 0, "to": 1, "step": 0.2}, {"k": "numberline", "from": 0, "to": 1, "step": 0.2}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 2, "to": 3, "step": 0.1}, {"k": "numberline", "from": 2, "to": 3, "step": 0.1}),
        ({"k": "numberline", "from": 1.5, "to": 2.5, "step": 0.1}, {"k": "numberline", "from": 1.5, "to": 2.5, "step": 0.1}),
        ({"k": "numberline", "from": 1, "to": 2.5, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [1.9, 2]}, {"k": "numberline", "from": 1, "to": 2.5, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [1.9, 2]}),
        ({"k": "numberline", "from": 0, "to": 1, "step": 0.2}, {"k": "numberline", "from": 0, "to": 1, "step": 0.2}),
    ],
    "youdo": [
        ({"k": "numberline", "from": 0, "to": 1, "step": 0.1}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1}),
        ({"k": "numberline", "from": 0, "to": 1, "step": 0.1}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1}),
        ({"k": "numberline", "from": 6, "to": 7, "step": 0.1}, {"k": "numberline", "from": 6, "to": 7, "step": 0.1}),
        ({"k": "numberline", "from": 0, "to": 1.5, "step": 0.3}, {"k": "numberline", "from": 0, "to": 1.5, "step": 0.3}),
        ({"k": "numberline", "from": 1, "to": 4, "step": 0.1}, {"k": "numberline", "from": 1, "to": 4, "step": 0.1}),
        ({"k": "numberline", "from": 1, "to": 2, "step": 0.1}, {"k": "numberline", "from": 1, "to": 2, "step": 0.1}),
        ({"k": "numberline", "from": 2, "to": 3, "step": 0.1}, {"k": "numberline", "from": 2, "to": 3, "step": 0.1}),
        ({"k": "numberline", "from": 0, "to": 1, "step": 0.1}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1}),
    ],
    "exit": [
        ({"k": "numberline", "from": 1, "to": 2, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [1.3, 1.4, 1.5]}, {"k": "numberline", "from": 1, "to": 2, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [1.3, 1.4, 1.5]}),
        ({"k": "numberline", "from": 4, "to": 5, "step": 0.2, "decimals": 1, "labels": "ends", "marks": [4.4]}, {"k": "numberline", "from": 4, "to": 5, "step": 0.2, "decimals": 1, "labels": "ends", "marks": [4.4]}),
    ],
})
