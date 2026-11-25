"""Grade 4 · Read and interpret timetables.
Sources: WRM Y5 Spring Block 5 (Statistics) Step 5 teaching slides, worksheet, answers, true / false and its Guide D
teaching guide (Curriculum Hub). A timetable is a table of times: each row is a stop, each column is one bus or
train. To follow one bus, read DOWN its column; to find when a bus is at a stop, finger on the stop and slide across.
A dash (–) means the train does not stop there. How long a trip takes = count on from the start time to the end
time on a time line (to the next o'clock first, then the minutes left). Times are 24-hour (13:20). CCSS 4.MD.A.2
(elapsed time word problems). Qatar contexts: a city bus, a school bus, a metro-style train with made-up station names
(no real brands or logos). Test formats: 4-option multiple choice, True / False rows, True / False with "Explain",
"Explain why", 2-step problems with a working grid (multistep=True). Simplified for Grade 4 (SPED / ELL).
Pictures are our own. Year build yb59. The site lists this title in G4 W27 (and W28)."""
from defs._yb59 import N, attach, finish_warm, guide, gd, big, fr, frs, choices, TF, wq, Wm, calc, mc, tf_rows
from defs._yb59_tab import tline, bus, train, sbus, day_plan

CLK = lambda t, to=None: {"k": "clock", "time": t, **({"to": to} if to else {})}
TL = {"k": "numberline"}

WARM4 = [
    calc("7 × 6 =", "42", "Multiplication facts", "fluency"),
    Wm(wq("A square has 9 cm sides. Find the perimeter.") + big("{B} cm"), "36 cm", "Square with 9 cm sides: perimeter?",
       "Perimeter", "last week"),
    Wm(wq("An angle is 45°. Circle its type.") + choices(["acute", "right", "obtuse"]), "acute", "45°: acute, right or obtuse?",
       "Angles", "last month"),
    Wm(wq("Write 15:40 as a 12-hour time.") + big("{B} p.m."), "3:40 p.m.", "15:40 = ___ p.m.", "24-hour clock", "last term"),
]

