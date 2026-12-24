"""Grade 1 · Tell time past the hour.
Sources: WRM Y2 Summer Block 2 (Time) Step 3 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Each number on the clock is 5 minutes apart: count in 5s around the face to 60.
The number the minute hand points to, counted in 5s, is the minutes past the hour (on 4: 20 minutes past). 15 minutes
past is quarter past and 30 minutes past is half past. The hour hand creeps on past the hour. Only "past" times (5 to 30
minutes). Test formats practiced: 3-option multiple choice, circle all that apply, true or false, "explain why".
Pictures are our own big clocks with the minutes in blue round the outside. Year build yb43 (24 Nov)."""
import svg
from defs._yb43 import (N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, nc, W, calc, mc, choices, clk, blank5, clocks, count5, pick, CLK,
                        finish36)
from defs._yb40 import turn

MP = fr("{B} minutes") + fr("past {B}")

WARM4 = [
    calc("7 + 8 =", "15", "Addition", "fluency"),
    Wm(wq("What time is it?", clk(9, 15, r=50), "quarter past {B}"), "9", "What time is it? quarter past ___", "Time", "last week"),
    Wm(wq("Circle the turn.", turn("up", 0.5, s=120)) + f'<p class="frame">{pick("quarter turn", "half turn")}</p>', "half turn",
       "Is it a quarter turn or a half turn?", "Position", "last week"),
    calc("30 + 20 =", "50", "Add tens", "last term"),
]

