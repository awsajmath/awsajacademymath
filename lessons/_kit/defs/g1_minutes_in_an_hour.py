"""Grade 1 · Minutes in an hour (support block).
Sources: WRM Y2 Summer Block 2 (Time) Step 6 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). Count in 5s around the clock: 12 numbers, 5 minutes each, 60 minutes in an hour. Half an hour is 30
minutes, a quarter of an hour 15, three quarters 45. 1 hour and some more minutes as a bar model (60 + 20 = 80
minutes) and back (85 minutes = 1 hour and 25 minutes); compare durations in minutes. Durations stay under 100
minutes. Fractions of an hour are written in words. Pictures are our own: a clock with the minutes in 5s around the
outside, bar models. Test formats: multiple choice, true or false, "Explain why". Year build yb46 (24 Nov)."""
from defs._yb46 import (N, attach, finish_warm, guide, gd, wq, Wm, calc, fr, frs, big, choices, TF, mc, clock, min_bar)
from defs._k_w09 import trk

MIN = fr("{B} minutes")
CL = lambda t="12:00", **k: dict({"k": "clock", "time": t, "digital": False, "hands": True}, **k)
NL = lambda a, b: {"k": "numberline", "from": a, "to": b}

WARM4 = [
    calc("9 + 9 =", "18", "Doubles", "fluency"),
    Wm(wq("What time is it?", clock(3, 0, r=100), "{B} o'clock"), "3 o'clock", "What time does the clock show?", "Time", "last week"),
    Wm(wq("Count in 5s.", trk([20, 25, 30, None], cell=64, h=60, fs=30)), "35", "Count in 5s: 20, 25, 30, ___", "Counting", "last month"),
    dict(q='<p class="big">60 − 20</p>', a="40", slide="60 − 20 = ___", strand="Subtract tens", when="last term", calc=True),
]