L = dict(
    id="G4_Read_and_interpret_timetables", warm_h=30, check_h=46,
    tools=["clock", "numberline", "grid"],
    grade="Grade 4",
    title="Read and interpret timetables",
    ican="I can read a timetable and find how long a trip takes.",
    ccss="4.MD.A.2",
    wrm="WRM Year 5 · Spring Block 5 · Step 5",
    prereq=[
        dict(q=wq("How many minutes are in 1 hour?") + big("{B} minutes"), a="60", slide="1 hour = ___ minutes"),
        dict(q=wq("A trip starts at 8:15. It ends at 8:50. How long is the trip?") + big("{B} minutes"), a="35",
             slide="8:15 to 8:50: how long?", multistep=False),
        dict(q=wq("What lesson starts at 09:40?", day_plan()) + big("{B}"), a="Break", slide="What starts at 09:40?"),
    ],
    intro=dict(
        vocab=[("timetable", "a table of times"), ("leave", "go from a stop"), ("arrive", "get to a stop")],
        svg=bus(ring=[(0, 1), (2, 1)], hcol=1),
        rule="One column is one bus. Read down the column to follow the bus.",
        stem="The ___ bus leaves ___ at ___. It arrives at ___ at ___.",
    ),
    ido=[
        dict(prompt="The 12:30 bus leaves the bus station. When does it arrive at the Pool?", svg=bus(ring=[(0, 1), (2, 1)]),
             work=big("{B}"), a="13:03", notes="Find the 12:30 column. Read down to the Pool row: 13:03."),
        dict(prompt="Huda is at the Health center at 13:55. 1. Find the next bus. 2. When does it arrive at the Library?",
             svg=bus(), work=fr("The next bus is at {B}.") + fr("It arrives at {B}."), a="14:20; 14:35", multistep=False,
             notes="Health center row: 13:20 is gone, 14:20 is next. Read down: Library 14:35."),
        dict(prompt="How long does the 14:37 bus take from School to the Library?",
             svg=tline([(0, "14:37"), (0.4, "15:00"), (1, "15:35")], [(0, 1, "23 min"), (1, 2, "35 min")], w=560),
             work=big("{B} minutes"), a="58 (23 + 35)", notes="Count on to 15:00: 23 minutes. Then 15:00 to 15:35: 35 minutes. 23 + 35 = 58."),
    ],
    wedo=[
        dict(prompt="Circle the train that does not stop at Souq Road.", svg=train(), work=mc(["08:10", "08:30", "09:10", "09:30"]),
             a="b) 08:30"),
        dict(prompt="Omar is at Souq Road. He gets on the 10:01 train. When does it arrive at the Museum?", svg=train(ring=[(1, 4)]),
             work=big("{B}"), a="10:36"),
        dict(prompt="The 08:10 train leaves Al Bahar. How long is the trip to the Museum?",
             svg=tline([(0, "08:10"), (0.75, ""), (1, "09:16")], [(0, 1, ""), (1, 2, "")], w=560),
             work=frs("{B} hour", "{B} minutes"), a="1 hour 6 minutes (08:10 to 09:10 is 1 hour, then 6 minutes)", multistep=True),
        dict(prompt="Tiny says: “The 08:30 train and the 09:30 train take the same time to City Center.” Circle True or False. Explain.",
             svg=train(), work=TF + fr("The 09:30 train takes {B} minutes longer."),
             a="False. 08:30 to 09:49 is 1 hour 19 minutes. 09:30 to 10:53 is 1 hour 23 minutes. 4", multistep=True),
    ],
    youdo=[
        dict(stars=1, prompt="The 07:00 bus leaves Palm Street. When does it arrive at School?", svg=sbus(), work=big("{B}"), a="07:35"),
        dict(stars=1, prompt="The 06:40 bus leaves Palm Street. Circle the time it is at the Market.", svg=sbus(),
             work=mc(["06:52", "07:05", "07:15", "07:25"]), a="b) 07:05"),
        dict(stars=1, prompt="How long does the 07:20 bus take from Palm Street to School?", svg=sbus(), work=big("{B} minutes"),
             a="35 (07:20 to 07:55)"),
        dict(stars=2, prompt="Sara must be at School by 07:40. She waits at the Sports Club. Which is the latest bus she can take?",
             svg=sbus(), work=fr("The bus at {B}"), a="07:12 (it arrives at 07:35)", multistep=False),
        dict(stars=2, prompt="The 09:30 train is at the Park at 10:22. How long is the trip from the Park to City Center?", svg=train(),
             work=big("{B} minutes"), a="31 (10:22 to 10:53)"),
        dict(stars=2, prompt="Circle True or False for each sentence.", svg=train(),
             work=tf_rows("The 08:30 train stops at the Museum.", "The 09:10 train arrives at City Center at 10:31."),
             a="False; True"),
        dict(stars=3, prompt="Ali takes the 09:10 train from Al Bahar to City Center. How long is the trip?", svg=None,
             work=frs("{B} hour", "{B} minutes"), a="1 hour 21 minutes (09:10 to 10:10 is 1 hour, 10:10 to 10:31 is 21 minutes)", multistep=True),
        dict(stars=3, prompt="The 08:30 train is faster than the 08:10 train. Explain why.", svg=train(),
             work=fr("It does not stop at {B} stations."),
             a="2 (Souq Road and the Museum), so it takes 1 hour 19 minutes, not 1 hour 23 minutes"),
    ],
    exit=[
        dict(wide=True, prompt="The 13:30 bus leaves the bus station. When does it arrive at the Health center?", svg=bus(), work=big("{B}"),
             a="14:20"),
        dict(wide=True, prompt="A train leaves at 12:15. It arrives at 14:31. How long is the trip?",
             svg=tline([(0, "12:15"), (0.82, "14:15"), (1, "14:31")], [(0, 1, ""), (1, 2, "")], w=560),
             work=frs("{B} hours", "{B} minutes"), a="2 hours 16 minutes"),
    ],
)
L["student_intro"] = "In this lesson we will read timetables. We find when a bus arrives and how long a trip takes."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a square on cm grid paper for box 2, an angle card with a right angle "
                      "for box 3 and a 24-hour clock card for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 5 · Step 5 · Read and interpret timetables"
