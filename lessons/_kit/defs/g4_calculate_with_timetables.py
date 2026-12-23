"""Grade 4 · Calculate with timetables.
Sources: WRM Y5 Summer Block 5 (Converting units) Step 6 teaching slides, worksheet, TA pre-teach, true or false and
its Guide D teaching guide (Curriculum Hub). A timetable shows each place in a row and each bus (service) in a
column. A duration is found by counting on from the start time to the end time on a time line: jump to the next
o'clock, then the extra minutes, then add the jumps. Column subtraction of times is not used (1 hour is 60 minutes,
not 100). A gray cell means the bus does not stop there. Contexts fit a school in Qatar (school bus, Doha metro).
Test formats: circle 1 answer (a, b, c, d), True / False, "Explain". Pictures are our own: timetables, time lines,
digital clocks. Year build yb63."""
from defs._yb63 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, choices, TF, wq, Wm, calc, mc, tf_rows,
                        finish, ttable, tline, clocks)

CLK = lambda a, b: {"k": "clock", "time": a, "to": b, "digital": True}

BUSD = [["07:45", "08:10", "08:40"], ["07:58", "08:23", "-"], ["08:12", "08:37", "09:06"], ["08:30", "08:55", "09:20"]]
METROD = [["09:50", "10:20", "10:50"], ["10:02", "10:32", "-"], ["10:18", "10:48", "11:16"], ["10:35", "11:05", "11:33"]]
TB = lambda hl=None: dict({"k": "datatable", "title": "Bus timetable", "cols": ["Bus A", "Bus B", "Bus C"], "rows": ["School", "Souq", "Park", "Library"], "data": BUSD}, **({"highlight": hl} if hl else {}))
TM = lambda hl=None: dict({"k": "datatable", "title": "Metro timetable", "cols": ["Train 1", "Train 2", "Train 3"], "rows": ["Al Wakra", "Airport", "Museum", "Stadium"], "data": METROD}, **({"highlight": hl} if hl else {}))

BUS = ttable(["", "Bus A", "Bus B", "Bus C"],
             [["School", "07:45", "08:10", "08:40"],
              ["Souq", "07:58", "08:23", "-"],
              ["Park", "08:12", "08:37", "09:06"],
              ["Library", "08:30", "08:55", "09:20"]])
METRO = ttable(["", "Train 1", "Train 2", "Train 3"],
               [["Al Wakra", "09:50", "10:20", "10:50"],
                ["Airport", "10:02", "10:32", "-"],
                ["Museum", "10:18", "10:48", "11:16"],
                ["Stadium", "10:35", "11:05", "11:33"]])

WARM4 = [
    calc("8 × 7 =", "56", "Multiplication", "fluency"),
    Wm(big("3 kg = {B} g"), "3,000", "3 kg = ___ g", "Converting units", "last week"),
    Wm(big("2 hours = {B} minutes"), "120", "2 hours = ___ minutes", "Time", "last month"),
    calc("604 − 275 =", "329", "Subtraction", "last term"),
]

