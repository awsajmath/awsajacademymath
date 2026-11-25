"""Grade 2 · Hours and minutes - use durations.
Sources: WRM Y3 Summer Block 3 (Time) Step 9 teaching slides, worksheet, answers, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). Use a known duration to find the end time (count on: to the o'clock first, then the rest) or the
start time (count back). Durations in minutes and in hours and minutes (1 hour and 23 minutes = jump 1 hour, then 15,
then 8); 75 minutes = 1 hour and 15 minutes. CCSS test type (gaps_by_lesson.md, MD test Q1, 3.MD.A.1): elapsed time
across the hour on a clock face ("It is 11:49. Draw the hands 52 minutes later.") taught in We Do and practised in
You Do. Simplified for Grade 2 (SPED / ELL). CCSS 2.MD.C.7 and 3.MD.A.1 as listed on the site. Test formats practised:
4-option multiple choice, True / False with "Explain why", draw the hands, a 2-step word problem with a working grid.
Pictures are our own: clocks, blank clocks to draw hands on, time lines with jumps, a lessons table. Year build yb49."""
from defs._yb49 import (N, attach, finish_warm, guide, gd, big, fr, choices, TF, wq, Wm, calc, mc, finish, W,
                        tline, clock, named, table)

CK = lambda a, b=None: ({"k": "clock", "time": a, "to": b} if b else {"k": "clock", "time": a})
GR = {"k": "grid", "cols": 10, "rows": 6}
HM = {"k": "convert", "pair": "h-min", "rows": [1, 2]}


def start_draw(h, m, r=120):
    """a big blank clock to draw the end time on (the start time is in the question)."""
    return clock(None, r=r, write=True)


WARM4 = [
    calc("9 × 2 =", "18", "Multiply", "fluency"),
    Wm(wq("Complete.", None, None) + fr("1 day = {B} hours"), "24", "1 day = ___ hours", "Time", "last week"),
    dict(q='<p class="big">56 + 37</p>', a="93", slide="56 + 37 = ___ (column method)", strand="Add 2-digit numbers", when="last term", calc=True),
    Wm(wq("Circle the heavier mass.", None) + choices(["900 g", "2 kg"]), "2 kg", "Which is heavier: 900 g or 2 kg?", "Mass", "last month"),
]

