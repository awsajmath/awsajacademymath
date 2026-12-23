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
    Wm(wq("Write the time.", clock(4, 35, r=96), "{B}"), "4:35", "What time does the clock show?", "Time", "last week"),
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
             slide="Circle the morning job: eat breakfast or go to bed."),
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
        dict(prompt="Saad says: “12:15 p.m. is later than 4:00 p.m.” Circle True or False.", wide=True, svg=dayline([(12.25, "12:15", 0), (16, "4:00", 1)]),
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
             work=fr("a.m. is {B} noon.") + fr("It is in the {B}."), a="before; night (morning is right too)"),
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
    wedo_watch=["<b>Agrees with Saad (12:15 p.m. is later):</b> “Where is 12:15 on the time line? Just after noon.”",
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
          "Act it out: eat, then sleep.", "Show 2 picture cards.", "Circling go to bed. Response: “Is it dark when you go to bed?”", tools=[CL("7:00"), TL]),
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
        N("In this problem we check Saad's idea.", "12:15 p.m. is just after noon; 4:00 p.m. is 4 hours later, so Saad is wrong.", ["Find 12:15 p.m. on the line.", "Find 4:00 p.m.", "Circle False."],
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
        N("In this problem the clue is breakfast.", "We eat breakfast in the morning, and the morning is before 12 noon, so it is a.m.", ["Find the clue.", "Circle a.m."], "Read the question aloud.",
          "Read aloud; no prompting.", "Circling p.m. Note it.", reveals="Chooses a.m. from a clue.", tools=[CL("8:00"), TL]),
        N("In this problem we compare 2 times.", "a.m. comes before p.m., so 10:00 a.m. is earlier.", ["Find a.m.", "Circle it."], "Read the question aloud.",
          "Read aloud.", "Circling 2:00 p.m. (smaller digit). Note it.", reveals="Orders a.m. before p.m.", tools=[CL("10:00"), CL("2:00"), TL]),
    ],
})

# ---------------------------------------------------------------- 26 Nov: support card on every problem + warm-up guides
from lessons import _gd as _gd0


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = p["guide"] + _gd0(support=s)


DAY = "Lay a day time line strip on the desk: 12 midnight, 12 noon, 12 midnight."


def _ap(t, clue, half):
    return _S([DAY, f"Put the {clue} picture card on it.", f"Is the card before or after 12 noon? So {half}."],
              ["Draw the day line. Color the a.m. half yellow and the p.m. half blue.", f"Draw a dot for {t} ({clue}) on the right half."],
              f"“{clue.capitalize()} is {'before' if half == 'a.m.' else 'after'} noon, so it is {half}.”", [CL(t), TL])


def _order(times, first="earliest"):
    return _S([DAY, "Write each time on a sticky note.", "Put the a.m. notes on the morning half, the p.m. notes on the afternoon half.", "Read them from left to right."],
              ["Draw the day line. Mark each time on it.", "Left is earlier, right is later."],
              "“a.m. comes before p.m. Then look at the hours.”", [TL] + [CL(t) for t in times[:2]])


_add_support(L, {
    "prereq": [
        _S(["Set a geared clock to 3:00.", "Turn the minute hand to 2, counting 5, 10.", "Read 3:10."], ["Draw a clock. Write 5, 10 by the 1 and the 2."], "“Short hand: hour. Long hand: count in 5s.”", [CL("3:10")]),
        _S(["Turn the hour hand of a clock once around: 12 hours.", "Turn it around again: 12 more.", "12 + 12 = 24."], ["Draw the day line: 12 hours, then 12 hours."], "“The hour hand goes around 2 times a day.”", [TL]),
        _S(["Give picture cards: breakfast, bed.", "Put them on a day line strip.", "Breakfast is near the start of the day."], ["Draw a sun by breakfast and a moon by bed."], "“Morning is the start of the day.”", [CL("7:00"), TL]),
    ],
    "ido": [_ap("7:00", "the sun is up", "a.m."), _ap("3:10", "school ends", "p.m."), _order(["10:00", "2:00", "8:00"])],
    "wedo": [_ap("1:45", "dark night", "a.m."), _order(["6:18", "7:59"]),
             _S([DAY, "Put a sticky note at 12:15 p.m.: just after noon.", "Put a sticky note at 4:00 p.m.: further right.", "Right is later: 4:00 p.m. Saad is wrong."],
                ["Draw the p.m. half. Mark 12:15 next to noon and 4:00 further on."], "“12:15 p.m. is just after noon.”", [TL, CL("12:15", "4:00")]),
             _S(["Set a geared clock to 7:00.", "Turn the minute hand to 8, counting in 5s to 40.", "Look: the hour hand moved past 7, near 8."], ["Draw the long hand to 8 and the short hand between 7 and 8."],
                "“40 minutes: 8 fives.”", [CL("7:40")])],
    "youdo": [_ap("12:30", "lunch", "p.m."), _ap("8:15", "bed time", "p.m."), _ap("7:30", "school starts", "a.m."), _order(["10:11", "9:13"]),
              _S([DAY, "Put 12:13 a.m. right at the start, just after midnight.", "Put the other times on the line: 12:13 a.m. is the first."], ["Mark 12:13 a.m. at the left end of the day line."],
                 "“12 midnight starts the day.”", [TL, CL("12:13")]),
              _S(["Set a clock to 9:25.", "Short hand past 9; long hand on 5: 25.", "Morning: a.m."], ["Draw a clock. Count 5, 10 ... 25 to the 5."], "“Count in 5s. Morning is a.m.”", [CL("9:25")]),
              _order(["7:15", "12:10", "10:04"]),
              _S([DAY, "Put 3:00 a.m. on the line: the left half, in the dark.", "Afternoon is the right half."], ["Color the a.m. half dark at the start: night."], "“a.m. is before 12 noon.”", [TL, CL("3:00")])],
    "exit": [_ap("8:00", "breakfast", "a.m."), _order(["10:00", "2:00"])],
})

