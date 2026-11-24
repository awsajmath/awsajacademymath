"""Grade 1 · Tell time to the hour (support block).
Sources: WRM Y2 Summer Block 2 (Time) Step 4 "Tell the time to the hour" teaching slides, worksheet, answers and its
Guide D teaching guide (Curriculum Hub). In WRM this step is the "to" times: after half past we count the minutes
left TO the next hour (25, 20, quarter, 10, 5 to). The right side of the clock is "past", the left side is "to"; the
hour hand is just before the hour we say. 5-minute times only; no times to 1 minute. Also practiced (CCSS test format,
1.MD.B.3): read and draw o'clock and half past. Pictures are our own: clocks with the past and to halves shaded,
blank clocks to draw hands on. Test formats: multiple choice, true or false, draw the hands, "Explain why". Year build
yb46 (24 Nov)."""
from defs._yb46 import (N, attach, finish_warm, guide, gd, wq, Wm, calc, fr, frs, big, choices, TF, mc, clock, labeled,
                        dclock, svg, W)
from defs._k_w09 import trk

TO = fr("{B} minutes to {B}")
CL = lambda t: {"k": "clock", "time": t, "digital": False, "hands": True}


WARM4 = [
    calc("10 − 4 =", "6", "Subtract within 10", "fluency"),
    Wm(wq("What time is it?", clock(4, 30, r=100), "half past {B}"), "half past 4", "What time does the clock show?", "Time", "last week"),
    Wm(wq("Count back in 5s.", trk([60, 55, 50, None], cell=64, h=60, fs=30)), "45", "Count back in 5s: 60, 55, 50, ___", "Counting", "last month"),
    Wm(wq("Draw the hands. Show 4:30.", clock(None, r=100, write=True)), "minute hand on 6, hour hand between 4 and 5",
       "Draw the hands to show half past 4.", "Time", "last term"),
]

