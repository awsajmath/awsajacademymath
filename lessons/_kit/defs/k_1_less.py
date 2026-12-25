"""Kindergarten · 1 less (K W03).
Sources: WRM Y1 Autumn Block 1 (Place value within 10) Step 9 and its Guide D teaching guide (Curriculum Hub).
1 less is the number before: take 1 cube off a tower ("walking down the stairs"), step back 1 on a number track,
cross out 1 counter on a ten frame. Say it both ways: "1 less than 7 is 6" and "6 is 1 less than 7". 1 less is the
opposite of 1 more. No − sign and no "take away" recording yet. Numbers within 10.
Test formats practised: circle 1 of 3 answers, True / False. K rules: at most 2 frame lines a problem, 4-page sheet.
Year build yb75."""
from defs._yb75 import (N, attach, finish_warm, guide, gd, fr, TF, wq, Wm, nc, choices, trk, tfn, lmt, dice, tower_off,
                        stairs, NT_T)
from defs._yb18 import wshapes, group
from defs._yb76_k import wcards

TRK = lambda vals, cell=74, **k: trk(vals, cell=cell, h=68, fs=36, **k)
TRC = lambda vals: trk(vals, cell=62, h=60, fs=32)
TF10 = lambda n, take=0: nc(tfn(n, cell=58, take=take))
CUBE_T = lambda n: {"k": "objects", "kind": "cube", "n": n, "color": "green"}
TFR_T = lambda n: {"k": "tenframe", "count": n}

WARM4 = [
    Wm(wq("Count the apples.", nc(group("apple", 5, s=50, per=5)), "{B}"), "5", "How many apples?", "Counting", "fluency"),
    Wm(wq("Circle the square.", wshapes("circle", "square", "tri")), "the square (in the middle)", "Circle the square.", "Shape", "earlier grade"),
    Wm(wq("Find 1 more than 4.", TRK([2, 3, 4, None])), "5", "1 more than 4 is ___.", "1 more", "last week"),
    Wm(wq("Circle the word for 3.", wcards(["five", "three", "two"], w=120, h=64, fs=32, gap=14)), "three", "Circle the word for 3.", "Number words", "2 weeks ago"),
]

L = dict(
    id="K_1_less", warm_h=30, check_h=48,
    tools=["numbertrack", "cube", "tenframe", "fingers"],
    grade="Kindergarten",
    title="1 less",
    ican="I can find 1 less than a number to 10.",
    ccss="K.CC.B.4",
    wrm="WRM Year 1 · Autumn Block 1 · Step 9",
    prereq=[
        dict(q=wq("Count back. Write the missing number.", TRC([5, 4, None, 2])), a="3", slide="5, 4, ___, 2"),
        dict(q=wq("Find 1 more than 3.", TRC([1, 2, 3, None])), a="4", slide="1 more than 3 is ___."),
        dict(q=wq("Write the number before 5.", TRC([3, None, 5])), a="4", slide="What comes before 5?"),
    ],
    intro=dict(
        vocab=[("less", "a smaller amount: 1 less cube"), ("before", "1 step back on the track: before 7 is 6"),
               ("count back", "count the other way: 7, 6, 5")],
        svg=tower_off(7),
        rule="Take 1 cube away. Count what is left. 1 less than 7 is 6.",
        stem="1 less than ___ is ___.",
    ),
    ido=[
        dict(prompt="Take 1 cube away. How many now?", svg=tower_off(7), work=fr("1 less than 7 is {B}."), a="6",
             notes="Build 7. Lift the top cube off. Count what is left: 6. Say: “1 less than 7 is 6.”"),
        dict(prompt="Cross out 1 counter. Find 1 less.", svg=TF10(9, take=1), work=fr("1 less than 9 is {B}."), a="8",
             notes="Count 9. 1 counter is crossed out. Count the rest: 8. Say: “8 is 1 less than 9.”"),
        dict(wide=True, prompt="Find 1 less than 3 on the track.", svg=TRK([0, 1, 2, 3, 4, 5], ring=(3,)), work=fr("1 less than 3 is {B}."), a="2",
             notes="Put a finger on 3. Step back 1 box: 2. 1 less is the number before."),
    ],
    wedo=[
        dict(prompt="Roll the dice. Find 1 less.", svg=dice(5, s=40), work=fr("1 less than 5 is {B}."), a="4"),
        dict(prompt="Count the cubes. Write 1 less.", svg=stairs(6, 5, 4), work=fr("6, 5, 4. 1 less than 4 is {B}."), a="3"),
        dict(wide=True, prompt="Complete the table.", svg=lmt([(None, 8, 9)], cw=150), a="7"),
        dict(prompt="Jaber says: “1 less than 6 is 7.” Circle True or False.", svg=TRK([5, 6, 7], ring=(6,)), work=TF,
             a="False. 1 less than 6 is 5. 7 is 1 more."),
    ],
    youdo=[
        dict(stars=1, prompt="Take 1 cube away.", svg=tower_off(5), work=fr("1 less than 5 is {B}."), a="4"),
        dict(stars=1, prompt="Cross out 1 counter. Find 1 less.", svg=TF10(4, take=1), work=fr("1 less than 4 is {B}."), a="3"),
        dict(stars=1, wide=True, prompt="Find 1 less than 8 on the track.", svg=TRK([5, 6, 7, 8, 9, 10], ring=(8,)), work=fr("1 less than 8 is {B}."), a="7"),
        dict(stars=2, prompt="Circle 1 less than 10.", work=choices([11, 9, 8]), a="9"),
        dict(stars=2, wide=True, prompt="Complete the table.", svg=lmt([(None, 6, 7), (None, 2, 3)], cw=150), a="5; 1"),
        dict(stars=2, prompt="Find 1 less.", svg=dice(3, s=40), work=fr("{B} is 1 less than 3."), a="2"),
        dict(stars=3, prompt="Fatima says: “1 less than 1 is 0.” Circle True or False.", svg=TRK([0, 1, 2], ring=(1,)), work=TF, a="True"),
        dict(stars=3, wide=True, prompt="1 less each time. Write the numbers.", svg=TRK([10, 9, None, 7, None, None]), a="8, 6, 5"),
    ],
    exit=[
        dict(wide=True, prompt="Take 1 cube away.", svg=tower_off(6), work=fr("1 less than 6 is {B}."), a="5"),
        dict(wide=True, prompt="Find 1 less than 9.", work=fr("1 less than 9 is {B}."), a="8"),
    ],
)
L["student_intro"] = "In this lesson we will find 1 less. We take 1 away and say the number before."