L["warm4_guides"] = [
    _gd0(intro="Box 1: we multiply 5 by 3.", steps=["3 groups of 5.", "Count in 5s: 5, 10, 15."], point="5 × 3 is 3 equal groups of 5: count in 5s 3 times.", ell="Frame: “3 fives are ___.”",
         tier2="Show 3 hands.", watch="Writing 8. Response: “× means groups.”", tools=[{"k": "equalgroups", "groups": 3, "each": 5, "total": 15}],
         support=_S(["Make 3 towers of 5 cubes.", "Count in 5s: 15."], ["Draw 3 rings of 5 dots."], "“3 fives are 15.”", [{"k": "equalgroups", "groups": 3, "each": 5, "total": 15}])),
    _gd0(intro="Box 2: we say a length fact.", steps=["A foot ruler has 12 inches.", "Write 12."], point="1 foot is 12 inches long: the inch marks on a foot ruler go up to 12.", ell="Frame: “1 foot = 12 inches.”",
         tier2="Count the inches on a ruler.", watch="Writing 10. Response: “Count the inch marks.”", tools=[{"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 12}],
         support=_S(["Lay 12 one-inch tiles along a foot ruler.", "Count: 12."], ["Draw a ruler with 12 inch marks."], "“12 inches make 1 foot.”", [{"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 12}])),
    _gd0(intro="Box 3: we add 46 and 37.", steps=["Ones: 6 + 7 = 13.", "Tens: 40 + 30 = 70.", "70 + 13 = 83."], point="Tens with tens, ones with ones; 13 ones make 1 ten and 3 ones.", ell="Frame: “46 + 37 = ___.”",
         tier2="Use base 10.", watch="Writing 713. Response: “13 ones: make a ten.”", tools=[{"k": "column", "op": "+", "a": 46, "b": 37}],
         support=_S(["Make 46 and 37 with base 10.", "13 ones: swap 10 for a rod.", "8 tens, 3 ones: 83."], ["Number line: 46, jump 30 to 76, jump 7 to 83."], "“10 ones make 1 ten.”",
                    [{"k": "numberline", "from": 40, "to": 90, "step": 5, "labels": "all", "jumps": [[46, 76, "+30"], [76, 83, "+7"]]}])),
    _gd0(intro="Box 4: we tell the time.", steps=["Short hand past 4.", "Long hand on 7: count in 5s, 35.", "4:35."], point="The long hand moves 5 minutes from one number to the next, so 7 numbers is 35 minutes.",
         ell="Frame: “It is ___.”", tier2="Count in 5s around a clock.", watch="Writing 7:20 (hands mixed). Response: “The short hand is the hour.”", tools=[CL("4:35")],
         support=_S(["Set a geared clock to 4:00.", "Turn the long hand to 7: 5, 10 ... 35."], ["Draw a clock. Write 5 to 35 by the numbers 1 to 7."], "“Count in 5s to the long hand.”", [CL("4:35")])),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The clock first, then the day as a time line (am and pm), then jumps of hours.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "equalgroups", "groups": 3, "each": 5, "total": 15}, {"k": "array", "rows": 3, "cols": 5}, {"k": "numberline", "from": 0, "to": 15, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"]]}],
        [{"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 12}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "jumps": [[0, 12, "12 in"]]}],
        [{"k": "column", "op": "+", "a": 46, "b": 37}, {"k": "numberline", "from": 40, "to": 90, "step": 5, "labels": "all", "jumps": [[46, 76, "+30"], [76, 83, "+7"]]}, {"k": "base10", "a": 46, "b": 37, "op": "+"}],
        [{"k": "clock", "time": "4:35"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [35], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"]]}],
    ],
    "prereq": [
        [{"k": "clock", "time": "3:10"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [10], "jumps": [[0, 5, "+5"], [5, 10, "+5"]]}],
        [{"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 12, 24], "jumps": [[0, 12, "+12 (am)"], [12, 24, "+12 (pm)"]]}, {"k": "clock", "time": "12:00"}, {"k": "convert", "pair": "d-h", "rows": [1, 2]}],
        [{"k": "clock", "time": "7:00"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}],
    ],
    "ido": [
        [{"k": "clock", "time": "7:00"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}],
        [{"k": "clock", "time": "3:10"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}],
        [{"k": "clock", "time": "10:00"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}],
    ],
    "wedo": [
        [{"k": "clock", "time": "1:45"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}],
        [{"k": "clock", "time": "6:18"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}],
        [{"k": "clock", "time": "12:15", "to": "4:00"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}, {"k": "timeline", "start": "12:15", "end": "4:00", "ticks": 5}],
        [{"k": "clock", "time": "7:40"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [40], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"]]}],
    ],
    "youdo": [
        [{"k": "clock", "time": "12:30"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}],
        [{"k": "clock", "time": "8:15"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}],
        [{"k": "clock", "time": "7:30"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}],
        [{"k": "clock", "time": "10:11"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}],
        [{"k": "clock", "time": "12:13"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}],
        [{"k": "clock", "time": "9:25"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [25], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"]]}],
        [{"k": "clock", "time": "7:15"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}],
        [{"k": "clock", "time": "3:00"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}],
    ],
    "exit": [
        [{"k": "clock", "time": "8:00"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}],
        [{"k": "clock", "time": "10:00"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 3, "each": 5, "total": 15}, {"k": "array", "rows": 3, "cols": 5}),
        ({"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 12}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "jumps": [[0, 12, "12 in"]]}),
        ([{"k": "base10", "a": 46, "b": 37, "op": "+"}, {"k": "bundles", "tens": 4, "ones": 6}], {"k": "numberline", "from": 40, "to": 90, "step": 5, "labels": "all", "jumps": [[46, 76, "+30"], [76, 83, "+7"]]}),
        ({"k": "clock", "time": "4:35"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [35], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"]]}),
    ],
    "prereq": [
        ({"k": "clock", "time": "3:10"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [10], "jumps": [[0, 5, "+5"], [5, 10, "+5"]]}),
        ({"k": "clock", "time": "12:00"}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 12, 24], "jumps": [[0, 12, "+12 (am)"], [12, 24, "+12 (pm)"]]}),
        ({"k": "clock", "time": "7:00"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}),
    ],
    "ido": [
        ({"k": "clock", "time": "7:00"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}),
        ({"k": "clock", "time": "3:10"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}),
        ({"k": "clock", "time": "10:00"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}),
    ],
    "wedo": [
        ({"k": "clock", "time": "1:45"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}),
        ({"k": "clock", "time": "6:18"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}),
        ({"k": "clock", "time": "12:15", "to": "4:00"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}),
        ({"k": "clock", "time": "7:40"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [40], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"]]}),
    ],
    "youdo": [
        ({"k": "clock", "time": "12:30"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}),
        ({"k": "clock", "time": "8:15"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}),
        ({"k": "clock", "time": "7:30"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}),
        ({"k": "clock", "time": "10:11"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}),
        ({"k": "clock", "time": "12:13"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}),
        ({"k": "clock", "time": "9:25"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [25], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"]]}),
        ({"k": "clock", "time": "7:15"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}),
        ({"k": "clock", "time": "3:00"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}),
    ],
    "exit": [
        ({"k": "clock", "time": "8:00"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}),
        ({"k": "clock", "time": "10:00"}, {"k": "numberline", "from": 0, "to": 24, "step": 1}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 3 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'equalgroups', 'groups': 3, 'each': 5, 'total': 15}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'ruler', 'unit': 'in', 'length': 12, 'start': 0, 'end': 12}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 46 + 37 with your number cards.', choices=[82, 83, 84], answer=83, correct_when='Shows 83 (the number cards): 83', tool={'k': 'numberline', 'from': 40, 'to': 90, 'step': 5, 'labels': 'all', 'jumps': [[46, 76, '+30'], [76, 83, '+7']]}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['4:30', '4:35', '4:40'], answer='4:35', correct_when='Points to or taps 4:35: 4:35', tool={'k': 'clock', 'time': '4:35'}),
    ],
    "prereq": [
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['3:05', '3:10', '3:15'], answer='3:10', correct_when='Points to or taps 3:10: 3:10', tool={'k': 'clock', 'time': '3:10'}),
        dict(mode='hold_up', card='number', prompt='Show how many hours with your number cards.', choices=[23, 24, 25], answer=24, correct_when='Shows 24 (the number cards): 24', tool={'k': 'numberline', 'from': 0, 'to': 24, 'step': 1, 'labels': [0, 12, 24], 'jumps': [[0, 12, '+12 (am)'], [12, 24, '+12 (pm)']]}),
        dict(mode='point', prompt='Point to the one: which one do you do in the morning?', correct_when='Points to eat breakfast', tool={'k': 'clock', 'time': '7:00'}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to a.m. or p.m.', correct_when='Points to a.m.', tool={'k': 'clock', 'time': '7:00'}),
        dict(mode='tap', card='word', prompt='Point to the right time.', choices=['3:05 p.m.', '3:10 p.m.', '3:15 p.m.'], answer='3:10 p.m.', correct_when='Points to or taps 3:10 p.m.: 3:10 p.m.', tool={'k': 'clock', 'time': '3:10'}),
        dict(mode='say', prompt='Tell me the order, from the start.', frame='___, then ___, then ___.', correct_when='Says it (or points while the adult says it): 10:00 a.m., 2:00 p.m., 8:00 p.m.', tool={'k': 'clock', 'time': '10:00'}),
    ],
    "wedo": [
        dict(mode='tap', card='word', prompt='Point to the right time.', choices=['1:40 a.m.', '1:45 a.m.', '1:50 a.m.'], answer='1:45 a.m.', correct_when='Points to or taps 1:45 a.m.: 1:45 a.m.', tool={'k': 'clock', 'time': '1:45'}),
        dict(mode='point', prompt='Point to the earliest time.', correct_when='Points to b) 6:18 a.m.', tool={'k': 'clock', 'time': '6:18'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 12:15 p.m. is just after noon, so it is earlier than 4:00 p.m.', tool={'k': 'clock', 'time': '12:15', 'to': '4:00'}),
        dict(mode='build', prompt='Use the clock to show 7:40 a.m.', correct_when='Builds it: Hour hand between 7 and 8, minute hand on 8.', tool={'k': 'clock', 'time': '7:40'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='word', prompt='Show the card: a.m. or p.m?', choices=['a.m.', 'p.m'], answer='p.m', correct_when='Shows p.m: p.m.', tool={'k': 'clock', 'time': '12:30'}),
        dict(mode='tap', card='word', prompt='Point to the right time.', choices=['8:10 p.m.', '8:15 p.m.', '8:20 p.m.'], answer='8:15 p.m.', correct_when='Points to or taps 8:15 p.m.: 8:15 p.m.', tool={'k': 'clock', 'time': '8:15'}),
        dict(mode='say', prompt='Tell me your answer.', frame='It is ___.', correct_when='Says it (or points while the adult says it): a.m.', tool={'k': 'clock', 'time': '7:30'}),
        dict(mode='tap', card='word', prompt='Point to the right answer.', choices=['9:13 p.m.', '6:18 p.m.', '10:11 p.m.', '7:59 p.m.'], answer='10:11 p.m.', correct_when='Points to or taps 10:11 p.m.: c) 10:11 p.m.', tool={'k': 'clock', 'time': '10:11'}),
        dict(mode='point', prompt='Point to the earliest time.', correct_when='Points to a) 12:13 a.m.', tool={'k': 'clock', 'time': '12:13'}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['9:20 a.m.', '9:25 a.m.', '9:30 a.m.'], answer='9:25 a.m.', correct_when='Points to or taps 9:25 a.m.: 9:25 a.m.', tool={'k': 'clock', 'time': '9:25'}),
        dict(mode='say', prompt='Tell me the order, from the start.', frame='___, then ___, then ___.', correct_when='Says it (or points while the adult says it): 7:15 a.m., 12:10 p.m., 10:04 p.m.', tool={'k': 'clock', 'time': '7:15'}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): before; night (morning is right too)', tool={'k': 'clock', 'time': '3:00'}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to a.m. or p.m.', correct_when='Points to a.m.', tool={'k': 'clock', 'time': '8:00'}),
        dict(mode='tap', card='word', prompt='Point to the right time.', choices=['9:00 a.m.', '10:00 a.m.', '11:00 a.m.'], answer='10:00 a.m.', correct_when='Points to or taps 10:00 a.m.: 10:00 a.m.', tool={'k': 'clock', 'time': '10:00'}),
    ],
})
