"""Grade 2 · Units of time (site G2 W22).
Sources: WRM Y3 Summer Block 3 (Time) Step 11 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Core idea: choose a sensible unit (seconds, minutes, hours, days); to compare
or order, change to the same unit first; a bigger number is not always a longer time.
Pictures redrawn: a unit ladder (1 second, 1 minute, 1 hour, 1 day, 1 week with 60, 60, 24, 7), lettered time cards,
activity cards, a speech bubble. CCSS test formats added: 4-option multiple choice, true or false with "Explain why",
a multi-step race problem with its own grid. Year build yb50 (24 Nov)."""
from lessons import lines
from defs._yb19 import gd, N, attach, finish_warm, guide, big, fr, pick, wq, Wm, calc, TF, choices, speech, cmp_line
from defs._yb44 import clk
from defs._yb50_time import ladder, tcards, acts2, cmpcards

U3 = ["seconds", "minutes", "hours"]
ORD = fr("{B} , {B} , {B}")

WARM4 = [
    calc("60 + 60 =", "120", "Addition", "fluency"),
    Wm(wq("Write the time.", clk(4, 25, r=80)) + big("{B} minutes") + big("past 4"), "25 minutes past 4", "Write the time. The clock shows 25 minutes past 4.", "Time", "last month"),
    Wm(big("1 day =") + big("{B} hours"), "24", "1 day = ___ hours", "Time", "last week"),
    calc("6 × 4 =", "24", "Multiplication", "last term"),
]

