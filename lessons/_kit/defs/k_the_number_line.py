"""Kindergarten · The number line. Support block lesson (K W37).
Sources: WRM Y1 Autumn Block 1 (Place value within 10) Step 15 teaching slides, worksheet, answers, true or false, TA
pre-teach and its Guide D teaching guide (Curriculum Hub). A number line shows 0 to 10 in order on marks (not in boxes
like a track); find a number, 1 more and 1 less, a number greater than, label missing numbers, count the jumps (not
the numbers). No number sentences yet. Pictures are our own: big 0 to 10 number lines with rings, arrows, boxes and
jump arcs. Test formats practised: circle 1 answer, True / False. K rules: at most 2 frame lines a problem, 4-page
sheet. Year build yb70."""
from defs._yb70 import N, attach, finish_warm, guide, gd, fr, TF, wq, Wm, nc, choices, calc
from defs._yb70_nl import kline, NL_T, NT_T
from defs._yb18 import wshapes
from defs._k_w09 import trk, tfn

KL = kline
TRK = lambda vals, **k: trk(vals, cell=70, h=66, fs=34, **k)

WARM4 = [
    Wm(wq("Count the counters.", nc(tfn(9, cell=52)), "{B}"), "9", "Count the counters.", "Counting", "last term"),
    Wm(wq("Circle the circle.", wshapes("square", "circle", "tri")), "the circle (in the middle)", "Circle the circle.", "Shape", "last month"),
    Wm(wq("Count back. What comes next?", TRK([5, 4, 3, None])), "2", "5, 4, 3, ___", "Count back", "last week"),
    calc("4 + 2 =", "6", "Add", "fluency"),
]

