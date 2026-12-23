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
               ("jump", "a jump from one mark to the next")],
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
        dict(stars=3, wide=True, prompt="Nouf says: “From 8 to 2 is 6 jumps.” Circle True or False.", svg=KL(jumps=(8, 2), ring=(8, 2)),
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
           ("jump", "a jump from one mark to the next")],
    words=["“Touch each mark and say the number.”", "“1 more is 1 jump this way. 1 less is 1 jump back.”",
           "“Count the jumps, not the numbers.”", "“How do you know?”"],
    routine="Put a finger on 0, touch each mark, say the number; to count jumps, say 1 at each landing.",
    route=["Track and line side by side: same numbers, boxes or marks.", "Find a number: circle 6.", "We Do 1, partly worked: 0 to 5 are touched; students count on and circle 8.", "1 more (7) and 1 less (5).",
           "Greater numbers are further along: circle a number greater than 6.", "Fill in missing numbers.", "Count the jumps from 8 to 5: 3."],
    ido_watch=["<b>Points between marks:</b> “The number sits on the mark.”", "<b>Counts the start number as a jump:</b> “Count when you land.”"],
    talk="Partner A says a number. Partner B puts a finger on it and says 1 more and 1 less. Swap.",
    wedo_watch=["<b>Writes 6, 7, 8 after 6:</b> “Read the number before the box.”", "<b>Says False for the arrow:</b> “Count the marks from 0.”"],
    stuck="Walk a floor number line (tape on the floor), 1 step for each jump.",
    indep="Check every child's first ★ problem within 2 minutes. Number lines and tracks on every table. Read each question aloud.",
    skip="Protect: circle a number and fill in missing numbers. Leave Nouf's jumps (★★★) until counting jumps is secure.",
    exits=["Circles 7. Shows: finds a number on the line.", "3 jumps. Shows: counts jumps, not numbers."],
    show="Show 8 to 5. “Is it 3 jumps or 4 jumps?” (3: count when you land.)",
    stems="“I start at ___. I count ___ jumps. I land on ___.” “1 more than ___ is ___.” “___ is greater than ___.”",
    support="A big 0 to 10 floor number line, number tracks, cubes.",
)
finish_warm(L, WARM4, "Touch each counter; trace the circle; count back on fingers; count on from 4 with fingers.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: number line, mark, jump.",
                      point="A number line is like a track with marks instead of boxes. Each jump goes 1 number, so 2 to 5 is 3 jumps.",
                      ell="Point to a mark: “This mark is 6.” Jump a finger: “jump”. Students echo each word.",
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
          ["Find 6.", "1 jump right.", "Land on 7."], "Frame: “1 more than 6 is 7.”", "Jump a finger 1 mark.",
          "Writing 5. Response: “More: the numbers get bigger.”", tools=[NL(7, jumps=[[6, 7, "+1"]])]),
        N("In this problem we count the jumps from 8 to 5.", "Each jump is 1 number. We count when we land: 7, 6, 5 is 3 jumps.",
          ["Finger on 8.", "Jump and count: 1 (7), 2 (6), 3 (5).", "Write 3."], "Frame: “I start at 8. I count 3 jumps. I land on 5.”",
          "Walk a floor number line.", "Saying 4 (counted 8). Response: “Count when you land.”", tools=[NL(jumps=[[8, 7, ""], [7, 6, ""], [6, 5, ""]])]),
    ],
    "wedo": [
        N("In this problem we fill in the number line.", "The numbers go up 1 each mark: after 6 comes 7, 8, 9, 10.", ["Read 0 to 6.", "Say the next: 7.", "Write 7, 8, 9, 10."],
          "Frame: “After 6 comes 7.”", "Point to each mark.", "Writing 6 again. Response: “What comes after 6?”", tools=[NL(7, 8, 9, 10)]),
        N("In this problem we find 1 less than 5.", "1 less is 1 jump back, to the left: 4.", ["Find 5.", "1 jump back.", "Circle 4."],
          "Frame: “1 less than 5 is 4.”", "Jump a finger back.", "Circling 6. Response: “Less: jump back.”", tools=[NL(jumps=[[5, 4, "−1"]])]),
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
        N("In this problem we check Nouf.", "8 to 2: 7, 6, 5, 4, 3, 2 is 6 jumps. True.", ["Finger on 8.", "Count each jump back to 2: 6.", "Circle True."],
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

# ---------- 26 Nov additions (QA qw1 w4): per-problem tools + Visual / concrete support card ----------
from lessons import _gd
J = lambda a, b: [[x, x + (1 if b > a else -1), ""] for x in (range(a, b) if b > a else range(a, b, -1))]


def _find(n):
    return dict(concrete=["Lay a floor number line 0 to 10 (tape and number cards).", f"Stand on 0. Step on each mark and say the number up to {n}.",
                          f"Stop on {n}."],
                visual=["Put a finger on 0.", f"Touch each mark and say the number: 0 to {n}.", f"Ring {n}."],
                say=f"“Each number sits on a mark. {n} is {n} jumps from 0.”", tools=[NL_T(0, 10, jumps=J(0, n))])


def _jumps(a, b):
    k = abs(b - a)
    return dict(concrete=["Lay a floor number line 0 to 10.", f"Stand on {a}. Jump to {b}.", f"Say 1 each time you land: {k} jumps."],
                visual=[f"Ring {a} and {b}.", f"Draw a jump for each jump from {a} to {b}.", f"Count the jumps: {k}."],
                say=f"“We count when we land, not where we start. {a} to {b} is {k} jumps.”", tools=[NL_T(0, 10, jumps=J(a, b))])


def _miss(lo, hi, vals):
    return dict(concrete=[f"Lay number cards {lo} to {hi} on a line. Turn {', '.join(map(str, vals))} face down.", "Count along and say each number.",
                          "Turn each card over to check."],
                visual=[f"Point to each mark from {lo}.", "Say the numbers in order.", f"Write {', '.join(map(str, vals))} in the boxes."],
                say="“The numbers go up by 1. Say them in order to find the missing ones.”",
                tools=[NL_T(lo, hi, hide=tuple(vals)), {"k": "numcards", "from": lo, "to": hi, "hide": list(vals)}])


def _onemore(a, more=True):
    b = a + 1 if more else a - 1
    return dict(concrete=[f"Put a counter on {a} on a floor number line.", f"Jump 1 {'forward' if more else 'back'}.", f"Read the mark: {b}."],
                visual=[f"Ring {a}.", f"Draw 1 jump {'right' if more else 'left'}.", f"Write {b}."],
                say=f"“1 {'more' if more else 'less'} is 1 jump {'on' if more else 'back'}. 1 {'more' if more else 'less'} than {a} is {b}.”",
                tools=[NL_T(0, 10, jumps=[[a, b, "+1" if more else "−1"]]), {"k": "numbertrack", "from": 0, "to": 10, "marker": a}])


_SUP = {
    "prereq": [_miss(0, 4, [3]), _onemore(8), _onemore(3, more=False)],
    "ido": [_find(6), _onemore(6), _jumps(8, 5)],
    "wedo": [_miss(0, 10, [7, 8, 9, 10]), _onemore(5, more=False),
             dict(concrete=["Lay a floor number line with only 0 and 10 labeled.", "Step from 0 and count the marks: 1, 2, 3, 4, 5.", "The arrow mark is 5: True."],
                  visual=["Put a finger on 0.", "Count each mark to the arrow: 5."], say="“The arrow is 5 marks from 0, so it points to 5.”",
                  tools=[NL_T(0, 10, labels="ends", hide=(5,))])],
    "youdo": [_find(2),
              dict(concrete=["Put a counter on 8 on a floor number line.", "Step to the right: 9, 10.", "Both are greater than 8."], visual=["Ring 8.", "Ring a number to the right of 8: 9 or 10."],
                   say="“Greater numbers are further along the line, to the right.”", tools=[NL_T(0, 10, jumps=[[8, 9, ""], [9, 10, ""]])]),
              _miss(0, 10, [3, 4, 5]), _miss(2, 8, [4, 5, 6]), _jumps(1, 5),
              dict(concrete=["Put counters on 4, 9 and 6 on a floor number line.", "The one furthest along is the greatest: 9."], visual=["Ring 4, 9 and 6 on the line.", "9 is furthest right."],
                   say="“The further along the line, the greater the number. 9 is the greatest.”", tools=[NL_T(0, 10, jumps=[[0, 4, ""], [0, 6, ""], [0, 9, ""]]), {"k": "compare", "a": 6, "b": 9}]),
              _jumps(8, 2), _onemore(9)],
    "exit": [_find(7), _jumps(3, 6)],
}
for _k, _lst in _SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _g = _p["guide"]
        if not _g.startswith('<div class="gtools"'): _g = _gd(tools=_s["tools"]) + _g
        _p["guide"] = _g + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we count 9 counters.", steps=["Count the top row: 5.", "Count on: 6, 7, 8, 9.", "Write 9."],
        point="The last number we say tells how many: 9.", ell="Frame: “There are 9 counters.”", tier2="Count real counters on a ten frame.",
        watch="Counting the empty box. Say: “Count only the counters.”", tools=[{"k": "tenframe", "count": 9}],
        support=dict(concrete=["Put 9 counters on a ten frame.", "Touch each one once."], visual=["Draw a ten frame with 9 dots.", "1 box is empty: 10 take 1 is 9."],
                     say="“5 on top, 4 below: 9.”", tools=[{"k": "tenframe", "count": 9}])),
    _gd(intro="In this box we find the circle.", steps=["Look at each shape.", "Find the round one.", "Circle it."],
        point="A circle is round. It has no corners.", ell="Frame: “This is a circle.”", tier2="Trace real shapes.",
        watch="Circling the square. Say: “Does it have corners?”", tools=[{"k": "shapes2d", "shapes": ["square", "circle", "triangle"]}],
        support=dict(concrete=["Give a square, circle and triangle block.", "Run a finger around each edge."], visual=["Put a dot on each corner.", "0 dots: the circle."],
                     say="“A circle is round. It has no corners.”", tools=[{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["vertices"]}])),
    _gd(intro="In this box we count back from 5.", steps=["Say 5, 4, 3.", "Say the next number back: 2.", "Write 2."],
        point="Counting back, each number is 1 less.", ell="Frame: “After 3 comes 2 when we count back.”", tier2="Fold down fingers: 5, 4, 3, 2.",
        watch="Writing 4. Say: “We are counting back: 3, then 2.”", tools=[{"k": "numbertrack", "from": 5, "to": 1, "hide": [2]}],
        support=dict(concrete=["Hold up 5 fingers.", "Fold 1 down at a time: 4, 3, 2."], visual=["Draw a track 5 to 1.", "Write 2 in the empty box."],
                     say="“Each step back is 1 less: 5, 4, 3, 2.”", tools=[{"k": "fingers", "n": 5}, {"k": "numbertrack", "from": 5, "to": 1, "marker": 3}])),
    _gd(intro="In this box we add 4 and 2.", steps=["Start at 4.", "Count on 2: 5, 6.", "Write 6."],
        point="4 and 2 make 6: we put the parts together.", ell="Frame: “4 and 2 make 6.”", tier2="Use 4 and 2 cubes.",
        watch="Writing 42 or 2. Say: “Plus means put together.”", tools=[{"k": "fingers", "n": 6}],
        support=dict(concrete=["Put 4 red and 2 yellow counters on a ten frame.", "Count all: 6."], visual=["Draw 4 dots and 2 dots.", "Count all: 6."],
                     say="“4 and 2 more make 6.”", tools=[{"k": "partwhole", "whole": 6, "parts": [4, 2]}, NL_T(0, 10, jumps=[[4, 5, ""], [5, 6, ""]])])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The 0 to 10 number line: the line with the problem's marks, "?" boxes and jumps (the lesson's model: each number is a
# mark, a jump is the space between two marks) first; the number track (a box for each number: the step before the
# line, and the floor line children walk on) second; number cards laid in order and turned over (missing numbers) or a
# cube train from 0 (6 is 6 cubes along) third.
from lessons import set_best, set_support_tools  # noqa: E402
NL = lambda **k: dict({"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all"}, **k)
HOP = lambda a, b, lab="": [[a + i * (1 if b > a else -1), a + (i + 1) * (1 if b > a else -1), lab] for i in range(abs(b - a))]
Q = lambda *v: [{"at": x, "show": "?", "answer": x} for x in v]
TR = lambda m=None, **k: dict({"k": "numbertrack", "from": 0, "to": 10}, **({"marker": m} if m is not None else {}), **k)
NC = lambda hide, lo=0, hi=10: {"k": "numcards", "from": lo, "to": hi, "hide": list(hide)}
FIND = lambda n: [NL(marks=Q(n), jumps=HOP(0, n)), TR(hide=[n]), {"k": "cube", "n": n}]
MORE = lambda a, b: [NL(marks=[a] + Q(b), jumps=HOP(a, b, "+1" if b > a else "−1")), TR(a, hide=[b]), {"k": "cube", "n": a}]
JUMPS = lambda a, b: [NL(marks=[a, b], jumps=HOP(a, b)), TR(a), {"k": "countmat", "n": abs(b - a), "kind": "counter", "layout": "line"}]
MISS = lambda vals, lo=0, hi=10: [dict(NL(marks=Q(*vals)), **{"from": lo, "to": hi}), NC(vals, lo, hi), TR(hide=list(vals), **{"from": lo, "to": hi})]
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 9}, {"k": "flashdots", "n": 9, "style": "tenframe", "seconds": 2}, {"k": "fingers", "n": 9}],
        [{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["vertices"]}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        [{"k": "numbertrack", "from": 5, "to": 1, "hide": [2], "marker": 3}, {"k": "fingers", "n": 5}, NL(jumps=HOP(5, 2), marks=Q(2))],
        [{"k": "tenframe", "count": 4, "count2": 2}, NL(jumps=HOP(4, 6), marks=Q(6)), {"k": "fingers", "n": 6}],
    ],
    "prereq": [MISS([3], 0, 4), MORE(8, 9), MORE(3, 2)],
    "ido": [FIND(6), MORE(6, 7), JUMPS(8, 5)],
    "wedo": [MISS([7, 8, 9, 10]), MORE(5, 4), [NL(labels="ends", marks=Q(5)), TR(5), {"k": "cube", "n": 5}]],
    "youdo": [FIND(2), [NL(marks=[8], jumps=HOP(8, 10)), TR(8), {"k": "compare", "a": 9, "b": 8}], MISS([3, 4, 5]), MISS([4, 5, 6], 2, 8), JUMPS(1, 5),
              [NL(marks=[4, 6, 9]), {"k": "cube", "towers": [4, 9, 6]}, TR(9)], JUMPS(8, 2), MORE(9, 10)],
    "exit": [FIND(7), JUMPS(3, 6)],
})
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 9}, {"k": "tenframe", "count": 9}),
        ({"k": "patternblocks", "pieces": ["square", "triangle"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["vertices"]}),
        ({"k": "fingers", "n": 5}, {"k": "numbertrack", "from": 5, "to": 1, "marker": 3}),
        ({"k": "tenframe", "count": 4, "count2": 2}, NL(jumps=HOP(4, 6))),
    ],
    "prereq": [(NC([3], 0, 4), dict(NL(marks=Q(3)), to=4)), (TR(8), NL(jumps=HOP(8, 9, "+1"))), (TR(3), NL(jumps=HOP(3, 2, "−1")))],
    "ido": [(TR(0), NL(jumps=HOP(0, 6))), (TR(6), NL(jumps=HOP(6, 7, "+1"))), (TR(8), NL(jumps=HOP(8, 5)))],
    "wedo": [(NC([7, 8, 9, 10]), NL(marks=Q(7, 8, 9, 10))), (TR(5), NL(jumps=HOP(5, 4, "−1"))), (TR(0), NL(labels="ends", marks=Q(5)))],
    "youdo": [(TR(0), NL(jumps=HOP(0, 2))), (TR(8), NL(jumps=HOP(8, 10))), (NC([3, 4, 5]), NL(marks=Q(3, 4, 5))), (NC([4, 5, 6], 2, 8), dict(NL(marks=Q(4, 5, 6)), **{"from": 2, "to": 8})),
              (TR(1), NL(jumps=HOP(1, 5))), ({"k": "cube", "towers": [4, 9, 6]}, NL(marks=[4, 6, 9])), (TR(8), NL(jumps=HOP(8, 2))), (TR(9), NL(jumps=HOP(9, 10, "+1")))],
    "exit": [(TR(0), NL(jumps=HOP(0, 7))), (TR(3), NL(jumps=HOP(3, 6)))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='point', prompt='Point to the circle.', at='middle', correct_when='Points to the circle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['square', 'circle', 'triangle'], 'show': ['vertices']}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[1, 2, 3], answer=2, correct_when='Points to or taps 2: 2', tool={'k': 'numbertrack', 'from': 5, 'to': 1, 'hide': [2], 'marker': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'tenframe', 'count': 4, 'count2': 2}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'numberline', 'from': 0, 'to': 4, 'step': 1, 'labels': 'all', 'marks': [{'at': 3, 'show': '?', 'answer': 3}]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [8, {'at': 9, 'show': '?', 'answer': 9}], 'jumps': [[8, 9, '+1']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [3, {'at': 2, 'show': '?', 'answer': 2}], 'jumps': [[3, 2, '−1']]}),
    ],
    "ido": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[5, 6, 7], answer=6, correct_when='Points to or taps 6: 6', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [{'at': 6, 'show': '?', 'answer': 6}], 'jumps': [[0, 1, ''], [1, 2, ''], [2, 3, ''], [3, 4, ''], [4, 5, ''], [5, 6, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [6, {'at': 7, 'show': '?', 'answer': 7}], 'jumps': [[6, 7, '+1']]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many jumps with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [8, 5], 'jumps': [[8, 7, ''], [7, 6, ''], [6, 5, '']]}),
    ],
    "wedo": [
        dict(mode='say', prompt='Say the numbers.', frame='7, 8, 9, ___', correct_when='Says it (or points while the adult says it): 7, 8, 9, 10', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [{'at': 7, 'show': '?', 'answer': 7}, {'at': 8, 'show': '?', 'answer': 8}, {'at': 9, 'show': '?', 'answer': 9}, {'at': 10, 'show': '?', 'answer': 10}]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[3, 4, 5], answer=4, correct_when='Points to or taps 4: 4', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [5, {'at': 4, 'show': '?', 'answer': 4}], 'jumps': [[5, 4, '−1']]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): True: 5 marks from 0.', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'ends', 'marks': [{'at': 5, 'show': '?', 'answer': 5}]}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[1, 2, 3], answer=2, correct_when='Points to or taps 2: 2', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [{'at': 2, 'show': '?', 'answer': 2}], 'jumps': [[0, 1, ''], [1, 2, '']]}),
        dict(mode='point', prompt='Point to a number greater than 8.', correct_when='Points to 9 or 10', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [8], 'jumps': [[8, 9, ''], [9, 10, '']]}),
        dict(mode='say', prompt='Say the numbers.', frame='3, 4, ___', correct_when='Says it (or points while the adult says it): 3, 4, 5', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [{'at': 3, 'show': '?', 'answer': 3}, {'at': 4, 'show': '?', 'answer': 4}, {'at': 5, 'show': '?', 'answer': 5}]}),
        dict(mode='say', prompt='Say the numbers.', frame='4, 5, ___', correct_when='Says it (or points while the adult says it): 4, 5, 6', tool={'k': 'numberline', 'from': 2, 'to': 8, 'step': 1, 'labels': 'all', 'marks': [{'at': 4, 'show': '?', 'answer': 4}, {'at': 5, 'show': '?', 'answer': 5}, {'at': 6, 'show': '?', 'answer': 6}]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many jumps with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [1, 5], 'jumps': [[1, 2, ''], [2, 3, ''], [3, 4, ''], [4, 5, '']]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[8, 9, 10], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [4, 6, 9]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Nouf right?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): True: 6 jumps.', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [8, 2], 'jumps': [[8, 7, ''], [7, 6, ''], [6, 5, ''], [5, 4, ''], [4, 3, ''], [3, 2, '']]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[9, 10, 11], answer=10, correct_when='Points to or taps 10: 10', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [9, {'at': 10, 'show': '?', 'answer': 10}], 'jumps': [[9, 10, '+1']]}),
    ],
    "exit": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[6, 7, 8], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [{'at': 7, 'show': '?', 'answer': 7}], 'jumps': [[0, 1, ''], [1, 2, ''], [2, 3, ''], [3, 4, ''], [4, 5, ''], [5, 6, ''], [6, 7, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many jumps with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [3, 6], 'jumps': [[3, 4, ''], [4, 5, ''], [5, 6, '']]}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402
_FIND_NP = lambda n: dict(mode='tap', card='number', prompt='Point to the right number.', choices=[n - 1, n, n + 1], answer=n, correct_when=f'Points to or taps {n}: {n}',
                          tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [{'at': n, 'show': '?', 'answer': n}], 'jumps': HOP(0, n)})