L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 1 · Step 9 · 1 less"
L["guide_url"] = "https://drive.google.com/file/d/12vrsp-2ovPsxtI1_rZGopW5uKRpoa2jG/view"
L["guide"] = guide(
    one="1 less than a number is the number before it, the opposite of 1 more: “1 less than ___ is ___.” “___ is 1 less than ___.”",
    dnm="1 less = take 1 away = the number before = count back 1. 1 less is the opposite of 1 more.",
    model="A cube tower with the top cube lifted off (walking down the stairs), then a number track (step back 1), then a ten frame.",
    avoid="The − sign and “take away” recording (later). Numbers over 10.",
    strands=["counting (fluency)", "shape (earlier grade)", "1 more (last week)", "number words (2 weeks ago)"],
    checks=["5, 4, 3, 2.", "1 more than 3 is 4.", "Before 5 is 4."],
    gate="if a child cannot count back from 10 or say the number before on a track, stay there: chant back along the track, pointing.",
    vocab=[("less", "a smaller amount"), ("before", "1 step back on the track"), ("count back", "count the other way")],
    words=["“What does 1 less mean?”", "“How can you show 1 less?”", "“Where is 1 less than ___ on the track?”",
           "“What is the same and what is different about 1 more and 1 less?”"],
    routine="See it (tower), touch it (lift 1 cube off), say it (the stem), write it.",
    route=["Fix the word “less”: take 1 object away, name it.", "Recall 1 more; 1 less is the opposite.",
           "Cubes: build 7, lift 1 off, count what is left: 6.", "Number track: find the number, step back 1.",
           "Say both stems.", "Then ten frames and dice to practice."],
    ido_watch=["<b>Says 1 more (8):</b> “Less means smaller. The tower gets shorter.”", "<b>Counts all again from 1:</b> “Start at 7. Count back 1.”"],
    talk="Partner A builds a tower. Partner B lifts 1 cube off and says: “1 less than ___ is ___.” Swap.",
    wedo_watch=["<b>Writes 9 in the table:</b> “1 less goes on the left. Step back 1.”", "<b>Agrees with Jaber:</b> “7 comes after 6. Is that more or less?”"],
    stuck="Build the tower with real cubes and lift 1 off. Forced choice: “Is 1 less than 6 5 or 7?”",
    indep="Check every child's first ★ problem within 2 minutes. Cubes, ten frames and number tracks on every table. Read each question aloud.",
    skip="Protect: 1 less with cubes and on the track (★). Leave the table and the ★★★ track until the stem is secure.",
    exits=["5: takes 1 cube away.", "8: finds 1 less with no picture."],
    show="Show a tower of 4. “Show me 1 less. How do you know?” (3: I took 1 cube away.)",
    stems="“1 less than ___ is ___.” “___ is 1 less than ___.” “1 less is the number before.”",
    support="Cubes, a 0 to 10 number track, ten frames, a die.",
)
finish_warm(L, WARM4, "Touch each apple; trace the square; use a number track for box 3; read the 3 words aloud for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: less, before and count back.",
                      point="When we take 1 cube away, the tower is 1 cube shorter, so the number is 1 less: 7, then 6. 6 comes just before 7.",
                      ell="Lift 1 cube off and say “1 less”. Students echo: “1 less than 7 is 6.” Point down for “less”.",
                      student="“1 less than 7 is 6.” “6 is 1 less than 7.” Choral, partner, alone.",
                      tier2="Each child builds 7 cubes, lifts 1 off and counts what is left. Stay within 5 first if needed.",
                      watch="Children who add 1. Response: “Less means a smaller amount. Is the tower taller or shorter?”")

