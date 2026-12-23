"""Kindergarten · 1 more (within 10). K W02.
Sources: WRM Y1 Autumn Block 1 (Place value within 10) Step 7 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). 1 more is the next number when we count on: build a tower or a ten frame,
add 1 cube or counter, say the new number; then jump 1 box right on a number track. Both stems: "1 more than 4 is 5"
and "5 is 1 more than 4". No + sign yet. Pictures are our own: ten frames (the new counter yellow), cube towers,
frogs, number tracks 0 to 10.
Test formats practised: write the numeral, circle 1 of 3, True / False, color on a track. K rules: at most 2 frame
lines a problem, 4-page sheet. Year build yb76."""
from defs._yb76_k import (N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, nc, choices, TRK, NT, TOW, TF_T, tfn,
                          objs, wshapes, group)

TEN = lambda n, add=0, cell=56, **k: nc(tfn(n, cell=cell, add=add, **k))
MORE = "1 more than {n} is {B}."

WARM4 = [
    Wm(wq("Count the apples.", nc(group("apple", 4, s=56, per=4)), "{B}"), "4", "How many apples?", "Counting", "fluency"),
    Wm(wq("Circle the square.", wshapes("tri", "square", "circle")), "the square (in the middle)", "Circle the square.", "Shape", "last term"),
    Wm(wq("Circle the <b>bigger</b> number.", None) + choices([3, 8]), "8", "Circle the bigger number: 3 or 8.", "Compare", "last week"),
    Wm(wq("Write the missing number.", TRK([5, 6, None, 8])), "7", "5, 6, ___, 8", "Number order", "last month"),
]

L = dict(
    id="K_1_more", warm_h=30, check_h=48,
    tools=["tenframe", "numbertrack", "cube", "counters"],
    grade="Kindergarten",
    title="1 more",
    ican="I can find 1 more than a number to 10.",
    ccss="K.CC.B.4",
    wrm="WRM Year 1 · Autumn Block 1 · Step 7",
    prereq=[
        dict(q=wq("What comes next?", TRK([2, 3, 4, None])), a="5", slide="2, 3, 4, ___"),
        dict(q=wq("Count the counters.", TEN(6, cell=44), "{B}"), a="6", slide="Count the counters."),
        dict(q=wq("Circle the number after 3.", None) + choices([2, 4, 6]), a="4", slide="Which number comes after 3: 2, 4 or 6?"),
    ],
    intro=dict(
        vocab=[("1 more", "add 1: the next number"), ("next", "the number just after: after 4 is 5"),
               ("count on", "keep counting: 4, 5")],
        svg=TEN(4, add=1, cell=60),
        rule="Add 1 counter. Count on 1. 1 more than 4 is 5. 1 more is the next number.",
        stem="1 more than ___ is ___. ___ is 1 more than ___.",
    ),
    ido=[
        dict(prompt="There are 4 cubes. Add 1 more cube. How many now?", svg=TOW(4, 5), work=fr("1 more than 4 is {B}."), a="1 more than 4 is 5.",
             notes="Build a tower of 4. Add 1 cube. Do not count from 1: say “4 ... 5.” 1 more than 4 is 5."),
        dict(prompt="First 2 frogs. Then 1 more frog jumps in. How many now?", svg=nc(objs("frog", 2, add=1, s=64)), work=fr("1 more than 2 is {B}."),
             a="1 more than 2 is 3.", notes="First 2, then 1 more, now 3. Point to the yellow ring: the new frog."),
        dict(prompt="Use the track. Find 1 more than 8.", svg=TRK(list(range(0, 11)), cell=60, ring=(8,)), work=fr("1 more than 8 is {B}."),
             a="1 more than 8 is 9.", notes="Finger on 8. Jump 1 box to the right: 9. 1 more is the next number."),
    ],
    wedo=[
        dict(prompt="Draw 1 more counter.", svg=TEN(7, cell=62, write=True), work=fr("1 more than 7 is {B}."), a="Draw 1 counter. 1 more than 7 is 8."),
        dict(wide=True, prompt="Circle 1 more than 6.", svg=TRK([1, 2, 3, 4, 5, 6, 7, 8]), a="Circle 7."),
        dict(prompt="Luay says: “1 more than 5 is 4.” Circle True or False.", svg=TEN(5, cell=56), work=TF, a="False. 1 more than 5 is 6."),
        dict(prompt="Use the track. Write the missing number in the box.", svg=TRK([3, 4, 5, 6], ring=(5,)), work=fr("1 more than {B} is 5."), a="4"),
    ],
    youdo=[
        dict(stars=1, prompt="Draw 1 more counter.", svg=TEN(3, cell=62, write=True), work=fr("1 more than 3 is {B}."), a="Draw 1 counter. 4"),
        dict(stars=1, wide=True, prompt="Circle 1 more than 1.", svg=TRK([1, 2, 3, 4, 5, 6, 7, 8]), a="Circle 2."),
        dict(stars=1, prompt="1 more ball comes. How many now?", svg=nc(objs("ball", 5, add=1, s=56)), work=fr("1 more than 5 is {B}."), a="6"),
        dict(stars=2, prompt="Which is 1 more than 7? Circle it.", svg=TEN(7, cell=50), work=choices([6, 8, 9]), a="8"),
        dict(stars=2, prompt="Use the track. Find 1 more than 9.", svg=TRK([6, 7, 8, 9, 10], ring=(9,)), work=fr("1 more than 9 is {B}."), a="10"),
        dict(stars=2, prompt="Use the track. Find 1 more than 0.", svg=TRK([0, 1, 2, 3, 4], ring=(0,)), work=fr("1 more than 0 is {B}."), a="1"),
        dict(stars=3, prompt="Use the track. Write the missing number in the box.", svg=TRK([6, 7, 8, 9, 10]), work=fr("1 more than {B} is 9."), a="8"),
        dict(stars=3, wide=True, prompt="Color the number that is 1 more than 8.", svg=TRK([10, 9, 8, 7, 6, 5, 4, 3, 2, 1], cell=62),
             a="Color 9 (the track goes backwards)."),
    ],
    exit=[
        dict(wide=True, prompt="Draw 1 more counter. Write the number.", svg=TEN(6, cell=50, write=True), work=fr("1 more than 6 is {B}."), a="7"),
        dict(wide=True, prompt="Write the missing number.", work=fr("1 more than {B} is 4."), a="3"),
    ],
)
L["student_intro"] = "In this lesson we will find 1 more. 1 more is the next number when we count."