L = dict(
    id="G1_Minutes_in_an_hour", warm_h=30, check_h=46,
    tools=["clock", "numberline", "bar"],
    grade="Grade 1",
    title="Minutes in an hour",
    ican="I can say how many minutes are in an hour. I can find minutes in half and a quarter of an hour.",
    ccss="1.MD.B.3 (readiness), 2.MD.C.7 (readiness)",
    wrm="WRM Year 2 · Summer Block 2 · Step 6",
    prereq=[
        dict(q=wq("What time is it?", clock(6, 30, r=100), "half past {B}"), a="6", slide="It is half past ___."),
        dict(q=wq("Count in 5s.", trk([5, 10, 15, None], cell=64, h=60, fs=30)), a="20", slide="Count in 5s: 5, 10, 15, ___"),
        dict(q=wq("Circle the longer time.", None, None) + choices(["1 minute", "1 hour"]), a="1 hour", slide="Which is longer: 1 minute or 1 hour?"),
    ],
    intro=dict(
        vocab=[("minute", "a short unit of time"), ("hour", "60 minutes"), ("minute hand", "the long hand on a clock")],
        svg=clock(12, 0, r=110, fives=True),
        rule="The minute hand goes all the way around in 1 hour. Count in 5s: 60 minutes in 1 hour.",
        stem="There are ___ minutes in an hour. There are ___ minutes in half an hour.",
    ),
    ido=[
        dict(prompt="Count in 5s around the clock.", svg=clock(None, r=110, fives=True, five_blanks=(15, 30, 45, 60)), work=MIN,
             a="15, 30, 45, 60; 60 minutes",
             notes="Each number is 5 minutes. Count 5, 10, 15 ... 60. There are 60 minutes in 1 hour."),
        dict(prompt="How many minutes in half an hour?", svg=clock(12, 30, r=110, fives=True), work=MIN, a="30",
             notes="The minute hand goes half way around, to the 6. Count in 5s to 6: 30. Half an hour is 30 minutes."),
        dict(prompt="1 hour and 20 minutes. How many minutes?", svg=min_bar([(60, "60"), (20, "20")]), work=MIN, a="80",
             notes="1 hour is 60 minutes. 60 + 20 = 80. So 1 hour and 20 minutes is 80 minutes."),
    ],
    wedo=[
        dict(prompt="How many minutes in a quarter of an hour?", svg=clock(12, 15, r=110, fives=True), work=MIN, a="15"),
        dict(prompt="How many minutes in three quarters of an hour?", svg=clock(12, 45, r=110, fives=True), work=MIN, a="45"),
        dict(prompt="1 hour and 30 minutes. How many minutes?", svg=min_bar([(60, "60"), (30, "30")]), work=MIN, a="90"),
        dict(prompt="Talal says: “There are 100 minutes in an hour.” Circle True or False.", svg=None, work=TF + MIN,
             a="False. 60 minutes."),
    ],
    youdo=[
        dict(stars=1, prompt="How many minutes in 1 hour?", svg=None, work=MIN, a="60"),
        dict(stars=1, prompt="How many minutes in half an hour?", svg=None, work=MIN, a="30"),
        dict(stars=1, prompt="Circle the time for a quarter of an hour.", svg=None, work=mc(["4 minutes", "15 minutes", "25 minutes"]),
             a="b) 15 minutes"),
        dict(stars=2, prompt="1 hour and 10 minutes. How many minutes?", svg=min_bar([(60, "60"), (10, "10")]), work=MIN, a="70"),
        dict(stars=2, prompt="85 minutes is 1 hour and how many minutes?", svg=min_bar([(60, "60"), (25, "?")], whole="85"), work=MIN,
             a="25"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", svg=None, work=big("1 hour {B} 50 minutes"), a=">"),
        dict(stars=3, wide=True, prompt="Amir reads for 1 hour and 5 minutes. Amal reads for 70 minutes. Who reads for longer?",
             svg=None, work=fr("Amir: {B} minutes") + choices(["Amir", "Amal"]), a="65; Amal", multistep=True),
        dict(stars=3, wide=True, prompt="Explain why half an hour is 30 minutes.", svg=clock(12, 30, r=100, fives=True),
             work=frs("1 hour is {B} minutes.", "Half of 60 is {B}."), a="60; 30"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", svg=None, work=frs("1 hour: {B} minutes", "A quarter of an hour: {B} minutes"), a="60; 15"),
        dict(wide=True, prompt="1 hour and 15 minutes. How many minutes?", svg=min_bar([(60, "60"), (15, "15")]), work=MIN, a="75"),
    ],
)
L["student_intro"] = "In this lesson we will learn that 1 hour is 60 minutes. We find minutes in half and a quarter of an hour."
finish_warm(L, WARM4, "Give cubes for box 1, a clock for box 2, a number line for box 3 and ten rods for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 2 · Step 6 · Minutes in an hour"
L["guide_url"] = "https://drive.google.com/file/d/1ssJtG-lntVij4QfbLOR3XWZMDaSElvt4/view"
L["guide"] = guide(
    one="The minute hand goes around once in an hour, 5 minutes for each of the 12 numbers, so there are 60 minutes in an hour: “There are ___ minutes in an hour / half an hour / a quarter of an hour.”",
    dnm="change both times to minutes before you compare: 1 hour and 5 minutes is 65 minutes, so 70 minutes is longer.",
    model="A clock with the minutes in 5s around the outside (5 to 60), then a bar model: 60 minutes and the extra minutes.",
    avoid="Durations over 100 minutes; reading times to the minute (later).",
    strands=["doubles (fluency)", "time (last week)", "counting in 5s (last month)", "subtract tens (last term)"],
    checks=["Read half past.", "Count in 5s.", "1 hour is longer than 1 minute."],
    gate="if counting in 5s to 60 is not secure, label the 12 numbers of a clock in 5s together first.",
    vocab=[("minute", "a short unit of time"), ("hour", "60 minutes"), ("minute hand", "the long hand on a clock")],
    words=["“How many minutes does each number stand for?”", "“How far round does the minute hand go in half an hour?”",
           "“Change both to minutes. Which is longer?”"],
    routine="Count in 5s around the clock. Say the minutes. For more than 1 hour: 60 and the extra.",
    route=["Count in 5s around the clock: 60.", "60 minutes in 1 hour.", "Half an hour: count to the 6, 30.",
           "A quarter of an hour: count to the 3, 15. Three quarters: to the 9, 45.", "1 hour and more: 60 + 20 = 80 on a bar model.",
           "Back again: 85 = 60 + 25, so 1 hour and 25 minutes."],
    ido_watch=["<b>Says 12 minutes in an hour:</b> “Each number is 5 minutes. Count in 5s.”",
               "<b>Says half an hour is 50 minutes:</b> “Half of 60 is 30. Count to the 6.”"],
    talk="Partner A points to a number on the clock. Partner B counts in 5s to it and says the minutes. Swap.",
    wedo_watch=["<b>Says three quarters is 34:</b> “Count in 5s to the 9.”", "<b>Agrees with Talal:</b> “Count around the clock. Where do we stop?”"],
    stuck="Count around a real clock with a finger, 5 at each number. Write the 5s around the outside first.",
    indep="Check every student's first ★ problem within 2 minutes. Clocks and number lines at a station. Read each question aloud.",
    skip="Protect: 60, 30, 15. Leave the missing part and the Amir and Amal problem until the bar model is secure.",
    exits=["60 and 15: knows the facts.", "75: adds 60 and the extra minutes."],
    show="Show the bar model 60 and 15. “How many minutes in all? How do you know?”",
    stems="“There are 60 minutes in an hour.” “Half an hour is 30 minutes.” “1 hour and ___ minutes is ___ minutes.”",
    support="A teaching clock, clocks with 5s written round, cubes in 5s, number lines to 100.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: minute, hour, minute hand.",
                      point="The minute hand goes all the way around in 1 hour; each of the 12 numbers is 5 minutes, so 12 fives make 60.",
                      ell="Move the minute hand around a real clock as the class counts in 5s. Point: “minute hand”. Students echo.",
                      student="“There are 60 minutes in an hour.” Rehearse: choral, partner, on your own.",
                      tier2="Students put 12 sticks of 5 cubes round a paper clock and count them in 5s.",
                      watch="Students who count the numbers 1 to 12 as minutes. Response: “Each number is 5 minutes.”")

attach(L, {
    "prereq": [
        N("In this problem we read half past.", "The minute hand on 6 means half past; the hour hand is past 6.", ["Minute hand on 6: half past.", "Hour hand past 6.", "Write 6."],
          "Frame: “It is half past 6.”", "Use a teaching clock.", "Writing 7. Response: “Which number did the hour hand pass?”", tools=[CL("6:30")]),
        N("In this problem we count in 5s.", "5s are the minutes around the clock.", ["Say 5, 10, 15.", "Write 20."], "Choral count with claps.",
          "Use a number line in 5s.", "Writing 16. Response: “Jump 5.”", tools=[NL(0, 30)]),
        N("In this problem we compare times.", "An hour is much longer than a minute.", ["Think: a minute is short.", "Circle 1 hour."],
          "Frame: “1 hour is longer.”", "Use a sand timer for 1 minute.", "Circling 1 minute. Response: “Which takes longer?”"),
    ],
    "ido": [
        N("In this problem we count around the clock.", "Each number is 5 minutes, so 12 numbers make 60.", ["Start at 1: 5.", "Count in 5s to 12.", "Write 60."],
          "Choral count with the clock.", "Point to each number as you count.", "Writing 12. Response: “Each number is 5 minutes.”",
          say="“How many minutes does each number stand for?”", tools=[CL("12:00")]),
        N("In this problem we find half an hour.", "Half way around is to the 6: 30 minutes. Half of 60 is 30.", ["Move the minute hand to 6.", "Count 5s to 30.", "Write 30."],
          "Frame: “Half an hour is 30 minutes.”", "Fold a paper clock in half.", "Writing 50. Response: “Count in 5s to the 6.”", tools=[CL("12:30")]),
        N("In this problem we add 1 hour and 20 minutes.", "1 hour is 60 minutes. 60 + 20 = 80.", ["1 hour = 60.", "Add 20.", "Write 80."],
          "Frame: “1 hour and 20 minutes is 80 minutes.”", "Use ten rods: 6 and 2.", "Writing 120 (1 and 20). Response: “1 hour is 60, not 100.”",
          say="“How many minutes is 1 hour?”", tools=[{"k": "bar", "parts": [60, 20]}]),
    ],
    "wedo": [
        N("In this problem we find a quarter of an hour.", "A quarter of the way around is to the 3: 15 minutes.", ["Move to 3.", "Count 5, 10, 15.", "Write 15."],
          "Frame: “A quarter of an hour is 15 minutes.”", "Fold a paper clock in 4.", "Writing 4. Response: “Count in 5s to the 3.”", tools=[CL("12:15")]),
        N("In this problem we find three quarters.", "Three quarters of the way around is to the 9: 45 minutes.", ["Move to 9.", "Count in 5s.", "Write 45."],
          "Frame: “Three quarters of an hour is 45 minutes.”", "Count on the clock.", "Writing 34. Response: “Count in 5s to the 9.”", tools=[CL("12:45")]),
        N("In this problem we add 1 hour and 30 minutes.", "60 + 30 = 90.", ["1 hour = 60.", "Add 30.", "Write 90."], "Frame: “60 and 30 is 90.”",
          "Use ten rods.", "Writing 130. Response: “1 hour is 60.”", tools=[{"k": "bar", "parts": [60, 30]}]),
        N("In this problem we check Talal.", "Count around in 5s: 60, not 100.", ["Count in 5s around the clock.", "Circle False.", "Write 60."],
          "Frame: “False. There are 60 minutes.”", "Count on a real clock.", "Agreeing with Talal. Response: “Count around the clock.”", tools=[CL("12:00")]),
    ],
    "youdo": [
        N("In this problem we write the fact.", "1 hour = 60 minutes.", ["Write 60."], "Frame: “1 hour is 60 minutes.”", "Count around a clock.",
          "Writing 12. Response: “Each number is 5.”", tell="“Count in 5s if you forget.”", tools=[CL("12:00")]),
        N("In this problem we write half an hour.", "Half of 60 is 30.", ["Write 30."], "Frame: “Half an hour is 30 minutes.”",
          "Fold a paper clock.", "Writing 50. Response: “Count to the 6.”", tell="“Half way around is the 6.”", tools=[CL("12:30")]),
        N("In this problem we choose a quarter of an hour.", "A quarter of the way around is to the 3: 15 minutes.", ["Count to the 3.", "Circle b."],
          "Frame: “A quarter of an hour is 15 minutes.”", "Use a clock.", "Circling 4 minutes. Response: “Count in 5s.”", tell="“Count in 5s to the 3.”", tools=[CL("12:15")]),
        N("In this problem we add 1 hour and 10.", "60 + 10 = 70.", ["1 hour = 60.", "Add 10.", "Write 70."], "Frame: “60 and 10 is 70.”",
          "Use ten rods.", "Writing 110. Response: “1 hour is 60.”", tell="“1 hour is 60 minutes.”", tools=[{"k": "bar", "parts": [60, 10]}]),
        N("In this problem we find the missing part.", "85 = 60 + 25, so 1 hour and 25 minutes.", ["Take away the hour: 85 − 60.", "Write 25."],
          "Frame: “85 is 60 and 25.”", "Use a number line from 60 to 85.", "Writing 85. Response: “What is left after 60?”",
          tell="“Find the part after 60.”", tools=[NL(60, 90)]),
        N("In this problem we compare.", "1 hour is 60 minutes; 60 > 50.", ["Change 1 hour to 60.", "Compare 60 and 50.", "Write >."],
          "Frame: “1 hour is more than 50 minutes.”", "Use a number line.", "Writing < (1 < 50). Response: “Change the hour to minutes first.”",
          tell="“Change hours to minutes first.”", tools=[{"k": "compare", "a": 60, "b": 50}]),
        N("In this problem we compare 2 times.", "Amir: 60 + 5 = 65 minutes. Amal: 70. 70 > 65, so Amal reads for longer.", ["Change Amir's time to minutes.", "Compare 65 and 70.", "Circle Amal."],
          "Frame: “Amal reads for longer.”", "Draw a bar model for Amir.", "Circling Amir (sees “1 hour”). Response: “Change both to minutes.”",
          tell="“Change both times to minutes.”", reveals="Converts, then compares. Skip if overloaded.", tools=[{"k": "bar", "parts": [60, 5]}]),
        N("In this problem we explain why.", "1 hour is 60 minutes, and half of 60 is 30.", ["Write 60.", "Write 30."],
          "Frame: “Half of 60 is 30.”", "Fold a paper clock.", "Writing 50. Response: “What is half of 60?”",
          tell="“Use the clock to help.”", reveals="Explains half an hour. Skip if overloaded.", tools=[CL("12:30")]),
    ],
    "exit": [
        N("In this problem we write 2 facts.", "60 and 15.", ["Write 60.", "Write 15."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 100 or 25. Note it.", reveals="Knows 60 and 15."),
        N("In this problem we add 60 and 15.", "60 + 15 = 75.", ["1 hour = 60.", "Add 15.", "Write 75."], "Read the question aloud.",
          "Read aloud.", "Writing 115. Note it.", reveals="Adds 1 hour and minutes."),
    ],
})


# ---- 27 Nov (content gaps): Visual / concrete support and tools on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, BUN, HUND, CLOCK, BARPW, CMP, COL  # noqa: E402
_CK = lambda t: CLOCK(t, digital=False, hands=True)
_N5 = lambda a, b, *j: NL(a, b, *j, step=5, labels="all")
_TIMER = {"k": "timer", "label": "Timer: 1 minute"}


def _hm(extra, say=None):
    t = 60 + extra
    return S([f"Make a train of 6 rods: 60 minutes (1 hour).", f"Add {extra} more minutes: {extra // 10} rods" + (f" and {extra % 10} cubes." if extra % 10 else "."), f"Count in 10s: {t}."],
             [f"Draw a bar: 60 and {extra}.", f"The whole bar is 60 + {extra} = {t}."], say or f"“1 hour is 60 minutes. 60 + {extra} = {t}.”",
             [BARPW("?", [60, extra], "minutes"), NL(0, t + 10, [0, 60, "1 hour"], [60, t, f"+{extra}"], step=10, labels="all")])


def _part(t, name, say=None):
    return S([f"Set a toy clock to 12 o’clock.", f"Move the minute hand {name}.", f"Count in 5s as it moves: {t} minutes."],
             [f"Draw a clock. Shade {name}.", f"Count the 5s in the shaded part: {t}."], say or f"“{name.capitalize()} is {t} minutes.”",
             [_CK(f"12:{t:02d}"), _N5(0, 60, [0, t, f"{t} minutes"])])


add_support(L, {
    "prereq": [
        S(["Set a toy clock to half past 6.", "Point to the hour hand: past 6."], ["Draw the clock face.", "Draw the hour hand just past 6, the minute hand on 6."],
          "“The hour hand is just past 6.”", [_CK("6:30")]),
        S(["Hold up hands one at a time.", "Count 5 fingers each: 5, 10, 15, 20."], ["Draw a number line in 5s.", "Jump 5 each time."], "“5 more each time.”",
          [_N5(0, 30, [0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"])]),
        S(["Use a timer: wait 1 minute.", "1 hour is like a whole lesson: much longer."], ["Draw a short bar for 1 minute.", "Draw a long bar for 1 hour."],
          "“1 hour is 60 minutes. It is longer.”", [_TIMER, CMP(1, 60)]),
    ],
    "ido": [
        S(["Move the minute hand around a toy clock.", "Count in 5s at each number: 5, 10 ... 60."], ["Draw a clock. Write 5, 10, 15 ... round the edge.", "All the way around: 60."],
          "“All the way around is 60 minutes.”", [_CK("12:00"), _N5(0, 60, [0, 15, "15"], [15, 30, "15"], [30, 45, "15"], [45, 60, "15"])]),
        _part(30, "half way around", "“Half of 60 is 30. Half an hour is 30 minutes.”"),
        _hm(20),
    ],
    "wedo": [
        _part(15, "a quarter of the way around", "“A quarter of an hour is 15 minutes.”"),
        _part(45, "three quarters of the way around", "“3 quarters: 15 + 15 + 15 = 45 minutes.”"),
        _hm(30),
        S(["Move the minute hand around a toy clock.", "Count in 5s: it stops at 60, not 100."], ["Draw a clock with 5, 10 ... 60.", "There is no 100."],
          "“1 hour is 60 minutes, not 100.”", [_CK("12:00"), CMP(60, 100)]),
    ],
    "youdo": [
        S(["Move the minute hand all the way around.", "Count in 5s: 60."], ["Draw a clock with 5, 10 ... 60."], "“1 hour is 60 minutes.”", [_CK("12:00"), _N5(0, 60)]),
        _part(30, "half way around"),
        _part(15, "a quarter of the way around", "“A quarter of an hour: 15 minutes.”"),
        _hm(10),
        S(["Make 85 with rods and cubes: 8 rods and 5 cubes.", "Take 6 rods for 1 hour.", "What is left: 2 rods and 5 cubes, 25."], ["Draw a bar of 85.", "Mark 60. The rest is 25."],
          "“Take 60 for 1 hour. 25 minutes are left.”", [BARPW(85, [60, "?"], "minutes"), NL(60, 90, [60, 85, "+25"], step=5, labels="all")]),
        S(["Make 6 rods (1 hour) and 5 rods (50 minutes).", "Line them up: 6 rods is longer."], ["Draw 2 bars: 60 and 50."], "“1 hour is 60 minutes. 60 > 50.”",
          [CMP(60, 50), {"k": "barmodel", "mode": "compare", "bars": [{"label": "1 hour", "value": 60}, {"label": "50 minutes", "value": 50}], "diff": "?"}]),
        S(["Amir: 6 rods and 5 cubes: 65.", "Amal: 7 rods: 70.", "Line them up: Amal's is longer."], ["Draw 2 bars: 65 and 70.", "The longer bar is Amal."],
          "“Change 1 hour 5 minutes to 65 minutes. Then compare.”", [BARPW("?", [60, 5], "minutes"), CMP(65, 70)]),
        S(["Move the minute hand half way around.", "Count in 5s: 30."], ["Draw a clock. Shade half.", "Half of 60 is 30."], "“1 hour is 60. Half of 60 is 30.”", [_CK("12:30"), _N5(0, 60, [0, 30, "half"])]),
    ],
    "exit": [
        S(["Move the minute hand all the way around: 60.", "Move it a quarter of the way: 15."], ["Draw a clock. Shade a quarter.", "Count the 5s: 15."],
          "“1 hour is 60 minutes. A quarter is 15.”", [_CK("12:15"), _N5(0, 60, [0, 15, "15"])]),
        _hm(15),
    ],
})

warm_guides(L, [
    W("In this box we double 9.", ["9 + 9.", "Fill a ten frame: 9 + 1 = 10.", "10 and 8 is 18."], "Double 9 is 18.",
      "Frame: “9 + 9 = ___.”", "Use two ten frames.", "Writing 17 or 99. Response: “Show 9 and 9 more. Count them.”", [TF(9, 9)],
      S(["Put 9 counters on each ten frame.", "Move 1 to fill the first frame: 10 and 8."], ["Draw 2 ten frames with 9 dots.", "Count: 18."], "“9 and 9 is 18.”", [TF(9, 9)])),
    W("In this box we tell the time.", ["The minute hand points to 12.", "The hour hand points to 3.", "It is 3 o’clock."], "Minute hand on 12 means o’clock.",
      "Frame: “It is ___ o’clock.”", "Use a toy clock.", "Writing 12 o’clock. Response: “Read the short hand, the hour hand.”", [_CK("3:00")],
      S(["Set a toy clock to 3 o’clock.", "Point to the short hand: 3. The long hand: 12."], ["Draw the clock. Hour hand to 3, minute hand to 12."], "“The hour hand points to 3.”", [_CK("3:00")])),
    W("In this box we count in 5s.", ["Say 20, 25, 30.", "Add 5 each time.", "Next is 35."], "Counting in 5s: 5 more each time.",
      "Frame: “After 30 comes ___.”", "Count fingers in 5s.", "Writing 31. Response: “We count in 5s.”", [_N5(15, 40, [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"]), HUND([20, 25, 30, 35])],
      S(["Hold up hands: count in 5s from 20.", "25, 30, 35."], ["Draw jumps of 5 on a number line."], "“5 more each time.”", [_N5(15, 40, [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"])])),
    W("In this box we take 2 tens from 60.", ["60 is 6 tens.", "Take away 2 tens: 4 tens.", "Write 40."], "6 tens take away 2 tens is 4 tens.",
      "Frame: “60 − 20 = ___.”", "Build 60 with rods. Take 2.", "Writing 58 (took 2 ones). Response: “20 is 2 tens.”", [BUN(60), NL(0, 60, [60, 40, "−20"], step=10, labels="all")],
      S(["Put out 6 rods.", "Take 2 away. Count in 10s: 40."], ["Draw 6 sticks. Cross out 2."], "“6 tens take 2 tens is 4 tens.”", [BUN(60), NL(0, 60, [60, 40, "−20"], step=10, labels="all")])),
])


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 9, "frames": 2, "count2": 9}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[9, 10, "+1"], [10, 18, "+8"]]}, {"k": "partwhole", "whole": "?", "parts": [9, 9], "answer": 18}],
        [{"k": "clock", "time": "3:00", "digital": False, "hands": True}, {"k": "clock", "time": "3:00", "digital": True}],
        [{"k": "numberline", "from": 15, "to": 40, "step": 5, "labels": "all", "jumps": [[20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"]]}, {"k": "hundred", "shade": [20, 25, 30, 35]}, {"k": "base10", "a": 20, "op": "show", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 6, "ones": 0}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all", "jumps": [[60, 40, "−20"]]}, {"k": "base10", "a": 60, "b": 20, "op": "-", "cols": ["T", "O"], "answer": 40}],
    ],
    "prereq": [
        [{"k": "clock", "time": "6:30", "digital": False, "hands": True}, {"k": "fractioncircles", "den": 2, "shaded": 1}],
        [{"k": "numberline", "from": 0, "to": 30}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}],
        [{"k": "clock", "time": "12:00"}, {"k": "numberline", "from": 0, "to": 70, "marks": [1, 60]}, {"k": "timer", "label": "Timer: 1 minute"}],
    ],
    "ido": [
        [{"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "jumps": [[0, 15, "15"], [15, 30, "15"], [30, 45, "15"], [45, 60, "15"]]}],
        [{"k": "clock", "time": "12:30", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "jumps": [[0, 30, "30 minutes"]]}, {"k": "fractioncircles", "den": 2, "shaded": 1}],
        [{"k": "numberline", "from": 0, "to": 90, "step": 10, "labels": "all", "jumps": [[0, 60, "1 hour"], [60, 80, "+20"]]}, {"k": "timeline", "start": "12:00", "end": "1:20", "ticks": 5}, {"k": "bar", "parts": [60, 20]}],
    ],
    "wedo": [
        [{"k": "clock", "time": "12:15", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "jumps": [[0, 15, "15 minutes"]]}, {"k": "tenframe", "count": 0, "count2": 15, "frames": 2}],
        [{"k": "clock", "time": "12:45", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "jumps": [[0, 45, "45 minutes"]]}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[0, 60, "1 hour"], [60, 90, "+30"]]}, {"k": "timeline", "start": "12:00", "end": "1:30", "ticks": 5}, {"k": "bar", "parts": [60, 30]}],
        [{"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "numberline", "from": 60, "to": 110, "marks": [60, 100]}, {"k": "compare", "a": 60, "b": 100}],
    ],
    "youdo": [
        [{"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all"}],
        [{"k": "clock", "time": "12:30", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "jumps": [[0, 30, "30 minutes"]]}, {"k": "fractioncircles", "den": 2, "shaded": 1}],
        [{"k": "clock", "time": "12:15", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "jumps": [[0, 15, "15 minutes"]]}, {"k": "tenframe", "count": 0, "count2": 15, "frames": 2}],
        [{"k": "numberline", "from": 0, "to": 80, "step": 10, "labels": "all", "jumps": [[0, 60, "1 hour"], [60, 70, "+10"]]}, {"k": "timeline", "start": "12:00", "end": "1:10", "ticks": 5}, {"k": "bar", "parts": [60, 10]}],
        [{"k": "numberline", "from": 60, "to": 90}, {"k": "barmodel", "mode": "partwhole", "whole": 85, "parts": [60, "?"], "unit": "minutes"}, {"k": "base10", "a": 60, "b": 25, "op": "+", "cols": ["T", "O"]}],
        [{"k": "numberline", "from": 50, "to": 70, "marks": [60, 50]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "1 hour", "value": 60}, {"label": "50 minutes", "value": 50}], "diff": "?"}, {"k": "compare", "a": 60, "b": 50}],
        [{"k": "numberline", "from": 60, "to": 80, "marks": [65, 70]}, {"k": "timeline", "start": "12:00", "end": "1:05", "ticks": 5}, {"k": "bar", "parts": [60, 5]}],
        [{"k": "clock", "time": "12:30", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "jumps": [[0, 30, "half"]]}, {"k": "fractioncircles", "den": 2, "shaded": 1}],
    ],
    "exit": [
        [{"k": "clock", "time": "12:15", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "jumps": [[0, 15, "15"]]}, {"k": "tenframe", "count": 0, "count2": 15, "frames": 2}],
        [{"k": "numberline", "from": 0, "to": 85, "step": 10, "labels": "all", "jumps": [[0, 60, "1 hour"], [60, 75, "+15"]]}, {"k": "timeline", "start": "12:00", "end": "1:15", "ticks": 5}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [60, 15], "unit": "minutes"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 9, "frames": 2, "count2": 9}, {"k": "tenframe", "count": 9, "count2": 9, "frames": 2}),
        ({"k": "clock", "time": "3:00", "digital": False, "hands": True}, {"k": "clock", "time": "3:00", "digital": True}),
        ({"k": "numberline", "from": 15, "to": 40, "step": 5, "labels": "all", "jumps": [[20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"]]}, {"k": "hundred", "shade": [20, 25, 30, 35]}),
        ({"k": "bundles", "tens": 6, "ones": 0}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all", "jumps": [[60, 40, "−20"]]}),
    ],
    "prereq": [
        ({"k": "clock", "time": "6:30", "digital": False, "hands": True}, {"k": "clock", "time": "6:30", "digital": True}),
        ({"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}, {"k": "numberline", "from": 0, "to": 30}),
        ({"k": "timer", "label": "Timer: 1 minute"}, {"k": "compare", "a": 1, "b": 60}),
    ],
    "ido": [
        ({"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "clock", "time": "12:00", "digital": True}),
        ({"k": "clock", "time": "12:30", "digital": False, "hands": True}, {"k": "clock", "time": "12:30", "digital": True}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [60, 20], "unit": "minutes"}, {"k": "bar", "parts": [60, 20]}),
    ],
    "wedo": [
        ({"k": "clock", "time": "12:15", "digital": False, "hands": True}, {"k": "clock", "time": "12:15", "digital": True}),
        ({"k": "clock", "time": "12:45", "digital": False, "hands": True}, {"k": "clock", "time": "12:45", "digital": True}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [60, 30], "unit": "minutes"}, {"k": "bar", "parts": [60, 30]}),
        ({"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "clock", "time": "12:00", "digital": True}),
    ],
    "youdo": [
        ({"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "clock", "time": "12:00", "digital": True}),
        ({"k": "clock", "time": "12:30", "digital": False, "hands": True}, {"k": "clock", "time": "12:30", "digital": True}),
        ({"k": "clock", "time": "12:15", "digital": False, "hands": True}, {"k": "clock", "time": "12:15", "digital": True}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [60, 10], "unit": "minutes"}, {"k": "bar", "parts": [60, 10]}),
        ({"k": "base10", "a": 60, "b": 25, "op": "+", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": 85, "parts": [60, "?"], "unit": "minutes"}),
        ({"k": "compare", "a": 60, "b": 50}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "1 hour", "value": 60}, {"label": "50 minutes", "value": 50}], "diff": "?"}),
        ({"k": "base10", "a": 65, "b": 70, "op": "show", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [60, 5], "unit": "minutes"}),
        ({"k": "clock", "time": "12:30", "digital": False, "hands": True}, {"k": "clock", "time": "12:30", "digital": True}),
    ],
    "exit": [
        ({"k": "clock", "time": "12:15", "digital": False, "hands": True}, {"k": "clock", "time": "12:15", "digital": True}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [60, 15], "unit": "minutes"}, {"k": "numberline", "from": 0, "to": 85, "step": 10, "labels": "all", "jumps": [[0, 60, "1 hour"], [60, 75, "+15"]]}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 + 9 with your number cards.', choices=[17, 18, 19], answer=18, correct_when='Shows 18 (the number cards): 18', tool={'k': 'tenframe', 'count': 9, 'frames': 2, 'count2': 9}),
        dict(mode='tap', card='word', prompt='Point to the right time.', choices=["2 o'clock", "3 o'clock", "4 o'clock"], answer="3 o'clock", correct_when="Points to or taps 3 o'clock: 3 o'clock", tool={'k': 'clock', 'time': '3:00', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[30, 35, 40], answer=35, correct_when='Shows 35 (the number cards): 35', tool={'k': 'numberline', 'from': 15, 'to': 40, 'step': 5, 'labels': 'all', 'jumps': [[20, 25, '+5'], [25, 30, '+5'], [30, 35, '+5']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 60 − 20 with your number cards.', choices=[39, 40, 41], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'bundles', 'tens': 6, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'clock', 'time': '6:30', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[15, 20, 25], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'numberline', 'from': 0, 'to': 30}),
        dict(mode='tap', card='word', prompt='Point to the longer time.', choices=['1 minute', '1 hour'], answer='1 hour', correct_when='Points to or taps 1 hour: 1 hour', tool={'k': 'clock', 'time': '12:00'}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___ minutes', correct_when='Says 15, 30, 45, 60 and 60 (or holds up the cards): 15, 30, 45, 60; 60 minutes', tool={'k': 'clock', 'time': '12:00', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show how many minutes in half an hour with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'clock', 'time': '12:30', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show how many minutes with your number cards.', choices=[79, 80, 81], answer=80, correct_when='Shows 80 (the number cards): 80', tool={'k': 'numberline', 'from': 0, 'to': 90, 'step': 10, 'labels': 'all', 'jumps': [[0, 60, '1 hour'], [60, 80, '+20']]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'clock', 'time': '12:15', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[44, 45, 46], answer=45, correct_when='Shows 45 (the number cards): 45', tool={'k': 'clock', 'time': '12:45', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show how many minutes with your number cards.', choices=[89, 90, 91], answer=90, correct_when='Shows 90 (the number cards): 90', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'jumps': [[0, 60, '1 hour'], [60, 90, '+30']]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 60 minutes.', tool={'k': 'clock', 'time': '12:00', 'digital': False, 'hands': True}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[59, 60, 61], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'clock', 'time': '12:00', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show how many minutes in half an hour with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'clock', 'time': '12:30', 'digital': False, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['4 minutes', '15 minutes', '25 minutes'], answer='15 minutes', correct_when='Points to or taps 15 minutes: b) 15 minutes', tool={'k': 'clock', 'time': '12:15', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show how many minutes with your number cards.', choices=[69, 70, 71], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'numberline', 'from': 0, 'to': 80, 'step': 10, 'labels': 'all', 'jumps': [[0, 60, '1 hour'], [60, 70, '+10']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[24, 25, 26], answer=25, correct_when='Shows 25 (the number cards): 25', tool={'k': 'numberline', 'from': 60, 'to': 90}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows >: >', tool={'k': 'numberline', 'from': 50, 'to': 70, 'marks': [60, 50]}),
        dict(mode='tap', card='word', prompt='Point to the right name.', choices=['Amir', 'Amal'], answer='Amal', correct_when='Points to or taps Amal: 65; Amal', tool={'k': 'numberline', 'from': 60, 'to': 80, 'marks': [65, 70]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '1 hour is ___ minutes.', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}, {'prompt': 'Half of 60 is ___.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}], correct_when='Says 60 and 30 (or holds up the cards): 60; 30', tool={'k': 'clock', 'time': '12:30', 'digital': False, 'hands': True}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '1 hour: ___ minutes.', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}, {'prompt': 'A quarter of an hour: ___ minutes.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}], correct_when='Says 60 and 15 (or holds up the cards): 60; 15', tool={'k': 'clock', 'time': '12:15', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show how many minutes with your number cards.', choices=[74, 75, 76], answer=75, correct_when='Shows 75 (the number cards): 75', tool={'k': 'numberline', 'from': 0, 'to': 85, 'step': 10, 'labels': 'all', 'jumps': [[0, 60, '1 hour'], [60, 75, '+15']]}),
    ],
})