L["guide_url"] = "https://drive.google.com/file/d/1qAtzaIkZXfkpOmuWNijCM8Oryz7CjZXx/view"
L["guide"] = guide(
    one="A timetable shows when each bus or train is at each stop: “one column is one bus, read down to follow it”, and we count on "
        "from the start time to the end time to find how long a trip takes.",
    dnm="stay in ONE column to follow one bus; count on to the next o'clock first, then add the minutes left (time is not base 10).",
    model="A big timetable with one column highlighted and the times ringed. A time line with jumps: to the o'clock, then the minutes.",
    avoid="Subtracting times in columns (14:37 from 15:35 like whole numbers); 12-hour a.m. / p.m. in the timetables.",
    strands=["multiplication facts (fluency)", "perimeter (last week)", "angles (last month)", "24-hour clock (last term)"],
    checks=["Knows 1 hour = 60 minutes.", "Finds a short duration within one hour.", "Reads one cell of a table."],
    gate="if counting on within the hour is not secure, practice on a clock or time line before the timetables.",
    vocab=[("timetable", "a table of times"), ("leave", "go from a stop"), ("arrive", "get to a stop")],
    words=["“One column is one bus. Read down.”", "“Finger on the stop. Slide across to the time.”",
           "“Count on to the o'clock first, then the minutes.”"],
    routine="Find the bus (column), find the stop (row), read the time; for a trip, write both times and count on along a time line.",
    route=["Follow one bus down its column.", "Find the next bus after a given time.", "How long: count on to the o'clock, then the minutes.",
           "A dash (–) means no stop.", "Trips over 1 hour: 1 hour first, then the minutes.", "Compare 2 trips: find both times, then the difference."],
    ido_watch=["<b>Reads across a row for one bus:</b> “One bus is one column. Read down.”",
               "<b>Subtracts times like numbers (15:35 − 14:37 = 98):</b> “Time has 60 minutes in an hour. Count on to the o'clock.”"],
    talk="Partner A says the bus and the stop; partner B finds the time and says the sentence stem.",
    wedo_watch=["<b>Reads the dash as a time:</b> “A dash means the train does not stop.”",
                "<b>Forgets the hour:</b> “Did you pass an o'clock? Count the hours first.”"],
    stuck="Cover the other columns with paper. Draw a time line: start time, next o'clock, end time.",
    indep="Check every student's first ★ problem within 2 minutes. Give a ruler to keep in one column.",
    skip="Protect: read down a column, find a time at a stop, one trip within the hour. Leave the latest-bus and the compare items until it is secure.",
    exits=["14:20.", "2 hours 16 minutes (12:15 to 14:15, then 16 minutes)."],
    show="Show the train timetable. “Which train does not stop at Souq Road? How do you know?” (The 08:30: it has a dash.)",
    stems="“The ___ bus leaves ___ at ___. It arrives at ___ at ___.” “The trip takes ___ hour ___ minutes.”",
    support="A ruler or paper strip to cover columns, a geared clock, a time line frame, grid paper for the working.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: timetable, leave, arrive.",
                      point="Each column follows one bus through time, so the times get later as we read down the column.",
                      ell="Walk from the door to the board: “I leave the door. I arrive at the board.” Point down a column: “one bus”.",
                      student="“The 12:30 bus leaves the bus station at 12:30. It arrives at the Pool at 13:03.” Rehearse: choral, partner, on your own.",
                      tier2="Give the timetable with one column cut out as a strip: one strip is one bus.",
                      watch="Students who read across a row. Response: “Across is one stop. Down is one bus.”")

