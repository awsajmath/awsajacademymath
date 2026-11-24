"""Grade 2 · Solve problems with time (2.MD.C.7, 3.MD.A.1).
Sources: WRM Y3 Summer Block 3 (Time) Step 12 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Pictures redrawn: time number lines with jumps to the o'clock, a duration bar
model, plain clock faces and digital displays, word cards to order. CCSS test types added: draw the hands for a digital
time (MD test Q8, 10:40), elapsed time on a time line, 3-option multiple choice, true or false with "Explain why",
multi-step problems with their own grid. Bike hire in Qatari riyals. Year build yb53 (24 Nov)."""
from defs._yb53 import (gd, N, attach, finish_warm, guide, big, fr, pick, wq, Wm, calc, TF, choices, keep_amounts,
                        clk, blank, digital, clocks, tool, show_time, jline, tbar, ccards, mc, lines, vis)

MIN = fr("{B} minutes")
TIME = fr("{B}")


def tl(a, b):
    return {"k": "clock", "time": a, "to": b}


BAR = lambda w, parts: {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": parts, "unit": "minutes"}

WARM4 = [
    calc("7 × 5 =", "35", "Multiplication", "fluency"),
    Wm(wq("What time is it?", clk(4, 35, r=80), "{B}"), "4:35", "What time is it? (clock shows 4:35)", "Time", "last week"),
    calc("456 − 120 =", "336", "Subtraction", "last month"),
    Wm(big("Half of 30 = {B}"), "15", "Half of 30 = ___", "Fractions", "last term"),
]

L = dict(
    id="G2_Solve_problems_with_time", warm_h=30, check_h=46,
    tools=["clock", "numberline", "barmodel", "convert"],
    grade="Grade 2",
    title="Solve problems with time",
    ican="I can find a start time, an end time or a duration.",
    ccss="2.MD.C.7, 3.MD.A.1",
    wrm="WRM Year 3 · Summer Block 3 · Step 12",
    prereq=[
        dict(q=big("1 hour =") + big("{B} minutes"), a="60", slide="1 hour = ___ minutes"),
        dict(q=wq("What time is it?", clk(10, 20, r=80), "{B}"), a="10:20", slide="What time is it? (clock shows 10:20)"),
        dict(q=big("1 minute =") + big("{B} seconds"), a="60", slide="1 minute = ___ seconds"),
    ],
    intro=dict(
        vocab=[("duration", "how long something lasts"), ("start time", "when it begins"), ("end time", "when it finishes")],
        svg=jline([(0.02, "3:06"), (0.22, "3:10"), (0.78, "3:40"), (0.98, "3:45")],
                  [(0, 1, "+4"), (1, 2, "+30"), (2, 3, "+5")]),
        rule="Start at 3:06. Jump to 3:10: 4 minutes. Jump to 3:40: 30 minutes. Jump to 3:45: 5 minutes. 4 + 30 + 5 = 39 minutes.",
        stem="The start is ___. The end is ___. The duration is ___ minutes.",
    ),
    ido=[
        dict(prompt="Eva walks from 3:06 to 3:45. Find the duration.",
             svg=jline([(0.02, "3:06"), (0.22, "3:10"), (0.78, "3:40"), (0.98, "3:45")], [(0, 1, "+4"), (1, 2, "+30"), (2, 3, "+5")], w=440, fs=26),
             work=MIN, a="39 minutes", notes="Count on: 4 minutes to 3:10, 30 minutes to 3:40, 5 minutes to 3:45. 4 + 30 + 5 = 39."),
        dict(prompt="A film starts at 4:10. It lasts 70 minutes. Draw the hands to show the end time.",
             svg=clocks(clk(4, 10, r=80), blank(r=80), gap=60), work=fr("The film ends at {B}"), a="5:20",
             notes="70 minutes = 1 hour and 10 minutes. 4:10 + 1 hour = 5:10. + 10 minutes = 5:20."),
        dict(prompt="Order the times. Start with the shortest.", svg=ccards(["1 hour", "1 minute", "45 seconds", "quarter of|an hour"]),
             work=fr("{S}, {S}, {S}, {S}"), a="45 seconds, 1 minute, quarter of an hour, 1 hour",
             notes="45 seconds is less than 1 minute (60 seconds). A quarter of an hour is 15 minutes. 1 hour is 60 minutes."),
    ],
    wedo=[
        dict(prompt="Kim's music lesson starts at 12:25 p.m. It lasts 25 minutes. When does it end?",
             svg=jline([(0.05, "12:25"), (0.95, "")], [(0, 1, "+25")], w=460, fs=28), work=fr("{B} p.m."), a="12:50 p.m.",
             notes="Count on 25 minutes from 12:25: 5 to 12:30, then 20 more: 12:50."),
        dict(prompt="The PE lesson starts at 10:20 a.m. It ends at 10:55 a.m. How long is the PE lesson?",
             svg=clocks(digital(10, 20), digital(10, 55), gap=60), work=MIN, a="35 minutes",
             notes="Count on from 10:20: 10 to 10:30, 25 more to 10:55. 10 + 25 = 35 minutes."),
        dict(prompt="Sam starts his homework at 3:45. It takes 50 minutes. Then he watches TV until 5:15. How long does he watch TV?",
             svg=tbar([(5, "homework|50 minutes"), (4, "TV ?")], "3:45 to 5:15", w=340), work=MIN, a="40 minutes", multistep=True,
             notes="Step 1: 3:45 + 50 minutes = 4:35. Step 2: count on from 4:35 to 5:15: 25 to 5:00, 15 more. 40 minutes."),
        dict(prompt="The cake goes in the oven at this time. It bakes for 30 minutes. Draw the hands for the end time.",
             svg=clocks(clk(3, 20, r=80), blank(r=80), gap=60), work=fr("The cake comes out at {B}"), a="3:50",
             notes="The clock shows 3:20. 30 minutes later: the minute hand moves half way round, to 10. 3:50."),
    ],
    youdo=[
        dict(stars=1, prompt="Which has more hours? Circle it. Explain how you know.", work=fr(pick("a day", "a week")) + fr("because") + lines(1), a="a week. A week has 7 days of 24 hours each."),
        dict(stars=1, prompt="Draw the hands. Show 10:40.", svg=show_time(10, 40, r=90), a="Short hand between 10 and 11. Long hand on 8."),
        dict(stars=1, prompt="A game starts at 2:15. It lasts 30 minutes. When does it end?",
             svg=jline([(0.05, "2:15"), (0.95, "")], [(0, 1, "+30")], w=460, fs=28), work=TIME, a="2:45"),
        dict(stars=2, prompt="A TV show starts at 7:30 p.m. It lasts three-quarters of an hour. 1. Write the minutes. 2. Write the end time.",
             work=fr("{S} minutes") + fr("{B} p.m."), a="45 minutes; 8:15 p.m."),
        dict(stars=2, prompt="Which is longer? Circle the answer.", work=mc(["3 minutes", "150 seconds", "They are equal."]),
             a="a) 3 minutes (180 seconds)"),
        dict(stars=2, prompt="True or false? 1 hour and 10 minutes = 110 minutes. Explain why.",
             work=TF + fr("because") + lines(1), a="False. 1 hour is 60 minutes, so 60 + 10 = 70 minutes."),
        dict(stars=3, prompt="Annie watches a film from 3:30 p.m. The film lasts 90 minutes. Then she does homework until 6:00 p.m. How long is her homework?",
             work=MIN, a="60 minutes", multistep=True),
        dict(stars=3, prompt="Bike hire: the first hour costs QR 12. Each extra half hour costs QR 5. Ali hires a bike from 10:30 a.m. to 1:30 p.m. How much does he pay?",
             work=fr("QR {B}"), a="QR 32", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="A show starts at 7:30 p.m. It lasts three-quarters of an hour. When does it end?", work=fr("{B} p.m."), a="8:15 p.m."),
        dict(wide=True, prompt="How many minutes are there from 1:30 p.m. to 2:45 p.m.?", work=MIN, a="75 minutes"),
    ],
)
L["student_intro"] = "In this lesson we will find a start time, an end time or a duration. We count on in jumps."
finish_warm(L, WARM4, "Count in 5s for 7 × 5; use the clock tool for 4:35; use place value counters for 456 − 120; share 30 counters into 2 groups.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 3 · Step 12 · Solve problems with time"
L["guide_url"] = "https://drive.google.com/file/d/1aRWCPDBiENHsrZSXkZCAkCFlu67XyGOo/view"
L["guide"] = guide(
    one="A time problem has a start, a duration and an end; we find the missing one by counting on in jumps: “The start is ___. The end is ___. The duration is ___ minutes.”",
    dnm="an hour is 60 minutes, not 100. Jump to the next o'clock first, then on (11:40 + 35 minutes is 12:15, never 11:75).",
    model="A time number line with jumps (to the next 10 minutes or o'clock, then on) and a bar model: start, duration, end.",
    avoid="Subtracting times in columns like ordinary numbers. The 24-hour clock. Saying a month is always 4 weeks.",
    strands=["multiplication (fluency)", "time (last week)", "subtraction (last month)", "fractions (last term)"],
    checks=["1 hour = 60 minutes.", "The clock shows 10:20.", "1 minute = 60 seconds."],
    gate="if 60 minutes in an hour and 60 seconds in a minute are not automatic, run the TA pre-teach (units of time) first: every problem uses them.",
    vocab=[("duration", "how long something lasts"), ("start time", "when it begins"), ("end time", "when it finishes")],
    words=["“What is the start time? The end time? What do we find?”", "“Jump to the next o'clock first. Then how much more?”",
           "“How many minutes in 1 hour? So 70 minutes is 1 hour and ___ minutes.”", "“Show the start, the duration and the end on the bar.”"],
    routine="Read it, find the start and the end, draw the jumps on a time line, add the jumps, say the answer with the stem.",
    route=["Recall: 60 seconds = 1 minute, 60 minutes = 1 hour, 24 hours = 1 day, 7 days = 1 week.",
           "Start and end: count on to find the duration (Eva: 4 + 30 + 5 = 39 minutes).",
           "Start and duration: count on to find the end time (film: 4:10 + 70 minutes = 5:20).",
           "Change to the same unit to order durations.", "Only then: 2-step problems with a bar model (Sam: 40 minutes of TV)."],
    ido_watch=["<b>Writes 3:45 − 3:06 = 39 by columns and gets it right by luck, then 11:40 + 35 = 11:75:</b> “There are 60 minutes in an hour, not 100. Jump to the o'clock.”",
               "<b>Thinks 70 minutes is 1 hour and 70 minutes:</b> “Take 60 out: 1 hour and 10 minutes.”"],
    talk="Partner A says the start and the end. Partner B draws the jumps. Together: “The duration is ___ minutes.” Swap.",
    wedo_watch=["<b>Gives the end of step 1 (4:35) as the answer:</b> “Read the question again. What do we find?”",
                "<b>Moves the hour hand only:</b> “30 minutes: the long hand goes half way round.”"],
    stuck="Use the clock tool: move the minute hand in 5-minute jumps and count. Try simpler numbers first (3:00 to 3:40).",
    indep="Check every student's first ★ problem within 2 minutes. Keep clocks and blank time lines on the tables. Read each question aloud.",
    skip="Protect: find a duration and an end time by counting on. Leave the bike hire (★★★) until 1-step problems are secure.",
    exits=["8:15 p.m.: adds three-quarters of an hour (45 minutes) across the o'clock.", "75 minutes: counts on in jumps across the hour."],
    show="Show 11:40 + 35 minutes = 11:75. “Is this right? Why not?” (Jump 20 to 12:00, then 15: 12:15.)",
    stems="“The start is ___. The end is ___.” “The duration is ___ minutes.” “I count on ___ to the o'clock, then ___ more.”",
    support="Clocks with gears, blank time lines, a units of time card (60, 60, 24, 7).",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: duration, start time, end time.",
                      point="A duration is the gap between the start and the end. We count on in jumps: first to the next 10 minutes or o'clock, then on. Adding the jumps gives the duration.",
                      ell="Point to the start: “start time”. Point to the end: “end time”. Sweep along the jumps: “duration”. Students echo.",
                      student="“The start is 3:06. The end is 3:45. The duration is 39 minutes.” Choral, partner, alone.",
                      tier2="Move the hands of a clock from 3:06 to 3:45 and count the jumps aloud.")

attach(L, {
    "prereq": [
        N("In this problem we remember the minutes in an hour.", "The long hand goes all the way round in 1 hour: 60 minutes.",
          ["Count round the clock in 5s.", "12 jumps of 5.", "60 minutes."], "Frame: “1 hour = 60 minutes.”",
          "Count the 5s on a clock with a finger.", "Writing 100. Response: “Count the 5s round the clock.”", tools=[tool(1, 0)]),
        N("In this problem we read the clock.", "The short hand is just past 10. The long hand on 4 means 20 minutes.",
          ["Hour: just past 10.", "Minutes: count 5s to the 4: 20.", "10:20."], "Frame: “It is ___.”",
          "Point to each hand. Count the 5s.", "Writing 4:10 (hands swapped). Response: “The short hand shows the hour.”", tools=[tool(10, 20)]),
        N("In this problem we remember the seconds in a minute.", "A minute has 60 seconds, like an hour has 60 minutes.",
          ["Watch the second hand go round.", "60 seconds.", "Write 60."], "Frame: “1 minute = 60 seconds.”",
          "Use the timer for 1 minute.", "Writing 100. Response: “Watch the timer: 60.”", stuck="Gate: if this is not secure, run the TA pre-teach first.",
          tools=[{"k": "convert", "pair": "min-s", "rows": [1, 2, 3]}]),
    ],
    "ido": [
        N("In this problem Eva walks to school.", "Count on in jumps: to the next 10 minutes, to the last 10, then the ones. The jumps add up to the duration.",
          ["Start at 3:06.", "+4 to 3:10.", "+30 to 3:40.", "+5 to 3:45.", "4 + 30 + 5 = 39 minutes."],
          "Point: “start”, “end”, “jumps”.", "Move a clock's hands from 3:06 to 3:45 with the student.",
          "Writing 41 (counts 3:06 to 3:47). Response: “Stop at the end time.”",
          say="“Jump to 3:10 first. Then how much more?”", student="“The duration is 39 minutes.”", tools=[tl("3:06", "3:45")]),
        N("In this problem we find an end time.", "70 minutes is more than 1 hour: 1 hour and 10 minutes. Add the hour, then the minutes.",
          ["70 = 60 + 10.", "4:10 + 1 hour = 5:10.", "+ 10 minutes = 5:20.", "Short hand just past 5, long hand on 4."],
          "Frame: “70 minutes is 1 hour and ___ minutes.”", "Turn the clock's long hand round once, then 2 more 5s.",
          "Drawing 4:80 or 4:70. Response: “60 minutes make 1 hour.”", tools=[tl("4:10", "5:20")]),
        N("In this problem we order durations.", "To compare, think of each in seconds or minutes: 45 seconds, 60 seconds, 15 minutes, 60 minutes.",
          ["45 seconds is less than 1 minute.", "Quarter of an hour = 15 minutes.", "1 hour = 60 minutes.", "Order: 45 seconds, 1 minute, quarter of an hour, 1 hour."],
          "Pre-teach “shortest”. Frame: “___ is shorter than ___.”", "Use a 1-minute timer; shade a quarter of a clock face.",
          "Putting 45 seconds last (45 is a big number). Response: “Seconds are small. Is 45 seconds less than a minute?”",
          tools=[{"k": "convert", "pair": "h-min", "rows": [1, 2]}]),
    ],
    "wedo": [
        N("In this problem we find the end of Kim's lesson.", "Count on 25 minutes: 5 to 12:30, then 20 more.",
          ["Start at 12:25.", "+5 to 12:30.", "+20 to 12:50.", "12:50 p.m."], "Frame: “It ends at ___.”",
          "Count on in 5s on the clock.", "Writing 12:25 + 25 = 12:45. Response: “Count the 5s again.”", tools=[tl("12:25", "12:50")]),
        N("In this problem we find how long the PE lesson is.", "Count on from 10:20 to 10:55: 10 to 10:30, 25 more.",
          ["Start at 10:20.", "+10 to 10:30.", "+25 to 10:55.", "35 minutes."], "Frame: “The duration is ___ minutes.”",
          "Draw the 2 jumps on a time line.", "Writing 10:55 (an end time, not a duration). Response: “How long? Count the minutes.”",
          tools=[tl("10:20", "10:55")]),
        N("In this problem Sam does 2 things.", "The bar shows the whole time (3:45 to 5:15) split into homework and TV.",
          ["Step 1: 3:45 + 50 minutes: 15 to 4:00, 35 more: 4:35.", "Step 2: 4:35 to 5:15: 25 to 5:00, 15 more.", "25 + 15 = 40 minutes."],
          "Frame: “Step 1: homework ends at ___. Step 2: TV lasts ___.”", "Point to each part of the bar. Use the grid for the jumps.",
          "Answering 4:35. Response: “That is step 1. What does the question ask?”", tools=[tl("4:35", "5:15"), BAR("90", [50, "?"])]),
        N("In this problem we draw the hands.", "30 minutes is half an hour: the long hand moves half way round, from 4 to 10.",
          ["Read the clock: 3:20.", "Add 30 minutes: 3:50.", "Long hand on 10.", "Short hand near 4."], "Frame: “The cake comes out at ___.”",
          "Move the long hand 6 jumps of 5.", "Short hand on 3 exactly. Response: “At 3:50 the short hand is near 4.”", tools=[tl("3:20", "3:50")]),
    ],
    "youdo": [
        N("In this problem we compare a day and a week.", "A week is 7 days, and every day has 24 hours, so a week has more hours.",
          ["A day = 24 hours.", "A week = 7 days.", "7 days have more hours than 1 day."], "Frame: “A week has more hours because ___.”",
          "Show 7 day cards next to 1.", "Circling a day (the word is first). Response: “How many days in a week?”",
          tell="“Think: how many days in a week?”"),
        N("In this problem we draw the hands for 10:40.", "40 minutes: the long hand points to 8. The short hand is past 10, near 11.",
          ["Long hand: count 5s to 40: on 8.", "Short hand: between 10 and 11.", "Make the short hand short."],
          "Frame: “The long hand is on ___.”", "Use a clock first, then draw.", "Long hand on 4 (40 read as 4). Response: “Count the 5s to 40.”",
          tell="“Long hand for minutes. Short hand for hours.”", tools=[tool(10, 40)]),
        N("In this problem we find an end time.", "Count on 30 minutes from 2:15: 15 to 2:30, 15 more.",
          ["Start at 2:15.", "+15 to 2:30.", "+15 to 2:45."], "Frame: “It ends at ___.”", "Count on in 5s on the clock.",
          "Writing 2:30. Response: “Did you jump all 30 minutes?”", tell="“Write the jumps on the line.”", tools=[tl("2:15", "2:45")]),
        N("In this problem we use three-quarters of an hour.", "A quarter of an hour is 15 minutes, so three-quarters is 45 minutes. 7:30 + 45 = 8:15.",
          ["Three-quarters = 45 minutes.", "7:30 + 30 = 8:00.", "+ 15 = 8:15 p.m."], "Frame: “Three-quarters of an hour is ___ minutes.”",
          "Shade 3 quarters of a clock face.", "Writing 7:75. Response: “Jump to 8:00 first.”", tell="“Jump to the o'clock first.”",
          tools=[tl("7:30", "8:15")]),
        N("In this problem we compare 2 durations.", "Change to the same unit: 3 minutes = 180 seconds, more than 150 seconds.",
          ["1 minute = 60 seconds.", "3 minutes = 180 seconds.", "180 is more than 150.", "Circle a)."],
          "Frame: “___ is longer because ___.”", "Count 60, 120, 180 on fingers.", "Circling 150 seconds (150 is more than 3). Response: “Same unit first.”",
          tell="“Change to seconds first. Then compare.”", tools=[{"k": "convert", "pair": "min-s", "rows": [1, 2, 3]}]),
        N("In this problem we check a statement.", "1 hour is 60 minutes, not 100, so 1 hour and 10 minutes is 70 minutes.",
          ["1 hour = 60 minutes.", "60 + 10 = 70.", "False."], "Frame: “It is false because ___.”",
          "Use the clock: one turn plus 2 jumps of 5.", "Circling true. Response: “How many minutes in 1 hour?”",
          tell="“Work it out first. Then decide.”", tools=[{"k": "convert", "pair": "h-min", "rows": [1, 2]}]),
        N("In this problem Annie watches a film, then does homework.", "Two steps: find when the film ends, then the time from then to 6:00.",
          ["90 minutes = 1 hour and 30 minutes.", "3:30 + 90 minutes = 5:00.", "5:00 to 6:00 = 60 minutes."],
          "Frame: “Step 1: the film ends at ___. Step 2: homework lasts ___.”", "Draw a bar on the grid: film, then homework.",
          "Answering 5:00. Response: “What does the question ask?”", tell="“2 steps. Use the grid.”",
          reveals="Plans 2 steps.", tools=[tl("3:30", "6:00"), BAR("150", [90, "?"])]),
        N("In this problem Ali hires a bike.", "10:30 to 1:30 is 3 hours: the first hour (QR 12) and 2 more hours = 4 half hours (4 × QR 5).",
          ["10:30 to 1:30 = 3 hours.", "First hour: QR 12.", "2 hours = 4 half hours: 4 × 5 = QR 20.", "12 + 20 = QR 32."],
          "Pre-teach “hire” and “extra”.", "Draw 6 half-hour boxes on the grid; color the first 2.",
          "Paying QR 5 for each extra hour. Response: “Each half hour costs QR 5.”", tell="“Find the hours first. Then the cost.”",
          reveals="Links duration to cost. Skip if overloaded.", tools=[tl("10:30", "1:30")]),
    ],
    "exit": [
        N("In this problem we find an end time.", "8:15 p.m.", ["45 minutes.", "7:30 to 8:00, then 15."], "Read the question aloud.", "Read aloud.",
          "Writing 7:75. Note it; do not correct now.", reveals="Adds a duration across the o'clock."),
        N("In this problem we find a duration.", "75 minutes.", ["1:30 to 2:30 = 60.", "+15 to 2:45."], "Read the question aloud.", "Read aloud.",
          "Writing 115 (columns). Note it for tomorrow.", reveals="Counts on across the hour."),
    ],
})
keep_amounts(L)