L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 1 · Step 7 · 1 more"
L["guide_url"] = "https://drive.google.com/file/d/1Hvk0_YHXPYBUSV7QMTMEd_riDUBJnPbN/view"
L["guide"] = guide(
    one="1 more is the next number when we count on: “1 more than ___ is ___.” and “___ is 1 more than ___.”",
    dnm="start at the number and count on just 1; do not count from 0 every time. Say both stems.",
    model="A cube tower or ten frame plus 1 (the new one yellow), then a number track: jump 1 box to the right.",
    avoid="The + sign and addition equations (later); numbers over 10.",
    strands=["counting (fluency)", "shape (last term)", "compare (last week)", "number order (last month)"],
    checks=["After 4 comes 5.", "Count 6 counters.", "The number after 3 is 4."],
    gate="if children cannot say the number after (3 → 4), count on the 0 to 10 track together first (instructional assistant pre-teach).",
    vocab=[("1 more", "add 1: the next number"), ("next", "the number just after"), ("count on", "keep counting from a number")],
    words=["“Start at 4. Count on 1: 5.”", "“1 more than 4 is 5.”", "“5 is 1 more than 4.”", "“How do you know?”"],
    routine="Build it, add 1, say the number, then jump 1 box right on the track and say the stem.",
    route=["Build 4 cubes, add 1: 5.", "Story: first 2 frogs, then 1 more, now 3.", "Track: 1 more than 8 is the next box, 9.",
           "Draw 1 more on a ten frame.", "Say it both ways: “8 is 1 more than 7.”"],
    ido_watch=["<b>Counts all from 1:</b> “We know there are 4. Say 4, then 1 more.”", "<b>Jumps 2 boxes:</b> “1 more is ONE jump.”"],
    talk="Partner A builds a tower. Partner B adds 1 cube and says “1 more than ___ is ___.” Swap.",
    wedo_watch=["<b>Says Luay is right:</b> “Is 4 more or less than 5? 1 more goes up.”", "<b>Missing number: writes 6:</b> “1 more than WHAT is 5?”"],
    stuck="Use real cubes. Build the number, add 1 cube, count on from the number.",
    indep="Check every child's first ★ problem within 2 minutes. Ten frames, counters and a 0 to 10 track on every table. Read each question aloud.",
    skip="Protect: draw 1 more and 1 more on the track. Leave the missing number and the backwards track (★★★) until 1 more is secure.",
    exits=["1 more than 6 is 7. Shows: adds 1 and counts on.", "1 more than 3 is 4. Shows: works backwards from 4."],
    show="“1 more than 9?” (10.) “Is 10 the next number after 9? How do you know?”",
    stems="“1 more than ___ is ___.” “___ is 1 more than ___.”",
    support="Cubes, counters, ten frames, a 0 to 10 number track.",
)
finish_warm(L, WARM4, "Touch each apple; trace the square; point to each number; count along the track with a finger.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: 1 more, next and count on.",
                      point="1 more means add 1. The new amount is the next number when we count: 4 counters and 1 more is 5.",
                      ell="Hold up 4 fingers, add 1: “1 more.” Students copy and echo “1 more than 4 is 5.”",
                      student="“1 more than 4 is 5. 5 is 1 more than 4.” Choral, partner, alone.",
                      tier2="Real counters on a ten frame: put 4, add 1 yellow counter, count on: “4 ... 5.”",
                      watch="Children who count all from 1. Response: “Start at 4. Then 1 more: 5.”")