attach(L, {
    "prereq": [
        N("In this problem we use hours and minutes.", "The minute hand goes all the way around in 1 hour: 60 minutes.", ["Look at a clock.", "Count the minutes in 1 turn."],
          "Frame: “1 hour is 60 minutes.”", "Count in 5s around a clock.", "Writing 100. Response: “Time is not hundreds. Count on the clock.”",
          tools=[CLK("8:00")]),
        N("In this problem we find how long.", "8:15 to 8:50: count on in 5s and 10s: 35 minutes.", ["Start at 8:15.", "Count on to 8:50."],
          "Frame: “The trip is 35 minutes.”", "Move the minute hand on a clock.", "Writing 50 − 15 = 35 without checking. Response: “Count on to check.”",
          tools=[CLK("8:15", "8:50")]),
        N("In this problem we read a timetable.", "Find 09:40 in the Time column, slide across: Break.", ["Find 09:40.", "Slide across.", "Read the lesson."],
          "Frame: “Break starts at 09:40.”", "Use a ruler under the row.", "Reading English (08:50). Response: “Finger on 09:40.”", tools=[{"k": "grid"}]),
    ],
    "ido": [
        N("In this problem we follow one bus.", "The 12:30 column is one bus: read down to the Pool: 13:03.", ["Find the 12:30 column.", "Read down to Pool.", "Read 13:03."],
          "Frame: “The 12:30 bus arrives at the Pool at 13:03.”", "Cover the other columns.", "Reading 12:03 (another bus). Response: “Stay in the 12:30 column.”",
          say="“One column is one bus. Read down.”", tools=[CLK("12:30", "13:03")]),
        N("In this problem we find the next bus.", "13:20 is before 13:55, so it is gone. The next time is 14:20. Read down: 14:35.",
          ["Finger on Health center.", "Find the first time after 13:55: 14:20.", "Read down to Library: 14:35."],
          "Frame: “The next bus is at 14:20. It arrives at 14:35.”", "Show 13:55 on a clock, then each bus time.",
          "Choosing 13:20. Response: “Is 13:20 before or after 13:55?”", tools=[CLK("13:55", "14:20")]),
        N("In this problem we find how long.", "Count on to the o'clock: 14:37 to 15:00 is 23 minutes. Then 35 more: 58 minutes.",
          ["Jump to 15:00: 23 minutes.", "Jump to 15:35: 35 minutes.", "Add: 58."], "Frame: “The trip takes 58 minutes.”",
          "Move the hands on a geared clock.", "Subtracting 15:35 − 14:37 = 98. Response: “An hour has 60 minutes, not 100.”",
          student="“23 + 35 = 58 minutes.”", tools=[CLK("14:37", "15:35")]),
    ],
    "wedo": [
        N("In this problem we find a dash.", "A dash (–) means no stop: the 08:30 has a dash at Souq Road.", ["Finger on Souq Road.", "Slide across.", "Find the dash."],
          "Frame: “The 08:30 train does not stop at Souq Road.”", "Trace the row with a finger.", "Circling 08:10. Response: “Look for the dash.”",
          tools=[{"k": "grid"}]),
        N("In this problem we read down a column.", "10:01 is in the last column. Read down to the Museum: 10:36.", ["Find 10:01 in Souq Road.", "Stay in that column.", "Read down to Museum."],
          "Frame: “The 10:01 train arrives at the Museum at 10:36.”", "Cover the other columns.", "Reading 09:16. Response: “Stay in the column of 10:01.”",
          tools=[CLK("10:01", "10:36")]),
        N("In this problem the trip is over 1 hour.", "08:10 to 09:10 is 1 hour. 09:10 to 09:16 is 6 minutes.", ["Find 09:16 in the 08:10 column.", "Jump 1 hour to 09:10.", "Jump 6 minutes."],
          "Frame: “The trip is 1 hour 6 minutes.”", "Fill the time line boxes together.", "Writing 106 minutes. Response: “Say hours and minutes.”",
          tools=[CLK("08:10", "09:16")]),
        N("In this problem we compare 2 trips.", "08:30 to 09:49 is 1 hour 19 minutes; 09:30 to 10:53 is 1 hour 23 minutes: 4 minutes more.",
          ["Find both trips.", "Count on for each.", "Find the difference."], "Frame: “It is false. The 09:30 train takes 4 minutes longer.”",
          "Draw 2 time lines.", "Comparing only the end times. Response: “Find how long each trip takes.”", tools=[TL]),
    ],
    "youdo": [
        N("In this problem we follow one bus.", "07:00 column, read down to School: 07:35.", ["1. Find the 07:00 column.", "2. Read down to School."],
          "Frame: “It arrives at School at 07:35.”", "Cover the other columns.", "Reading 07:15. Response: “Stay in the 07:00 column.”",
          tell="“One column is one bus.”", tools=[CLK("07:00", "07:35")]),
        N("In this problem we circle a time.", "06:40 column, Market row: 07:05.", ["1. Find the 06:40 column.", "2. Read down to Market.", "3. Circle it."],
          "Frame: “It is at the Market at 07:05.”", "Use a ruler down the column.", "Circling 07:25. Response: “Which column?”",
          tell="“Find the bus first, then the stop.”", tools=[{"k": "grid"}]),
        N("In this problem we find how long.", "07:20 to 07:55: 35 minutes.", ["1. Find both times.", "2. Count on."],
          "Frame: “The trip takes 35 minutes.”", "Count on a clock in 5s.", "Writing 55. Response: “Count from 07:20.”",
          tell="“Start at the leave time.”", tools=[CLK("07:20", "07:55")]),
        N("In this problem there are 2 steps.", "Check each bus at School: 07:35 is before 07:40, 07:55 is too late. So the 07:12 from the Sports Club.",
          ["1. Read the School times.", "2. Find the last one before 07:40.", "3. Read up to the Sports Club."],
          "Frame: “She takes the bus at 07:12.”", "Put each School time on a time line with 07:40.", "Choosing 07:32. Response: “When does that bus get to School?”",
          tell="“Start at School. Then go up.”", tools=[TL]),
        N("In this problem we find how long.", "10:22 to 10:53: 31 minutes.", ["1. Find 10:22 and 10:53.", "2. Count on."],
          "Frame: “The trip takes 31 minutes.”", "Count on in 10s then 1s.", "Writing 30. Response: “Count the last minute.”",
          tell="“Both times are in the 09:30 column.”", tools=[CLK("10:22", "10:53")]),
        N("In this problem we check sentences.", "08:30 has a dash at the Museum: false. 09:10 column ends at 10:31: true.",
          ["1. Check each sentence in the table.", "2. Circle True or False."], "Frame: “It is false. There is a dash.”",
          "Highlight the column first.", "Circling True for both. Response: “What does the dash mean?”", tell="“Check every sentence.”",
          tools=[{"k": "grid"}]),
        N("In this problem the trip is over 1 hour.", "09:10 to 10:10 is 1 hour, 10:10 to 10:31 is 21 minutes.", ["1. Jump 1 hour.", "2. Count the minutes."],
          "Frame: “The trip takes 1 hour 21 minutes.”", "Draw a time line on the grid.", "Writing 121 minutes. Response: “Say hours and minutes.”",
          tell="“The times are in the train timetable above.”", reveals="Finds a duration over 1 hour. Skip if overloaded.",
          tools=[CLK("09:10", "10:31")]),
        N("In this problem we explain.", "The 08:30 train skips 2 stations (dashes), so it takes 1 hour 19 minutes, not 1 hour 23 minutes.",
          ["1. Find the 08:30 column.", "2. Count the dashes (no stop)."], "Frame: “It is faster because it does not stop at 2 stations.”",
          "Trace both columns with a finger.", "Saying “it leaves later”. Response: “Is that why it is faster?”",
          tell="“Look for the dashes.”", reveals="Explains with the timetable. Skip if overloaded.", tools=[TL]),
    ],
    "exit": [
        N("In this problem we follow one bus.", "13:30 column, read down to Health center: 14:20.", ["Read down the column."], "Read the question aloud.",
          "Read aloud; no prompting.", "Reading across. Note it.", reveals="Reads down a column to the right stop."),
        N("In this problem we find how long.", "12:15 to 14:15 is 2 hours, then 16 minutes.", ["Count on."], "Read the question aloud.",
          "Read aloud.", "Subtracting like numbers. Note it.", reveals="Finds a duration by counting on."),
    ],
})