L = dict(
    id="G2_Hours_and_minutes_use_durations", warm_h=30, check_h=46,
    tools=["clock", "numberline", "convert", "grid"],
    grade="Grade 2",
    title="Hours and minutes - use durations",
    ican="I can use how long something takes to find the end time or the start time.",
    ccss="2.MD.C.7, 3.MD.A.1",
    wrm="WRM Year 3 · Summer Block 3 · Step 9",
    prereq=[
        dict(q=wq("Find the minutes from 4:45 to 5:00.", None, None) + fr("{B} minutes"), a="15", slide="From 4:45 to 5:00 is ___ minutes."),
        dict(q=wq("Circle the minutes in 1 hour.", None, None) + choices(["12", "60", "100"]), a="60", slide="1 hour is 12, 60 or 100 minutes?"),
        calc("45 − 15 =", "30", "Subtract", "check"),
    ],
    intro=dict(
        vocab=[("duration", "how long it takes"), ("end time", "when it finishes: count on"), ("start time", "when it begins: count back")],
        svg=tline([(0, "6:45"), (60, "7:45"), (75, "8:00"), (83, "8:08")], ["+ 1 hour", "+ 15", "+ 8"], w=600),
        rule="End time: count on the duration from the start time. Start time: count back from the end time. Use the o’clock as a stop.",
        stem="I start at ___. I count on ___ minutes. The end time is ___.",
    ),
    ido=[
        dict(prompt="A cartoon starts at 4:10 p.m. It lasts 25 minutes. Find the end time.", wide=True,
             svg=tline([(0, "4:10"), (25, None)], ["+ 25 min"], w=560), work=fr("The end time is {B} p.m."), a="4:35 p.m.",
             notes="Count on 25 minutes from 4:10: 4:20, 4:30, then 5 more is 4:35. It stays inside the hour."),
        dict(prompt="A film starts at 6:45 p.m. It lasts 1 hour and 23 minutes. Find the end time.", wide=True,
             svg=tline([(0, "6:45"), (60, "7:45"), (75, "8:00"), (83, None)], ["+ 1 hour", "+ 15", "+ 8"], w=600), multistep=False,
             work=fr("The film ends at {B} p.m."), a="8:08 p.m.",
             notes="Jump 1 hour: 7:45. 23 minutes is 15 and 8: jump 15 to the o’clock, 8:00, then 8 more: 8:08."),
        dict(prompt="A concert lasts 1 hour and 30 minutes. It ends at 8:45 p.m. Find the start time.", wide=True,
             svg=tline([(0, None), (30, "7:45"), (90, "8:45")], ["30 min", "1 hour"], w=560), multistep=False, work=fr("It starts at {B} p.m."), a="7:15 p.m.",
             notes="Count back: 1 hour back from 8:45 is 7:45. 30 minutes back from 7:45 is 7:15."),
    ],
    wedo=[
        dict(prompt="Football starts at 4:10 p.m. It lasts 45 minutes. Find the end time.", svg=None, work=fr("{B} p.m."), a="4:55 p.m."),
        dict(prompt="It is 11:49. Draw the hands to show the time 52 minutes later.", wide=True, svg=start_draw(11, 49),
             work=fr("The time is {B}."), a="12:41 (11 minutes to 12:00, then 41 more)"),
        dict(prompt="Change 75 minutes to hours and minutes.", svg=None, work=fr("75 minutes = {B} hour and {B} minutes"), a="1 hour and 15 minutes"),
        dict(prompt="A show starts at 5:00 p.m. It lasts 75 minutes. Tiny says: “It ends at 5:75.” Circle True or False. Explain why.", wide=True,
             svg=None, work=TF + fr("It ends at {B} p.m."), a="False: 75 minutes = 1 hour and 15 minutes, so 6:15 p.m."),
    ],
    youdo=[
        dict(stars=1, prompt="Class starts at 9:15 a.m. It lasts 30 minutes. Find the end time.", svg=None, work=fr("{B} a.m."), a="9:45 a.m."),
        dict(stars=1, prompt="It is 3:10. Draw the hands 20 minutes later.", svg=start_draw(3, 10), work=fr("The end time is {B}."), a="3:30"),
        dict(stars=1, prompt="Lunch starts at 12:00. It lasts 40 minutes. Circle the end time.", svg=None, work=mc(["12:04", "12:40", "1:40", "4:00"]), a="b) 12:40"),
        dict(stars=2, prompt="Science starts at 1:30 p.m. It lasts 45 minutes. Find the end time.", wide=True,
             svg=tline([(0, "1:30"), (30, "2:00"), (45, None)], [None, None], w=560), work=fr("{B} p.m."), a="2:15 p.m. (30 + 15)"),
        dict(stars=2, prompt="It is 10:50. Draw the hands to show the time 35 minutes later.", wide=True, svg=start_draw(10, 50),
             work=fr("The time is {B}."), a="11:25 (10 to 11:00, then 25 more)"),
        dict(stars=2, prompt="Math ends at 10:50 a.m. It lasts 30 minutes. Find the start time.", svg=None, work=fr("{B} a.m."), a="10:20 a.m."),
        dict(stars=3, prompt="Ali drives 1 hour and 10 minutes to work. He gets there at 7:10 a.m. 1. Count back 1 hour. 2. Count back 10 minutes. Find the start time.",
             multistep=True, work=True, a="6:00 a.m. (7:10 back 1 hour is 6:10, back 10 minutes is 6:00)"),
        dict(stars=3, prompt="A show starts at 5:00 p.m. It lasts 75 minutes. Omar says: “It ends at 6:15.” Is Omar right? Explain why.", svg=None,
             work=choices(["Yes", "No"]) + fr("I know because ___."), a="Yes: 75 minutes = 60 + 15, so 1 hour and 15 minutes after 5:00 is 6:15"),
    ],
    exit=[
        dict(wide=True, prompt="Football starts at 3:40 p.m. It lasts 45 minutes. Find the end time.", svg=None, work=fr("{B} p.m."), a="4:25 p.m. (20 + 25)"),
        dict(wide=True, prompt="A concert lasts 1 hour and 30 minutes. It ends at 8:45 p.m. Find the start time.", svg=None, work=fr("{B} p.m."), a="7:15 p.m."),
    ],
)
L["student_intro"] = "In this lesson we will use how long something takes. We count on to find the end time and count back to find the start time."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a day time line for box 2, base 10 for box 3 and a 1 kg weight for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 3 · Step 9 · Hours and minutes - use durations"
L["guide_url"] = "https://drive.google.com/file/d/1XkNwxnFqoh4Y2kDrxo9xXMImgNdDNDr-/view"
L["guide"] = guide(
    one="When we know the duration, we count on from the start time to find the end time, or count back from the end time to find the start time, using the o’clock as a stop: “I start at ___. I count on ___ minutes. The end time is ___.”",
    dnm="minutes past 60 make a new hour: 5:00 and 75 minutes is 6:15, never 5:75. Split the minutes to land on the o’clock.",
    model="A time line with jumps: 1 hour first, then the minutes to the o’clock, then the rest. A clock with movable hands.",
    avoid="Finding durations from 2 times (last lesson); writing times past 59 minutes.",
    strands=["multiply (fluency)", "days and hours (last week)", "add 2-digit numbers (last term)", "mass (last month)"],
    checks=["4:45 to 5:00 is 15 minutes.", "1 hour = 60 minutes.", "45 − 15 = 30."],
    gate="if students cannot find the minutes to the next o’clock, stay here: count on in 5s to the 12 on a clock first.",
    vocab=[("duration", "how long it takes"), ("end time", "count on"), ("start time", "count back")],
    words=["“Do we count on or count back?”", "“How many minutes to the o’clock?”", "“How many minutes are left to jump?”"],
    routine="Read it, decide on or back, jump to the o’clock, jump the rest, say the time.",
    route=["Recap: 60 minutes in an hour; minutes to the next o’clock.", "End time inside the hour: count on (4:10 + 25 is 4:35).",
           "End time across the hour: jump 1 hour, then to the o’clock, then the rest (6:45 + 1 hour 23 is 8:08).",
           "Start time: count back (8:45 back 1 hour 30 is 7:15).", "Clock face: 11:49 and 52 minutes later is 12:41: draw the hands.",
           "75 minutes = 1 hour and 15 minutes; never 5:75."],
    ido_watch=["<b>Writes 4:75 or 5:75:</b> “60 minutes make 1 hour. Jump to the o’clock.”",
               "<b>Counts on when the end time is given:</b> “Do we know the start or the end?”"],
    talk="Partner A says the start time and the duration, partner B moves the clock hands and says the end time. Swap.",
    wedo_watch=["<b>Draws the hour hand on 11 for 12:41:</b> “The hour is now 12. The short hand goes just past 12.”",
                "<b>Adds 52 to 49 as 101:</b> “Jump to 12:00 first: 11 minutes. Then 41 more.”"],
    stuck="Give a clock with movable hands and a time line with the o’clock marked. Do the first jump with them.",
    indep="Check every student's first ★ problem within 2 minutes. Clocks and time lines on every desk. Read each question aloud.",
    skip="Protect: count on to an end time inside the hour and across the o’clock. Leave the count-back and Explain items until counting on is secure.",
    exits=["4:25 p.m.: counts on across the hour (20 + 25).", "7:15 p.m.: counts back to a start time."],
    show="Show the time line from 3:40. “Where is the o’clock? How many minutes are left after 4:00?”",
    stems="“I start at ___. I count on ___ minutes. The end time is ___.” “I count back ___ from ___.”",
    support="A clock with movable hands, time lines with the o’clock marked, a 60-minute strip in 5s.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: duration, end time, start time.",
                      point="The duration joins the start time and the end time: know 2 of them and you can find the third by counting on or back.",
                      ell="Point along the time line: start, duration (the jump), end. Students echo each word.",
                      student="“I count on to find the end time.” Rehearse: choral, partner, on your own.",
                      tier2="Act it out: a student walks the jumps on a floor time line while the class counts the minutes.",
                      watch="Students who write 5:75. Response: “60 minutes is a new hour.”")

