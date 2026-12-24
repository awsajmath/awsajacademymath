"""Grade 2 · Minutes and seconds.
Sources: WRM Y3 Summer Block 3 (Time) Step 10 teaching slides, worksheet, answers, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). 1 minute = 60 seconds; minutes and seconds to seconds with a bar model of 60s (2 minutes and
17 seconds = 60 + 60 + 17 = 137 seconds); seconds to minutes and seconds (take away 60s); compare and order times
(the fewest seconds is the fastest); the "100 seconds in a minute" error. Simplified for Grade 2 (SPED / ELL): times up
to 5 minutes. CCSS 2.MD.C.7 as listed on the site. Test formats practised: 4-option multiple choice, True / False with
"Explain why", &lt; &gt; =, ordering, a 2-step word problem with a working grid. Pictures are our own: stopwatches with a
digital face, 60-second bar models, a race table. Year build yb49."""
from defs._yb49 import (N, attach, finish_warm, guide, gd, big, fr, choices, TF, wq, Wm, calc, mc, finish,
                        stopwatch, bar60, table)

CV = lambda rows: {"k": "convert", "pair": "min-s", "rows": rows}
BM = lambda parts, total: {"k": "barmodel", "mode": "partwhole", "whole": total, "parts": parts, "unit": "seconds"}
GR = {"k": "grid", "cols": 10, "rows": 6}

WARM4 = [
    calc("6 × 10 =", "60", "Multiply", "fluency"),
    Wm(wq("Count in 5s. Write the next number.", None, None) + fr("45, 50, {B}"), "55", "Count in 5s: 45, 50, ___", "Counting", "last week"),
    dict(q='<p class="big">60 + 17</p>', a="77", slide="60 + 17 = ___", strand="Add", when="last term", calc=True),
    Wm(wq("Complete.", None, None) + fr("1 day = {B} hours"), "24", "1 day = ___ hours", "Time", "last week"),
]

