"""Grade 2 · Use scales.
Sources: WRM Y3 Spring Block 4 (Mass and capacity) Step 1 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). A scale is a number line on a measuring tool: read the start and the end, count
the intervals (the gaps, not the marks), divide (end − start) by the intervals to find what 1 interval is worth, then
label the marks or read an arrow; check the end (100 or 200) and lines that start above 0. No grams or dials yet.
Simplified for Grade 2 (SPED / ELL). Support lesson: the site lists no CCSS code; we label it 2.MD.B.6 (whole numbers
as lengths on a number line, equally spaced points). Test formats practised: 4-option multiple choice, True / False,
label the marks, "Explain why". Pictures are our own number-line scales. Year build yb47."""
import svg
from defs._yb47 import (N, attach, finish_warm, guide, gd, big, fr, frs, choices, TF, wq, Wm, calc, mc, nline, trk, clock, nc,
                        labeled, place, T)

NL = lambda a, b, s: {"k": "numberline", "from": a, "to": b, "step": s}

WARM4 = [
    calc("10 × 5 =", "50", "Multiply", "fluency"),
    Wm(wq("Write the time.", clock(8, 20, r=96), "{B} a.m."), "8:20", "What time does the clock show? It is the morning.", "Time", "last week"),
    dict(q='<p class="big">58 + 26</p>', a="84", slide="58 + 26 = ___ (column method)", strand="Add 2-digit numbers",
         when="last term", calc=True),
    Wm(wq("Complete.", None, "1/4 of 12 = {B}"), "3", "One quarter of 12 = ___", "Fractions", "last month"),
]


def two_lines():
    """scale A (0 to 100) over scale B (0 to 200), both arrows at the 5th mark."""
    a = nline(0, 100, 10, arrows=[5], w=400, fs=32)
    b = nline(0, 200, 10, arrows=[5], w=400, fs=32)
    pa, ha = place(a, 50, 0, 492)
    pb, hb = place(b, 50, ha + 10, 492)
    body = pa + pb + T(22, ha * 0.62, "A", 40, fill="#2f6fd1") + T(22, ha + 10 + hb * 0.62, "B", 40, fill="#2f6fd1")
    return nc(svg._svg(546, round(ha + hb + 14), body))