attach(L, {
    "prereq": [
        N("In this problem we say what comes next.", "After 4 comes 5.", ["Read 2, 3, 4.", "Say the next number: 5."], "Frame: “After 4 comes 5.”",
          "Point along a number track.", "Writing 6. Response: “Say 2, 3, 4 and the next one.”", tools=[NT(2, 5, hide=[5])]),
        N("In this problem we count counters.", "5 in the top row and 1 more: 6.", ["Count the top row: 5.", "Count on: 6."], "Frame: “There are 6 counters.”",
          "Touch each counter once.", "Counting one twice. Response: “Touch each one once.”", tools=[TF_T(6)]),
        N("In this problem we find the number after.", "After 3 is 4: the next number.", ["Count 1, 2, 3.", "The next is 4.", "Circle 4."], "Frame: “After 3 comes 4.”",
          "Count on fingers.", "Circling 2. Response: “2 comes before 3.”", stuck="Gate: if this fails, count on the 0 to 10 track first.", tools=[NT(1, 6, marker=3)]),
    ],
    "ido": [
        N("In this problem we add 1 more cube.", "The tower of 4 gets 1 more cube, so it is 5: the next number.",
          ["Count the tower: 4.", "Add 1 cube.", "Count on: 4 ... 5."], "Frame: “1 more than 4 is 5.”", "Each child builds 4 cubes and adds 1.",
          "Counting all from 1. Response: “We know it is 4. Count on.”", say="“4 cubes. 1 more cube. 4 ... 5.”", tools=[TF_T(4), NT(0, 10, marker=4)]),
        N("In this problem we tell a story.", "First 2 frogs, then 1 more, now 3. 1 more than 2 is 3.",
          ["First: 2 frogs.", "Then: 1 more jumps in.", "Now: 3."], "Gesture “jump in”. Frame: “First ___, then 1 more, now ___.”", "Act it out with 3 children.",
          "Saying 2 (not counting the new frog). Response: “Point to the yellow ring.”", tools=[{"k": "counters", "n": 3}]),
        N("In this problem we use the track.", "On the track, 1 more is 1 jump to the right: the next number. 1 more than 8 is 9.",
          ["Finger on 8.", "Jump 1 box right.", "Say 9."], "Point right: “next”. Frame: “1 more than 8 is 9.”", "Put a counter on 8 and slide it 1 box.",
          "Jumping left to 7. Response: “More goes to the bigger numbers.”", tools=[NT(0, 10)]),
    ],
    "wedo": [
        N("In this problem we draw 1 more counter.", "7 counters and 1 more is 8: the next number.", ["Count 7.", "Draw 1 counter in an empty box.", "Count on: 8."],
          "Frame: “1 more than 7 is 8.”", "Real counters on a ten frame.", "Drawing 2 counters. Response: “1 more is one counter.”", tools=[TF_T(7)]),
        N("In this problem we circle 1 more on the track.", "1 more than 6 is the next box: 7.", ["Find 6.", "Jump 1 right.", "Circle 7."],
          "Frame: “1 more than 6 is 7.”", "Slide a counter from 6.", "Circling 6 or 5. Response: “Start at 6. Jump 1 box.”", tools=[NT(1, 8)]),
        N("In this problem we check Luay.", "1 more makes the number bigger. 1 more than 5 is 6, not 4.", ["Count 5.", "Add 1: 6.", "Circle False."],
          "Frame: “Luay is wrong. 1 more than 5 is 6.”", "Add a real counter to 5.", "Circling True. Response: “4 is 1 LESS than 5.”", tools=[TF_T(5)]),
        N("In this problem we find the missing number.", "5 is 1 more than 4, so the missing number is 4: the number before 5.",
          ["Find 5.", "Which number comes just before?", "Write 4."], "Frame: “1 more than 4 is 5.”", "Forced choice: “Is it 4 or 6?” Check with counters.",
          "Writing 6. Response: “Check: is 1 more than 6 equal to 5?”", tools=[NT(3, 6)]),
    ],
    "youdo": [
        N("In this problem we draw 1 more counter.", "3 and 1 more is 4.", ["Count 3.", "Draw 1 counter.", "Write 4."], "Frame: “1 more than 3 is 4.”",
          "Real counters.", "Drawing more than 1. Response: “Just 1 more.”", tell="“Draw ONE counter. Then count on.”", tools=[TF_T(3)]),
        N("In this problem we circle 1 more than 1.", "The next number after 1 is 2.", ["Find 1.", "Jump 1 right.", "Circle 2."], "Frame: “1 more than 1 is 2.”",
          "Slide a counter.", "Circling 1. Response: “Jump 1 box.”", tell="“Start at 1. Jump once.”", tools=[NT(1, 8)]),
        N("In this problem we count balls.", "5 balls and 1 more is 6.", ["Count 5.", "1 more comes.", "Write 6."], "Frame: “1 more than 5 is 6.”",
          "Line up 5 cubes, add 1.", "Writing 5. Response: “Count the new ball too.”", tell="“Count the yellow ring too.”", tools=[{"k": "counters", "n": 6}]),
        N("In this problem we circle 1 more than 7.", "1 more than 7 is the next number, 8.", ["Count 7.", "Say the next number: 8.", "Circle 8."],
          "Frame: “1 more than 7 is 8.”", "Add a real counter.", "Circling 6. Response: “6 is less. More goes up.”", tell="“Say the next number.”", tools=[TF_T(7)]),
        N("In this problem we find 1 more than 9.", "The next number after 9 is 10: a full ten frame.", ["Find 9.", "Jump 1 right: 10.", "Write 10."],
          "Frame: “1 more than 9 is 10.”", "9 counters on a ten frame, add 1: full.", "Writing 8. Response: “More: jump right.”", tell="“After 9 comes 10.”", tools=[NT(6, 10)]),
        N("In this problem we find 1 more than 0.", "0 is none. 1 more than none is 1.", ["Find 0.", "Jump 1 right: 1.", "Write 1."], "Frame: “1 more than 0 is 1.”",
          "Empty ten frame, add 1 counter.", "Writing 0. Response: “Add 1 counter. How many now?”", tell="“0 means none.”", tools=[NT(0, 4)]),
        N("In this problem we find the missing number.", "9 is 1 more than 8, so the missing number is 8.", ["Find 9.", "Step back 1: 8.", "Check: 1 more than 8 is 9."],
          "Frame: “1 more than 8 is 9.”", "Forced choice: 8 or 10?", "Writing 10. Response: “Check: is 1 more than 10 equal to 9?”",
          tell="“Check your answer: say the stem.”", reveals="Works backwards from 1 more.", tools=[NT(6, 10)]),
        N("In this problem the track goes backwards.", "1 more than 8 is 9. On this track 9 is to the LEFT of 8.", ["Find 8.", "Find 9.", "Color 9."],
          "Frame: “1 more than 8 is 9.”", "Read the track aloud first: 10, 9, 8 ...", "Coloring 7 (the box to the right). Response: “Which number is 1 more? Find 9.”",
          tell="“Look: this track counts back.”", reveals="Thinks about the number, not the side. Skip if overloaded.", tools=[NT(1, 10)]),
    ],
    "exit": [
        N("In this problem we draw 1 more.", "6 and 1 more is 7.", ["Draw 1 counter.", "Write 7."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 6 or drawing 2. Note it.", reveals="Adds 1 and counts on.", tools=[TF_T(6)]),
        N("In this problem we find the missing number.", "1 more than 3 is 4.", ["Think: which number comes before 4?"], "Read the question aloud.", "Read aloud.",
          "Writing 5. Note it.", reveals="Works backwards from 1 more.", tools=[NT(0, 5)]),
    ],
})


# ---- 26 Nov additions: visual / concrete support card on every problem, warm-up teacher wording and tools
from lessons import _gd as _gd0


def _more(n, track=False, back=False):
    """support card for 1 more than n (back: find the number before n, n = the bigger number)."""
    a = n - 1 if back else n
    b = a + 1
    if back:
        con = [f"Put {b} counters on a ten frame.", "Take 1 off. Count what is left: " + str(a) + ".",
               f"Put it back: “1 more than {a} is {b}.”"]
        vis = [f"Draw a number track 0 to {b + 1}.", f"Find {b}. Step back 1 box: {a}.", f"Check: jump 1 right from {a}. You land on {b}."]
        say = f"“Which number is just before {b}? 1 more than {a} is {b}.”"
    else:
        con = [f"Put {a} counters on a ten frame.", "Add 1 yellow counter.", f"Count on: “{a} ... {b}.”"]
        if track:
            con = [f"Put a counter on {a} on a floor number track.", "Jump it 1 box to the right.", f"Read the box: {b}."]
        vis = [f"Draw {a} dots in a ten frame.", "Draw 1 more dot.", f"Touch the new dot and say {b}."]
        if track:
            vis = [f"Draw a number track. Ring {a}.", "Draw 1 jump to the right.", f"Write {b} under the jump."]
        say = f"“{a} and 1 more is the next number: {b}.” “How do you know?”"
    return dict(concrete=con, visual=vis, say=say, ideas="Build it with cubes too: a tower of " + str(a) + ", add 1 cube.",
                tools=[TF_T(a), NT(0, 10, marker=a)])


_SUP = {
    "prereq": [
        dict(concrete=["Lay number cards 2, 3, 4 in a row.", "Ask: “Which card comes next?”", "Put the 5 card after 4."],
             visual=["Point along the track: 2, 3, 4.", "Say the next number in the empty box: 5."],
             say="“2, 3, 4 ... the next number is 5.”", tools=[{"k": "numcards", "from": 2, "to": 5}, NT(2, 5, hide=[5])]),
        dict(concrete=["Put 6 counters on a ten frame: 5 on top, 1 below.", "Touch each counter once and count.", "The last number is how many: 6."],
             visual=["Draw the frame with 6 dots.", "Cross each dot as you count it."],
             say="“5 on top. 1 more is 6. There are 6 counters.”", tools=[TF_T(6)]),
        dict(concrete=["Hold up 3 fingers.", "Put up 1 more finger.", "Say the number: 4. 4 comes after 3."],
             visual=["Draw a track 1 to 6.", "Ring 3. Jump 1 box right: 4."],
             say="“After 3 comes 4. 2 is before 3. 6 is too far.”", tools=[{"k": "fingers", "n": 3}, NT(1, 6, marker=3)]),
    ],
    "ido": [
        dict(concrete=["Build a tower of 4 cubes.", "Add 1 cube on top.", "Count on: “4 ... 5.”"],
             visual=["Draw 4 squares in a tower.", "Draw 1 more square on top in yellow.", "Write 5."],
             say="“The tower was 4. 1 more cube makes it 5, the next number.”", tools=[TF_T(4), NT(0, 10, marker=4)]),
        dict(concrete=["Act it out: 2 children are frogs.", "1 more child jumps in.", "Count on: “2 ... 3.”"],
             visual=["Draw 2 circles.", "Draw 1 more circle in yellow.", "Count on: 3."],
             say="“First 2. Then 1 more. Now 3. 1 more than 2 is 3.”", tools=[{"k": "counters", "n": 3}, TF_T(2)]),
        _more(8, track=True),
    ],
    "wedo": [_more(7), _more(6, track=True),
             dict(concrete=["Put 5 counters on a ten frame.", "Add 1 counter. Count on: 6.", "Is it 4? No. Luay is wrong."],
                  visual=["Draw a track 3 to 7. Ring 5.", "Jump 1 right: 6. 4 is to the left: 1 less."],
                  say="“1 more makes the number bigger. 1 more than 5 is 6, not 4.”", tools=[TF_T(5), NT(3, 7, marker=5)]),
             _more(5, back=True)],
    "youdo": [_more(3), _more(1, track=True), _more(5), _more(7), _more(9, track=True), _more(0, track=True), _more(9, back=True),
              dict(concrete=["Lay number cards 10 down to 1 on the floor.", "Stand on 8. Find 9: the card on its left.", "Ring 9."],
                   visual=["Read the track aloud: 10, 9, 8 ...", "Find 8. Find the number 1 more: 9.", "Color 9."],
                   say="“1 more than 8 is 9. Here 9 is on the left because the track counts back.”", tools=[NT(10, 1, marker=8)])],
    "exit": [_more(6), _more(4, back=True)],
}
for _sec, _lst in _SUP.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _s in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + _gd0(support=_s)

L["warm4_guides"] = [
    _gd0(intro="In this box we count apples.", steps=["Touch each apple once.", "Say the numbers: 1, 2, 3, 4.", "Write 4."],
         point="The last number we say is how many: 4.", ell="Frame: “There are 4 apples.”", tier2="Count real objects: 4 apples or cubes.",
         watch="Counting an apple twice. Response: “Touch each one once.”", tools=[{"k": "objects", "kind": "apple", "n": 4}],
         support=dict(concrete=["Put 4 cubes in a line.", "Move each cube as you count it.", "Say the last number: 4."],
                      visual=["Cross each apple as you count.", "Write 4."], say="“The last number tells how many.”",
                      tools=[{"k": "objects", "kind": "apple", "n": 4}])),
    _gd0(intro="In this box we find the square.", steps=["Look at each shape.", "Count the sides of the middle shape: 4.", "Circle the square."],
         point="A square has 4 straight sides, all the same length.", ell="Frame: “This is a square. It has 4 sides.”",
         tier2="Hold a real square and a triangle. Trace the sides.", watch="Circling the triangle. Response: “Count its sides: 3.”",
         tools=[{"k": "shapes2d", "shapes": ["triangle", "square", "circle"], "hideNames": True}],
         support=dict(concrete=["Give a triangle, square and circle block.", "Trace each side with a finger.", "Find the one with 4 same sides."],
                      visual=["Draw a dot on each side of the middle shape.", "4 dots: a square."], say="“A square has 4 sides. They are the same length.”",
                      tools=[{"k": "shapes2d", "shapes": ["triangle", "square", "circle"], "show": ["sides"]}])),
    _gd0(intro="In this box we compare 3 and 8.", steps=["Show 3 cubes and 8 cubes.", "Which tower is taller?", "Circle 8."],
         point="8 is bigger than 3: 8 comes after 3 when we count.", ell="Frame: “8 is bigger than 3.”", tier2="Build two cube towers side by side.",
         watch="Circling 3. Response: “Which tower has more cubes?”", tools=[{"k": "compare", "a": 3, "b": 8}],
         support=dict(concrete=["Build a tower of 3 and a tower of 8.", "Stand them side by side.", "The taller tower is 8."],
                      visual=["Draw 3 dots and 8 dots in two rows.", "Match them 1 to 1.", "8 has dots left over: 8 is bigger."],
                      say="“8 has more. 8 is bigger than 3.”", tools=[{"k": "compare", "a": 3, "b": 8}, NT(0, 10)])),
    _gd0(intro="In this box we find the missing number.", steps=["Read 5, 6.", "Say the next number: 7.", "Check: 7, then 8."],
         point="Numbers go in counting order: each one is the next.", ell="Frame: “After 6 comes 7.”", tier2="Count along a number track with a finger.",
         watch="Writing 9. Response: “Read it: 5, 6, ___, 8. Say the gap.”", tools=[NT(5, 8, hide=[7])],
         support=dict(concrete=["Lay number cards 5, 6, 8.", "Count aloud and stop at the gap.", "Put the 7 card in the gap."],
                      visual=["Point to each box and count.", "Write 7 in the empty box."], say="“5, 6, 7, 8. 7 is between 6 and 8.”",
                      tools=[{"k": "numcards", "from": 5, "to": 8, "hide": [7]}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "objects", "kind": "apple", "n": 4}, {"k": "countmat", "n": 4, "kind": "apple", "layout": "line"}, {"k": "tenframe", "count": 4}],
        [{"k": "shapes2d", "shapes": ["triangle", "square", "circle"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["square"]}],
        [{"k": "cube", "towers": [3, 8, 3]}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [3, 8, 3]}, {"k": "compare", "a": 3, "b": 8}],
        [{"k": "numbertrack", "from": 5, "to": 8, "hide": [7]}, {"k": "numberline", "from": 5, "to": 8, "labels": "all", "marks": [{"at": 7, "show": "?", "answer": 7}]}, {"k": "cube", "towers": [5, 6, 7, 8]}],
    ],
    "prereq": [
        [{"k": "numbertrack", "from": 2, "to": 5, "hide": [5]}, {"k": "numberline", "from": 2, "to": 5, "labels": "all", "marks": [{"at": 5, "show": "?", "answer": 5}]}, {"k": "cube", "towers": [2, 3, 4, 5]}],
        [{"k": "tenframe", "count": 6}, {"k": "dotcards", "n": 6, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 6}],
        [{"k": "numbertrack", "from": 1, "to": 6, "marker": 3}, {"k": "numberline", "from": 1, "to": 6, "labels": "all", "marks": [3]}, {"k": "cube", "towers": [1, 2, 3, 4, 5, 6]}],
    ],
    "ido": [
        [{"k": "tenframe", "count": 4}, {"k": "numbertrack", "from": 1, "to": 8, "hide": [5], "marker": 4}, {"k": "cube", "towers": [4, 5]}],
        [{"k": "counters", "n": 3}, {"k": "numbertrack", "from": 0, "to": 6, "hide": [3], "marker": 2}, {"k": "storymat", "scene": "pond", "item": "frog", "start": 2, "change": 1, "action": "join"}],
        [{"k": "numbertrack", "from": 5, "to": 10, "hide": [9], "marker": 8}, {"k": "cube", "towers": [8, 9]}, {"k": "tenframe", "count": 8}],
    ],
    "wedo": [
        [{"k": "tenframe", "count": 7}, {"k": "numbertrack", "from": 4, "to": 10, "hide": [8], "marker": 7}, {"k": "cube", "towers": [7, 8]}],
        [{"k": "numbertrack", "from": 3, "to": 10, "hide": [7], "marker": 6}, {"k": "cube", "towers": [6, 7]}, {"k": "tenframe", "count": 6}],
        [{"k": "tenframe", "count": 5}, {"k": "numbertrack", "from": 2, "to": 9, "hide": [6], "marker": 5}, {"k": "cube", "towers": [5, 6]}],
        [{"k": "numbertrack", "from": 1, "to": 8, "hide": [5], "marker": 4}, {"k": "cube", "towers": [4, 5]}, {"k": "tenframe", "count": 4}],
    ],
    "youdo": [
        [{"k": "tenframe", "count": 3}, {"k": "numbertrack", "from": 0, "to": 7, "hide": [4], "marker": 3}, {"k": "cube", "towers": [3, 4]}],
        [{"k": "numbertrack", "from": 0, "to": 5, "hide": [2], "marker": 1}, {"k": "cube", "towers": [1, 2]}, {"k": "tenframe", "count": 1}],
        [{"k": "counters", "n": 6}, {"k": "numbertrack", "from": 2, "to": 9, "hide": [6], "marker": 5}, {"k": "storymat", "scene": "beach", "item": "ball", "start": 5, "change": 1, "action": "join"}],
        [{"k": "tenframe", "count": 7}, {"k": "numbertrack", "from": 4, "to": 10, "hide": [8], "marker": 7}, {"k": "cube", "towers": [7, 8]}],
        [{"k": "numbertrack", "from": 6, "to": 10, "hide": [10], "marker": 9}, {"k": "cube", "towers": [9, 10]}, {"k": "tenframe", "count": 9}],
        [{"k": "numbertrack", "from": 0, "to": 4, "hide": [1], "marker": 0}, {"k": "cube", "towers": [0, 1]}, {"k": "tenframe", "count": 0}],
        [{"k": "numbertrack", "from": 5, "to": 10, "hide": [9], "marker": 8}, {"k": "cube", "towers": [8, 9]}, {"k": "tenframe", "count": 8}],
        [{"k": "numbertrack", "from": 5, "to": 10, "hide": [9], "marker": 8}, {"k": "cube", "towers": [8, 9]}, {"k": "tenframe", "count": 8}],
    ],
    "exit": [
        [{"k": "tenframe", "count": 6}, {"k": "numbertrack", "from": 3, "to": 10, "hide": [7], "marker": 6}, {"k": "cube", "towers": [6, 7]}],
        [{"k": "numbertrack", "from": 0, "to": 7, "hide": [4], "marker": 3}, {"k": "cube", "towers": [3, 4]}, {"k": "tenframe", "count": 3}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "cube", "n": 4}, {"k": "counters", "n": 4}),
        ({"k": "shapes2d", "shapes": ["triangle", "square", "circle"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}),
        ({"k": "cube", "n": 3}, {"k": "compare", "a": 3, "b": 8}),
        ({"k": "numcards", "from": 5, "to": 8, "hide": [7]}, {"k": "numbertrack", "from": 5, "to": 8, "hide": [7]}),
    ],
    "prereq": [
        ({"k": "numcards", "from": 2, "to": 5}, {"k": "numbertrack", "from": 2, "to": 4}),
        ({"k": "tenframe", "count": 6}, {"k": "dotcards", "n": 6, "layout": "line"}),
        ({"k": "fingers", "n": 3}, {"k": "numbertrack", "from": 1, "to": 6, "marker": 3}),
    ],
    "ido": [
        ({"k": "cube", "n": 4}, {"k": "tenframe", "count": 4}),
        ({"k": "numbertrack", "from": 0, "to": 6, "hide": [3], "marker": 2}, {"k": "counters", "n": 3}),
        ({"k": "numbertrack", "from": 5, "to": 10, "hide": [9], "marker": 8}, {"k": "cube", "towers": [8, 9]}),
    ],
    "wedo": [
        ({"k": "tenframe", "count": 7}, {"k": "numbertrack", "from": 4, "to": 10, "hide": [8], "marker": 7}),
        ({"k": "numbertrack", "from": 3, "to": 10, "hide": [7], "marker": 6}, {"k": "cube", "towers": [6, 7]}),
        ({"k": "tenframe", "count": 5}, {"k": "numbertrack", "from": 3, "to": 7, "marker": 5}),
        ({"k": "tenframe", "count": 5}, {"k": "numbertrack", "from": 0, "to": 6}),
    ],
    "youdo": [
        ({"k": "tenframe", "count": 3}, {"k": "numbertrack", "from": 0, "to": 7, "hide": [4], "marker": 3}),
        ({"k": "numbertrack", "from": 0, "to": 5, "hide": [2], "marker": 1}, {"k": "cube", "towers": [1, 2]}),
        ({"k": "tenframe", "count": 5}, {"k": "counters", "n": 6}),
        ({"k": "tenframe", "count": 7}, {"k": "numbertrack", "from": 4, "to": 10, "hide": [8], "marker": 7}),
        ({"k": "numbertrack", "from": 6, "to": 10, "hide": [10], "marker": 9}, {"k": "cube", "towers": [9, 10]}),
        ({"k": "numbertrack", "from": 0, "to": 4, "hide": [1], "marker": 0}, {"k": "cube", "towers": [0, 1]}),
        ({"k": "tenframe", "count": 9}, {"k": "numbertrack", "from": 0, "to": 10}),
        ({"k": "numcards", "from": 0, "to": 11}, {"k": "numbertrack", "from": 8, "to": 10}),
    ],
    "exit": [
        ({"k": "tenframe", "count": 6}, {"k": "numbertrack", "from": 3, "to": 10, "hide": [7], "marker": 6}),
        ({"k": "tenframe", "count": 4}, {"k": "numbertrack", "from": 0, "to": 5}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many apples with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'objects', 'kind': 'apple', 'n': 4}),
        dict(mode='point', prompt='Point to the square.', at='middle', correct_when='Points to the square (in the middle)', tool={'k': 'shapes2d', 'shapes': ['triangle', 'square', 'circle'], 'hideNames': True}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[3, 8], answer=8, correct_when='Points to or taps 8: 8', tool={'k': 'cube', 'towers': [3, 8, 3]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'numbertrack', 'from': 5, 'to': 8, 'hide': [7]}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[4, 5, 6], answer=5, correct_when='Points to or taps 5: 5', tool={'k': 'numbertrack', 'from': 2, 'to': 5, 'hide': [5]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'tenframe', 'count': 6}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[4, 6], answer=4, correct_when='Points to or taps 4: 4', tool={'k': 'numbertrack', 'from': 1, 'to': 6, 'marker': 3}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 1 more than 4 is 5.', tool={'k': 'tenframe', 'count': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 1 more than 2 is 3.', tool={'k': 'counters', 'n': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 1 more than 8 is 9.', tool={'k': 'numbertrack', 'from': 5, 'to': 10, 'hide': [9], 'marker': 8}),
    ],
    "wedo": [
        dict(mode='build', prompt='Put 1 more counter.', correct_when='Builds it: Draw 1 counter. 1 more than 7 is 8.', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[6, 7, 8], answer=7, correct_when='Points to or taps 7: Circle 7.', tool={'k': 'numbertrack', 'from': 3, 'to': 10, 'hide': [7], 'marker': 6}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Luay right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. 1 more than 5 is 6.', tool={'k': 'tenframe', 'count': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'numbertrack', 'from': 1, 'to': 8, 'hide': [5], 'marker': 4}),
    ],
    "youdo": [
        dict(mode='build', prompt='Put 1 more counter.', correct_when='Builds it: Draw 1 counter. 4', tool={'k': 'tenframe', 'count': 3}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[1, 2, 3], answer=2, correct_when='Points to or taps 2: Circle 2.', tool={'k': 'numbertrack', 'from': 0, 'to': 5, 'hide': [2], 'marker': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'counters', 'n': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'numbertrack', 'from': 6, 'to': 10, 'hide': [10], 'marker': 9}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1', tool={'k': 'numbertrack', 'from': 0, 'to': 4, 'hide': [1], 'marker': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numbertrack', 'from': 5, 'to': 10, 'hide': [9], 'marker': 8}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[8, 9, 10], answer=9, correct_when='Points to or taps 9: Color 9 (the track goes backwards).', tool={'k': 'numbertrack', 'from': 5, 'to': 10, 'hide': [9], 'marker': 8}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'numbertrack', 'from': 0, 'to': 7, 'hide': [4], 'marker': 3}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402


def _tower(n, stars=None, done=False):
    """the I Do 1 type: a tower of n and the tower with 1 more cube; 1 more than n. done: the first step is written."""
    work = (fr(f"Start at {n}. Count on 1.") if done else "") + fr(MORE.format(n=n, B="{B}"))
    p = dict(prompt=f"There are {n} cubes. Add 1 more cube. How many now?", svg=TOW(n, n + 1), work=work, a=str(n + 1))
    if stars: p["stars"] = stars
    sup = dict(concrete=[f"Build a tower of {n} cubes.", "Add 1 cube on top.", f"Count on: “{n} ... {n + 1}.”"],
               visual=[f"Draw {n} squares in a tower.", "Draw 1 more square on top.", f"Write {n + 1}."],
               say=f"“The tower was {n}. 1 more cube makes it {n + 1}, the next number.”", tools=[TF_T(n), NT(0, 10, marker=n)])
    best = [{"k": "cube", "towers": [n, n + 1]}, {"k": "numbertrack", "from": max(0, n - 3), "to": min(10, n + 4), "hide": [n + 1], "marker": n}, {"k": "tenframe", "count": n}]
    tools = ({"k": "cube", "n": n}, {"k": "tenframe", "count": n})
    np = dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[n, n + 1, n + 2], answer=n + 1,
              correct_when=f'Shows {n + 1} (fingers or the {n + 1} card): 1 more than {n} is {n + 1}.', tool={'k': 'cube', 'n': n})
    return p, sup, best, tools, np


_ON = "Reteach the prerequisite: count on from a number. Hold up the number on fingers, then say the next number."
_AF = "Reteach the prerequisite: the number after. Chant along a 0 to 10 track, pointing to each box."
# decision 7: a partly worked We Do 1 (the I Do 1 type): 6 cubes, “Start at 6. Count on 1.” is written; students write 7
p, sup, best, tools, np = _tower(6, done=True)
p["notes"] = "Partly worked: the first line (start at 6, count on 1) is done. Students count on and write 7."
add_problem(L, "wedo", p,
            dict(intro="In this problem we finish the last step.", point="The tower of 6 gets 1 more cube, so it is 7: the next number.",
                 steps=["Read the first line together: start at 6. Count on 1.", "Touch the new cube: “6 ... 7.”", "Students write 7 in the box."],
                 say="“6 cubes. 1 more cube. 6 ... ?”", student="“1 more than 6 is 7.”",
                 ell="Frame: “1 more than 6 is ___.”", tier2="Build 6 real cubes and add 1.", watch="Counting all from 1. Response: “We know it is 6. Count on.”",
                 stuck=_ON, tools=[TF_T(6), NT(0, 10, marker=6)]),
            sup, best=best, tools=tools, nopencil=np, at=0)
# decision 7: 3 ★ problems of one type in a row (add 1 cube to a tower): new 3, 7 and 5; the old ★ problems follow
for n, at in ((3, 0), (7, 1), (5, 2)):
    p, sup, best, tools, np = _tower(n, stars=1)
    add_problem(L, "youdo", p,
                dict(intro="In this problem we add 1 more cube.", point=f"★ {n} cubes and 1 more is {n + 1}.", steps=[f"Count the tower: {n}.", "1 more cube.", f"Write {n + 1}."],
                     tell="“Start at the number. Count on 1.”", ell=f"Frame: “1 more than {n} is {n + 1}.”", tier2="Real cubes.",
                     watch=f"Writing {n}. Response: “Count the new cube too.”", stuck=_ON, tools=[TF_T(n), NT(0, 10, marker=n)]),
                sup, best=best, tools=tools, nopencil=np, at=at)
fill_teacher(L, {
    "prereq": [("“Say it with me: 2, 3, 4. What comes next?”", _AF), ("“Touch each counter once. How many?”", "Reteach the prerequisite: count a set. Touch each counter once and say one number."),
               ("“Count 1, 2, 3. What comes next?”", None)],
    "ido": [(None, _ON), ("“First 2 frogs. Then 1 more. How many now?”", "Reteach the prerequisite: count a small set. Act it out with 2 children, then 1 more joins."),
            ("“Finger on 8. Jump 1 box. What number?”", _AF)],
    "wedo": [(None, None), ("“Count 7. Draw 1 more. How many now?”", _ON), ("“Find 6. Jump 1 box right.”", _AF),
             ("“Is 4 more or less than 5?”", "Reteach the prerequisite: more and less. Build towers of 4, 5 and 6: which is taller?"),
             ("“1 more than what is 5?”", "Reteach the prerequisite: the number before. Point to 5 on the track. Step back 1 box.")],
    "youdo": [(None, None), (None, None), (None, None), (None, _ON), (None, _AF), (None, _ON), (None, _ON), (None, _AF),
              (None, "Reteach the prerequisite: 0 means none. Show an empty ten frame, then add 1 counter."),
              (None, "Reteach the prerequisite: the number before. Point to 9 on the track. Step back 1 box."), (None, _AF)],
    "exit": [("“Read it yourself. Draw 1 more counter.”", _ON), ("“Read it yourself. 1 more than what is 4?”", "Reteach the prerequisite: the number before. Step back 1 box from 4.")],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ tower problems
