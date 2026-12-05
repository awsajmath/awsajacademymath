"""Grade 3 · Convert between analogue and digital times (title as on the site; lesson text uses US "analog").
Sources: WRM Y4 Summer Block 3 (Time) Step 3 teaching slides and its Guide D teaching guide (Curriculum Hub).
An analog clock shows 12 hours, so each time happens twice a day: read the hour hand, count the minute hand in 5s,
write h:mm and add a.m. or p.m.; "5 to 8" is 7:55; add minutes by jumping to the next o'clock on a time line.
No 24-hour clock yet. CCSS 3.MD.A.1 (test: elapsed time across the hour, draw the hands for a digital time).
Test formats: 4-option multiple choice, True / False, "Explain why". Simplified for Grade 3 (SPED / ELL).
Pictures are our own. Year build yb56."""
from defs._yb56 import (N, attach, finish_warm, guide, gd, big, fr, choices, TF, wq, Wm, calc, mc, clock, dclock, tline,
                        hstack, tools_clock as CL)
from defs._yb47 import sky

AP = choices(["a.m.", "p.m."])
NL = lambda jumps: {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "none", "jumps": jumps}

WARM4 = [
    calc("8 × 6 =", "48", "Multiply", "fluency"),
    Wm(wq("Write the days in 2 weeks.", None, "{B} days"), "14", "How many days are in 2 weeks?", "Time", "last week"),
    Wm(wq("Find the total.", None, "250 dh + 125 dh = {B} dh"), "375", "250 dh + 125 dh = ___ dh", "Money", "last month"),
    dict(q='<p class="big">706 − 348 =</p>', a="358", slide="706 − 348 = ___", strand="Subtract 3-digit numbers", when="last term", calc=True),
]