L = dict(
    id="G2_Use_scales", warm_h=30, check_h=46,
    tools=["numberline", "barmodel", "scale", "grid"],
    grade="Grade 2",
    title="Use scales",
    ican="I can find what each interval is worth and read a scale.",
    ccss="2.MD.B.6",
    wrm="WRM Year 3 · Spring Block 4 · Step 1",
    prereq=[
        calc("100 ÷ 10 =", "10", "Divide", "check"),
        dict(q=wq("Count in 20s.", trk([20, 40, 60, None], cell=64, h=60, fs=30)), a="80", slide="20, 40, 60, ___"),
        dict(q=wq("Write the missing number.", nline(0, 100, 10, labels=[0, 1, 2, 3, 4, 5, 6, 8, 9, 10], boxes=[7], w=560, fs=26)), a="70",
             slide="0, 10, 20 ... what number is missing?"),
    ],
    intro=dict(
        vocab=[("scale", "the numbers and marks on a measuring tool"), ("interval", "the gap between 2 marks"),
               ("equal parts", "parts that are the same size")],
        svg=nline(0, 100, 10, hl=3),
        rule="Count the gaps, not the marks. If the scale starts at 0: the end number ÷ the gaps = 1 interval.",
        stem="100 is split into ___ equal parts, so each part is worth ___. The scale counts in ___s.",
    ),
    ido=[
        dict(prompt="Find what each interval is worth.", svg=nline(0, 100, 10, hl=0), work=big("100 ÷ 10 = {B}"), a="10",
             notes="Count the gaps: 10. 100 shared into 10 equal parts is 10 each, so the scale counts in 10s."),
        dict(prompt="Write the number the arrow points to.", svg=nline(0, 100, 5, arrows=[3]), work=big("{B}"), a="60",
             notes="5 gaps: 100 ÷ 5 = 20. Count 20, 40, 60 to the arrow."),
        dict(prompt="Find what each interval is worth.", svg=nline(0, 200, 5), work=fr("200 ÷ 5 = {B}"), a="40",
             notes="Check the end: 200, not 100. 5 gaps: 200 ÷ 5 = 40."),
    ],
    wedo=[
        dict(prompt="Find what each interval is worth.", svg=nline(0, 100, 4), work=fr("100 ÷ 4 = {B}"), a="25"),
        dict(prompt="Write the numbers the arrows point to.", svg=nline(0, 100, 10, arrows=[3, 8]), work=fr("{B} and {B}"), a="30 and 80"),
        dict(prompt="Write the number the arrow points to.", svg=nline(100, 200, 10, arrows=[5]), work=big("{B}"), a="150"),
        dict(prompt="Ebtisam says: “This scale counts in 10s.” Circle True or False.", svg=nline(0, 200, 10), work=TF,
             a="False. 200 ÷ 10 = 20: it counts in 20s."),
    ],
    youdo=[
        dict(wide=True, stars=1, prompt="Find what each interval is worth.", svg=nline(0, 100, 2), work=fr("100 ÷ 2 = {B}"), a="50"),
        dict(wide=True, stars=1, prompt="Write the number the arrow points to.", svg=nline(0, 100, 10, arrows=[4]), work=big("{B}"), a="40"),
        dict(wide=True, stars=1, prompt="Write the numbers on the marks.", svg=nline(0, 100, 5, boxes=[1, 2, 3, 4]), work="", a="20, 40, 60, 80"),
        dict(wide=True, stars=2, prompt="Write the number the arrow points to.", svg=nline(0, 100, 4, arrows=[3]), work=big("{B}"), a="75"),
        dict(wide=True, stars=2, prompt="Write the number the arrow points to.", svg=nline(0, 200, 10, arrows=[6]), work=big("{B}"), a="120"),
        dict(wide=True, stars=2, prompt="Circle how the scale counts.", svg=nline(0, 100, 5), work=mc(["in 5s", "in 10s", "in 20s", "in 25s"]), a="c) in 20s"),
        dict(wide=True, stars=3, prompt="Write the number the arrow points to.", svg=nline(0, 200, 4, arrows=[3]), work=big("{B}"), a="150"),
        dict(stars=3, prompt="Rashid says: “Both arrows point to the same number.” Explain why Rashid is wrong.", svg=two_lines(), work=fr("A: 0 to 100. The arrow is at {B}.") + fr("B: 0 to 200. The arrow is at {B}."), a="50; 100"),
    ],
    exit=[
        dict(wide=True, prompt="Find what each interval is worth.", svg=nline(0, 100, 5), work=fr("Each interval is {B}."), a="20"),
        dict(wide=True, prompt="Write the number the arrow points to.", svg=nline(0, 200, 5, arrows=[3]), work=big("{B}"), a="120"),
    ],
)
L["student_intro"] = "In this lesson we will read scales. We find what 1 interval is worth, then count."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a clock for box 2, grid paper for box 3 and 12 counters for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 4 · Step 1 · Use scales"
L["guide_url"] = "https://drive.google.com/file/d/1Lh1yzoCCTljZNVeCe5W26XwykhNCBr6P/view"
L["guide"] = guide(
    one="To read a scale we find what 1 interval is worth: (end − start) ÷ the number of intervals: “100 is split into ___ equal parts, so each part is worth ___.”",
    dnm="count the intervals (gaps), not the marks: a 0 to 100 line in 10s has 11 marks but 10 intervals. Check the end number: 200 ÷ 5 is 40, not 20.",
    model="A number-line scale with one interval colored; sweep a finger through each gap.",
    avoid="Guessing the step; dividing by the marks; assuming every scale ends at 100; grams and dials (next steps).",
    strands=["multiply (fluency)", "time (last week)", "add 2-digit numbers (last term)", "fractions (last month)"],
    checks=["100 ÷ 10 = 10.", "Counts in 20s.", "Finds a missing number on a 0 to 100 line in 10s."],
    gate="if 100 ÷ 2, 4, 5 and 10 are not secure, use a bar of 100 split into equal parts first.",
    vocab=[("scale", "the numbers and marks on a measuring tool"), ("interval", "the gap between 2 marks"),
           ("equal parts", "parts that are the same size")],
    words=["“What is the number at the start? At the end?”", "“How many intervals? Count the gaps, not the marks.”",
           "“What is the end ÷ the number of intervals?”"],
    routine="Read the start and end, count the gaps, divide, say the count, then read the arrow.",
    route=["Read the start and the end.", "Count the intervals: the gaps.", "Divide: end ÷ intervals = 1 interval.",
           "Say it: “The scale counts in ___s.”", "Count along to the arrow, or label the marks.", "Then lines to 200 and lines that start at 100."],
    ido_watch=["<b>Counts the marks (11), not the gaps (10):</b> “Sweep your finger through each gap.”",
               "<b>Uses 100 when the end is 200:</b> “What is the end number?”"],
    talk="Partner A counts the gaps aloud, partner B says “each interval is ___”. Then count to the arrow together.",
    wedo_watch=["<b>Reads 105 on the 100 to 200 line:</b> “The difference is 100. 100 ÷ 10 = 10. Count from 100.”",
                "<b>Agrees with Ebtisam:</b> “Check the end: 200 ÷ 10 = ?”"],
    stuck="Pre-count the intervals for them, so they only divide. Forced choice: “10 gaps or 11 gaps?”",
    indep="Check every student's first ★ problem within 2 minutes. A 0 to 100 number line on every desk. Read each question aloud.",
    skip="Protect: count the gaps, divide, count on a 0 to 100 line. Leave the 100 to 200 line and the Explain item until 0 to 100 is secure.",
    exits=["20: 100 ÷ 5 intervals.", "120: checks the end (200), counts in 40s."],
    show="Show a 0 to 200 line with 10 intervals. “What is each interval worth? How do you know?” (200 ÷ 10 = 20.)",
    stems="“100 is split into ___ equal parts, so each part is worth ___.” “The scale counts in ___s.” “This mark is ___.”",
    support="A big number line on the floor, number-line strips, a bar of 100 cut into equal parts.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: scale, interval, equal parts.",
                      point="The marks split the scale into equal parts, so every interval is worth the same; that is why we can count along in equal steps.",
                      ell="Point to one gap: “interval”. Sweep a finger through each gap and count. Students echo.",
                      student="“100 is split into 10 equal parts, so each part is worth 10.” Rehearse: choral, partner, on your own.",
                      tier2="Students walk a floor number line one interval at a time, saying the count.",
                      watch="Students who count the marks. Response: “Count the gaps between the marks.”")