attach(L, {
    "prereq": [
        N("In this problem we count back.", "5, 4, then 3, then 2.", ["Say 5, 4.", "Write 3."], "Frame: “5, 4, 3, 2.”",
          "Point along a number track.", "Writing 6. Response: “Back is smaller.”", tools=[NT_T(5, 1)]),
        N("In this problem we find 1 more.", "1 more than 3 is the next number: 4.", ["Find 3.", "Step on 1: 4."], "Frame: “1 more than 3 is 4.”",
          "Add 1 cube to a tower of 3.", "Writing 2. Response: “More is bigger.”", tools=[CUBE_T(3)]),
        N("In this problem we find the number before.", "Before 5 is 1 step back: 4.", ["Find 5.", "Step back 1: 4."], "Frame: “Before 5 is 4.”",
          "Jump a finger back 1 box.", "Writing 6. Response: “Before is 1 step back.”",
          stuck="Gate: if this is not secure, chant back along the track first.", tools=[NT_T(1, 10)]),
    ],
    "ido": [
        N("In this problem we take 1 cube away.", "The tower had 7. We lifted 1 off, so it is 1 cube shorter: 6. 1 less than 7 is 6.",
          ["Count the tower: 7.", "Lift 1 cube off.", "Count what is left: 6."], "Frame: “1 less than 7 is 6.”", "Build 7 real cubes and lift 1 off.",
          "Writing 8. Response: “The tower got shorter. Less means smaller.”", say="“Like walking down the stairs: 1 step down.”", tools=[CUBE_T(7)]),
        N("In this problem we use a ten frame.", "9 counters, 1 crossed out: 8 are left. 8 is 1 less than 9.",
          ["Count 9.", "1 is crossed out.", "Count the rest: 8."], "Frame: “8 is 1 less than 9.”", "Real counters on a ten frame: take 1 off.",
          "Counting the crossed-out counter. Response: “Crossed out means gone.”", tools=[TFR_T(9)]),
        N("In this problem we use a number track.", "1 less is the number before: 1 step back from 3 is 2.", ["Finger on 3.", "Step back 1.", "Say 2."],
          "Frame: “1 less than 3 is 2.”", "Jump a finger back 1 box.", "Stepping forward to 4. Response: “Less: step back.”", tools=[NT_T(0, 5)]),
    ],
    "wedo": [
        N("In this problem we roll a die.", "5 dots. 1 less than 5 is 4.", ["Count the dots: 5.", "1 less: 4."], "Partners say: “1 less than 5 is 4.”",
          "Cover 1 dot with a finger and count the rest.", "Writing 6. Response: “Less is smaller.”", tools=[{"k": "dice", "n": 1, "value": 5}]),
        N("In this problem we count stairs.", "6, 5, 4: each tower is 1 less. 1 less than 4 is 3.", ["Count each tower.", "Next: 1 less than 4.", "Write 3."],
          "Frame: “1 less than 4 is 3.”", "Build the stairs with cubes.", "Writing 5. Response: “The stairs go down.”", tools=[CUBE_T(4)]),
        N("In this problem we complete a table.", "The 1 less box is the number before 8: 7.", ["Read the number: 8.", "1 less is before: 7."],
          "Frame: “1 less than 8 is 7.”", "Use the number track.", "Writing 9 in the 1 less box. Response: “9 is 1 more.”", tools=[NT_T(5, 10)]),
        N("In this problem we check Jaber.", "7 is 1 more than 6. 1 less than 6 is 5. False.", ["Find 6.", "Step back: 5.", "Circle False."],
          "Frame: “1 less than 6 is 5.”", "Tower of 6: lift 1 off.", "Circling True. Response: “Is 7 more or less than 6?”", tools=[NT_T(0, 10)]),
    ],
    "youdo": [
        N("In this problem we take 1 cube away.", "5 cubes, lift 1 off: 4.", ["Count 5.", "Lift 1 off.", "Write 4."], "Frame: “1 less than 5 is 4.”",
          "Real cubes.", "Writing 6. Response: “Shorter tower, smaller number.”", tell="“Take 1 away. Count what is left.”", tools=[CUBE_T(5)]),
        N("In this problem we use a ten frame.", "4 counters, 1 crossed out: 3.", ["Count 4.", "Count the ones not crossed out: 3."], "Frame: “1 less than 4 is 3.”",
          "Counters on a ten frame.", "Writing 4. Response: “1 is gone.”", tell="“Do not count the crossed-out one.”", tools=[TFR_T(4)]),
        N("In this problem we use a number track.", "1 step back from 8 is 7.", ["Finger on 8.", "Step back 1: 7."], "Frame: “1 less than 8 is 7.”",
          "Jump a finger back.", "Writing 9. Response: “Back, not forward.”", tell="“Step back 1 box.”", tools=[NT_T(5, 10)]),
        N("In this problem we choose 1 less.", "1 less than 10 is 9 (11 is 1 more).", ["Count back from 10: 9.", "Circle 9."], "Frame: “1 less than 10 is 9.”",
          "10 fingers up, put 1 down.", "Circling 11. Response: “11 is 1 more.”", tell="“Less is smaller.”", tools=[{"k": "fingers", "n": 10}]),
        N("In this problem we complete a table.", "1 less than 6 is 5. 1 less than 2 is 1.", ["Read 6: write 5.", "Read 2: write 1."], "Frame: “1 less than ___ is ___.”",
          "Number track.", "Writing 7 and 3. Response: “Look at the heading: 1 less.”", tell="“The 1 less box is the number before.”", tools=[NT_T(0, 10)]),
        N("In this problem we say it the other way.", "3 dots. 2 is 1 less than 3.", ["Count 3 dots.", "1 less: 2."], "Frame: “2 is 1 less than 3.”",
          "Cover 1 dot.", "Writing 4. Response: “Less means smaller.”", tell="“Same idea, other order.”", tools=[{"k": "dice", "n": 1, "value": 3}]),
        N("In this problem we check Fatima.", "1 cube, lift it off: none left, 0. True.", ["Find 1.", "Step back: 0.", "Circle True."], "Frame: “1 less than 1 is 0.”",
          "Take the last cube off a tower of 1.", "Circling False. Response: “No cubes left is 0.”", tell="“0 means none.”", reveals="Knows 0 is 1 less than 1.", tools=[NT_T(0, 2)]),
        N("In this problem we find 1 less again and again.", "10, 9, 8, 7, 6, 5: 1 less each time.", ["Say 10, 9.", "Write 8.", "Say 7, write 6 and 5."],
          "Frame: “1 less than ___ is ___.”", "Cube stairs or fingers.", "Writing 8, 9, 10. Response: “1 less each time: smaller.”",
          tell="“Say each number aloud.”", reveals="1 less is counting back.", tools=[NT_T(10, 5, hide=[8, 6, 5])]),
    ],
    "exit": [
        N("In this problem we take 1 cube away.", "5.", ["Lift 1 off. Count."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 7. Note it.", reveals="Takes 1 away to find 1 less.", tools=[CUBE_T(6)]),
        N("In this problem we find 1 less than 9.", "8.", ["The number before 9."], "Read the question aloud.", "Read aloud.",
          "Writing 10. Note it.", reveals="Finds 1 less with no picture.", tools=[NT_T(5, 10)]),
    ],
})

# ---- 26 Nov: Visual / concrete support card on every problem, warm-up teacher wording and tools (QA qw1)
from lessons import _gd


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


add_support(L, {
    "prereq": [
        S(["Make cube towers of 5, 4, 3, 2 in a row.", "Point to each tower. Say the numbers back."], ["Draw the track 5, 4, ___, 2.", "Jump a finger back 1 box each time."],
          "“Back means 1 smaller each time: 5, 4, 3, 2.”", [NT_T(5, 1, hide=[3])]),
        S(["Build a tower of 3 cubes.", "Add 1 cube. Count: 4."], ["Draw 3 dots. Draw 1 more dot.", "Count all the dots: 4."], "“1 more makes the tower 1 taller.”", [CUBE_T(3)]),
        S(["Make cube towers of 3, 4, 5 in a row.", "Point to 5. Step back 1 tower: 4."], ["Draw the track 3, ___, 5.", "Put a finger on 5. Jump back 1 box."], "“Before 5 is 1 step back: 4.”", [NT_T(1, 5, hide=[4])]),
    ],
    "ido": [
        S(["Build a tower of 7 cubes. Count: 7.", "Lift the top cube off.", "Count what is left: 6."], ["Draw 7 squares in a tower.", "Cross out the top one. Count the rest: 6."],
          "“The tower is 1 cube shorter, so the number is 1 less: 6.”", [CUBE_T(7), NT_T(0, 10, marker=7)]),
        S(["Put 9 counters on a ten frame.", "Take 1 counter off.", "Count the rest: 8."], ["Draw 9 dots on a ten frame.", "Cross out 1 dot. Count the rest: 8."],
          "“9 take 1 away leaves 8. 8 is 1 less than 9.”", [TFR_T(9)]),
        S(["Make cube towers of 0 to 5 cubes in a row.", "Point to 3. Step back 1 tower: 2."], ["Draw a number track 0 to 5.", "Ring 3. Draw a jump back to 2."],
          "“1 less is the number before. 1 step back from 3 is 2.”", [NT_T(0, 5, marker=3)]),
    ],
    "wedo": [
        S(["Put 5 counters in a die pattern.", "Cover 1 counter with your hand.", "Count the rest: 4."], ["Draw the 5 dots.", "Cross out 1 dot. Count: 4."],
          "“5 dots, 1 gone: 4 dots. 1 less than 5 is 4.”", [{"k": "dice", "n": 1, "value": 5}, TFR_T(5)]),
        S(["Build towers of 6, 5 and 4 cubes.", "Build the next tower: 1 cube less than 4.", "Count it: 3."], ["Draw 3 steps going down: 6, 5, 4.", "Draw the next step: 3 squares."],
          "“Each tower is 1 less. The stairs go down by 1.”", [CUBE_T(4), NT_T(10, 0, marker=4)]),
        S(["Build a tower of 8 cubes.", "Lift 1 off. Count: 7.", "Add 1 back and 1 more: 9."], ["Draw a track 6 to 10.", "Ring 8. Jump back 1 to 7. Jump on 1 to 9."],
          "“1 less is 1 step back. 1 more is 1 step on.”", [NT_T(6, 10, marker=8, hide=[7])]),
        S(["Build a tower of 6 cubes.", "Lift 1 off. Count: 5, not 7."], ["Draw a track 5, 6, 7.", "Ring 6. Point back 1: 5. Point on 1: 7."],
          "“7 is 1 more than 6. 1 less is 5. Jaber is wrong.”", [CUBE_T(6), NT_T(4, 8, marker=6)]),
    ],
    "youdo": [
        S(["Build a tower of 5 cubes.", "Lift 1 cube off.", "Count what is left: 4."], ["Draw 5 squares in a tower.", "Cross out the top one. Count: 4."],
          "“The tower got shorter, so the number is less: 4.”", [CUBE_T(5)]),
        S(["Put 4 counters on a ten frame.", "Take 1 off. Count: 3."], ["Draw 4 dots.", "Cross out 1. Count the rest: 3."], "“4 counters, 1 gone: 3 are left.”", [TFR_T(4)]),
        S(["Make cube towers of 5 to 10 in a row.", "Point to 8. Step back 1 tower: 7."], ["Draw a track 5 to 10.", "Ring 8. Draw a jump back to 7."], "“Back 1 box is 1 less: 7.”", [NT_T(5, 10, marker=8)]),
        S(["Show 10 fingers.", "Put 1 finger down. Count: 9."], ["Draw 10 dots in a ten frame.", "Cross out 1 dot. Count: 9."], "“1 less than 10 is 9. 11 is 1 more.”", [{"k": "fingers", "n": 10}, TFR_T(10)]),
        S(["Build a tower of 6. Lift 1 off: 5.", "Build a tower of 2. Lift 1 off: 1."], ["Draw a track 0 to 7.", "Jump back 1 from 6, then 1 from 2."], "“The 1 less box is 1 step back.”", [NT_T(0, 7)]),
        S(["Put 3 counters in a die pattern.", "Cover 1. Count the rest: 2."], ["Draw 3 dots. Cross out 1.", "Count: 2."], "“2 is 1 less than 3. Same idea, other order.”", [{"k": "dice", "n": 1, "value": 3}, TFR_T(3)]),
        S(["Build a tower of 1 cube.", "Lift it off. How many are left? None: 0."], ["Draw a track 0, 1, 2.", "Ring 1. Jump back to 0."], "“No cubes left is 0. 1 less than 1 is 0.”", [CUBE_T(1), NT_T(0, 2, marker=1)]),
        S(["Build cube stairs 10, 9, 8, 7, 6, 5.", "Lift 1 cube off each time. Say the number."], ["Draw the track 10 to 5.", "Jump back 1 box each time. Write each number."],
          "“1 less each time is counting back: 10, 9, 8, 7, 6, 5.”", [NT_T(10, 5, hide=[8, 6, 5])]),
    ],
    "exit": [
        S(["Build a tower of 6 cubes.", "Lift 1 off. Count: 5."], ["Draw 6 squares.", "Cross out 1. Count: 5."], "“Take 1 away. Count what is left.”", [CUBE_T(6)]),
        S(["Show 9 fingers.", "Put 1 down. Count: 8."], ["Draw a track 5 to 10.", "Ring 9. Jump back 1: 8."], "“1 less than 9 is the number before 9: 8.”", [NT_T(5, 10, marker=9), {"k": "fingers", "n": 9}]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count apples.", steps=["Touch each apple.", "Say one number for each apple.", "Write the last number: 5."],
        point="The last number we say tells how many: 5.", ell="Frame: “There are 5 apples.”", tier2="Move a counter onto each apple as you count.",
        watch="Counting an apple twice. Response: “Touch each apple once.”", tools=[{"k": "objects", "kind": "apple", "n": 5}],
        support=S(["Put 5 real apples or counters in a line.", "Move each one as you count: 1, 2, 3, 4, 5."], ["Draw 5 dots.", "Check off each dot as you count."],
                  "“The last number tells how many.”", [{"k": "objects", "kind": "apple", "n": 5}])),
    _gd(intro="In this box we find the square.", steps=["Look at the 3 shapes.", "Find 4 straight sides, all the same.", "Circle the square."],
        point="A square has 4 straight sides that are the same length and 4 corners.", ell="Frame: “This is a square. It has 4 sides.”",
        tier2="Trace each shape with a finger. Count the sides.", watch="Circling the triangle. Response: “Count the sides: 3 or 4?”",
        tools=[{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "hideNames": True}],
        support=S(["Hold a circle, a square and a triangle block.", "Run a finger around each. Count the sides."], ["Draw a square.", "Number its 4 sides."],
                  "“4 sides, all the same: a square.”", [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["sides"]}])),
    _gd(intro="In this box we find 1 more than 4.", steps=["Find 4 on the track.", "Step on 1 box.", "Write 5."],
        point="1 more is the next number: the tower gets 1 cube taller.", ell="Frame: “1 more than 4 is 5.”", tier2="Add 1 cube to a tower of 4. Count.",
        watch="Writing 3. Response: “More is bigger. Step on, not back.”", tools=[NT_T(2, 5, hide=[5], marker=4)],
        support=S(["Build a tower of 4 cubes.", "Add 1 cube. Count: 5."], ["Draw 4 dots. Draw 1 more.", "Count all: 5."], "“1 more makes 1 bigger: 5.”", [CUBE_T(4)])),
    _gd(intro="In this box we read number words.", steps=["Read each word aloud.", "Find the word for 3.", "Circle “three”."],
        point="A number word says the number in letters: three means 3.", ell="Say each word, point to the number: “three, 3”.", tier2="Show 3 fingers. Match to the word card “three”.",
        watch="Circling “two”. Response: “two is 2. Which word is 3?”", tools=[{"k": "fingers", "n": 3}],
        support=S(["Put 3 counters next to word cards five, three, two.", "Read each card. Match 3 counters to “three”."], ["Draw 3 dots under the word “three”."],
                  "“three is the word for 3.”", [{"k": "fingers", "n": 3}, {"k": "numcards", "from": 1, "to": 5}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "objects", "kind": "apple", "n": 5}, {"k": "countmat", "n": 5, "kind": "apple", "layout": "line"}, {"k": "tenframe", "count": 5}],
        [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["square"]}],
        [{"k": "numbertrack", "from": 1, "to": 8, "hide": [5], "marker": 4}, {"k": "cube", "towers": [4, 5]}, {"k": "tenframe", "count": 4}],
        [{"k": "fingers", "n": 3}, {"k": "tenframe", "count": 3}, {"k": "flashdots", "n": 3, "style": "fingers", "seconds": 2}],
    ],
    "prereq": [
        [{"k": "numbertrack", "from": 5, "to": 1}, {"k": "numberline", "from": 1, "to": 5, "labels": "all"}, {"k": "cube", "towers": [1, 2, 3, 4, 5]}],
        [{"k": "cube", "n": 3}, {"k": "numbertrack", "from": 0, "to": 7, "hide": [4], "marker": 3}],
        [{"k": "numbertrack", "from": 1, "to": 10}, {"k": "numberline", "from": 1, "to": 10, "labels": "all"}, {"k": "numcards", "from": 1, "to": 10}],
    ],
    "ido": [
        [{"k": "cube", "n": 7}, {"k": "numbertrack", "from": 3, "to": 10, "hide": [6], "marker": 7}],
        [{"k": "tenframe", "count": 9}, {"k": "numbertrack", "from": 5, "to": 10, "hide": [8], "marker": 9}, {"k": "cube", "towers": [9, 8]}],
        [{"k": "numbertrack", "from": 0, "to": 6, "hide": [2], "marker": 3}, {"k": "cube", "towers": [3, 2]}, {"k": "tenframe", "count": 3}],
    ],
    "wedo": [
        [{"k": "dice", "n": 1, "value": 5}, {"k": "numbertrack", "from": 1, "to": 8, "hide": [4], "marker": 5}, {"k": "cube", "towers": [5, 4]}],
        [{"k": "cube", "n": 4}, {"k": "numbertrack", "from": 0, "to": 7, "hide": [3], "marker": 4}],
        [{"k": "numbertrack", "from": 5, "to": 10}, {"k": "numberline", "from": 5, "to": 10, "labels": "all"}, {"k": "cube", "towers": [5, 6, 7, 8, 9, 10]}],
        [{"k": "numbertrack", "from": 2, "to": 9, "hide": [5], "marker": 6}, {"k": "cube", "towers": [6, 5]}, {"k": "tenframe", "count": 6}],
    ],
    "youdo": [
        [{"k": "cube", "n": 5}, {"k": "numbertrack", "from": 1, "to": 8, "hide": [4], "marker": 5}],
        [{"k": "tenframe", "count": 4}, {"k": "numbertrack", "from": 0, "to": 7, "hide": [3], "marker": 4}, {"k": "cube", "towers": [4, 3]}],
        [{"k": "numbertrack", "from": 4, "to": 10, "hide": [7], "marker": 8}, {"k": "cube", "towers": [8, 7]}, {"k": "tenframe", "count": 8}],
        [{"k": "fingers", "n": 10}, {"k": "numbertrack", "from": 6, "to": 10, "hide": [9], "marker": 10}, {"k": "cube", "towers": [10, 9]}],
        [{"k": "numbertrack", "from": 0, "to": 10}, {"k": "numberline", "from": 0, "to": 10, "labels": "all"}, {"k": "numcards", "from": 0, "to": 10}],
        [{"k": "dice", "n": 1, "value": 3}, {"k": "numbertrack", "from": 0, "to": 6, "hide": [2], "marker": 3}, {"k": "cube", "towers": [3, 2]}],
        [{"k": "numbertrack", "from": 0, "to": 4, "hide": [0], "marker": 1}, {"k": "cube", "towers": [1, 0]}, {"k": "tenframe", "count": 1}],
        [{"k": "numbertrack", "from": 10, "to": 5, "hide": [8, 6, 5]}, {"k": "numberline", "from": 5, "to": 10, "labels": "all", "marks": [{"at": 8, "show": "?", "answer": 8}, {"at": 6, "show": "?", "answer": 6}, {"at": 5, "show": "?", "answer": 5}]}, {"k": "cube", "towers": [5, 6, 7, 8, 9, 10]}],
    ],
    "exit": [
        [{"k": "cube", "n": 6}, {"k": "numbertrack", "from": 2, "to": 9, "hide": [5], "marker": 6}],
        [{"k": "numbertrack", "from": 5, "to": 10, "hide": [8], "marker": 9}, {"k": "cube", "towers": [9, 8]}, {"k": "tenframe", "count": 9}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "countmat", "n": 5, "kind": "apple", "layout": "line"}, {"k": "dotcards", "n": 5, "layout": "line"}),
        ({"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}),
        ({"k": "cube", "n": 4}, {"k": "dotcards", "n": 4, "layout": "line"}),
        ({"k": "numcards", "from": 1, "to": 5}, {"k": "dotcards", "n": 3, "layout": "line"}),
    ],
    "prereq": [
        ({"k": "cube", "towers": [5, 4, 3, 2]}, {"k": "numbertrack", "from": 2, "to": 5}),
        ({"k": "cube", "n": 3}, {"k": "dotcards", "n": 3, "layout": "line"}),
        ({"k": "cube", "towers": [3, 4, 5]}, {"k": "numbertrack", "from": 3, "to": 5, "marker": 5}),
    ],
    "ido": [
        ({"k": "cube", "n": 7}, {"k": "numbertrack", "from": 3, "to": 10, "hide": [6], "marker": 7}),
        ({"k": "tenframe", "count": 9}, {"k": "numbertrack", "from": 5, "to": 10, "hide": [8], "marker": 9}),
        ({"k": "cube", "towers": [0, 1, 2, 3, 4, 5]}, {"k": "numbertrack", "from": 0, "to": 5, "marker": 3}),
    ],
    "wedo": [
        ({"k": "dice", "n": 1, "value": 5}, {"k": "dotcards", "n": 5, "layout": "line"}),
        ({"k": "cube", "towers": [5, 4]}, {"k": "cube", "n": 4}),
        ({"k": "cube", "n": 8}, {"k": "numbertrack", "from": 6, "to": 10, "marker": 8}),
        ({"k": "cube", "n": 6}, {"k": "numbertrack", "from": 5, "to": 7, "marker": 6}),
    ],
    "youdo": [
        ({"k": "cube", "n": 5}, {"k": "numbertrack", "from": 1, "to": 8, "hide": [4], "marker": 5}),
        ({"k": "tenframe", "count": 4}, {"k": "dotcards", "n": 4, "layout": "line"}),
        ({"k": "cube", "towers": [5, 6, 7, 8, 9, 10]}, {"k": "numbertrack", "from": 5, "to": 10, "marker": 8}),
        ({"k": "fingers", "n": 10}, {"k": "tenframe", "count": 10}),
        ({"k": "cube", "n": 6}, {"k": "numbertrack", "from": 0, "to": 7}),
        ({"k": "dice", "n": 1, "value": 3}, {"k": "dotcards", "n": 3, "layout": "line"}),
        ({"k": "cube", "n": 1}, {"k": "numbertrack", "from": 0, "to": 2, "marker": 1}),
        ({"k": "cube", "towers": [10, 9, 8, 7, 6, 5]}, {"k": "numbertrack", "from": 10, "to": 5}),
    ],
    "exit": [
        ({"k": "cube", "n": 6}, {"k": "numbertrack", "from": 2, "to": 9, "hide": [5], "marker": 6}),
        ({"k": "fingers", "n": 9}, {"k": "numbertrack", "from": 5, "to": 10, "marker": 9}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many apples with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'objects', 'kind': 'apple', 'n': 5}),
        dict(mode='point', prompt='Point to the square.', at='middle', correct_when='Points to the square (in the middle)', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle'], 'hideNames': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'numbertrack', 'from': 1, 'to': 8, 'hide': [5], 'marker': 4}),
        dict(mode='tap', card='word', prompt='Point to the word for 3.', choices=['two', 'three', 'four'], answer='three', correct_when='Points to or taps three: three', tool={'k': 'fingers', 'n': 3}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'numbertrack', 'from': 5, 'to': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'cube', 'n': 3}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[3, 4, 5], answer=4, correct_when='Points to or taps 4: 4', tool={'k': 'numbertrack', 'from': 1, 'to': 10}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'cube', 'n': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'numbertrack', 'from': 0, 'to': 6, 'hide': [2], 'marker': 3}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'dice', 'n': 1, 'value': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'cube', 'n': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'numbertrack', 'from': 5, 'to': 10}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Jaber right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. 1 less than 6 is 5. 7 is 1 more.', tool={'k': 'numbertrack', 'from': 2, 'to': 9, 'hide': [5], 'marker': 6}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'cube', 'n': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'tenframe', 'count': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'numbertrack', 'from': 4, 'to': 10, 'hide': [7], 'marker': 8}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[8, 9, 10], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'fingers', 'n': 10}),
        dict(mode='say', prompt='Say the answer.', frame='5; ___', correct_when='Says it (or points while the adult says it): 5; 1', tool={'k': 'numbertrack', 'from': 0, 'to': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'dice', 'n': 1, 'value': 3}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Fatima right?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): True', tool={'k': 'numbertrack', 'from': 0, 'to': 4, 'hide': [0], 'marker': 1}),
        dict(mode='say', prompt='Say the numbers.', frame='8, 6, ___', correct_when='Says it (or points while the adult says it): 8, 6, 5', tool={'k': 'numbertrack', 'from': 10, 'to': 5, 'hide': [8, 6, 5]}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'cube', 'n': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numbertrack', 'from': 5, 'to': 10, 'hide': [8], 'marker': 9}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402


def _tower(n, stars=None, done=False):
    """the I Do 1 type: a tower of n with its top cube lifted off; 1 less than n. done: the first step is written."""
    work = (fr(f"{n} cubes. 1 cube is off.") if done else "") + fr(f"1 less than {n} is {{B}}.")
    p = dict(prompt="Take 1 cube away. How many now?" if done else "Take 1 cube away.", svg=tower_off(n), work=work, a=str(n - 1))
    if stars: p["stars"] = stars
    sup = dict(concrete=[f"Build a tower of {n} cubes.", "Lift the top cube off.", f"Count what is left: {n - 1}."],
               visual=[f"Draw {n} squares in a tower.", f"Cross out the top one. Count the rest: {n - 1}."],
               say=f"“The tower is 1 cube shorter: {n - 1}.”", tools=[CUBE_T(n)])
    best = [{"k": "cube", "n": n}, {"k": "numbertrack", "from": max(0, n - 4), "to": min(10, n + 3), "hide": [n - 1], "marker": n}]
    tools = ({"k": "cube", "n": n}, {"k": "numbertrack", "from": max(0, n - 4), "to": min(10, n + 3), "hide": [n - 1], "marker": n})
    np = dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[n - 2, n - 1, n], answer=n - 1,
              correct_when=f'Shows {n - 1} (fingers or the {n - 1} card): {n - 1}', tool={'k': 'cube', 'n': n})
    return p, sup, best, tools, np


_ST = "Reteach the prerequisite: count back 1. Build a tower, lift 1 cube off, and count what is left."
_TR = "Reteach the prerequisite: the number before. Chant back along a 0 to 10 track, pointing to each box."
# decision 7: a partly worked We Do 1 (the I Do 1 type): 8 cubes, the top cube is already off; students count what is left
p, sup, best, tools, np = _tower(8, done=True)
p["notes"] = "Partly worked: the tower is 8 and the top cube is already off. Students count what is left and write 7."
add_problem(L, "wedo", p,
            dict(intro="In this problem we finish the last step.", point="The tower had 8 cubes. 1 cube is off, so the tower is 1 cube shorter: 7.",
                 steps=["Read the first line together: 8 cubes. 1 cube is off.", "Touch and count the cubes left: 1 to 7.", "Students write 7 in the box."],
                 say="“The tower had 8. 1 cube is off. How many now?”", student="“1 less than 8 is 7.”",
                 ell="Frame: “1 less than 8 is ___.”", tier2="Build 8 real cubes and lift 1 off.", watch="Writing 9. Response: “The tower got shorter. Less is smaller.”",
                 stuck=_ST, tools=[CUBE_T(8)]),
            sup, best=best, tools=tools, nopencil=np, at=0)
# decision 7: 3 ★ problems of one type in a row (take 1 cube off a tower): 5, and new 9 and 3
for n, at in ((9, 1), (3, 2)):
    p, sup, best, tools, np = _tower(n, stars=1)
    add_problem(L, "youdo", p,
                dict(intro="In this problem we take 1 cube away.", point=f"★ {n} cubes, lift 1 off: {n - 1}.", steps=[f"Count {n}.", "Lift 1 off.", f"Write {n - 1}."],
                     tell="“Take 1 away. Count what is left.”", ell=f"Frame: “1 less than {n} is {n - 1}.”", tier2="Real cubes.",
                     watch=f"Writing {n + 1}. Response: “Shorter tower, smaller number.”", stuck=_ST, tools=[CUBE_T(n)]),
                sup, best=best, tools=tools, nopencil=np, at=at)
fill_teacher(L, {
    "prereq": [("“Say it with me: 5, 4. What comes next?”", _TR), ("“Find 3. Step on 1 box.”", "Reteach the prerequisite: 1 more. Add 1 cube to a tower of 3 and count."),
               ("“Find 5. Step back 1 box.”", None)],
    "ido": [(None, _ST), ("“9 counters. 1 is crossed out. Count the rest.”", "Reteach the prerequisite: count a set once. Touch each counter as you count; skip the crossed-out one."),
            ("“Finger on 3. Step back 1 box. What number?”", _TR)],
    "wedo": [(None, None), ("“5 dots. Cover 1 dot. How many now?”", "Reteach the prerequisite: count dots. Touch each dot once as you count."),
             ("“Each tower is 1 cube less. What is 1 less than 4?”", _ST), ("“Read the number. Step back 1 box.”", _TR),
             ("“Find 6. Step back 1. Is it 7?”", "Reteach the prerequisite: more and less. Build towers of 6 and 7: which is taller?")],
    "youdo": [(None, _ST), (None, None), (None, None), (None, "Reteach the prerequisite: count a set once. Touch each counter; skip the crossed-out one."),
              (None, _TR), (None, "Reteach the prerequisite: count back from 10. Put 10 fingers up and fold 1 down."), (None, _TR),
              (None, "Reteach the prerequisite: count dots. Touch each dot once."), (None, "Reteach the prerequisite: 0 means none. Take the last cube off: none left."),
              (None, _TR)],
    "exit": [("“Read it yourself. Take 1 away.”", _ST), ("“Read it yourself. What comes before 9?”", _TR)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ tower problems
