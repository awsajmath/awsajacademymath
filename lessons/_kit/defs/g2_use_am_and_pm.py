"""Grade 2 · Use am and pm.
Sources: WRM Y3 Summer Block 3 (Time) Step 5 teaching slides, worksheet, answers, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). Every clock time happens 2 times a day, so a time needs a.m. (before 12 noon) or p.m. (after
12 noon); choose a.m. or p.m. from a real clue (dark outside, school ends), then find the earliest / latest and order
times (a.m. before p.m.; 12 midnight starts the day, 12:15 p.m. is just after noon). No 24-hour clock (later).
Simplified for Grade 2 (SPED / ELL). CCSS 2.MD.C.7. Test formats practised: draw the hands for a digital time to 5
minutes (MD test), 4-option multiple choice, True / False, ordering, "Explain why". Pictures are our own. Year build yb47."""
from defs._yb47 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, choices, TF, wq, Wm, calc, mc,
                        clock, dclock, dayline, sky, labeled, nc)

AP = choices(["a.m.", "p.m."])
CL = lambda t, to=None: {"k": "clock", "time": t, **({"to": to} if to else {})}
TL = {"k": "numberline", "from": 0, "to": 24, "step": 1}

WARM4 = [
    calc("5 × 3 =", "15", "Multiply", "fluency"),
    Wm(wq("Write the inches in 1 foot.", None, "{B} inches"), "12", "1 foot = ___ inches", "Length", "last month"),
    dict(q='<p class="big">46 + 37</p>', a="83", slide="46 + 37 = ___ (column method)", strand="Add 2-digit numbers",
         when="last term", calc=True),
    Wm(wq("Write the time.", clock(4, 35, r=96), "{B}"), "4:35", "Write the time: the clock shows 4:35.", "Time", "last week"),
]

