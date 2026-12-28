"""Grade 3 · Hours, minutes and seconds.
Sources: WRM Y4 Summer Block 3 (Time) Step 2 teaching slides and its Guide D teaching guide (Curriculum Hub).
1 minute = 60 seconds, 1 hour = 60 minutes, 1 day = 24 hours; convert a bigger unit to a smaller one by multiplying
(3 minutes = 60 × 3 = 180 seconds) and back by dividing (360 seconds ÷ 60 = 6 minutes); compare times in one unit.
CCSS test type added (MD test Q1, 3.MD.A.1): elapsed time across the hour (11:49 and 52 minutes later = 12:41), on a
time line and by drawing the hands. Test formats: 4-option multiple choice, True / False, compare, "Explain why".
Simplified for Grade 3 (SPED / ELL). Pictures are our own. Year build yb56."""
from defs._yb56 import (N, attach, finish_warm, guide, gd, big, fr, choices, TF, wq, Wm, calc, mc, clock, table, tline,
                        tools_clock as CL)

CV = lambda pair, rows=None: {"k": "convert", "pair": pair, **({"rows": rows} if rows else {})}
NL = lambda a, b, jumps=None: {"k": "numberline", "from": a, "to": b, "step": 5, "labels": "none", **({"jumps": jumps} if jumps else {})}
MS = lambda h, m: table(["minutes", "seconds"], [["1", "60"], ["2", "120"], [str(h), "?"]], cw=[190, 190], rh=60, fs=34)

WARM4 = [
    calc("6 × 7 =", "42", "Multiply", "fluency"),
    Wm(wq("Write the time.", clock(4, 35, r=96), "{B}"), "4:35", "What time does the clock show?", "Time", "last term"),
    Wm(wq("Find the perimeter. The rectangle is 6 cm long and 4 cm wide.", None, "{B} cm"), "20", "Perimeter of a 6 cm by 4 cm rectangle?",
       "Perimeter", "last month"),
    dict(q='<p class="big">456 + 275 =</p>', a="731", slide="456 + 275 = ___", strand="Add 3-digit numbers", when="last term", calc=True),
]