attach(L, {
    "prereq": [
        N("In this problem we count to the o’clock.", "4:45 to 5:00: the minute hand goes from 9 to 12, 15 minutes.", ["Start at 45.", "Count on in 5s to 60.", "Write 15."],
          "Frame: “From 4:45 to 5:00 is 15 minutes.”", "Move the minute hand on a clock.", "Writing 55. Response: “Count on to the 12.”", tools=[CK("4:45", "5:00")]),
        N("In this problem we say the minutes in 1 hour.", "The minute hand goes around once: 60 minutes.", ["Think: around once.", "Count in 5s to 60.", "Circle 60."],
          "Frame: “1 hour = 60 minutes.”", "Count the 12 jumps of 5.", "Circling 100. Response: “Count in 5s around the clock.”"),
        N("In this problem we subtract 15.", "45 − 15 = 30: back 1 ten and 5 ones.", ["Take away 10: 35.", "Take away 5: 30.", "Write 30."],
          "Frame: “45 − 15 = 30.”", "Use base 10.", "Writing 20. Response: “Take away 1 ten, not 2.”", tools=[GR]),
    ],
    "ido": [
        N("In this problem we find an end time inside the hour.", "Counting on 25 minutes from 4:10 stays before 5:00, so only the minutes change.",
          ["Start at 4:10.", "Count on 25: 4:20, 4:30, 4:35.", "Write 4:35 p.m."],
          "Frame: “I start at 4:10. I count on 25 minutes. The end time is 4:35.”", "Move the minute hand 5 jumps of 5.", "Writing 4:25 (counted 15). Response: “Count the jumps again.”",
          say="“Do we know the start or the end?”", tools=[CK("4:10", "4:35")]),
        N("In this problem we count on hours and minutes.", "Jump the hour first; split 23 minutes into 15 (to the o’clock) and 8.",
          ["Jump 1 hour: 7:45.", "Jump 15: 8:00.", "Jump 8: 8:08."],
          "Frame: “The film ends at 8:08 p.m.”", "Turn the minute hand once around for the hour.", "Writing 7:68. Response: “Jump to the o’clock first.”",
          tools=[CK("6:45", "8:08"), HM]),
        N("In this problem we count back to the start time.", "The end time is known, so we go back: 1 hour back is 7:45, 30 minutes back is 7:15.",
          ["Start at 8:45.", "Back 1 hour: 7:45.", "Back 30 minutes: 7:15."],
          "Frame: “I count back from 8:45. It starts at 7:15.”", "Turn the clock hands backward.", "Counting on to 10:15. Response: “We know the end. Count back.”",
          tools=[CK("7:15", "8:45")]),
    ],
    "wedo": [
        N("In this problem we cross the o’clock.", "4:10 + 45 minutes: 4:10 to 4:55 stays in the hour.", ["Start at 4:10.", "Count on 45 in 5s.", "Write 4:55."],
          "Frame: “The end time is 4:55 p.m.”", "Move the minute hand 9 jumps of 5.", "Writing 4:45. Response: “Count 9 jumps of 5.”", tools=[CK("4:10", "4:55")]),
        N("In this problem we draw the hands across the hour.", "11:49 to 12:00 is 11 minutes; 52 − 11 = 41 more, so 12:41.",
          ["Jump to 12:00: 11 minutes.", "52 − 11 = 41.", "Count on 41: 12:41.", "Draw the long hand on 41, the short hand just past 12."],
          "Frame: “It is 12:41.”", "Use a clock with movable hands; count the 11, then 41.", "Short hand on 11. Response: “It is past 12 now.”",
          tools=[CK("11:49", "12:41")]),
        N("In this problem we change minutes to hours.", "75 = 60 + 15, and 60 minutes is 1 hour.", ["Take 60 out of 75.", "60 minutes = 1 hour.", "15 left: 1 hour and 15 minutes."],
          "Frame: “75 minutes = 1 hour and 15 minutes.”", "Use a 60 bar and a 15 bar.", "Writing 7 hours 5 minutes. Response: “1 hour is 60, not 10.”", tools=[HM]),
        N("In this problem we check Tiny’s idea.", "5:75 is not a time: 75 minutes is 1 hour and 15 minutes, so 6:15.", ["75 = 60 + 15.", "5:00 + 1 hour = 6:00.", "+ 15 = 6:15.", "Circle False."],
          "Frame: “Tiny is wrong because 60 minutes make 1 hour.”", "Show 75 minutes on a clock: once around and 15 more.", "Agreeing with 5:75. Response: “Can a clock show 75 minutes?”",
          tools=[CK("5:00", "6:15")]),
    ],
    "youdo": [
        N("In this problem we find an end time.", "9:15 + 30 minutes = 9:45.", ["Start at 9:15.", "Count on 30.", "Write 9:45."],
          "Frame: “The end time is 9:45 a.m.”", "Move the minute hand.", "Writing 9:30. Response: “Count on 30, not to 30.”", tell="“Count on from the start time.”",
          tools=[CK("9:15", "9:45")]),
        N("In this problem we draw the hands.", "3:10 + 20 minutes = 3:30: the long hand on 6, the short hand half way past 3.",
          ["Count on 20: 3:30.", "Long hand on 6.", "Short hand half way between 3 and 4."],
          "Frame: “The end time is 3:30.”", "Move the hands on a real clock first.", "Short hand on 4. Response: “It is still the 3 o’clock hour.”",
          tell="“The short hand moves a little too.”", tools=[CK("3:10", "3:30")]),
        N("In this problem we choose the end time.", "12:00 + 40 minutes = 12:40.", ["Read the 4 times.", "Count on 40.", "Circle b."],
          "Frame: “Lunch ends at 12:40.”", "Cover the times that are too far.", "Circling 1:40. Response: “Is 40 minutes more than 1 hour?”",
          tell="“Read all 4 times first.”", tools=[CK("12:00", "12:40")]),
        N("In this problem we cross the o’clock.", "1:30 to 2:00 is 30; 45 − 30 = 15 more: 2:15.", ["Jump to 2:00: 30.", "15 left.", "Jump 15: 2:15."],
          "Frame: “Science ends at 2:15 p.m.”", "Fill the jump boxes first.", "Writing 1:75. Response: “Jump to the o’clock.”",
          tell="“Jump to the o’clock first.”", tools=[CK("1:30", "2:15")]),
        N("In this problem we draw the hands across the hour.", "10:50 to 11:00 is 10; 35 − 10 = 25 more: 11:25.",
          ["Jump to 11:00: 10.", "35 − 10 = 25.", "Count on 25: 11:25.", "Draw the hands."],
          "Frame: “The time is 11:25.”", "Use a clock with movable hands.", "Writing 10:85. Response: “Jump to the o’clock.”",
          tell="“Find the o’clock first.”", tools=[CK("10:50", "11:25")]),
        N("In this problem we find a start time.", "We know the end, so count back 30 minutes from 10:50: 10:20.", ["Start at 10:50.", "Count back 30.", "Write 10:20."],
          "Frame: “Math starts at 10:20 a.m.”", "Turn the hands backward.", "Writing 11:20. Response: “Count back, not on.”",
          tell="“We know the end. Count back.”", tools=[CK("10:20", "10:50")]),
        N("In this problem we count back 2 steps.", "Back 1 hour from 7:10 is 6:10; back 10 minutes is 6:00.", ["Back 1 hour: 6:10.", "Back 10 minutes: 6:00.", "Write 6:00 a.m."],
          "Frame: “Ali starts at 6:00 a.m.”", "Draw a time line on the grid.", "Counting on to 8:20. Response: “He gets there at 7:10. Go back.”",
          tell="“Do step 1, then step 2.”", reveals="Counts back hours and minutes. Skip if overloaded.", tools=[CK("6:00", "7:10"), GR]),
        N("In this problem we check Omar’s idea.", "75 minutes = 1 hour and 15 minutes; 5:00 + 1 hour 15 = 6:15, so Omar is right.",
          ["75 = 60 + 15.", "5:00 + 1 hour = 6:00.", "+ 15 = 6:15.", "Circle Yes."],
          "Frame: “Omar is right because 75 minutes is 1 hour and 15 minutes.”", "Show it on a clock.", "Circling No (5:75). Response: “60 minutes make 1 hour.”",
          tell="“Change the minutes to hours and minutes.”", tools=[CK("5:00", "6:15"), HM]),
    ],
    "exit": [
        N("In this problem we count on across the hour.", "3:40 to 4:00 is 20; 25 more: 4:25.", ["Jump to 4:00.", "Jump the rest.", "Write the time."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 3:85. Note it.", reveals="Counts on across the hour."),
        N("In this problem we count back.", "8:45 back 1 hour is 7:45; back 30 minutes is 7:15.", ["Back 1 hour.", "Back 30 minutes.", "Write 7:15."],
          "Read the question aloud.", "Read aloud.", "Counting on (10:15). Note it.", reveals="Counts back to a start time."),
    ],
})
finish(L)