L = dict(
    id="G2_Units_of_time", warm_h=30, check_h=46,
    tools=["convert", "clock", "timer", "numberline"],
    grade="Grade 2",
    title="Units of time",
    ican="I can choose a unit of time, and compare and order times.",
    ccss="2.MD.C.7",
    wrm="WRM Year 3 · Summer Block 3 · Step 11",
    prereq=[
        dict(q=big("1 minute =") + big("{B} seconds"), a="60", slide="1 minute = ___ seconds"),
        dict(q=big("2 minutes =") + big("{B} seconds"), a="120", slide="2 minutes = ___ seconds"),
        dict(q="Circle the longer time." + choices(["1 minute", "1 hour"]), a="1 hour", slide="Which is longer: 1 minute or 1 hour?"),
    ],
    intro=dict(
        vocab=[("minute", "60 seconds"), ("hour", "60 minutes"), ("convert", "change to the same unit")],
        svg=ladder(),
        rule="Choose a unit that fits. Short: seconds. Longer: minutes. Long: hours or days. To compare, change to the same unit first.",
        stem="To measure ___, I would use ___. ___ is longer than ___.",
    ),
    ido=[
        dict(prompt="It takes 30 ___ to write your name. Circle the unit.", work=choices(U3), a="seconds",
             notes="Writing a name is quick: it is over before a minute. 30 seconds fits. 30 hours does not."),
        dict(prompt="Compare. Write <, > or =.", svg=cmpcards("1 hour", "24 minutes"), work="", a=">",
             notes="Different units: convert. 1 hour = 60 minutes. 60 minutes > 24 minutes, so 1 hour > 24 minutes. The bigger number (24) is the shorter time."),
        dict(prompt="Order the times. Start with the shortest. Write the letters.", svg=tcards(["1 minute", "90 seconds", "45 seconds"]),
             work=ORD, a="C, A, B",
             notes="Convert all to seconds: 1 minute = 60 seconds. 45 < 60 < 90. Order: C (45 seconds), A (1 minute), B (90 seconds)."),
    ],
    wedo=[
        dict(prompt="Sara sleeps for 9 ___ each night. Circle the unit.", work=choices(U3), a="hours",
             notes="A night of sleep is long. 9 minutes is too short. 9 hours fits."),
        dict(prompt="Compare. Write <, > or =.", svg=cmpcards("100 minutes", "1 hour"), work="", a=">",
             notes="1 hour = 60 minutes. 100 minutes > 60 minutes, so 100 minutes > 1 hour."),
        dict(prompt="Is Tiny correct? Circle true or false. Explain why.",
             svg=speech("Tiny", "59 seconds is longer than 1 minute, because 59 is greater than 1.", w=600, fs=30),
             work=TF + fr("because") + lines(1), a="False. 1 minute = 60 seconds. 59 seconds is shorter than 60 seconds.",
             notes="Convert: 1 minute = 60 seconds. 59 < 60. Tiny is wrong: Tiny compared the numbers, not the times."),
        dict(prompt="Order the times. Start with the shortest. Write the letters.", svg=tcards(["2 minutes", "100 seconds", "1 minute"]),
             work=ORD, a="C, B, A",
             notes="Convert to seconds: 2 minutes = 120 seconds, 1 minute = 60 seconds. 60 < 100 < 120: C, B, A."),
    ],
    youdo=[
        dict(stars=1, prompt="It takes 5 ___ to have a shower. Circle the unit.", work=choices(U3), a="minutes"),
        dict(stars=1, prompt="Compare. Write <, > or =.", svg=cmpcards("1 day", "20 hours"), work="", a=">"),
        dict(stars=1, prompt="Which takes longer? Circle it.", svg=acts2(["eat a grape", "cook dinner"]), work="", a="cook dinner"),
        dict(stars=2, prompt="Compare. Write <, > or =.", svg=cmpcards("2 minutes", "120 seconds"), work="", a="="),
        dict(stars=2, prompt="Which is the longest time? Circle it.", work=choices(["50 minutes", "1 hour", "100 seconds", "1 minute"]), a="1 hour"),
        dict(stars=2, prompt="Order the times. Start with the shortest. Write the letters.", svg=tcards(["1 hour", "100 minutes", "60 seconds"]),
             work=ORD, a="C, A, B"),
        dict(stars=3, prompt="Omar runs a race in 92 seconds. Jo runs it in 1 minute and 10 seconds. 1. Who wins? 2. How many seconds faster?",
             work=fr("{B} wins.") + fr("{B} seconds faster"), a="Jo wins. 22 seconds faster.", multistep=True),
        dict(stars=3, prompt="True or false? 3 days is longer than 70 hours. Explain why.",
             work=TF + fr("because") + lines(1), a="True. 3 days = 24 + 24 + 24 = 72 hours. 72 > 70."),
    ],
    exit=[
        dict(wide=True, prompt="It takes 10 ___ to do 5 star jumps. Circle the unit.", work=choices(U3), a="seconds"),
        dict(wide=True, prompt="Order the times. Start with the shortest. Write the letters.", svg=tcards(["2 minutes", "90 seconds", "100 seconds"]),
             work=ORD, a="B, C, A"),
    ],
)
L["student_intro"] = "In this lesson we will choose a unit of time. We will compare and order times."
finish_warm(L, WARM4, "Use rods for 60 + 60; use a clock with gears for box 2; count in 4s on a number line for 6 × 4.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 3 · Step 11 · Units of time"
L["guide_url"] = "https://drive.google.com/file/d/1QeeXodblzoX4Cd0Yu9PKPtaHInFeX3eT/view"
L["guide"] = guide(
    one="Different units of time fit different lengths of time, so we choose a sensible unit, and to compare we convert to the same unit first: “To measure ___, I would use ___.”",
    dnm="always say the unit with the number (45 seconds, not 45). A bigger number can be a shorter time: 24 minutes is shorter than 1 hour.",
    model="The unit ladder: 1 second, 1 minute (60 seconds), 1 hour (60 minutes), 1 day (24 hours), 1 week (7 days). A stopwatch and a clock make the lengths real.",
    avoid="Comparing the numbers without the units. Ordering mixed units without converting. Thinking the longest time wins a race.",
    strands=["addition (fluency)", "time (last month)", "time (last week)", "multiplication (last term)"],
    checks=["1 minute = 60 seconds.", "2 minutes = 120 seconds.", "1 hour is longer than 1 minute."],
    gate="if the time facts (60 seconds, 60 minutes, 24 hours, 7 days) are not secure, build the ladder together and run the TA pre-teach (time 5 jumps on a stopwatch) first.",
    vocab=[("minute", "60 seconds"), ("hour", "60 minutes"), ("convert", "change to the same unit")],
    words=["“45 what? Say the unit.”", "“Which unit is sensible: seconds, minutes or hours?”",
           "“Are these in the same unit? Convert first.”", "“Who finished first? How do you know?”"],
    routine="Read it, find each unit on the ladder, say the fact, convert to the same unit, then compare or order and say why.",
    route=["Build the ladder: 60 seconds, 60 minutes, 24 hours, 7 days.", "Tiny says “I finished in 45”: 45 what? Always say the unit.",
           "Choose a sensible unit: write your name (seconds), sleep (hours).", "1 hour and 24 minutes: convert, 60 minutes > 24 minutes.",
           "Order 3 times: convert all to seconds, then line them up."],
    ido_watch=["<b>“24 is more than 1, so 24 minutes is longer”:</b> “Different units. 1 hour is 60 minutes.”",
               "<b>Orders the numbers 1, 45, 90:</b> “Convert to seconds first.”"],
    talk="Partner A converts to the same unit. Partner B compares and says “___ is longer than ___ because ___.” Swap.",
    wedo_watch=["<b>Agrees with Tiny:</b> “How many seconds in 1 minute? Is 59 more than 60?”", "<b>Picks minutes for sleep:</b> “Would you sleep for only 9 minutes?”"],
    stuck="Time real things: 10 star jumps on the stopwatch, then ask “seconds or minutes?” Keep the ladder on the board.",
    indep="Check every student's first ★ problem within 2 minutes. Ladder cards on the tables. Read each question aloud.",
    skip="Protect: choose a unit and compare 2 times. Leave ordering 3 mixed units and the ★★★ problems until converting is secure.",
    exits=["seconds: picks a sensible unit.", "B, C, A (90, 100, 120 seconds): orders by converting to one unit."],
    show="Show 24 minutes and 1 hour. “Who takes longer? Convert first.” (1 hour = 60 minutes, longer than 24 minutes.)",
    stems="“To measure ___, I would use ___.” “1 ___ = ___ ___.” “___ is longer than ___ because ___.” “The shortest time wins.”",
    support="Unit ladder cards, a stopwatch, a clock with gears, mini whiteboards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: minute, hour, convert.",
                      point="Each step up the ladder is a bigger unit: 60 seconds make 1 minute, 60 minutes make 1 hour, 24 hours make 1 day. To compare 2 times, we convert them to the same unit.",
                      ell="Point to each box on the ladder and say “1 minute is 60 seconds.” Students echo. Pre-teach “sensible” = it fits.",
                      student="“To measure ___, I would use ___.” Choral, partner, alone.",
                      tier2="Count 60 seconds on a stopwatch together: that is 1 minute. Keep the ladder on the desk.")

CV = lambda pair, rows: {"k": "convert", "pair": pair, "rows": rows}
CL = lambda t: {"k": "clock", "time": t}
TM = {"k": "timer"}
NL = lambda a, b, s, jumps=None: dict({"k": "numberline", "from": a, "to": b, "step": s, "labels": "all"}, **({"jumps": jumps} if jumps else {}))
attach(L, {
    "prereq": [
        N("In this problem we say a time fact.", "60 seconds fill 1 minute: the second hand goes round once.", ["Watch the second hand go round once.", "Count: 60 seconds.", "Write 60."],
          "Frame: “1 minute = 60 seconds.”", "Watch a stopwatch for 1 minute.", "Writing 100. Response: “Time is not in 100s. Count the second hand.”", tools=[TM, CV("min-s", [1])]),
        N("In this problem we convert 2 minutes.", "Each minute is 60 seconds, so 2 minutes is 60 + 60.", ["1 minute = 60 seconds.", "2 minutes = 60 + 60.", "120 seconds."],
          "Frame: “2 minutes = ___ seconds.”", "Jump 60, 60 on a number line.", "Writing 62 or 200. Response: “2 lots of 60.”",
          tools=[CV("min-s", [1, 2]), NL(0, 120, 20, [[0, 60, "+60"], [60, 120, "+60"]])]),
        N("In this problem we compare 2 units.", "1 hour is 60 minutes, so it is longer than 1 minute.", ["Find both on the ladder.", "1 hour = 60 minutes.", "Circle 1 hour."],
          "Forced choice: “minute or hour?”", "Show both on a clock: the minute hand goes round once in 1 hour.", "Circling 1 minute. Response: “Which takes the minute hand all the way round?”",
          stuck="Gate: if the facts are not secure, build the ladder first.", tools=[CL("8:00")]),
    ],
    "ido": [
        N("In this problem we choose a unit.", "Writing a name is quick, so it takes seconds, not minutes or hours.", ["Think: quick or long?", "Quick: seconds.", "Circle seconds."],
          "Act it: write your name while I count. Frame: “To measure ___, I would use ___.”", "Time it on a stopwatch.", "Circling hours. Response: “30 hours to write your name?”",
          say="“Is this quick or long?”", student="“To write my name, I would use seconds.”", tools=[TM]),
        N("In this problem we compare different units.", "24 is bigger than 1, but an hour is a bigger unit: 1 hour = 60 minutes, and 60 > 24.",
          ["Same unit? No.", "Convert: 1 hour = 60 minutes.", "Compare: 60 > 24.", "Write >."],
          "Frame: “1 hour = 60 minutes. 60 is greater than 24.”", "Show 24 minutes and 60 minutes on a clock.", "Writing < (24 > 1). Response: “Different units. Convert first.”",
          say="“Are these the same unit?”", student="“1 hour is longer than 24 minutes.”", tools=[CV("h-min", [1]), CL("8:00")]),
        N("In this problem we order 3 times.", "Change every time to seconds; then the numbers can be put in order.",
          ["1 minute = 60 seconds.", "Now: 60, 90, 45 seconds.", "Shortest: 45 (C).", "Then 60 (A), then 90 (B)."],
          "Frame: “The shortest is ___.”", "Write the seconds under each card.", "Ordering 1, 45, 90 (A, C, B). Response: “Is 1 minute shorter than 45 seconds?”",
          student="“C, A, B.”", tools=[CV("min-s", [1]), NL(0, 100, 10)]),
    ],
    "wedo": [
        N("In this problem we choose a unit.", "A night of sleep is long: hours.", ["Think: quick or long?", "Long: hours.", "Circle hours."],
          "Frame: “To sleep, I would use hours.”", "Forced choice: “minutes or hours?”", "Circling minutes. Response: “9 minutes of sleep?”", tools=[CL("9:00")]),
        N("In this problem we compare 100 minutes and 1 hour.", "1 hour is 60 minutes; 100 minutes is more than 60 minutes.",
          ["Convert: 1 hour = 60 minutes.", "Compare 100 and 60.", "100 > 60.", "Write >."],
          "Frame: “___ minutes is longer than ___ minutes.”", "Use the ladder card.", "Writing < (1 hour sounds long). Response: “How many minutes is 1 hour?”",
          tools=[CV("h-min", [1, 2])]),
        N("In this problem we check what Tiny says.", "To compare times we need the same unit: 1 minute = 60 seconds, and 59 < 60.",
          ["Convert: 1 minute = 60 seconds.", "Compare: 59 and 60.", "59 is shorter.", "False."],
          "Frame: “It is false because 1 minute is 60 seconds.”", "Count 59 and 60 on the stopwatch.", "Circling true. Response: “Tiny compared numbers, not times.”",
          tools=[CV("min-s", [1]), TM]),
        N("In this problem we order 3 times.", "Change to seconds: 120, 100, 60. Then order.",
          ["2 minutes = 120 seconds.", "1 minute = 60 seconds.", "60, 100, 120.", "C, B, A."],
          "Frame: “First ___, then ___, then ___.”", "Write the seconds under each card.", "Writing B, A, C (orders 2, 100, 1). Response: “Convert first.”",
          tools=[CV("min-s", [1, 2]), NL(0, 120, 20)]),
    ],
    "youdo": [
        N("In this problem we choose a unit.", "A shower takes a few minutes.", ["Quick or long?", "A few minutes.", "Circle minutes."],
          "Frame: “To have a shower, I would use minutes.”", "Forced choice: 2 units only.", "Circling seconds. Response: “5 seconds is very quick.”",
          tell="“Think: is it quick or long?”", tools=[TM]),
        N("In this problem we compare 1 day and 20 hours.", "1 day is 24 hours; 24 > 20.", ["Convert: 1 day = 24 hours.", "24 > 20.", "Write >."],
          "Frame: “1 day = 24 hours.”", "Use the ladder card.", "Writing < (20 > 1). Response: “Convert first.”",
          tell="“Same unit first. Then compare.”", tools=[CV("d-h", [1])]),
        N("In this problem we choose the longer activity.", "Eating a grape takes seconds; cooking dinner takes a long time.", ["Think about each.", "A grape: seconds.", "Dinner: about an hour.", "Circle cook dinner."],
          "Act out eating a grape.", "Ask: “Seconds or hours?” for each card.", "Circling eat a grape. Response: “Which takes more time?”",
          tell="“Picture doing it. Which takes more time?”", tools=[TM]),
        N("In this problem we compare 2 minutes and 120 seconds.", "2 minutes = 60 + 60 = 120 seconds: the same time.", ["Convert: 2 minutes = 120 seconds.", "120 = 120.", "Write =."],
          "Frame: “They are equal because ___.”", "Jump 60, 60 on a number line.", "Writing < (2 < 120). Response: “Convert 2 minutes.”",
          tell="“Convert. Same number? Write =.”", tools=[CV("min-s", [1, 2])]),
        N("In this problem we choose the longest time.", "Convert to minutes: 1 hour is 60 minutes, the most.", ["1 hour = 60 minutes.", "100 seconds is less than 2 minutes.", "60 minutes is the longest.", "Circle 1 hour."],
          "Read each choice aloud.", "Cross out the seconds first: they are short.", "Circling 100 seconds (biggest number). Response: “Seconds are small units.”",
          tell="“Do not pick the biggest number. Convert.”", tools=[CV("h-min", [1])]),
        N("In this problem we order 3 times.", "Change to minutes: 60, 100, and 1 (60 seconds = 1 minute).", ["60 seconds = 1 minute.", "1 hour = 60 minutes.", "1, 60, 100 minutes.", "C, A, B."],
          "Frame: “The shortest is ___.”", "Write the minutes under each card.", "Writing A, C, B. Response: “60 seconds is only 1 minute.”",
          tell="“Write each time in minutes first.”", tools=[CV("h-min", [1]), CV("min-s", [1])]),
        N("In this problem we find who wins a race.", "Two steps: convert Jo's time, compare, then find the difference. The shortest time wins.",
          ["Jo: 1 minute and 10 seconds = 70 seconds.", "70 < 92, so Jo wins.", "92 − 70 = 22.", "22 seconds faster."],
          "Pre-teach “wins” = finishes first. Frame: “___ wins because ___.”", "Number line from 70 to 92; draw it on the grid.",
          "Picking Omar (92 is more). Response: “In a race, less time wins.”", tell="“Step 1: same unit. Step 2: who wins? Step 3: subtract. Use the grid.”",
          reveals="Converts, compares and subtracts. Skip if overloaded.", tools=[CV("min-s", [1]), NL(70, 92, 2, [[70, 92, "+22"]])]),
        N("In this problem we check a statement.", "1 day is 24 hours, so 3 days is 24 + 24 + 24 = 72 hours; 72 > 70.",
          ["1 day = 24 hours.", "24 + 24 + 24 = 72.", "72 > 70.", "True."],
          "Frame: “It is true because 3 days is ___ hours.”", "Use 3 ladder cards for 1 day.", "Circling false (3 < 70). Response: “Convert days to hours.”",
          tell="“Convert. Then decide. Write why.”", reveals="Converts with repeated addition. Skip if overloaded.", tools=[CV("d-h", [1, 2, 3])]),
    ],
    "exit": [
        N("In this problem we choose a unit.", "seconds.", ["Quick or long?", "Circle seconds."], "Read the question aloud.", "Read aloud.",
          "Circling minutes or hours. Note it; do not correct now.", reveals="Picks a sensible unit."),
        N("In this problem we order 3 times.", "B, C, A (90, 100, 120 seconds).", ["Convert to seconds.", "Order."], "Read the question aloud.", "Read aloud.",
          "Writing A, B, C (orders 2, 90, 100). Note it for tomorrow.", reveals="Orders by converting to one unit."),
    ],
})
