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
        dict(q=wq("Write the minutes in 1 hour.") + big("{B} minutes"), a="60", slide="1 hour = ___ minutes"),
        dict(q=wq("A trip starts at 8:15. It ends at 8:50. Find how long the trip takes.") + big("{B} minutes"), a="35",
             slide="8:15 to 8:50: how long?", multistep=False),
        dict(q=wq("Write the lesson that starts at 09:40.", day_plan()) + big("{B}"), a="Break", slide="What starts at 09:40?"),
    ],
    intro=dict(
        vocab=[("timetable", "a table of times"), ("leave", "go from a stop"), ("arrive", "get to a stop")],
        svg=bus(ring=[(0, 1), (2, 1)], hcol=1),
        rule="One column is one bus. Read down the column to follow the bus.",
        stem="The ___ bus leaves ___ at ___. It arrives at ___ at ___.",
    ),
    ido=[
        dict(prompt="The 12:30 bus leaves the bus station. Write the time it arrives at the Pool.", svg=bus(ring=[(0, 1)]),
             work=big("{B}"), a="13:03", notes="Find the 12:30 column. Read down to the Pool row: 13:03."),
        dict(prompt="Huda is at the Health center at 13:55. 1. Find the next bus. 2. Write the time it arrives at the Library.",
             svg=bus(), work=fr("The next bus is at {B}.") + fr("It arrives at {B}."), a="14:20; 14:35", multistep=False,
             notes="Health center row: 13:20 is gone, 14:20 is next. Read down: Library 14:35."),
        dict(prompt="Find how long the 14:37 bus takes from School to the Library.",
             svg=tline([(0, "14:37"), (0.4, "15:00"), (1, "15:35")], [(0, 1, "23 min"), (1, 2, "35 min")], w=560),
             work=big("{B} minutes"), a="58 (23 + 35)", notes="Count on to 15:00: 23 minutes. Then 15:00 to 15:35: 35 minutes. 23 + 35 = 58."),
    ],
    wedo=[
        dict(prompt="Circle the train that does not stop at Souq Road.", svg=train(), work=mc(["08:10", "08:30", "09:10", "09:30"]),
             a="b) 08:30"),
        dict(prompt="Omar is at Souq Road. He gets on the 10:01 train. Write the time it arrives at the Museum.", svg=train(ring=[(1, 4)]),
             work=big("{B}"), a="10:36"),
        dict(prompt="The 08:10 train leaves Al Bahar. Find how long the trip to the Museum takes.",
             svg=tline([(0, "08:10"), (0.75, ""), (1, "09:16")], [(0, 1, ""), (1, 2, "")], w=560),
             work=frs("{B} hour", "{B} minutes"), a="1 hour 6 minutes (08:10 to 09:10 is 1 hour, then 6 minutes)", multistep=True),
        dict(prompt="Faisal says: “The 08:30 train and the 09:30 train take the same time to City Center.” Circle True or False. Complete the sentence.",
             svg=train(), work=TF + fr("The 09:30 train takes {B} minutes longer."),
             a="False. 08:30 to 09:49 is 1 hour 19 minutes. 09:30 to 10:53 is 1 hour 23 minutes. 4", multistep=True),
    ],
    youdo=[
        dict(stars=1, prompt="The 07:00 bus leaves Palm Street. Write the time it arrives at School.", svg=sbus(), work=big("{B}"), a="07:35"),
        dict(stars=1, prompt="The 06:40 bus leaves Palm Street. Circle the time it is at the Market.", svg=sbus(),
             work=mc(["06:52", "07:05", "07:15", "07:25"]), a="b) 07:05"),
        dict(stars=1, prompt="Find how long the 07:20 bus takes from Palm Street to School.", svg=sbus(), work=big("{B} minutes"),
             a="35 (07:20 to 07:55)"),
        dict(stars=2, prompt="Sara must be at School by 07:40. She waits at the Sports Club. Find the latest bus she can take.",
             svg=sbus(), work=fr("The bus at {B}"), a="07:12 (it arrives at 07:35)", multistep=False),
        dict(stars=2, prompt="The 09:30 train is at the Park at 10:22. Find how long the trip from the Park to City Center takes.", svg=train(),
             work=big("{B} minutes"), a="31 (10:22 to 10:53)"),
        dict(stars=2, prompt="Circle True or False for each sentence.", svg=train(),
             work=tf_rows("The 08:30 train stops at the Museum.", "The 09:10 train arrives at City Center at 10:31."),
             a="False; True"),
        dict(stars=3, prompt="Ali takes the 09:10 train from Al Bahar to City Center. Find how long the trip takes.", svg=train(),
             work=frs("{B} hour", "{B} minutes"), a="1 hour 21 minutes (09:10 to 10:10 is 1 hour, 10:10 to 10:31 is 21 minutes)", multistep=True),
        dict(stars=3, prompt="The 08:30 train is faster than the 08:10 train. Explain why.", svg=train(),
             work=fr("It does not stop at {B} stations."),
             a="2 (Souq Road and the Museum), so it takes 1 hour 19 minutes, not 1 hour 23 minutes"),
    ],
    exit=[
        dict(wide=True, prompt="The 13:30 bus leaves the bus station. Write the time it arrives at the Health center.", svg=bus(), work=big("{B}"),
             a="14:20"),
        dict(wide=True, prompt="A train leaves at 12:15. It arrives at 14:31. Find how long the trip takes.",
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
          tell="“The times are in the train timetable.”", reveals="Finds a duration over 1 hour. Skip if overloaded.",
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


# ---------- QA qw5 b06 (27 Nov): tools pre-loaded with each problem's numbers, Visual / concrete support cards,
# warm-up teacher notes (Tim's requests 1, 2, 3, 9). Steps written "1. .. 2. .." become a numbered list.
import re as _re
from lessons import _gd as _g26


def _steps_ol(h):
    def fix(m):
        t = m.group(1)
        if not t.startswith("1. "): return m.group(0)
        parts, pos, i = [], 3, 1
        while True:
            j = t.find(f" {i + 1}. ", pos)
            if j < 0: parts.append(t[pos:].strip()); break
            parts.append(t[pos:j].strip()); pos = j + len(f" {i + 1}. "); i += 1
        if len(parts) < 2: return m.group(0)
        return "<h4>How to do it</h4><ol>" + "".join(f"<li>{x}</li>" for x in parts) + "</ol>"
    return _re.sub(r"<h4>How to do it</h4><p>(.*?)</p>", fix, h, flags=_re.S)


def _sup(p, tools, concrete, visual, say, ideas=None):
    """Set this problem's tools (pre-loaded with its numbers; replaces a generic Tools row) and add its Visual /
    concrete support card."""
    g = _re.sub(r'<div class="gtools" data-tools="[^"]*"></div>', "", _steps_ol(p.get("guide", "")))
    ol = lambda v: [_re.sub(r"^\d+\.\s+", "", x) for x in v] if isinstance(v, list) else v    # the card numbers its lists
    p["guide"] = g + _g26(tools=tools, support=dict(concrete=ol(concrete), visual=ol(visual), say=say, ideas=ideas, tools=tools))


def _warm(L, guides):
    """Teacher notes for the 4 warm-up boxes (the sheet view reads each box's own guide)."""
    L["warm4_guides"] = guides
    guides = [_re.sub(r"<li>\d+\.\s+", "<li>", g) for g in guides]          # the lists number themselves
    L["warm4_guides"] = guides
    for w, g in zip(L["warm4"], guides): w["guide"] = g


def _tt(rows):
    """a timetable as a data table: one row per stop, one column per bus."""
    return {"k": "datatable", "title": "Timetable", "cols": [f"Bus {i + 1}" for i in range(len(rows[0]) - 1)],
            "rows": [r[0] for r in rows], "data": [r[1:] for r in rows]}


from defs._yb59_tab import BUS, TRAIN, SBUS
T_BUS, T_TRAIN, T_SBUS = _tt(BUS), _tt(TRAIN), _tt(SBUS)
for _t, _n in ((T_TRAIN, "Train"),):
    _t["cols"] = [f"{_n} {i + 1}" for i in range(len(_t["cols"]))]


def TLINE(a, b):
    """the clock with both times: its tap-to-show time line counts on from a to b."""
    return {"k": "clock", "time": a, "to": b, "label": f"Clock: {a} to {b}"}


def COL(p, tab, stop, start, ans):
    _sup(p, [tab, CLK(start, ans)],
         ["1. Cover the other columns with 2 paper strips.", f"2. Put a finger on {start}. Slide it down the column to {stop}.", f"3. Read the time: {ans}."],
         ["1. Color the bus's column.", f"2. Ring {start} and the time at {stop}."],
         "“One column is one bus. The times get later as we go down.”")


def LONG(p, tab, a, b, ans):
    _sup(p, ([tab] if tab else []) + [TLINE(a, b)],
         [f"1. Set a geared clock to {a}.", "2. Turn the minute hand to the next o'clock. Count the minutes.",
          f"3. Keep turning to {b}. Add the minutes (and hours): {ans}."],
         [f"1. Draw a time line from {a} to {b}.", "2. Jump to the o'clock first, then the hours, then the minutes left.", "3. Add the jumps."],
         "“An hour has 60 minutes, so we count on to the o'clock first. We do not subtract like whole numbers.”")


_sup(L["prereq"][0], [CLK("8:00", "9:00")], ["1. Put a finger on the minute hand at 12.", "2. Move it all the way around. Count in 5s: 60."],
     ["1. Draw a clock with the 5s around it.", "2. The last one is 60."], "“1 turn of the minute hand is 1 hour: 60 minutes.”")
LONG(L["prereq"][1], None, "8:15", "8:50", "35 minutes")
_sup(L["prereq"][2], [{"k": "datatable", "cols": ["Lesson"], "rows": ["08:00", "08:50", "09:40", "10:00"], "data": [["Math"], ["English"], ["Break"], ["Science"]], "highlight": [[2, 0]]}],
     ["1. Put a ruler under the 09:40 row.", "2. Read across: Break."], ["1. Color the 09:40 row.", "2. Read the lesson in it."],
     "“The time is in the row. Slide across to read what starts then.”")
COL(L["ido"][0], T_BUS, "the Pool", "12:30", "13:03")
_sup(L["ido"][1], [T_BUS, CLK("13:55", "14:20")],
     ["1. Set a clock to 13:55.", "2. Put a finger on the Health center row: 13:20 is before 13:55, gone.", "3. 14:20 is next. Read down to the Library: 14:35."],
     ["1. Draw a time line with 13:20, 13:55 and 14:20.", "2. The next bus is the first time after 13:55."], "“The next bus is the first time later than now.”")
LONG(L["ido"][2], T_BUS, "14:37", "15:35", "58 minutes")
_sup(L["wedo"][0], [T_TRAIN], ["1. Put a ruler under the Souq Road row.", "2. Find the dash (–): the 08:30 train."],
     ["1. Color the Souq Road row.", "2. A dash means no time: the train does not stop."], "“A dash means the train goes past and does not stop.”")
COL(L["wedo"][1], T_TRAIN, "the Museum", "10:01", "10:36")
LONG(L["wedo"][2], T_TRAIN, "08:10", "09:16", "1 hour 6 minutes")
_sup(L["wedo"][3], [T_TRAIN, TLINE("08:30", "09:49"), TLINE("09:30", "10:53")],
     ["1. Use a geared clock for each trip: 08:30 to 09:49, then 09:30 to 10:53.", "2. Count on: 1 hour 19 minutes and 1 hour 23 minutes.",
      "3. Compare: 4 minutes more."],
     ["1. Draw 2 time lines, one above the other.", "2. Compare the minutes: 23 − 19 = 4."], "“We compare how long each trip takes, not the end times.”")
COL(L["youdo"][0], T_SBUS, "School", "07:00", "07:35")
COL(L["youdo"][1], T_SBUS, "the Market", "06:40", "07:05")
LONG(L["youdo"][2], T_SBUS, "07:20", "07:55", "35 minutes")
_sup(L["youdo"][3], [T_SBUS, {"k": "clock", "time": "07:35", "to": "07:40", "label": "Clock: 07:35 to 07:40"}],
     ["1. Read the School row: 07:15, 07:35, 07:55.", "2. Put a counter on each on a time line, and a red counter at 07:40.",
      "3. The last one before red is 07:35. Read up its column to the Sports Club: 07:12."],
     ["1. Draw a time line from 07:10 to 08:00.", "2. Mark the 3 School times and 07:40."], "“By 07:40 means at 07:40 or before.”")
LONG(L["youdo"][4], T_TRAIN, "10:22", "10:53", "31 minutes")
_sup(L["youdo"][5], [T_TRAIN], ["1. Cover all columns but the 08:30. Find the Museum row: a dash.", "2. Cover all but the 09:10. City Center: 10:31."],
     ["1. Color each column you check.", "2. Write T or F next to each sentence."], "“A dash means no stop. A time means the train is there.”")
LONG(L["youdo"][6], T_TRAIN, "09:10", "10:31", "1 hour 21 minutes")
_sup(L["youdo"][7], [T_TRAIN, TLINE("08:10", "09:33"), TLINE("08:30", "09:49")],
     ["1. Trace the 08:10 column: 5 stops. Trace the 08:30 column: 2 dashes.", "2. Find both trip times: 1 hour 23 minutes and 1 hour 19 minutes."],
     ["1. Draw both time lines.", "2. Count the stops on each."], "“Fewer stops means less time on the train.”")
COL(L["exit"][0], T_BUS, "the Health center", "13:30", "14:20")
LONG(L["exit"][1], None, "12:15", "14:31", "2 hours 16 minutes")

_warm(L, [
    gd(intro="In this box we multiply 7 × 6.", point="7 × 6 is 7 groups of 6: 5 × 6 = 30 and 2 × 6 = 12 make 42.",
       steps=["5 × 6 = 30.", "2 × 6 = 12.", "30 + 12 = 42."], ell="Frame: “7 times 6 is ___.”", tier2="Multiplication chart: column 7, down to row 6.",
       watch="Writing 36 or 48. Response: “7 groups, not 6 or 8.”", tools=[{"k": "multchart", "col": 7, "row": 6}],
       support=dict(concrete=["Make 7 rows of 6 counters.", "Split after 5 rows: 30 and 12."], visual=["Draw a 7 by 6 array split after 5 rows."],
                    say="“7 rows of 6 is 42.”", tools=[{"k": "array", "rows": 7, "cols": 6, "split": 5, "showTotal": True}])),
    gd(intro="In this box we find the perimeter of a square.", point="A square has 4 equal sides: 9 + 9 + 9 + 9 = 36 cm, or 4 × 9.",
       steps=["Write the 4 sides: 9, 9, 9, 9.", "4 × 9 = 36 cm."], ell="Frame: “The perimeter is ___ cm.”", tier2="Trace around a 9 cm square on cm grid paper.",
       watch="Writing 81 (area). Response: “Perimeter goes around the edge.”", tools=[{"k": "grid", "cols": 11, "rows": 11}],
       support=dict(concrete=["Lay 4 strips of 9 cm round a square.", "Measure all the way around: 36 cm."], visual=["Draw the square. Label each side 9 cm."],
                    say="“4 sides of 9 cm make 36 cm.”", tools=[{"k": "ruler", "unit": "cm", "length": 30, "start": 0, "end": 9}])),
    gd(intro="In this box we name a 45° angle.", point="45° is less than a right angle (90°), so it is acute.",
       steps=["Compare 45 with 90.", "Less than 90: acute."], ell="Frame: “45° is ___ because ___.”", tier2="Hold a paper right angle against it.",
       watch="Circling right. Response: “Is it a square corner?”", tools=[{"k": "angle", "deg": 45}],
       support=dict(concrete=["Fold a square corner of paper in half: that is 45°.", "It fits inside the right angle."], visual=["Draw a right angle and the 45° angle inside it."],
                    say="“Smaller than a right angle is acute.”", tools=[{"k": "angle", "deg": 45}])),
    gd(intro="In this box we write 15:40 as a 12-hour time.", point="After 12 noon, 13:00 is 1 p.m., so 15:40 is 15 − 12 = 3: 3:40 p.m.",
       steps=["15 is more than 12: it is p.m.", "15 − 12 = 3.", "Write 3:40 p.m."], ell="Frame: “15:40 is ___ p.m.”", tier2="A 24-hour clock card: 13 is 1, 14 is 2, 15 is 3.",
       watch="Writing 5:40. Response: “Take away 12, not 10.”", tools=[{"k": "clock", "time": "15:40", "digital": True}],
       support=dict(concrete=["Point along a 24-hour number line: 12, 13, 14, 15.", "Count from 12: 1, 2, 3 p.m."], visual=["Draw a clock face with 13 to 24 inside the 1 to 12."],
                    say="“The 24-hour clock keeps counting after 12.”", tools=[{"k": "clock", "time": "15:40", "digital": True}])),
])


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "row": 6}, {"k": "array", "rows": 7, "cols": 6, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 7}],
        [{"k": "grid", "cols": 11, "rows": 11}, {"k": "array", "rows": 11, "cols": 11, "showTotal": True}, {"k": "areatiles", "cols": 11, "rows": 11}],
        [{"k": "angle", "deg": 45}, {"k": "protractor", "deg": 45}],
        [{"k": "clock", "time": "15:40", "digital": True}, {"k": "timeline", "start": "12:00", "end": "15:40", "ticks": 30}],
    ],
    "prereq": [
        [{"k": "clock", "time": "8:00", "to": "9:00"}, {"k": "timeline", "start": "8:00", "end": "9:00", "ticks": 5}],
        [{"k": "clock", "time": "8:15", "to": "8:50", "label": "Clock: 8:15 to 8:50"}, {"k": "timeline", "start": "8:15", "end": "8:50", "ticks": 5}],
        [{"k": "datatable", "cols": ["Lesson"], "rows": ["08:00", "08:50", "09:40", "10:00"], "data": [["Math"], ["English"], ["Break"], ["Science"]], "highlight": [[2, 0]]}, {"k": "timeline", "start": "08:00", "end": "10:00", "ticks": 10, "jumps": ["08:50", "09:40"]}, {"k": "clock", "time": "9:40"}],
    ],
    "ido": [
        [{"k": "datatable", "title": "Timetable", "cols": ["Bus 1", "Bus 2", "Bus 3"], "rows": ["Bus station", "School", "Pool", "Health center", "Library"], "data": [["12:30", "13:30", "14:30"], ["12:37", "13:37", "14:37"], ["13:03", "14:03", "15:03"], ["13:20", "14:20", "15:20"], ["13:35", "14:35", "15:35"]]}, {"k": "timeline", "start": "12:30", "end": "13:03", "ticks": 5}, {"k": "clock", "time": "12:30", "to": "13:03"}],
        [{"k": "datatable", "title": "Timetable", "cols": ["Bus 1", "Bus 2", "Bus 3"], "rows": ["Bus station", "School", "Pool", "Health center", "Library"], "data": [["12:30", "13:30", "14:30"], ["12:37", "13:37", "14:37"], ["13:03", "14:03", "15:03"], ["13:20", "14:20", "15:20"], ["13:35", "14:35", "15:35"]]}, {"k": "timeline", "start": "13:55", "end": "14:20", "ticks": 5}, {"k": "clock", "time": "13:55", "to": "14:20"}],
        [{"k": "datatable", "title": "Timetable", "cols": ["Bus 1", "Bus 2", "Bus 3"], "rows": ["Bus station", "School", "Pool", "Health center", "Library"], "data": [["12:30", "13:30", "14:30"], ["12:37", "13:37", "14:37"], ["13:03", "14:03", "15:03"], ["13:20", "14:20", "15:20"], ["13:35", "14:35", "15:35"]]}, {"k": "timeline", "start": "14:37", "end": "15:35", "ticks": 5}, {"k": "clock", "time": "14:37", "to": "15:35", "label": "Clock: 14:37 to 15:35"}],
    ],
    "wedo": [
        [{"k": "datatable", "title": "Timetable", "cols": ["Train 1", "Train 2", "Train 3", "Train 4"], "rows": ["Al Bahar", "Souq Road", "Park", "Museum", "City Center"], "data": [["08:10", "08:30", "09:10", "09:30"], ["08:41", "–", "09:41", "10:01"], ["09:02", "09:20", "10:02", "10:22"], ["09:16", "–", "–", "10:36"], ["09:33", "09:49", "10:31", "10:53"]]}, {"k": "timeline", "start": "08:10", "end": "09:30", "ticks": 10, "jumps": ["08:30", "09:10"]}, {"k": "clock", "time": "8:30", "to": "9:20"}],
        [{"k": "datatable", "title": "Timetable", "cols": ["Train 1", "Train 2", "Train 3", "Train 4"], "rows": ["Al Bahar", "Souq Road", "Park", "Museum", "City Center"], "data": [["08:10", "08:30", "09:10", "09:30"], ["08:41", "–", "09:41", "10:01"], ["09:02", "09:20", "10:02", "10:22"], ["09:16", "–", "–", "10:36"], ["09:33", "09:49", "10:31", "10:53"]]}, {"k": "timeline", "start": "10:01", "end": "10:36", "ticks": 5}, {"k": "clock", "time": "10:01", "to": "10:36"}],
        [{"k": "datatable", "title": "Timetable", "cols": ["Train 1", "Train 2", "Train 3", "Train 4"], "rows": ["Al Bahar", "Souq Road", "Park", "Museum", "City Center"], "data": [["08:10", "08:30", "09:10", "09:30"], ["08:41", "–", "09:41", "10:01"], ["09:02", "09:20", "10:02", "10:22"], ["09:16", "–", "–", "10:36"], ["09:33", "09:49", "10:31", "10:53"]]}, {"k": "timeline", "start": "08:10", "end": "09:16", "ticks": 5}, {"k": "clock", "time": "08:10", "to": "09:16", "label": "Clock: 08:10 to 09:16"}],
        [{"k": "datatable", "title": "Timetable", "cols": ["Train 1", "Train 2", "Train 3", "Train 4"], "rows": ["Al Bahar", "Souq Road", "Park", "Museum", "City Center"], "data": [["08:10", "08:30", "09:10", "09:30"], ["08:41", "–", "09:41", "10:01"], ["09:02", "09:20", "10:02", "10:22"], ["09:16", "–", "–", "10:36"], ["09:33", "09:49", "10:31", "10:53"]]}, {"k": "timeline", "start": "08:30", "end": "09:30", "ticks": 5}, {"k": "clock", "time": "08:30", "to": "09:49", "label": "Clock: 08:30 to 09:49"}],
    ],
    "youdo": [
        [{"k": "datatable", "title": "Timetable", "cols": ["Bus 1", "Bus 2", "Bus 3"], "rows": ["Palm Street", "Sports Club", "Market", "School"], "data": [["06:40", "07:00", "07:20"], ["06:52", "07:12", "07:32"], ["07:05", "07:25", "07:45"], ["07:15", "07:35", "07:55"]]}, {"k": "timeline", "start": "07:00", "end": "07:35", "ticks": 5}, {"k": "clock", "time": "07:00", "to": "07:35"}],
        [{"k": "datatable", "title": "Timetable", "cols": ["Bus 1", "Bus 2", "Bus 3"], "rows": ["Palm Street", "Sports Club", "Market", "School"], "data": [["06:40", "07:00", "07:20"], ["06:52", "07:12", "07:32"], ["07:05", "07:25", "07:45"], ["07:15", "07:35", "07:55"]]}, {"k": "timeline", "start": "06:40", "end": "07:05", "ticks": 5}, {"k": "clock", "time": "06:40", "to": "07:05"}],
        [{"k": "datatable", "title": "Timetable", "cols": ["Bus 1", "Bus 2", "Bus 3"], "rows": ["Palm Street", "Sports Club", "Market", "School"], "data": [["06:40", "07:00", "07:20"], ["06:52", "07:12", "07:32"], ["07:05", "07:25", "07:45"], ["07:15", "07:35", "07:55"]]}, {"k": "timeline", "start": "07:20", "end": "07:55", "ticks": 5}, {"k": "clock", "time": "07:20", "to": "07:55", "label": "Clock: 07:20 to 07:55"}],
        [{"k": "datatable", "title": "Timetable", "cols": ["Bus 1", "Bus 2", "Bus 3"], "rows": ["Palm Street", "Sports Club", "Market", "School"], "data": [["06:40", "07:00", "07:20"], ["06:52", "07:12", "07:32"], ["07:05", "07:25", "07:45"], ["07:15", "07:35", "07:55"]]}, {"k": "timeline", "start": "07:35", "end": "07:40", "ticks": 5}, {"k": "clock", "time": "07:35", "to": "07:40", "label": "Clock: 07:35 to 07:40"}],
        [{"k": "datatable", "title": "Timetable", "cols": ["Train 1", "Train 2", "Train 3", "Train 4"], "rows": ["Al Bahar", "Souq Road", "Park", "Museum", "City Center"], "data": [["08:10", "08:30", "09:10", "09:30"], ["08:41", "–", "09:41", "10:01"], ["09:02", "09:20", "10:02", "10:22"], ["09:16", "–", "–", "10:36"], ["09:33", "09:49", "10:31", "10:53"]]}, {"k": "timeline", "start": "09:30", "end": "10:22", "ticks": 5}, {"k": "clock", "time": "10:22", "to": "10:53", "label": "Clock: 10:22 to 10:53"}],
        [{"k": "datatable", "title": "Timetable", "cols": ["Train 1", "Train 2", "Train 3", "Train 4"], "rows": ["Al Bahar", "Souq Road", "Park", "Museum", "City Center"], "data": [["08:10", "08:30", "09:10", "09:30"], ["08:41", "–", "09:41", "10:01"], ["09:02", "09:20", "10:02", "10:22"], ["09:16", "–", "–", "10:36"], ["09:33", "09:49", "10:31", "10:53"]]}, {"k": "clock", "time": "8:10", "to": "9:33"}, {"k": "timeline", "start": "08:10", "end": "09:33", "ticks": 10}],
        [{"k": "datatable", "title": "Timetable", "cols": ["Train 1", "Train 2", "Train 3", "Train 4"], "rows": ["Al Bahar", "Souq Road", "Park", "Museum", "City Center"], "data": [["08:10", "08:30", "09:10", "09:30"], ["08:41", "–", "09:41", "10:01"], ["09:02", "09:20", "10:02", "10:22"], ["09:16", "–", "–", "10:36"], ["09:33", "09:49", "10:31", "10:53"]]}, {"k": "timeline", "start": "09:10", "end": "10:31", "ticks": 5}, {"k": "clock", "time": "09:10", "to": "10:31", "label": "Clock: 09:10 to 10:31"}],
        [{"k": "datatable", "title": "Timetable", "cols": ["Train 1", "Train 2", "Train 3", "Train 4"], "rows": ["Al Bahar", "Souq Road", "Park", "Museum", "City Center"], "data": [["08:10", "08:30", "09:10", "09:30"], ["08:41", "–", "09:41", "10:01"], ["09:02", "09:20", "10:02", "10:22"], ["09:16", "–", "–", "10:36"], ["09:33", "09:49", "10:31", "10:53"]]}, {"k": "timeline", "start": "08:30", "end": "08:10", "ticks": 5}, {"k": "clock", "time": "08:10", "to": "09:33", "label": "Clock: 08:10 to 09:33"}],
    ],
    "exit": [
        [{"k": "datatable", "title": "Timetable", "cols": ["Bus 1", "Bus 2", "Bus 3"], "rows": ["Bus station", "School", "Pool", "Health center", "Library"], "data": [["12:30", "13:30", "14:30"], ["12:37", "13:37", "14:37"], ["13:03", "14:03", "15:03"], ["13:20", "14:20", "15:20"], ["13:35", "14:35", "15:35"]]}, {"k": "timeline", "start": "13:30", "end": "14:20", "ticks": 5}, {"k": "clock", "time": "13:30", "to": "14:20"}],
        [{"k": "clock", "time": "12:15", "to": "14:31", "label": "Clock: 12:15 to 14:31"}, {"k": "timeline", "start": "12:15", "end": "14:31", "ticks": 5}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 6, "split": 5, "showTotal": True}, {"k": "array", "rows": 7, "cols": 6, "split": 5, "showTotal": True}),
        ({"k": "ruler", "unit": "cm", "length": 30, "start": 0, "end": 9}, {"k": "grid", "cols": 11, "rows": 11}),
        ({"k": "angle", "deg": 45}, {"k": "angle", "deg": 45}),
        ({"k": "clock", "time": "15:40", "digital": True}, {"k": "clock", "time": "15:40", "digital": True}),
    ],
    "prereq": [
        ({"k": "clock", "time": "8:00", "to": "9:00"}, {"k": "clock", "time": "8:00", "to": "9:00"}),
        ({"k": "clock", "time": "8:15", "to": "8:50", "label": "Clock: 8:15 to 8:50"}, [{"k": "timeline", "start": "8:15", "end": "8:50", "ticks": 5}, {"k": "clock", "time": "8:15", "to": "8:50", "label": "Clock: 8:15 to 8:50"}]),
        ({"k": "datatable", "cols": ["Lesson"], "rows": ["08:00", "08:50", "09:40", "10:00"], "data": [["Math"], ["English"], ["Break"], ["Science"]], "highlight": [[2, 0]]}, {"k": "datatable", "cols": ["Lesson"], "rows": ["08:00", "08:50", "09:40", "10:00"], "data": [["Math"], ["English"], ["Break"], ["Science"]], "highlight": [[2, 0]]}),
    ],
    "ido": [
        ({"k": "datatable", "title": "Timetable", "cols": ["Bus 1", "Bus 2", "Bus 3"], "rows": ["Bus station", "School", "Pool", "Health center", "Library"], "data": [["12:30", "13:30", "14:30"], ["12:37", "13:37", "14:37"], ["13:03", "14:03", "15:03"], ["13:20", "14:20", "15:20"], ["13:35", "14:35", "15:35"]]}, {"k": "clock", "time": "12:30", "to": "13:03"}),
        ({"k": "clock", "time": "13:55", "to": "14:20"}, [{"k": "timeline", "start": "13:55", "end": "14:20", "ticks": 5}, {"k": "clock", "time": "13:55", "to": "14:20"}]),
        ({"k": "clock", "time": "14:37", "to": "15:35", "label": "Clock: 14:37 to 15:35"}, [{"k": "timeline", "start": "14:37", "end": "15:35", "ticks": 5}, {"k": "clock", "time": "14:37", "to": "15:35", "label": "Clock: 14:37 to 15:35"}]),
    ],
    "wedo": [
        ({"k": "datatable", "title": "Timetable", "cols": ["Train 1", "Train 2", "Train 3", "Train 4"], "rows": ["Al Bahar", "Souq Road", "Park", "Museum", "City Center"], "data": [["08:10", "08:30", "09:10", "09:30"], ["08:41", "–", "09:41", "10:01"], ["09:02", "09:20", "10:02", "10:22"], ["09:16", "–", "–", "10:36"], ["09:33", "09:49", "10:31", "10:53"]]}, {"k": "datatable", "title": "Timetable", "cols": ["Train 1", "Train 2", "Train 3", "Train 4"], "rows": ["Al Bahar", "Souq Road", "Park", "Museum", "City Center"], "data": [["08:10", "08:30", "09:10", "09:30"], ["08:41", "–", "09:41", "10:01"], ["09:02", "09:20", "10:02", "10:22"], ["09:16", "–", "–", "10:36"], ["09:33", "09:49", "10:31", "10:53"]]}),
        ({"k": "datatable", "title": "Timetable", "cols": ["Train 1", "Train 2", "Train 3", "Train 4"], "rows": ["Al Bahar", "Souq Road", "Park", "Museum", "City Center"], "data": [["08:10", "08:30", "09:10", "09:30"], ["08:41", "–", "09:41", "10:01"], ["09:02", "09:20", "10:02", "10:22"], ["09:16", "–", "–", "10:36"], ["09:33", "09:49", "10:31", "10:53"]]}, {"k": "clock", "time": "10:01", "to": "10:36"}),
        ({"k": "clock", "time": "08:10", "to": "09:16", "label": "Clock: 08:10 to 09:16"}, [{"k": "timeline", "start": "08:10", "end": "09:16", "ticks": 5}, {"k": "clock", "time": "08:10", "to": "09:16", "label": "Clock: 08:10 to 09:16"}]),
        ({"k": "clock", "time": "08:30", "to": "09:49", "label": "Clock: 08:30 to 09:49"}, [{"k": "timeline", "start": "08:30", "end": "09:30", "ticks": 5}, {"k": "clock", "time": "08:30", "to": "09:49", "label": "Clock: 08:30 to 09:49"}]),
    ],
    "youdo": [
        ({"k": "datatable", "title": "Timetable", "cols": ["Bus 1", "Bus 2", "Bus 3"], "rows": ["Palm Street", "Sports Club", "Market", "School"], "data": [["06:40", "07:00", "07:20"], ["06:52", "07:12", "07:32"], ["07:05", "07:25", "07:45"], ["07:15", "07:35", "07:55"]]}, {"k": "clock", "time": "07:00", "to": "07:35"}),
        ({"k": "datatable", "title": "Timetable", "cols": ["Bus 1", "Bus 2", "Bus 3"], "rows": ["Palm Street", "Sports Club", "Market", "School"], "data": [["06:40", "07:00", "07:20"], ["06:52", "07:12", "07:32"], ["07:05", "07:25", "07:45"], ["07:15", "07:35", "07:55"]]}, {"k": "clock", "time": "06:40", "to": "07:05"}),
        ({"k": "clock", "time": "07:20", "to": "07:55", "label": "Clock: 07:20 to 07:55"}, [{"k": "timeline", "start": "07:20", "end": "07:55", "ticks": 5}, {"k": "clock", "time": "07:20", "to": "07:55", "label": "Clock: 07:20 to 07:55"}]),
        ({"k": "datatable", "title": "Timetable", "cols": ["Bus 1", "Bus 2", "Bus 3"], "rows": ["Palm Street", "Sports Club", "Market", "School"], "data": [["06:40", "07:00", "07:20"], ["06:52", "07:12", "07:32"], ["07:05", "07:25", "07:45"], ["07:15", "07:35", "07:55"]]}, [{"k": "timeline", "start": "07:35", "end": "07:40", "ticks": 5}, {"k": "clock", "time": "07:35", "to": "07:40", "label": "Clock: 07:35 to 07:40"}]),
        ({"k": "clock", "time": "10:22", "to": "10:53", "label": "Clock: 10:22 to 10:53"}, [{"k": "timeline", "start": "09:30", "end": "10:22", "ticks": 5}, {"k": "clock", "time": "10:22", "to": "10:53", "label": "Clock: 10:22 to 10:53"}]),
        ({"k": "datatable", "title": "Timetable", "cols": ["Train 1", "Train 2", "Train 3", "Train 4"], "rows": ["Al Bahar", "Souq Road", "Park", "Museum", "City Center"], "data": [["08:10", "08:30", "09:10", "09:30"], ["08:41", "–", "09:41", "10:01"], ["09:02", "09:20", "10:02", "10:22"], ["09:16", "–", "–", "10:36"], ["09:33", "09:49", "10:31", "10:53"]]}, {"k": "datatable", "title": "Timetable", "cols": ["Train 1", "Train 2", "Train 3", "Train 4"], "rows": ["Al Bahar", "Souq Road", "Park", "Museum", "City Center"], "data": [["08:10", "08:30", "09:10", "09:30"], ["08:41", "–", "09:41", "10:01"], ["09:02", "09:20", "10:02", "10:22"], ["09:16", "–", "–", "10:36"], ["09:33", "09:49", "10:31", "10:53"]]}),
        ({"k": "clock", "time": "09:10", "to": "10:31", "label": "Clock: 09:10 to 10:31"}, [{"k": "timeline", "start": "09:10", "end": "10:31", "ticks": 5}, {"k": "clock", "time": "09:10", "to": "10:31", "label": "Clock: 09:10 to 10:31"}]),
        ({"k": "datatable", "title": "Timetable", "cols": ["Train 1", "Train 2", "Train 3", "Train 4"], "rows": ["Al Bahar", "Souq Road", "Park", "Museum", "City Center"], "data": [["08:10", "08:30", "09:10", "09:30"], ["08:41", "–", "09:41", "10:01"], ["09:02", "09:20", "10:02", "10:22"], ["09:16", "–", "–", "10:36"], ["09:33", "09:49", "10:31", "10:53"]]}, [{"k": "timeline", "start": "08:30", "end": "08:10", "ticks": 5}, {"k": "clock", "time": "08:10", "to": "09:33", "label": "Clock: 08:10 to 09:33"}]),
    ],
    "exit": [
        ({"k": "datatable", "title": "Timetable", "cols": ["Bus 1", "Bus 2", "Bus 3"], "rows": ["Bus station", "School", "Pool", "Health center", "Library"], "data": [["12:30", "13:30", "14:30"], ["12:37", "13:37", "14:37"], ["13:03", "14:03", "15:03"], ["13:20", "14:20", "15:20"], ["13:35", "14:35", "15:35"]]}, {"k": "clock", "time": "13:30", "to": "14:20"}),
        ({"k": "clock", "time": "12:15", "to": "14:31", "label": "Clock: 12:15 to 14:31"}, [{"k": "timeline", "start": "12:15", "end": "14:31", "ticks": 5}, {"k": "clock", "time": "12:15", "to": "14:31", "label": "Clock: 12:15 to 14:31"}]),
    ],
})
# ---- end best tools ----
