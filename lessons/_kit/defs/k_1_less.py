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

TRK = lambda vals, cell=74, **k: trk(vals, cell=cell, h=68, fs=36, **k)
TRC = lambda vals: trk(vals, cell=62, h=60, fs=32)
TF10 = lambda n, take=0: nc(tfn(n, cell=58, take=take))
CUBE_T = lambda n: {"k": "cube", "n": n}
TFR_T = lambda n: {"k": "tenframe", "count": n}

WARM4 = [
    Wm(wq("Count the apples.", nc(group("apple", 5, s=50, per=5)), "{B}"), "5", "How many apples?", "Counting", "fluency"),
    Wm(wq("Circle the square.", wshapes("circle", "square", "tri")), "the square (in the middle)", "Circle the square.", "Shape", "last term"),
    Wm(wq("Find 1 more than 4.", TRK([2, 3, 4, None])), "5", "1 more than 4 is ___.", "1 more", "last week"),
    Wm(wq("Count back. What comes next?", TRK([6, 5, 4, None])), "3", "6, 5, 4, ___", "Count back", "last week"),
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
        vocab=[("less", "a smaller amount: 1 less cube"), ("before", "the number just behind: before 7 is 6"),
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
        dict(prompt="Tiny says: “1 less than 6 is 7.” Circle True or False.", svg=TRK([5, 6, 7], ring=(6,)), work=TF,
             a="False. 1 less than 6 is 5. 7 is 1 more."),
    ],
    youdo=[
        dict(stars=1, prompt="Take 1 cube away.", svg=tower_off(5), work=fr("1 less than 5 is {B}."), a="4"),
        dict(stars=1, prompt="Cross out 1 counter. Find 1 less.", svg=TF10(4, take=1), work=fr("1 less than 4 is {B}."), a="3"),
        dict(stars=1, wide=True, prompt="Find 1 less than 8 on the track.", svg=TRK([5, 6, 7, 8, 9, 10], ring=(8,)), work=fr("1 less than 8 is {B}."), a="7"),
        dict(stars=2, prompt="Circle 1 less than 10.", work=choices([11, 9, 8]), a="9"),
        dict(stars=2, wide=True, prompt="Complete the table.", svg=lmt([(None, 6, 7), (None, 2, 3)], cw=150), a="5; 1"),
        dict(stars=2, prompt="Find 1 less.", svg=dice(3, s=40), work=fr("{B} is 1 less than 3."), a="2"),
        dict(stars=3, prompt="Tiny says: “1 less than 1 is 0.” Circle True or False.", svg=TRK([0, 1, 2], ring=(1,)), work=TF, a="True"),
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
    strands=["counting (fluency)", "shape (last term)", "1 more (last week)", "count back (last week)"],
    checks=["5, 4, 3, 2.", "1 more than 3 is 4.", "Before 5 is 4."],
    gate="if a child cannot count back from 10 or say the number before on a track, stay there: chant back along the track, pointing.",
    vocab=[("less", "a smaller amount"), ("before", "the number just behind"), ("count back", "count the other way")],
    words=["“What does 1 less mean?”", "“How can you show 1 less?”", "“Where is 1 less than ___ on the track?”",
           "“What is the same and what is different about 1 more and 1 less?”"],
    routine="See it (tower), touch it (lift 1 cube off), say it (the stem), write it.",
    route=["Fix the word “less”: take 1 object away, name it.", "Recall 1 more; 1 less is the opposite.",
           "Cubes: build 7, lift 1 off, count what is left: 6.", "Number track: find the number, step back 1.",
           "Say both stems.", "Then ten frames and dice to practice."],
    ido_watch=["<b>Says 1 more (8):</b> “Less means smaller. The tower gets shorter.”", "<b>Counts all again from 1:</b> “Start at 7. Count back 1.”"],
    talk="Partner A builds a tower. Partner B lifts 1 cube off and says: “1 less than ___ is ___.” Swap.",
    wedo_watch=["<b>Writes 9 in the table:</b> “1 less goes on the left. Step back 1.”", "<b>Agrees with Tiny:</b> “7 comes after 6. Is that more or less?”"],
    stuck="Build the tower with real cubes and lift 1 off. Forced choice: “Is 1 less than 6 5 or 7?”",
    indep="Check every child's first ★ problem within 2 minutes. Cubes, ten frames and number tracks on every table. Read each question aloud.",
    skip="Protect: 1 less with cubes and on the track (★). Leave the table and the ★★★ track until the stem is secure.",
    exits=["5: takes 1 cube away.", "8: finds 1 less with no picture."],
    show="Show a tower of 4. “Show me 1 less. How do you know?” (3: I took 1 cube away.)",
    stems="“1 less than ___ is ___.” “___ is 1 less than ___.” “1 less is the number before.”",
    support="Cubes, a 0 to 10 number track, ten frames, a dice.",
)
finish_warm(L, WARM4, "Touch each apple; trace the square; use a number track for boxes 3 and 4.")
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
          "Add 1 cube to a tower of 3.", "Writing 2. Response: “More is bigger.”", tools=[CUBE_T(4)]),
        N("In this problem we find the number before.", "Before 5 is 1 step back: 4.", ["Find 5.", "Step back 1: 4."], "Frame: “Before 5 is 4.”",
          "Hop a finger back 1 box.", "Writing 6. Response: “Before is 1 step back.”",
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
          "Frame: “1 less than 3 is 2.”", "Hop a finger back 1 box.", "Stepping forward to 4. Response: “Less: step back.”", tools=[NT_T(0, 5)]),
    ],
    "wedo": [
        N("In this problem we roll a dice.", "5 dots. 1 less than 5 is 4.", ["Count the dots: 5.", "1 less: 4."], "Partners say: “1 less than 5 is 4.”",
          "Cover 1 dot with a finger and count the rest.", "Writing 6. Response: “Less is smaller.”", tools=[{"k": "dice", "n": 5}]),
        N("In this problem we count stairs.", "6, 5, 4: each tower is 1 less. 1 less than 4 is 3.", ["Count each tower.", "Next: 1 less than 4.", "Write 3."],
          "Frame: “1 less than 4 is 3.”", "Build the stairs with cubes.", "Writing 5. Response: “The stairs go down.”", tools=[CUBE_T(4)]),
        N("In this problem we complete a table.", "The 1 less box is the number before 8: 7.", ["Read the number: 8.", "1 less is before: 7."],
          "Frame: “1 less than 8 is 7.”", "Use the number track.", "Writing 9 in the 1 less box. Response: “9 is 1 more.”", tools=[NT_T(5, 10)]),
        N("In this problem we check Tiny.", "7 is 1 more than 6. 1 less than 6 is 5. False.", ["Find 6.", "Step back: 5.", "Circle False."],
          "Frame: “1 less than 6 is 5.”", "Tower of 6: lift 1 off.", "Circling True. Response: “Is 7 more or less than 6?”", tools=[NT_T(0, 10)]),
    ],
    "youdo": [
        N("In this problem we take 1 cube away.", "5 cubes, lift 1 off: 4.", ["Count 5.", "Lift 1 off.", "Write 4."], "Frame: “1 less than 5 is 4.”",
          "Real cubes.", "Writing 6. Response: “Shorter tower, smaller number.”", tell="“Take 1 away. Count what is left.”", tools=[CUBE_T(5)]),
        N("In this problem we use a ten frame.", "4 counters, 1 crossed out: 3.", ["Count 4.", "Count the ones not crossed out: 3."], "Frame: “1 less than 4 is 3.”",
          "Counters on a ten frame.", "Writing 4. Response: “1 is gone.”", tell="“Do not count the crossed-out one.”", tools=[TFR_T(4)]),
        N("In this problem we use a number track.", "1 step back from 8 is 7.", ["Finger on 8.", "Step back 1: 7."], "Frame: “1 less than 8 is 7.”",
          "Hop a finger back.", "Writing 9. Response: “Back, not forward.”", tell="“Step back 1 box.”", tools=[NT_T(5, 10)]),
        N("In this problem we choose 1 less.", "1 less than 10 is 9 (11 is 1 more).", ["Count back from 10: 9.", "Circle 9."], "Frame: “1 less than 10 is 9.”",
          "10 fingers up, put 1 down.", "Circling 11. Response: “11 is 1 more.”", tell="“Less is smaller.”", tools=[{"k": "fingers", "n": 10}]),
        N("In this problem we complete a table.", "1 less than 6 is 5. 1 less than 2 is 1.", ["Read 6: write 5.", "Read 2: write 1."], "Frame: “1 less than ___ is ___.”",
          "Number track.", "Writing 7 and 3. Response: “Look at the heading: 1 less.”", tell="“The 1 less box is the number before.”", tools=[NT_T(0, 10)]),
        N("In this problem we say it the other way.", "3 dots. 2 is 1 less than 3.", ["Count 3 dots.", "1 less: 2."], "Frame: “2 is 1 less than 3.”",
          "Cover 1 dot.", "Writing 4. Response: “Less means smaller.”", tell="“Same idea, other order.”", tools=[{"k": "dice", "n": 3}]),
        N("In this problem we check Tiny.", "1 cube, lift it off: none left, 0. True.", ["Find 1.", "Step back: 0.", "Circle True."], "Frame: “1 less than 1 is 0.”",
          "Take the last cube off a tower of 1.", "Circling False. Response: “No cubes left is 0.”", tell="“0 means none.”", reveals="Knows 0 is 1 less than 1."),
        N("In this problem we find 1 less again and again.", "10, 9, 8, 7, 6, 5: 1 less each time.", ["Say 10, 9.", "Write 8.", "Say 7, write 6 and 5."],
          "Frame: “1 less than ___ is ___.”", "Cube stairs or fingers.", "Writing 8, 9, 10. Response: “1 less each time: smaller.”",
          tell="“Say each number aloud.”", reveals="1 less is counting back."),
    ],
    "exit": [
        N("In this problem we take 1 cube away.", "5.", ["Lift 1 off. Count."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 7. Note it.", reveals="Takes 1 away to find 1 less."),
        N("In this problem we find 1 less than 9.", "8.", ["The number before 9."], "Read the question aloud.", "Read aloud.",
          "Writing 10. Note it.", reveals="Finds 1 less with no picture."),
    ],
})