L = dict(
    id="G1_Tell_time_past_the_hour", warm_h=30, check_h=46,
    tools=["clock", "numberline", "timer"],
    grade="Grade 1",
    title="Tell time past the hour",
    ican="I can tell the time in minutes past the hour.",
    ccss="2.MD.C.7",
    wrm="WRM Year 2 · Summer Block 2 · Step 3",
    prereq=[
        dict(q=wq("It is quarter past what? Write the hour.", clk(6, 15, r=46), "{B}"), a="6 (quarter past 6)", slide="What time is it? quarter past ___"),
        dict(q=wq("Count in 5s.", count5([5, 10, 15, None, None], cell=54, h=52, fs=26)), a="20, 25", slide="5, 10, 15, ___, ___"),
        dict(q='The minute hand is long or short? Circle.' + f'<p class="frame">{pick("long", "short")}</p>', a="long", slide="Is the minute hand long or short?"),
    ],
    intro=dict(
        vocab=[("minutes past", "minutes after the hour"), ("minute hand", "the long hand"), ("1 hour", "60 minutes")],
        svg=clk(10, 20, r=96, five=True),
        rule="Count in 5s around the clock: 5, 10, 15, 20. The minute hand points to 4: 20 minutes past. The hour hand has just passed 10. It is 20 minutes past 10.",
        stem="When the minute hand points to ___, it is ___ minutes past ___.",
    ),
    ido=[
        dict(prompt="What time is it?", svg=clk(10, 5, five=True), work=MP, a="5 minutes past 10",
             notes="The minute hand points to 1. Count in 5s: 5. Not 1 minute: 5 minutes past 10."),
        dict(prompt="What time is it?", svg=clk(10, 20, five=True), work=MP, a="20 minutes past 10",
             notes="Count in 5s to the minute hand: 5, 10, 15, 20. The hour hand has crept a little past 10."),
    ],
    wedo=[
        dict(wide=True, prompt="Circle the clock that shows 25 minutes past 3.", svg=clocks([(3, 25), (5, 15), (3, 5)]), work=choices(["A", "B", "C"]), a="A",
             notes="25 minutes: count 5, 10, 15, 20, 25: the 5. The hour hand just past 3: A."),
        dict(prompt="What time is it?", svg=clk(7, 10, five=True), work=MP, a="10 minutes past 7", notes="Minute hand on 2: 5, 10. 10 minutes past 7."),
        dict(prompt="Draw the hands. Show 20 minutes past 6.", svg=blank5(), a="minute hand to 4; hour hand just past 6",
             notes="Count in 5s to 20: the 4. Long hand to 4. Short hand a little past 6."),
        dict(prompt="Talal says: “It is 1 minute past 2.” Circle True or False.", svg=clk(2, 5), work=TF, a="False. It is 5 minutes past 2.",
             notes="Talal read the number 1. Each number is 5 minutes: 5 minutes past 2."),
    ],
    youdo=[
        dict(stars=1, prompt="What time is it?", svg=clk(4, 10, five=True), work=MP, a="10 minutes past 4"),
        dict(stars=1, prompt="What time is it?", svg=clk(9, 25, five=True), work=MP, a="25 minutes past 9"),
        dict(stars=1, prompt="Draw the hands. Show 5 minutes past 8.", svg=blank5(), a="minute hand to 1; hour hand just past 8"),
        dict(stars=2, prompt="What time is it?", svg=clk(11, 20), work=MP, a="20 minutes past 11"),
        dict(stars=2, prompt="Circle the time.", svg=clk(6, 25), work=mc(["25 minutes past 6", "5 minutes past 6", "25 minutes past 5"]),
             a="a) 25 minutes past 6"),
        dict(stars=2, wide=True, prompt="Circle all the ways to say the time.", svg=clk(12, 15, five=True),
             work=mc(["15 minutes past 12", "quarter past 12", "3 minutes past 12"]), a="a) and b)"),
        dict(stars=3, wide=True, prompt="Khadija draws 10 minutes past 3. Khadija is wrong. Explain why.", svg=clk(3, 50, hdeg=95, five=True),
             work=fr("The minute hand must point to {B} because 5, 10 is {B} minutes."), a="2; 10"),
        dict(stars=3, wide=True, prompt="Is 30 minutes past 5 the same time as half past 5? Circle.", svg=clk(5, 30, five=True),
             work=f'<p class="frame">{pick("the same", "different")}</p>', a="the same"),
    ],
    exit=[
        dict(wide=True, prompt="What time is it?", svg=clk(2, 20), work=MP, a="20 minutes past 2"),
        dict(wide=True, prompt="Circle another way to say 15 minutes past 9.", work=mc(["quarter past 9", "quarter to 9", "half past 9"]), a="a) quarter past 9"),
    ],
)
L["student_intro"] = "In this lesson we will tell the time in minutes past the hour. We count in 5s around the clock."
finish_warm(L, WARM4, "Make 10 first with cubes; set quarter past 9 on a clock; turn your arm a half turn; count in tens with ten rods.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 2 · Step 3 · Tell time past the hour"
L["guide_url"] = "https://drive.google.com/file/d/1g042dE4IgulLXXBNLhVfARtw_kJAIC7K/view"
L["guide"] = guide(
    one="Each number on the clock is 5 minutes apart, so the minute hand shows how many minutes past the hour: “When the minute hand points to ___, it is ___ minutes past ___.”",
    dnm="say the MINUTES, not the number (on 1: 5 minutes past, not 1). The hour hand moves a little past the hour. 15 past is quarter past; 30 past is half past.",
    model="A geared clock with sticky notes 5, 10, 15 … 60 round the face.",
    avoid="Minutes to the hour (25 to, 20 to): the next step.",
    strands=["addition (fluency)", "time (last week)", "position (last week)", "add tens (last term)"],
    checks=["Quarter past 6.", "5, 10, 15, 20, 25.", "The minute hand is the long hand."],
    gate="if quarter past and half past are not secure, run the instructional assistant pre-teach first (quarter past on 3, half past on 6 with the hour hand halfway).",
    vocab=[("minutes past", "minutes after the hour"), ("minute hand", "the long hand"), ("1 hour", "60 minutes")],
    words=["“Count in 5s around the clock.”", "“Which number does the minute hand point to? Count in 5s to it.”",
           "“What do you notice about the hour hand?”", "“It is ___ minutes past ___.”"],
    routine="Point to the minute hand, count in 5s to it, read the hour hand, say the time: minutes first, then the hour.",
    route=["Recap o’clock, half past, quarter past.", "Count in 5s around the face to 60: 1 hour is 60 minutes.",
           "Label 5, 10, 15 (quarter past), 20, 25, 30 (half past).", "Move the minute hand; watch the hour hand creep.",
           "Read a time: which number, how many minutes, which hour.", "Students read, match and draw: past times only."],
    ido_watch=["<b>Says “1 past” for 5 minutes past:</b> “Count in 5s: the 1 means 5 minutes.”",
               "<b>Names the wrong hour:</b> “The short hand tells the hour. Which number has it passed?”"],
    talk="Partner A sets a minutes past time. Partner B counts in 5s and says “When the minute hand points to ___, it is ___ minutes past ___.” Swap.",
    wedo_watch=["<b>Agrees with Talal (1 minute past):</b> “Each number is 5 minutes. Count: 5.”",
                "<b>Draws the hour hand on the number:</b> “It is past 6, so the short hand moves a little past 6.”"],
    stuck="Put sticky notes 5, 10, 15 … round a clock. Touch each one as you count to the minute hand.",
    indep="Check every student's first ★ problem within 2 minutes. Student clocks on the tables. Read each question aloud.",
    skip="Protect: count in 5s to read and draw minutes past. Leave Khadija and the same-or-different problem (★★★) until reading is secure.",
    exits=["20 minutes past 2: number, then minutes, then the hour.", "Quarter past 9: knows 15 minutes past is quarter past."],
    show="Show 10 minutes past 3 drawn with the minute hand on 10 (Khadija). “What went wrong?” (10 minutes is the 2: count 5, 10.)",
    stems="“When the minute hand points to ___, it is ___ minutes past ___.” “15 minutes past is quarter past.” “30 minutes past is half past.”",
    support="A geared demo clock with 5-minute labels, student clocks, a number line in 5s to 60.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: minutes past, minute hand, 1 hour.",
                      point="The minute hand goes around once in 60 minutes. The 12 numbers split 60 into 12 equal steps of 5, so we count in 5s to the minute hand.",
                      ell="Point to each number and chant: “5, 10, 15 … 60.” Say “minutes past” with the long hand on 4: “20 minutes past.” Students echo.",
                      student="“When the minute hand points to 4, it is 20 minutes past 10.” Rehearse: choral, partner, on your own.",
                      tier2="Stick 5, 10, 15 … labels around a student clock. Touch and count in 5s to the long hand.")

NL5 = {"k": "numberline", "from": 0, "to": 60, "step": 5}
attach(L, {
    "prereq": [
        N("In this problem we read quarter past 6.", "Minute hand on 3: quarter past; hour hand just past 6.", ["Minute hand: 3.", "Hour hand: just past 6.", "Write 6."],
          "Frame: “It is quarter past 6.”", "A student clock set to the time.", "Writing 3. Response: “The short hand tells the hour.”", tools=[CLK(6, 15)],
          stuck="Gate: if quarter past is not secure, run the instructional assistant pre-teach first."),
        N("In this problem we count in 5s.", "Counting in 5s goes 5, 10, 15, 20, 25.", ["Say 5, 10, 15.", "Go on: 20, 25.", "Write 20 and 25."],
          "Choral count in 5s with a clap.", "Use a number line in 5s.", "Writing 16, 17. Response: “Add 5 each time.”", tools=[NL5]),
        N("In this problem we name the minute hand.", "The minute hand is the long hand.", ["Think: minute hand.", "Circle long."],
          "Frame: “The minute hand is long.”", "Lay a long and a short pencil on a clock.", "Circling short. Response: “Short is the hour hand.”"),
    ],
    "ido": [
        N("In this problem we read 5 minutes past 10.", "The numbers are 5 minutes apart, so the minute hand on 1 means 5 minutes, not 1.",
          ["Minute hand: on 1.", "Count in 5s: 5.", "Hour hand: just past 10.", "Write 5 and 10."],
          "Point to the blue 5 by the 1. Frame: “When the minute hand points to 1, it is 5 minutes past 10.”", "Stick 5-minute labels on a student clock.",
          "Saying 1 minute past. Response: “Each number is 5 minutes.”", say="“Which number does the minute hand point to? Count in 5s to it.”",
          student="“When the minute hand points to 1, it is 5 minutes past 10.”", tools=[CLK(10, 5)]),
        N("In this problem we read 20 minutes past 10.", "Count in 5s to the minute hand: 5, 10, 15, 20. The hour hand has crept a little past 10 because time has passed.",
          ["Minute hand: on 4.", "Count: 5, 10, 15, 20.", "Hour hand: just past 10.", "Write 20 and 10."], "Frame: “It is 20 minutes past 10.”",
          "Turn a geared clock from 10 o’clock to 20 minutes past.", "Saying 4 minutes past. Response: “Count in 5s.”", tools=[CLK(10, 20)]),
    ],
    "wedo": [
        N("In this problem we find 25 minutes past 3.", "25 minutes is the 5 (5, 10, 15, 20, 25); the hour hand just past 3: A.",
          ["Count to 25: the 5.", "Minute hand on 5: A.", "Hour hand just past 3: A.", "Circle A."], "Partner talk: “It is ___ minutes past ___.”",
          "Set 25 minutes past 3 on a student clock.", "Circling C. Response: “Count in 5s to 25.”", tools=[CLK(3, 25)]),
        N("In this problem we read 10 minutes past 7.", "Minute hand on 2: 5, 10. Hour hand just past 7.", ["Minute hand: 2.", "Count: 5, 10.", "Write 10 and 7."],
          "Frame: “It is 10 minutes past 7.”", "Count on the 5-minute labels.", "Writing 2. Response: “Count in 5s.”", tools=[CLK(7, 10)]),
        N("In this problem we draw 20 minutes past 6.", "20 minutes is the 4; the hour hand moves a little past 6.", ["Count to 20: the 4.", "Long hand to 4.", "Short hand just past 6."],
          "Frame: “Long hand to 4. Short hand just past 6.”", "Set a student clock first.", "Long hand to 20 or 10. Response: “Find 20 in the blue numbers.”",
          tools=[CLK(6, 20)]),
        N("In this problem Talal says 1 minute past 2.", "The minute hand on 1 is 5 minutes, not 1, so Talal is wrong.", ["Minute hand: on 1.", "Count in 5s: 5.", "Circle False."],
          "Frame: “It is false. It is 5 minutes past 2.”", "Count the small marks from 12 to 1: 5.", "Circling True. Response: “How many small marks from 12 to 1?”",
          tools=[CLK(2, 5)]),
    ],
    "youdo": [
        N("In this problem we read 10 minutes past 4.", "Minute hand on 2: 5, 10.", ["Minute hand: 2.", "Count: 5, 10.", "Hour hand: just past 4.", "Write 10 and 4."],
          "Frame: “It is 10 minutes past 4.”", "Use the blue numbers.", "Writing 2. Response: “Count in 5s.”",
          tell="“Count in 5s to the long hand.”", tools=[CLK(4, 10)]),
        N("In this problem we read 25 minutes past 9.", "Minute hand on 5: 5, 10, 15, 20, 25.", ["Minute hand: 5.", "Count to 25.", "Hour hand: just past 9.", "Write 25 and 9."],
          "Frame: “It is 25 minutes past 9.”", "Use the blue numbers.", "Writing 5. Response: “The 5 means 25 minutes.”",
          tell="“Say minutes first, then the hour.”", tools=[CLK(9, 25)]),
        N("In this problem we draw 5 minutes past 8.", "5 minutes is the 1; the hour hand just past 8.", ["Long hand to 1.", "Short hand just past 8."],
          "Frame: “Long hand to 1. Short hand just past 8.”", "Set a student clock first.", "Long hand to 5. Response: “5 minutes is the 1.”",
          tell="“Find 5 in the blue numbers.”", tools=[CLK(8, 5)]),
        N("In this problem we read 20 minutes past 11 with no blue numbers.", "★★ Count in 5s to the 4 in your head: 20.", ["Minute hand: 4.", "Count: 5, 10, 15, 20.", "Hour hand: just past 11."],
          "Frame: “It is 20 minutes past 11.”", "Touch each number as you count in 5s.", "Writing 4. Response: “Count in 5s.”",
          tell="“Touch each number and count in 5s.”", tools=[CLK(11, 20)]),
        N("In this problem we choose the right time.", "★★ Minute hand on 5: 25 minutes; hour hand just past 6: a.", ["Count to the 5: 25.", "Hour hand: just past 6.", "Circle a."],
          "Read the 3 choices aloud.", "A student clock set to the time.", "Circling c. Response: “Which number has the short hand passed?”",
          tell="“Check both hands.”", tools=[CLK(6, 25)]),
        N("In this problem we find all the ways to say the time.", "★★ 15 minutes past is quarter past: a and b are both right.", ["Count to the 3: 15.", "15 minutes past is quarter past.", "Circle a and b."],
          "Read: “all” means more than one.", "Shade a quarter of a paper clock.", "Circling c (3 minutes). Response: “Count in 5s.”",
          tell="“A time can have 2 names.”", tools=[CLK(12, 15)]),
        N("In this problem Khadija puts the minute hand on 10 for 10 minutes past 3.", "★★★ 10 minutes is the 2 (5, 10), not the number 10.",
          ["Count in 5s: 5, 10.", "10 minutes is the 2.", "Write 2 and 10."], "Frame: “The minute hand must point to 2 because 5, 10 is 10 minutes.”",
          "Count on the blue numbers.", "Writing 10. Response: “Find 10 in the blue numbers.”", tell="“Use because in your answer.”",
          reveals="Explains minutes in 5s. Skip if overloaded.", tools=[CLK(3, 10)]),
        N("In this problem we compare 30 minutes past 5 and half past 5.", "★★★ 30 minutes is half of 60, so 30 minutes past is half past: the same time.",
          ["Count to the 6: 30.", "Minute hand on 6 is half past.", "Circle the same."], "Frame: “30 minutes past 5 is half past 5.”",
          "Shade half a paper clock.", "Circling different. Response: “Where is the minute hand at half past?”", tell="“Count to the 6.”",
          reveals="Links 30 minutes past to half past. Skip if overloaded.", tools=[CLK(5, 30)]),
    ],
    "exit": [
        N("In this problem we read 20 minutes past 2.", "Minute hand on 4: 20; hour hand just past 2.", ["Count in 5s to 20.", "Write 20 and 2."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 4. Note it.", reveals="Reads the number, then minutes, then the hour."),
        N("In this problem we say 15 minutes past 9 another way.", "15 minutes past is quarter past: a.", ["Think: 15 minutes past.", "Circle a."],
          "Read the choices aloud.", "Read aloud.", "Circling b. Note it.", reveals="Knows 15 past = quarter past."),
    ],
})
finish36(L)


# ---------- 26 Nov additions (qw2 part05): support cards, warm4_guides, tools pre-loaded ----------
from lessons import _gd as _gd26


def _s(c, v, say, tools, ideas=None):
    d = dict(concrete=c, visual=v, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add(sec, sups):
    assert len(sups) == len(L[sec]), (sec, len(sups), len(L[sec]))
    for p, s in zip(L[sec], sups): p["guide"] = p.get("guide", "") + _gd26(support=s)


def NLm(m):
    return {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "jumps": [[i, i + 5, ""] for i in range(0, m, 5)], "marks": [m]}


def _read(h, m, draw=False):
    n = m // 5
    c = [f"Set a geared clock to {h} o’clock.", f"Turn the long hand to {n}, counting 5, 10 … {m}.", f"See the short hand move a little past {h}.", f"Say “{m} minutes past {h}.”"]
    if draw: c[-1] = f"Copy it: long hand to {n}, short hand just past {h}."
    return _s(c, [f"Draw a number line 0 to 60 in 5s.", f"Jump in 5s {n} times: {m}.", f"{n} jumps is the number {n} on the clock."],
              f"“Each number is 5 minutes. The long hand on {n} is {m} minutes past {h}.”", [CLK(h, m), NLm(m)],
              "Stick 5, 10, 15 … labels around a paper plate clock.")


_add("prereq", [
    _s(["Set a clock to 6 o’clock.", "Turn the long hand a quarter of the way around, to 3.", "The short hand is just past 6."], ["Shade a quarter of a clock face, 12 to 3."], "“A quarter of the way around is quarter past. The short hand tells the hour: 6.”", [CLK(6, 15)]),
    _s(["Make towers of 5 cubes.", "Count the towers in 5s: 5, 10, 15, 20, 25."], ["Draw a number line 0 to 30 in 5s.", "Jump in 5s."], "“Each jump is 5 more.”", [NLm(25), {"k": "hundred", "multiples": 5, "window": [1, 30]}]),
    _s(["Hold a long pencil and a short pencil on a clock.", "The long one goes around fast: minutes."], ["Draw a clock. Color the long hand blue."], "“The long hand is the minute hand. The short hand is the hour hand.”", [CLK(3, 0)]),
])
_add("ido", [_read(10, 5), _read(10, 20)])
_add("wedo", [_read(3, 25), _read(7, 10), _read(6, 20, True),
              _s(["Set a clock to 2 o’clock.", "Move the long hand to 1 and count the small marks: 5.", "It is 5 minutes past 2, not 1."], ["Draw a number line 0 to 60 in 5s.", "One jump of 5 reaches the 1 on the clock."], "“The number 1 on the clock means 5 minutes.”", [CLK(2, 5), NLm(5)])])
_add("youdo", [_read(4, 10), _read(9, 25), _read(8, 5, True), _read(11, 20), _read(6, 25),
               _s(["Set 12 o’clock. Turn the long hand to 3.", "Count: 5, 10, 15.", "A quarter of the face is gone: quarter past."], ["Shade 12 to 3 on a clock: a quarter.", "15 minutes past = quarter past."], "“15 minutes past is a quarter of the hour. 2 names, 1 time.”", [CLK(12, 15), NLm(15)]),
               _s(["Set 3 o’clock.", "Count in 5s to 10: the long hand stops on 2.", "Compare with Khadija: on 10 is 50 minutes."], ["Draw a number line 0 to 60 in 5s.", "Mark 10 (2 jumps) and 50 (10 jumps)."], "“The clock number 10 means 50 minutes. 10 minutes is the 2.”", [CLK(3, 10), NLm(10)]),
               _s(["Set 5 o’clock.", "Turn the long hand half way around to 6: 30.", "Fold a paper clock in half: same place."], ["Shade half a clock face, 12 to 6."], "“30 minutes is half of 60, so 30 minutes past is half past.”", [CLK(5, 30), NLm(30)])])
_add("exit", [_read(2, 20),
              _s(["Set 9 o’clock.", "Turn the long hand to 3: 15 minutes.", "A quarter of the way around: quarter past 9."], ["Shade 12 to 3 on a clock face."], "“15 minutes past is quarter past.”", [CLK(9, 15), NLm(15)])])
for p, t in zip(L["exit"] + [L["prereq"][2]], [[CLK(2, 20), NLm(20)], [CLK(9, 15)], [CLK(3, 0)]]):
    p["guide"] = _gd26(tools=t) + p["guide"]

L["warm4_guides"] = [
    _gd26(intro="In this box we add 7 and 8.", steps=["8 needs 2 to make 10.", "7 is 2 and 5.", "10 + 5 = 15."], point="Make 10 first: 8 + 2 = 10, then 5 more is 15.",
          ell="Frame: “7 and 8 make ___.”", tier2="2 ten frames and counters.", watch="Writing 14. Response: “7 is 2 and 5. 10 and 5?”",
          tools=[{"k": "tenframe", "count": 10, "frames": 2, "count2": 5}],
          support=_s(["Put 8 counters on a ten frame.", "Add 7: 2 fill it, 5 go on the next frame.", "10 and 5: 15."], ["Draw a number line 6 to 16.", "Jump +2 to 10, then +5."], "“Fill the ten first. 10 and 5 make 15.”",
                     [{"k": "tenframe", "count": 8}, {"k": "numberline", "from": 6, "to": 16, "jumps": [[8, 10, "+2"], [10, 15, "+5"]]}])),
    _gd26(intro="In this box we read quarter past.", steps=["Long hand on 3: quarter past.", "Short hand just past 9.", "Write 9."], point="A quarter of the way around from 12 is quarter past; the short hand tells the hour.",
          ell="Frame: “It is quarter past ___.”", tier2="A student clock set to the time.", watch="Writing 3. Response: “The short hand tells the hour.”",
          tools=[CLK(9, 15)], support=_s(["Set a clock to 9 o’clock.", "Turn the long hand to 3.", "The short hand moves just past 9."], ["Shade 12 to 3: a quarter."], "“The long hand went a quarter of the way around. The short hand is just past 9.”", [CLK(9, 15)])),
    _gd26(intro="In this box we name a turn.", steps=["Find where the arrow starts.", "Follow it round to where it ends.", "It points the other way: half turn."], point="A half turn faces the opposite way: 2 quarter turns.",
          ell="Frame: “It is a ___ turn.”", tier2="Stand up and turn with the class.", watch="Choosing quarter turn. Response: “Does it face the other way?”",
          tools=[{"k": "turns", "start": "up", "turn": "half", "end": True, "hide": True}],
          support=_s(["Stand facing the board.", "Turn until you face the back wall.", "That is a half turn: 2 quarter turns."], ["Draw the arrow up, then down.", "Mark 2 quarter steps on the arc."], "“A half turn faces the other way.”", [{"k": "turns", "start": "up", "turn": "half", "end": True}])),
    _gd26(intro="In this box we add 2 tens numbers.", steps=["30 is 3 tens. 20 is 2 tens.", "3 tens + 2 tens = 5 tens.", "Write 50."], point="We add tens like ones: 3 tens and 2 tens make 5 tens, 50.",
          ell="Frame: “3 tens + 2 tens = ___ tens.”", tier2="Ten rods to join.", watch="Writing 5. Response: “5 tens. What is that worth?”",
          tools=[{"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "jumps": [[30, 40, "+10"], [40, 50, "+10"]]}],
          support=_s(["Put out 3 ten rods and 2 ten rods.", "Push them together.", "Count in tens: 10, 20, 30, 40, 50."], ["Draw a number line in tens.", "Start at 30, jump +10 two times."], "“3 tens and 2 tens make 5 tens: 50.”",
                     [{"k": "bundles", "tens": 5, "ones": 0}, {"k": "hundred", "shade": [30, 40, 50]}])),
]

for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Time to 5 minutes past the hour is Grade 2 (2.MD.C.7)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 + 8 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'clock', 'time': '9:15'}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['quarter turn', 'half turn'], answer='half turn', correct_when='Shows half turn: half turn', tool={'k': 'turns', 'start': 'up', 'turn': 'half', 'end': True, 'hide': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 30 + 20 with your number cards.', choices=[49, 50, 51], answer=50, correct_when='Shows 50 (the number cards): 50', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='tap', card='word', prompt='Point to the right time.', choices=['quarter past 6', 'half past 6', 'quarter to 6'], answer='quarter past 6', correct_when='Points to or taps quarter past 6: 6 (quarter past 6)', tool={'k': 'clock', 'time': '6:15'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [24, 25, 26], 'answer': 25, 'card': 'number'}], correct_when='Says 20 and 25 (or holds up the cards): 20, 25', tool={'k': 'numberline', 'from': 0, 'to': 60, 'step': 5}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['long', 'short'], answer='long', correct_when='Shows long: long', tool={'k': 'clock', 'time': '3:00'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ minutes.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': 'past ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says 5 and 10 (or holds up the cards): 5 minutes past 10', tool={'k': 'clock', 'time': '10:05'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ minutes.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': 'past ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says 20 and 10 (or holds up the cards): 20 minutes past 10', tool={'k': 'clock', 'time': '10:20'}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the clock that shows 25 minutes past 3.', at=1, correct_when='Points to A', tool={'k': 'clock', 'time': '3:25'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ minutes.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': 'past ___.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}], correct_when='Says 10 and 7 (or holds up the cards): 10 minutes past 7', tool={'k': 'clock', 'time': '7:10'}),
        dict(mode='build', prompt='Move the clock hands to show 20 minutes past 6.', correct_when='Builds it: minute hand to 4; hour hand just past 6', tool={'k': 'clock', 'time': '6:20'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. It is 5 minutes past 2.', tool={'k': 'clock', 'time': '2:05'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ minutes.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': 'past ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says 10 and 4 (or holds up the cards): 10 minutes past 4', tool={'k': 'clock', 'time': '4:10'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ minutes.', 'choices': [24, 25, 26], 'answer': 25, 'card': 'number'}, {'prompt': 'past ___.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}], correct_when='Says 25 and 9 (or holds up the cards): 25 minutes past 9', tool={'k': 'clock', 'time': '9:25'}),
        dict(mode='build', prompt='Move the clock hands to show 5 minutes past 8.', correct_when='Builds it: minute hand to 1; hour hand just past 8', tool={'k': 'clock', 'time': '8:05'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '___ minutes.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': 'past ___.', 'choices': [10, 11, 12], 'answer': 11, 'card': 'number'}], correct_when='Says 20 and 11 (or holds up the cards): 20 minutes past 11', tool={'k': 'clock', 'time': '11:20'}),
        dict(mode='tap', card='word', prompt='Point to the right time.', choices=['25 minutes past 6', '5 minutes past 6', '25 minutes past 5'], answer='25 minutes past 6', correct_when='Points to or taps 25 minutes past 6: a) 25 minutes past 6', tool={'k': 'clock', 'time': '6:25'}),
        dict(mode='tap', card='word', prompt='Point to all the ways to say the time.', choices=['15 minutes past 12', 'quarter past 12', '3 minutes past 12'], answers=['15 minutes past 12', 'quarter past 12'], correct_when='Points to a) and b)', tool={'k': 'clock', 'time': '12:15'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'The minute hand must point to ___ because 5.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '10 is ___ minutes.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says 2 and 10 (or holds up the cards): 2; 10', tool={'k': 'clock', 'time': '3:10'}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['same', 'different'], answer='same', correct_when='Shows same: the same', tool={'k': 'clock', 'time': '5:30'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ minutes.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': 'past ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}], correct_when='Says 20 and 2 (or holds up the cards): 20 minutes past 2', tool={'k': 'clock', 'time': '2:20'}),
        dict(mode='tap', card='word', prompt='Point to the right time.', choices=['quarter past 9', 'quarter to 9', 'half past 9'], answer='quarter past 9', correct_when='Points to or taps quarter past 9: a) quarter past 9', tool={'k': 'clock', 'time': '9:15'}),
    ],
})