L = dict(
    id="G3_Hours_minutes_and_seconds", warm_h=30, check_h=46,
    tools=["clock", "convert", "numberline", "multchart", "grid"],
    grade="Grade 3",
    title="Hours, minutes and seconds",
    ican="I can convert between hours, minutes and seconds.",
    ccss="3.MD.A.1",
    wrm="WRM Year 4 · Summer Block 3 · Step 2",
    prereq=[
        dict(q=wq("Write the minutes in 1 hour.", None, "{B} minutes"), a="60", slide="How many minutes are in 1 hour?"),
        dict(q='<p class="big">6 × 60 =</p>', a="360", slide="6 × 60 = ___", calc=True),
        dict(q=wq("Write the time.", clock(3, 10, r=96), "{B}"), a="3:10", slide="What time does the clock show?"),
    ],
    intro=dict(
        vocab=[("second", "a very short time: 60 seconds make 1 minute"), ("minute", "60 minutes make 1 hour"),
               ("convert", "change to another unit")],
        svg=MS(3, 0),
        rule="1 minute = 60 seconds. 1 hour = 60 minutes. 1 day = 24 hours. Big unit to small unit: multiply. Small unit to big unit: divide.",
        stem="1 minute = 60 seconds, so 3 minutes = 60 × 3 = 180 seconds.",
    ),
    ido=[
        dict(prompt="Convert 3 minutes to seconds.", svg=MS(3, 0), work=fr("3 minutes = {B} seconds"), a="180",
             notes="1 minute is 60 seconds. 3 minutes is 3 lots of 60: 60 × 3 = 180 seconds."),
        dict(prompt="Convert 360 seconds to minutes.", svg=table(["seconds", "minutes"], [["60", "1"], ["120", "2"], ["360", "?"]], cw=[190, 190], rh=60, fs=34),
             work=fr("360 seconds = {B} minutes"), a="6", notes="Count the 60s in 360: 360 ÷ 60 = 6. 6 × 6 = 36, so 6 × 60 = 360."),
        dict(wide=True, prompt="It is 11:49. Find the time 52 minutes later.",
             svg=tline([(0, "11:49"), (.21, "12:00"), (1, "")], [(0, 1, "+11 min"), (1, 2, "+41 min")]),
             work=fr("52 minutes later it is {B}"), a="12:41", notes="Jump to the next o'clock first: 11:49 + 11 minutes = 12:00. 52 − 11 = 41 more minutes: 12:41."),
    ],
    wedo=[
        dict(prompt="Convert 4 hours to minutes.", svg=table(["hours", "minutes"], [["1", "60"], ["2", "120"], ["4", "?"]], cw=[190, 190], rh=60, fs=34),
             work=fr("4 hours = {B} minutes"), a="240"),
        dict(prompt="Circle the longer time.", svg=None, work=choices(["200 minutes", "3 hours"]), a="200 minutes (3 hours = 180 minutes)"),
        dict(prompt="It is 11:49. Draw the hands to show the time 52 minutes later.", svg=clock(None, r=120, write=True), work="", multistep=True,
             a="12:41: hour hand between 12 and 1, closer to 1. Minute hand just past 8 (41 minutes)."),
        dict(prompt="Ebtisam says: “1 minute = 100 seconds.” Circle True or False.", svg=None, work=TF,
             a="False. 1 minute = 60 seconds."),
    ],
    youdo=[
        dict(stars=1, prompt="Convert 2 minutes to seconds.", svg=None, work=fr("2 minutes = {B} seconds"), a="120"),
        dict(stars=1, prompt="Convert 3 days to hours.", svg=None, work=fr("3 days = {B} hours"), a="72"),
        dict(stars=1, prompt="Circle the time it takes to brush your teeth.", svg=None, work=choices(["2 seconds", "2 minutes", "2 hours"]), a="2 minutes"),
        dict(stars=2, prompt="Convert 300 seconds to minutes.", svg=None, work=fr("300 seconds = {B} minutes"), a="5"),
        dict(stars=2, wide=True, prompt="Compare. Write &lt;, &gt; or =.", svg=None, work=fr("4 minutes {B} 250 seconds"), a="< (4 minutes = 240 seconds)"),
        dict(stars=2, prompt="Which is the same as 2 hours? Circle one.", svg=None, work=mc(["20 minutes", "100 minutes", "120 minutes", "200 minutes"]),
             a="c) 120 minutes"),
        dict(stars=3, prompt="A class starts at 9:45. It lasts 50 minutes. Find the time it ends.", svg=None, work=True, multistep=True,
             a="9:45 + 15 minutes = 10:00. 50 − 15 = 35. 10:00 + 35 minutes = 10:35."),
        dict(stars=3, prompt="Mo says: “90 seconds is longer than 2 minutes.” Explain why Mo is wrong.", svg=None,
             work=fr("2 minutes = {B} seconds.") + fr("90 seconds is {B} than 2 minutes."), a="120; shorter (90 < 120)"),
    ],
    exit=[
        dict(prompt="Convert 4 minutes to seconds.", svg=None, work=fr("4 minutes = {B} seconds"), a="240"),
        dict(prompt="Circle the longer time.", svg=None, work=choices(["360 seconds", "5 minutes"]), a="360 seconds (6 minutes)"),
    ],
)
L["student_intro"] = "In this lesson we will change hours to minutes and minutes to seconds. We will compare times."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a clock for box 2, the rectangle drawn for box 3 and grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 3 · Step 2 · Hours, minutes and seconds"
L["guide_url"] = "https://drive.google.com/file/d/1f_0q7PFZkNtMLeCx2FCz4Xk-pucKwUQa/view"
L["guide"] = guide(
    one="1 minute = 60 seconds, 1 hour = 60 minutes and 1 day = 24 hours; to change a big unit to a small one we multiply: “1 minute = 60 seconds, so 3 minutes = 60 × 3 seconds.”",
    dnm="Time is not base 10: 60 seconds make a minute, not 100. Change both times to one unit before you compare them.",
    model="A conversion table (ladder): 1 minute = 60 seconds on top, then × 2, × 3 down the rows. A time line with a jump to the next o'clock for elapsed time.",
    avoid="100 seconds in a minute. Adding (60 + 3) instead of multiplying (60 × 3). The 24-hour clock (later step).",
    strands=["multiply (fluency)", "time (last term)", "perimeter (last month)", "add 3-digit numbers (last term)"],
    checks=["1 hour = 60 minutes.", "6 × 60 = 360.", "Reads 3:10 on a clock."],
    gate="if a student says a minute has 100 seconds, stop: count 60 seconds together with a timer before any converting.",
    vocab=[("second", "a very short time: 60 seconds make 1 minute"), ("minute", "60 minutes make 1 hour"), ("convert", "change to another unit")],
    words=["“How many seconds are in 1 minute? How many minutes in 1 hour?”", "“1 minute is 60 seconds, so 3 minutes is 60 × 3.”",
           "“Big unit to small unit: multiply. Small unit to big unit: divide.”", "“Change both to the same unit. Then compare.”"],
    routine="Find the fact (60 or 24), decide multiply or divide, work it out, say the sentence.",
    route=["Recall the 3 facts: 60 seconds, 60 minutes, 24 hours.", "Feel a minute: eyes closed, then sort jobs by how long they take.",
           "Big to small: multiply by the fact (3 minutes = 180 seconds).", "Small to big: divide by the fact (360 seconds = 6 minutes).",
           "Compare: change to one unit first.", "Elapsed time: jump to the next o'clock, then on."],
    ido_watch=["<b>Uses 100:</b> “Time is not 100s. 60 seconds make 1 minute. Count in 60s.”",
               "<b>Adds 60 + 3:</b> “3 minutes is 3 lots of 60, so 60 × 3.”"],
    talk="Partner A reads the time, partner B says “Big to small, so I multiply” (or divide). Swap for the next one.",
    wedo_watch=["<b>Circles 3 hours (3 looks small):</b> “Change 3 hours to minutes first: 180.”",
                "<b>Draws the minute hand on 41:</b> “The minute hand points to the 8 and 1 more mark: 41 minutes.”"],
    stuck="Give the fact first (“1 hour = 60 minutes”), then ask: “Multiply or divide?” Use smaller numbers (2 minutes) first.",
    indep="Check every student's first ★ problem within 2 minutes. Keep the 3 facts on the board. Read each question aloud.",
    skip="Protect: the 3 facts, convert both ways, compare in one unit. Leave the elapsed time ★★★ problem until converting is secure.",
    exits=["4 minutes = 240 seconds: multiplies by 60.", "360 seconds is longer than 5 minutes: converts to compare."],
    show="“200 minutes or 3 hours: which is longer? Prove it.” (3 hours = 180 minutes, so 200 minutes.)",
    stems="“1 minute = 60 seconds, so ___ minutes = 60 × ___ = ___ seconds.” “To change seconds to minutes I divide by 60.”",
    support="A timer, a geared clock, the conversion table strip, a multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: second, minute, convert.",
                      point="Time units go up in 60s and 24s, not 10s; the table shows 1 minute = 60 seconds, so each extra minute adds another 60.",
                      ell="Clap 1 time a second for 10 seconds: “second”. Point to the table: “convert”. Students echo.",
                      student="“1 minute = 60 seconds, so 3 minutes = 180 seconds.” Rehearse: choral, partner, on your own.",
                      tier2="Run a 60-second timer while students count; then fill the table row by row with counters in groups of 60.",
                      watch="Students who think there are 100 seconds in a minute. Response: “Watch the timer: 60 seconds, then 1 minute.”")