# decision 7: a partly worked We Do 1 (the I Do 1 type): the marks 0 to 5 are already touched (dots); students count on and circle 8
add_problem(L, "wedo", dict(wide=True, prompt="Circle the number 8.", svg=KL(dots=(0, 1, 2, 3, 4, 5)), work=fr("0, 1, 2, 3, 4, 5. Keep counting."), a="8",
                            notes="Partly worked: the marks 0 to 5 are touched (dots). Students count on 6, 7, 8 and circle 8."),
            dict(intro="In this problem we finish the last step.", point="The dots show 0 to 5 are counted. Count on along the marks: 6, 7, 8. Circle 8.",
                 steps=["Read the line: 0, 1, 2, 3, 4, 5.", "Finger on 5. Touch the next marks: 6, 7, 8.", "Students circle 8."],
                 say="“0 to 5 are done. Keep counting. Stop on 8.”", student="“This mark is 8.”",
                 ell="Frame: “This mark is 8.”", tier2="Walk a floor number line from 5 to 8.", watch="Circling between marks. Response: “The number is on the mark.”",
                 stuck="Reteach the prerequisite: count to 10 in order. Point along a number track: 0, 1, 2 ... 10.", tools=[NL_T(0, 10, jumps=J(5, 8))]),
            _find(8), best=FIND(8), tools=(TR(5), NL(jumps=HOP(0, 8))), nopencil=_FIND_NP(8), at=0)
