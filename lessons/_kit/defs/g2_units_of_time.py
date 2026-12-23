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
    calc("60 + 30 =", "90", "Addition", "fluency"),
    Wm(wq("Write the time.", clk(4, 25, r=80)) + big("{B} minutes") + big("past 4"), "25 minutes past 4", "Write the time. The clock shows 25 minutes past 4.", "Time", "last month"),
    Wm(big("Half of 20 = {B}"), "10", "Half of 20 = ___", "Halves", "last week"),
    calc("6 × 5 =", "30", "Multiplication", "last term"),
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
        dict(prompt="Compare. Write &lt;, &gt; or =.", svg=cmpcards("1 hour", "24 minutes"), work="", a=">",
             notes="Different units: convert. 1 hour = 60 minutes. 60 minutes > 24 minutes, so 1 hour > 24 minutes. The bigger number (24) is the shorter time."),
        dict(prompt="Order the times. Start with the shortest. Write the letters.", svg=tcards(["1 minute", "90 seconds", "45 seconds"]),
             work=ORD, a="C, A, B",
             notes="Convert all to seconds: 1 minute = 60 seconds. 45 < 60 < 90. Order: C (45 seconds), A (1 minute), B (90 seconds)."),
    ],
    wedo=[
        dict(prompt="Sara sleeps for 9 ___ each night. Circle the unit.", work=choices(U3), a="hours",
             notes="A night of sleep is long. 9 minutes is too short. 9 hours fits."),
        dict(prompt="Compare. Write &lt;, &gt; or =.", svg=cmpcards("100 minutes", "1 hour"), work="", a=">",
             notes="1 hour = 60 minutes. 100 minutes > 60 minutes, so 100 minutes > 1 hour."),
        dict(prompt="Is Dalal correct? Circle True or False. Explain why.",
             svg=speech("Dalal", "59 seconds is longer than 1 minute, because 59 is greater than 1.", w=600, fs=30),
             work=TF + fr("because") + lines(1), a="False. 1 minute = 60 seconds. 59 seconds is shorter than 60 seconds.",
             notes="Convert: 1 minute = 60 seconds. 59 < 60. Dalal is wrong: Dalal compared the numbers, not the times."),
        dict(prompt="Order the times. Start with the shortest. Write the letters.", svg=tcards(["2 minutes", "100 seconds", "1 minute"]),
             work=ORD, a="C, B, A",
             notes="Convert to seconds: 2 minutes = 120 seconds, 1 minute = 60 seconds. 60 < 100 < 120: C, B, A."),
    ],
    youdo=[
        dict(stars=1, prompt="It takes 5 ___ to have a shower. Circle the unit.", work=choices(U3), a="minutes"),
        dict(stars=1, prompt="Compare. Write &lt;, &gt; or =.", svg=cmpcards("1 day", "20 hours"), work="", a=">"),
        dict(stars=1, prompt="Circle the activity that takes longer.", svg=acts2(["eat a grape", "cook dinner"]), work="", a="cook dinner"),
        dict(stars=2, prompt="Compare. Write &lt;, &gt; or =.", svg=cmpcards("2 minutes", "120 seconds"), work="", a="="),
        dict(stars=2, prompt="Circle the longest time.", work=choices(["50 minutes", "1 hour", "100 seconds", "1 minute"]), a="1 hour"),
        dict(stars=2, prompt="Order the times. Start with the shortest. Write the letters.", svg=tcards(["1 hour", "100 minutes", "60 seconds"]),
             work=ORD, a="C, A, B"),
        dict(stars=3, prompt="Omar runs a race in 92 seconds. Joud runs it in 1 minute and 10 seconds. 1. Who wins? 2. How many seconds faster?",
             work=fr("{B} wins.") + fr("{B} seconds faster"), a="Joud wins. 22 seconds faster.", multistep=True),
        dict(stars=3, prompt="3 days is longer than 70 hours. Circle True or False. Explain why.",
             work=TF + fr("because") + lines(1), a="True. 3 days = 24 + 24 + 24 = 72 hours. 72 > 70."),
    ],
    exit=[
        dict(wide=True, prompt="It takes 10 ___ to do 5 star jumps. Circle the unit.", work=choices(U3), a="seconds"),
        dict(wide=True, prompt="Order the times. Start with the shortest. Write the letters.", svg=tcards(["2 minutes", "90 seconds", "100 seconds"]),
             work=ORD, a="B, C, A"),
    ],
)
L["student_intro"] = "In this lesson we will choose a unit of time. We will compare and order times."
finish_warm(L, WARM4, "Use rods for 60 + 30; use a clock with gears for box 2; share 20 counters onto 2 plates for box 3; count in 5s for 6 × 5.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 3 · Step 11 · Units of time"
L["guide_url"] = "https://drive.google.com/file/d/1QeeXodblzoX4Cd0Yu9PKPtaHInFeX3eT/view"
L["guide"] = guide(
    one="Different units of time fit different lengths of time, so we choose a sensible unit, and to compare we convert to the same unit first: “To measure ___, I would use ___.”",
    dnm="always say the unit with the number (45 seconds, not 45). A bigger number can be a shorter time: 24 minutes is shorter than 1 hour.",
    model="The unit ladder: 1 second, 1 minute (60 seconds), 1 hour (60 minutes), 1 day (24 hours), 1 week (7 days). A stopwatch and a clock make the lengths real.",
    avoid="Comparing the numbers without the units. Ordering mixed units without converting. Thinking the longest time wins a race.",
    strands=["addition (fluency)", "time (last month)", "halves (last week)", "multiplication (last term)"],
    checks=["1 minute = 60 seconds.", "2 minutes = 120 seconds.", "1 hour is longer than 1 minute."],
    gate="if the time facts (60 seconds, 60 minutes, 24 hours, 7 days) are not secure, build the ladder together and run the instructional assistant pre-teach (time 5 jumps on a stopwatch) first.",
    vocab=[("minute", "60 seconds"), ("hour", "60 minutes"), ("convert", "change to the same unit")],
    words=["“45 what? Say the unit.”", "“Which unit is sensible: seconds, minutes or hours?”",
           "“Are these in the same unit? Convert first.”", "“Who finished first? How do you know?”"],
    routine="Read it, find each unit on the ladder, say the fact, convert to the same unit, then compare or order and say why.",
    route=["Build the ladder: 60 seconds, 60 minutes, 24 hours, 7 days.", "Dalal says “I finished in 45”: 45 what? Always say the unit.",
           "Choose a sensible unit: write your name (seconds), sleep (hours).", "1 hour and 24 minutes: convert, 60 minutes > 24 minutes.",
           "Order 3 times: convert all to seconds, then line them up."],
    ido_watch=["<b>“24 is more than 1, so 24 minutes is longer”:</b> “Different units. 1 hour is 60 minutes.”",
               "<b>Orders the numbers 1, 45, 90:</b> “Convert to seconds first.”"],
    talk="Partner A converts to the same unit. Partner B compares and says “___ is longer than ___ because ___.” Swap.",
    wedo_watch=["<b>Agrees with Dalal:</b> “How many seconds in 1 minute? Is 59 more than 60?”", "<b>Picks minutes for sleep:</b> “Would you sleep for only 9 minutes?”"],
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
        N("In this problem we say a time fact.", "60 seconds fill 1 minute: the second hand goes around once.", ["Watch the second hand go around once.", "Count: 60 seconds.", "Write 60."],
          "Frame: “1 minute = 60 seconds.”", "Watch a stopwatch for 1 minute.", "Writing 100. Response: “Time is not in 100s. Count the second hand.”", tools=[TM, CV("min-s", [1])]),
        N("In this problem we convert 2 minutes.", "Each minute is 60 seconds, so 2 minutes is 60 + 60.", ["1 minute = 60 seconds.", "2 minutes = 60 + 60.", "120 seconds."],
          "Frame: “2 minutes = ___ seconds.”", "Jump 60, 60 on a number line.", "Writing 62 or 200. Response: “2 groups of 60.”",
          tools=[CV("min-s", [1, 2]), NL(0, 120, 20, [[0, 60, "+60"], [60, 120, "+60"]])]),
        N("In this problem we compare 2 units.", "1 hour is 60 minutes, so it is longer than 1 minute.", ["Find both on the ladder.", "1 hour = 60 minutes.", "Circle 1 hour."],
          "Forced choice: “minute or hour?”", "Show both on a clock: the minute hand goes around once in 1 hour.", "Circling 1 minute. Response: “Which takes the minute hand all the way around?”",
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
        N("In this problem we check what Dalal says.", "To compare times we need the same unit: 1 minute = 60 seconds, and 59 < 60.",
          ["Convert: 1 minute = 60 seconds.", "Compare: 59 and 60.", "59 is shorter.", "False."],
          "Frame: “It is false because 1 minute is 60 seconds.”", "Count 59 and 60 on the stopwatch.", "Circling true. Response: “Dalal compared numbers, not times.”",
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
        N("In this problem we find who wins a race.", "Two steps: convert Joud's time, compare, then find the difference. The shortest time wins.",
          ["Joud: 1 minute and 10 seconds = 70 seconds.", "70 < 92, so Joud wins.", "92 − 70 = 22.", "22 seconds faster."],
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

# ---------- 26 Nov: visual / concrete support card on every problem; warm-up guides (def-only) ----------
from lessons import _gd as _G26  # noqa: E402


def _S(c, v, s, t):
    return _G26(support=dict(concrete=c, visual=v, say=s, tools=t))


def _add_support(L, cards):
    for k, lst in cards.items():
        assert len(lst) == len(L[k]), (L["id"], k, len(lst), len(L[k]))
        for p, c in zip(L[k], lst):
            p["guide"] = p.get("guide", "") + c


UNIT = lambda act, n, unit, say: _S([f"Act it out: {act} while a timer runs.", "Is it quick (seconds), longer (minutes) or long (hours)?", f"{n} {unit} fits."],
                                    ["Point to the unit ladder: seconds, minutes, hours.", f"Put {act} on the right step."], say, [TM])
CMP = lambda big_, small, pair, rows, say: _S([f"Find both on the unit ladder cards.", f"Convert {big_} to the same unit as {small}.", "Compare the numbers now."],
                                              ["Draw 2 bars in the same unit.", "The longer bar is the longer time."], say, [CV(pair, rows)])
ORDR = lambda cards, pair, rows, secs, ans: _S(["Write the same unit under each card.", "Line the cards up from shortest to longest."],
                                               [f"Mark each time on a number line: {', '.join(map(str, secs))}.", f"Read them left to right: {ans}."], "“Convert first. Then order.”",
                                               [CV(pair, rows), NL(0, max(secs) + 20 - max(secs) % 20, 20)])
_add_support(L, {
    "prereq": [
        _S(["Watch a timer run for 1 minute.", "Count the seconds: 60."], ["Draw a number line 0 to 60 in 10s.", "60 seconds is 1 minute."], "“1 minute is 60 seconds.”", [TM, CV("min-s", [1])]),
        _S(["Run the timer for 1 minute, then 1 more.", "60 + 60 = 120 seconds."], ["Draw 2 jumps of 60.", "Read the end: 120."], "“2 groups of 60.”", [NL(0, 120, 20, [[0, 60, "+60"], [60, 120, "+60"]])]),
        _S(["Watch the minute hand go all the way around: 1 hour.", "Watch the second hand go around: 1 minute."], ["Find both on the unit ladder.", "1 hour is 60 minutes."], "“1 hour is much longer.”",
           [CL("8:00"), CV("h-min", [1])]),
    ],
    "ido": [UNIT("write your name", 30, "seconds", "“Writing a name is quick: seconds.”"),
            CMP("1 hour", "24 minutes", "h-min", [1], "“1 hour is 60 minutes. 60 is more than 24.”"),
            ORDR(["1 minute", "90 seconds", "45 seconds"], "min-s", [1], [60, 90, 45], "C, A, B")],
    "wedo": [UNIT("sleep at night", 9, "hours", "“A night of sleep is long: hours.”"),
             CMP("1 hour", "100 minutes", "h-min", [1], "“1 hour is 60 minutes. 100 is more than 60.”"),
             _S(["Run a timer to 59 seconds, then to 60.", "59 stops first: it is shorter."], ["Draw a number line 0 to 60.", "Mark 59 and 60."], "“Dalal compared numbers, not times.”",
                [CV("min-s", [1]), NL(0, 60, 10)]),
             ORDR(["2 minutes", "100 seconds", "1 minute"], "min-s", [1, 2], [120, 100, 60], "C, B, A")],
    "youdo": [UNIT("have a shower", 5, "minutes", "“A shower takes a few minutes.”"),
              CMP("1 day", "20 hours", "d-h", [1], "“1 day is 24 hours. 24 is more than 20.”"),
              _S(["Act out eating a grape: count the seconds.", "Talk about cooking dinner: about an hour."], ["Put both on the unit ladder: seconds and hours."], "“Which takes more time?”", [TM]),
              CMP("2 minutes", "120 seconds", "min-s", [1, 2], "“2 minutes is 120 seconds: the same.”"),
              _S(["Write each card in minutes.", "1 hour = 60 minutes; 100 seconds is less than 2 minutes."], ["Draw 4 bars in minutes.", "The longest bar: 1 hour."], "“Seconds are small units.”",
                 [CV("h-min", [1]), CV("min-s", [1, 2])]),
              _S(["Write each card in minutes: 60, 100, 1.", "Line them up: shortest first."], ["Mark 1, 60 and 100 minutes on a number line.", "Read left to right: C, A, B."], "“Convert first. Then order.”",
                 [CV("h-min", [1]), NL(0, 100, 10)]),
              _S(["Joud: 1 minute and 10 seconds = 70 seconds.", "Line up 70 and 92 counters: Joud is shorter, so Joud wins.", "Count the extra: 22."],
                 ["Draw a number line 70 to 92.", "Jump: 22."], "“In a race, less time wins.”", [CV("min-s", [1]), NL(70, 92, 2, [[70, 92, "+22"]])]),
              _S(["Lay out 3 day cards: 24 hours each.", "24 + 24 + 24 = 72."], ["Draw 3 jumps of 24.", "72 is more than 70."], "“Convert days to hours.”",
                 [CV("d-h", [1, 2, 3]), NL(0, 80, 8, [[0, 24, "+24"], [24, 48, "+24"], [48, 72, "+24"]])])],
    "exit": [UNIT("do 5 star jumps", 10, "seconds", "“Star jumps are quick: seconds.”"),
             ORDR(["2 minutes", "90 seconds", "100 seconds"], "min-s", [1, 2], [120, 90, 100], "B, C, A")],
})

L["warm4_guides"] = [
    _G26(intro="In this box we add 60 and 30.", steps=["60 is 6 tens. 30 is 3 tens.", "6 tens + 3 tens = 9 tens.", "Write 90."], point="We add tens like ones: 6 + 3 = 9, so 9 tens.",
         ell="Frame: “60 and 30 make 90.”", tier2="6 rods and 3 rods.", watch="Writing 9. Response: “9 tens is 90.”", tools=[{"k": "bundles", "tens": 9, "ones": 0}],
         support=dict(concrete=["Lay out 6 rods, then 3 more.", "Count in 10s: 90."], visual=["Draw a number line in 10s.", "Jump 30 from 60."], say="“6 tens and 3 tens make 9 tens.”",
                      tools=[NL(0, 100, 10, [[60, 90, "+30"]])])),
    _G26(intro="In this box we read the time.", steps=["The long hand is on 5: count 5s to 25.", "The short hand is past 4.", "Write 25 minutes past 4."], point="The long hand counts minutes in 5s from the 12.",
         ell="Frame: “It is 25 minutes past 4.”", tier2="A geared clock.", watch="Writing 5 minutes past 4. Response: “Count the 5s.”", tools=[CL("4:25")],
         support=dict(concrete=["Set a geared clock to 4:00.", "Turn the long hand to 5, counting 5s: 25."], visual=["Write 5, 10, 15, 20, 25 round the face."], say="“Count the 5s to the long hand.”",
                      tools=[{"k": "clock", "time": "4:00", "to": "4:25"}])),
    _G26(intro="In this box we find half of 20.", steps=["Share 20 into 2 equal groups.", "10 in each.", "Write 10."], point="Half means 2 equal parts: 10 and 10 make 20.",
         ell="Frame: “Half of 20 is 10.”", tier2="20 counters on 2 plates.", watch="Writing 40 (double). Response: “Half is smaller.”", tools=[{"k": "equalgroups", "groups": 2, "each": 10}],
         support=dict(concrete=["Deal 20 counters onto 2 plates.", "Count 1 plate: 10."], visual=["Draw a bar of 20 in 2 equal parts.", "10 in each."], say="“Half: 2 equal parts.”",
                      tools=[{"k": "barmodel", "mode": "share", "total": 20, "groups": 2, "each": "?"}])),
    _G26(intro="In this box we multiply 6 by 5.", steps=["Count in 5s 6 times.", "5, 10 ... 30.", "Write 30."], point="6 × 5 is 6 groups of 5: 30.",
         ell="Frame: “6 fives are 30.”", tier2="Count the 5s on a clock face.", watch="Writing 11 (added). Response: “× means groups of.”", tools=[{"k": "equalgroups", "groups": 6, "each": 5}],
         support=dict(concrete=["Make 6 towers of 5 cubes.", "Count in 5s: 30."], visual=["Draw 6 jumps of 5.", "Read the end: 30."], say="“6 groups of 5 is 30.”",
                      tools=[NL(0, 30, 5, [[5 * i, 5 * i + 5, "5"] for i in range(6)])])),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The unit table first, then a double number line, then the clock.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "bundles", "tens": 9, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[60, 90, "+30"]]}, {"k": "base10", "a": 60, "b": 30, "op": "+"}],
        [{"k": "clock", "time": "4:25"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [25], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"]]}, {"k": "timeline", "start": "4:00", "end": "4:25", "ticks": 5}],
        [{"k": "equalgroups", "groups": 2, "each": 10}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 2, "each": "?"}, {"k": "array", "rows": 2, "cols": 10}],
        [{"k": "equalgroups", "groups": 6, "each": 5}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all", "jumps": [[0, 5, "5"], [5, 10, "5"], [10, 15, "5"], [15, 20, "5"], [20, 25, "5"], [25, 30, "5"]]}, {"k": "array", "rows": 6, "cols": 5}],
    ],
    "prereq": [
        [{"k": "convert", "pair": "min-s", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 60, "step": 60, "label": "s"}, "pairs": [[1, 60]]}, {"k": "clock", "time": "9:00", "to": "9:05"}],
        [{"k": "convert", "pair": "min-s", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 120, "step": 60, "label": "s"}, "pairs": [[1, 60], [2, 120]]}, {"k": "numberline", "from": 0, "to": 120, "step": 20, "labels": "all", "jumps": [[0, 60, "+60"], [60, 120, "+60"]]}],
        [{"k": "convert", "pair": "h-min", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "h"}, "bottom": {"from": 0, "to": 60, "step": 60, "label": "min"}, "pairs": [[1, 60]]}, {"k": "clock", "time": "8:00"}],
    ],
    "ido": [
        [{"k": "convert", "pair": "min-s", "rows": [1, 2]}, {"k": "clock", "time": "9:00", "to": "9:05"}, {"k": "timer"}],
        [{"k": "convert", "pair": "h-min", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "h"}, "bottom": {"from": 0, "to": 60, "step": 60, "label": "min"}, "pairs": [[1, 60]]}, {"k": "clock", "time": "8:00"}],
        [{"k": "convert", "pair": "min-s", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 60, "step": 60, "label": "s"}, "pairs": [[1, 60]]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all"}],
    ],
    "wedo": [
        [{"k": "convert", "pair": "min-s", "rows": [1, 2]}, {"k": "clock", "time": "9:00"}, {"k": "timer"}],
        [{"k": "convert", "pair": "h-min", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "h"}, "bottom": {"from": 0, "to": 120, "step": 60, "label": "min"}, "pairs": [[1, 60], [2, 120]]}],
        [{"k": "convert", "pair": "min-s", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 60, "step": 60, "label": "s"}, "pairs": [[1, 60]]}, {"k": "clock", "time": "9:00", "to": "9:05"}],
        [{"k": "convert", "pair": "min-s", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 120, "step": 60, "label": "s"}, "pairs": [[1, 60], [2, 120]]}, {"k": "numberline", "from": 0, "to": 120, "step": 20, "labels": "all"}],
    ],
    "youdo": [
        [{"k": "convert", "pair": "min-s", "rows": [1, 2]}, {"k": "clock", "time": "9:00", "to": "9:05"}, {"k": "timer"}],
        [{"k": "convert", "pair": "d-h", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "days"}, "bottom": {"from": 0, "to": 24, "step": 24, "label": "hours"}, "pairs": [[1, 24]]}],
        [{"k": "convert", "pair": "min-s", "rows": [1, 2]}, {"k": "clock", "time": "9:00", "to": "9:05"}, {"k": "timer"}],
        [{"k": "convert", "pair": "min-s", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 120, "step": 60, "label": "s"}, "pairs": [[1, 60], [2, 120]]}],
        [{"k": "convert", "pair": "h-min", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "h"}, "bottom": {"from": 0, "to": 60, "step": 60, "label": "min"}, "pairs": [[1, 60]]}],
        [{"k": "convert", "pair": "h-min", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "h"}, "bottom": {"from": 0, "to": 60, "step": 60, "label": "min"}, "pairs": [[1, 60]]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all"}],
        [{"k": "convert", "pair": "min-s", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 60, "step": 60, "label": "s"}, "pairs": [[1, 60]]}, {"k": "numberline", "from": 70, "to": 92, "step": 2, "labels": "all", "jumps": [[70, 92, "+22"]]}],
        [{"k": "convert", "pair": "d-h", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "days"}, "bottom": {"from": 0, "to": 72, "step": 24, "label": "hours"}, "pairs": [[1, 24], [2, 48], [3, 72]]}, {"k": "numberline", "from": 0, "to": 80, "step": 8, "labels": "all", "jumps": [[0, 24, "+24"], [24, 48, "+24"], [48, 72, "+24"]]}],
    ],
    "exit": [
        [{"k": "convert", "pair": "min-s", "rows": [1, 2]}, {"k": "clock", "time": "9:00", "to": "9:05"}, {"k": "timer"}],
        [{"k": "convert", "pair": "min-s", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 120, "step": 60, "label": "s"}, "pairs": [[1, 60], [2, 120]]}, {"k": "numberline", "from": 0, "to": 140, "step": 20, "labels": "all"}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ([{"k": "base10", "a": 60, "b": 30, "op": "+"}, {"k": "bundles", "tens": 6, "ones": 0}], {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[60, 90, "+30"]]}),
        ({"k": "clock", "time": "4:25"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [25], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"]]}),
        ({"k": "equalgroups", "groups": 2, "each": 10}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 2, "each": "?"}),
        ({"k": "equalgroups", "groups": 6, "each": 5}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all", "jumps": [[0, 5, "5"], [5, 10, "5"], [10, 15, "5"], [15, 20, "5"], [20, 25, "5"], [25, 30, "5"]]}),
    ],
    "prereq": [
        ({"k": "timer"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 60, "step": 60, "label": "s"}, "pairs": [[1, 60]]}, {"k": "timer"}]),
        ({"k": "numberline", "from": 0, "to": 120, "step": 20, "labels": "all", "jumps": [[0, 60, "+60"], [60, 120, "+60"]]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 120, "step": 60, "label": "s"}, "pairs": [[1, 60], [2, 120]]}, {"k": "convert", "pair": "min-s", "rows": [1, 2]}]),
        ({"k": "clock", "time": "8:00"}, {"k": "convert", "pair": "h-min", "rows": [1]}),
    ],
    "ido": [
        ({"k": "timer"}, {"k": "convert", "pair": "min-s", "rows": [1, 2]}),
        ({"k": "clock", "time": "8:00"}, {"k": "convert", "pair": "h-min", "rows": [1]}),
        ({"k": "convert", "pair": "min-s", "rows": [1]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all"}),
    ],
    "wedo": [
        ({"k": "clock", "time": "9:00"}, {"k": "timer"}),
        ({"k": "convert", "pair": "h-min", "rows": [1]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "h"}, "bottom": {"from": 0, "to": 120, "step": 60, "label": "min"}, "pairs": [[1, 60], [2, 120]]}, {"k": "convert", "pair": "h-min", "rows": [1, 2]}]),
        ({"k": "convert", "pair": "min-s", "rows": [1]}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all"}),
        ({"k": "convert", "pair": "min-s", "rows": [1, 2]}, {"k": "numberline", "from": 0, "to": 120, "step": 20, "labels": "all"}),
    ],
    "youdo": [
        ({"k": "timer"}, {"k": "convert", "pair": "min-s", "rows": [1, 2]}),
        ({"k": "convert", "pair": "d-h", "rows": [1]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "days"}, "bottom": {"from": 0, "to": 24, "step": 24, "label": "hours"}, "pairs": [[1, 24]]}, {"k": "convert", "pair": "d-h", "rows": [1]}]),
        ({"k": "timer"}, {"k": "convert", "pair": "min-s", "rows": [1, 2]}),
        ({"k": "convert", "pair": "min-s", "rows": [1, 2]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "min"}, "bottom": {"from": 0, "to": 120, "step": 60, "label": "s"}, "pairs": [[1, 60], [2, 120]]}, {"k": "convert", "pair": "min-s", "rows": [1, 2]}]),
        ({"k": "convert", "pair": "h-min", "rows": [1]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "h"}, "bottom": {"from": 0, "to": 60, "step": 60, "label": "min"}, "pairs": [[1, 60]]}, {"k": "convert", "pair": "h-min", "rows": [1]}]),
        ({"k": "convert", "pair": "h-min", "rows": [1]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all"}),
        ({"k": "convert", "pair": "min-s", "rows": [1]}, {"k": "numberline", "from": 70, "to": 92, "step": 2, "labels": "all", "jumps": [[70, 92, "+22"]]}),
        ({"k": "convert", "pair": "d-h", "rows": [1, 2, 3]}, {"k": "numberline", "from": 0, "to": 80, "step": 8, "labels": "all", "jumps": [[0, 24, "+24"], [24, 48, "+24"], [48, 72, "+24"]]}),
    ],
    "exit": [
        ({"k": "timer"}, {"k": "convert", "pair": "min-s", "rows": [1, 2]}),
        ({"k": "convert", "pair": "min-s", "rows": [1, 2]}, {"k": "numberline", "from": 0, "to": 140, "step": 20, "labels": "all"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 60 + 30 with your number cards.', choices=[80, 90, 100], answer=90, correct_when='Shows 90 (the number cards): 90', tool={'k': 'bundles', 'tens': 9, 'ones': 0}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['20 past 4', '25 past 4', 'half past 4'], answer='25 past 4', correct_when='Points to or taps 25 past 4: 25 minutes past 4', tool={'k': 'clock', 'time': '4:25'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'equalgroups', 'groups': 2, 'each': 10}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 × 5 with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'equalgroups', 'groups': 6, 'each': 5}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[110, 120, 130], answer=120, correct_when='Shows 120 (number cards, arrow cards or base ten): 120', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1, 2]}),
        dict(mode='hold_up', card='word', prompt='Show the card: 1 minute or 1 hour?', choices=['1 minute', '1 hour'], answer='1 hour', correct_when='Shows 1 hour: 1 hour', tool={'k': 'convert', 'pair': 'h-min', 'rows': [1]}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the unit.', correct_when='Points to seconds', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1, 2]}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): >', tool={'k': 'convert', 'pair': 'h-min', 'rows': [1]}),
        dict(mode='tap', card='word', prompt='Point to them in order.', steps=[{'prompt': 'Point to the first one.', 'choices': ['A', 'B', 'C'], 'answer': 'C', 'card': 'word'}, {'prompt': 'Point to the second one.', 'choices': ['A', 'B', 'C'], 'answer': 'A', 'card': 'word'}, {'prompt': 'Point to the third one.', 'choices': ['A', 'B', 'C'], 'answer': 'B', 'card': 'word'}], correct_when='Says it (or points while the adult says it): C, A, B', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1]}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the unit.', correct_when='Points to hours', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1, 2]}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): >', tool={'k': 'convert', 'pair': 'h-min', 'rows': [1, 2]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 1 minute = 60 seconds. 59 seconds is shorter than 60 seconds.', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1]}),
        dict(mode='tap', card='word', prompt='Point to them in order.', steps=[{'prompt': 'Point to the first one.', 'choices': ['A', 'B', 'C'], 'answer': 'C', 'card': 'word'}, {'prompt': 'Point to the second one.', 'choices': ['A', 'B', 'C'], 'answer': 'B', 'card': 'word'}, {'prompt': 'Point to the third one.', 'choices': ['A', 'B', 'C'], 'answer': 'A', 'card': 'word'}], correct_when='Says it (or points while the adult says it): C, B, A', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1, 2]}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the unit.', correct_when='Points to minutes', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1, 2]}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): >', tool={'k': 'convert', 'pair': 'd-h', 'rows': [1]}),
        dict(mode='point', prompt='Point to the activity that takes longer.', correct_when='Points to cook dinner', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1, 2]}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='=', correct_when='Shows = (equal to): =', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1, 2]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 hour (fingers or the 1 card): 1 hour', tool={'k': 'convert', 'pair': 'h-min', 'rows': [1]}),
        dict(mode='tap', card='word', prompt='Point to them in order.', steps=[{'prompt': 'Point to the first one.', 'choices': ['A', 'B', 'C'], 'answer': 'C', 'card': 'word'}, {'prompt': 'Point to the second one.', 'choices': ['A', 'B', 'C'], 'answer': 'A', 'card': 'word'}, {'prompt': 'Point to the third one.', 'choices': ['A', 'B', 'C'], 'answer': 'B', 'card': 'word'}], correct_when='Says it (or points while the adult says it): C, A, B', tool={'k': 'convert', 'pair': 'h-min', 'rows': [1]}),
        dict(mode='say', prompt='Tell me your answer.', frame='Joud ___.', correct_when='Says it (or points while the adult says it): Joud wins. 22 seconds faster.', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. 3 days = 24 + 24 + 24 = 72 hours. 72 > 70.', tool={'k': 'convert', 'pair': 'd-h', 'rows': [1, 2, 3]}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the unit.', correct_when='Points to seconds', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1, 2]}),
        dict(mode='tap', card='word', prompt='Point to them in order.', steps=[{'prompt': 'Point to the first one.', 'choices': ['A', 'B', 'C'], 'answer': 'B', 'card': 'word'}, {'prompt': 'Point to the second one.', 'choices': ['A', 'B', 'C'], 'answer': 'C', 'card': 'word'}, {'prompt': 'Point to the third one.', 'choices': ['A', 'B', 'C'], 'answer': 'A', 'card': 'word'}], correct_when='Says it (or points while the adult says it): B, C, A', tool={'k': 'convert', 'pair': 'min-s', 'rows': [1, 2]}),
    ],
})
