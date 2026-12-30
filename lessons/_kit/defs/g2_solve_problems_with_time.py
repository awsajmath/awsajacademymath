"""Grade 2 · Solve problems with time (2.MD.C.7, 3.MD.A.1).
Sources: WRM Y3 Summer Block 3 (Time) Step 12 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Pictures redrawn: time number lines with jumps to the o'clock, a duration bar
model, plain clock faces and digital displays, word cards to order. CCSS test types added: draw the hands for a digital
time (MD test Q8, 10:40), elapsed time on a time line, 3-option multiple choice, true or false with "Explain why",
multi-step problems with their own grid. Bike hire in dirhams. Year build yb53 (24 Nov)."""
from defs._yb53 import (gd, N, attach, finish_warm, guide, big, fr, pick, wq, Wm, calc, TF, choices, keep_amounts,
                        clk, blank, digital, clocks, tool, show_time, jline, tbar, ccards, mc, lines, vis)

MIN = fr("{B} minutes")
TIME = fr("{B}")


def tl(a, b):
    return {"k": "clock", "time": a, "to": b}


BAR = lambda w, parts: {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": parts, "unit": "minutes"}

WARM4 = [
    calc("7 × 5 =", "35", "Multiplication", "fluency"),
    calc("56 − 20 =", "36", "Subtraction", "last month"),
    Wm(wq("Write the time.", clk(4, 35, r=62), "{B}"), "4:35", "Write the time. (clock shows 4:35)", "Time", "last week"),
    Wm(big("Half of 30 = {B}"), "15", "Half of 30 = ___", "Fractions", "last term"),
]

L = dict(
    id="G2_Solve_problems_with_time", warm_h=36, check_h=42,
    tools=["clock", "numberline", "barmodel", "convert"],
    grade="Grade 2",
    title="Solve problems with time",
    ican="I can find a start time, an end time or a duration.",
    ccss="2.MD.C.7, 3.MD.A.1",
    wrm="WRM Year 3 · Summer Block 3 · Step 12",
    prereq=[
        dict(q=wq("Complete.") + fr("1 hour = {B} minutes"), a="60", slide="1 hour = ___ minutes"),
        dict(q=wq("Write the time.", clk(10, 20, r=64), "{B}"), a="10:20", slide="Write the time. (clock shows 10:20)"),
        dict(q=wq("Complete.") + fr("1 minute = {B} seconds"), a="60", slide="1 minute = ___ seconds"),
    ],
    intro=dict(
        vocab=[("duration", "how long something lasts"), ("start time", "when it begins"), ("end time", "when it finishes")],
        svg=jline([(0.02, "3:06"), (0.22, "3:10"), (0.78, "3:40"), (0.98, "3:45")],
                  [(0, 1, "+4"), (1, 2, "+30"), (2, 3, "+5")]),
        rule="Start at 3:06. Jump to 3:10: 4 minutes. Jump to 3:40: 30 minutes. Jump to 3:45: 5 minutes. 4 + 30 + 5 = 39 minutes.",
        stem="The start is ___. The end is ___. The duration is ___ minutes.",
    ),
    ido=[
        dict(prompt="Eman walks from 3:06 to 3:45. Find the duration.",
             svg=jline([(0.02, "3:06"), (0.22, "3:10"), (0.78, "3:40"), (0.98, "3:45")], [(0, 1, "+4"), (1, 2, "+30"), (2, 3, "+5")], w=440, fs=26),
             work=MIN, a="39 minutes", notes="Count on: 4 minutes to 3:10, 30 minutes to 3:40, 5 minutes to 3:45. 4 + 30 + 5 = 39."),
        dict(prompt="A movie starts at 4:10. It lasts 70 minutes. Draw the hands to show the end time.",
             svg=clocks(clk(4, 10, r=80), blank(r=80), gap=60), work=fr("The movie ends at {B}"), a="5:20",
             notes="70 minutes = 1 hour and 10 minutes. 4:10 + 1 hour = 5:10. + 10 minutes = 5:20."),
        dict(prompt="Order the times. Start with the shortest.", svg=ccards(["1 hour", "1 minute", "45 seconds", "quarter of|an hour"]),
             work=fr("{S}, {S}, {S}, {S}"), a="45 seconds, 1 minute, quarter of an hour, 1 hour",
             notes="45 seconds is less than 1 minute (60 seconds). A quarter of an hour is 15 minutes. 1 hour is 60 minutes."),
    ],
    wedo=[
        dict(prompt="Khadija's music lesson starts at 12:25 p.m. It lasts 25 minutes. Find the end time.",
             svg=jline([(0.05, "12:25"), (0.95, "")], [(0, 1, "+25")], w=460, fs=28), work=fr("{B} p.m."), a="12:50 p.m.",
             notes="Count on 25 minutes from 12:25: 5 to 12:30, then 20 more: 12:50."),
        dict(prompt="The PE lesson starts at 10:20 a.m. It ends at 10:55 a.m. Find how long it lasts.",
             svg=clocks(digital(10, 20), digital(10, 55), gap=60), work=MIN, a="35 minutes",
             notes="Count on from 10:20: 10 to 10:30, 25 more to 10:55. 10 + 25 = 35 minutes."),
        dict(prompt="Saad starts his homework at 3:45. It takes 50 minutes. Then he watches TV until 5:15. Find how long he watches TV.",
             svg=tbar([(5, "homework|50 minutes"), (4, "TV ?")], "3:45 to 5:15", w=340), work=MIN, a="40 minutes", multistep=True,
             notes="Step 1: 3:45 + 50 minutes = 4:35. Step 2: count on from 4:35 to 5:15: 25 to 5:00, 15 more. 40 minutes."),
        dict(prompt="The cake goes in the oven at this time. It bakes for 30 minutes. Draw the hands for the end time.",
             svg=clocks(clk(3, 20, r=80), blank(r=80), gap=60), work=fr("The cake comes out at {B}"), a="3:50",
             notes="The clock shows 3:20. 30 minutes later: the minute hand moves half way around, to 10. 3:50."),
    ],
    youdo=[
        dict(stars=1, prompt="Which has more hours? Circle it. Explain how you know.", work=fr(pick("a day", "a week")) + fr("because") + lines(1), a="a week. A week has 7 days of 24 hours each."),
        dict(stars=1, prompt="Draw the hands. Show 10:40.", svg=show_time(10, 40, r=90), a="Short hand between 10 and 11. Long hand on 8."),
        dict(stars=1, prompt="A game starts at 2:15. It lasts 30 minutes. Find the end time.",
             svg=jline([(0.05, "2:15"), (0.95, "")], [(0, 1, "+30")], w=460, fs=28), work=TIME, a="2:45"),
        dict(stars=2, prompt="A TV show starts at 7:30 p.m. It lasts three-quarters of an hour. 1. Write the minutes. 2. Write the end time.",
             work=fr("{S} minutes") + fr("{B} p.m."), a="45 minutes; 8:15 p.m."),
        dict(stars=2, prompt="Which is longer? Circle the answer.", work=mc(["3 minutes", "150 seconds", "They are equal."]),
             a="a) 3 minutes (180 seconds)"),
        dict(stars=2, prompt="1 hour and 10 minutes = 110 minutes. Circle True or False. Explain why.",
             work=TF + fr("because") + lines(1), a="False. 1 hour is 60 minutes, so 60 + 10 = 70 minutes."),
        dict(stars=3, prompt="Amna watches a movie from 3:30 p.m. The movie lasts 90 minutes. Then she does homework until 6:00 p.m. Find how long her homework lasts.",
             work=MIN, a="60 minutes", multistep=True),
        dict(stars=3, prompt="Bike hire: the first hour costs QR 12. Each extra half hour costs QR 5. Ali hires a bike from 10:30 a.m. to 1:30 p.m. Find how much he pays.",
             work=fr("QR {B}"), a="QR 32", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="A lesson starts at 9:45 a.m. It lasts 30 minutes. Find the end time.", work=fr("{B} a.m."), a="10:15 a.m."),
        dict(wide=True, prompt="Find the minutes from 1:30 p.m. to 2:45 p.m.", work=MIN, a="75 minutes"),
    ],
)
L["student_intro"] = "In this lesson we will find a start time, an end time or a duration. We count on in jumps."
finish_warm(L, WARM4, "Count in 5s for 7 × 5; use tens rods for 56 − 20; use the clock tool for 4:35; share 30 counters into 2 groups.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 3 · Step 12 · Solve problems with time"
L["guide_url"] = "https://drive.google.com/file/d/1aRWCPDBiENHsrZSXkZCAkCFlu67XyGOo/view"
L["guide"] = guide(
    one="A time problem has a start, a duration and an end; we find the missing one by counting on in jumps: “The start is ___. The end is ___. The duration is ___ minutes.”",
    dnm="an hour is 60 minutes, not 100. Jump to the next o'clock first, then on (11:40 + 35 minutes is 12:15, never 11:75).",
    model="A time number line with jumps (to the next 10 minutes or o'clock, then on) and a bar model: start, duration, end.",
    avoid="Subtracting times in columns like ordinary numbers. The 24-hour clock. Saying a month is always 4 weeks.",
    strands=["multiplication (fluency)", "time (last week)", "subtraction (last month)", "fractions (last term)"],
    checks=["1 hour = 60 minutes.", "The clock shows 10:20.", "1 minute = 60 seconds."],
    gate="if 60 minutes in an hour and 60 seconds in a minute are not automatic, run the instructional assistant pre-teach (units of time) first: every problem uses them.",
    vocab=[("duration", "how long something lasts"), ("start time", "when it begins"), ("end time", "when it finishes")],
    words=["“What is the start time? The end time? What do we find?”", "“Jump to the next o'clock first. Then how much more?”",
           "“How many minutes in 1 hour? So 70 minutes is 1 hour and ___ minutes.”", "“Show the start, the duration and the end on the bar.”"],
    routine="Read it, find the start and the end, draw the jumps on a time line, add the jumps, say the answer with the stem.",
    route=["Recall: 60 seconds = 1 minute, 60 minutes = 1 hour, 24 hours = 1 day, 7 days = 1 week.",
           "Start and end: count on to find the duration (Eman: 4 + 30 + 5 = 39 minutes).",
           "Start and duration: count on to find the end time (movie: 4:10 + 70 minutes = 5:20).",
           "Change to the same unit to order durations.", "Only then: 2-step problems with a bar model (Saad: 40 minutes of TV)."],
    ido_watch=["<b>Writes 3:45 − 3:06 = 39 by columns and gets it right by luck, then 11:40 + 35 = 11:75:</b> “There are 60 minutes in an hour, not 100. Jump to the o'clock.”",
               "<b>Thinks 70 minutes is 1 hour and 70 minutes:</b> “Take 60 out: 1 hour and 10 minutes.”"],
    talk="Partner A says the start and the end. Partner B draws the jumps. Together: “The duration is ___ minutes.” Swap.",
    wedo_watch=["<b>Gives the end of step 1 (4:35) as the answer:</b> “Read the question again. What do we find?”",
                "<b>Moves the hour hand only:</b> “30 minutes: the long hand goes half way around.”"],
    stuck="Use the clock tool: move the minute hand in 5-minute jumps and count. Try simpler numbers first (3:00 to 3:40).",
    indep="Check every student's first ★ problem within 2 minutes. Keep clocks and blank time lines on the tables. Read each question aloud.",
    skip="Protect: find a duration and an end time by counting on. Leave the bike hire (★★★) until 1-step problems are secure.",
    exits=["10:15 a.m.: adds 30 minutes across the o'clock.", "75 minutes: counts on in jumps across the hour."],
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
        N("In this problem we remember the minutes in an hour.", "The long hand goes all the way around in 1 hour: 60 minutes.",
          ["Count around the clock in 5s.", "12 jumps of 5.", "60 minutes."], "Frame: “1 hour = 60 minutes.”",
          "Count the 5s on a clock with a finger.", "Writing 100. Response: “Count the 5s around the clock.”", tools=[tool(1, 0)]),
        N("In this problem we read the clock.", "The short hand is just past 10. The long hand on 4 means 20 minutes.",
          ["Hour: just past 10.", "Minutes: count 5s to the 4: 20.", "10:20."], "Frame: “It is ___.”",
          "Point to each hand. Count the 5s.", "Writing 4:10 (hands swapped). Response: “The short hand shows the hour.”", tools=[tool(10, 20)]),
        N("In this problem we remember the seconds in a minute.", "A minute has 60 seconds, like an hour has 60 minutes.",
          ["Watch the second hand go around.", "60 seconds.", "Write 60."], "Frame: “1 minute = 60 seconds.”",
          "Use the timer for 1 minute.", "Writing 100. Response: “Watch the timer: 60.”", stuck="Gate: if this is not secure, run the instructional assistant pre-teach first.",
          tools=[{"k": "convert", "pair": "min-s", "rows": [1, 2, 3]}]),
    ],
    "ido": [
        N("In this problem Eman walks to school.", "Count on in jumps: to the next 10 minutes, to the last 10, then the ones. The jumps add up to the duration.",
          ["Start at 3:06.", "+4 to 3:10.", "+30 to 3:40.", "+5 to 3:45.", "4 + 30 + 5 = 39 minutes."],
          "Point: “start”, “end”, “jumps”.", "Move a clock's hands from 3:06 to 3:45 with the student.",
          "Writing 41 (counts 3:06 to 3:47). Response: “Stop at the end time.”",
          say="“Jump to 3:10 first. Then how much more?”", student="“The duration is 39 minutes.”", tools=[tl("3:06", "3:45")]),
        N("In this problem we find an end time.", "70 minutes is more than 1 hour: 1 hour and 10 minutes. Add the minutes, then the hour.",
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
        N("In this problem we find the end of Khadija's lesson.", "Count on 25 minutes: 5 to 12:30, then 20 more.",
          ["Start at 12:25.", "+5 to 12:30.", "+20 to 12:50.", "12:50 p.m."], "Frame: “It ends at ___.”",
          "Count on in 5s on the clock.", "Writing 12:25 + 25 = 12:45. Response: “Count the 5s again.”", tools=[tl("12:25", "12:50")]),
        N("In this problem we find how long the PE lesson is.", "Count on from 10:20 to 10:55: 10 to 10:30, 25 more.",
          ["Start at 10:20.", "+10 to 10:30.", "+25 to 10:55.", "35 minutes."], "Frame: “The duration is ___ minutes.”",
          "Draw the 2 jumps on a time line.", "Writing 10:55 (an end time, not a duration). Response: “How long? Count the minutes.”",
          tools=[tl("10:20", "10:55")]),
        N("In this problem Saad does 2 things.", "The bar shows the whole time (3:45 to 5:15) split into homework and TV.",
          ["Step 1: 3:45 + 50 minutes: 15 to 4:00, 35 more: 4:35.", "Step 2: 4:35 to 5:15: 25 to 5:00, 15 more.", "25 + 15 = 40 minutes."],
          "Frame: “Step 1: homework ends at ___. Step 2: TV lasts ___.”", "Point to each part of the bar. Use the grid for the jumps.",
          "Answering 4:35. Response: “That is step 1. What does the question ask?”", tools=[tl("4:35", "5:15"), BAR("90", [50, "?"])]),
        N("In this problem we draw the hands.", "30 minutes is half an hour: the long hand moves half way around, from 4 to 10.",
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
        N("In this problem Amna watches a movie, then does homework.", "Two steps: find when the movie ends, then the time from then to 6:00.",
          ["90 minutes = 1 hour and 30 minutes.", "3:30 + 90 minutes = 5:00.", "5:00 to 6:00 = 60 minutes."],
          "Frame: “Step 1: the movie ends at ___. Step 2: homework lasts ___.”", "Draw a bar on the grid: movie, then homework.",
          "Answering 5:00. Response: “What does the question ask?”", tell="“2 steps. Use the grid.”",
          reveals="Plans 2 steps.", tools=[tl("3:30", "6:00"), BAR("150", [90, "?"])]),
        N("In this problem Ali hires a bike.", "10:30 to 1:30 is 3 hours: the first hour (QR 12) and 2 more hours = 4 half hours (4 × QR 5).",
          ["10:30 to 1:30 = 3 hours.", "First hour: QR 12.", "2 hours = 4 half hours: 4 × 5 = QR 20.", "12 + 20 = QR 32."],
          "Pre-teach “hire” and “extra”.", "Draw 6 half-hour boxes on the grid; color the first 2.",
          "Paying QR 5 for each extra hour. Response: “Each half hour costs QR 5.”", tell="“Find the hours first. Then the cost.”",
          reveals="Links duration to cost. Skip if overloaded.", tools=[tl("10:30", "1:30")]),
    ],
    "exit": [
        N("In this problem we find an end time.", "10:15 a.m.", ["9:45 to 10:00 is 15.", "15 more: 10:15."], "Read the question aloud.", "Read aloud.",
          "Writing 9:75. Note it; do not correct now.", reveals="Adds a duration across the o'clock.", tools=[tl("9:45", "10:15")]),
        N("In this problem we find a duration.", "75 minutes.", ["1:30 to 2:30 = 60.", "+15 to 2:45."], "Read the question aloud.", "Read aloud.",
          "Writing 115 (columns). Note it for tomorrow.", reveals="Counts on across the hour."),
    ],
})
keep_amounts(L)

# ---------- 26 Nov: visual / concrete support card on every problem; warm-up guides (def-only) ----------
from lessons import _gd as _G26  # noqa: E402


def _S(c, v, s, t):
    return _G26(support=dict(concrete=c, visual=v, say=s, tools=t))


def _add_support(L, cards):
    for k, lst in cards.items():
        assert len(lst) == len(L[k]), (L["id"], k, len(lst), len(L[k]))
        for p, c in zip(L[k], lst):
            p["guide"] = p.get("guide", "") + c


def _m(t):
    h, m = map(int, t.split(":"))
    return h * 60 + m


def TLN(a, b, stops):
    """a time number line (minutes after the start hour) with the jumps between stops."""
    base = _m(a) - _m(a) % 60
    pts = [_m(x) - base for x in [a] + stops + [b]]
    return {"k": "numberline", "from": pts[0] - pts[0] % 5, "to": pts[-1] + (5 - pts[-1] % 5) % 5, "step": 5, "labels": "none",
            "jumps": [[pts[i], pts[i + 1], f"+{pts[i + 1] - pts[i]}"] for i in range(len(pts) - 1)], "label": f"Time line: {a} to {b}"}


DUR = lambda a, b, stops, say: _S([f"Set a geared clock to {a}.", "Turn the long hand in jumps: to the next 10 or o'clock, then on.", f"Stop at {b}. Add the jumps."],
                                  [f"Draw a time line from {a} to {b}.", "Draw each jump and write its minutes.", "Add the jumps."], say, [tl(a, b), TLN(a, b, stops)])
_add_support(L, {
    "prereq": [
        _S(["Turn the long hand of a clock once around.", "Count the 5s: 5, 10 ... 60."], ["Draw a clock face.", "Write 5, 10 ... 60 round the outside."], "“1 hour is 60 minutes.”",
           [tool(1, 0), {"k": "convert", "pair": "h-min", "rows": [1]}]),
        _S(["Set a geared clock to 10:20.", "Point to the short hand: just past 10.", "Count 5s to the long hand: 20."], ["Draw the 5s around a clock face.", "Ring 20 at the 4."], "“Short hand: hour. Long hand: minutes.”", [tool(10, 20)]),
        _S(["Start a timer.", "Watch it go to 60 seconds: 1 minute."], ["Draw a number line 0 to 60 in 10s.", "Mark 60: 1 minute."], "“1 minute is 60 seconds.”", [{"k": "timer"}, {"k": "convert", "pair": "min-s", "rows": [1]}]),
    ],
    "ido": [DUR("3:06", "3:45", ["3:10", "3:40"], "“Jump to 3:10. Then 30 to 3:40. Then 5.”"),
            DUR("4:10", "5:20", ["5:10"], "“70 minutes is 1 hour and 10 minutes.”"),
            _S(["Time 45 seconds on a timer. Then 1 minute.", "Shade a quarter of a clock face: 15 minutes."], ["Write each time in seconds or minutes.", "Order: 45 seconds, 60 seconds, 15 minutes, 60 minutes."],
               "“Change to the same unit. Then order.”", [{"k": "convert", "pair": "min-s", "rows": [1]}, {"k": "convert", "pair": "h-min", "rows": [1]}])],
    "wedo": [DUR("12:25", "12:50", ["12:30"], "“5 to 12:30. Then 20 more.”"),
             DUR("10:20", "10:55", ["10:30"], "“10 to 10:30. Then 25 more.”"),
             _S(["Clock 1: turn from 3:45 to 4:35 (homework).", "Clock 2: turn from 4:35 to 5:15 (TV).", "Count the TV jumps: 25 + 15."],
                ["Draw a bar: 3:45 to 5:15, 90 minutes.", "Mark homework 50. The rest is TV: 40."], "“Step 1: homework ends. Step 2: TV.”", [tl("4:35", "5:15"), BAR("90", [50, "?"])]),
             DUR("3:20", "3:50", [], "“30 minutes is half way around.”")],
    "youdo": [_S(["Lay out 7 day cards: a week.", "Each card is 24 hours."], ["Draw a bar of 1 day and a bar of 7 days.", "The week bar is longer."], "“A week is 7 days of 24 hours.”",
                 [{"k": "convert", "pair": "wk-d", "rows": [1]}, {"k": "convert", "pair": "d-h", "rows": [1]}]),
              _S(["Set a geared clock: long hand on 8 (40 minutes).", "The short hand moves past 10 toward 11."], ["Draw the 5s around the face.", "Count to 40: the 8."], "“Long hand for minutes.”", [tool(10, 40)]),
              DUR("2:15", "2:45", ["2:30"], "“15 to 2:30. Then 15 more.”"),
              DUR("7:30", "8:15", ["8:00"], "“Three-quarters of an hour is 45 minutes.”"),
              _S(["Start a timer: 60, 120, 180 seconds for 3 minutes.", "150 seconds stops before 180."], ["Draw a number line 0 to 180 in 30s.", "Mark 150 and 180."], "“Change to seconds first.”",
                 [{"k": "convert", "pair": "min-s", "rows": [1, 2, 3]}, {"k": "numberline", "from": 0, "to": 180, "step": 30, "labels": "all", "marks": [150, 180]}]),
              _S(["Turn the long hand once around (60) and 2 more 5s (10).", "Count: 70 minutes."], ["Draw a bar: 60 and 10.", "60 + 10 = 70, not 110."], "“1 hour is 60 minutes, not 100.”",
                 [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [60, 10], "unit": "minutes", "answer": 70}]),
              _S(["Clock 1: 3:30 + 90 minutes = 5:00.", "Clock 2: 5:00 to 6:00 = 60 minutes."], ["Draw a bar: movie 90, homework ?.", "Draw a time line 3:30, 5:00, 6:00."], "“Step 1: the movie ends. Step 2: homework.”",
                 [tl("3:30", "6:00"), BAR("150", [90, "?"])]),
              _S(["Lay 6 half-hour cards from 10:30 to 1:30.", "Put QR 12 on the first 2 cards (the first hour).", "Put QR 5 on each of the other 4 cards."],
                 ["Draw 6 boxes for 6 half hours.", "Write QR 12 over the first 2, QR 5 in each other box.", "Add: 12 + 20 = QR 32."], "“Find the hours first. Then the cost.”",
                 [tl("10:30", "1:30"), {"k": "coins", "bills": [10, 1, 1, 5, 5, 5, 5], "coins": [], "price": "QR 32"}])],
    "exit": [DUR("9:45", "10:15", ["10:00"], "“15 to 10:00. Then 15 more.”"),
             DUR("1:30", "2:45", ["2:30"], "“15 minutes to 1:45. Then 1 hour.”")],
})

L["warm4_guides"] = [
    _G26(intro="In this box we multiply 7 by 5.", steps=["Count in 5s 7 times.", "5, 10 ... 35.", "Write 35."], point="7 × 5 is 7 groups of 5: counting in 5s 7 times gives 35.",
         ell="Frame: “7 fives are 35.”", tier2="Count the 5s on a clock face.", watch="Writing 12 (added). Response: “× means groups of.”", tools=[{"k": "equalgroups", "groups": 7, "each": 5}],
         support=dict(concrete=["Make 7 towers of 5 cubes.", "Count in 5s."], visual=["Count around a clock face in 5s to the 7: 35."], say="“7 groups of 5 is 35.”", tools=[tool(7, 35)])),
    _G26(intro="In this box we read a clock.", steps=["Short hand: past 4.", "Long hand on 7: count 5s to 35.", "Write 4:35."], point="The long hand counts minutes in 5s; the short hand shows the hour it has passed.",
         ell="Frame: “It is 4:35.”", tier2="A geared clock.", watch="Writing 7:20 (hands swapped). Response: “Short hand for the hour.”", tools=[tool(4, 35)],
         support=dict(concrete=["Set a geared clock to 4:00.", "Turn the long hand to the 7, counting 5s."], visual=["Write 5, 10 ... round the face.", "Ring 35."], say="“Count the 5s to the long hand.”",
                      tools=[{"k": "clock", "time": "4:00", "to": "4:35"}])),
    _G26(intro="In this box we subtract 20 from 56.", steps=["56 is 5 tens and 6 ones.", "Take away 2 tens: 3 tens.", "Write 36."], point="Only the tens change: 5 tens − 2 tens = 3 tens; the 6 ones stay.",
         ell="Frame: “56 take away 20 is 36.”", tier2="Base 10: 5 rods, 6 cubes.", watch="Writing 54. Response: “20 is 2 tens.”", tools=[{"k": "bundles", "tens": 5, "ones": 6}],
         support=dict(concrete=["Make 56: 5 rods, 6 cubes.", "Take away 2 rods.", "Count: 36."], visual=["Draw 56 on a hundred square.", "Move up 2 rows: 36."], say="“Take away the tens. The ones stay.”",
                      tools=[{"k": "numberline", "from": 30, "to": 60, "step": 2, "labels": "all", "jumps": [[56, 46, "−10"], [46, 36, "−10"]]}])),
    _G26(intro="In this box we find half of 30.", steps=["Split 30 into 2 equal parts.", "3 tens: 1 ten each and 1 ten left.", "Half of 10 is 5: 10 + 5 = 15."], point="Half means 2 equal parts: 15 and 15 make 30.",
         ell="Frame: “Half of 30 is 15.”", tier2="30 counters on 2 plates.", watch="Writing 60 (double). Response: “Half is smaller.”", tools=[{"k": "equalgroups", "groups": 2, "each": 15}],
         support=dict(concrete=["Deal 30 counters onto 2 plates.", "Count 1 plate: 15."], visual=["Draw a bar of 30 in 2 equal parts.", "15 in each."], say="“Half: 2 equal parts.”",
                      tools=[{"k": "barmodel", "mode": "share", "total": 30, "groups": 2, "each": "?"}])),
]

L["warm4_guides"] = [L["warm4_guides"][i] for i in (0, 2, 1, 3)]   # boxes: 7 × 5, 56 − 20, clock, half of 30


# ---- 27 Nov (G2 gaps, half B): a tools row (the problem's own values) on the 2 problems that had none
import html as _hh
import json as _jj

for _p, _t in ((L["youdo"][0], [{"k": "convert", "pair": "wk-d", "rows": [1]}, {"k": "convert", "pair": "d-h", "rows": [1, 7]}]),
               (L["exit"][1], [{"k": "clock", "time": "1:30", "to": "2:45"}, {"k": "numberline", "from": 0, "to": 75, "step": 15, "labels": "all",
                                                                           "jumps": [[0, 30, "1:30 to 2:00"], [30, 75, "2:00 to 2:45"]]}])):
    if 'class="gtools"' not in str(_p.get("guide", "")).split("gsupport")[0]:
        _p["guide"] = f'<div class="gtools" data-tools="{_hh.escape(_jj.dumps(_t))}"></div>' + str(_p.get("guide", ""))

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Time word problems with elapsed time are Grade 3 (3.MD.A.1)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 × 5 with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 (the number cards): 35', tool={'k': 'equalgroups', 'groups': 7, 'each': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 56 − 20 with your number cards.', choices=[35, 36, 37], answer=36, correct_when='Shows 36 (the number cards): 36', tool={'k': 'bundles', 'tens': 5, 'ones': 6}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['4:30', '4:35', '4:40'], answer='4:35', correct_when='Points to or taps 4:35: 4:35', tool={'k': 'clock', 'time': '4:35', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'equalgroups', 'groups': 2, 'each': 15}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'clock', 'time': '1:00', 'digital': False, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['10:15', '10:20', '10:25'], answer='10:20', correct_when='Points to or taps 10:20: 10:20', tool={'k': 'clock', 'time': '10:20', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1, 2, 3]}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[38, 39, 40], answer=39, correct_when='Shows 39 minutes (the number cards): 39 minutes', tool={'k': 'clock', 'time': '3:06', 'to': '3:45'}),
        dict(mode='build', prompt='Use the clock to show the end time.', correct_when='Builds it: 5:20', tool={'k': 'clock', 'time': '4:10', 'to': '5:20'}),
        dict(mode='say', prompt='Tell me the order, from the start.', frame='___, then ___, then ___, then ___.', correct_when='Says it (or points while the adult says it): 45 seconds, 1 minute, quarter of an hour, 1 hour', tool={'k': 'convert', 'pair': 'h-min', 'rows': [1, 2]}),
    ],
    "wedo": [
        dict(mode='tap', card='word', prompt='Point to the right time.', choices=['12:45 p.m.', '12:50 p.m.', '12:55 p.m.'], answer='12:50 p.m.', correct_when='Points to or taps 12:50 p.m.: 12:50 p.m.', tool={'k': 'clock', 'time': '12:25', 'to': '12:50'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 minutes (the number cards): 35 minutes', tool={'k': 'clock', 'time': '10:20', 'to': '10:55'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 minutes (the number cards): 40 minutes', tool={'k': 'clock', 'time': '4:35', 'to': '5:15'}),
        dict(mode='build', prompt='Use the clock to show the hands for the end time.', correct_when='Builds it: 3:50', tool={'k': 'clock', 'time': '3:20', 'to': '3:50'}),
    ],
    "youdo": [
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): a week. A week has 7 days of 24 hours each.', tool={'k': 'convert', 'pair': 'wk-d', 'rows': [1]}),
        dict(mode='build', prompt='Use the clock to show 10:40.', correct_when='Builds it: Short hand between 10 and 11. Long hand on 8.', tool={'k': 'clock', 'time': '10:40', 'digital': False, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the right time.', choices=['2:40', '2:45', '2:50'], answer='2:45', correct_when='Points to or taps 2:45: 2:45', tool={'k': 'clock', 'time': '2:15', 'to': '2:45'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to part 1 with your number cards.', choices=[44, 45, 46], answer=45, correct_when='Shows 45 minutes (the number cards): 45 minutes; 8:15 p.m.', tool={'k': 'clock', 'time': '7:30', 'to': '8:15'}),
        dict(mode='point', prompt='Point to the right one.', correct_when='Points to a) 3 minutes (180 seconds)', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1, 2, 3]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 1 hour is 60 minutes, so 60 + 10 = 70 minutes.', tool={'k': 'convert', 'pair': 'h-min', 'rows': [1, 2]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 minutes (the number cards): 60 minutes', tool={'k': 'clock', 'time': '3:30', 'to': '6:00'}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['QR 22', 'QR 32', 'QR 42'], answer='QR 32', correct_when='Points to or taps QR 32: QR 32', tool={'k': 'clock', 'time': '10:30', 'to': '1:30'}),
    ],
    "exit": [
        dict(mode='tap', card='word', prompt='Point to the right time.', choices=['10:10 a.m.', '10:15 a.m.', '10:20 a.m.'], answer='10:15 a.m.', correct_when='Points to or taps 10:15 a.m.: 10:15 a.m.', tool={'k': 'clock', 'time': '9:45', 'to': '10:15'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[74, 75, 76], answer=75, correct_when='Shows 75 minutes (the number cards): 75 minutes', tool={'k': 'clock', 'time': '1:30', 'to': '2:45'}),
    ],
})