_NOTES = {
    "prereq": [
        N("In this problem we recall a time fact.", "The minute hand goes around the clock once in 1 hour: 60 minutes.", ["Count in 5s around the clock.", "Write 60."],
          "Frame: “1 hour = 60 minutes.”", "Count the 5s on a clock face with a finger.", "Writing 100. Response: “Count in 5s around the clock: 60.”", tools=[CL("3:00", "4:00")]),
        N("In this problem we multiply by 60.", "6 × 6 = 36, so 6 × 60 is 10 times as much: 360.", ["Find 6 × 6 = 36.", "6 × 60 is 36 tens.", "Write 360."],
          "Frame: “6 × 6 = 36, so 6 × 60 = 360.”", "Use the multiplication chart for 6 × 6.", "Writing 36. Response: “It is 6 × 60, not 6 × 6.”", tools=[{"k": "multchart", "col": 6, "hit": [6, 6]}, {"k": "equalgroups", "groups": 6, "each": 60}]),
        N("In this problem we read a clock.", "The hour hand is just past 3; the minute hand on 2 is 10 minutes past.", ["Read the hour hand.", "Count the minutes in 5s.", "Write 3:10."],
          "Frame: “The time is 3:10.”", "Count in 5s with a finger.", "Writing 2:10. Response: “The short hand shows the hour.”", tools=[CL("3:10")]),
    ],
    "ido": [
        N("In this problem we change minutes to seconds.", "Each minute is 60 seconds, so 3 minutes is 3 lots of 60: 180.", ["1 minute = 60 seconds.", "Big to small: multiply.", "60 × 3 = 180."],
          "Frame: “1 minute = 60 seconds, so 3 minutes = 180 seconds.”", "Fill the table: 60, 120, 180, adding 60 each row.", "Writing 63 (60 + 3). Response: “3 lots of 60, so multiply.”",
          say="“1 minute is 60 seconds, so 3 minutes is 60 × 3.”", tools=[CV("min-s", [1, 2, 3])]),
        N("In this problem we change seconds to minutes.", "Small unit to big unit: divide; 360 has six 60s, so 6 minutes.", ["60 seconds = 1 minute.", "Small to big: divide.", "360 ÷ 60 = 6."],
          "Frame: “To change seconds to minutes I divide by 60.”", "Count up in 60s to 360 on fingers: 6 fingers.", "Multiplying (21,600). Response: “Minutes are bigger, so there are fewer of them.”",
          tools=[CV("min-s", [1, 2, 6])]),
        N("In this problem we find a time later.", "Jump to the next o'clock first (11 minutes to 12:00), then the rest (41 minutes): 12:41.", ["11:49 to 12:00 is 11 minutes.", "52 − 11 = 41.", "12:00 + 41 minutes = 12:41."],
          "Frame: “First I jump to ___ o'clock. Then I add ___ more minutes.”", "Use the time line; count on the clock in 1s from 11:49 to 12:00.", "Writing 11:101. Response: “60 minutes make the next hour.”",
          student="“11:49 and 52 minutes is 12:41.”", tools=[CL("11:49", "12:41"), NL(0, 60, [[0, 11, "+11"], [11, 52, "+41"]])]),
    ],
    "wedo": [
        N("In this problem we change hours to minutes.", "Each hour is 60 minutes, so 4 hours is 4 lots of 60: 240.", ["1 hour = 60 minutes.", "Multiply: 60 × 4.", "Write 240."],
          "Frame: “1 hour = 60 minutes, so 4 hours = 240 minutes.”", "Fill the table row by row: 60, 120, 180, 240.", "Writing 64. Response: “4 lots of 60.”", tools=[CV("h-min", [1, 2, 4])]),
        N("In this problem we compare 2 times.", "Change to one unit: 3 hours = 180 minutes, and 200 > 180.", ["Change 3 hours to minutes: 180.", "Compare 200 and 180.", "Circle 200 minutes."],
          "Frame: “3 hours = 180 minutes. 200 is more than 180.”", "Give the table for hours to minutes.", "Circling 3 hours. Response: “Change both to minutes first.”", tools=[CV("h-min", [1, 2, 3])]),
        N("In this problem we draw the time 52 minutes later.", "11:49 + 11 minutes = 12:00, + 41 more = 12:41; the minute hand is 1 mark past the 8.", ["Jump to 12:00: 11 minutes.", "Add 41 more: 12:41.", "Draw the long hand just past 8, the short hand between 12 and 1."],
          "Frame: “The time is 12:41.”", "Work on the grid with a time line first; use a geared clock.", "Hour hand on 11. Response: “It is after 12:00, so the hour hand is between 12 and 1.”",
          tools=[CL("11:49", "12:41")]),
        N("In this problem we check Ebtisam's idea.", "A minute is 60 seconds, not 100; time is not base 10.", ["Recall: 1 minute = 60 seconds.", "Circle False."],
          "Frame: “False. 1 minute is 60 seconds.”", "Run a timer for 1 minute and count.", "Circling True. Response: “Watch the timer: how many seconds?”", tools=[CL("3:00", "3:01")]),
    ],
    "youdo": [
        N("In this problem we change minutes to seconds.", "2 lots of 60 seconds: 120.", ["1 minute = 60 seconds.", "Multiply: 60 × 2.", "Write 120."], "Frame: “2 minutes = 120 seconds.”",
          "Count in 60s on fingers.", "Writing 62. Response: “2 lots of 60.”", tell="“Big unit to small unit: multiply.”", tools=[CV("min-s", [1, 2])]),
        N("In this problem we change days to hours.", "1 day is 24 hours, so 3 days is 24 × 3 = 72.", ["1 day = 24 hours.", "Multiply: 24 × 3.", "Write 72."], "Frame: “3 days = 72 hours.”",
          "Add 24 + 24 + 24 on the grid.", "Writing 27. Response: “3 lots of 24.”", tell="“1 day is 24 hours, not 60.”", tools=[CV("d-h", [1, 2, 3])]),
        N("In this problem we choose a sensible time.", "Brushing teeth takes a few minutes: seconds is too short, hours too long.", ["Think: how long do I brush?", "Circle 2 minutes."],
          "Act it out with a timer for 2 minutes.", "Give 3 picture cards: a blink, brushing, a school day.", "Circling 2 hours. Response: “Is that the whole morning?”", tell="“Think about how long it really takes.”",
          tools=[{"k": "timer"}]),
        N("In this problem we change seconds to minutes.", "300 has five 60s: 300 ÷ 60 = 5 minutes.", ["Small to big: divide.", "300 ÷ 60 = 5.", "Write 5."], "Frame: “300 seconds = 5 minutes.”",
          "Count up in 60s: 60, 120, 180, 240, 300.", "Writing 3. Response: “Count in 60s, not 100s.”", tell="“Small unit to big unit: divide by 60.”", tools=[CV("min-s", [1, 2, 3, 4, 5])]),
        N("In this problem we compare 2 times.", "4 minutes = 240 seconds, and 240 &lt; 250.", ["Change 4 minutes to seconds: 240.", "Compare 240 and 250.", "Write &lt;."], "Frame: “240 is less than 250.”",
          "Give the table for minutes to seconds.", "Writing > (4 > 250 is not compared). Response: “Change to seconds first.”", tell="“Same unit first. Then compare.”", tools=[CV("min-s", [1, 2, 3, 4])]),
        N("In this problem we choose the same time.", "2 hours = 60 × 2 = 120 minutes.", ["1 hour = 60 minutes.", "60 × 2 = 120.", "Circle c."], "Frame: “2 hours = 120 minutes.”",
          "Cross out answers that are not 60 + 60.", "Circling 200 (2 hundreds). Response: “Time is not 100s.”", tell="“Read all 4 answers before you circle.”", tools=[CV("h-min", [1, 2])]),
        N("In this problem we find an end time.", "Jump to the next o'clock (15 minutes to 10:00), then 35 more: 10:35.", ["9:45 + 15 minutes = 10:00.", "50 − 15 = 35.", "10:00 + 35 minutes = 10:35."],
          "Frame: “First I jump to 10:00. Then I add 35 more minutes.”", "Draw a time line on the grid; count on a geared clock.", "Writing 9:95. Response: “60 minutes make the next hour.”",
          tell="“Jump to the o'clock first.”", reveals="Elapsed time across the hour. Skip if overloaded.", tools=[CL("9:45", "10:35"), NL(0, 60, [[0, 15, "+15"], [15, 50, "+35"]])]),
        N("In this problem Mo is wrong.", "2 minutes = 120 seconds; 90 is less than 120, so 90 seconds is shorter.", ["Change 2 minutes to seconds: 120.", "Compare 90 and 120.", "Write shorter."],
          "Frame: “90 seconds is shorter than 2 minutes.”", "Run a timer to 90 seconds and to 2 minutes.", "Agreeing with Mo (90 > 2). Response: “Same unit first.”",
          tell="“Change to seconds. Then explain.”", reveals="Explains a comparison. Skip if overloaded.", tools=[CV("min-s", [1, 2])]),
    ],
    "exit": [
        N("In this problem we convert minutes.", "4 lots of 60: 240.", ["Multiply 60 × 4."], "Read the question aloud.", "Read aloud; no prompting.", "Writing 64 or 400. Note it.",
          reveals="Multiplies by 60.", tools=[CV("min-s", [1, 2, 4])]),
        N("In this problem we compare times.", "360 seconds = 6 minutes, longer than 5 minutes.", ["Change 360 seconds to minutes.", "Compare."], "Read the question aloud.",
          "Read aloud.", "Circling 5 minutes. Note it.", reveals="Converts to one unit to compare.", tools=[CV("min-s", [1, 5, 6])]),
    ],
}