L = dict(
    id="K_The_number_line", warm_h=30, check_h=48,
    tools=["numberline", "numbertrack", "cube", "fingers"],
    grade="Kindergarten",
    title="The number line",
    ican="I can find numbers on a number line and count the jumps.",
    ccss="",
    wrm="WRM Year 1 · Autumn Block 1 · Step 15",
    prereq=[
        dict(q=wq("Write the missing number.", TRK([0, 1, 2, None, 4])), a="3", slide="0, 1, 2, ___, 4"),
        dict(q=wq("1 more than 8 is", None, "{B}"), a="9", slide="1 more than 8 is ___"),
        dict(q=wq("1 less than 3 is", None, "{B}"), a="2", slide="1 less than 3 is ___"),
    ],
    intro=dict(
        vocab=[("number line", "a line with numbers in order: 0 to 10"), ("mark", "a small line; each mark has a number"),
               ("jump", "a hop from one mark to the next")],
        svg=KL(jumps=(2, 5)),
        rule="Each number sits on a mark. The numbers go up by 1. Count the jumps, not the numbers.",
        stem="I start at ___. I count ___ jumps. I land on ___.",
    ),
    ido=[
        dict(wide=True, prompt="Circle the number 6.", svg=KL(), a="6",
             notes="Start at 0. Touch each mark: 0, 1, 2, 3, 4, 5, 6. Circle 6."),
        dict(wide=True, prompt="Find 6. What is 1 more than 6?", svg=KL(ring=(6,)), work=fr("1 more than 6 is {B}."), a="7",
             notes="Find 6. 1 more is 1 jump to the right: 7."),
        dict(wide=True, prompt="How many jumps from 8 to 5?", svg=KL(jumps=(8, 5), ring=(8, 5)), work=fr("{B} jumps"), a="3",
             notes="Count the jumps, not the numbers: 1, 2, 3 jumps. Not 4."),
    ],
    wedo=[
        dict(wide=True, prompt="Write the missing numbers.", svg=KL(boxes=(7, 8, 9, 10)), a="7, 8, 9, 10"),
        dict(wide=True, prompt="Circle 1 less than 5.", svg=KL(), a="4"),
        dict(wide=True, prompt="The arrow points to 5. Circle True or False.", svg=KL(labels="ends", arrow=5), work=TF,
             a="True: 5 marks from 0."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Circle the number 2.", svg=KL(), a="2"),
        dict(stars=1, wide=True, prompt="Circle a number greater than 8.", svg=KL(), a="9 or 10"),
        dict(stars=1, wide=True, prompt="Write the missing numbers.", svg=KL(boxes=(3, 4, 5)), a="3, 4, 5"),
        dict(stars=2, wide=True, prompt="Write the missing numbers.", svg=KL(2, 8, boxes=(4, 5, 6)), a="4, 5, 6"),
        dict(stars=2, wide=True, prompt="How many jumps from 1 to 5?", svg=KL(jumps=(1, 5), ring=(1, 5)), work=fr("{B} jumps"), a="4"),
        dict(stars=2, wide=True, prompt="Which number is the greatest? Circle it.", svg=KL(), work=choices([4, 9, 6]), a="9"),
        dict(stars=3, wide=True, prompt="Tiny says: “From 8 to 2 is 6 jumps.” Circle True or False.", svg=KL(jumps=(8, 2), ring=(8, 2)),
             work=TF, a="True: 6 jumps."),
        dict(stars=3, wide=True, prompt="What is 1 more than 9? Circle 1 answer.", svg=KL(), work=choices([8, 10, 1]), a="10"),
    ],
    exit=[
        dict(wide=True, prompt="Circle the number 7.", svg=KL(), a="7"),
        dict(wide=True, prompt="How many jumps from 3 to 6?", svg=KL(jumps=(3, 6), ring=(3, 6)), work=fr("{B} jumps"), a="3"),
    ],
)
L["student_intro"] = "In this lesson we will use a number line. We find numbers and count the jumps."

L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 1 · Step 15 · The number line"
L["guide_url"] = "https://drive.google.com/file/d/1pdOJ2-4voRcQ7heTB4TwGovEVVSi9XMu/view"
L["guide"] = guide(
    one="A number line shows the numbers 0 to 10 in order on marks: “I start at ___, I count ___ jumps, I land on ___.”",
    dnm="numbers sit ON the marks, in order, the same space apart. Count the jumps, not the numbers (8 to 5 is 3 jumps).",
    model="A big 0 to 10 number line beside a 0 to 10 number track: the same numbers, marks instead of boxes.",
    avoid="Number sentences (+ and −) on the line. Lines past 10.",
    strands=["counting (last term)", "shape (last month)", "count back (last week)", "add (fluency)"],
    checks=["0, 1, 2, 3, 4.", "1 more than 8 is 9.", "1 less than 3 is 2."],
    gate="if children cannot say 1 more and 1 less on a track, stay on the track first.",
    vocab=[("number line", "a line with numbers in order: 0 to 10"), ("mark", "a small line; each mark has a number"),
           ("jump", "a hop from one mark to the next")],
    words=["“Touch each mark and say the number.”", "“1 more is 1 jump this way. 1 less is 1 jump back.”",
           "“Count the jumps, not the numbers.”", "“How do you know?”"],
    routine="Put a finger on 0, touch each mark, say the number; to count jumps, say 1 at each landing.",
    route=["Track and line side by side: same numbers, boxes or marks.", "Find a number: circle 6.", "1 more (7) and 1 less (5).",
           "Greater numbers are further along: circle a number greater than 6.", "Fill in missing numbers.", "Count the jumps from 8 to 5: 3."],
    ido_watch=["<b>Points between marks:</b> “The number sits on the mark.”", "<b>Counts the start number as a jump:</b> “Count when you land.”"],
    talk="Partner A says a number. Partner B puts a finger on it and says 1 more and 1 less. Swap.",
    wedo_watch=["<b>Writes 6, 7, 8 after 6:</b> “Read the number before the box.”", "<b>Says False for the arrow:</b> “Count the marks from 0.”"],
    stuck="Walk a floor number line (tape on the floor), 1 step for each jump.",
    indep="Check every child's first ★ problem within 2 minutes. Number lines and tracks on every table. Read each question aloud.",
    skip="Protect: circle a number and fill in missing numbers. Leave Tiny's jumps (★★★) until counting jumps is secure.",
    exits=["Circles 7. Shows: finds a number on the line.", "3 jumps. Shows: counts jumps, not numbers."],
    show="Show 8 to 5. “Is it 3 jumps or 4 jumps?” (3: count when you land.)",
    stems="“I start at ___. I count ___ jumps. I land on ___.” “1 more than ___ is ___.” “___ is greater than ___.”",
    support="A big 0 to 10 floor number line, number tracks, cubes.",
)
finish_warm(L, WARM4, "Touch each counter; trace the circle; count back on fingers; count on from 4 with fingers.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: number line, mark, jump.",
                      point="A number line is like a track with marks instead of boxes. Each jump goes 1 number, so 2 to 5 is 3 jumps.",
                      ell="Point to a mark: “This mark is 6.” Hop a finger: “jump”. Students echo each word.",
                      student="“I start at 2. I count 3 jumps. I land on 5.” Choral, partner, alone.",
                      tier2="Put the track and the line side by side. Match each box to its mark.",
                      watch="Children who count 2 as a jump. Response: “Count when you land.”")

NL = lambda *h, **k: NL_T(0, 10, hide=h, **k)

attach(L, {
    "prereq": [
        N("In this problem we fill a number track.", "The numbers go up 1 each time: 2 then 3.", ["Read 0, 1, 2.", "Say the next: 3."], "Frame: “After 2 comes 3.”",
          "Point along the track.", "Writing 5. Response: “Say 0, 1, 2 and then?”", tools=[NT_T(0, 4)]),
        N("In this problem we find 1 more.", "1 more is the next number: 9.", ["Say 8.", "Count on 1: 9."], "Frame: “1 more than 8 is 9.”",
          "8 cubes, add 1 cube.", "Writing 7. Response: “More is bigger.”", tools=[NT_T(0, 10)]),
        N("In this problem we find 1 less.", "1 less is the number before: 2.", ["Say 3.", "Count back 1: 2."], "Frame: “1 less than 3 is 2.”",
          "3 cubes, take 1 away.", "Writing 4. Response: “Less is smaller.”", tools=[NT_T(0, 10)]),
    ],
    "ido": [
        N("In this problem we find 6 on the number line.", "The numbers sit on the marks in order, so 6 is 6 marks along from 0.",
          ["Finger on 0.", "Touch each mark: 0 to 6.", "Circle 6."], "Pre-teach “mark”. Frame: “This mark is 6.”", "Match a track box to each mark.",
          "Circling between marks. Response: “The number is on the mark.”", say="“Where do we start?”", tools=[NL()]),
        N("In this problem we find 1 more than 6.", "1 more is 1 jump to the right, the way the numbers get bigger: 7.",
          ["Find 6.", "1 jump right.", "Land on 7."], "Frame: “1 more than 6 is 7.”", "Hop a finger 1 mark.",
          "Writing 5. Response: “More: the numbers get bigger.”", tools=[NL(7, jumps=[[6, 7, "+1"]])]),
        N("In this problem we count the jumps from 8 to 5.", "Each jump is 1 number. We count when we land: 7, 6, 5 is 3 jumps.",
          ["Finger on 8.", "Jump and count: 1 (7), 2 (6), 3 (5).", "Write 3."], "Frame: “I start at 8. I count 3 jumps. I land on 5.”",
          "Walk a floor number line.", "Saying 4 (counted 8). Response: “Count when you land.”", tools=[NL(jumps=[[8, 7, ""], [7, 6, ""], [6, 5, ""]])]),
    ],
    "wedo": [
        N("In this problem we fill in the number line.", "The numbers go up 1 each mark: after 6 comes 7, 8, 9, 10.", ["Read 0 to 6.", "Say the next: 7.", "Write 7, 8, 9, 10."],
          "Frame: “After 6 comes 7.”", "Point to each mark.", "Writing 6 again. Response: “What comes after 6?”", tools=[NL(7, 8, 9, 10)]),
        N("In this problem we find 1 less than 5.", "1 less is 1 jump back, to the left: 4.", ["Find 5.", "1 jump back.", "Circle 4."],
          "Frame: “1 less than 5 is 4.”", "Hop a finger back.", "Circling 6. Response: “Less: jump back.”", tools=[NL(jumps=[[5, 4, "−1"]])]),
        N("In this problem we check the arrow.", "Only 0 and 10 are written. Count the marks from 0: the arrow is on 5. True.",
          ["Finger on 0.", "Count the marks to the arrow: 5.", "Circle True."], "Frame: “The arrow points to 5.”", "Lay a labeled line above it.",
          "Counting 0 as 1. Response: “0 is the start.”", tools=[NL_T(0, 10, labels="ends")]),
    ],
    "youdo": [
        N("In this problem we find 2.", "2 is 2 marks from 0.", ["Finger on 0.", "Touch 0, 1, 2.", "Circle 2."], "Frame: “This mark is 2.”",
          "Count along with a finger.", "Circling 3. Response: “Start at 0.”", tell="“Start at 0.”", tools=[NL()]),
        N("In this problem we find a number greater than 8.", "Greater numbers are further along the line: 9 and 10.", ["Find 8.", "Look right.", "Circle 9 or 10."],
          "Pre-teach “greater than”. Frame: “9 is greater than 8.”", "Cover 0 to 8 with paper.", "Circling 7. Response: “Greater is further along.”",
          tell="“Greater: look right.”", tools=[NL()]),
        N("In this problem we fill in the number line.", "1 more each mark: 3, 4, 5.", ["Read 0, 1, 2.", "Write 3, 4, 5."], "Frame: “After 2 comes 3.”",
          "Point to each mark.", "Writing 4, 3, 2. Response: “The numbers get bigger.”", tell="“Say each number aloud.”", tools=[NL(3, 4, 5)]),
        N("In this problem the line starts at 2.", "The line starts at 2, not 0. The numbers still go up 1: 3, 4, 5, 6, 7.", ["Read 2, 3.", "Write 4, 5, 6.", "Check: 7, 8."],
          "Frame: “The line starts at 2.”", "Point to each mark.", "Writing 2, 3, 4 (started from 0). Response: “Read the first number.”",
          tell="“Look at the first number.”", tools=[NL_T(2, 8, hide=(4, 5, 6))]),
        N("In this problem we count jumps from 1 to 5.", "Count when you land: 2, 3, 4, 5 is 4 jumps.", ["Finger on 1.", "Jump and count to 5.", "Write 4."],
          "Frame: “I start at 1. I count 4 jumps. I land on 5.”", "Walk a floor number line.", "Writing 5. Response: “Count the jumps, not the numbers.”",
          tell="“Count when you land.”", tools=[NL(jumps=[[1, 2, ""], [2, 3, ""], [3, 4, ""], [4, 5, ""]])]),
        N("In this problem we find the greatest number.", "9 is furthest along the line, so 9 is the greatest.", ["Find 4, 9 and 6.", "Which is furthest along?", "Circle 9."],
          "Pre-teach “greatest”. Frame: “9 is the greatest.”", "Use cube towers of 4, 9 and 6.", "Circling 6 (last read). Response: “Which is furthest along?”",
          tell="“Greatest: furthest along.”", tools=[NL()]),
        N("In this problem we check Tiny.", "8 to 2: 7, 6, 5, 4, 3, 2 is 6 jumps. True.", ["Finger on 8.", "Count each jump back to 2: 6.", "Circle True."],
          "Frame: “From 8 to 2 is 6 jumps.”", "Walk a floor number line back.", "Saying 7 (counted 8). Response: “Count when you land.”",
          tell="“Count the jumps.”", reveals="Counts jumps going back. Skip if overloaded.", tools=[NL(jumps=[[8, 2, "6"]])]),
        N("In this problem we find 1 more than 9.", "1 jump right from 9 lands on 10.", ["Find 9.", "1 jump right: 10.", "Circle 10."],
          "Frame: “1 more than 9 is 10.”", "Cubes: 9 and 1 more.", "Circling 8. Response: “More: jump right.”", tell="“1 more: 1 jump right.”",
          reveals="1 more up to 10. Skip if overloaded.", tools=[NL(jumps=[[9, 10, "+1"]])]),
    ],
    "exit": [
        N("In this problem we find 7.", "7 is 7 marks from 0.", ["Finger on 0.", "Count to 7.", "Circle."], "Read the question aloud.", "Read aloud; no prompting.",
          "Circling 6 or 8. Note it.", reveals="Finds a number on the line."),
        N("In this problem we count jumps from 3 to 6.", "4, 5, 6: 3 jumps.", ["Finger on 3.", "Count each landing."], "Read the question aloud.", "Read aloud.",
          "Writing 4. Note it.", reveals="Counts jumps, not numbers."),
    ],
})