L = dict(
    id="G2_Minutes_and_seconds", warm_h=30, check_h=46,
    tools=["convert", "barmodel", "timer", "numberline"],
    grade="Grade 2",
    title="Minutes and seconds",
    ican="I can change minutes and seconds to seconds, and seconds to minutes and seconds.",
    ccss="2.MD.C.7",
    wrm="WRM Year 3 · Summer Block 3 · Step 10",
    prereq=[
        dict(q=wq("Count in 10s.", None, None) + fr("10, 20, 30, 40, 50, {B}"), a="60", slide="10, 20, 30, 40, 50, ___"),
        calc("60 + 60 =", "120", "Add", "check"),
        dict(q=wq("Circle the shorter time.", None, None) + choices(["1 second", "1 minute"]), a="1 second", slide="Which is shorter: 1 second or 1 minute?"),
    ],
    intro=dict(
        vocab=[("second", "a very short time: 1 clap"), ("minute", "60 seconds"), ("stopwatch", "a clock that times how long")],
        svg=bar60([60, 60, 17], top="2 minutes and 17 seconds", w=560),
        rule="1 minute = 60 seconds. Add 60 for each minute. Then add the extra seconds.",
        stem="___ minutes and ___ seconds = 60 + ___ = ___ seconds.",
    ),
    ido=[
        dict(prompt="Read the stopwatch. Write the time.", svg=stopwatch("01:40"), work=fr("{B} minute and {B} seconds"), a="1 minute and 40 seconds",
             notes="The number before the dots is minutes: 1. After the dots is seconds: 40."),
        dict(prompt="Change 2 minutes and 17 seconds to seconds.", wide=True, svg=bar60([60, 60, 17], w=560),
             work=fr("60 + 60 + 17 = {B} seconds"), a="137",
             notes="Each minute is a bar of 60. 2 minutes: 60 + 60 = 120. Add the 17 seconds: 137."),
        dict(prompt="Change 75 seconds to minutes and seconds.", wide=True, svg=bar60([60, 15], top="75 seconds", w=560),
             work=fr("75 seconds = {B} minute and {B} seconds"), a="1 minute and 15 seconds",
             notes="Take out 60 seconds: that is 1 minute. 75 − 60 = 15 seconds left."),
    ],
    wedo=[
        dict(prompt="Change 1 minute and 30 seconds to seconds.", svg=stopwatch("01:30"), work=fr("60 + 30 = {B} seconds"), a="90"),
        dict(prompt="Compare. Write &lt;, &gt; or =.", wide=True, svg=None, work=fr("1 minute and 23 seconds {B} 81 seconds"), a="> (83 > 81)"),
        dict(prompt="Huda says: “327 seconds is 3 minutes and 27 seconds.” Circle True or False. Explain why.", wide=True, svg=None,
             work=TF + fr("3 minutes = {B} seconds"), a="False: 3 minutes = 180 seconds, so 327 seconds = 5 minutes and 27 seconds"),
        dict(prompt="Order the race times. Write the names, fastest first.", wide=True,
             svg=table(["Name", "minutes", "seconds"], [["Ali", 1, 40], ["Sara", 1, 3], ["Omar", 1, 30]], cw=[150, 160, 160], fs=34, rh=58),
             work=fr("1st {B} &nbsp; 2nd {B} &nbsp; 3rd {B}"), a="Sara, Omar, Ali"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the seconds in 1 minute.", svg=None, work=fr("{B} seconds"), a="60"),
        dict(stars=1, prompt="Read the stopwatch. Write the time.", svg=stopwatch("03:25"), work=fr("{B} minutes and {B} seconds"), a="3 minutes and 25 seconds"),
        dict(stars=1, prompt="Change 2 minutes to seconds.", svg=bar60([60, 60], w=420), work=fr("60 + 60 = {B} seconds"), a="120"),
        dict(stars=2, prompt="Change 4 minutes and 42 seconds to seconds.", svg=None, work=fr("{B} seconds"), a="282 (240 + 42)"),
        dict(stars=2, prompt="Circle the time that is the same as 100 seconds.", svg=None,
             work=mc(["1 minute", "1 minute and 40 seconds", "2 minutes", "10 minutes"]), a="b) 1 minute and 40 seconds"),
        dict(stars=2, prompt="Compare. Write &lt;, &gt; or =.", wide=True, svg=None, work=fr("89 seconds {B} 1 minute and 34 seconds"), a="< (89 < 94)"),
        dict(stars=3, prompt="A ride lasts 137 seconds. Another ride lasts 2 minutes and 10 seconds. 1. Change 2 minutes and 10 seconds to seconds. 2. Find the longer ride.",
             multistep=True, work=True, a="130 seconds; the 137 second ride is longer (by 7 seconds)"),
        dict(stars=3, prompt="Omar says: “I won the race. My time was the highest.” Is Omar right? Explain why.", svg=None,
             work=choices(["Yes", "No"]) + fr("I know because ___."), a="No: the winner has the fewest seconds (the shortest time)"),
    ],
    exit=[
        dict(wide=True, prompt="Change 2 minutes and 17 seconds to seconds.", svg=None, work=fr("{B} seconds"), a="137"),
        dict(wide=True, prompt="Is 327 seconds 3 minutes and 27 seconds? Circle Yes or No.", svg=None, work=choices(["Yes", "No"]) + fr("327 seconds = {B} minutes and {B} seconds"),
             a="No: 5 minutes and 27 seconds"),
    ],
)
L["student_intro"] = "In this lesson we will learn that 1 minute is 60 seconds. We will change minutes to seconds."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a clock for box 2, base 10 for box 3 and a day time line for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 3 · Step 10 · Minutes and seconds"
L["guide_url"] = "https://drive.google.com/file/d/1EToUjnkrDxOpnd-kvGQlSM4zMYFbU9uP/view"
L["guide"] = guide(
    one="1 minute = 60 seconds, so we change minutes and seconds to seconds by adding 60 for each minute and then the extra seconds: “___ minutes and ___ seconds = 60 + ___ = ___ seconds.”",
    dnm="a minute is 60 seconds, not 100: 327 seconds is NOT 3 minutes and 27 seconds. Take out 60s, not 100s.",
    model="A bar model of 60s (one bar for each minute) and a yellow bar for the extra seconds. A stopwatch face (minutes : seconds).",
    avoid="Hours, minutes and seconds together; times over 10 minutes.",
    strands=["multiply (fluency)", "durations (last week)", "add (last term)", "days and hours (last week)"],
    checks=["10, 20 ... 60.", "60 + 60 = 120.", "1 second is shorter than 1 minute."],
    gate="if 60 + 60 is not secure, stay here: count in 60s with base 10 (6 tens each) first.",
    vocab=[("second", "a very short time"), ("minute", "60 seconds"), ("stopwatch", "a clock that times how long")],
    words=["“How many seconds in 1 minute?”", "“How many 60s? What is left?”", "“Who was fastest: the most or the fewest seconds?”"],
    routine="Read it, draw a 60 bar for each minute, add the extra seconds, say the sentence.",
    route=["Feel 1 second (1 clap) and 1 minute (sit quietly for 60 seconds).", "Read a stopwatch: minutes before the dots, seconds after.",
           "Minutes and seconds to seconds: 60 for each minute, then the rest.", "Seconds to minutes and seconds: take out 60s.",
           "Compare and order: change both to seconds first; the fastest is the fewest seconds.", "Huda’s mistake: 327 seconds is 5 minutes and 27 seconds."],
    ido_watch=["<b>Writes 2 minutes 17 as 217 seconds:</b> “Each minute is 60 seconds. Draw the 60 bars.”",
               "<b>Uses 100 seconds in a minute:</b> “Count in 10s to 60: that is 1 minute.”"],
    talk="Partner A says minutes and seconds, partner B draws the bar and says the seconds. Swap.",
    wedo_watch=["<b>Says the highest time won:</b> “The winner takes the least time.”",
                "<b>Compares 1 minute 23 seconds with 81 by the 23:</b> “Change it to seconds first: 83.”"],
    stuck="Give 60 bars cut from paper and a stopwatch. Build each minute as one 60 bar.",
    indep="Check every student's first ★ problem within 2 minutes. 60 bars on every desk. Read each question aloud.",
    skip="Protect: 1 minute = 60 seconds and minutes and seconds to seconds. Leave the ride problem and Explain items until the bar model is secure.",
    exits=["137: adds 60 + 60 + 17.", "No, 5 minutes and 27 seconds: uses 60, not 100."],
    show="Show the bar 60, 60, 17. “Why 60 and not 100?”",
    stems="“1 minute = 60 seconds.” “___ minutes and ___ seconds = ___ seconds.” “The fastest time is the fewest seconds.”",
    support="Paper 60 bars, a stopwatch or timer, base 10 (6 tens = 60).",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: second, minute, stopwatch.",
                      point="A second is very short; 60 seconds fill 1 minute, so each minute is a bar of 60 in the model.",
                      ell="Clap once: “1 second.” Sit for 1 minute on the timer: “1 minute.” Students echo.",
                      student="“1 minute is 60 seconds.” Rehearse: choral, partner, on your own.",
                      tier2="Start a timer; students count in 10s to 60 while it runs 1 minute.",
                      watch="Students who think a minute is 100 seconds. Response: “Watch the timer: 60, then a new minute.”")

attach(L, {
    "prereq": [
        N("In this problem we count in 10s.", "6 tens make 60: the seconds in 1 minute.", ["Count 10, 20, 30, 40, 50.", "1 more 10: 60.", "Write 60."],
          "Frame: “6 tens is 60.”", "Use 6 base 10 rods.", "Writing 100. Response: “Count only one more 10.”"),
        N("In this problem we add 60 and 60.", "6 tens and 6 tens are 12 tens: 120.", ["Add the tens: 12 tens.", "12 tens = 120.", "Write 120."],
          "Frame: “60 + 60 = 120.”", "Use 12 base 10 rods.", "Writing 1,200. Response: “12 tens is 120.”", tools=[GR]),
        N("In this problem we compare a second and a minute.", "A second is 1 clap; a minute is 60 claps, so a second is shorter.", ["Clap once: 1 second.", "A minute is 60 claps.", "Circle 1 second."],
          "Frame: “1 second is shorter than 1 minute.”", "Clap and use a timer.", "Circling 1 minute. Response: “Which takes less time?”"),
    ],
    "ido": [
        N("In this problem we read a stopwatch.", "Minutes are before the dots, seconds after the dots.", ["Find the dots.", "Read the minutes: 1.", "Read the seconds: 40."],
          "Frame: “1 minute and 40 seconds.”", "Cover the seconds, then the minutes.", "Writing 140 minutes. Response: “Before the dots is minutes.”",
          say="“Which number shows the minutes?”"),
        N("In this problem we change minutes and seconds to seconds.", "Each minute is a bar of 60: 60 + 60 = 120, then + 17 = 137.",
          ["Draw a 60 bar for each minute.", "Add: 60 + 60 = 120.", "Add the 17: 137."],
          "Frame: “2 minutes and 17 seconds = 137 seconds.”", "Use paper 60 bars.", "Writing 217. Response: “A minute is 60, not 100.”",
          tools=[BM([60, 60, 17], "?"), CV([1, 2])]),
        N("In this problem we change seconds to minutes and seconds.", "75 has one 60 inside it, and 15 is left.", ["Take out 60: 1 minute.", "75 − 60 = 15.", "Say 1 minute and 15 seconds."],
          "Frame: “75 seconds = 1 minute and 15 seconds.”", "Cut a 75 strip into 60 and 15.", "Writing 7 minutes 5 seconds. Response: “How many 60s in 75?”",
          tools=[BM([60, 15], 75), CV([1])]),
    ],
    "wedo": [
        N("In this problem we change to seconds.", "1 minute is 60; 60 + 30 = 90.", ["1 minute: 60.", "Add 30.", "Write 90."],
          "Frame: “1 minute and 30 seconds = 90 seconds.”", "Use a 60 bar and a 30 bar.", "Writing 130. Response: “1 minute is 60.”", tools=[BM([60, 30], "?")]),
        N("In this problem we compare times.", "Change to seconds: 60 + 23 = 83; 83 is more than 81.", ["Change 1 minute 23 to seconds: 83.", "Compare 83 and 81.", "Write &gt;."],
          "Frame: “83 seconds is more than 81 seconds.”", "Use the 60 bar.", "Writing &lt; (1 &lt; 81). Response: “Change to seconds first.”", tools=[CV([1])]),
        N("In this problem we check Huda’s idea.", "3 minutes is 180 seconds, not 300; 327 seconds is 5 minutes and 27 seconds.",
          ["3 × 60 = 180.", "Is 180 + 27 = 327? No.", "Circle False."],
          "Frame: “Huda is wrong because 1 minute is 60 seconds.”", "Count in 60s: 60, 120, 180, 240, 300.", "Agreeing. Response: “Is a minute 100 seconds?”",
          tools=[CV([1, 2, 3, 4, 5])]),
        N("In this problem we order race times.", "All are 1 minute, so compare the seconds: 3, 30, 40. Fewest is fastest.",
          ["All have 1 minute.", "Compare the seconds: 3, 30, 40.", "Fastest is Sara (3)."],
          "Frame: “Sara is first because her time is the shortest.”", "Point to the seconds column.", "Putting Ali first (most). Response: “The fastest takes the least time.”"),
    ],
    "youdo": [
        N("In this problem we write the fact.", "1 minute = 60 seconds.", ["Say the fact.", "Write 60."], "Frame: “1 minute = 60 seconds.”", "Count in 10s to 60.",
          "Writing 100. Response: “Count in 10s to 60.”", tell="“A minute is 60 seconds.”"),
        N("In this problem we read a stopwatch.", "3 before the dots is minutes; 25 after is seconds.", ["Find the dots.", "Minutes: 3.", "Seconds: 25."],
          "Frame: “3 minutes and 25 seconds.”", "Cover one side.", "Writing 325 seconds. Response: “Read each side.”", tell="“Minutes before the dots.”"),
        N("In this problem we change 2 minutes to seconds.", "2 bars of 60: 120.", ["2 bars of 60.", "60 + 60.", "Write 120."], "Frame: “2 minutes = 120 seconds.”",
          "Use 60 bars.", "Writing 200. Response: “60, not 100.”", tell="“Each minute is 60.”", tools=[CV([1, 2])]),
        N("In this problem we change 4 minutes and 42 seconds.", "4 × 60 = 240; + 42 = 282.", ["Count in 60s: 60, 120, 180, 240.", "Add 42.", "Write 282."],
          "Frame: “4 minutes and 42 seconds = 282 seconds.”", "Draw 4 bars of 60.", "Writing 442. Response: “Count in 60s.”",
          tell="“Count in 60s for the minutes.”", tools=[CV([1, 2, 3, 4]), BM([60, 60, 60, 60, 42], "?")]),
        N("In this problem we choose the match.", "100 = 60 + 40: 1 minute and 40 seconds.", ["Take out 60.", "40 left.", "Circle b."],
          "Frame: “100 seconds = 1 minute and 40 seconds.”", "Use a 60 bar.", "Circling 1 minute. Response: “Is 100 the same as 60?”",
          tell="“Read all 4 answers first.”", tools=[BM([60, 40], 100)]),
        N("In this problem we compare times.", "1 minute 34 = 94 seconds; 89 is less than 94.", ["Change to seconds: 94.", "Compare 89 and 94.", "Write &lt;."],
          "Frame: “89 seconds is less than 94 seconds.”", "Use the 60 bar.", "Writing &gt; (89 &gt; 34). Response: “Change to seconds first.”",
          tell="“Make the units the same first.”"),
        N("In this problem we do 2 steps.", "2 minutes and 10 seconds = 130 seconds; 137 is more, so the first ride is longer.",
          ["60 + 60 + 10 = 130.", "Compare 137 and 130.", "137 is longer by 7."], "Frame: “The 137 second ride is longer.”",
          "Draw the bars on the grid.", "Comparing 2 and 137. Response: “Change to seconds first.”", tell="“Do step 1, then step 2.”",
          reveals="Converts, then compares. Skip if overloaded.", tools=[CV([1, 2]), GR]),
        N("In this problem we check Omar’s idea.", "In a race the winner takes the least time, so the lowest time wins.", ["Think: who finishes first?", "The fewest seconds.", "Circle No."],
          "Frame: “Omar is wrong because the winner has the lowest time.”", "Act it out: a 5-second run and a 10-second run.", "Circling Yes. Response: “Who finished first?”",
          tell="“Fastest means the least time.”"),
    ],
    "exit": [
        N("In this problem we change to seconds.", "60 + 60 + 17 = 137.", ["Add 60 for each minute.", "Add 17."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 217. Note it.", reveals="Converts with 60."),
        N("In this problem we check 327 seconds.", "5 × 60 = 300; 327 = 5 minutes and 27 seconds, so No.", ["Count in 60s to 300.", "27 left.", "Circle No."],
          "Read the question aloud.", "Read aloud.", "Circling Yes. Note it.", reveals="Rejects 100 seconds in a minute."),
    ],
})
finish(L)


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W as Wn, warm, NL, CV, PW, EQ, ARR, BUN, CLK, HUND, TABLE, CMP


def _to_s(m, s):
    tot = 60 * m + s
    sixties = " + ".join(["60"] * m)
    return S([f"Make {m} strip{'s' if m > 1 else ''} of 60 cubes (1 minute each)" + (f" and a strip of {s} cubes." if s else "."),
              f"Count: {sixties}" + (f" + {s}" if s else "") + f" = {tot}."],
             [f"Draw {m} bar{'s' if m > 1 else ''} of 60" + (f" and a short bar of {s}." if s else "."), f"The whole bar is {tot} seconds."],
             "“Each minute is 60 seconds.”", [PW("?", [60] * m + ([s] if s else []), "seconds", answer=tot), CV("min-s", list(range(1, m + 1)))])


def _watch(m, s):
    return S(["Show a stopwatch. Point to the number before the dots: minutes.", f"Point to the number after the dots: seconds. {m} minute{'s' if m > 1 else ''} and {s} seconds."],
             [f"Write {m:02d}:{s:02d}. Label the left part min and the right part s."], "“Minutes before the dots. Seconds after the dots.”",
             [CV("min-s", list(range(1, m + 1))), NL(0, 60 * m + 60, 10, labels=[0, 60, 120, 180, 240][:m + 2], marks=[60 * m + s])])


sup(L, {
    "prereq": [
        S(["Make rods of 10 cubes. Add one rod at a time.", "Count in 10s: 10, 20 ... 60."], ["Draw a number line in 10s. Jump on to 60."],
          "“6 tens make 60.”", [NL(0, 60, 10, marks=[50, 60]), BUN(60)]),
        S(["Build 60 with 6 rods. Build 60 more.", "Count all the rods: 12 tens = 120."], ["Draw 2 bars of 60 end to end: 120."],
          "“6 tens and 6 tens is 12 tens.”", [PW("?", [60, 60], answer=120), BUN(120)]),
        S(["Clap once: about 1 second.", "Sit still while a timer runs 1 minute. It is much longer."], ["Draw a tiny bar for 1 second and a long bar of 60 for 1 minute."],
          "“1 minute is 60 seconds. 1 second is shorter.”", [CV("min-s", [1])]),
    ],
    "ido": [_watch(1, 40), _to_s(2, 17),
            S(["Count out 75 cubes. Take out a strip of 60: 1 minute.", "15 cubes are left: 15 seconds."], ["Draw a bar of 75. Cut off 60. 15 is left."],
              "“Take out 60 seconds. That is 1 minute.”", [PW(75, [60, 15], "seconds"), CV("min-s", [1])])],
    "wedo": [
        _to_s(1, 30),
        S(["Change 1 minute and 23 seconds: 60 + 23 = 83 seconds.", "Make towers of 83 and 81 cubes (or bars). 83 is taller."], ["Draw 2 bars: 83 and 81. 83 is longer: >."],
          "“Change to seconds. Then compare.”", [CMP("1 min 23 s", 83, "81 s", 81, "seconds"), CV("min-s", [1])]),
        S(["Make strips of 60: 60, 120, 180 for 3 minutes.", "327 needs 5 strips of 60 (300) and 27 more."], ["Draw jumps of 60 on a number line: 60, 120, 180, 240, 300.", "Then 27 more to 327."],
          "“3 minutes is only 180 seconds.”", [CV("min-s", [1, 2, 3, 4, 5]), NL(0, 360, 60, marks=[180, 300, 327])]),
        S(["Act it out: run 3 short races with a timer.", "The fewest seconds finishes first."], ["All are 1 minute. Draw bars for the seconds: 3, 30, 40.", "The shortest bar is the fastest."],
          "“Fastest means the shortest time.”", [TABLE(["minutes", "seconds"], ["Ali", "Sara", "Omar"], [[1, 40], [1, 3], [1, 30]], corner="Name")]),
    ],
    "youdo": [
        S(["Count to 60 while a timer runs 1 minute.", "1 minute is 60 seconds."], ["Draw 1 bar labeled 60 seconds = 1 minute."], "“60 seconds make 1 minute.”",
          [CV("min-s", [1, 2]), NL(0, 60, 10, marks=[60])]),
        _watch(3, 25), _to_s(2, 0), _to_s(4, 42),
        S(["Count out 100 cubes. Take out a strip of 60.", "40 are left: 1 minute and 40 seconds."], ["Draw a bar of 100. Cut off 60. 40 is left."],
          "“Take out 60 seconds: that is 1 minute.”", [PW(100, [60, 40], "seconds"), CV("min-s", [1])]),
        S(["Change 1 minute and 34 seconds: 60 + 34 = 94 seconds.", "Bars of 89 and 94: 94 is longer."], ["Draw 2 bars: 89 and 94. 89 is shorter: <."],
          "“Change to seconds. Then compare.”", [CMP("89 s", 89, "1 min 34 s", 94, "seconds"), CV("min-s", [1])]),
        S(["Change 2 minutes and 10 seconds: 60 + 60 + 10 = 130.", "Compare 137 and 130: 137 is longer by 7."], ["Draw bars of 137 and 130. The gap is 7."],
          "“Change to seconds. Then compare.”", [CMP("2 min 10 s", 130, "137 s", 137, "seconds", answer=7), CV("min-s", [1, 2])]),
        S(["Run a short race with 2 children and a timer.", "The winner stops the clock first: fewer seconds."], ["Draw 2 time bars. The shorter bar is the winner."],
          "“The winner takes the least time.”", [CMP("winner", 50, "second", 70, "seconds")]),
    ],
    "exit": [_to_s(2, 17),
             S(["Make strips of 60 cubes: 5 strips is 300.", "27 more: 327 = 5 minutes and 27 seconds."], ["Jump in 60s on a number line to 300, then 27 more."],
               "“How many 60s fit in 327?”", [CV("min-s", [1, 2, 3, 4, 5]), NL(0, 360, 60, marks=[300, 327])])],
})

warm(L, [
    Wn("In this box we find 6 × 10.", ["6 groups of 10.", "Count in 10s: 10, 20 ... 60.", "Write 60."],
       "6 × 10 is 6 tens: 60.", "Frame: “6 tens is ___.”", "Give 6 rods of 10 cubes.",
       "Writing 16 (6 + 10). Response: “6 groups of 10. Count in 10s.”", [BUN(60), EQ(6, 10)],
       S(["Lay out 6 rods of 10.", "Count in 10s: 10, 20 ... 60."], ["Draw 6 sticks. Write 10, 20 ... 60."], "“6 tens is 60.”", [BUN(60)])),
    Wn("In this box we count in 5s.", ["Say the numbers: 45, 50.", "Each time add 5.", "Next is 55."],
       "Counting in 5s on the clock: each number is 5 more.", "Frame: “After 50 comes ___.”", "Point to the 5-minute marks on a clock.",
       "Writing 51 (counting in 1s). Response: “We count in 5s. 50 and 5 more.”", [NL(30, 60, 5, marks=[55]), CLK("3:55", digital=False, hands=True)],
       S(["Move the long hand of a toy clock round: 45, 50, 55 minutes."], ["Draw a number line in 5s. Jump from 50 to 55."],
         "“5 more each time.”", [NL(30, 60, 5, marks=[45, 50, 55]), CLK("3:55", digital=False, hands=True)])),
    Wn("In this box we add 60 and 17.", ["60 is 6 tens.", "17 is 1 ten and 7 ones.", "7 tens and 7 ones: 77."],
       "Add the tens, then the ones.", "Frame: “6 tens and 1 ten is 7 tens.”", "Build 60 and 17 with base 10.",
       "Writing 67. Response: “17 has 1 ten. Count all the tens.”", [BUN(77), HUND([60, 70, 77])],
       S(["Build 60 with 6 rods. Add 1 rod and 7 cubes.", "Count: 7 tens and 7 ones."], ["Draw 6 sticks, then 1 stick and 7 dots.", "77."],
         "“Tens with tens. Ones with ones.”", [BUN(77)])),
    Wn("In this box we say how many hours are in 1 day.", ["A day is day time and night time.", "12 hours and 12 hours.", "Write 24."],
       "1 day is 24 hours: the hour hand goes around the clock 2 times.", "Frame: “1 day = 24 hours.”", "Turn a clock hand round twice: 12, then 12 more.",
       "Writing 12. Response: “12 for the day and 12 for the night.”", [CV("d-h", [1, 2])],
       S(["Turn the hour hand around a clock 2 times.", "Count the hours: 12 and 12 more, 24."], ["Draw a time line: 12 day hours, 12 night hours."],
         "“The hour hand goes around 2 times in a day.”", [CV("d-h", [1, 2]), PW(24, [12, 12], "hours")])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The unit table first, then a double number line (min and s), then the clock or bar.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "bundles", "tens": 6, "ones": 0}, {"k": "equalgroups", "groups": 6, "each": 10, "total": "?", "answer": 60}, {"k": "base10", "a": 60, "op": "show"}],
        [{"k": "numberline", "from": 30, "to": 60, "step": 5, "labels": "all", "marks": [55]}, {"k": "clock", "time": "3:55", "digital": False, "hands": True}, {"k": "pvchart", "digits": 55}],
        [{"k": "bundles", "tens": 7, "ones": 7}, {"k": "hundred", "shade": [60, 70, 77]}, {"k": "base10", "a": 60, "b": 17, "op": "+"}],
        [{"k": "convert", "pair": "d-h", "rows": [1, 2]}, {"k": "barmodel", "mode": "partwhole", "whole": 24, "parts": [12, 12], "unit": "hours"}, {"k": "partwhole", "whole": 24, "parts": [12, 12]}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all", "marks": [50, 60]}, {"k": "bundles", "tens": 6, "ones": 0}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [60, 60], "answer": 120}, {"k": "grid", "cols": 10, "rows": 6}, {"k": "bundles", "tens": 12, "ones": 0}],
        [{"k": "convert", "pair": "min-s", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 60, "step": 60, "label": "s"}, "pairs": [[1, 60]]}],
    ],
    "ido": [
        [{"k": "convert", "pair": "min-s", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 60, "step": 60, "label": "s"}, "pairs": [[1, 60]]}, {"k": "numberline", "from": 0, "to": 120, "step": 10, "labels": [0, 60, 120], "marks": [100]}],
        [{"k": "convert", "pair": "min-s", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 120, "step": 60, "label": "s"}, "pairs": [[1, 60], [2, 120]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [60, 60, 17], "unit": "seconds"}],
        [{"k": "convert", "pair": "min-s", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 60, "step": 60, "label": "s"}, "pairs": [[1, 60]]}, {"k": "barmodel", "mode": "partwhole", "whole": 75, "parts": [60, 15], "unit": "seconds"}],
    ],
    "wedo": [
        [{"k": "convert", "pair": "min-s", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 60, "step": 60, "label": "s"}, "pairs": [[1, 60]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [60, 30], "unit": "seconds"}],
        [{"k": "convert", "pair": "min-s", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 60, "step": 60, "label": "s"}, "pairs": [[1, 60]]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "1 min 23 s", "value": 83}, {"label": "81 s", "value": 81}], "diff": "?", "unit": "seconds"}],
        [{"k": "convert", "pair": "min-s", "rows": [1, 2, 3, 4, 5]}, {"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 300, "step": 60, "label": "s"}, "pairs": [[1, 60], [2, 120], [3, 180], [4, 240], [5, 300]]}, {"k": "numberline", "from": 0, "to": 360, "step": 60, "labels": "all", "marks": [180, 300, 327]}],
        [{"k": "datatable", "cols": ["minutes", "seconds"], "rows": ["Ali", "Sara", "Omar"], "data": [[1, 40], [1, 3], [1, 30]], "corner": "Name"}, {"k": "numberline", "from": 60, "to": 100, "step": 10, "labels": "all", "marks": [63, 90, 100], "label": "seconds"}, {"k": "convert", "pair": "min-s", "rows": [1, 2]}],
    ],
    "youdo": [
        [{"k": "convert", "pair": "min-s", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 120, "step": 60, "label": "s"}, "pairs": [[1, 60], [2, 120]]}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all", "marks": [60]}],
        [{"k": "convert", "pair": "min-s", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 180, "step": 60, "label": "s"}, "pairs": [[1, 60], [2, 120], [3, 180]]}, {"k": "numberline", "from": 0, "to": 240, "step": 10, "labels": [0, 60, 120, 180, 240], "marks": [205]}],
        [{"k": "convert", "pair": "min-s", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 120, "step": 60, "label": "s"}, "pairs": [[1, 60], [2, 120]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [60, 60], "unit": "seconds", "answer": 120}],
        [{"k": "convert", "pair": "min-s", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 240, "step": 60, "label": "s"}, "pairs": [[1, 60], [2, 120], [3, 180], [4, 240]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [60, 60, 60, 60, 42], "unit": "seconds"}],
        [{"k": "convert", "pair": "min-s", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 60, "step": 60, "label": "s"}, "pairs": [[1, 60]]}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [60, 40], "unit": "seconds"}],
        [{"k": "convert", "pair": "min-s", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 60, "step": 60, "label": "s"}, "pairs": [[1, 60]]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "89 s", "value": 89}, {"label": "1 min 34 s", "value": 94}], "diff": "?", "unit": "seconds"}],
        [{"k": "convert", "pair": "min-s", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 120, "step": 60, "label": "s"}, "pairs": [[1, 60], [2, 120]]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "2 min 10 s", "value": 130}, {"label": "137 s", "value": 137}], "diff": "?", "unit": "seconds", "answer": 7}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "winner", "value": 50}, {"label": "second", "value": 70}], "diff": "?", "unit": "seconds"}, {"k": "barbuilder", "story": "Omar says: “I won the race. My time was the highest.” Is Omar right? Explain why.", "target": {"mode": "compare", "bars": [{"label": "winner", "value": 50}, {"label": "second", "value": 70}], "diff": "?", "unit": "seconds"}}],
    ],
    "exit": [
        [{"k": "convert", "pair": "min-s", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 120, "step": 60, "label": "s"}, "pairs": [[1, 60], [2, 120]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [60, 60, 17], "unit": "seconds", "answer": 137}],
        [{"k": "convert", "pair": "min-s", "rows": [1, 2, 3, 4, 5]}, {"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 300, "step": 60, "label": "s"}, "pairs": [[1, 60], [2, 120], [3, 180], [4, 240], [5, 300]]}, {"k": "numberline", "from": 0, "to": 360, "step": 60, "labels": "all", "marks": [300, 327]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ([{"k": "base10", "a": 60, "op": "show"}, {"k": "pvchart", "digits": 60}], {"k": "bundles", "tens": 6, "ones": 0}),
        ({"k": "clock", "time": "3:55", "digital": False, "hands": True}, {"k": "numberline", "from": 30, "to": 60, "step": 5, "labels": "all", "marks": [55]}),
        ([{"k": "base10", "a": 60, "b": 17, "op": "+"}, {"k": "pvchart", "digits": 60}], {"k": "bundles", "tens": 7, "ones": 7}),
        ({"k": "convert", "pair": "d-h", "rows": [1, 2]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "days"}, "bottom": {"from": 0, "to": 48, "step": 24, "label": "hours"}, "pairs": [[1, 24], [2, 48]]}, {"k": "convert", "pair": "d-h", "rows": [1, 2]}]),
    ],
    "prereq": [
        ({"k": "bundles", "tens": 6, "ones": 0}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all", "marks": [50, 60]}),
        ({"k": "bundles", "tens": 12, "ones": 0}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [60, 60], "answer": 120}),
        ({"k": "convert", "pair": "min-s", "rows": [1]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 60, "step": 60, "label": "s"}, "pairs": [[1, 60]]}, {"k": "convert", "pair": "min-s", "rows": [1]}]),
    ],
    "ido": [
        ({"k": "convert", "pair": "min-s", "rows": [1]}, {"k": "numberline", "from": 0, "to": 120, "step": 10, "labels": [0, 60, 120], "marks": [100]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [60, 60, 17], "unit": "seconds", "answer": 137}, {"k": "convert", "pair": "min-s", "rows": [1, 2]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 75, "parts": [60, 15], "unit": "seconds"}, {"k": "convert", "pair": "min-s", "rows": [1]}),
    ],
    "wedo": [
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [60, 30], "unit": "seconds", "answer": 90}, {"k": "convert", "pair": "min-s", "rows": [1]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "1 min 23 s", "value": 83}, {"label": "81 s", "value": 81}], "diff": "?", "unit": "seconds"}, {"k": "convert", "pair": "min-s", "rows": [1]}),
        ({"k": "convert", "pair": "min-s", "rows": [1, 2, 3, 4, 5]}, {"k": "numberline", "from": 0, "to": 360, "step": 60, "labels": "all", "marks": [180, 300, 327]}),
        ({"k": "convert", "pair": "min-s", "rows": [1]}, {"k": "numberline", "from": 60, "to": 100, "step": 10, "labels": "all", "marks": [63, 90, 100], "label": "seconds"}),
    ],
    "youdo": [
        ({"k": "convert", "pair": "min-s", "rows": [1, 2]}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all", "marks": [60]}),
        ({"k": "convert", "pair": "min-s", "rows": [1, 2, 3]}, {"k": "numberline", "from": 0, "to": 240, "step": 10, "labels": [0, 60, 120, 180, 240], "marks": [205]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [60, 60], "unit": "seconds", "answer": 120}, {"k": "convert", "pair": "min-s", "rows": [1, 2]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [60, 60, 60, 60, 42], "unit": "seconds", "answer": 282}, {"k": "convert", "pair": "min-s", "rows": [1, 2, 3, 4]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [60, 40], "unit": "seconds"}, {"k": "convert", "pair": "min-s", "rows": [1]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "89 s", "value": 89}, {"label": "1 min 34 s", "value": 94}], "diff": "?", "unit": "seconds"}, {"k": "convert", "pair": "min-s", "rows": [1]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "2 min 10 s", "value": 130}, {"label": "137 s", "value": 137}], "diff": "?", "unit": "seconds", "answer": 7}, {"k": "convert", "pair": "min-s", "rows": [1, 2]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "winner", "value": 50}, {"label": "second", "value": 70}], "diff": "?", "unit": "seconds"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "winner", "value": 50}, {"label": "second", "value": 70}], "diff": "?", "unit": "seconds"}),
    ],
    "exit": [
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [60, 60, 17], "unit": "seconds", "answer": 137}, {"k": "convert", "pair": "min-s", "rows": [1, 2]}),
        ({"k": "convert", "pair": "min-s", "rows": [1, 2, 3, 4, 5]}, {"k": "numberline", "from": 0, "to": 360, "step": 60, "labels": "all", "marks": [300, 327]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 × 10 with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'bundles', 'tens': 6, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[54, 55, 56], answer=55, correct_when='Shows 55 (the number cards): 55', tool={'k': 'numberline', 'from': 30, 'to': 60, 'step': 5, 'labels': 'all', 'marks': [55]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 60 + 17 with your number cards.', choices=[76, 77, 78], answer=77, correct_when='Shows 77 (the number cards): 77', tool={'k': 'bundles', 'tens': 7, 'ones': 7}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[23, 24, 25], answer=24, correct_when='Shows 24 (the number cards): 24', tool={'k': 'convert', 'pair': 'd-h', 'rows': [1, 2]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'numberline', 'from': 0, 'to': 60, 'step': 10, 'labels': 'all', 'marks': [50, 60]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 60 + 60 with your number cards.', choices=[110, 120, 130], answer=120, correct_when='Shows 120 (number cards, arrow cards or base ten): 120', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [60, 60], 'answer': 120}),
        dict(mode='hold_up', card='word', prompt='Show the card: 1 second or 1 minute?', choices=['1 second', '1 minute'], answer='1 second', correct_when='Shows 1 second: 1 second', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ minute and ... seconds.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '1 minute and ___ seconds.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}], correct_when='Says 1 minute and 40 seconds (or holds up the number cards): 1 minute and 40 seconds', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 60 + 60 + 17 with your number cards.', choices=[136, 137, 138], answer=137, correct_when='Shows 137 (number cards, arrow cards or base ten): 137', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1, 2]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ minute and ... seconds.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '1 minute and ___ seconds.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}], correct_when='Says 1 minute and 15 seconds (or holds up the number cards): 1 minute and 15 seconds', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 60 + 30 with your number cards.', choices=[80, 90, 100], answer=90, correct_when='Shows 90 (the number cards): 90', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1]}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): > (83 > 81)', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False: 3 minutes = 180 seconds, so 327 seconds = 5 minutes and 27 seconds', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1, 2, 3, 4, 5]}),
        dict(mode='say', prompt='Tell me the order, from the start.', frame='___, then ___, then ___.', correct_when='Says it (or points while the adult says it): Sara, Omar, Ali', tool={'k': 'datatable', 'cols': ['minutes', 'seconds'], 'rows': ['Ali', 'Sara', 'Omar'], 'data': [[1, 40], [1, 3], [1, 30]], 'corner': 'Name'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1, 2]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ minutes and ... seconds.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 minutes and ___ seconds.', 'choices': [24, 25, 26], 'answer': 25, 'card': 'number'}], correct_when='Says 3 minutes and 25 seconds (or holds up the number cards): 3 minutes and 25 seconds', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1, 2, 3]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 60 + 60 with your number cards.', choices=[110, 120, 130], answer=120, correct_when='Shows 120 (number cards, arrow cards or base ten): 120', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1, 2]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[281, 282, 283], answer=282, correct_when='Shows 282 (number cards, arrow cards or base ten): 282 (240 + 42)', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1, 2, 3, 4]}),
        dict(mode='point', prompt='Point to the time that is the same as 100 seconds.', correct_when='Points to b) 1 minute and 40 seconds', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1]}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): < (89 < 94)', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to part 1 with your number cards.', choices=[120, 130, 140], answer=130, correct_when='Shows 130 seconds (number cards, arrow cards or base ten): 130 seconds; the 137 second ride is longer (by 7 seconds)', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1, 2]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Omar right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No: the winner has the fewest seconds (the shortest time)', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'winner', 'value': 50}, {'label': 'second', 'value': 70}], 'diff': '?', 'unit': 'seconds'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[136, 137, 138], answer=137, correct_when='Shows 137 (number cards, arrow cards or base ten): 137', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1, 2]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is 327 seconds 3 minutes and 27 seconds?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No: 5 minutes and 27 seconds', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1, 2, 3, 4, 5]}),
    ],
})