L = dict(
    id="G2_Use_am_and_pm", warm_h=30, check_h=46,
    tools=["clock", "numberline", "grid"],
    grade="Grade 2",
    title="Use am and pm",
    ican="I can use a.m. and p.m. to tell the time of day.",
    ccss="2.MD.C.7",
    wrm="WRM Year 3 · Summer Block 3 · Step 5",
    prereq=[
        dict(q=wq("Write the time.", clock(3, 10, r=96), "{B}"), a="3:10", slide="What time does the clock show?"),
        dict(q=wq("Write the hours in 1 day.", None, "{B} hours"), a="24", slide="How many hours are in 1 day?"),
        dict(q=wq("Circle the morning job.", None, None) + choices(["eat breakfast", "go to bed"]), a="eat breakfast",
             slide="Which one do you do in the morning?"),
    ],
    intro=dict(
        vocab=[("a.m.", "before 12 noon (the morning)"), ("p.m.", "after 12 noon (the afternoon and evening)"),
               ("noon", "12 o'clock in the middle of the day")],
        svg=dayline([(7, "7:00 a.m."), (19, "7:00 p.m.")]),
        rule="Every time happens 2 times a day. Before 12 noon is a.m. After 12 noon is p.m.",
        stem="It is in the morning, so it is a.m. It is after noon, so it is p.m.",
    ),
    ido=[
        dict(prompt="Circle a.m. or p.m.", svg=dclock("7:00", sky="day"), work=AP,
             a="a.m.", notes="The sun is up and it is the morning, before 12 noon, so 7:00 a.m."),
        dict(prompt="School ends at 3:10. Circle the time.", svg=None, work=choices(["3:10 a.m.", "3:10 p.m."]), a="3:10 p.m.",
             notes="School ends in the afternoon. That is after 12 noon, so p.m."),
        dict(prompt="Order the times. Start with the earliest.", svg=None,
             work=choices(["2:00 p.m.", "10:00 a.m.", "8:00 p.m."]) + fr("{B}, {B}, {B}"), a="10:00 a.m., 2:00 p.m., 8:00 p.m.",
             notes="a.m. comes first in the day. Then the p.m. times: 2:00 before 8:00."),
    ],
    wedo=[
        dict(prompt="It is dark outside. Ali wakes up. Circle the time.", svg=sky("night"), work=choices(["1:45 a.m.", "1:45 p.m."]),
             a="1:45 a.m."),
        dict(prompt="Circle the earliest time.", svg=None, work=mc(["9:13 a.m.", "6:18 a.m.", "10:11 a.m.", "7:59 a.m."]), a="b) 6:18 a.m."),
        dict(prompt="Tiny says: “12:15 p.m. is later than 4:00 p.m.” Circle True or False.", wide=True, svg=dayline([(12.25, "12:15", 0), (16, "4:00", 1)]),
             work=TF, a="False. 12:15 p.m. is just after noon, so it is earlier than 4:00 p.m."),
        dict(prompt="Draw the hands. Show 7:40 a.m.", svg=clock(None, r=120, write=True), work="", a="Hour hand between 7 and 8, minute hand on 8."),
    ],
    youdo=[
        dict(stars=1, prompt="Sara eats lunch at 12:30. Circle a.m. or p.m.", svg=None, work=big("12:30") + AP, a="p.m."),
        dict(stars=1, prompt="Noor goes to bed. Circle the time.", svg=sky("night"), work=choices(["8:15 a.m.", "8:15 p.m."]), a="8:15 p.m."),
        dict(stars=1, prompt="School starts in the morning. Write a.m. or p.m.", svg=dclock("7:30", sky="day"), work=fr("7:30 {B}"), a="a.m."),
        dict(stars=2, prompt="Circle the latest time.", svg=None, work=mc(["9:13 p.m.", "6:18 p.m.", "10:11 p.m.", "7:59 p.m."]), a="c) 10:11 p.m."),
        dict(stars=2, prompt="Circle the earliest time.", svg=None, work=mc(["12:13 a.m.", "11:18 p.m.", "12:11 p.m.", "7:59 a.m."]), a="a) 12:13 a.m."),
        dict(stars=2, prompt="It is morning. Write the time.", svg=clock(9, 25, r=110), work=fr("{B} a.m."), a="9:25 a.m."),
        dict(stars=3, prompt="Order the times. Start with the earliest.", svg=None,
             work=choices(["10:04 p.m.", "7:15 a.m.", "12:10 p.m."]) + fr("{B}, {B}, {B}"), a="7:15 a.m., 12:10 p.m., 10:04 p.m."),
        dict(stars=3, prompt="Mo says: “3:00 a.m. is in the afternoon.” Explain why Mo is wrong.", svg=None,
             work=fr("a.m. is {B} noon.") + fr("It is in the {B}."), a="before; night (when it is dark)"),
    ],
    exit=[
        dict(wide=True, prompt="You eat breakfast at 8:00. Circle a.m. or p.m.", svg=None, work=big("8:00") + AP, a="a.m."),
        dict(wide=True, prompt="Circle the earlier time.", svg=None, work=choices(["10:00 a.m.", "2:00 p.m."]), a="10:00 a.m."),
    ],
)
L["student_intro"] = "In this lesson we will use a.m. and p.m. We say if a time is before or after 12 noon."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a ruler for box 2, grid paper for box 3 and a clock for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 3 · Step 5 · Use a.m. and p.m."
L["guide_url"] = "https://drive.google.com/file/d/16AVD42FmKpJoSWCqgSxaSxSge1IcloYE/view"
L["guide"] = guide(
    one="The hour hand goes around 2 times a day, so every time happens twice; a.m. is before 12 noon and p.m. is after 12 noon: “It is in the morning, so it is a.m.”",
    dnm="a.m. and p.m. are not bigger or smaller numbers: they say which half of the day. 12 midnight starts the day; 12:15 p.m. is just after noon, so it is earlier than 4:00 p.m.",
    model="A day time line from 12 midnight to 12 noon (middle) to 12 midnight, the a.m. half and the p.m. half in 2 colors.",
    avoid="The 24-hour clock (13:00). Saying the clock face shows a.m. or p.m. Comparing times by the first digit.",
    strands=["multiply (fluency)", "length (last month)", "add 2-digit numbers (last term)", "time (last week)"],
    checks=["Reads 3:10 on a clock.", "1 day = 24 hours.", "Knows a morning job."],
    gate="if students cannot say that the hour hand goes around 2 times a day, walk the hour hand around the time line twice first.",
    vocab=[("a.m.", "before 12 noon (the morning)"), ("p.m.", "after 12 noon (the afternoon and evening)"),
           ("noon", "12 o'clock in the middle of the day")],
    words=["“Is this in the morning or the afternoon? How do you know?”", "“a.m. is before noon, p.m. is after noon. Which is it?”",
           "“Where is this time on the day time line?”"],
    routine="Find the clue, find the half of the day on the time line, say a.m. or p.m., write it.",
    route=["Show 7:00 on a clock: morning or evening? We cannot tell.", "Walk a day on the time line: the hand goes around 2 times.",
           "Name the halves: before noon a.m., after noon p.m.", "Choose a.m. or p.m. from a clue (dark, school).",
           "Order times: a.m. before p.m.; then the clock times.", "Mind the 12s: 12 midnight starts the day, 12 noon starts p.m."],
    ido_watch=["<b>Mixes up a.m. and p.m.:</b> “a.m. is before noon. Point to the morning half.”",
               "<b>Orders by the first digit:</b> “Find each time on the time line.”"],
    talk="Partner A reads the clue, partner B says “It is ___, so it is a.m. / p.m.” Swap for the next one.",
    wedo_watch=["<b>Agrees with Tiny (12:15 p.m. is later):</b> “Where is 12:15 on the time line? Just after noon.”",
                "<b>Draws the hour hand on the 7:</b> “At 7:40 the hour hand has moved past 7, nearly to 8.”"],
    stuck="Forced choice: “Is it dark or light? So a.m. or p.m.?” Keep the time line on the desk.",
    indep="Check every student's first ★ problem within 2 minutes. Time line strip on every desk. Read each question aloud.",
    skip="Protect: a.m. is morning, p.m. is after noon; choose from a clue. Leave the 12:13 a.m. and ordering items until the halves are secure.",
    exits=["8:00 a.m.: chooses a.m. from a clue (breakfast).", "10:00 a.m. is earlier than 2:00 p.m.: a.m. before p.m."],
    show="“True or false: the time changes from p.m. to a.m. at midnight?” (True: 11:59 p.m., then 12:00 a.m.)",
    stems="“It is in the morning, so it is a.m.” “It is after noon, so it is p.m.” “a.m. comes before p.m. in the day.”",
    support="A day time line strip, event cards (breakfast, lunch, home time, bed time), a geared clock.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: a.m., p.m., noon.",
                      point="The clock goes around 2 times in 1 day, so 7:00 happens twice; a.m. and p.m. tell us which time we mean.",
                      ell="Point to the morning half: “a.m.” Point to the afternoon half: “p.m.” Students echo and point.",
                      student="“7:00 a.m. is in the morning. 7:00 p.m. is in the evening.” Rehearse: choral, partner, on your own.",
                      tier2="Students put event cards (breakfast, lunch, bed time) on the a.m. or p.m. half of the time line.",
                      watch="Students who think a.m. means a bigger time. Response: “a.m. is a half of the day, not a number.”")