L = dict(
    id="G1_Tell_time_to_the_hour", warm_h=30, check_h=46,
    tools=["clock", "numberline", "hundred"],
    grade="Grade 1",
    title="Tell time to the hour",
    ican="I can tell the time when it is minutes to the next hour.",
    ccss="1.MD.B.3, 2.MD.C.7 (readiness)",
    wrm="WRM Year 2 · Summer Block 2 · Step 4",
    prereq=[
        dict(q=wq("What time is it?", clock(2, 20, r=100), "{B} minutes past 2"), a="20", slide="What time does the clock show?"),
        dict(q=wq("Quarter to: where is the minute hand? Circle it.", None, None) + choices(["3", "6", "9"]), a="9",
             slide="At quarter to, where is the minute hand?"),
        dict(q=wq("Count back in 5s.", trk([20, 15, 10, None], cell=64, h=60, fs=30)), a="5", slide="Count back in 5s: 20, 15, 10, ___"),
    ],
    intro=dict(
        vocab=[("minute hand", "the long hand on a clock"), ("hour hand", "the short hand on a clock"), ("quarter to", "15 minutes before the hour")],
        svg=clock(6, 40, r=120, sides=True),
        rule="After half past, count the minutes left to the next hour. Say “___ minutes to ___”.",
        stem="The minute hand is on ___. It is ___ minutes to ___.",
    ),
    ido=[
        dict(prompt="Write the time.", svg=clock(6, 40, r=110, sides=True), work=TO, a="20 minutes to 7",
             notes="The minute hand is on the left: “to”. Count back in 5s from 12 to 8: 5, 10, 15, 20. The hour hand is nearly at 7. 20 minutes to 7."),
        dict(prompt="Write the time.", svg=clock(4, 50, r=110, sides=True), work=TO, a="10 minutes to 5",
             notes="Count back from 12 to 10: 5, 10. The hour hand is just before 5. 10 minutes to 5."),
        dict(prompt="Draw the hands. Show quarter to 3.", svg=clock(None, r=120, write=True), work="",
             a="minute hand on 9; hour hand just before 3",
             notes="Quarter to: the minute hand is on 9, 15 minutes before 12. The hour hand is nearly at 3, just before it."),
    ],
    wedo=[
        dict(prompt="Write the time.", svg=clock(8, 35, r=110, sides=True), work=TO, a="25 minutes to 9"),
        dict(prompt="Write the time.", svg=clock(10, 55, r=110), work=TO, a="5 minutes to 11"),
        dict(prompt="Circle the time.", svg=clock(1, 45, r=110), work=mc(["quarter past 1", "quarter to 1", "quarter to 2"]), a="c) quarter to 2"),
        dict(prompt="Tiny says: “It is 20 minutes to 5.” Circle True or False.", svg=clock(5, 40, r=110), work=TF + TO,
             a="False. 20 minutes to 6."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the time.", svg=clock(3, 50, r=110, sides=True), work=TO, a="10 minutes to 4"),
        dict(stars=1, prompt="Write the time.", svg=clock(11, 45, r=110, sides=True), work=fr("quarter to {B}"), a="12"),
        dict(stars=1, prompt="Draw the hands. Show 7 o'clock.", svg=clock(None, r=120, write=True), work="",
             a="minute hand on 12; hour hand on 7"),
        dict(stars=2, prompt="Write the time.", svg=clock(9, 40, r=110), work=TO, a="20 minutes to 10"),
        dict(stars=2, prompt="Write the time.", svg=clock(2, 35, r=110), work=TO, a="25 minutes to 3"),
        dict(stars=2, prompt="Draw the hands. Show 10 minutes to 6.", svg=clock(None, r=120, write=True), work="",
             a="minute hand on 10; hour hand just before 6"),
        dict(stars=3, wide=True, prompt="Circle all the clocks that show a time “to” the hour.",
             svg=labeled([clock(5, 10, r=90), clock(5, 40, r=90), clock(8, 55, r=90), clock(8, 25, r=90)], gap=24),
             work=choices(["A", "B", "C", "D"]), a="B and C"),
        dict(stars=3, wide=True, prompt="Tiny says: “The minute hand is on 7, so it is 35 minutes to 4.” Explain why Tiny is wrong.",
             svg=clock(3, 35, r=100), work=frs("It is {B} minutes to 4.", "Count back from 12 to 7 in 5s."), a="25"),
    ],
    exit=[
        dict(wide=True, prompt="Write the time.", svg=clock(7, 50, r=110), work=TO, a="10 minutes to 8"),
        dict(wide=True, prompt="Draw the hands. Show quarter to 5.", svg=clock(None, r=120, write=True), work="",
             a="minute hand on 9; hour hand just before 5"),
    ],
)
L["student_intro"] = "In this lesson we will tell the time to the next hour. We count the minutes left to the hour."
finish_warm(L, WARM4, "Give cubes for box 1, a clock for box 2, a number line for box 3 and a clock to copy for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 2 · Step 4 · Tell the time to the hour"
L["guide_url"] = "https://drive.google.com/file/d/1KW5V0nXD6mc6ZAqxU8FmfhlOn1zXjEoz/view"
L["guide"] = guide(
    one="After half past we count the minutes left until the next hour and say “___ minutes to ___”; the hour hand is just before the hour we say.",
    dnm="say the NEXT hour: at 20 minutes to 7 the hour hand is between 6 and 7, nearly at 7. Never say “35 past”; never “half to”.",
    model="A whole clock face with the right half (past) and the left half (to) shaded; the hour hand nearly at the next number.",
    avoid="Times to 1 minute (later); “half to”; digital times (G2).",
    strands=["subtract within 10 (fluency)", "half past (last week)", "counting back in 5s (last month)", "drawing half past (last term)"],
    checks=["Read 20 minutes past.", "Quarter past or quarter to.", "Count back in 5s."],
    gate="if “past” times are not secure, recap minutes past the hour on the right side before any “to” times.",
    vocab=[("minute hand", "the long hand on a clock"), ("hour hand", "the short hand on a clock"), ("quarter to", "15 minutes before the hour")],
    words=["“When do we start saying “to”?”", "“How many minutes are left to the 12?”", "“Which hour is next?”"],
    routine="Which side? Left: to. Count back in 5s to 12. Name the next hour. Say: “___ minutes to ___.”",
    route=["Recap past times; count in 5s.", "Right side is past; left side is to.", "After half past, count the minutes to the next hour.",
           "The hour hand is just before the next number.", "Read: side, minutes, next hour.", "Quarter to: the minute hand on 9. Draw the hands."],
    ido_watch=["<b>Says 40 minutes past 6:</b> “It is on the left. Count back to 12: how many minutes to 7?”",
               "<b>Says 20 to 6:</b> “Which hour is the hour hand going to next?”"],
    talk="Partner A sets a “to” time on a clock. Partner B says “___ minutes to ___”. Swap.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Look at the hour hand. Which number is it nearly at?”", "<b>Says quarter to 1:</b> “Is the hour hand going to 1 or 2?”"],
    stuck="Shade the left half of a paper clock. Count back from 12 in 5s with a finger, then point to the next hour.",
    indep="Check every student's first ★ problem within 2 minutes. Teaching clocks at a station. Read each question aloud.",
    skip="Protect: 10 to, 20 to, quarter to. Leave “circle all” and Explain why until the next hour is secure.",
    exits=["10 minutes to 8: counts back and names the next hour.", "Quarter to 5: draws the hour hand just before 5."],
    show="Show 20 minutes to 6 and a clock at 5:40. “Tiny says 20 to 5. Who is right?”",
    stems="“It is ___ minutes to ___.” “The minute hand is on ___.” “The hour hand is nearly at ___.”",
    support="Teaching clocks, a paper clock with the past and to halves shaded, a number line from 0 to 60.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: minute hand, hour hand, quarter to.",
                      point="After half past, the next hour is closer, so we count the minutes left TO it; the hour hand is nearly at that number.",
                      ell="Point to each half: “past”, “to”. Students echo with a hand on each side. Hold up 15 fingers: “quarter to”.",
                      student="“It is quarter to 3.” Rehearse: choral, partner, on your own.",
                      tier2="Students move the minute hand back from 12 in 5s and say the minutes left.",
                      watch="Students who say the hour the hand has passed. Response: “Which hour is next?”")

attach(L, {
    "prereq": [
        N("In this problem we read past.", "The minute hand is on 4: 20 minutes past.", ["Count in 5s to 4.", "Write 20."], "Frame: “It is 20 minutes past 2.”",
          "Use a teaching clock.", "Writing 4. Response: “Count in 5s.”", tools=[CL("2:20")]),
        N("In this problem we find quarter to.", "Quarter to is 15 minutes before 12: the minute hand is on 9.", ["Count back 15 from 12.", "Circle 9."],
          "Frame: “At quarter to, the minute hand is on 9.”", "Use a clock.", "Circling 3. Response: “3 is quarter past.”", tools=[CL("7:45")]),
        N("In this problem we count back in 5s.", "We count back to find minutes to the hour.", ["Say 20, 15, 10.", "Write 5."], "Choral count.",
          "Use a number line.", "Writing 9. Response: “Jump back 5.”", tools=[{"k": "numberline", "from": 0, "to": 20}]),
    ],
    "ido": [
        N("In this problem we read a “to” time.", "The minute hand is on the left. 20 minutes are left to 7.", ["Left side: to.", "Count back from 12: 5, 10, 15, 20.", "Next hour: 7."],
          "Frame: “It is 20 minutes to 7.”", "Shade the left half of a paper clock.", "Saying 40 past 6. Response: “Count to the 12.”",
          say="“When do we start saying “to”?”", tools=[CL("6:40")]),
        N("In this problem we read 10 to.", "From 10 to 12 is 10 minutes. The hour hand is just before 5.", ["Count back: 5, 10.", "Next hour: 5.", "Write 10 to 5."],
          "Frame: “It is 10 minutes to 5.”", "Use a clock.", "Saying 10 to 4. Response: “Which hour is next?”", say="“Which hour is next?”", tools=[CL("4:50")]),
        N("In this problem we draw quarter to.", "Quarter to: the minute hand on 9. The hour hand is just before 3.", ["Draw the long hand to 9.", "Draw the short hand just before 3."],
          "Frame: “The minute hand is on 9.”", "Set a teaching clock first.", "Hour hand on 3. Response: “It is not 3 yet. Just before.”", tools=[CL("2:45")]),
    ],
    "wedo": [
        N("In this problem we read 25 to.", "From 7 back to 12 is 25 minutes. Next hour: 9.", ["Count back: 5, 10, 15, 20, 25.", "Next hour: 9."],
          "Partner counts back aloud.", "Shade the left half.", "Saying 35 past 8. Response: “Count to the 12.”", tools=[CL("8:35")]),
        N("In this problem we read 5 to.", "1 jump back to 12: 5 minutes to 11.", ["Count back: 5.", "Next hour: 11."], "Frame: “It is 5 minutes to 11.”",
          "Use a clock.", "Saying 5 to 10. Response: “Which hour is next?”", tools=[CL("10:55")]),
        N("In this problem we choose quarter to.", "The minute hand is on 9; the next hour is 2.", ["Minute hand on 9: quarter to.", "Next hour: 2.", "Circle c."],
          "Frame: “It is quarter to 2.”", "Use a clock.", "Circling quarter to 1. Response: “Is the hour hand going to 2?”", tools=[CL("1:45")]),
        N("In this problem we check Tiny.", "The hour hand is nearly at 6, so it is 20 minutes to 6.", ["Count back: 20.", "Next hour: 6.", "Circle False."],
          "Frame: “False. It is 20 minutes to 6.”", "Use a clock.", "Agreeing with Tiny. Response: “Look at the hour hand.”", tools=[CL("5:40")]),
    ],
    "youdo": [
        N("In this problem we read 10 to.", "10 minutes to 4.", ["Count back: 5, 10.", "Next hour: 4."], "Frame: “It is 10 minutes to 4.”",
          "Shade the left half.", "Saying 10 to 3. Response: “Which hour is next?”", tell="“Count back to 12. Then find the next hour.”", tools=[CL("3:50")]),
        N("In this problem we read quarter to.", "Minute hand on 9; next hour 12.", ["Minute hand on 9.", "Next hour: 12."], "Frame: “It is quarter to 12.”",
          "Use a clock.", "Writing 11. Response: “Which hour is next?”", tell="“On 9 means quarter to.”", tools=[CL("11:45")]),
        N("In this problem we draw o'clock.", "7 o'clock: the minute hand on 12, the hour hand on 7.", ["Long hand to 12.", "Short hand to 7."],
          "Frame: “The hour hand is on 7.”", "Set a clock first.", "Hands swapped. Response: “The long hand is the minute hand.”",
          tell="“Long hand: minutes. Short hand: hours.”", tools=[CL("7:00")]),
        N("In this problem we read 20 to.", "From 8 to 12 is 20 minutes. Next hour 10.", ["Count back: 20.", "Next hour: 10."], "Frame: “It is 20 minutes to 10.”",
          "Use a clock.", "Saying 40 past 9. Response: “Count to the 12.”", tell="“Left side: say “to”.”", tools=[CL("9:40")]),
        N("In this problem we read 25 to.", "From 7 to 12 is 25 minutes. Next hour 3.", ["Count back: 25.", "Next hour: 3."], "Frame: “It is 25 minutes to 3.”",
          "Use a clock.", "Saying 25 to 2. Response: “Which hour is next?”", tell="“Count back in 5s.”", tools=[CL("2:35")]),
        N("In this problem we draw 10 to.", "10 minutes to 6: minute hand on 10, hour hand just before 6.", ["Long hand to 10.", "Short hand just before 6."],
          "Frame: “The minute hand is on 10.”", "Set a clock first.", "Minute hand on 2. Response: “10 to is on the left side.”",
          tell="“To times are on the left.”", tools=[CL("5:50")]),
        N("In this problem we find all the “to” times.", "B and C have the minute hand on the left side.", ["Look at each minute hand.", "Left side: to.", "Circle B and C."],
          "Frame: “The minute hand is on the left.”", "Shade the left half of a paper clock.", "Circling A. Response: “Is 2 on the left?”",
          tell="“There can be more than 1 answer.”", reveals="Knows past and to sides. Skip if overloaded.", tools=[CL("5:40")]),
        N("In this problem Tiny is wrong.", "From 7 back to 12 is 25 minutes, so 25 minutes to 4.", ["Count back from 12 to 7.", "Write 25."],
          "Frame: “It is 25 minutes to 4.”", "Count back on a real clock.", "Writing 35. Response: “Count to the 12, not from it.”",
          tell="“Count back to the 12.”", reveals="Explains “to”. Skip if overloaded.", tools=[CL("3:35")]),
    ],
    "exit": [
        N("In this problem we read 10 to.", "10 minutes to 8.", ["Count back.", "Next hour."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 10 to 7. Note it.", reveals="Names the next hour."),
        N("In this problem we draw quarter to.", "Minute hand on 9, hour hand just before 5.", ["Minute hand to 9.", "Hour hand before 5."], "Read the question aloud.",
          "Read aloud.", "Hour hand on 5. Note it.", reveals="Draws a “to” time."),
    ],
})