L = dict(
    id="G4_Calculate_with_timetables", warm_h=30, check_h=46,
    tools=["clock", "numberline", "grid"],
    grade="Grade 4",
    title="Calculate with timetables",
    ican="I can read a timetable and find how long a journey takes.",
    ccss="4.MD.A.2",
    wrm="WRM Year 5 · Summer Block 5 · Step 6",
    prereq=[
        dict(q=big("09:50 + 20 minutes = {B}"), a="10:10", slide="09:50 + 20 minutes = ___"),
        dict(q=big("From 09:54 to 10:00 is {B} minutes."), a="6", slide="From 09:54 to 10:00 is ___ minutes."),
        dict(q=f'17:00 is in the afternoon. What time is it? Circle 1 answer.{mc(["5 pm", "7 pm", "5 am"])}', a="a) 5 pm",
             slide="17:00 is: 5 pm, 7 pm or 5 am?"),
    ],
    intro=dict(
        vocab=[("timetable", "a chart of the times for each bus or train"), ("duration", "how long something takes"),
               ("hour", "60 minutes")],
        svg=tline(["09:54", "10:00", "11:00", "11:12"], ["6 min", "1 h", "12 min"]),
        rule="Find the start and the end. Count on to the next o'clock. Then add the extra minutes.",
        stem="The duration from ___ to ___ is ___.",
    ),
    ido=[
        dict(prompt="Find the duration from 09:54 to 11:12.", svg=tline(["09:54", "10:00", "11:00", "11:12"], ["6 min", "1 h", "12 min"]),
             work=fr("6 min + 1 h + 12 min = {B} h {B} min"), a="1 h 18 min",
             notes="Jump to the next o'clock (6 min), then 1 hour to 11:00, then 12 min. Add the jumps: 1 h 18 min."),
        dict(wide=True, prompt="Use the bus timetable. Bus B leaves School at 08:10. Find when it gets to the Park.", svg=BUS,
             work=fr("Bus B gets to the Park at {B}."), a="08:37",
             notes="Find the row (Park). Go across to the column (Bus B). Read the time: 08:37."),
        dict(wide=True, prompt="Find how long Bus B takes from School to the Park.", svg=tline(["08:10", "08:37"], ["?"]),
             work=fr("The duration is {B} minutes."), a="27 minutes",
             notes="No o'clock in between: count on from 08:10 to 08:37. 37 − 10 = 27 minutes."),
    ],
    wedo=[
        dict(prompt="Find the duration from 11:56 to 12:25.", svg=tline(["11:56", "12:00", "12:25"], ["?", "?"]),
             work=fr("The duration is {B} minutes."), a="4 + 25 = 29 minutes",
             notes="4 minutes to 12:00, then 25 more. Not 12:25 − 11:56 in columns: an hour is 60 minutes, not 100."),
        dict(wide=True, prompt="Use the bus timetable. Circle why the Souq box for Bus C is gray.", svg=BUS,
             work=choices(["Bus C is late.", "Bus C does not stop there."]), a="Bus C does not stop at the Souq.",
             notes="A gray box means the bus does not stop at that place."),
        dict(wide=True, multistep=False, prompt="Laila is at School at 08:00. 1. Find the next bus. 2. Find when it gets to the Library.", svg=BUS,
             work=frs("Next bus: {B}", "It gets to the Library at {B}."), a="Bus B; 08:55",
             notes="Bus A left at 07:45, so the next bus is Bus B at 08:10. Read across the Library row: 08:55."),
        dict(prompt="Omar says: “08:40 to 09:20 is 80 minutes. I did 920 − 840.” Circle True or False.", work=TF,
             a="False. 08:40 to 09:00 is 20 min, then 20 min: 40 minutes.",
             notes="Count on to the o'clock. Column subtraction treats an hour as 100 minutes."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the duration from 10:45 to 11:10.", svg=tline(["10:45", "11:00", "11:10"], ["?", "?"]),
             work=fr("The duration is {B} minutes."), a="15 + 10 = 25 minutes"),
        dict(stars=1, wide=True, prompt="Use the metro timetable. Find when Train 2 gets to the Museum.", svg=METRO,
             work=fr("Train 2 gets to the Museum at {B}."), a="10:48"),
        dict(stars=1, prompt="Find the duration from 13:50 to 15:05.", svg=tline(["13:50", "14:00", "15:00", "15:05"], ["?", "?", "?"]),
             work=fr("The duration is {B} h {B} min."), a="10 min + 1 h + 5 min = 1 h 15 min"),
        dict(stars=2, wide=True, prompt="Use the metro timetable. Find how long Train 1 takes from Al Wakra to the Stadium.", svg=METRO,
             work=fr("The duration is {B} minutes."), a="09:50 to 10:35: 10 + 35 = 45 minutes"),
        dict(stars=2, wide=True, prompt="Use the metro timetable. Circle the train that does not stop at the Airport.",
             work=mc(["Train 1", "Train 2", "Train 3"]), a="c) Train 3"),
        dict(stars=2, prompt="A lesson starts at 08:35. It ends at 09:20. Find how long the lesson is.", work=fr("The lesson is {B} minutes."),
             a="25 + 20 = 45 minutes"),
        dict(stars=3, wide=True, work=True, multistep=True,
             prompt="Use the metro timetable. Sara is at Al Wakra. Sara must be at the Stadium by 11:10. 1. Find the latest train she can take. 2. Find how long her journey is.", svg=METRO,
             a="Train 2 (gets there at 11:05). 10:20 to 11:05 is 45 minutes."),
        dict(stars=3, wide=True, work=True, multistep=True,
             prompt="A bus leaves every 25 minutes. The first bus is at 07:50. Write the times of the next 3 buses.",
             a="08:15, 08:40, 09:05"),
    ],
    exit=[
        dict(multistep=False, prompt="A train leaves at 10:48. It arrives at 12:05. Find how long the journey is.",
             svg=tline(["10:48", "11:00", "12:00", "12:05"], ["?", "?", "?"]), work=fr("The journey is {B} h {B} min."), a="1 h 17 min"),
        dict(prompt="Use the bus timetable. It is 08:20 at the Souq. Find the time of the next bus.", svg=BUS,
             work=fr("The next bus is at {B}."), a="08:23 (Bus B)"),
    ],
)
L["student_intro"] = "In this lesson we will read timetables and find how long a journey takes."
finish_warm(L, WARM4, "Multiplication chart for box 1; a conversion table for box 2; a clock for box 3; column method on grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 5 · Step 6 · Calculate with timetables"
L["guide_url"] = "https://drive.google.com/file/d/1H1BlKlQ-hA7iTBjt5J4KR3kq6QBOVTeu/view"
L["guide"] = guide(
    one="A timetable shows each place in a row and each bus in a column; a duration is found by counting on from the start time to the end time on a time line, bridging the hour: “The duration from ___ to ___ is ___.”",
    dnm="count on to the next o'clock, then add the extra minutes. Never subtract times in columns: 1 hour is 60 minutes, not 100.",
    model="A time line (open number line): start, the next o'clock, the end; label each jump and add the jumps.",
    avoid="Column subtraction of times; assuming every bus stops at every place.",
    strands=["multiplication (fluency)", "converting units (last week)", "time (last month)", "subtraction (last term)"],
    checks=["09:50 + 20 min = 10:10.", "09:54 to 10:00 is 6 min.", "17:00 is 5 pm."],
    gate="if students subtract times in columns (they get 85 min for a 30 min gap), stop and model the time line: an hour is 60 minutes.",
    vocab=[("timetable", "a chart of the times for each bus or train"), ("duration", "how long something takes"), ("hour", "60 minutes")],
    words=["“Which row is the place? Which column is the bus?”", "“How many minutes to the next o'clock?”",
           "“Then how many more minutes? Add the jumps.”", "“Why does column subtraction not work for time?”"],
    routine="Read the row and the column, find the start and end times, draw a time line, count on, add the jumps.",
    route=["Read the timetable: row = place, column = bus.", "Find the start and the end.", "Draw a time line; mark the next o'clock.",
           "Count on: to the o'clock, then the extra minutes.", "Add the jumps: the duration.", "Then: next bus, latest bus, missing times."],
    ido_watch=["<b>Reads the wrong row or column:</b> “Point to the place, slide across to the bus.”", "<b>Adds past 60:</b> “Stop at the o'clock first.”"],
    talk="Partner A finds the times on the timetable; partner B draws the time line and adds the jumps. Swap.",
    wedo_watch=["<b>Thinks gray is a mistake:</b> “Gray means the bus does not stop there.”", "<b>Agrees with Omar:</b> “Count on: 20 min to 09:00, then 20 min.”"],
    stuck="Give the time line with the o'clock already marked; students label the jumps.",
    indep="Check every student's first ★ problem within 2 minutes. Time lines on the grid paper.",
    skip="Protect: read the timetable and count on to find a duration. Leave the ★★★ problems until durations are secure.",
    exits=["10:48 to 12:05 = 1 h 17 min: counts on and bridges the hour.", "Next bus at the Souq after 08:20 = 08:23: reads the timetable."],
    show="Show: “The next bus from School gets to the Library at 08:30.” (It is 08:00.) True or false? (False: Bus A has gone; Bus B gets there at 08:55.)",
    stems="“The ___ gets to ___ at ___.” “The duration from ___ to ___ is ___.” “I count on to the next hour, then add the extra minutes.”",
    support="Clock tool with a time line, number line, mini whiteboards, a printed timetable to point at.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: timetable, duration, hour.",
                      point="A duration is a length of time, so we count the jumps between two times; the o'clock is a friendly stop because an hour is 60 minutes.",
                      ell="Point to a row: “place”; a column: “bus”. Show a gap with two hands: “duration”.",
                      student="“The duration from 09:54 to 11:12 is 1 hour 18 minutes.” Choral, partner, alone.",
                      tier2="Time line with the o'clock marked; jump with a finger and say each jump.",
                      watch="Students who give a clock time for a duration. Response: “How LONG, not what time.”")

attach(L, {
    "prereq": [
        N("In this problem we add minutes across the hour.", "09:50 + 10 min is 10:00, then 10 more is 10:10.", ["10 min to 10:00.", "10 more minutes.", "10:10."],
          "Frame: “20 minutes after 09:50 is 10:10.”", "Clock tool.", "Writing 09:70. Response: “60 minutes make the next hour.”", tools=[CLK("09:50", "10:10")]),
        N("In this problem we count to the o'clock.", "54 to 60 is 6 minutes.", ["Start at 09:54.", "Count on to 10:00.", "6 minutes."],
          "Frame: “From 09:54 to 10:00 is 6 minutes.”", "Count on fingers: 55, 56, ..., 60.", "Writing 46. Response: “Count on to 60.”", tools=[CLK("09:54", "10:00")]),
        N("In this problem we read a 24-hour time.", "17:00 is 5 hours after 12:00, so 5 pm.", ["17 − 12 = 5.", "Afternoon: pm.", "Circle a)."],
          "Read the choices aloud.", "A 24-hour clock face.", "Circling 7 pm. Response: “17 − 12.”",
          stuck="Gate: if times are not secure, recap the 24-hour clock first.", tools=[CLK("17:00", "17:00")]),
    ],
    "ido": [
        N("In this problem we find a duration.", "We jump to the friendly o'clock, then 1 whole hour, then the last minutes: 6 + 60 + 12 minutes = 1 h 18 min.",
          ["Jump to 10:00: 6 min.", "Jump to 11:00: 1 h.", "Jump to 11:12: 12 min.", "Add: 1 h 18 min."], "Point to each jump; students echo the jump.",
          "Time line drawn for them.", "Writing 1 h 58 min (column). Response: “An hour is 60, not 100.”", say="“How many minutes to the next o'clock?”",
          student="“The duration from 09:54 to 11:12 is 1 hour 18 minutes.”", tools=[CLK("09:54", "11:12")]),
        N("In this problem we read the timetable.", "Rows are places, columns are buses: Park row, Bus B column: 08:37.", ["Find the Park row.", "Find the Bus B column.", "Read 08:37."],
          "Point: “row”, “column”.", "A ruler under the row.", "Reading 08:12 (Bus A). Response: “Which column is Bus B?”", tools=[TB([[2, 1]]), CLK("08:10", "08:37")]),
        N("In this problem we find a journey time.", "No o'clock in between: from 10 minutes to 37 minutes is 27 minutes.", ["Start 08:10.", "End 08:37.", "Count on: 27 minutes."],
          "Frame: “The duration from 08:10 to 08:37 is 27 minutes.”", "Time line.", "Writing 08:27. Response: “How long, not what time.”", tools=[CLK("08:10", "08:37")]),
    ],
    "wedo": [
        N("In this problem we bridge the hour.", "4 minutes to 12:00, then 25: 29 minutes.", ["Jump to 12:00: 4.", "Jump to 12:25: 25.", "Add: 29."],
          "Partner A says the jumps; B writes.", "Label the jumps on the line.", "Writing 69 (column). Response: “Count on to 12:00.”", tools=[CLK("11:56", "12:25")]),
        N("In this problem we read a gray box.", "A gray box has no time: the bus does not stop there.", ["Find the Souq row.", "Bus C: gray.", "Circle “does not stop”."],
          "Read both choices aloud.", "Point along the row.", "Choosing late. Response: “Is there a time?”", tools=[TB([[1, 2]])]),
        N("In this problem we find the next bus.", "At 08:00 Bus A has gone (07:45); Bus B leaves at 08:10 and reaches the Library at 08:55.",
          ["Find buses after 08:00 at School.", "Bus B: 08:10.", "Go down to the Library: 08:55."], "Frame: “The next bus is Bus B.”", "Cross out buses that have gone.",
          "Choosing Bus A. Response: “Has 07:45 already passed?”", tools=[TB([[0, 1], [3, 1]]), CLK("08:10", "08:55")]),
        N("In this problem we check Omar's method.", "Omar treats an hour as 100 minutes. Count on: 20 + 20 = 40 minutes.", ["To 09:00: 20 min.", "To 09:20: 20 min.", "40 minutes: False."],
          "Frame: “Omar is wrong because an hour is 60 minutes.”", "Time line.", "Circling True. Response: “Count on on a time line.”", tools=[CLK("08:40", "09:20")]),
    ],
    "youdo": [
        N("In this problem we bridge the hour.", "15 minutes to 11:00, then 10: 25 minutes.", ["1. Jump to 11:00.", "2. Jump to 11:10.", "3. Add the jumps."],
          "Frame: “The duration is 25 minutes.”", "Time line with 11:00 marked.", "Writing 65. Response: “Count on to the o'clock.”", tell="“Write each jump above the line.”", tools=[CLK("10:45", "11:10")]),
        N("In this problem we read the metro timetable.", "Museum row, Train 2 column: 10:48.", ["1. Find the row.", "2. Find the column.", "3. Read the time."],
          "Frame: “Train 2 gets to the Museum at 10:48.”", "Ruler under the row.", "Reading 10:18. Response: “Which column?”", tell="“Row first, then column.”", tools=[TM([[2, 1]])]),
        N("In this problem the duration is over an hour.", "10 min to 14:00, 1 h to 15:00, 5 min: 1 h 15 min.", ["1. To 14:00: 10 min.", "2. To 15:00: 1 h.", "3. To 15:05: 5 min.", "4. Add."],
          "Frame: “1 hour 15 minutes.”", "Time line.", "Writing 1 h 55 min. Response: “Count on, do not subtract.”", tell="“Hours and minutes: write both.”", tools=[CLK("13:50", "15:05")]),
        N("In this problem we find a journey time.", "★★ 09:50 to 10:00 is 10 min, then 35: 45 minutes.", ["1. Start: 09:50.", "2. End: 10:35.", "3. Count on: 10 + 35."],
          "Frame: “The duration is 45 minutes.”", "Draw a time line on the grid.", "Writing 85. Response: “An hour is 60.”", tell="“Draw a time line first.”", tools=[TM([[0, 0], [3, 0]]), CLK("09:50", "10:35")]),
        N("In this problem we circle 1 answer.", "★★ Train 3 has a gray box at the Airport: it does not stop.", ["1. Find the Airport row.", "2. Find the gray box.", "3. Circle c)."],
          "Read the choices aloud.", "Point along the row.", "Circling a). Response: “Which box has no time?”", tell="“Gray means no stop.”", tools=[TM([[1, 2]])]),
        N("In this problem we find how long a lesson is.", "★★ 25 min to 09:00, then 20: 45 minutes.", ["1. To 09:00: 25.", "2. To 09:20: 20.", "3. Add: 45."],
          "Frame: “The lesson is 45 minutes.”", "Clock tool.", "Writing 85. Response: “Count on to 09:00.”", tell="“Draw your own time line.”", tools=[CLK("08:35", "09:20")]),
        N("In this problem we choose a train.", "★★★ Train 2 arrives 11:05 (before 11:10); Train 3 arrives 11:33 (too late). 10:20 to 11:05 is 40 + 5 = 45 minutes.",
          ["1. Read the Stadium row.", "2. Find the latest time before 11:10.", "3. Find when it leaves Al Wakra.", "4. Find the duration."],
          "Frame: “Sara takes Train 2.”", "Cross out times after 11:10.", "Choosing Train 3. Response: “Does 11:33 come before 11:10?”", tell="“Check the arrive time first.”",
          reveals="Uses a timetable to plan. Skip if overloaded.", tools=[TM([[3, 1]]), CLK("10:20", "11:05")]),
        N("In this problem we make a timetable.", "★★★ Add 25 minutes each time: 08:15, 08:40, 09:05.", ["1. 07:50 + 10 = 08:00.", "2. + 15 = 08:15.", "3. Add 25 again.", "4. Add 25 again."],
          "Frame: “The next bus is at ___.”", "Clock tool to add 25.", "Writing 07:75. Response: “60 minutes make the next hour.”", tell="“Bridge the hour each time.”",
          reveals="Adds equal intervals across the hour. Skip if overloaded.", tools=[CLK("07:50", "09:05")]),
    ],
    "exit": [
        N("In this problem we find a duration.", "12 min to 11:00, 1 h to 12:00, 5 min to 12:05: 1 h 17 min.", ["Label the jumps: 12 min, 1 h, 5 min.", "Add: 1 h 17 min."], "Read the problem aloud.", "Allow the time line.",
          "Column subtraction (1 h 57 min). Note it for tomorrow.", reveals="1 h 17 min. Counts on and bridges the hour.", tools=[CLK("10:48", "12:05")]),
        N("In this problem we find the next bus.", "After 08:20 at the Souq: Bus B at 08:23.", ["Find the Souq row.", "First time after 08:20."], "Read the problem aloud.",
          "Allow pointing.", "Choosing 07:58. Note it for tomorrow.", reveals="08:23. Reads the timetable.", tools=[TB([[1, 1]])]),
    ],
})
# ---- 26 Nov (QA qw5): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = dict(getattr(g, "kw", {}) or {})
            if kw:
                kw.setdefault("tools", s["tools"]); kw["support"] = s
                p["guide"] = gd(**kw)
            else:
                p["guide"] = g + _gd0(support=s)


def _du(a, b, jumps, ans):
    """support card: a duration from a to b by counting on (a geared clock, then a time line)."""
    return _sup([f"Set a geared clock to {a}.", "Turn the minute hand to the next o'clock. Count the minutes.", f"Keep turning to {b}. Count each part.", f"Add the parts: {ans}."],
                [f"Draw a time line: {', '.join(jumps)}.", "Write each jump above the line. Add the jumps."],
                "“We count on to the o'clock because an hour is 60 minutes.”", [CLK(a, b)])


def _rd(tool, place, col, t):
    return _sup([f"Put a ruler under the {place} row.", f"Slide a finger across to the {col} column.", f"Read the time: {t}."],
                ["Highlight the row and the column. The time is where they cross."], "“Row = place. Column = bus or train.”", [tool])


_add_support(L, {
    "prereq": [
        _du("09:50", "10:10", ["09:50", "10:00", "10:10"], "10 + 10 = 20 minutes: 10:10"),
        _du("09:54", "10:00", ["09:54", "10:00"], "6 minutes"),
        _sup(["Use a 24-hour clock card: count on from 12:00. 13 is 1 pm ... 17 is 5 pm."], ["Number line 12 to 17: 5 jumps of 1 hour after noon."],
             "“After 12:00, take away 12 for the pm time.”", [CLK("17:00", "17:00"), {"k": "numberline", "from": 12, "to": 17, "step": 1, "labels": "all", "marks": [17]}]),
    ],
    "ido": [_du("09:54", "11:12", ["09:54", "10:00", "11:00", "11:12"], "6 min + 1 h + 12 min = 1 h 18 min"),
            _rd(TB([[2, 1]]), "Park", "Bus B", "08:37"),
            _du("08:10", "08:37", ["08:10", "08:37"], "27 minutes")],
    "wedo": [_du("11:56", "12:25", ["11:56", "12:00", "12:25"], "4 + 25 = 29 minutes"),
             _sup(["Put a ruler under the Souq row.", "Slide to Bus C: no time, only gray.", "No time means the bus does not stop."], ["Shade every gray box on a copy of the timetable."],
                  "“A gray box has no time: no stop.”", [TB([[1, 2]])]),
             _sup(["Cover the buses that left before 08:00 (Bus A at 07:45).", "The first bus left is Bus B at 08:10.", "Slide down the Bus B column to the Library: 08:55."],
                  ["Time line: 07:45, 08:00 (Laila), 08:10."], "“The next bus is the first one after 08:00.”", [TB([[0, 1], [3, 1]])]),
             _du("08:40", "09:20", ["08:40", "09:00", "09:20"], "20 + 20 = 40 minutes, not 80")],
    "youdo": [_du("10:45", "11:10", ["10:45", "11:00", "11:10"], "15 + 10 = 25 minutes"),
              _rd(TM([[2, 1]]), "Museum", "Train 2", "10:48"),
              _du("13:50", "15:05", ["13:50", "14:00", "15:00", "15:05"], "10 min + 1 h + 5 min = 1 h 15 min"),
              _du("09:50", "10:35", ["09:50", "10:00", "10:35"], "10 + 35 = 45 minutes"),
              _sup(["Ruler under the Airport row.", "Find the box with no time: Train 3."], ["Shade the gray box."], "“Gray: the train does not stop.”", [TM([[1, 2]])]),
              _du("08:35", "09:20", ["08:35", "09:00", "09:20"], "25 + 20 = 45 minutes"),
              _sup(["Ruler under the Stadium row. Cover every time after 11:10.", "The latest one left: Train 2 at 11:05. It leaves Al Wakra at 10:20.", "Clock: 10:20 to 11:00 is 40 min, then 5: 45 minutes."],
                   ["Time line: 10:20, 11:00, 11:05, 11:10."], "“Latest means the last one that is still in time.”", [TM([[0, 1], [3, 1]]), CLK("10:20", "11:05")]),
              _sup(["Set a clock to 07:50. Turn on 25 minutes: 10 to 08:00, then 15: 08:15.", "Turn on 25 more: 08:40. Then 20 to 09:00 and 5: 09:05."],
                   ["Time line with jumps of 25: 07:50, 08:15, 08:40, 09:05."], "“Each jump is 25 minutes. Bridge the hour.”",
                   [CLK("07:50", "08:15"), {"k": "numberline", "from": 0, "to": 75, "step": 5, "labels": [0, 25, 50, 75], "jumps": [[0, 25, "+ 25"], [25, 50, "+ 25"], [50, 75, "+ 25"]]}])],
    "exit": [_du("10:48", "12:05", ["10:48", "11:00", "12:00", "12:05"], "12 min + 1 h + 5 min = 1 h 17 min"),
             _rd(TB([[1, 1]]), "Souq", "next bus after 08:20 (Bus B)", "08:23")],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply 8 × 7.", steps=["Find 8 × 5 = 40.", "Add 8 × 2 = 16.", "40 + 16 = 56."],
       point="7 is 5 and 2, so 8 × 7 is 8 fives and 8 twos: 40 + 16 = 56.", ell="Frame: “8 groups of 7 is 56.”",
       tier2="Multiplication chart: row 8, column 7.", watch="Writing 54 or 64. Response: “8 fives and 8 twos.”",
       tools=[{"k": "multchart", "hit": [8, 7]}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}],
       support=_sup(["Make 8 rows of 7 counters.", "Split each row: 5 and 2. 40 and 16.", "56."], ["Draw an 8 by 7 array split after 5 columns."],
                    "“8 sevens is 8 fives and 8 twos.”", [{"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}])),
    gd(intro="In this box we change kilograms to grams.", steps=["1 kg = 1,000 g.", "3 kg = 3 × 1,000 g.", "Write 3,000."],
       point="Each kilogram is 1,000 grams, so 3 kilograms are 3 groups of 1,000 grams.", ell="Frame: “3 kg is 3,000 g.”",
       tier2="Conversion table: 1 kg, 2 kg, 3 kg.", watch="Writing 300. Response: “1 kg is 1,000 g, not 100 g.”",
       tools=[{"k": "convert", "pair": "kg-g", "rows": [1, 2, 3]}],
       support=_sup(["Hold a 1 kg bag. It balances 1,000 g of small weights.", "3 bags: 3 × 1,000 g = 3,000 g."], ["Bar model: 3 equal parts of 1,000 g."],
                    "“1 kg is 1,000 g.”", [{"k": "convert", "pair": "kg-g", "rows": [1, 2, 3]}])),
    gd(intro="In this box we change hours to minutes.", steps=["1 hour = 60 minutes.", "2 hours = 60 + 60.", "Write 120."],
       point="Each hour is 60 minutes, so 2 hours are 60 + 60 = 120 minutes.", ell="Frame: “2 hours is 120 minutes.”",
       tier2="Turn the clock hand 2 full turns.", watch="Writing 200. Response: “An hour is 60 minutes, not 100.”",
       tools=[{"k": "convert", "pair": "h-min", "rows": [1, 2, 3]}],
       support=_sup(["Turn the minute hand of a clock all the way around 2 times.", "Each turn is 60 minutes: 120."], ["Bar model: 2 equal parts of 60."],
                    "“1 hour is 60 minutes.”", [{"k": "clock", "time": "1:00", "to": "3:00"}])),
    gd(intro="In this box we subtract 604 − 275.", steps=["Exchange: 604 is 5 hundreds, 9 tens, 14 ones.", "Ones 14 − 5 = 9. Tens 9 − 7 = 2. Hundreds 5 − 2 = 3.", "Write 329."],
       point="604 has 0 tens, so we exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", ell="Frame: “I exchange 1 hundred for 10 tens.”",
       tier2="Count on from 275: 25 to 300, 300 to 600, 4 to 604: 329.", watch="Writing 471 (5 − 4). Response: “Top number first: 4 − 5, exchange.”",
       tools=[{"k": "column", "op": "-", "a": 604, "b": 275}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "604"}],
       support=_sup(["Build 604 with base 10.", "Swap 1 hundred for 10 tens, 1 ten for 10 ones.", "Take away 275: 329 left."],
                    ["Number line: 275 jump 25 to 300, 300 to 600, 4 to 604.", "25 + 300 + 4 = 329."], "“Find the difference: count up from 275.”",
                    [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "604"}, {"k": "numberline", "from": 260, "to": 620, "step": 20, "open": True, "jumps": [[275, 300, "+ 25"], [300, 600, "+ 300"], [600, 604, "+ 4"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g
finish(L)


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [8, 7]}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}, {"k": "column", "op": "x", "a": "8", "b": "7"}],
        [{"k": "convert", "pair": "kg-g", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 3000, "step": 1000, "label": "g"}}, {"k": "ratiotable", "rows": ["kg", "g"], "pairs": [[1, 1000], [2, 2000], [3, 3000]]}],
        [{"k": "convert", "pair": "h-min", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "h"}, "bottom": {"from": 0, "to": 180, "step": 60, "label": "min"}}, {"k": "ratiotable", "rows": ["h", "min"], "pairs": [[1, 60], [2, 120], [3, 180]]}],
        [{"k": "column", "op": "-", "a": 604, "b": 275}, {"k": "base10", "a": 604, "b": 275, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "604"}],
    ],
    "prereq": [
        [{"k": "clock", "time": "09:50", "to": "10:10", "digital": True}, {"k": "timeline", "start": "09:50", "end": "10:10", "ticks": 5}, {"k": "numberline", "from": 50, "to": 70, "open": True, "jumps": [[50, 70, "+20"]]}],
        [{"k": "clock", "time": "09:54", "to": "10:00", "digital": True}, {"k": "timeline", "start": "09:54", "end": "10:00", "ticks": 5}],
        [{"k": "clock", "time": "17:00", "to": "17:00", "digital": True}, {"k": "numberline", "from": 12, "to": 17, "step": 1, "labels": "all", "marks": [17]}],
    ],
    "ido": [
        [{"k": "clock", "time": "09:54", "to": "11:12", "digital": True}, {"k": "timeline", "start": "09:54", "end": "11:12", "ticks": 5}],
        [{"k": "datatable", "title": "Bus timetable", "cols": ["Bus A", "Bus B", "Bus C"], "rows": ["School", "Souq", "Park", "Library"], "data": [["07:45", "08:10", "08:40"], ["07:58", "08:23", "-"], ["08:12", "08:37", "09:06"], ["08:30", "08:55", "09:20"]], "highlight": [[2, 1]]}, {"k": "timeline", "start": "08:10", "end": "08:37", "ticks": 5}, {"k": "clock", "time": "08:10", "to": "08:37", "digital": True}],
        [{"k": "clock", "time": "08:10", "to": "08:37", "digital": True}, {"k": "timeline", "start": "08:10", "end": "08:37", "ticks": 5}],
    ],
    "wedo": [
        [{"k": "clock", "time": "11:56", "to": "12:25", "digital": True}, {"k": "timeline", "start": "11:56", "end": "12:25", "ticks": 5}],
        [{"k": "datatable", "title": "Bus timetable", "cols": ["Bus A", "Bus B", "Bus C"], "rows": ["School", "Souq", "Park", "Library"], "data": [["07:45", "08:10", "08:40"], ["07:58", "08:23", "-"], ["08:12", "08:37", "09:06"], ["08:30", "08:55", "09:20"]], "highlight": [[1, 2]]}, {"k": "timeline", "start": "07:45", "end": "08:40", "ticks": 5, "jumps": ["07:58", "08:10", "08:23"]}, {"k": "clock", "time": "7:58", "to": "8:23"}],
        [{"k": "datatable", "title": "Bus timetable", "cols": ["Bus A", "Bus B", "Bus C"], "rows": ["School", "Souq", "Park", "Library"], "data": [["07:45", "08:10", "08:40"], ["07:58", "08:23", "-"], ["08:12", "08:37", "09:06"], ["08:30", "08:55", "09:20"]], "highlight": [[0, 1], [3, 1]]}, {"k": "timeline", "start": "08:10", "end": "08:55", "ticks": 5}, {"k": "clock", "time": "08:10", "to": "08:55", "digital": True}],
        [{"k": "clock", "time": "08:40", "to": "09:20", "digital": True}, {"k": "timeline", "start": "08:40", "end": "09:20", "ticks": 5}, {"k": "numberline", "from": 80, "to": 920, "open": True, "jumps": [[920, 80, "−840"]]}],
    ],
    "youdo": [
        [{"k": "clock", "time": "10:45", "to": "11:10", "digital": True}, {"k": "timeline", "start": "10:45", "end": "11:10", "ticks": 5}],
        [{"k": "datatable", "title": "Metro timetable", "cols": ["Train 1", "Train 2", "Train 3"], "rows": ["Al Wakra", "Airport", "Museum", "Stadium"], "data": [["09:50", "10:20", "10:50"], ["10:02", "10:32", "-"], ["10:18", "10:48", "11:16"], ["10:35", "11:05", "11:33"]], "highlight": [[2, 1]]}, {"k": "clock", "time": "10:20", "to": "10:48"}, {"k": "timeline", "start": "10:20", "end": "10:48", "ticks": 5}],
        [{"k": "clock", "time": "13:50", "to": "15:05", "digital": True}, {"k": "timeline", "start": "13:50", "end": "15:05", "ticks": 5}],
        [{"k": "datatable", "title": "Metro timetable", "cols": ["Train 1", "Train 2", "Train 3"], "rows": ["Al Wakra", "Airport", "Museum", "Stadium"], "data": [["09:50", "10:20", "10:50"], ["10:02", "10:32", "-"], ["10:18", "10:48", "11:16"], ["10:35", "11:05", "11:33"]], "highlight": [[0, 0], [3, 0]]}, {"k": "timeline", "start": "09:50", "end": "10:35", "ticks": 5}, {"k": "clock", "time": "09:50", "to": "10:35", "digital": True}],
        [{"k": "datatable", "title": "Metro timetable", "cols": ["Train 1", "Train 2", "Train 3"], "rows": ["Al Wakra", "Airport", "Museum", "Stadium"], "data": [["09:50", "10:20", "10:50"], ["10:02", "10:32", "-"], ["10:18", "10:48", "11:16"], ["10:35", "11:05", "11:33"]], "highlight": [[1, 2]]}, {"k": "timeline", "start": "09:50", "end": "10:50", "ticks": 5, "jumps": ["10:02", "10:20", "10:32"]}, {"k": "clock", "time": "10:02", "to": "10:32"}],
        [{"k": "clock", "time": "08:35", "to": "09:20", "digital": True}, {"k": "timeline", "start": "08:35", "end": "09:20", "ticks": 5}],
        [{"k": "datatable", "title": "Metro timetable", "cols": ["Train 1", "Train 2", "Train 3"], "rows": ["Al Wakra", "Airport", "Museum", "Stadium"], "data": [["09:50", "10:20", "10:50"], ["10:02", "10:32", "-"], ["10:18", "10:48", "11:16"], ["10:35", "11:05", "11:33"]], "highlight": [[3, 1]]}, {"k": "timeline", "start": "10:20", "end": "11:05", "ticks": 5}, {"k": "clock", "time": "10:20", "to": "11:05", "digital": True}],
        [{"k": "clock", "time": "07:50", "to": "09:05", "digital": True}, {"k": "timeline", "start": "07:50", "end": "09:05", "ticks": 5}, {"k": "numberline", "from": 0, "to": 75, "step": 5, "labels": [0, 25, 50, 75], "jumps": [[0, 25, "+ 25"], [25, 50, "+ 25"], [50, 75, "+ 25"]]}],
    ],
    "exit": [
        [{"k": "clock", "time": "10:48", "to": "12:05", "digital": True}, {"k": "timeline", "start": "10:48", "end": "12:05", "ticks": 5}],
        [{"k": "datatable", "title": "Bus timetable", "cols": ["Bus A", "Bus B", "Bus C"], "rows": ["School", "Souq", "Park", "Library"], "data": [["07:45", "08:10", "08:40"], ["07:58", "08:23", "-"], ["08:12", "08:37", "09:06"], ["08:30", "08:55", "09:20"]], "highlight": [[1, 1]]}, {"k": "clock", "time": "8:20", "to": "8:23"}, {"k": "timeline", "start": "08:20", "end": "08:37", "ticks": 5, "jumps": ["08:23"]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}),
        ({"k": "convert", "pair": "kg-g", "rows": [1, 2, 3]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 3000, "step": 1000, "label": "g"}}, {"k": "convert", "pair": "kg-g", "rows": [1, 2, 3]}]),
        ({"k": "clock", "time": "1:00", "to": "3:00"}, {"k": "convert", "pair": "h-min", "rows": [1, 2, 3]}),
        ([{"k": "base10", "a": 604, "b": 275, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "604"}], {"k": "numberline", "from": 260, "to": 620, "step": 20, "open": True, "jumps": [[275, 300, "+ 25"], [300, 600, "+ 300"], [600, 604, "+ 4"]]}),
    ],
    "prereq": [
        ({"k": "clock", "time": "09:50", "to": "10:10", "digital": True}, [{"k": "timeline", "start": "09:50", "end": "10:10", "ticks": 5}, {"k": "clock", "time": "09:50", "to": "10:10", "digital": True}]),
        ({"k": "clock", "time": "09:54", "to": "10:00", "digital": True}, [{"k": "timeline", "start": "09:54", "end": "10:00", "ticks": 5}, {"k": "clock", "time": "09:54", "to": "10:00", "digital": True}]),
        ({"k": "clock", "time": "17:00", "to": "17:00", "digital": True}, {"k": "numberline", "from": 12, "to": 17, "step": 1, "labels": "all", "marks": [17]}),
    ],
    "ido": [
        ({"k": "clock", "time": "09:54", "to": "11:12", "digital": True}, [{"k": "timeline", "start": "09:54", "end": "11:12", "ticks": 5}, {"k": "clock", "time": "09:54", "to": "11:12", "digital": True}]),
        ({"k": "datatable", "title": "Bus timetable", "cols": ["Bus A", "Bus B", "Bus C"], "rows": ["School", "Souq", "Park", "Library"], "data": [["07:45", "08:10", "08:40"], ["07:58", "08:23", "-"], ["08:12", "08:37", "09:06"], ["08:30", "08:55", "09:20"]], "highlight": [[2, 1]]}, {"k": "clock", "time": "08:10", "to": "08:37", "digital": True}),
        ({"k": "clock", "time": "08:10", "to": "08:37", "digital": True}, [{"k": "timeline", "start": "08:10", "end": "08:37", "ticks": 5}, {"k": "clock", "time": "08:10", "to": "08:37", "digital": True}]),
    ],
    "wedo": [
        ({"k": "clock", "time": "11:56", "to": "12:25", "digital": True}, [{"k": "timeline", "start": "11:56", "end": "12:25", "ticks": 5}, {"k": "clock", "time": "11:56", "to": "12:25", "digital": True}]),
        ({"k": "datatable", "title": "Bus timetable", "cols": ["Bus A", "Bus B", "Bus C"], "rows": ["School", "Souq", "Park", "Library"], "data": [["07:45", "08:10", "08:40"], ["07:58", "08:23", "-"], ["08:12", "08:37", "09:06"], ["08:30", "08:55", "09:20"]], "highlight": [[1, 2]]}, {"k": "datatable", "title": "Bus timetable", "cols": ["Bus A", "Bus B", "Bus C"], "rows": ["School", "Souq", "Park", "Library"], "data": [["07:45", "08:10", "08:40"], ["07:58", "08:23", "-"], ["08:12", "08:37", "09:06"], ["08:30", "08:55", "09:20"]], "highlight": [[1, 2]]}),
        ({"k": "datatable", "title": "Bus timetable", "cols": ["Bus A", "Bus B", "Bus C"], "rows": ["School", "Souq", "Park", "Library"], "data": [["07:45", "08:10", "08:40"], ["07:58", "08:23", "-"], ["08:12", "08:37", "09:06"], ["08:30", "08:55", "09:20"]], "highlight": [[0, 1], [3, 1]]}, [{"k": "timeline", "start": "08:10", "end": "08:55", "ticks": 5}, {"k": "clock", "time": "08:10", "to": "08:55", "digital": True}]),
        ({"k": "clock", "time": "08:40", "to": "09:20", "digital": True}, [{"k": "timeline", "start": "08:40", "end": "09:20", "ticks": 5}, {"k": "clock", "time": "08:40", "to": "09:20", "digital": True}]),
    ],
    "youdo": [
        ({"k": "clock", "time": "10:45", "to": "11:10", "digital": True}, [{"k": "timeline", "start": "10:45", "end": "11:10", "ticks": 5}, {"k": "clock", "time": "10:45", "to": "11:10", "digital": True}]),
        ({"k": "datatable", "title": "Metro timetable", "cols": ["Train 1", "Train 2", "Train 3"], "rows": ["Al Wakra", "Airport", "Museum", "Stadium"], "data": [["09:50", "10:20", "10:50"], ["10:02", "10:32", "-"], ["10:18", "10:48", "11:16"], ["10:35", "11:05", "11:33"]], "highlight": [[2, 1]]}, {"k": "datatable", "title": "Metro timetable", "cols": ["Train 1", "Train 2", "Train 3"], "rows": ["Al Wakra", "Airport", "Museum", "Stadium"], "data": [["09:50", "10:20", "10:50"], ["10:02", "10:32", "-"], ["10:18", "10:48", "11:16"], ["10:35", "11:05", "11:33"]], "highlight": [[2, 1]]}),
        ({"k": "clock", "time": "13:50", "to": "15:05", "digital": True}, [{"k": "timeline", "start": "13:50", "end": "15:05", "ticks": 5}, {"k": "clock", "time": "13:50", "to": "15:05", "digital": True}]),
        ({"k": "clock", "time": "09:50", "to": "10:35", "digital": True}, [{"k": "timeline", "start": "09:50", "end": "10:35", "ticks": 5}, {"k": "clock", "time": "09:50", "to": "10:35", "digital": True}]),
        ({"k": "datatable", "title": "Metro timetable", "cols": ["Train 1", "Train 2", "Train 3"], "rows": ["Al Wakra", "Airport", "Museum", "Stadium"], "data": [["09:50", "10:20", "10:50"], ["10:02", "10:32", "-"], ["10:18", "10:48", "11:16"], ["10:35", "11:05", "11:33"]], "highlight": [[1, 2]]}, {"k": "datatable", "title": "Metro timetable", "cols": ["Train 1", "Train 2", "Train 3"], "rows": ["Al Wakra", "Airport", "Museum", "Stadium"], "data": [["09:50", "10:20", "10:50"], ["10:02", "10:32", "-"], ["10:18", "10:48", "11:16"], ["10:35", "11:05", "11:33"]], "highlight": [[1, 2]]}),
        ({"k": "clock", "time": "08:35", "to": "09:20", "digital": True}, [{"k": "timeline", "start": "08:35", "end": "09:20", "ticks": 5}, {"k": "clock", "time": "08:35", "to": "09:20", "digital": True}]),
        ({"k": "clock", "time": "10:20", "to": "11:05", "digital": True}, [{"k": "timeline", "start": "10:20", "end": "11:05", "ticks": 5}, {"k": "clock", "time": "10:20", "to": "11:05", "digital": True}]),
        ({"k": "clock", "time": "07:50", "to": "08:15", "digital": True}, [{"k": "timeline", "start": "07:50", "end": "09:05", "ticks": 5}, {"k": "clock", "time": "07:50", "to": "09:05", "digital": True}]),
    ],
    "exit": [
        ({"k": "clock", "time": "10:48", "to": "12:05", "digital": True}, [{"k": "timeline", "start": "10:48", "end": "12:05", "ticks": 5}, {"k": "clock", "time": "10:48", "to": "12:05", "digital": True}]),
        ({"k": "datatable", "title": "Bus timetable", "cols": ["Bus A", "Bus B", "Bus C"], "rows": ["School", "Souq", "Park", "Library"], "data": [["07:45", "08:10", "08:40"], ["07:58", "08:23", "-"], ["08:12", "08:37", "09:06"], ["08:30", "08:55", "09:20"]], "highlight": [[1, 1]]}, {"k": "datatable", "title": "Bus timetable", "cols": ["Bus A", "Bus B", "Bus C"], "rows": ["School", "Souq", "Park", "Library"], "data": [["07:45", "08:10", "08:40"], ["07:58", "08:23", "-"], ["08:12", "08:37", "09:06"], ["08:30", "08:55", "09:20"]], "highlight": [[1, 1]]}),
    ],
})
# ---- end best tools ----
