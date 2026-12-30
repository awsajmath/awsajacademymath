"""Grade 2 · Hours and minutes - use start and end times.
Sources: WRM Y3 Summer Block 3 (Time) Step 8 teaching slides, worksheet, answers, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). The duration is the time from the start time to the end time: count on, first to the next
o'clock, then to the end time, and add the jumps on a time line (3:35 to 4:12 is 25 + 12 = 37 minutes); durations of
1 hour and some minutes; compare 2 durations. 60 minutes in an hour, never 100 (the "subtract the times" error).
Simplified for Grade 2 (SPED / ELL). CCSS 2.MD.C.7 and 3.MD.A.1 as listed on the site. Test formats practised:
4-option multiple choice, True / False with "Explain why", &lt; &gt; =, a 2-step word problem with a working grid.
Pictures are our own: analog and digital start and finish clocks, time lines with jumps. Year build yb49."""
from defs._yb49 import (N, attach, finish_warm, guide, gd, big, fr, choices, TF, wq, Wm, calc, mc, finish,
                        tline, se_clocks, se_digital)

CK = lambda a, b: {"k": "clock", "time": a, "to": b}
GR = {"k": "grid", "cols": 10, "rows": 6}

WARM4 = [
    calc("8 × 5 =", "40", "Multiply", "fluency"),
    Wm(wq("Lunch is at 12:30. Circle a.m. or p.m.", None) + choices(["a.m.", "p.m."]), "p.m.", "Lunch is at 12:30: a.m. or p.m.?", "Time", "last week"),
    dict(q='<p class="big">92 − 47</p>', a="45", slide="92 − 47 = ___ (column method)", strand="Subtract 2-digit numbers", when="last term", calc=True),
    Wm(wq("Complete.", None, "1 day = {B} hours"), "24", "1 day = ___ hours", "Time", "last week"),
]

