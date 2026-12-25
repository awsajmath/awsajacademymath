"""Kindergarten · Count objects.
Sources: WRM Y1 Autumn Block 1 (Place value within 10) Step 2 teaching slides, worksheet, answers, instructional assistant pre-teach and its
Guide D teaching guide (Curriculum Hub). Kindergarten support-block lesson: count up to 10 objects. Touch each one once,
say the numbers in order, start at 1, and the last number said is the total. A full-looking frame is not always 10:
count it. Test format added (CCSS K Counting & Cardinality test Q3): count a picture set and WRITE the numeral.
Pictures are our own (cubes in a line, apples, crayons, cars in a ten frame, counters). Year build yb43 (24 Nov)."""
import svg
from defs._k_w09 import trk
from defs._yb43 import (N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, nc, W, calc, mc, choices, tf1, group, labeled,
                        rods, cubes, plates4, svgw, RED, YEL, INK)
from defs._yb40 import shape, turn


def line(kind, n, s=62, gap=12):
    """n things in one line (count from the left)."""
    if kind == "cube":
        return nc(cubes(n, s=int(s * 0.8), per=n, gap=gap))
    return nc(group(kind, n, s=s, per=n, gap=gap))


def cars_frame(n, cols=5, rows=2, cell=78):
    """a frame of cols x rows spaces with a car in the first n spaces (Noor's cars)."""
    from defs._cc_b1 import obj
    b = ""
    for i in range(cols * rows):
        x, y = 4 + (i % cols) * cell, 4 + (i // cols) * cell
        b += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
        if i < n:
            b += obj("car", x + cell / 2, y + cell / 2, cell * 0.78)
    return nc(svg._svg(8 + cols * cell, 8 + rows * cell, b))


def crayons(n, per=4, s=84):
    """n crayons in columns (2 columns of 4 for 8)."""
    return nc(group("crayon", n, s=s, per=per, gap=14))


def one(kind, s=120):
    return nc(svgw(s + 10, s + 10, shape(kind, 5 + s / 2, 5 + s / 2, s)))


DRAW = W(svg._svg(440, 250, '<rect x="4" y="4" width="432" height="242" rx="12" fill="white" stroke="#222" stroke-width="2.4"/>'))
LAST = "The last number I said was {B}."
TOT = "There are {B} in total."

WARM4 = [
    Wm(wq("Count the stars.", nc(group("star", 5, s=56, per=5)), "{B}"), "5", "Count the stars.", "Counting", "fluency"),
    Wm(wq("Count the corners.", one("triangle"), "{B}"), "3", "How many corners does a triangle have?", "Shape", "last term"),
    Wm(wq("What comes next?", trk([17, 18, 19, None], cell=64, h=60, fs=30)), "20", "17, 18, 19, ___", "Counting", "last week"),
    Wm(wq("Write the number.", rods(2, 3, s=24), "{B}"), "23", "2 tens and 3 ones. Write the number.", "Place value", "last week"),
]

L = dict(
    id="K_Count_objects", warm_h=30, check_h=48,
    tools=["objects", "counters", "tenframe", "numbertrack"],
    grade="Kindergarten",
    title="Count objects",
    ican="I can count up to 10 objects. I touch each one once.",
    ccss="K.CC.B.4, K.CC.B.5",
    wrm="WRM Year 1 · Autumn Block 1 · Step 2",
    prereq=[
        dict(q=wq("What comes after 8?", trk([6, 7, 8, None], cell=64, h=60, fs=30)), a="9", slide="6, 7, 8, ___"),
        dict(q=wq("Count the dots.", nc(svg.dots(5, per_row=5, r=16, gap=44)), "{B}"), a="5", slide="Count the dots."),
        dict(q=wq("Count the cubes.", line("cube", 4, s=60), "{B}"), a="4", slide="Count the cubes."),
    ],
    intro=dict(
        vocab=[("count", "say 1 number for each one"), ("total", "how many there are"), ("last", "at the end")],
        svg=line("cube", 6, s=56),
        rule="Start at 1. Touch each one once. Say the numbers in order. The last number you say is the total.",
        stem="The last number I said was ___, so there are ___ in total.",
    ),
    ido=[
        dict(wide=True, prompt="Count the cubes. Touch each one.", svg=line("cube", 6, s=64), work=frs(LAST, TOT), a="6; 6",
             notes="Touch each cube: 1, 2, 3, 4, 5, 6. The last number is 6, so there are 6 in total."),
        dict(wide=True, prompt="Count the apples from the left. Then count from the right.", svg=line("apple", 4, s=70), work=fr("There are {B} apples."),
             a="4 (the same both ways)", notes="Left: 1, 2, 3, 4. Right: 1, 2, 3, 4. Same total: the order does not change it."),
    ],
    wedo=[
        dict(wide=True, prompt="Dhiyab counts: “0, 1, 2, 3, 4, 5, 6.” Dhiyab says there are 6 apples. Circle True or False.",
             svg=line("apple", 7, s=54), work=TF + fr("There are {B} apples."), a="False. There are 7 apples.",
             notes="Dhiyab started at 0. We start at 1. Count again: 1 to 7."),
        dict(prompt="Count the counters.", svg=tf1(9, cell=56), work=fr("{B}"), a="9",
             notes="Count along the top row, then the bottom row. 1 space is empty: 9."),
        dict(prompt="Count the crayons. Write the number.", svg=crayons(8), work=fr("{B}"), a="8",
             notes="This is an assessment question. Touch each crayon. The last number is 8. Write 8."),
        dict(wide=True, prompt="Noor says: “There are 10 cars.” Circle True or False.", svg=cars_frame(9), work=TF + fr("There are {B} cars."),
             a="False. There are 9 cars.", notes="The frame has 10 spaces, but 1 is empty. Count the cars: 9."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the balls. Write the number.", svg=line("ball", 5, s=66), work=fr("{B}"), a="5"),
        dict(stars=1, prompt="Count the bears. Write the number.", svg=nc(group("bear", 7, s=62, per=4)), work=fr("{B}"), a="7"),
        dict(stars=1, prompt="Count the counters. Write the number.", svg=tf1(10, cell=54), work=fr("{B}"), a="10"),
        dict(stars=2, prompt="Count the frogs. Write the number.", svg=nc(group("frog", 8, s=62, per=4)), work=fr("{B}"), a="8"),
        dict(stars=2, prompt="Draw 6 counters.", svg=DRAW, a="6 counters"),
        dict(stars=2, prompt="Circle the group with 7.", svg=labeled([nc(group("star", 6, s=40, per=3)), nc(group("star", 7, s=40, per=3)),
                                                                       nc(group("star", 8, s=40, per=3))], gap=50),
             work=choices(["A", "B", "C"]), a="B"),
        dict(stars=3, wide=True, prompt="Rami says: “The frame is full, so there are 10.” Circle True or False.", svg=cars_frame(8, cols=4, rows=2),
             work=TF + fr("There are {B} cars."), a="False. There are 8 cars."),
    ],
    exit=[
        dict(wide=True, prompt="Count the crayons.", svg=crayons(7, per=4), work=frs(LAST, TOT), a="7; 7"),
        dict(wide=True, prompt="1 space is empty. How many counters?", svg=tf1(9, cell=56), work=fr("There are {B} counters."), a="9"),
    ],
)
L["student_intro"] = "In this lesson we will count objects to 10. We touch each one once. The last number we say is the total."
finish_warm(L, WARM4, "Touch each star once; trace the triangle and count its corners; point along a number track; count the tens in 10s, then the ones.")

L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 1 · Step 2 · Count objects"
L["guide_url"] = "https://drive.google.com/file/d/1vMc_3-HULBavZj7V2KqNetADDZU739N8/view"
L["guide"] = guide(
    one="To count, touch each object once and say the numbers in order from 1; the last number you say is the total: “The last number I said was ___, so there are ___ in total.”",
    dnm="start at 1, not 0. One touch, one number. The last number is the total: do not count again. A full-looking frame is not always 10: count it.",
    model="Objects in a line, touched and moved as they are counted; a ten frame to organize the count.",
    avoid="Comparing numbers (a later step). Counting past 10.",
    strands=["counting (fluency)", "shape (last term)", "counting (last week)", "place value (last week)"],
    checks=["What comes after 8? 9.", "Count 5 dots.", "Count 4 cubes in a line."],
    gate="if a child cannot say 1 to 10 in order, counting objects will not be right. Chant 1 to 10 and run the instructional assistant pre-teach (count up to 5 objects in a line) first.",
    vocab=[("count", "say 1 number for each one"), ("total", "how many there are"), ("last", "at the end")],
    words=["“Touch each one as you count.”", "“What was the last number you said?”", "“How many are there in total?”",
           "“Do you agree with Dhiyab? Where did the count go wrong?”"],
    routine="Line it up, touch it, say the number, say the total.",
    route=["Count to 10 together.", "Count 6 cubes in a line: touch and move each one.", "Say the stem: the last number is the total.",
           "Count the same apples from the other end: same total.", "Fix Dhiyab's count (start at 1). Count a ten frame with 1 empty space."],
    ido_watch=["<b>Skips or counts one twice:</b> “Line them up. One touch, one number. Move each one as you count.”",
               "<b>Counts again to answer “how many?”:</b> “The last number you said is the total.”"],
    talk="Partner A touches each object. Partner B says the numbers. Both say: “The last number I said was ___, so there are ___ in total.” Swap.",
    wedo_watch=["<b>Starts at 0 like Dhiyab:</b> “We start at 1. Point to the first apple: one.”",
                "<b>Says a full-looking frame is 10:</b> “Count it. Do not guess from the look.”"],
    stuck="Count within 5 first. Put real objects on the picture and move each one to the side as you count it.",
    indep="Check every student's first ★ problem within 2 minutes. Keep counters and cubes on the tables. Read each question aloud.",
    skip="Protect: touch-count to 10 and write the total. Leave the frame problems (★★★) until one-to-one counting is secure.",
    exits=["7 crayons: counts one-to-one and says the total with the stem.", "9: counts the frame; does not say 10 from the look."],
    show="Show Noor's 10-space frame with 1 car missing. “Noor thinks there are 10. Count it. How many cars? What went wrong?” (9)",
    stems="“The last number I said was ___, so there are ___ in total.” “I start counting at 1.” “The total is the same.”",
    support="Counters, cubes, a ten frame, real objects to line up and move.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: count, total, last.",
                      point="We say one number for each object, in order, so the last number tells how many there are: that is the total.",
                      ell="Touch a cube for each number: “count.” Sweep a hand over all: “total.” Point to the end cube: “last.”",
                      student="“The last number I said was 6, so there are 6 in total.” Rehearse: choral, partner, on your own.",
                      tier2="Line up real cubes. Touch and move each one as you count, so none is missed or counted twice.")

_KINDS = {"apple", "ball", "car", "teddy", "star", "flower", "fish", "cup", "spoon", "cube", "sock", "leaf"}
_KMAP = {"bear": "teddy"}
OB = lambda kind, n: ({"k": "objects", "kind": _KMAP.get(kind, kind), "n": n} if _KMAP.get(kind, kind) in _KINDS
                      else {"k": "counters", "n": n, "label": f"Counters: {n} {kind}s"})
TFR = lambda n: {"k": "tenframe", "count": n}
CT = lambda n: {"k": "counters", "n": n}
NT = lambda a, b: {"k": "numbertrack", "from": a, "to": b}
attach(L, {
    "prereq": [
        N("In this problem we say the number after 8.", "The numbers go in order: after 8 comes 9.", ["Say 6, 7, 8.", "Say the next number.", "Write 9."],
          "Frame: “After 8 comes 9.”", "Point along a number track.", "Writing 7. Response: “After means the next one.”", tools=[NT(1, 10)],
          stuck="Gate: if 1 to 10 in order is not secure, chant it daily and run the instructional assistant pre-teach."),
        N("In this problem we count 5 dots.", "One number for each dot: the last number is 5.", ["Touch each dot.", "Say 1 to 5.", "Write 5."],
          "Frame: “There are 5 dots.”", "Put a counter on each dot.", "Counting a dot twice. Response: “One touch, one number.”", tools=[CT(5)]),
        N("In this problem we count 4 cubes in a line.", "Count from the first cube to the last: 4.", ["Start at the first cube.", "Touch each one: 1, 2, 3, 4.", "Write 4."],
          "Frame: “There are 4 cubes.”", "Line up real cubes.", "Saying 5 (one extra number). Response: “Stop when you touch the last cube.”", tools=[OB("cube", 4)]),
    ],
    "ido": [
        N("In this problem we count 6 cubes in a line.", "One touch, one number, in order from 1. The last number we say, 6, is how many there are.",
          ["Start at 1.", "Touch each cube once: 1, 2, 3, 4, 5, 6.", "The last number is 6.", "Say: “There are 6 in total.”"],
          "Point to the last cube: “last.” Frame: “The last number I said was 6, so there are 6 in total.”", "Move each cube to the side as you count it.",
          "Counting all again to say how many. Response: “The last number you said is the total.”",
          say="“Touch each one as you count. What was the last number you said?”", student="“The last number I said was 6, so there are 6 in total.”",
          tools=[OB("cube", 6), CT(6)]),
        N("In this problem we count the apples 2 ways.", "Each apple gets one number either way, so the total is the same: 4. The order does not change the total.",
          ["Count from the left: 1, 2, 3, 4.", "Count from the right: 1, 2, 3, 4.", "Same total: 4."],
          "Frame: “The total is the same.”", "Count real apples or counters both ways.", "Thinking the total changes. Response: “Count again the other way. Is it still 4?”",
          tools=[OB("apple", 4)]),
    ],
    "wedo": [
        N("In this problem Dhiyab starts counting at 0.", "We start at 1, so the first apple is 1. Dhiyab's 0 makes the last apple 6, not 7.",
          ["Point to the first apple: 1.", "Touch each apple: 1 to 7.", "Dhiyab is wrong: circle False.", "Write 7."],
          "Frame: “I start counting at 1. There are 7 apples.”", "Count real counters, starting at 1.", "Agreeing with Dhiyab. Response: “What is the first number we say? 1.”",
          tools=[OB("apple", 7)]),
        N("In this problem we count counters on a ten frame.", "The frame keeps the count in order: top row, then bottom row. 1 space is empty, so 9.",
          ["Count the top row: 1 to 5.", "Count on the bottom row: 6 to 9.", "Write 9."], "Frame: “There are 9 counters.”",
          "Put real counters on a ten frame.", "Writing 10 (the spaces). Response: “Count the counters, not the spaces.”", tools=[TFR(9)]),
        N("In this problem we count crayons and write the number. This is an assessment question.", "Touch each crayon once; the last number, 8, is the total. We write it as a numeral.",
          ["Touch the first crayon: 1.", "Count each one: 1 to 8.", "Write 8 in the box."], "Frame: “There are 8 crayons.” Write 8.",
          "Cross each crayon lightly as you count it.", "Writing 7 (missed one). Response: “Did you touch every crayon?”", tools=[OB("crayon", 8)]),
        N("In this problem Noor says there are 10 cars.", "The frame has 10 spaces, but 1 is empty. We count the cars, not the spaces: 9.",
          ["Count the cars: 1 to 9.", "1 space is empty.", "Circle False.", "Write 9."], "Frame: “Noor is wrong. There are 9 cars.”",
          "Put a counter on each car.", "Saying 10 from the look. Response: “Count it. Is every space full?”", tools=[TFR(9)]),
    ],
    "youdo": [
        N("In this problem we count 5 balls.", "One touch, one number: the last number is 5.", ["Touch each ball.", "Say 1 to 5.", "Write 5."],
          "Frame: “There are 5 balls.”", "Put a counter on each ball.", "Missing a ball. Response: “Start at the left. Go along.”",
          tell="“Start at 1. Touch each ball once.”", tools=[OB("ball", 5)]),
        N("In this problem we count 7 bears in 2 rows.", "Count the top row, then go on with the bottom row: 7.", ["Count the top row: 1 to 4.", "Go on: 5, 6, 7.", "Write 7."],
          "Frame: “There are 7 bears.”", "Cross each bear lightly as you count.", "Starting again at 1 on the bottom row. Response: “Keep going: 5, 6, 7.”",
          tell="“Top row first. Then keep counting.”", tools=[OB("bear", 7)]),
        N("In this problem we count a full ten frame.", "Every space has a counter, so we count 10.", ["Count the top row: 1 to 5.", "Go on: 6 to 10.", "Write 10."],
          "Frame: “There are 10 counters.”", "Real counters on a ten frame.", "Writing 5 (one row). Response: “Count both rows.”",
          tell="“Count both rows.”", tools=[TFR(10)]),
        N("In this problem we count 8 frogs.", "One touch, one number: the last number is 8.", ["Count the top row: 1 to 4.", "Go on: 5 to 8.", "Write 8."],
          "Frame: “There are 8 frogs.”", "Cross each frog as you count.", "Counting a frog twice. Response: “Cross it when you count it.”",
          tell="“Cross each frog when you count it.”", tools=[OB("frog", 8)]),
        N("In this problem we draw 6 counters.", "We draw one counter for each number: stop at 6.", ["Say 1, draw 1.", "Say 2, draw 1 more.", "Stop at 6.", "Count to check."],
          "Frame: “I drew 6 counters.”", "Put 6 real counters down first, then draw them.", "Drawing too many. Response: “Say a number for each one. Stop at 6.”",
          tell="“Say a number each time you draw. Stop at 6.”", tools=[CT(6)]),
        N("In this problem we find the group with 7.", "Count each group: 6, 7, 8. B has 7.", ["Count A: 6.", "Count B: 7.", "Count C: 8.", "Circle B."],
          "Frame: “B has 7.”", "Count one group at a time; cover the others.", "Circling C (looks big). Response: “Count each group.”",
          tell="“Count every group before you circle.”", tools=[OB("star", 7)]),
        N("In this problem Rami says the full frame has 10.", "★★★ This frame has only 8 spaces. It is full, but we count: 8, not 10.",
          ["Count the cars: 1 to 8.", "Circle False.", "Write 8."], "Frame: “Rami is wrong. There are 8 cars.”", "Put a counter on each car.",
          "Saying 10 because it is full. Response: “Count it. Do not guess.”", tell="“Full does not always mean 10. Count it.”",
          reveals="Counts instead of judging by the look. Skip if overloaded.", tools=[CT(8)]),
    ],
    "exit": [
        N("In this problem we count 7 crayons and say the total.", "The last number said is the total: 7.", ["Touch each crayon.", "Write 7 and 7."],
          "Read the stem aloud.", "Read aloud; no prompting.", "Writing 8 (counted one twice). Note it.", reveals="Counts one-to-one and says the total."),
        N("In this problem we count a ten frame with 1 empty space.", "Count the counters: 9, not 10.", ["Count the counters.", "Write 9."],
          "Read the question aloud.", "Read aloud.", "Writing 10 from the look. Note it.", reveals="Counts the frame; a full-looking frame is not always 10."),
    ],
})

# ---- 26 Nov (qw7 b08): Visual / concrete support card on every problem, warm-up teacher wording and tools


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = gd(**{**p["guide"].kw, "support": s})


def CO(n, what, kind, extra=None):
    """count n objects: move each one, then draw dots on a ten frame"""
    return S([f"Put {n} real {what} (or counters) in a line.", "Touch and move each one to the side as you say a number.", f"The last number is the total: {n}."],
             [f"Draw a dot for each of the {n} {what} on a ten frame.", "Check off each dot as you count."],
             f"“One touch, one number. The last number I said was {n}, so there are {n} in total.”", [OB(kind, n), TFR(n)] + (extra or []))


L["exit"][0]["guide"] = gd(**{**L["exit"][0]["guide"].kw, "tools": [OB("crayon", 7)]})
L["exit"][1]["guide"] = gd(**{**L["exit"][1]["guide"].kw, "tools": [TFR(9)]})
add_support(L, {
    "prereq": [
        S(["Build cube towers of 6, 7 and 8 in a row.", "Build the next tower: 1 more cube. Count: 9."], ["Draw the track 6, 7, 8, ___.", "Jump on 1 box: 9."],
          "“After 8 comes 9: 1 more.”", [{"k": "numbertrack", "from": 6, "to": 9, "hide": [9]}]),
        S(["Put a counter on each dot.", "Move each counter off as you count: 1 to 5."], ["Draw the 5 dots.", "Check off each dot as you count."], "“One touch, one number: 5.”",
          [{"k": "dotcards", "n": 5, "layout": "line"}, CT(5)]),
        CO(4, "cubes", "cube"),
    ],
    "ido": [
        CO(6, "cubes", "cube"),
        S(["Put 4 apples or counters in a line.", "Count from the left: 1 to 4.", "Count again from the right: 1 to 4."], ["Draw 4 dots in a line.", "Number them from the left, then from the right."],
          "“Each apple gets one number either way, so the total is the same: 4.”", [OB("apple", 4)]),
    ],
    "wedo": [
        S(["Put 7 counters in a line.", "Count from 1: the first counter is 1.", "The last counter is 7."], ["Draw 7 dots.", "Write 1 under the first dot. Number them to 7."],
          "“We start at 1, not 0. There are 7 apples, so Dhiyab is wrong.”", [OB("apple", 7), {"k": "numbertrack", "from": 0, "to": 10, "marker": 1}]),
        S(["Put 9 counters on a ten frame.", "Count the top row: 1 to 5. Go on: 6 to 9.", "Point to the empty space: no counter, no number."], ["Draw a ten frame with 9 dots.", "Check off each dot as you count."],
          "“We count the counters, not the spaces: 9.”", [TFR(9)]),
        CO(8, "crayons", "crayon"),
        S(["Put a toy car on 9 spaces of a ten frame.", "Count the cars: 1 to 9.", "Point to the empty space."], ["Draw the frame with 9 cars as dots.", "Check off each dot. 1 space has no dot."],
          "“10 spaces, but only 9 cars. We count the cars: 9. Noor is wrong.”", [TFR(9), OB("car", 9)]),
    ],
    "youdo": [
        CO(5, "balls", "ball"),
        CO(7, "bears", "teddy"),
        S(["Put 10 counters on a ten frame.", "Count the top row: 1 to 5. Go on: 6 to 10."], ["Draw a full ten frame.", "Check off each dot as you count."], "“Both rows are full: 10.”", [TFR(10)]),
        CO(8, "frogs", "frog"),
        S(["Put down 6 counters, saying a number for each.", "Stop at 6.", "Then draw them one at a time."], ["Draw a ten frame.", "Draw 1 dot for each number: 1 to 6. Stop."],
          "“Say a number each time you draw. Stop at 6.”", [CT(6), TFR(6)]),
        S(["Put counters on each star in group A, then B, then C.", "Count each group: 6, 7, 8."], ["Ring each group.", "Write how many under each ring."],
          "“B has 7. Count every group, do not guess from the look.”", [OB("star", 7), TFR(7)]),
        S(["Put a toy car in each space of a frame of 8.", "Count the cars: 1 to 8."], ["Draw 2 rows of 4 boxes with a dot in each.", "Check off each dot as you count: 8."],
          "“The frame is full, but it has only 8 spaces. Count it: 8, not 10.”", [CT(8), OB("car", 8)]),
    ],
    "exit": [
        CO(7, "crayons", "crayon"),
        S(["Put 9 counters on a ten frame.", "Count the counters: 1 to 9."], ["Draw a frame with 9 dots.", "Check off each dot as you count."], "“1 space is empty, so it is 9, not 10.”", [TFR(9)]),
    ],
})

L["warm4_guides"] = [
    gd(intro="In this box we count 5 stars.", steps=["Touch each star once.", "Say 1 to 5.", "Write 5."],
       point="The last number we say tells how many: 5.", ell="Frame: “There are 5 stars.”",
       tier2="Put a counter on each star as you count.", watch="Counting a star twice. Response: “Touch each star once.”",
       tools=[OB("star", 5)],
       support=S(["Put 5 counters in a line.", "Move each one as you count: 1 to 5."], ["Draw 5 dots.", "Check off each dot as you count."],
                 "“The last number tells how many: 5.”", [OB("star", 5), TFR(5)])),
    gd(intro="In this box we count the corners of a triangle.", steps=["Touch each corner.", "Count: 1, 2, 3.", "Write 3."],
       point="A corner is where 2 sides meet. A triangle has 3 corners.", ell="Frame: “A triangle has 3 corners.”",
       tier2="Put a counter on each corner.", watch="Counting a corner twice. Response: “Start at the top. Go around once.”",
       tools=[{"k": "shapes2d", "shape": "triangle", "show": ["vertices"]}],
       support=S(["Hold a triangle block.", "Put a counter on each corner. Count: 3."], ["Draw a triangle.", "Dot each corner. Count the dots: 3."],
                 "“3 sides meet at 3 corners.”", [{"k": "shapes2d", "shape": "triangle", "show": ["vertices"]}])),
    gd(intro="In this box we count on from 17.", steps=["Say 17, 18, 19.", "Say the next number: 20.", "Write 20."],
       point="After 19 the ones fill a new ten: 20.", ell="Frame: “17, 18, 19, 20.”",
       tier2="Point along a number track.", watch="Writing 110 or 10. Response: “After 19 comes twenty.”",
       tools=[NT(17, 20)],
       support=S(["Fill 1 ten frame and put 9 on the next: 19.", "Add 1 more: both frames full, 20."], ["Draw the track 17, 18, 19, ___.", "Jump on 1 box: 20."],
                 "“1 more than 19 makes 2 full tens: 20.”", [{"k": "numbertrack", "from": 17, "to": 20, "hide": [20]}, {"k": "tenframe", "count": 20, "frames": 2}])),
    gd(intro="In this box we write the number for 2 tens and 3 ones.", steps=["Touch each rod: 10, 20.", "Count on the ones: 21, 22, 23.", "Write 23."],
       point="A rod is 1 ten. Count the tens first, then count on the ones.", ell="Frame: “2 tens and 3 ones is 23.”",
       tier2="Lay real rods and cubes on the picture.", watch="Writing 32. Response: “Tens first: 2 tens, then 3 ones: 23.”",
       tools=[{"k": "bundles", "tens": 2, "ones": 3}],
       support=S(["Put 2 tens rods and 3 cubes on the table.", "Touch the rods: 10, 20. Touch the cubes: 21, 22, 23."], ["Draw 2 long sticks and 3 dots.", "Write 10, 20 under the sticks. Count on."],
                 "“2 tens is 20. 3 more ones make 23.”", [{"k": "bundles", "tens": 2, "ones": 3}, {"k": "pvchart", "cols": ["T", "O"], "digits": 23}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "objects", "kind": "star", "n": 5}, {"k": "countmat", "n": 5, "kind": "star", "layout": "line"}, {"k": "tenframe", "count": 5}],
        [{"k": "shapes2d", "shape": "triangle", "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
        [{"k": "numbertrack", "from": 17, "to": 20}, {"k": "numberline", "from": 17, "to": 20, "labels": "all"}, {"k": "numcards", "from": 17, "to": 20}],
        [{"k": "bundles", "tens": 2, "ones": 3}, {"k": "base10", "a": 23, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 23, "frames": 3}],
    ],
    "prereq": [
        [{"k": "numbertrack", "from": 1, "to": 10}, {"k": "numberline", "from": 1, "to": 10, "labels": "all"}, {"k": "numcards", "from": 1, "to": 10}],
        [{"k": "countmat", "n": 5, "kind": "counter", "layout": "line"}, {"k": "counters", "n": 5}, {"k": "tenframe", "count": 5}],
        [{"k": "countmat", "n": 4, "kind": "cube", "layout": "line"}, {"k": "objects", "kind": "cube", "n": 4}, {"k": "tenframe", "count": 4}],
    ],
    "ido": [
        [{"k": "countmat", "n": 6, "kind": "cube", "layout": "scatter"}, {"k": "objects", "kind": "cube", "n": 6}, {"k": "tenframe", "count": 6}],
        [{"k": "countmat", "n": 4, "kind": "apple", "layout": "line"}, {"k": "objects", "kind": "apple", "n": 4}, {"k": "tenframe", "count": 4}],
    ],
    "wedo": [
        [{"k": "countmat", "n": 7, "kind": "apple", "layout": "scatter"}, {"k": "objects", "kind": "apple", "n": 7}, {"k": "tenframe", "count": 7}],
        [{"k": "tenframe", "count": 9}, {"k": "dotcards", "n": 9, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 9}],
        [{"k": "countmat", "n": 8, "kind": "counter", "layout": "scatter"}, {"k": "counters", "n": 8, "label": "Counters: 8 crayons"}, {"k": "tenframe", "count": 8}],
        [{"k": "tenframe", "count": 9}, {"k": "dotcards", "n": 9, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 9}],
    ],
    "youdo": [
        [{"k": "countmat", "n": 5, "kind": "ball", "layout": "line"}, {"k": "objects", "kind": "ball", "n": 5}, {"k": "tenframe", "count": 5}],
        [{"k": "countmat", "n": 7, "kind": "teddy", "layout": "scatter"}, {"k": "objects", "kind": "teddy", "n": 7}, {"k": "tenframe", "count": 7}],
        [{"k": "tenframe", "count": 10}, {"k": "dotcards", "n": 10, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 10}],
        [{"k": "countmat", "n": 8, "kind": "frog", "layout": "scatter"}, {"k": "counters", "n": 8, "label": "Counters: 8 frogs"}, {"k": "tenframe", "count": 8}],
        [{"k": "countmat", "n": 6, "kind": "counter", "layout": "scatter"}, {"k": "counters", "n": 6}, {"k": "tenframe", "count": 6}],
        [{"k": "countmat", "n": 7, "kind": "star", "layout": "scatter"}, {"k": "objects", "kind": "star", "n": 7}, {"k": "tenframe", "count": 7}],
        [{"k": "countmat", "n": 8, "kind": "counter", "layout": "scatter"}, {"k": "counters", "n": 8}, {"k": "tenframe", "count": 8}],
    ],
    "exit": [
        [{"k": "countmat", "n": 7, "kind": "counter", "layout": "scatter"}, {"k": "counters", "n": 7, "label": "Counters: 7 crayons"}, {"k": "tenframe", "count": 7}],
        [{"k": "tenframe", "count": 9}, {"k": "dotcards", "n": 9, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 9}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "countmat", "n": 5, "kind": "counter", "layout": "line"}, {"k": "dotcards", "n": 5, "layout": "line"}),
        ({"k": "shapes2d", "shape": "triangle", "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}),
        ({"k": "tenframe", "count": 1}, {"k": "numbertrack", "from": 17, "to": 19}),
        ({"k": "bundles", "tens": 2, "ones": 3}, {"k": "base10", "a": 23, "op": "show", "cols": ["T", "O"]}),
    ],
    "prereq": [
        ({"k": "cube", "towers": [6, 7, 8]}, {"k": "numbertrack", "from": 6, "to": 8}),
        ({"k": "countmat", "n": 1, "kind": "counter", "layout": "scatter"}, {"k": "dotcards", "n": 5, "layout": "line"}),
        ({"k": "cube", "n": 4}, {"k": "tenframe", "count": 4}),
    ],
    "ido": [
        ({"k": "cube", "n": 6}, {"k": "tenframe", "count": 6}),
        ({"k": "countmat", "n": 4, "kind": "apple", "layout": "line"}, {"k": "dotcards", "n": 4, "layout": "line"}),
    ],
    "wedo": [
        ({"k": "countmat", "n": 7, "kind": "counter", "layout": "line"}, {"k": "dotcards", "n": 7, "layout": "line"}),
        ({"k": "tenframe", "count": 9}, {"k": "dotcards", "n": 9, "layout": "frame"}),
        ({"k": "countmat", "n": 8, "kind": "counter", "layout": "line"}, {"k": "tenframe", "count": 8}),
        ({"k": "tenframe", "count": 9}, {"k": "counters", "n": 9}),
    ],
    "youdo": [
        ({"k": "countmat", "n": 5, "kind": "ball", "layout": "line"}, {"k": "tenframe", "count": 5}),
        ({"k": "countmat", "n": 7, "kind": "counter", "layout": "line"}, {"k": "tenframe", "count": 7}),
        ({"k": "tenframe", "count": 10}, {"k": "dotcards", "n": 10, "layout": "frame"}),
        ({"k": "countmat", "n": 8, "kind": "counter", "layout": "line"}, {"k": "tenframe", "count": 8}),
        ({"k": "countmat", "n": 6, "kind": "counter", "layout": "scatter"}, {"k": "tenframe", "count": 1}),
        ({"k": "countmat", "n": 6, "kind": "star", "layout": "scatter"}, {"k": "countmat", "n": 7, "kind": "star", "layout": "scatter"}),
        ({"k": "countmat", "n": 8, "kind": "car", "layout": "scatter"}, {"k": "dotcards", "n": 2, "layout": "line"}),
    ],
    "exit": [
        ({"k": "countmat", "n": 7, "kind": "counter", "layout": "line"}, {"k": "tenframe", "count": 7}),
        ({"k": "tenframe", "count": 9}, {"k": "dotcards", "n": 9, "layout": "line"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many stars with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'objects', 'kind': 'star', 'n': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show how many corners with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'shapes2d', 'shape': 'triangle', 'show': ['vertices']}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[19, 20, 21], answer=20, correct_when='Points to or taps 20: 20', tool={'k': 'numbertrack', 'from': 17, 'to': 20}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[22, 23, 24], answer=23, correct_when='Shows the 23 card: 23', tool={'k': 'bundles', 'tens': 2, 'ones': 3}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[8, 9, 10], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'numbertrack', 'from': 1, 'to': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show how many dots with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'countmat', 'n': 5, 'kind': 'counter', 'layout': 'line'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'countmat', 'n': 4, 'kind': 'cube', 'layout': 'line'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6; 6', tool={'k': 'countmat', 'n': 6, 'kind': 'cube', 'layout': 'scatter'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 (the same both ways)', tool={'k': 'countmat', 'n': 4, 'kind': 'apple', 'layout': 'line'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Dhiyab right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. There are 7 apples.', tool={'k': 'countmat', 'n': 7, 'kind': 'apple', 'layout': 'scatter'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='hold_up', card='fingers', prompt='Show how many crayons with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'countmat', 'n': 8, 'kind': 'counter', 'layout': 'scatter'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Noor right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. There are 9 cars.', tool={'k': 'tenframe', 'count': 9}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many balls with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'countmat', 'n': 5, 'kind': 'ball', 'layout': 'line'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many bears with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'countmat', 'n': 7, 'kind': 'teddy', 'layout': 'scatter'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show how many frogs with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'countmat', 'n': 8, 'kind': 'frog', 'layout': 'scatter'}),
        dict(mode='build', prompt='Put 6 counters.', correct_when='Builds it: 6 counters', tool={'k': 'countmat', 'n': 6, 'kind': 'counter', 'layout': 'scatter'}),
        dict(mode='point', prompt='Point to the group with 7.', at=2, correct_when='Points to B', tool={'k': 'countmat', 'n': 7, 'kind': 'star', 'layout': 'scatter'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Rami right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. There are 8 cars.', tool={'k': 'countmat', 'n': 8, 'kind': 'counter', 'layout': 'scatter'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show how many crayons with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7; 7', tool={'k': 'countmat', 'n': 7, 'kind': 'counter', 'layout': 'scatter'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 9}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, set_stars  # noqa: E402,F401


def counted_cubes(n, k, s=51, gap=12):
    """n cubes in a line; the first k already counted (blue numbers 1 to k under them). Partly worked counting."""
    b = ""
    for i in range(n):
        x = 4 + i * (s + gap)
        b += f'<rect x="{x}" y="4" width="{s}" height="{s}" fill="#e04a3a" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
        if i < k:
            b += f'<text x="{x + s / 2}" y="{s + 36}" font-family="Andika, sans-serif" font-size="28" font-weight="700" fill="#1f5fbf" text-anchor="middle">{i + 1}</text>'
    return nc(svg._svg(8 + n * (s + gap) - gap, s + 46, b))


# decision 7: a partly worked We Do 1 (the I Do 1 type): cubes 1 to 5 are already counted; students count on and say the total
add_problem(L, "wedo", dict(wide=True, prompt="Count the cubes. 1 to 5 are counted.", svg=counted_cubes(8, 5, s=40, gap=10), work=fr("There are {B} cubes."), a="8",
                            notes="Partly worked: the first 5 cubes are counted (1 to 5 under them). Students count on 6, 7, 8 and write the total."),
            dict(intro="In this problem we finish the last step.", point="The first 5 cubes have their numbers. We go on: 6, 7, 8. The last number, 8, is the total.",
                 steps=["Read the numbers: 1, 2, 3, 4, 5.", "Touch the next cubes: 6, 7, 8.", "The last number is 8.", "Write 8."],
                 say="“1 to 5 are counted. Touch the next cube. What number? Keep going. What was the last number?”",
                 student="“The last number I said was 8, so there are 8 in total.”", ell="Frame: “The last number I said was ___.”",
                 tier2="Put real cubes on the picture. Move each one as you count.", watch="Starting again at 1 on the next cube. Response: “5 is done. The next cube is 6.”",
                 stuck="Reteach the prerequisite: say the number after: after 5 comes 6. Count 1 to 10 on a number track.", tools=[OB("cube", 8), TFR(8)]),
            dict(concrete=["Put 8 cubes in a line.", "Move 5 to the side: 1 to 5.", "Move the rest as you count on: 6, 7, 8."],
                 visual=["Draw 8 dots in a line. Write 1 to 5 under the first 5.", "Write 6, 7, 8 under the rest."],
                 say="“5 are counted. 6, 7, 8. The last number I said was 8, so there are 8 in total.”", tools=[OB("cube", 8), TFR(8)]),
            best=[{"k": "countmat", "n": 8, "kind": "cube", "layout": "line"}, {"k": "objects", "kind": "cube", "n": 8}, {"k": "tenframe", "count": 8}],
            tools=({"k": "cube", "n": 8}, {"k": "tenframe", "count": 8}),
            nopencil=dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[7, 8, 9], answer=8,
                          correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'countmat', 'n': 8, 'kind': 'cube', 'layout': 'line'}),
            at=0)
# decision 7: the first 3 You Do are already ★ "Count the ___. Write the number." (balls, bears, counters): the I Do 1 type
_1 = "Reteach the prerequisite: one touch, one number. Count 5 counters in a line: touch and move each one."
_A = "Reteach the prerequisite: say the numbers 1 to 10 in order. Chant along a number track, finger on each box."
_F = "Reteach the prerequisite: count a ten frame row by row. Top row 1 to 5, then go on 6 to 10."
fill_teacher(L, {
    "prereq": [("“6, 7, 8. What comes next?”", None), ("“Touch each dot. Say a number.”", _1), ("“Start at the first cube. Touch each one.”", _1)],
    "ido": [(None, _1), ("“Count from this end. Now count from the other end. Is it the same?”", _1)],
    "wedo": [(None, None), ("“What number do we say first? Count with me.”", _A), ("“Top row, then bottom row.”", _F),
             ("“Touch each crayon. Write the last number.”", _1), ("“Count the cars, not the spaces.”", _F)],
    "youdo": [(None, _1), (None, _1), (None, _F), (None, _1), (None, _A), (None, _1), (None, _F)],
    "exit": [("“Read it yourself. Touch each crayon.”", _1), ("“Read it yourself. Count the counters.”", _F)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Count the ___. Write the number." problems