# decision 7: 3 ★ problems of one type in a row (circle the number: the I Do 1 type): 2, and new 4 and 9. Greater than 8 and the missing numbers follow.
for _at, _n in ((1, 4), (2, 9)):
    add_problem(L, "youdo", dict(stars=1, wide=True, prompt=f"Circle the number {_n}.", svg=KL(), a=str(_n)),
                dict(intro=f"In this problem we find {_n}.", point=f"★ {_n} is {_n} marks from 0.", steps=["Finger on 0.", f"Touch 0 to {_n}.", f"Circle {_n}."],
                     tell="“Start at 0.”", ell=f"Frame: “This mark is {_n}.”", tier2="Count along with a finger.",
                     watch=f"Circling {_n + 1}. Response: “Start at 0. Touch each mark.”",
                     stuck="Reteach the prerequisite: count to 10 in order. Point along a number track: 0, 1, 2 ... 10.", tools=[NL()]),
                _find(_n), best=FIND(_n), tools=(TR(0), NL(jumps=HOP(0, _n))), nopencil=_FIND_NP(_n), at=_at)
_C = "Reteach the prerequisite: count to 10 in order. Point along a number track: 0, 1, 2 ... 10."
_M = "Reteach the prerequisite: 1 more and 1 less on a track. Jump a finger 1 box forward, then 1 box back."
_J = "Reteach the prerequisite: count jumps. Walk a floor number line and say 1 number each time you land."
fill_teacher(L, {
    "prereq": [("“0, 1, 2. What comes next?”", _C), ("“Say 8. What is 1 more?”", "Reteach the prerequisite: 1 more. Build 8 cubes and add 1."),
               ("“Say 3. What is 1 less?”", "Reteach the prerequisite: 1 less. Build 3 cubes and take 1 away.")],
    "ido": [(None, _C), ("“Find 6. Jump 1 to the right.”", _M), ("“Finger on 8. Count when you land.”", _J)],
    "wedo": [(None, None), ("“What comes after 6?”", _C), ("“Find 5. Jump 1 back.”", _M), ("“Count the marks from 0.”", _C)],
    "youdo": [(None, _C), (None, None), (None, None), (None, "Reteach the prerequisite: greater. Build towers of 8 and 9 cubes: 9 is taller."), (None, _C), (None, _C), (None, _J),
              (None, "Reteach the prerequisite: greater. Build towers of 4, 9 and 6 cubes."), (None, _J), (None, _M)],
    "exit": [("“Read it yourself. Start at 0.”", _C), ("“Read it yourself. Count when you land.”", _J)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Circle the number" problems