# ---------- rewrite-wordprob (Tim, 6 Dec): the same Read ... Why routine on the duration stories: read first, jump on
# the time line, end with a Why prompt answered by pointing ----------
import re  # noqa: E402
import defs._wordprob as WP  # noqa: E402
for _s, _i in (("ido", 0), ("wedo", 0), ("wedo", 1), ("youdo", 2), ("exit", 0), ("exit", 1)):
    _h = str(L[_s][_i]["guide"])
    _m = re.search(r"<h4>How to do it</h4>\s*<ol>(.*?)</ol>", _h, re.S)
    if _m:
        _li = re.findall(r"<li>(.*?)</li>", _m.group(1), re.S)
        WP.note(L[_s][_i], steps=["Read it two times."] + _li + ["Why? Point to each jump."])
WP.note(L["ido"][1], steps=["Read it two times.", "Split 70: 60 + 10.", "Add 10 minutes: 4:20.", "Add 1 hour: 5:20.",
                            "Draw the short hand just past 5.", "Draw the long hand on 4.", "Why? Point to the 1 hour jump."])
WP.note(L["wedo"][2], steps=["Read it two times.", "Step 1: jump from 3:45 to 4:00.", "Jump 35 more: 4:35.",
                             "Step 2: jump from 4:35 to 5:00.", "Jump 15 more: 5:15.", "Add the TV jumps: 25 + 15 = 40.",
                             "Why? Point to each TV jump."])