L = dict(
    id="G3_Convert_between_analogue_and_digital_times", warm_h=30, check_h=46,
    tools=["clock", "numberline", "grid"],
    grade="Grade 3",
    title="Convert between analogue and digital times",
    ican="I can read an analog clock and write the digital time with a.m. or p.m.",
    ccss="3.MD.A.1",
    wrm="WRM Year 4 · Summer Block 3 · Step 3",
    prereq=[
        dict(q=wq("Write the time.", clock(2, 25, r=96), "{B}"), a="2:25", slide="What time does the clock show?"),
        dict(q="You eat lunch. Circle a.m. or p.m." + AP, a="p.m.", slide="Lunch: a.m. or p.m.?"),
        dict(q=wq("The minute hand points to 3. Count the minutes.") + fr("{B} min"), a="15", slide="The minute hand points to 3: how many minutes past?"),
    ],
    intro=dict(
        vocab=[("analog clock", "a clock with hands"), ("digital clock", "a clock with only numbers"),
               ("a.m. / p.m.", "before 12 noon / after 12 noon")],
        svg=hstack(clock(5, 10, r=100), dclock("5:10"), gap=40),
        rule="Read the hour hand. Count the minute hand in 5s. Write hour : minutes. Add a.m. or p.m.",
        stem="It is ___ minutes past ___. That is ___:___ a.m. (or p.m.).",
    ),
    ido=[
        dict(prompt="It is morning. Write the digital time.", svg=hstack(clock(6, 10, r=110), sky("day"), gap=30), work=fr("{B} a.m."), a="6:10 a.m.",
             notes="The hour hand is just past 6. The minute hand is on 2: 5, 10, so 10 minutes past. Morning: a.m."),
        dict(prompt="It is evening. Write the digital time.", svg=hstack(clock(7, 55, r=110), sky("night"), gap=30), work=fr("{B} p.m."), a="7:55 p.m.",
             notes="5 minutes to 8 is 55 minutes past 7. The hour hand is nearly at 8 but not there yet: 7:55."),
        dict(wide=True, prompt="It is 1:40 p.m. Find the time 35 minutes later.",
             svg=tline([(0, "1:40"), (.57, "2:00"), (1, "")], [(0, 1, "+20 min"), (1, 2, "+15 min")]),
             work=fr("35 minutes later it is {B} p.m."), a="2:15 p.m.", notes="Jump to 2:00 first: 20 minutes. 35 − 20 = 15 more: 2:15 p.m."),
    ],
    wedo=[
        dict(prompt="It is night. Write the digital time.", svg=clock(11, 40, r=110), work=fr("{B} p.m."), a="11:40 p.m."),
        dict(prompt="Tiny says: “The clock shows 5:03.” Circle True or False.", svg=clock(5, 15, r=110), work=TF,
             a="False. The minute hand on 3 is 15 minutes past: 5:15."),
        dict(wide=True, prompt="Draw the hands. Show 10:40.", svg=hstack(dclock("10:40"), clock(None, r=110, write=True), gap=30), work="",
             a="Minute hand on 8. Hour hand between 10 and 11, nearer 11."),
        dict(prompt="Aisha starts reading at 9:40 a.m. Aisha reads for 70 minutes. Find the end time.", svg=None, work=True, multistep=True,
             a="9:40 + 20 minutes = 10:00. 70 − 20 = 50. 10:00 + 50 minutes = 10:50 a.m."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the digital time.", svg=clock(3, 20, r=110), work=fr("{B}"), a="3:20"),
        dict(stars=1, prompt="It is morning. Write the digital time.", svg=clock(8, 45, r=110), work=fr("{B} a.m."), a="8:45 a.m."),
        dict(stars=1, wide=True, prompt="Draw the hands. Show 4:30.", svg=hstack(dclock("4:30"), clock(None, r=110, write=True), gap=30), work="",
             a="Minute hand on 6. Hour hand halfway between 4 and 5."),
        dict(stars=2, prompt="Circle the digital time for 20 minutes to 3.", svg=None, work=mc(["3:20", "2:40", "3:40", "2:20"]), a="b) 2:40"),
        dict(stars=2, prompt="Write the digital time for quarter past 9 in the evening.", svg=None, work=fr("{B} p.m."), a="9:15 p.m."),
        dict(stars=2, prompt="It is just after midnight. Write the digital time.", svg=clock(12, 5, r=110), work=fr("{B} a.m."), a="12:05 a.m."),
        dict(stars=3, prompt="A bus leaves at 2:50 p.m. The trip takes 25 minutes. Find the time it arrives.", svg=None, work=True, multistep=True,
             a="2:50 + 10 minutes = 3:00. 25 − 10 = 15. 3:00 + 15 minutes = 3:15 p.m."),
        dict(stars=3, prompt="A clock shows 7:00. Explain why we write a.m. or p.m.", svg=None,
             work=fr("7:00 happens {B} times a day.") + fr("7:00 a.m. is in the {B}."), a="2; morning (7:00 p.m. is in the evening)"),
    ],
    exit=[
        dict(wide=True, prompt="It is evening. Write the digital time.", svg=clock(5, 15, r=100), work=fr("{B} p.m."), a="5:15 p.m."),
        dict(wide=True, prompt="Circle the digital time for 5 minutes to 8.", svg=None, work=choices(["8:05", "7:55"]), a="7:55"),
    ],
)
L["student_intro"] = "In this lesson we will read a clock with hands. We will write the same time on a digital clock."
finish_warm(L, WARM4, "Give a calendar for box 2, QR notes and coins for box 3 and grid paper for boxes 1 and 4.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 3 · Step 3 · Convert between analogue and digital times"
L["guide_url"] = "https://drive.google.com/file/d/1s2J0Ec8UbbxuG2klUr_UE4bdJoy2ehVV/view"
L["guide"] = guide(
    one="An analog clock shows only 12 hours, so each time happens twice a day; read the hour hand, count the minute hand in 5s, then write the digital time with a.m. or p.m.: “It is 10 minutes past 6. That is 6:10 a.m.”",
    dnm="The minute hand on 3 means 15 minutes past, not 3. “5 to 8” is 7:55, not 8:05. Always add a.m. or p.m.",
    model="A geared clock beside a digital display card; a time line that jumps to the next o'clock for minutes added.",
    avoid="The 24-hour clock (next step). Reading the minute hand as the number it points to. Dropping a.m. or p.m.",
    strands=["multiply (fluency)", "time (last week)", "money (last month)", "subtract 3-digit numbers (last term)"],
    checks=["Reads 2:25 on a clock.", "Lunch is p.m.", "The minute hand on 3 is 15 minutes."],
    gate="if students read the minute hand as the number it points to, count around the clock in 5s together before any converting.",
    vocab=[("analog clock", "a clock with hands"), ("digital clock", "a clock with only numbers"), ("a.m. / p.m.", "before 12 noon / after 12 noon")],
    words=["“Is it morning or afternoon? So a.m. or p.m.?”", "“The minute hand points to 3: count in 5s. How many minutes?”",
           "“Which hour has the hour hand just passed?”", "“Show me the same time on the digital clock.”"],
    routine="Decide a.m. or p.m., read the hour hand, count the minutes in 5s, write h:mm, add the label.",
    route=["A time happens twice a day: a.m. or p.m.?", "Read the hour hand: the last number it passed.", "Count the minute hand in 5s.",
           "Write hour : minutes on the digital display.", "Add a.m. or p.m.", "Add minutes: jump to the next o'clock on a time line."],
    ido_watch=["<b>Writes 6:02:</b> “The minute hand on 2 is 2 fives: 10 minutes.”",
               "<b>Writes 8:55 for 5 to 8:</b> “The hour hand has not reached 8. It is still 7 o'clock and 55 minutes.”"],
    talk="Partner A points to the hour hand, partner B counts the minutes in 5s; together they say “That is ___:___ a.m.”",
    wedo_watch=["<b>Agrees with Tiny (5:03):</b> “Count in 5s to the 3: 5, 10, 15.”",
                "<b>Writes 9:110 or 9:60s:</b> “60 minutes make the next hour. Jump to 10:00 first.”"],
    stuck="Give the a.m. or p.m. first; forced choice “past or to?”; count the minute hand in 5s with a finger on a geared clock.",
    indep="Check every student's first ★ problem within 2 minutes. Geared clocks on desks. Read each question aloud.",
    skip="Protect: read an analog clock and write the digital time with a.m. or p.m. Leave the added minutes (★★★) until reading is secure.",
    exits=["5:15 p.m.: reads the minute hand in 5s and adds p.m.", "5 to 8 is 7:55: converts a “to” time."],
    show="“A clock shows 7:00. What could the time be?” (7:00 a.m. in the morning or 7:00 p.m. in the evening.)",
    stems="“It is ___ minutes past ___. That is ___:___ a.m. / p.m.” “The minute hand on 3 means 15 minutes past, not 3.”",
    support="Geared clocks, digital display cards, a day time line (a.m. half, p.m. half), a 5s strip around the clock.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: analog clock, digital clock, a.m. and p.m.",
                      point="The 2 clocks show the same time in 2 ways: the hands show 5:10, the digital clock writes 5:10; the hour hand goes around twice a day, so we add a.m. or p.m.",
                      ell="Point to the hands: “analog”. Point to the numbers: “digital”. Students echo and point.",
                      student="“The analog clock shows 5:10. The digital clock shows 5:10.” Rehearse: choral, partner, on your own.",
                      tier2="Set a geared clock to 5:10 and lay a digital card beside it; students match 3 more pairs.",
                      watch="Students who say the clocks show different times. Response: “Read the hands. Then read the numbers. Same time?”")

attach(L, {
    "prereq": [
        N("In this problem we read a clock.", "The hour hand is past 2; the minute hand on 5 is 25 minutes past.", ["Read the hour hand.", "Count in 5s to the long hand.", "Write 2:25."],
          "Frame: “The time is 2:25.”", "Count in 5s with a finger.", "Writing 5:10. Response: “The short hand shows the hour.”", tools=[CL("2:25")]),
        N("In this problem we choose a.m. or p.m.", "Lunch is after 12 noon, so p.m.", ["Think: when is lunch?", "After noon: circle p.m."], "Frame: “Lunch is after noon, so p.m.”",
          "Point to the p.m. half of a day time line.", "Circling a.m. Response: “Is lunch before or after 12 noon?”"),
        N("In this problem we count minutes.", "Each number on the clock is 5 minutes: the 3 is 5, 10, 15.", ["Count in 5s: 5, 10, 15.", "Write 15."], "Frame: “The 3 is 15 minutes past.”",
          "Count the numbers with a finger in 5s.", "Writing 3. Response: “Count in 5s to the 3.”", tools=[CL("4:15")]),
    ],
    "ido": [
        N("In this problem we write a morning time.", "The hour hand is just past 6; the minute hand on 2 is 10 minutes; the sun shows morning, so a.m.", ["Read the hour: 6.", "Count in 5s: 10.", "Write 6:10 a.m."],
          "Frame: “It is 10 minutes past 6. That is 6:10 a.m.”", "Point to the hour hand, then the minute hand, then say the time.", "Writing 2:30. Response: “Which hand is short?”",
          say="“Which hour has the hour hand just passed?”", tools=[CL("6:10")]),
        N("In this problem we write a “to” time.", "5 to 8 is 55 minutes past 7: the hour hand has not reached 8.", ["The hour hand is before 8: the hour is 7.", "Count in 5s to the long hand: 55.", "Write 7:55 p.m."],
          "Frame: “5 minutes to 8 is 7:55.”", "Count back 5 from 60 on the clock: 55.", "Writing 8:05. Response: “Has the hour hand reached 8 yet?”", tools=[CL("7:55")]),
        N("In this problem we add minutes.", "Jump to the next o'clock first (20 minutes to 2:00), then 15 more: 2:15 p.m.", ["1:40 to 2:00 is 20 minutes.", "35 − 20 = 15.", "2:00 + 15 minutes = 2:15 p.m."],
          "Frame: “First I jump to ___ o'clock. Then I add ___ more.”", "Use the time line; move a geared clock.", "Writing 1:75. Response: “60 minutes make the next hour.”",
          student="“1:40 and 35 minutes is 2:15.”", tools=[CL("1:40", "2:15"), NL([[0, 20, "+20"], [20, 35, "+15"]])]),
    ],
    "wedo": [
        N("In this problem it is night.", "The hour hand is past 11; the minute hand on 8 is 40 minutes; night before midnight is p.m.", ["Read the hour: 11.", "Count in 5s: 40.", "Write 11:40 p.m."],
          "Frame: “That is 11:40 p.m.”", "Forced choice: “Is it before or after 12 noon?”", "Writing 8:55. Response: “Which hand is the hour hand?”", tools=[CL("11:40")]),
        N("In this problem we check Tiny.", "Tiny read the number the minute hand points to: the 3 means 15 minutes.", ["Count in 5s to the 3: 15.", "The time is 5:15.", "Circle False."],
          "Frame: “The minute hand on 3 is 15 minutes past.”", "Count the 5s with a finger.", "Circling True. Response: “Count in 5s, not 1s.”", tools=[CL("5:15")]),
        N("In this problem we draw the hands.", "40 minutes: the minute hand on 8; the hour hand has moved most of the way from 10 to 11.", ["Count in 5s to 40: the 8.", "Draw the long hand to 8.", "Draw the short hand between 10 and 11."],
          "Frame: “The minute hand is on 8. The hour hand is between 10 and 11.”", "Use a geared clock first, then draw.", "Hour hand on 10 exactly. Response: “40 minutes have passed, so it moved on.”",
          tools=[CL("10:40")]),
        N("In this problem we find an end time.", "Jump to 10:00 (20 minutes), then 50 more: 10:50 a.m.", ["9:40 + 20 minutes = 10:00.", "70 − 20 = 50.", "10:00 + 50 minutes = 10:50 a.m."],
          "Frame: “First I jump to 10:00. Then I add 50 more.”", "Draw the time line on the grid.", "Writing 9:110. Response: “Jump to the o'clock first.”",
          tools=[CL("9:40", "10:50"), NL([[0, 20, "+20"], [20, 70, "+50"]])]),
    ],
    "youdo": [
        N("In this problem we read a clock.", "The hour hand is past 3; the minute hand on 4 is 20 minutes.", ["Read the hour.", "Count in 5s.", "Write 3:20."], "Frame: “The time is 3:20.”",
          "Count in 5s with a finger.", "Writing 4:15. Response: “The short hand shows the hour.”", tell="“Short hand first. Then count in 5s.”", tools=[CL("3:20")]),
        N("In this problem we read a morning time.", "The minute hand on 9 is 45 minutes; the hour hand is near 9 but not there: 8:45 a.m.", ["The hour hand is before 9: 8.", "Count in 5s: 45.", "Write 8:45."],
          "Frame: “That is 8:45 a.m.”", "Count in 5s; show 9:00 on a geared clock to compare.", "Writing 9:45. Response: “Has the hour hand reached 9?”", tell="“Look out: the hour hand is nearly at 9.”", tools=[CL("8:45")]),
        N("In this problem we draw the hands.", "30 minutes: the minute hand on 6; the hour hand halfway from 4 to 5.", ["Count in 5s to 30: the 6.", "Draw the long hand.", "Draw the short hand halfway."],
          "Frame: “Half past 4 is 4:30.”", "Use a geared clock first.", "Hour hand on 6. Response: “The short hand shows the hour: near 4.”", tell="“Long hand for minutes. Short hand for the hour.”", tools=[CL("4:30")]),
        N("In this problem we change a “to” time.", "20 minutes to 3 is 40 minutes past 2: 2:40.", ["The hour is before 3: 2.", "60 − 20 = 40.", "Circle b."], "Frame: “20 minutes to 3 is 2:40.”",
          "Set a geared clock to 20 to 3 and read it.", "Circling 3:20. Response: “To 3 means before 3.”", tell="“To means before the hour.”", tools=[CL("2:40")]),
        N("In this problem we write a time from words.", "Quarter past is 15 minutes; evening is p.m.: 9:15 p.m.", ["Quarter past = 15.", "The hour is 9.", "Write 9:15 p.m."], "Frame: “Quarter past 9 is 9:15.”",
          "Show quarter past on a geared clock.", "Writing 9:25. Response: “A quarter of 60 minutes is 15.”", tell="“Quarter past means 15 minutes.”", tools=[CL("9:15")]),
        N("In this problem it is just after midnight.", "Just after 12 midnight is a.m.; the minute hand on 1 is 5 minutes: 12:05 a.m.", ["The hour is 12.", "Count: 5 minutes.", "Write 12:05."],
          "Frame: “Just after midnight is a.m.”", "Point to 12 midnight on the day time line.", "Writing 1:00. Response: “The hour hand is just past 12.”", tell="“After midnight the day starts: a.m.”", tools=[CL("12:05")]),
        N("In this problem we find an arrival time.", "Jump to 3:00 (10 minutes), then 15 more: 3:15 p.m.", ["2:50 + 10 minutes = 3:00.", "25 − 10 = 15.", "3:00 + 15 = 3:15 p.m."],
          "Frame: “First I jump to 3:00. Then I add 15 more.”", "Draw a time line on the grid.", "Writing 2:75. Response: “60 minutes make the next hour.”",
          tell="“Jump to the o'clock first.”", reveals="Elapsed time across the hour. Skip if overloaded.", tools=[CL("2:50", "3:15"), NL([[0, 10, "+10"], [10, 25, "+15"]])]),
        N("In this problem we explain a.m. and p.m.", "The hour hand goes around 2 times a day, so 7:00 happens twice: a.m. in the morning, p.m. in the evening.", ["7:00 happens 2 times.", "a.m. is the morning one.", "Write the words."],
          "Frame: “7:00 happens 2 times a day.”", "Walk the hour hand around twice on a day time line.", "Writing 1. Response: “Is 7:00 in the morning and the evening?”",
          tell="“Think: morning and evening.”", reveals="Explains why a.m. and p.m. are needed. Skip if overloaded."),
    ],
    "exit": [
        N("In this problem we read an evening time.", "The minute hand on 3 is 15 minutes; evening: 5:15 p.m.", ["Read the hour.", "Count in 5s."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 5:03. Note it.", reveals="Reads the minute hand in 5s."),
        N("In this problem we change a “to” time.", "5 to 8 is 55 minutes past 7: 7:55.", ["The hour is before 8."], "Read the question aloud.", "Read aloud.", "Circling 8:05. Note it.",
          reveals="Converts a “to” time."),
    ],
})

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wadd, wsub, CLK, NL, MON  # noqa: E402


def rd(h, m, part=None):
    """support card: read an analogue clock as a digital time."""
    t = f"{h}:{m:02d}"
    tail = f" It is {'morning: a.m.' if part == 'am' else 'afternoon or evening: p.m.'}" if part else ""
    return S([f"Set a real clock to {t}.", f"Hour hand first: it has just passed {h}. Write {h}.", f"Count the minute hand in 5s from 12: {m} minutes. Write :{m:02d}.{tail}"],
             ["Draw the clock face. Write 5, 10, 15 … 55 round the outside.", f"Read the hour, then the minutes: {t}."],
             "“Hour first. Then count the minutes past in 5s.”", [CLK(t)])


def later(start, add, end, part="p.m."):
    sh, sm = map(int, start.split(":"))
    to_hour = 60 - sm
    return S([f"Set a clock to {start}.", f"Move the minute hand to the next o'clock: {to_hour} minutes.", f"Move on the rest: {add - to_hour} minutes. It is {end} {part}."],
             [f"Draw a number line from {start} to {end}.", f"Jump {to_hour} to the o'clock, then {add - to_hour} more."],
             "“Jump to the o'clock first.”", [CLK(start, end), NL(0, 60 if add <= 60 else 80, 5, labels="none", jumps=[[0, to_hour, f"+{to_hour}"], [to_hour, add, f"+{add - to_hour}"]])])


def draw(h, m, where):
    return S([f"Set a real clock to {h}:{m:02d}.", f"Minute hand: count in 5s to {m}. It points to {m // 5}.", f"Hour hand: {where}."],
             ["Draw a short hand and a long hand on the blank clock.", "Check: the long hand is the minutes."], "“Long hand for minutes. Short hand for the hour.”", [CLK(f"{h}:{m:02d}")])


done(L, warm=[
    wmul(8, 6),
    W("In this box we find the days in 2 weeks.", ["1 week has 7 days.", "2 weeks is 7 + 7.", "14 days."],
      "1 week = 7 days.", "Frame: “2 weeks is ___ days.”", "Count the days on a calendar, 2 rows of 7.",
      "Writing 2 or 9. Response: “How many days in 1 week? Count 2 weeks.”", [{"k": "calendar", "days": 30, "start": 0, "highlight": list(range(1, 15))}],
      S(["Lay out 2 rows of 7 cubes: one row for each week.", "Count all the cubes: 14."], ["Draw 2 calendar rows of 7 boxes.", "Count the boxes: 14."],
        "“1 week is 7 days. 2 weeks is 14 days.”", [{"k": "calendar", "days": 30, "start": 0, "highlight": list(range(1, 15))}])),
    wadd(250, 125, "dh"),
    wsub(706, 348),
], sup={
    "prereq": [
        rd(2, 25),
        S(["Show a picture of lunch at school.", "a.m. is from midnight to noon. Lunch is after noon: p.m."], ["Draw a day line: midnight, noon, midnight.", "Put lunch after noon."], "“Before noon is a.m. After noon is p.m.”", [CLK("12:30")]),
        S(["Put the minute hand of a real clock on 3.", "Count in 5s from 12: 5, 10, 15."], ["Draw a clock. Write 5, 10, 15 by 1, 2, 3.", "The hand on 3 is 15 minutes past."], "“Count in 5s to the minute hand.”", [CLK("4:15")]),
    ],
    "ido": [rd(6, 10, "am"), rd(7, 55, "pm"), later("1:40", 35, "2:15")],
    "wedo": [
        rd(11, 40, "pm"),
        S(["Set a clock to 5:15. Point to the minute hand on 3.", "Count in 5s: 5, 10, 15. It is 15 minutes past, not 3."], ["Draw the clock. Write 15 by the 3.", "Write 5:15."], "“The 3 on the clock means 15 minutes.”", [CLK("5:15")]),
        draw(10, 40, "between 10 and 11, nearer 11"),
        later("9:40", 70, "10:50", "a.m."),
    ],
    "youdo": [
        rd(3, 20), rd(8, 45, "am"), draw(4, 30, "halfway between 4 and 5"),
        S(["Set a clock to 3:00. Move the minute hand back 20 minutes, to 8.", "The hour hand is before 3: it is 2:40."], ["Draw a clock. Shade 20 minutes back from 12.", "40 minutes past 2 is 2:40."],
          "“20 minutes to 3 is 40 minutes past 2.”", [CLK("2:40")]),
        S(["Set a clock: minute hand on 3, hour hand just past 9.", "Quarter past is 15 minutes. Evening is p.m."], ["Draw a clock. Shade one quarter after 12.", "Write 9:15 p.m."], "“Quarter past 9 is 9:15.”", [CLK("9:15")]),
        S(["Set a clock to 12:05.", "Midnight is 12:00 a.m. 5 minutes later is 12:05 a.m."], ["Draw a day line. Mark midnight at the start.", "Just after midnight is a.m."], "“Just after midnight is still a.m.”", [CLK("12:05")]),
        later("2:50", 25, "3:15"),
        S(["Show 7:00 on a clock with a morning picture and an evening picture.", "The clock looks the same both times."], ["Draw a day line: 7 a.m. near the start, 7 p.m. near the end.", "The hands are the same at both."],
          "“The clock does not show morning or evening. a.m. and p.m. do.”", [CLK("7:00")]),
    ],
    "exit": [
        rd(5, 15, "pm"),
        S(["Set a clock to 8:00. Move the minute hand back 5 minutes, to 11.", "The hour hand is just before 8: 7:55."], ["Draw a clock. Shade 5 minutes back from 12.", "55 minutes past 7 is 7:55."],
          "“5 to 8 is 55 minutes past 7.”", [CLK("7:55")]),
    ],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 8, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6, "ask": [8]}, {"k": "multchart", "col": 6, "hit": [8, 6]}],
        [{"k": "calendar", "days": 30, "start": 0, "highlight": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "weeks"}, "bottom": {"from": 0, "to": 28, "step": 7, "label": "days"}}],
        [{"k": "base10", "a": 250, "b": 125, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "op": "+", "a": 250, "b": 125, "mode": "steps"}, {"k": "pvchart", "digits": 375}],
        [{"k": "base10", "a": 706, "b": 348, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": 706, "b": 348, "mode": "steps"}, {"k": "pvchart", "digits": 706}],
    ],
    "prereq": [
        [{"k": "clock", "time": "2:25"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 25, "show": "?", "answer": 25}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [5]}],
        [{"k": "clock", "time": "12:30"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 30, "show": "?", "answer": 30}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [6]}],
        [{"k": "clock", "time": "4:15"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 15, "show": "?", "answer": 15}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [3]}],
    ],
    "ido": [
        [{"k": "clock", "time": "6:10"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 10, "show": "?", "answer": 10}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [2]}],
        [{"k": "clock", "time": "7:55"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 55, "show": "?", "answer": 55}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5}],
        [{"k": "clock", "time": "1:40", "to": "2:15"}, {"k": "timeline", "start": "1:40", "end": "2:15", "ticks": 5, "clock": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "none", "jumps": [[0, 20, "+20"], [20, 35, "+15"]]}],
    ],
    "wedo": [
        [{"k": "clock", "time": "11:40"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 40, "show": "?", "answer": 40}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [8]}],
        [{"k": "clock", "time": "5:15"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 15, "show": "?", "answer": 15}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [3]}],
        [{"k": "clock", "time": "10:40"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 40, "show": "?", "answer": 40}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [8]}],
        [{"k": "clock", "time": "9:40", "to": "10:50"}, {"k": "timeline", "start": "9:40", "end": "10:50", "ticks": 5, "clock": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "none", "jumps": [[0, 20, "+20"], [20, 70, "+50"]]}],
    ],
    "youdo": [
        [{"k": "clock", "time": "3:20"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 20, "show": "?", "answer": 20}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [4]}],
        [{"k": "clock", "time": "8:45"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 45, "show": "?", "answer": 45}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [9]}],
        [{"k": "clock", "time": "4:30"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 30, "show": "?", "answer": 30}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [6]}],
        [{"k": "clock", "time": "2:40"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 40, "show": "?", "answer": 40}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [8]}],
        [{"k": "clock", "time": "9:15"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 15, "show": "?", "answer": 15}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [3]}],
        [{"k": "clock", "time": "12:05"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 5, "show": "?", "answer": 5}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [1]}],
        [{"k": "clock", "time": "2:50", "to": "3:15"}, {"k": "timeline", "start": "2:50", "end": "3:15", "ticks": 5, "clock": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "none", "jumps": [[0, 10, "+10"], [10, 25, "+15"]]}],
        [{"k": "clock", "time": "7:00"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 0, "show": "?", "answer": 0}], "label": "Minutes past the hour"}],
    ],
    "exit": [
        [{"k": "clock", "time": "5:15"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 15, "show": "?", "answer": 15}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [3]}],
        [{"k": "clock", "time": "7:55"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 55, "show": "?", "answer": 55}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 6, "showTotal": True}, {"k": "array", "rows": 8, "cols": 6, "showTotal": True}),
        ({"k": "calendar", "days": 30, "start": 0, "highlight": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "weeks"}, "bottom": {"from": 0, "to": 28, "step": 7, "label": "days"}}),
        ({"k": "base10", "a": 250, "b": 125, "op": "+", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 375}),
        ({"k": "base10", "a": 706, "b": 348, "op": "-", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 706}),
    ],
    "prereq": [
        ({"k": "clock", "time": "2:25"}, {"k": "clock", "time": "2:25"}),
        ({"k": "clock", "time": "12:30"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 30, "show": "?", "answer": 30}], "label": "Minutes past the hour"}),
        ({"k": "clock", "time": "4:15"}, {"k": "clock", "time": "4:15"}),
    ],
    "ido": [
        ({"k": "clock", "time": "6:10"}, {"k": "clock", "time": "6:10"}),
        ({"k": "clock", "time": "7:55"}, {"k": "clock", "time": "7:55"}),
        ({"k": "clock", "time": "1:40", "to": "2:15"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "none", "jumps": [[0, 20, "+20"], [20, 35, "+15"]]}),
    ],
    "wedo": [
        ({"k": "clock", "time": "11:40"}, {"k": "clock", "time": "11:40"}),
        ({"k": "clock", "time": "5:15"}, {"k": "clock", "time": "5:15"}),
        ({"k": "clock", "time": "10:40"}, {"k": "clock", "time": "10:40"}),
        ({"k": "clock", "time": "9:40", "to": "10:50"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "none", "jumps": [[0, 20, "+20"], [20, 70, "+50"]]}),
    ],
    "youdo": [
        ({"k": "clock", "time": "3:20"}, {"k": "clock", "time": "3:20"}),
        ({"k": "clock", "time": "8:45"}, {"k": "clock", "time": "8:45"}),
        ({"k": "clock", "time": "4:30"}, {"k": "clock", "time": "4:30"}),
        ({"k": "clock", "time": "2:40"}, {"k": "clock", "time": "2:40"}),
        ({"k": "clock", "time": "9:15"}, {"k": "clock", "time": "9:15"}),
        ({"k": "clock", "time": "12:05"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 5, "show": "?", "answer": 5}], "label": "Minutes past the hour"}),
        ({"k": "clock", "time": "2:50", "to": "3:15"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "none", "jumps": [[0, 10, "+10"], [10, 25, "+15"]]}),
        ({"k": "clock", "time": "7:00"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 0, "show": "?", "answer": 0}], "label": "Minutes past the hour"}),
    ],
    "exit": [
        ({"k": "clock", "time": "5:15"}, {"k": "clock", "time": "5:15"}),
        ({"k": "clock", "time": "7:55"}, {"k": "clock", "time": "7:55"}),
    ],
})

# Picture fixes G3 (pattern 7): these pictures are read or counted on paper, so they print large (defs/_pic_size.py).
from defs._pic_size import enlarge as _enlarge  # noqa: E402
_enlarge(L, [('prereq', 1), ('youdo', 0), ('youdo', 5)], 46, 150)

# Picture fixes G3 (pattern 7, also the assessment items made from these problems): print large on paper.
from defs._pic_size import enlarge as _enlarge2  # noqa: E402
_enlarge2(L, [('youdo', 0)], 46, 150)

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