L = dict(
    id="G2_Hours_and_minutes_use_start_and_end_times", warm_h=30, check_h=46,
    tools=["clock", "numberline", "convert", "grid"],
    grade="Grade 2",
    title="Hours and minutes - use start and end times",
    ican="I can find how long something takes from the start and end times.",
    ccss="2.MD.C.7, 3.MD.A.1",
    wrm="WRM Year 3 · Summer Block 3 · Step 8",
    prereq=[
        dict(q=wq("How many minutes in 1 hour?", None, None) + fr("{B} minutes"), a="60", slide="1 hour = ___ minutes"),
        dict(q=wq("Find the minutes from 3:00 to 3:30.", None, None) + fr("{B} minutes"), a="30", slide="From 3:00 to 3:30 is ___ minutes."),
        calc("60 − 35 =", "25", "Subtract", "check"),
    ],
    intro=dict(
        vocab=[("start time", "when it begins"), ("end time", "when it finishes"), ("duration", "how long it takes, from start to end")],
        svg=tline([(0, "3:35"), (25, "4:00"), (37, "4:12")], ["+ 25 min", "+ 12 min"], w=560),
        rule="Count on from the start time to the next o’clock. Then count on to the end time. Add the jumps.",
        stem="From ___ to ___ is ___ minutes.",
    ),
    ido=[
        dict(prompt="Find the duration.", svg=se_clocks(2, 10, 2, 40), work=fr("From 2:10 to 2:40 is {B} minutes."), a="30",
             notes="The minute hand moves from 2 to 8: count on in 5s, 15, 20, 25 ... 40. That is 6 jumps of 5: 30 minutes."),
        dict(prompt="Find the duration. Use the time line.", wide=True, svg=tline([(0, "3:35"), (25, "4:00"), (37, "4:12")], [None, None]),
             work=fr("25 + 12 = {B}") + fr("From 3:35 to 4:12 is {B} minutes."), a="25 + 12 = 37; 37 minutes",
             notes="Jump to the o’clock first: 3:35 to 4:00 is 25 minutes. Then 4:00 to 4:12 is 12 minutes. 25 + 12 = 37."),
        dict(prompt="Find the duration in hours and minutes.", wide=True, svg=tline([(0, "1:20"), (60, "2:20"), (85, "2:45")], ["+ 1 hour", "+ 25 min"]),
             work=fr("From 1:20 to 2:45 is {B} hour and {B} minutes."), a="1 hour and 25 minutes",
             notes="Jump 1 hour: 1:20 to 2:20. Then 2:20 to 2:45 is 25 minutes. 1 hour and 25 minutes."),
    ],
    wedo=[
        dict(prompt="Find the duration.", svg=se_digital("5:25", "5:50"), work=fr("{B} minutes"), a="25"),
        dict(prompt="Find the duration.", svg=se_clocks(3, 50, 4, 20), work=fr("10 + 20 = {B} minutes"), a="30"),
        dict(prompt="Saad says: “From 9:45 to 10:15 is 70 minutes.” Circle True or False. Explain why.", wide=True, svg=None,
             work=TF + fr("From 9:45 to 10:15 is {B} minutes."), a="False: 15 + 15 = 30 minutes (an hour has 60 minutes, not 100)"),
        dict(prompt="Compare the durations. Write &lt;, &gt; or =.", wide=True, svg=None,
             work=fr("9:00 to 9:40 {B} 2:10 to 2:45"), a="> (40 minutes > 35 minutes)"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the duration.", svg=se_clocks(6, 0, 6, 30), work=fr("From 6:00 to 6:30 is {B} minutes."), a="30"),
        dict(stars=1, prompt="Find the duration.", svg=se_digital("1:05", "1:50"), work=fr("{B} minutes"), a="45"),
        dict(stars=1, prompt="Circle the duration from 7:00 to 8:00.", svg=None, work=mc(["1 minute", "30 minutes", "1 hour", "100 minutes"]), a="c) 1 hour"),
        dict(stars=2, prompt="Find the duration. Use the time line.", wide=True, svg=tline([(0, "7:40"), (20, "8:00"), (35, "8:15")], [None, None]),
             work=fr("From 7:40 to 8:15 is {B} minutes."), a="35 (20 + 15)"),
        dict(stars=2, prompt="Find the duration.", svg=se_clocks(11, 45, 12, 30), work=fr("{B} minutes"), a="45 (15 + 30)"),
        dict(stars=2, prompt="Omar gets to the park at 2:50 p.m. He leaves at 4:35 p.m. Find how long he is at the park.", wide=True,
             svg=None, work=fr("{B} hour and {B} minutes"), a="1 hour and 45 minutes"),
        dict(stars=3, prompt="Movie A is from 5:15 p.m. to 6:50 p.m. Movie B is from 4:55 p.m. to 6:40 p.m. 1. Find each duration. 2. Circle the longer movie.",
             multistep=True, work=True, a="A: 1 hour and 35 minutes. B: 1 hour and 45 minutes. Movie B is longer (by 10 minutes)."),
        dict(stars=3, prompt="Huda says: “From 4:50 to 5:10 is 60 minutes.” Is Huda right? Explain why.", svg=None,
             work=choices(["Yes", "No"]) + fr("I know because ___."), a="No: 10 + 10 = 20 minutes"),
    ],
    exit=[
        dict(wide=True, prompt="Find the duration.", svg=None, work=fr("From 7:35 a.m. to 8:21 a.m. is {B} minutes."), a="46 (25 + 21)"),
        dict(wide=True, prompt="A is 3:00 to 3:40. B is 3:10 to 3:45. Circle the longer time.", svg=None, work=choices(["A", "B"]),
             a="A (40 minutes; B is 35 minutes)"),
    ],
)
L["student_intro"] = "In this lesson we will find how long something takes. We count on from the start time to the end time."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a day time line for box 2, base 10 for box 3 and a clock for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 3 · Step 8 · Hours and minutes - use start and end times"
L["guide_url"] = "https://drive.google.com/file/d/16duJCzbo2ZQeyGD_IP3BQAq06lNW6Fue/view"
L["guide"] = guide(
    one="The duration is the time from the start time to the end time; we count on, first to the next o’clock and then to the end time, and add the jumps: “From ___ to ___ is ___ minutes.”",
    dnm="an hour has 60 minutes, not 100: never subtract the times like numbers (10:15 − 9:45 is not 70). Count on through the o’clock.",
    model="A time line from the start time to the end time with 2 jumps: to the o’clock, then to the end. Start and finish clocks.",
    avoid="Finding the end time from a duration (next lesson); subtracting times like whole numbers.",
    strands=["multiply (fluency)", "time, a.m. and p.m. (last week)", "subtract 2-digit numbers (last term)", "days and hours (last week)"],
    checks=["1 hour = 60 minutes.", "3:00 to 3:30 is 30 minutes.", "60 − 35 = 25."],
    gate="if students cannot count in 5s around the clock, stay here: count the minute hand in 5s on a real clock first.",
    vocab=[("start time", "when it begins"), ("end time", "when it finishes"), ("duration", "how long it takes")],
    words=["“What is the start time? What is the end time?”", "“How many minutes to the next o’clock?”",
           "“Add the jumps. How long is it?”"],
    routine="Read the start time, read the end time, jump to the o’clock, jump to the end, add the jumps, say the sentence.",
    route=["Recap: 60 minutes in 1 hour; count in 5s around the clock.", "Inside 1 hour: count on in 5s (2:10 to 2:40 is 30).",
           "Across the o’clock: jump to the o’clock, then on (3:35 to 4:12 is 25 + 12).", "Longer than 1 hour: jump the minutes first, then 1 hour.",
           "Saad’s mistake: 10:15 − 9:45 is not 70; count on: 30.", "Compare 2 durations with &lt;, &gt;, =."],
    ido_watch=["<b>Subtracts the times (70 minutes):</b> “An hour has 60 minutes. Count on to the o’clock.”",
               "<b>Counts 3:35 to 4:00 as 65 minutes:</b> “How many minutes to 60? 60 − 35.”"],
    talk="Partner A says the start and end times, partner B draws the 2 jumps and says “From ___ to ___ is ___ minutes.” Swap.",
    wedo_watch=["<b>Counts the clock numbers, not the minutes:</b> “Each number is 5 minutes.”",
                "<b>Compares end times, not durations:</b> “Find each duration first.”"],
    stuck="Give a clock with movable hands and a time line with the o’clock marked. Do the first jump with them.",
    indep="Check every student's first ★ problem within 2 minutes. Time lines and clocks on every desk. Read each question aloud.",
    skip="Protect: count on inside 1 hour and across 1 o’clock. Leave the movies problem and Explain items until the 2-jump time line is secure.",
    exits=["46: counts on across the hour (25 + 21).", "A: finds and compares 2 durations."],
    show="Show the time line 7:35 to 8:21. “Where is the o’clock? How big is each jump?”",
    stems="“From ___ to ___ is ___ minutes.” “First I jump to ___. Then I jump ___ minutes.” “___ hour and ___ minutes.”",
    support="A clock with movable hands, time lines with the o’clock marked, a 60-minute strip in 5s.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: start time, end time, duration.",
                      point="The duration is the gap between the start time and the end time; we find it by counting on, so the o’clock is a useful stop.",
                      ell="Point to the start, then the end, on the time line; students say “start”, “end”, “duration”.",
                      student="“From 3:35 to 4:12 is 37 minutes.” Rehearse: choral, partner, on your own.",
                      tier2="Move the minute hand on a real clock from the start to the end, counting in 5s, then in 1s.",
                      watch="Students who give the end time as the answer. Response: “The duration is how long, not when it ends.”")

attach(L, {
    "prereq": [
        N("In this problem we say the minutes in 1 hour.", "The minute hand goes around once in 1 hour: 60 minutes.", ["Count in 5s around the clock.", "Stop at 60.", "Write 60."],
          "Frame: “1 hour = 60 minutes.”", "Count the 12 jumps of 5 on a clock.", "Writing 100. Response: “Count in 5s around the clock.”"),
        N("In this problem we count half an hour.", "3:00 to 3:30: the minute hand goes half way around, 30 minutes.", ["Start at 3:00.", "Count in 5s to 30.", "Write 30."],
          "Frame: “From 3:00 to 3:30 is 30 minutes.”", "Move the minute hand on a clock.", "Writing 3. Response: “How many minutes?”", tools=[CK("3:00", "3:30")]),
        N("In this problem we find how many to 60.", "35 and 25 make 60: the minutes to the o’clock.", ["Start at 35.", "Count on to 60.", "Write 25."],
          "Frame: “60 − 35 = 25.”", "Count on in 5s from 35.", "Writing 35. Response: “Count on to 60.”", tools=[GR]),
    ],
    "ido": [
        N("In this problem we count on inside 1 hour.", "The minute hand moves from 10 minutes past to 40 minutes past: 6 jumps of 5 is 30 minutes.",
          ["Read the start: 2:10.", "Read the end: 2:40.", "Count on in 5s: 15, 20 ... 40.", "6 jumps: 30 minutes."],
          "Frame: “From 2:10 to 2:40 is 30 minutes.”", "Move the minute hand on a clock.", "Writing 2:40. Response: “That is the end time. How long?”",
          say="“Where does the minute hand start? Where does it stop?”", tools=[CK("2:10", "2:40")]),
        N("In this problem we count on across the o’clock.", "Jump to 4:00 first (25 minutes), then 12 more: 25 + 12 = 37.",
          ["Jump from 3:35 to 4:00: 25 minutes.", "Jump from 4:00 to 4:12: 12 minutes.", "Add: 25 + 12 = 37."],
          "Frame: “First I jump 25 minutes. Then 12 minutes.”", "Draw the jumps with a finger on the time line.", "Writing 77 (412 − 335). Response: “An hour has 60 minutes. Count on.”",
          tools=[CK("3:35", "4:12")]),
        N("In this problem we count on more than 1 hour.", "Jump the minutes first (1:20 to 1:45 is 25 minutes), then 1 hour.", ["Jump 25 minutes: 1:45.", "Jump 1 hour: 2:45.", "Say 1 hour and 25 minutes."],
          "Frame: “1 hour and 25 minutes.”", "Turn the minute hand all the way around once for 1 hour.", "Writing 85 minutes only. Response: “Say it in hours and minutes.”",
          tools=[CK("1:20", "2:45")]),
    ],
    "wedo": [
        N("In this problem we use digital clocks.", "5:25 to 5:50: 25 minutes inside the same hour.", ["Start: 25 minutes past.", "End: 50 minutes past.", "Count on: 25."],
          "Frame: “From 5:25 to 5:50 is 25 minutes.”", "Show the times on a clock with hands.", "Writing 75. Response: “Count on from 25 to 50.”", tools=[CK("5:25", "5:50")]),
        N("In this problem we cross the o’clock.", "3:50 to 4:00 is 10 minutes; 4:00 to 4:20 is 20 minutes; 30 in all.", ["Jump to 4:00: 10.", "Jump to 4:20: 20.", "Add: 30."],
          "Frame: “10 + 20 = 30 minutes.”", "Draw the 2 jumps on a time line.", "Writing 70. Response: “Jump to the o’clock first.”", tools=[CK("3:50", "4:20")]),
        N("In this problem we check Saad’s idea.", "Saad subtracted 1015 − 945. Count on: 15 minutes to 10:00, 15 more to 10:15: 30.",
          ["Jump 9:45 to 10:00: 15.", "Jump 10:00 to 10:15: 15.", "15 + 15 = 30.", "Circle False."],
          "Frame: “Saad is wrong because an hour has 60 minutes.”", "Show both on a clock.", "Agreeing with 70. Response: “Is 70 minutes more than 1 hour?”",
          tools=[CK("9:45", "10:15")]),
        N("In this problem we compare durations.", "Find each duration first: 40 minutes and 35 minutes; 40 is more.", ["Find 9:00 to 9:40: 40.", "Find 2:10 to 2:45: 35.", "Write &gt;."],
          "Frame: “40 minutes is more than 35 minutes.”", "Draw 2 time lines.", "Comparing 9 and 2. Response: “Compare the durations.”"),
    ],
    "youdo": [
        N("In this problem we count half an hour.", "6:00 to 6:30: half way around, 30 minutes.", ["Read the start.", "Read the end.", "Count on in 5s."],
          "Frame: “From 6:00 to 6:30 is 30 minutes.”", "Move the minute hand.", "Writing 6:30. Response: “How long?”", tell="“Write how long, not the end time.”",
          tools=[CK("6:00", "6:30")]),
        N("In this problem we use digital clocks.", "1:05 to 1:50: count on from 5 to 50, 45 minutes.", ["Start: 5 past.", "End: 50 past.", "Count on: 45."],
          "Frame: “From 1:05 to 1:50 is 45 minutes.”", "Show it on a clock with hands.", "Writing 55. Response: “Count from 5 to 50.”",
          tell="“Look at the minutes after the dots.”", tools=[CK("1:05", "1:50")]),
        N("In this problem we choose the duration.", "7:00 to 8:00 is 1 whole hour.", ["Read the 4 answers.", "Think: 1 time around.", "Circle c."],
          "Frame: “7:00 to 8:00 is 1 hour.”", "Turn the minute hand once.", "Circling 100 minutes. Response: “An hour is 60 minutes.”",
          tell="“Read all 4 answers first.”"),
        N("In this problem we use a time line.", "7:40 to 8:00 is 20; 8:00 to 8:15 is 15; 20 + 15 = 35.", ["Jump to 8:00: 20.", "Jump to 8:15: 15.", "Add: 35."],
          "Frame: “From 7:40 to 8:15 is 35 minutes.”", "Fill in the jump boxes first.", "Writing 75. Response: “Jump to the o’clock.”",
          tell="“Jump to the o’clock first.”", tools=[CK("7:40", "8:15")]),
        N("In this problem we cross 12 o’clock.", "11:45 to 12:00 is 15; 12:00 to 12:30 is 30; 45 in all.", ["Jump to 12:00: 15.", "Jump to 12:30: 30.", "Add: 45."],
          "Frame: “15 + 30 = 45 minutes.”", "Draw a time line.", "Writing 85. Response: “Count on to 12:00 first.”",
          tell="“12:00 is an o’clock too.”", tools=[CK("11:45", "12:30")]),
        N("In this problem we find hours and minutes.", "2:50 to 3:00 is 10 minutes and to 3:35 is 35 more: 45 minutes. 3:35 to 4:35 is 1 hour.", ["Jump 10 to 3:00, then 35 to 3:35: 45.", "Jump 1 hour: 4:35.", "Write 1 and 45."],
          "Frame: “Omar is at the park for 1 hour and 45 minutes.”", "Draw a time line: 2:50, 3:00, 3:35, 4:35.", "Writing 2 hours. Response: “2 hours after 2:50 is 4:50. Is that too long?”",
          tell="“Jump the minutes first.”", tools=[CK("2:50", "4:35")]),
        N("In this problem we do 2 steps.", "A: 1 hour and 35 minutes. B: 1 hour and 45 minutes. B is longer.",
          ["Find movie A: jump 35 minutes, then 1 hour.", "Find movie B: jump 45 minutes, then 1 hour.", "Compare: B is longer."],
          "Frame: “Movie B is longer by 10 minutes.”", "Draw 2 time lines on the grid.", "Choosing A (it ends later). Response: “Compare how long, not the end.”",
          tell="“Find both durations before you compare.”", reveals="Finds and compares durations. Skip if overloaded.", tools=[CK("5:15", "6:50"), CK("4:55", "6:40"), GR]),
        N("In this problem we check Huda’s idea.", "4:50 to 5:00 is 10; 5:00 to 5:10 is 10: 20 minutes, not 60.", ["Jump to 5:00: 10.", "Jump to 5:10: 10.", "Circle No."],
          "Frame: “Huda is wrong because 10 + 10 = 20.”", "Show it on a clock.", "Circling Yes. Response: “Count on.”", tell="“Count on to prove it.”",
          tools=[CK("4:50", "5:10")]),
    ],
    "exit": [
        N("In this problem we count on across the hour.", "7:35 to 8:00 is 25; 8:00 to 8:21 is 21; 46 in all.", ["Jump to 8:00.", "Jump to 8:21.", "Add."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 86. Note it.", reveals="Counts on across the hour."),
        N("In this problem we compare 2 durations.", "A is 40 minutes; B is 35 minutes; A is longer.", ["Find A.", "Find B.", "Circle A."],
          "Read the question aloud.", "Read aloud.", "Circling B (ends later). Note it.", reveals="Compares durations, not end times."),
    ],
})
finish(L)


# ---- 27 Nov (player QA gaps): Visual / concrete support card on every problem; tools on every problem; warm-up wording
from defs._g2gap import S, close_gaps, CLK, NLJ, COL, BUN, ARR, CONV  # noqa: E402


def _d(a, b, say="“Count on from the start time to the end time.”", line=None):
    t = [CLK(a, b)]
    return S([f"Set a clock to {a}. Move the minute hand on in 5s to {b}.", "Count the jumps of 5 minutes (past the hour: keep counting)."],
             [line or f"Draw a time line from {a} to {b}.", "Jump to the next hour first if you pass it. Add the jumps."], say, t)


close_gaps(L, {
    "prereq": [
        S(["Move the minute hand all the way around once, counting in 5s.", "12 jumps of 5: 60."], ["Draw a clock. Write 5, 10 ... 60 by the numbers."], "“1 hour is 60 minutes.”", [CLK("3:00", "4:00"), CONV("h-min", [1])]),
        _d("3:00", "3:30", "“Half way around: 30 minutes.”"),
        S(["Build 60 with 6 rods. Swap 1 rod for 10 cubes.", "Take away 35: 25 left."], ["Draw a line 35 to 60. Jump +5 to 40, +20 to 60."], "“Count on from 35 to 60.”", [NLJ(30, 60, 5, [[35, 40, "+5"], [40, 60, "+20"]]), COL("-", 60, 35)]),
    ],
    "ido": [
        _d("2:10", "2:40"),
        _d("3:35", "4:12", "“Get to the hour first: 25 minutes. Then 12 more.”", "Draw a time line 3:35, 4:00, 4:12."),
        _d("1:20", "2:45", "“25 minutes from 1:20 is 1:45. Then 1 more hour.”", "Draw a time line 1:20, 1:45, 2:45."),
    ],
    "wedo": [
        _d("5:25", "5:50"),
        _d("3:50", "4:20", "“10 minutes to 4:00, then 20 more.”", "Draw a time line 3:50, 4:00, 4:20."),
        _d("9:45", "10:15", "“An hour has 60 minutes, not 100.”", "Draw a time line 9:45, 10:00, 10:15."),
        S(["Set 2 clocks: 9:00 to 9:40, then 2:10 to 2:45.", "Count each in 5s: 40 and 35."], ["Draw 2 time lines. Write the minutes on each."], "“Find each duration, then compare.”", [CLK("9:00", "9:40"), CLK("2:10", "2:45")]),
    ],
    "youdo": [
        _d("6:00", "6:30", "“Half way around: 30 minutes.”"),
        _d("1:05", "1:50"),
        S(["Set a clock to 7:00. Move the minute hand all the way around.", "The hour hand moves to 8."], ["Draw a time line 7:00 to 8:00."], "“All the way around is 1 hour.”", [CLK("7:00", "8:00")]),
        _d("7:40", "8:15", "“20 minutes to 8:00, then 15 more.”", "Draw a time line 7:40, 8:00, 8:15."),
        _d("11:45", "12:30", "“15 minutes to 12:00, then 30 more.”", "Draw a time line 11:45, 12:00, 12:30."),
        _d("2:50", "4:35", "“Jump 45 minutes first: 3:35. Then 1 hour.”", "Draw a time line 2:50, 3:00, 3:35, 4:35."),
        S(["Set clocks for each movie. Count the minutes, then jump 1 hour.", "A: 1 hour 35. B: 1 hour 45."], ["Draw 2 time lines. Write the jumps on each."], "“Find each duration, then compare.”", [CLK("5:15", "6:50"), CLK("4:55", "6:40")]),
        _d("4:50", "5:10", "“10 minutes to 5:00, then 10 more.”", "Draw a time line 4:50, 5:00, 5:10."),
    ],
    "exit": [
        _d("7:35", "8:21", "“25 minutes to 8:00, then 21 more.”", "Draw a time line 7:35, 8:00, 8:21."),
        S(["Set 2 clocks: 3:00 to 3:40, then 3:10 to 3:45.", "Count each in 5s: 40 and 35."], ["Draw 2 time lines. Write the minutes on each."], "“Compare the durations, not the end times.”", [CLK("3:00", "3:40"), CLK("3:10", "3:45")]),
    ],
}, [
    dict(intro="In this box we find 8 × 5.", steps=["8 groups of 5.", "Count in 5s: 5, 10 ... 40."], point="8 × 5 is 8 fives.",
         ell="Frame: “8 groups of 5 is ___.”", tier2="Count in 5s on fingers.", watch="Writing 13 (adds). Response: “8 groups. Count in 5s.”", tools=[ARR(8, 5)],
         support=S(["Make 8 towers of 5 cubes. Count in 5s."], ["Draw 8 rows of 5 dots."], "“8 fives is 40.”", [ARR(8, 5)])),
    dict(intro="In this box we choose a.m. or p.m.", steps=["a.m. is from midnight to midday.", "p.m. is after midday.", "Lunch at 12:30 is after midday: p.m."], point="12:30 is just after midday.",
         ell="Frame: “Lunch is at 12:30 p.m.”", tier2="Show a day time line: night, morning, afternoon.", watch="Circling a.m. Response: “Is lunch in the night or the day?”", tools=[CLK("12:30")],
         support=S(["Act out the day: wake up (a.m.), lunch, home (p.m.)."], ["Draw a day line. Mark midday. Put lunch just after it."], "“After midday: p.m.”", [CLK("12:30")])),
    dict(intro="In this box we find 92 − 47.", steps=["Ones: 2 − 7 cannot. Exchange 1 ten.", "12 − 7 = 5.", "Tens: 8 − 4 = 4. 45."], point="Exchange 1 ten for 10 ones.",
         ell="Frame: “92 − 47 = ___.”", tier2="Build 92 with base 10.", watch="Writing 55 (takes 2 from 7). Response: “Top number first. Exchange.”", tools=[COL("-", 92, 47)],
         support=S(["Build 92. Swap 1 rod for 10 cubes.", "Take 7 cubes and 4 rods: 45."], ["Draw sticks and dots. Break 1 stick."], "“1 ten is 10 ones.”", [BUN(92), COL("-", 92, 47)])),
    dict(intro="In this box we say how many hours in a day.", steps=["The hour hand goes around 2 times in a day.", "12 + 12 = 24."], point="1 day is 24 hours: 12 a.m. hours and 12 p.m. hours.",
         ell="Frame: “1 day = ___ hours.”", tier2="Count the hours on a clock twice.", watch="Writing 12. Response: “The clock goes around twice in a day.”", tools=[CONV("d-h", [1])],
         support=S(["Move the hour hand around a clock twice. Count: 24."], ["Draw 2 clocks: a.m. and p.m. 12 + 12."], "“2 groups of 12 hours.”", [CONV("d-h", [1])])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Elapsed time is Grade 3 (3.MD.A.1)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 × 5 with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'array', 'rows': 8, 'cols': 5, 'showTotal': True}),
        dict(mode='hold_up', card='word', prompt='Show the card: a.m. or p.m?', choices=['a.m.', 'p.m'], answer='p.m', correct_when='Shows p.m: p.m.', tool={'k': 'clock', 'time': '12:30'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 92 − 47 with your number cards.', choices=[44, 45, 46], answer=45, correct_when='Shows 45 (the number cards): 45'),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[23, 24, 25], answer=24, correct_when='Shows 24 (the number cards): 24', tool={'k': 'convert', 'pair': 'd-h', 'rows': [1]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'clock', 'time': '3:00', 'to': '4:00'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'clock', 'time': '3:00', 'to': '3:30'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 60 − 35 with your number cards.', choices=[24, 25, 26], answer=25, correct_when='Shows 25 (the number cards): 25', tool={'k': 'grid', 'cols': 10, 'rows': 6}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'clock', 'time': '2:10', 'to': '2:40'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 25 + 12 with your number cards.', choices=[36, 37, 38], answer=37, correct_when='Shows 37 (the number cards): 25 + 12 = 37; 37 minutes', tool={'k': 'clock', 'time': '3:35', 'to': '4:12'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ hour and ... minutes.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '1 hour and ___ minutes.', 'choices': [24, 25, 26], 'answer': 25, 'card': 'number'}], correct_when='Says 1 hour and 25 minutes (or holds up the number cards): 1 hour and 25 minutes', tool={'k': 'clock', 'time': '1:20', 'to': '2:45'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[24, 25, 26], answer=25, correct_when='Shows 25 (the number cards): 25', tool={'k': 'clock', 'time': '5:25', 'to': '5:50'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 10 + 20 with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'clock', 'time': '3:50', 'to': '4:20'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False: 15 + 15 = 30 minutes (an hour has 60 minutes, not 100)', tool={'k': 'clock', 'time': '9:45', 'to': '10:15'}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): > (40 minutes > 35 minutes)', tool={'k': 'clock', 'time': '9:00', 'to': '9:40'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'clock', 'time': '6:00', 'to': '6:30'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[44, 45, 46], answer=45, correct_when='Shows 45 (the number cards): 45', tool={'k': 'clock', 'time': '1:05', 'to': '1:50'}),
        dict(mode='tap', card='word', prompt='Point to the right answer.', choices=['1 minute', '30 minutes', '1 hour', '100 minutes'], answer='1 hour', correct_when='Points to or taps 1 hour: c) 1 hour', tool={'k': 'clock', 'time': '7:00', 'to': '8:00'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 (the number cards): 35 (20 + 15)', tool={'k': 'clock', 'time': '7:40', 'to': '8:15'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[44, 45, 46], answer=45, correct_when='Shows 45 (the number cards): 45 (15 + 30)', tool={'k': 'clock', 'time': '11:45', 'to': '12:30'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ hour and ... minutes.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '1 hour and ___ minutes.', 'choices': [44, 45, 46], 'answer': 45, 'card': 'number'}], correct_when='Says 1 hour and 45 minutes (or holds up the number cards): 1 hour and 45 minutes', tool={'k': 'clock', 'time': '2:50', 'to': '4:35'}),
        dict(mode='point', prompt='Point to the longer movie.', correct_when='Points to A: 1 hour and 35 minutes. B: 1 hour and 45 minutes. Movie B is longer (by 10 minutes).', tool={'k': 'clock', 'time': '5:15', 'to': '6:50'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Huda right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No: 10 + 10 = 20 minutes', tool={'k': 'clock', 'time': '4:50', 'to': '5:10'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[45, 46, 47], answer=46, correct_when='Shows 46 (the number cards): 46 (25 + 21)'),
        dict(mode='point', prompt='Point to the longer time.', correct_when='Points to A (40 minutes; B is 35 minutes)'),
    ],
})