attach(L, {
    "prereq": [
        N("In this problem we divide 100 by 10.", "100 shared into 10 equal parts is 10 each.", ["Think 10 tens make 100.", "Write 10."],
          "Frame: “100 ÷ 10 = 10.”", "Use 10 rods of 10.", "Writing 1. Response: “How many in each part?”", tools=[{"k": "bundles", "tens": 10}]),
        N("In this problem we count in 20s.", "Each step adds 20: 60 + 20 = 80.", ["Say 20, 40, 60.", "Add 20 more.", "Write 80."],
          "Frame: “The next number is 80.”", "Count on a hundred square in 20s.", "Writing 70. Response: “Each jump is 20.”", tools=[NL(0, 100, 20)]),
        N("In this problem we find a missing number.", "The scale counts in 10s: after 60 comes 70.", ["Read the numbers.", "It counts in 10s.", "Write 70."],
          "Frame: “The scale counts in 10s.”", "Point and count each mark.", "Writing 61. Response: “What does it count in?”", tools=[NL(0, 100, 10)]),
    ],
    "ido": [
        N("In this problem we find 1 interval.", "10 equal gaps share 100, so each interval is 100 ÷ 10 = 10.", ["Read the end: 100.", "Count the gaps: 10.", "100 ÷ 10 = 10."],
          "Frame: “100 is split into 10 equal parts, so each part is worth 10.”", "Sweep a finger through each gap.", "Counting 11 marks. Response: “Count the gaps.”",
          say="“How many intervals? Count the gaps, not the marks.”", tools=[NL(0, 100, 10)]),
        N("In this problem we read an arrow.", "5 gaps share 100, so each is 20; the arrow is 3 intervals along: 20, 40, 60.", ["Count the gaps: 5.", "100 ÷ 5 = 20.", "Count 20, 40, 60."],
          "Frame: “The scale counts in 20s.”", "Jump a finger along each interval.", "Writing 3 or 30. Response: “What is each interval worth?”", tools=[NL(0, 100, 20)]),
        N("In this problem the end is 200.", "The end is 200, so 200 ÷ 5 = 40 for each interval.", ["Read the end: 200.", "Count the gaps: 5.", "200 ÷ 5 = 40."],
          "Frame: “200 is split into 5 equal parts, so each part is worth 40.”", "Cover the end and ask: “What is the end number?”", "Writing 20 (100 ÷ 5). Response: “Check the end.”",
          student="“I check the end number first.”", tools=[NL(0, 200, 40)]),
    ],
    "wedo": [
        N("In this problem 100 is in 4 parts.", "4 equal gaps: 100 ÷ 4 = 25.", ["Count the gaps: 4.", "100 ÷ 4 = 25.", "Write 25."],
          "Frame: “Each part is worth 25.”", "Use 4 quarters of a 100 bar.", "Writing 20. Response: “Count the gaps again.”", tools=[{"k": "barmodel", "mode": "share", "total": 100, "groups": 4}]),
        N("In this problem we read 2 arrows.", "Each interval is 10, so the arrows are at 30 and 80.", ["100 ÷ 10 = 10.", "Count to the first arrow.", "Count to the second arrow."],
          "Frame: “The arrow points to ___.”", "Point and count in 10s.", "Writing 3 and 8. Response: “Each interval is 10.”", tools=[NL(0, 100, 10)]),
        N("In this problem the scale starts at 100.", "From 100 to 200 is 100; 100 ÷ 10 = 10 each; 5 intervals past 100 is 150.", ["Start at 100.", "Each interval is 10.", "Count 110, 120 ... 150."],
          "Frame: “I start at 100 and count in 10s.”", "Cover the 200 end, count from 100.", "Writing 50. Response: “Where does the scale start?”", tools=[NL(100, 200, 10)]),
        N("In this problem we check Ebtisam's idea.", "The end is 200: 200 ÷ 10 = 20, so it counts in 20s.", ["Read the end.", "200 ÷ 10 = 20.", "Circle False."],
          "Frame: “The scale counts in 20s.”", "Count in 20s along the line.", "Circling True. Response: “Check the end number.”", tools=[NL(0, 200, 20)]),
    ],
    "youdo": [
        N("In this problem 100 is in 2 parts.", "2 equal gaps: 100 ÷ 2 = 50.", ["Count the gaps: 2.", "Write 50."],
          "Frame: “Each part is worth 50.”", "Fold a 100 strip in half.", "Writing 2. Response: “What is each part worth?”", tell="“Count the gaps.”", tools=[NL(0, 100, 50)]),
        N("In this problem we read an arrow.", "Each interval is 10; the arrow is 4 along: 40.", ["Each interval is 10.", "Count to the arrow.", "Write 40."],
          "Frame: “The arrow points to 40.”", "Count in 10s with a finger.", "Writing 4. Response: “Each interval is 10.”", tell="“Find 1 interval first.”", tools=[NL(0, 100, 10)]),
        N("In this problem we label the marks.", "5 gaps: each is 20, so the marks are 20, 40, 60, 80.", ["100 ÷ 5 = 20.", "Count in 20s.", "Write each mark."],
          "Frame: “The scale counts in 20s.”", "Count in 20s together first.", "Writing 10, 20, 30. Response: “How many gaps?”", tell="“The end is 100.”", tools=[NL(0, 100, 20)]),
        N("In this problem 100 is in 4 parts.", "Each interval is 25; the arrow is 3 along: 25, 50, 75.", ["100 ÷ 4 = 25.", "Count 25, 50, 75.", "Write 75."],
          "Frame: “The scale counts in 25s.”", "Use 4 quarters of a bar.", "Writing 3 or 30. Response: “What is 1 interval?”", tell="“Count in 25s.”", tools=[NL(0, 100, 25)]),
        N("In this problem the end is 200.", "200 ÷ 10 = 20; 6 intervals: 120.", ["Read the end: 200.", "Each interval is 20.", "Count to 120."],
          "Frame: “The scale counts in 20s.”", "Count in 20s with a finger.", "Writing 60. Response: “Check the end.”", tell="“Check the end number.”", tools=[NL(0, 200, 20)]),
        N("In this problem we choose the count.", "5 gaps share 100: 20 each, so it counts in 20s.", ["Count the gaps.", "100 ÷ 5 = 20.", "Circle in 20s."],
          "Frame: “It counts in 20s.”", "Count in 20s to check you land on 100.", "Circling in 5s (5 gaps). Response: “5 gaps, but what is each worth?”", tell="“Test it: count to 100.”", tools=[NL(0, 100, 20)]),
        N("In this problem 200 is in 4 parts.", "200 ÷ 4 = 50; 3 intervals: 50, 100, 150.", ["Read the end: 200.", "200 ÷ 4 = 50.", "Count to 150."],
          "Frame: “The scale counts in 50s.”", "Use a bar of 200 in 4 parts.", "Writing 75. Response: “The end is 200.”",
          tell="“Check the end. Then count.”", reveals="Reads a 200 scale. Skip if overloaded.", tools=[NL(0, 200, 50)]),
        N("In this problem Rashid is wrong.", "The arrows are in the same place, but the scales are different: A counts in 10s (50), B in 20s (100).", ["Read scale A: 10s.", "Read scale B: 20s.", "Write 50 and 100."],
          "Frame: “The scales count in different steps.”", "Cover B; read A. Then cover A.", "Writing 50 for both. Response: “Check each end.”",
          tell="“The same place can be a different number.”", reveals="Compares scales. Skip if overloaded.", tools=[NL(0, 100, 10), NL(0, 200, 20)]),
    ],
    "exit": [
        N("In this problem we find 1 interval.", "100 ÷ 5 = 20.", ["Count the gaps.", "Divide."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 5 or 25. Note it.", reveals="Divides by the intervals."),
        N("In this problem we read an arrow.", "200 ÷ 5 = 40; 3 intervals: 120.", ["Check the end.", "Count to the arrow."], "Read the question aloud.",
          "Read aloud.", "Writing 60 (used 100). Note it.", reveals="Checks the end and reads the arrow."),
    ],
})


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W as Wn, warm, NL, EQ, BUN, SHARE, COL, CLK, CNT, FB


def _int(a, b, n):
    s = (b - a) // n
    return S([f"Lay a paper strip from {a} to {b} on the floor. Mark {n} equal gaps.", f"Share {b - a} into {n} equal gaps: {s} each.", f"Jump along in {s}s to check you reach {b}."],
             [f"Draw the scale. Count the gaps: {n}.", f"{b - a} ÷ {n} = {s}."], "“Count the gaps, not the marks.”", [NL(a, b, s, labels="all"), SHARE(b - a, n, s)])


def _arr(a, b, n, k, v=None):
    s = (b - a) // n
    v = v if v is not None else a + k * s
    return S([f"Find what 1 gap is worth: {b - a} ÷ {n} = {s}.", f"Put a finger on {a}. Jump {k} gaps of {s}: {v}."],
             [f"Draw the scale. Write {s}, {2 * s}, {3 * s} ... under the marks.", f"The arrow is at {v}."], f"“Each gap is {s}. Count the gaps to the arrow.”",
             [NL(a, b, s, labels=[a, b], marks=[v]), SHARE(b - a, n, s)])


sup(L, {
    "prereq": [
        S(["Share 10 rods (100) into 10 equal groups: 1 rod each.", "Each group is 10."], ["Draw a bar of 100 in 10 parts of 10."], "“100 shared into 10 is 10.”",
          [SHARE(100, 10, 10), BUN(100)]),
        S(["Jump on a number line in 20s: 20, 40, 60, 80."], ["Draw jumps of 20. Write the next number."], "“Each jump is 20.”", [NL(0, 100, 20, labels="all", marks=[80])]),
        S(["Put a finger on 0. Count the marks in 10s to the box: 70."], ["Draw 0 to 100 in 10s. Fill the missing 70."], "“Each mark is 10 more.”",
          [NL(0, 100, 10, labels="all", marks=[70])]),
    ],
    "ido": [_int(0, 100, 10), _arr(0, 100, 5, 3), _int(0, 200, 5)],
    "wedo": [_int(0, 100, 4),
             S(["Find what 1 gap is worth: 100 ÷ 10 = 10.", "Jump 3 gaps of 10: 30. Jump on to 8 gaps: 80."], ["Draw the scale. Write 10, 20 ... under the marks.", "The arrows are at 30 and 80."],
               "“Each gap is 10. Count the gaps to each arrow.”", [NL(0, 100, 10, labels=[0, 100], marks=[30, 80]), SHARE(100, 10, 10)]),
             _arr(100, 200, 10, 5),
             S(["Count the gaps from 0 to 200: 10.", "200 ÷ 10 = 20: it counts in 20s, not 10s."], ["Draw the scale. Write 20, 40, 60 ... under the marks."],
               "“Count the gaps. Each gap is 20.”", [NL(0, 200, 20, labels="all"), SHARE(200, 10, 20)])],
    "youdo": [_int(0, 100, 2), _arr(0, 100, 10, 4),
              S(["Count the gaps from 0 to 100: 5.", "100 ÷ 5 = 20. Write 20, 40, 60, 80 on the marks."], ["Draw the scale. Jump in 20s."], "“Each gap is 20.”",
                [NL(0, 100, 20, labels="all"), SHARE(100, 5, 20)]),
              _arr(0, 100, 4, 3), _arr(0, 200, 10, 6),
              S(["Count the gaps from 0 to 100: 5.", "100 ÷ 5 = 20: it counts in 20s."], ["Draw the scale. Write 20, 40, 60, 80."], "“Count the gaps.”",
                [NL(0, 100, 20, labels="all"), SHARE(100, 5, 20)]),
              _arr(0, 200, 4, 3),
              S(["Scale A: 0 to 100 in 10 gaps: each is 10. The arrow is at 50.", "Scale B: 0 to 200 in 10 gaps: each is 20. The arrow is at 100."],
                ["Draw both scales. Write the numbers under the marks."], "“The arrows look the same, but the gaps are worth different amounts.”",
                [NL(0, 100, 10, labels="all", marks=[50]), NL(0, 200, 20, labels="all", marks=[100])])],
    "exit": [_int(0, 100, 5), _arr(0, 200, 5, 3)],
})

warm(L, [
    Wn("In this box we find 10 × 5.", ["5 groups of 10.", "Count in 10s: 10, 20 ... 50.", "Write 50."], "10 × 5 is 5 tens: 50.", "Frame: “5 tens is ___.”",
       "Give 5 rods of 10.", "Writing 15 (10 + 5). Response: “5 groups of 10. Count in 10s.”", [BUN(50), EQ(5, 10)],
       S(["Lay out 5 rods. Count in 10s: 50."], ["Draw 5 sticks. Write 10, 20 ... 50."], "“5 tens is 50.”", [BUN(50)])),
    Wn("In this box we read the time.", ["The short hand is just past 8.", "The long hand points to 4: count in 5s to 20.", "8:20 a.m."], "Count the minutes in 5s around the clock.",
       "Frame: “It is 8:20 in the morning.”", "Use a real clock.", "Writing 4:40 (hands swapped). Response: “The short hand is the hour.”",
       [CLK("8:20", digital=True, hands=True)],
       S(["Set a toy clock to 8 o’clock. Move the long hand to 4: 5, 10, 15, 20."], ["Draw a clock. Write 5, 10, 15, 20 by 1 to 4."], "“20 minutes past 8 is 8:20.”",
         [CLK("8:20", digital=True, hands=True)])),
    Wn("In this box we add 58 and 26.", ["Ones: 8 + 6 = 14.", "Exchange 10 ones for 1 ten. Write 4.", "Tens: 5 + 2 + 1 = 8. Write 84."],
       "14 ones is 1 ten and 4 ones, so the tens get 1 more.", "Frame: “14 ones is 1 ten and 4 ones.”", "Build both numbers with base 10.",
       "Writing 714 or 74. Response: “14 ones: exchange 10 for 1 ten.”", [COL("+", 58, 26)],
       S(["Build 58 and 26. Put the ones together: 14. Swap 10 for 1 rod.", "Count: 8 tens and 4 ones."], ["Draw sticks and dots. Circle 10 dots: 1 new ten. 84."],
         "“10 ones make 1 ten.”", [BUN(84), COL("+", 58, 26)])),
    Wn("In this box we find one quarter of 12.", ["Share 12 into 4 equal groups.", "Count one group: 3.", "Write 3."], "One quarter is 1 of 4 equal parts.",
       "Frame: “One quarter of 12 is ___.”", "Share 12 counters onto 4 plates.", "Writing 8 (12 − 4). Response: “Quarter means share into 4.”",
       [SHARE(12, 4, 3), CNT(12, 3)],
       S(["Share 12 counters onto 4 plates.", "Count one plate: 3."], ["Draw a bar of 12 in 4 equal parts. Write 3 in each."], "“Share into 4. Take 1 part.”",
         [SHARE(12, 4, 3), FB(4, 1)])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Reading scales for mass is Grade 3 (3.MD.A.2)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 10 × 5 with your number cards.', choices=[40, 50, 60], answer=50, correct_when='Shows 50 (the number cards): 50', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['8:15', '8:20', '8:25'], answer='8:20', correct_when='Points to or taps 8:20: 8:20', tool={'k': 'clock', 'time': '8:20', 'digital': True, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 58 + 26 with your number cards.', choices=[83, 84, 85], answer=84, correct_when='Shows 84 (the number cards): 84'),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'barmodel', 'mode': 'share', 'total': 12, 'groups': 4, 'each': 3}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 100 ÷ 10 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'bundles', 'tens': 10}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[70, 80, 90], answer=80, correct_when='Shows 80 (the number cards): 80', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 20}),
        dict(mode='tap', card='number', prompt='Point to the missing number.', choices=[60, 70, 80], answer=70, correct_when='Points to or taps 70: 70', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 100 ÷ 10 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10}),
        dict(mode='tap', card='number', prompt='Point to the number the arrow shows.', choices=[40, 60, 80], answer=60, correct_when='Points to or taps 60: 60', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 20}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 200 ÷ 5 with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'numberline', 'from': 0, 'to': 200, 'step': 40}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 100 ÷ 4 with your number cards.', choices=[24, 25, 26], answer=25, correct_when='Shows 25 (the number cards): 25', tool={'k': 'barmodel', 'mode': 'share', 'total': 100, 'groups': 4}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'They are ___.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [79, 80, 81], 'answer': 80, 'card': 'number'}], correct_when='Says them (or points to them): 30 and 80', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10}),
        dict(mode='tap', card='number', prompt='Point to the number the arrow shows.', choices=[140, 150, 160], answer=150, correct_when='Points to or taps 150: 150', tool={'k': 'numberline', 'from': 100, 'to': 200, 'step': 10}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 200 ÷ 10 = 20: it counts in 20s.', tool={'k': 'numberline', 'from': 0, 'to': 200, 'step': 20}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 100 ÷ 2 with your number cards.', choices=[40, 50, 60], answer=50, correct_when='Shows 50 (the number cards): 50', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 50}),
        dict(mode='tap', card='number', prompt='Point to the number the arrow shows.', choices=[30, 40, 50], answer=40, correct_when='Points to or taps 40: 40', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'They are ___.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [79, 80, 81], 'answer': 80, 'card': 'number'}], correct_when='Says them (or points to them): 20, 40, 60, 80', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 20}),
        dict(mode='tap', card='number', prompt='Point to the number the arrow shows.', choices=[50, 75, 100], answer=75, correct_when='Points to or taps 75: 75', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 25}),
        dict(mode='tap', card='number', prompt='Point to the number the arrow shows.', choices=[100, 120, 140], answer=120, correct_when='Points to or taps 120: 120', tool={'k': 'numberline', 'from': 0, 'to': 200, 'step': 20}),
        dict(mode='tap', card='word', prompt='Point to the right answer.', choices=['in 5s', 'in 10s', 'in 20s', 'in 25s'], answer='in 20s', correct_when='Points to or taps in 20s: c) in 20s', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 20}),
        dict(mode='tap', card='number', prompt='Point to the number the arrow shows.', choices=[100, 150, 200], answer=150, correct_when='Points to or taps 150: 150', tool={'k': 'numberline', 'from': 0, 'to': 200, 'step': 50}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}, {'prompt': '50 and ___.', 'choices': [99, 100, 101], 'answer': 100, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 50; 100', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 20, 'labels': 'all'}),
        dict(mode='tap', card='number', prompt='Point to the number the arrow shows.', choices=[80, 120, 160], answer=120, correct_when='Points to or taps 120: 120', tool={'k': 'numberline', 'from': 0, 'to': 200, 'step': 40, 'labels': [0, 200], 'marks': [120]}),
    ],
})

# g2-sheet-pictures (5 Dec): the picture the child reads prints large on paper, as on the slide (defs/_pic_size.py).
from defs._pic_size import focus_on_paper as _focus  # noqa: E402
_focus(L, 45, 165, which=[('ido', 0)], wide=True)