# Visual / concrete support card for every problem (27 Nov), in the order of the lists above.
SP = lambda c, v, say, ideas, tools: dict(concrete=c, visual=v, say=say, ideas=ideas, tools=tools)
EG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e}
_SUP = {
    "prereq": [
        SP(["Move the minute hand of a geared clock once around.", "Count in 5s on each number: 5, 10 ... 60."], ["Draw a clock face.", "Write 5, 10, 15 ... 60 around it."],
           "“The minute hand goes around once in 1 hour: 60 minutes.”", "Count in 5s on fingers 12 times.", [CL("3:00", "4:00")]),
        SP(["Make 6 groups of 6 tens with ten rods.", "Count the tens: 36 tens.", "36 tens is 360."], ["Draw 6 bars of 60.", "Count in 60s: 60, 120 ... 360."],
           "“6 × 6 = 36, so 6 × 60 = 36 tens = 360.”", "Do 6 × 6 first.", [EG(6, 60), {"k": "multchart", "col": 6, "hit": [6, 6]}]),
        SP(["Set 3:10 on a geared clock.", "Point to the short hand: 3. Count the long hand in 5s: 10."], ["Draw the hands.", "Write 5, 10 next to the 1 and 2."],
           "“Short hand: the hour. Long hand: the minutes.”", "Read the hour first.", [CL("3:10")]),
    ],
    "ido": [
        SP(["Make 3 bags of 60 counters (or 3 cups with 6 ten rods each).", "Count in 60s: 60, 120, 180."], ["Draw 3 bars of 60.", "Write the total: 180."],
           "“3 minutes is 3 lots of 60 seconds.”", "Run a 1-minute timer, then count 60 × 3.", [EG(3, 60), CV("min-s", [1, 2, 3])]),
        SP(["Take 36 ten rods (360).", "Make groups of 6 rods (60).", "Count the groups: 6."], ["Draw a bar of 360.", "Split it into parts of 60. Count the parts."],
           "“How many 60s in 360? That is the number of minutes.”", "Count up in 60s on fingers to 360.", [{"k": "barmodel", "mode": "group", "total": 360, "each": 60, "groups": "?", "answer": 6}, CV("min-s", [1, 2, 6])]),
        SP(["Set 11:49 on a geared clock.", "Turn the minute hand to 12:00: 11 minutes.", "Turn on 41 more minutes: 12:41."], ["Draw a time line: 11:49, 12:00, 12:41.", "Write +11 and +41 on the jumps."],
           "“Jump to the next o'clock first. Then add the rest.”", "Do 11:55 and 10 minutes later first.", [CL("11:49", "12:41"), NL(0, 60, [[0, 11, "+11"], [11, 52, "+41"]])]),
    ],
    "wedo": [
        SP(["Make 4 bags of 60 counters (or 4 cups of 6 ten rods).", "Count in 60s: 60, 120, 180, 240."], ["Draw 4 bars of 60.", "Count in 60s."],
           "“4 hours is 4 lots of 60 minutes.”", "Fill the table row by row.", [EG(4, 60), CV("h-min", [1, 2, 4])]),
        SP(["Make 3 hours as 3 bars of 60 cubes in tens: 180.", "Make a bar of 200.", "Line them up: 200 is longer."], ["Draw 2 bars: 200 minutes and 180 minutes.", "Circle the longer bar."],
           "“Change 3 hours to minutes. Then compare.”", "Count 60, 120, 180 aloud.", [{"k": "barmodel", "mode": "compare", "bars": [{"label": "200 minutes", "value": 200}, {"label": "3 hours", "value": 180}], "diff": "?", "answer": 20}]),
        SP(["Set 11:49 on a geared clock.", "Turn to 12:00, then 41 more minutes.", "Copy the hands onto the drawing."], ["Draw a time line: 11:49, 12:00, 12:41.", "41 minutes: the long hand is 1 mark past 8."],
           "“At 12:41, the short hand is between 12 and 1, closer to 1.”", "Count the minute marks from 8: 40, 41.", [CL("11:49", "12:41")]),
        SP(["Start a 1-minute timer.", "Count the seconds with it.", "It stops at 60, not 100."], ["Look at a clock face: 60 small marks go around once."],
           "“60 seconds make 1 minute. Time does not use 100.”", "Clap once each second for 1 minute.", [{"k": "timer"}]),
    ],
    "youdo": [
        SP(["Make 2 bags of 60 counters.", "Count: 60, 120."], ["Draw 2 bars of 60.", "Add: 60 + 60."], "“2 minutes is 2 lots of 60 seconds.”", "Double 60.", [EG(2, 60)]),
        SP(["Make 3 groups of 24 counters.", "Count: 24, 48, 72."], ["Draw 3 bars of 24.", "Add: 24 + 24 + 24."], "“1 day is 24 hours. 3 days is 3 lots of 24.”",
           "Do 20 × 3 and 4 × 3, then add.", [EG(3, 24), CV("d-h", [1, 2, 3])]),
        SP(["Run a 2-minute timer while students pretend to brush.", "Then a 2-second timer: too short."], ["Look at 3 pictures: a blink, brushing, a school day.", "Match each to seconds, minutes, hours."],
           "“Seconds are very short. Hours are very long.”", "Act out each time.", [{"k": "timer"}]),
        SP(["Take 30 ten rods (300).", "Make groups of 6 rods (60).", "Count the groups: 5."], ["Draw a bar of 300.", "Split it into parts of 60. Count: 5."],
           "“How many 60s in 300?”", "Count up in 60s on fingers.", [{"k": "barmodel", "mode": "group", "total": 300, "each": 60, "groups": "?", "answer": 5}]),
        SP(["Make 4 bags of 60 counters: 240.", "Make a pile of 250.", "Which is more? 250."], ["Draw 2 bars: 240 and 250.", "Write &lt; between them."],
           "“Change 4 minutes to seconds. Then compare.”", "Count 60, 120, 180, 240 aloud.", [{"k": "compare", "a": 240, "b": 250}, CV("min-s", [1, 2, 3, 4])]),
        SP(["Make 2 bags of 60 counters.", "Count: 120.", "Find 120 minutes in the answers."], ["Draw 2 bars of 60.", "Write the total."],
           "“2 hours is 2 lots of 60 minutes.”", "Cross out the answers that are not 60 + 60.", [EG(2, 60), CV("h-min", [1, 2])]),
        SP(["Set 9:45 on a geared clock.", "Turn to 10:00: 15 minutes.", "Turn on 35 more: 10:35."], ["Draw a time line: 9:45, 10:00, 10:35.", "Write +15 and +35."],
           "“Jump to the o'clock first. 15 and 35 make 50.”", "Do 9:45 + 15 minutes first.", [CL("9:45", "10:35"), NL(0, 60, [[0, 15, "+15"], [15, 50, "+35"]])]),
        SP(["Run a timer to 90 seconds. Then run one to 2 minutes.", "Which took longer? 2 minutes."], ["Draw 2 bars: 90 and 120 seconds.", "Circle the shorter bar."],
           "“2 minutes is 120 seconds. 90 is less than 120.”", "Change 2 minutes to seconds first.", [{"k": "compare", "a": 90, "b": 120}, CV("min-s", [1, 2])]),
    ],
    "exit": [
        SP(["Make 4 bags of 60 counters.", "Count in 60s."], ["Draw 4 bars of 60."], "“4 lots of 60.”", "Exit ticket: support only after the student tries alone.", [EG(4, 60)]),
        SP(["Count up in 60s to 360: 6 minutes.", "Compare 6 minutes and 5 minutes."], ["Draw 2 bars: 360 and 300 seconds."], "“Change to one unit. Then compare.”",
           "Exit ticket: support only after the student tries alone.", [CV("min-s", [1, 5, 6])]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
attach(L, _NOTES)

# Warm-up teacher wording, tools and support for each of the 4 boxes (27 Nov).
L["warm4_guides"] = [
    gd(intro="In this box we multiply 6 by 7.", steps=["Read 6 × 7.", "Use 5 × 7 = 35.", "Add 1 more 7: 42."],
       point="6 × 7 is 6 groups of 7: 5 groups and 1 more group.", ell="Frame: “6 × 7 = ___.”", tier2="Give a multiplication chart, 7s column.",
       watch="Writing 13 (6 + 7). Response: “6 groups of 7.”", tools=[{"k": "multchart", "col": 7, "hit": [6, 7]}, {"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}],
       support=SP(["Make 6 rows of 7 counters.", "Count 5 rows: 35. Add 1 row: 42."], ["Draw 6 rows of 7 dots.", "Ring 5 rows."],
                  "“5 sevens and 1 more seven.”", "Count in 7s on fingers.", [EG(6, 7)])),
    gd(intro="In this box we read the time.", steps=["The short hand is past 4.", "The long hand is on 7: 7 fives is 35.", "Write 4:35."],
       point="The long hand counts minutes in 5s.", ell="Frame: “It is ___ : ___.”", tier2="Give a geared clock.",
       watch="Writing 5:35 (the short hand is near 5). Response: “The short hand has not reached 5 yet.”", tools=[CL("4:35")],
       support=SP(["Set 4:35 on a geared clock.", "Count the long hand in 5s: 5, 10 ... 35."], ["Write 5, 10 ... 35 next to the numbers 1 to 7."],
                  "“The short hand is between 4 and 5, so the hour is 4.”", "Read the hour first.", [{"k": "clock", "time": "4:35", "digital": True}])),
    gd(intro="In this box we find a perimeter.", steps=["The sides are 6, 4, 6 and 4 cm.", "Add: 6 + 4 + 6 + 4.", "Write 20 cm."],
       point="Perimeter is the distance around the shape: add all the sides.", ell="Frame: “The perimeter is ___ cm.”", tier2="Draw the rectangle and label all 4 sides.",
       watch="Writing 10 (only 2 sides) or 24 (multiplying). Response: “Go all the way around: 4 sides.”", tools=[{"k": "grid", "cols": 8, "rows": 6}, {"k": "ruler", "unit": "cm", "length": 10}],
       support=SP(["Make the rectangle with straws: 6 cm, 4 cm, 6 cm, 4 cm.", "Lay the straws in a line and measure: 20 cm."], ["Draw a 6 by 4 rectangle on grid paper.", "Count the edges around it."],
                  "“Perimeter is all the way around.”", "Trace the edge with a finger.", [{"k": "grid", "cols": 8, "rows": 6}])),
    gd(intro="In this box we add 2 numbers.", steps=["Write 456 + 275 in columns.", "Ones: 6 + 5 = 11. Exchange.", "Tens: 5 + 7 + 1 = 13. Exchange.", "Hundreds: 4 + 2 + 1 = 7: 731."],
       point="10 ones make 1 ten. 10 tens make 1 hundred.", ell="Frame: “456 + 275 = ___.”", tier2="Give base 10 blocks.",
       watch="Writing 6111 (no exchange). Response: “11 ones: exchange 10 ones for 1 ten.”", tools=[{"k": "column", "op": "+", "a": 456, "b": 275}],
       support=SP(["Make 456 and 275 with base 10 blocks.", "Put the ones together and exchange, then the tens.", "Count: 731."], ["Draw a number line from 456.", "Jump + 200, + 70, + 5."],
                  "“When a place has 10 or more, exchange.”", "Add the ones first. Then the tens and hundreds.", [{"k": "pvchart", "digits": 456}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [6]}, {"k": "multchart", "col": 7, "hit": [6, 7]}],
        [{"k": "clock", "time": "4:35"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 35, "show": "?", "answer": 35}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [7]}],
        [{"k": "grid", "cols": 8, "rows": 6}, {"k": "areatiles", "cols": 8, "rows": 6}, {"k": "geoboard", "size": 6}],
        [{"k": "base10", "a": 456, "b": 275, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "op": "+", "a": 456, "b": 275}, {"k": "pvchart", "digits": 456}],
    ],
    "prereq": [
        [{"k": "clock", "time": "3:00", "to": "4:00"}, {"k": "timeline", "start": "3:00", "end": "4:00", "ticks": 5, "clock": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 0, "show": "?", "answer": 0}], "label": "Minutes past the hour"}],
        [{"k": "multchart", "col": 6, "hit": [6, 6]}, {"k": "equalgroups", "groups": 6, "each": 60}, {"k": "array", "rows": 6, "cols": 6, "showTotal": True}],
        [{"k": "clock", "time": "3:10"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 10, "show": "?", "answer": 10}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [2]}],
    ],
    "ido": [
        [{"k": "convert", "pair": "min-s", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 180, "step": 60, "label": "s"}}, {"k": "barmodel", "mode": "group", "groups": 3, "each": 60}],
        [{"k": "convert", "pair": "min-s", "rows": [1, 2, 6]}, {"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 360, "step": 60, "label": "s"}}, {"k": "array", "rows": 6, "cols": 60, "showTotal": True}],
        [{"k": "clock", "time": "11:49", "to": "12:41"}, {"k": "timeline", "start": "11:49", "end": "12:41", "ticks": 5, "clock": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "none", "jumps": [[0, 11, "+11"], [11, 52, "+41"]]}],
    ],
    "wedo": [
        [{"k": "convert", "pair": "h-min", "rows": [1, 2, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "h"}, "bottom": {"from": 0, "to": 240, "step": 60, "label": "min"}}, {"k": "barmodel", "mode": "group", "groups": 4, "each": 60}],
        [{"k": "convert", "pair": "h-min", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "h"}, "bottom": {"from": 0, "to": 180, "step": 60, "label": "min"}}, {"k": "column", "op": "-", "a": 200, "b": 180, "mode": "steps"}],
        [{"k": "clock", "time": "11:49", "to": "12:41"}, {"k": "timeline", "start": "11:49", "end": "12:41", "ticks": 5, "clock": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 49, "show": "?", "answer": 49}], "label": "Minutes past the hour"}],
        [{"k": "clock", "time": "3:00", "to": "3:01"}, {"k": "timeline", "start": "3:00", "end": "3:01", "ticks": 5, "clock": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 0, "show": "?", "answer": 0}], "label": "Minutes past the hour"}],
    ],
    "youdo": [
        [{"k": "convert", "pair": "min-s", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 180, "step": 60, "label": "s"}}, {"k": "barmodel", "mode": "group", "groups": 2, "each": 60}],
        [{"k": "convert", "pair": "d-h", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "days"}, "bottom": {"from": 0, "to": 72, "step": 24, "label": "h"}}, {"k": "barmodel", "mode": "group", "groups": 3, "each": 24}],
        [{"k": "timer"}, {"k": "clock", "time": "7:00", "to": "7:02"}, {"k": "timeline", "start": "7:00", "end": "7:02", "ticks": 5, "clock": True}],
        [{"k": "convert", "pair": "min-s", "rows": [1, 2, 3, 4, 5]}, {"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 300, "step": 60, "label": "s"}}, {"k": "array", "rows": 5, "cols": 60, "showTotal": True}],
        [{"k": "convert", "pair": "min-s", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 240, "step": 60, "label": "s"}}, {"k": "numberline", "from": 240, "to": 250, "step": 1, "labels": "ends", "marks": [240, 250]}],
        [{"k": "convert", "pair": "h-min", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "h"}, "bottom": {"from": 0, "to": 180, "step": 60, "label": "min"}}, {"k": "barmodel", "mode": "group", "groups": 2, "each": 60}],
        [{"k": "clock", "time": "9:45", "to": "10:35"}, {"k": "timeline", "start": "9:45", "end": "10:35", "ticks": 5, "clock": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "none", "jumps": [[0, 15, "+15"], [15, 50, "+35"]]}],
        [{"k": "convert", "pair": "min-s", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 180, "step": 60, "label": "s"}}, {"k": "numberline", "from": 90, "to": 120, "step": 10, "labels": "ends", "marks": [90, 120]}],
    ],
    "exit": [
        [{"k": "convert", "pair": "min-s", "rows": [1, 2, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 240, "step": 60, "label": "s"}}, {"k": "barmodel", "mode": "group", "groups": 4, "each": 60}],
        [{"k": "convert", "pair": "min-s", "rows": [1, 5, 6]}, {"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 360, "step": 60, "label": "s"}}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}, {"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}),
        ({"k": "clock", "time": "4:35"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 35, "show": "?", "answer": 35}], "label": "Minutes past the hour"}),
        ({"k": "geoboard", "size": 6}, {"k": "grid", "cols": 8, "rows": 6}),
        ({"k": "base10", "a": 456, "b": 275, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "op": "+", "a": 456, "b": 275}),
    ],
    "prereq": [
        ({"k": "clock", "time": "3:00", "to": "4:00"}, {"k": "clock", "time": "3:00", "to": "4:00"}),
        ({"k": "equalgroups", "groups": 6, "each": 60}, {"k": "barmodel", "mode": "group", "groups": 6, "each": 60}),
        ({"k": "clock", "time": "3:10"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 10, "show": "?", "answer": 10}], "label": "Minutes past the hour"}),
    ],
    "ido": [
        ({"k": "equalgroups", "groups": 3, "each": 60}, {"k": "barmodel", "mode": "group", "groups": 3, "each": 60}),
        ({"k": "equalgroups", "groups": "?", "each": 60, "total": 360, "answer": 6}, {"k": "barmodel", "mode": "group", "total": 360, "each": 60, "groups": "?", "answer": 6}),
        ({"k": "clock", "time": "11:49", "to": "12:41"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "none", "jumps": [[0, 11, "+11"], [11, 52, "+41"]]}),
    ],
    "wedo": [
        ({"k": "equalgroups", "groups": 4, "each": 60}, {"k": "barmodel", "mode": "group", "groups": 4, "each": 60}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "200 minutes", "value": 200}, {"label": "3 hours", "value": 180}], "diff": "?", "answer": 20}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "200 minutes", "value": 200}, {"label": "3 hours", "value": 180}], "diff": "?", "answer": 20}),
        ({"k": "clock", "time": "11:49", "to": "12:41"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 49, "show": "?", "answer": 49}], "label": "Minutes past the hour"}),
        ({"k": "timer"}, {"k": "clock", "time": "3:00", "to": "3:01"}),
    ],
    "youdo": [
        ({"k": "equalgroups", "groups": 2, "each": 60}, {"k": "barmodel", "mode": "group", "groups": 2, "each": 60}),
        ({"k": "equalgroups", "groups": 3, "each": 24}, {"k": "barmodel", "mode": "group", "groups": 3, "each": 24}),
        ({"k": "timer"}, {"k": "clock", "time": "7:00", "to": "7:02"}),
        ({"k": "equalgroups", "groups": "?", "each": 60, "total": 300, "answer": 5}, {"k": "barmodel", "mode": "group", "total": 300, "each": 60, "groups": "?", "answer": 5}),
        ({"k": "compare", "a": 240, "b": 250}, {"k": "convert", "pair": "min-s", "rows": [1, 2, 3, 4]}),
        ({"k": "equalgroups", "groups": 2, "each": 60}, {"k": "barmodel", "mode": "group", "groups": 2, "each": 60}),
        ({"k": "clock", "time": "9:45", "to": "10:35"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "none", "jumps": [[0, 15, "+15"], [15, 50, "+35"]]}),
        ({"k": "compare", "a": 90, "b": 120}, {"k": "convert", "pair": "min-s", "rows": [1, 2]}),
    ],
    "exit": [
        ({"k": "equalgroups", "groups": 4, "each": 60}, {"k": "barmodel", "mode": "group", "groups": 4, "each": 60}),
        ({"k": "convert", "pair": "min-s", "rows": [1, 5, 6]}, {"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 360, "step": 60, "label": "s"}}),
    ],
})

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