attach(L, {
    "prereq": [
        N("In this problem we read a clock.", "The hour hand is just past 3, the minute hand on 2: 10 minutes past.", ["Read the hour hand.", "Count the minutes in 5s.", "Write 3:10."],
          "Frame: “The time is 3:10.”", "Count in 5s around the clock with a finger.", "Writing 2:10. Response: “Which hand is short? It shows the hour.”", tools=[CL("3:10")]),
        N("In this problem we count the hours in a day.", "The hour hand goes around 2 times: 12 + 12 = 24 hours.", ["12 hours, then 12 more.", "Write 24."],
          "Frame: “1 day is 24 hours.”", "Walk the hour hand around 2 times.", "Writing 12. Response: “The hand goes around 2 times.”", tools=[TL]),
        N("In this problem we find a morning job.", "We eat breakfast in the morning, before noon.", ["Think: when do I do it?", "Circle eat breakfast."],
          "Act it out: eat, then sleep.", "Show 2 picture cards.", "Circling go to bed. Response: “Is it dark when you go to bed?”"),
    ],
    "ido": [
        N("In this problem we choose a.m. or p.m.", "The sun is up and it is morning, before noon, so 7:00 a.m.", ["Look at the clue: the sun.", "Morning is before noon.", "Circle a.m."],
          "Frame: “It is in the morning, so it is a.m.”", "Point to 7:00 on the a.m. half of the time line.", "Circling p.m. Response: “Is it before or after noon?”",
          say="“Is this in the morning or the afternoon? How do you know?”", tools=[CL("7:00"), TL]),
        N("In this problem the clue is school.", "School ends in the afternoon, after noon, so 3:10 p.m.", ["Find the clue: school ends.", "That is after noon.", "Circle p.m."],
          "Frame: “It is after noon, so it is p.m.”", "Put the home time card on the time line.", "Circling a.m. Response: “Do we go home in the morning?”", tools=[CL("3:10"), TL]),
        N("In this problem we order 3 times.", "The a.m. half comes first in the day, then p.m.; in p.m., 2:00 comes before 8:00.", ["Find the a.m. time first.", "Then the p.m. times: 2:00, 8:00.", "Write them in order."],
          "Frame: “a.m. comes before p.m. in the day.”", "Place each time on the time line, then read left to right.", "Putting 2:00 p.m. first (smallest digit). Response: “Find a.m. first.”",
          student="“10:00 a.m. is the earliest.”", tools=[TL]),
    ],
    "wedo": [
        N("In this problem it is dark.", "Dark and waking up in the night is before noon: 1:45 a.m.", ["Find the clue: dark.", "Night after midnight is a.m.", "Circle 1:45 a.m."],
          "Frame: “It is dark, so it is a.m.”", "Forced choice: “dark or light?”", "Circling p.m. Response: “1:45 p.m. is light: after lunch.”", tools=[CL("1:45"), TL]),
        N("In this problem all times are a.m.", "All are a.m., so compare the hours: 6 is the earliest.", ["All a.m.", "Compare the hours.", "Circle 6:18 a.m."],
          "Frame: “6:18 a.m. is the earliest.”", "Place the times on the a.m. half.", "Circling 10:11 (biggest). Response: “Earliest means first in the day.”", tools=[TL]),
        N("In this problem we check Tiny's idea.", "12:15 p.m. is just after noon; 4:00 p.m. is 4 hours later, so Tiny is wrong.", ["Find 12:15 p.m. on the line.", "Find 4:00 p.m.", "Circle False."],
          "Frame: “12:15 p.m. is just after noon.”", "Point to both arrows on the time line.", "Circling True (12 > 4). Response: “Where is 12:15 on the line?”", tools=[TL]),
        N("In this problem we draw the hands.", "At 7:40 the hour hand has moved past 7 toward 8; the minute hand points to 8 (40 minutes).", ["Count in 5s to 40: the 8.", "Draw the long minute hand to 8.", "Draw the short hour hand between 7 and 8."],
          "Frame: “The minute hand is on 8. The hour hand is between 7 and 8.”", "Count in 5s with a finger; use a geared clock.", "Hour hand on 7 exactly. Response: “It is near 8 o'clock, so the hand is close to 8.”", tools=[CL("7:40")]),
    ],
    "youdo": [
        N("In this problem the clue is lunch.", "Lunch at 12:30 is just after noon, so p.m.", ["Find the clue: lunch.", "12:30 is after noon.", "Circle p.m."],
          "Frame: “12:30 is after noon, so it is p.m.”", "Point to 12:30 on the time line.", "Circling a.m. Response: “Is 12:30 before or after noon?”", tell="“After 12 noon is p.m.”", tools=[TL]),
        N("In this problem the clue is bed time.", "Bed time is in the evening, after noon: 8:15 p.m.", ["Find the clue: bed.", "Evening is p.m.", "Circle 8:15 p.m."],
          "Frame: “It is evening, so it is p.m.”", "Show the bed time card.", "Circling a.m. Response: “Do you go to bed in the morning?”", tell="“Look at the picture: dark sky.”", tools=[CL("8:15")]),
        N("In this problem we write a.m. or p.m.", "School starts in the morning, before noon: a.m.", ["Find the clue: morning.", "Write a.m."],
          "Frame: “It is in the morning, so it is a.m.”", "Give a.m. and p.m. word cards to choose.", "Writing p.m. Response: “Before noon is a.m.”", tell="“Write the letters a.m.”", tools=[TL]),
        N("In this problem all times are p.m.", "All are p.m., so compare the hours: 10 is the latest.", ["All p.m.", "Find the biggest hour.", "Circle 10:11 p.m."],
          "Frame: “10:11 p.m. is the latest.”", "Place the times on the p.m. half.", "Circling 6:18. Response: “Latest is last in the day.”", tell="“Latest means last.”", tools=[TL]),
        N("In this problem a.m. and p.m. are mixed.", "12:13 a.m. is just after midnight, the start of the day, so it is the earliest.", ["Find the a.m. times.", "12 midnight starts the day.", "Circle 12:13 a.m."],
          "Frame: “12 midnight starts the day.”", "Point to 12 midnight at the left of the time line.", "Circling 7:59 a.m. Response: “Where is 12:13 a.m. on the line?”",
          tell="“Find a.m. first. Look out for 12.”", tools=[TL]),
        N("In this problem we read a clock in the morning.", "The hour hand is past 9, the minute hand on 5: 25 minutes past; morning, so a.m.", ["Read the hour: 9.", "Count in 5s to the long hand: 25.", "Write 9:25."],
          "Frame: “The time is 9:25 a.m.”", "Count in 5s with a finger.", "Writing 5:45. Response: “Which hand is the hour hand?”", tell="“Short hand: hour. Long hand: minutes.”", tools=[CL("9:25")]),
        N("In this problem we order a.m. and p.m. times.", "a.m. first (7:15), then p.m.: 12:10 is just after noon, then 10:04.", ["Write the a.m. time.", "Then 12:10 p.m.", "Then 10:04 p.m."],
          "Frame: “a.m. comes before p.m.”", "Place each card on the time line.", "Putting 12:10 last. Response: “12:10 p.m. is just after noon.”",
          tell="“a.m. first. 12 p.m. is just after noon.”", reveals="Orders a mix with 12. Skip if overloaded.", tools=[TL]),
        N("In this problem Mo is wrong.", "a.m. is before noon; 3:00 a.m. is in the night, when it is dark.", ["a.m. is before noon.", "3:00 a.m. is in the night.", "Write the words."],
          "Frame: “a.m. is before 12 noon.”", "Point to 3:00 on the a.m. half.", "Writing after. Response: “a.m. is the first half.”",
          tell="“Use the words before and after.”", reveals="Explains a.m. Skip if overloaded.", tools=[TL]),
    ],
    "exit": [
        N("In this problem the clue is breakfast.", "Breakfast is in the morning: a.m.", ["Find the clue.", "Circle a.m."], "Read the question aloud.",
          "Read aloud; no prompting.", "Circling p.m. Note it.", reveals="Chooses a.m. from a clue."),
        N("In this problem we compare 2 times.", "a.m. comes before p.m., so 10:00 a.m. is earlier.", ["Find a.m.", "Circle it."], "Read the question aloud.",
          "Read aloud.", "Circling 2:00 p.m. (smaller digit). Note it.", reveals="Orders a.m. before p.m."),
    ],
})
