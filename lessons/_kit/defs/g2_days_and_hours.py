"""Grade 2 · Days and hours.
Sources: WRM Y3 Summer Block 3 (Time) Step 7 teaching slides, worksheet, answers, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). 1 day = 24 hours (the hour hand goes around the clock 2 times: 12 a.m. hours and 12 p.m.
hours), 1 week = 7 days; days to hours by adding 24s in a table (2 days = 48 hours, 3 days = 72 hours), hours to days,
the times of day in order, comparing hours and days, and a school-day problem. Simplified for Grade 2 (SPED / ELL):
no 168 hours in a week or hours in a month. CCSS 2.MD.C.7 as listed on the site. Test formats practised: 4-option
multiple choice, "circle all", True / False, &lt; &gt; =, "Explain why", a 2-step word problem with a working grid.
Pictures are our own: a day time line, conversion tables, rows of 7 days. Year build yb49."""
from defs._yb49 import (N, attach, finish_warm, guide, gd, big, fr, choices, TF, wq, Wm, calc, mc, finish,
                        clock, weeks, ctable, unit_cards)
from defs._yb47 import dayline

CV = lambda rows: {"k": "convert", "pair": "d-h", "rows": rows}
CK = lambda t: {"k": "clock", "time": t}
GR = {"k": "grid", "cols": 10, "rows": 6}
DH = lambda rows: ctable(["days", "hours"], rows, cw=[200, 200])

WARM4 = [
    calc("5 × 4 =", "20", "Multiply", "fluency"),
    Wm(wq("Write the time.", clock(4, 25, r=96)) + big("{B}"), "4:25", "Write the time. The short hand is just past 4. The long hand is on 5.", "Time", "last week"),
    dict(q='<p class="big">63 + 28</p>', a="91", slide="63 + 28 = ___ (column method)", strand="Add 2-digit numbers", when="last term", calc=True),
    Wm(wq("Circle the better estimate. A door is about 2 ___ tall.") + choices(["cm", "m"]), "m", "A door is about 2 ___ tall: cm or m?", "Length", "last month"),   # off-grade audit 27 Nov: was 1 kg = 1,000 g (4.MD.A.1)
]

L = dict(
    id="G2_Days_and_hours", warm_h=30, check_h=46,
    tools=["clock", "convert", "numberline", "grid"],
    grade="Grade 2",
    title="Days and hours",
    ican="I can change days to hours and hours to days.",
    ccss="2.MD.C.7",
    wrm="WRM Year 3 · Summer Block 3 · Step 7",
    prereq=[
        dict(q=wq("Complete.", None, "1 week = {B} days"), a="7", slide="1 week = ___ days"),
        dict(q=wq("Circle how many numbers are on a clock face.", None, None) + choices(["10", "12", "24"]), a="12", slide="How many numbers are on a clock face: 10, 12 or 24?"),
        calc("24 + 24 =", "48", "Add", "check"),
    ],
    intro=dict(
        vocab=[("day", "24 hours: the hour hand goes around 2 times"), ("hour", "60 minutes"),
               ("midnight", "12 at night: a new day starts")],
        svg=dayline(),
        rule="1 day = 24 hours. 1 week = 7 days. 12 a.m. hours + 12 p.m. hours = 24 hours.",
        stem="There are 24 hours in 1 day, so ___ days = ___ hours.",
    ),
    ido=[
        dict(prompt="Find the hours in 1 day.", wide=True, svg=dayline(w=470), work=big("12 + 12 = {B} hours"), a="24 hours",
             notes="The hour hand goes around the clock 2 times in 1 day: 12 a.m. hours, then 12 p.m. hours. 12 + 12 = 24."),
        dict(prompt="Find the hours in 2 days.", svg=DH([[1, 24], [2, None]]), work=big("24 + 24 = {B}"), a="48 hours",
             notes="Each day is 24 hours. 2 days: 24 + 24 = 48 hours. Add 24 each time you add 1 day."),
        dict(prompt="Find the days in 48 hours.", svg=DH([[1, 24], [None, 48]]), work=fr("48 hours = {B} days"), a="2 days",
             notes="Count the 24s: 24, 48. That is 2 days. Hours to days: how many 24s?"),
    ],
    wedo=[
        dict(prompt="Find the hours in 3 days.", svg=DH([[1, 24], [2, 48], [3, None]]), work=big("48 + 24 = {B}"), a="72 hours"),
        dict(prompt="Order the times of day. Write 1, 2, 3, 4.", wide=True, svg=None,
             work=fr("evening {B} &nbsp; morning {B} &nbsp; midday {B} &nbsp; afternoon {B}"), a="evening 4, morning 1, midday 2, afternoon 3"),
        dict(prompt="Circle True or False. 1 day is 12 hours.", svg=None, work=TF, a="False (1 day is 24 hours)"),
        dict(prompt="Huda gets home at 11 o’clock. Omar says: “It is night.” Circle.", svg=clock(11, 0, r=90),
             work=choices(["Omar is right", "Omar is wrong", "We cannot tell"]), a="We cannot tell (11 a.m. or 11 p.m.)"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.", svg=None, work=big("1 day = {B} hours"), a="24"),
        dict(stars=1, prompt="Circle the hours in 1 day.", svg=None, work=mc(["7", "12", "24", "60"]), a="c) 24"),
        dict(stars=1, prompt="Find the hours in 2 days.", svg=None, work=fr("2 days = {B} hours"), a="48"),
        dict(stars=2, prompt="Find the days in 72 hours.", svg=DH([[1, 24], [2, 48], [None, 72]]), work=fr("72 hours = {B} days"), a="3"),
        dict(stars=2, prompt="Compare. Write &lt;, &gt; or =.", svg=None, work=fr("30 hours {B} 1 day"), a="> (1 day is 24 hours)"),
        dict(stars=2, prompt="Circle all the facts that are true.", svg=None,
             work=choices(["1 day = 24 hours", "1 week = 7 days", "1 day = 60 hours", "1 hour = 60 minutes"]),
             a="1 day = 24 hours, 1 week = 7 days, 1 hour = 60 minutes"),
        dict(stars=3, prompt="A school day is 6 hours. Sara goes to school 4 days. 1. Find the hours at school. 2. Find how many more hours are in 4 whole days.",
             multistep=True, work=True, a="24 hours at school (6 + 6 + 6 + 6); 4 full days = 96 hours; 96 − 24 = 72 more hours"),
        dict(stars=3, prompt="Maha says: “2 days is 48 hours.” Is Maha right? Explain why.", svg=None,
             work=choices(["Yes", "No"]) + fr("I know because ___."), a="Yes: 1 day = 24 hours, and 24 + 24 = 48"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", svg=None, work=fr("1 day = {B} hours") + fr("1 week = {B} days"), a="24; 7"),
        dict(wide=True, prompt="Find the hours in 4 days. Add 24 for each day.", svg=None, work=fr("4 days = {B} hours"), a="96"),
    ],
)
L["student_intro"] = "In this lesson we will learn that 1 day is 24 hours. We will change days to hours."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a clock for box 2, grid paper for box 3 and a meter stick for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 3 · Step 7 · Days and hours"
L["guide_url"] = "https://drive.google.com/file/d/1Xs7NiFtuj99SgEsprl8z3Eq9_JXYSaIS/view"
L["guide"] = guide(
    one="1 day = 24 hours because the hour hand goes around the clock 2 times; we add 24 for each day to change days to hours: “There are 24 hours in 1 day, so ___ days = ___ hours.”",
    dnm="1 day is 24 hours, not 12: the clock shows 12 hours, but the hour hand goes around 2 times (a.m., then p.m.).",
    model="A day time line (12 midnight, 12 noon, 12 midnight) and a days and hours table that adds 24 each row.",
    avoid="168 hours in a week and hours in a month (later); saying 1 day = 12 hours.",
    strands=["multiply (fluency)", "time (last week)", "add 2-digit numbers (last term)", "length (last month)"],
    checks=["1 week = 7 days.", "A clock has 12 numbers.", "24 + 24 = 48."],
    gate="if 24 + 24 is not secure, stay here: add 24s with base 10 (2 tens and 4 ones each) before the table.",
    vocab=[("day", "24 hours"), ("hour", "60 minutes"), ("midnight", "12 at night: a new day starts")],
    words=["“How many times does the hour hand go around in 1 day?”", "“1 day is 24 hours. How many hours in 2 days?”",
           "“How many 24s make 72?”"],
    routine="Read it, find the fact (24 hours or 7 days), use the table, say the sentence, write it.",
    route=["Recap: 7 days in a week; a clock shows 12 hours.", "1 day: the hour hand goes around 2 times, 12 + 12 = 24 hours.",
           "Times of day in order: morning, midday, afternoon, evening, midnight.", "Days to hours: add 24 each row of the table.",
           "Hours to days: count the 24s.", "Compare hours and days; solve a school-day problem."],
    ido_watch=["<b>Says 1 day = 12 hours:</b> “Turn the hour hand 2 times. 12 and 12 more.”",
               "<b>Adds 24 + 24 as 4 tens and 8 ones wrong:</b> “Tens first: 20 + 20 = 40. Ones: 4 + 4 = 8.”"],
    talk="Partner A says the days, partner B says the hours: “2 days is 48 hours.” Swap.",
    wedo_watch=["<b>Says 11 o’clock must be night:</b> “11 a.m. or 11 p.m.? We cannot tell.”",
                "<b>Writes 1 day = 12 hours is True:</b> “Show me on the day line.”"],
    stuck="Give the day line and the table. Forced choice: “12 or 24?” before “How do you know?”",
    indep="Check every student's first ★ problem within 2 minutes. Day line and table on every desk. Read each question aloud.",
    skip="Protect: 1 day = 24 hours and days to hours in the table. Leave the 2-step school problem until the table is secure.",
    exits=["24 and 7: knows the facts.", "96: adds 24 four times (or doubles 48)."],
    show="Show the table. “How do we get from 3 days to 4 days? Add 24.”",
    stems="“There are 24 hours in 1 day.” “___ days = ___ hours.” “I add 24 for each day.”",
    support="A day time line, a clock, a days and hours table, base 10 for adding 24s.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: day, hour, midnight.",
                      point="The hour hand goes around the clock 2 times in 1 day, 12 hours each time, so 1 day = 24 hours.",
                      ell="Point to midnight, noon, midnight on the day line; students echo each word.",
                      student="“There are 24 hours in 1 day.” Rehearse: choral, partner, on your own.",
                      tier2="Turn the hour hand on a real clock 2 times while counting the hours to 24.",
                      watch="Students who say 12 hours. Response: “The clock goes around 2 times in 1 day.”")

attach(L, {
    "prereq": [
        N("In this problem we say the days in a week.", "Sunday to Saturday is 7 days: 1 week.", ["Say the days.", "Count them.", "Write 7."],
          "Frame: “1 week = 7 days.”", "Give 7 day cards.", "Writing 5 (school days). Response: “Count Saturday and Sunday too.”"),
        N("In this problem we count the hours on a clock.", "A clock face shows 12 hours, from 1 to 12.", ["Picture a clock.", "Count 1 to 12.", "Circle 12."],
          "Frame: “A clock has 12 numbers.”", "Give a real clock.", "Writing 24. Response: “Count the big numbers.”", tools=[CK("12:00")]),
        N("In this problem we add 24 and 24.", "2 tens and 2 tens are 4 tens; 4 ones and 4 ones are 8 ones: 48.", ["Add the tens: 40.", "Add the ones: 8.", "Write 48."],
          "Frame: “24 + 24 = 48.”", "Use base 10.", "Writing 44. Response: “Add the tens too.”", tools=[GR]),
    ],
    "ido": [
        N("In this problem we find the hours in 1 day.", "The hour hand goes around 2 times: 12 a.m. hours and 12 p.m. hours, so 24 hours.",
          ["Point to midnight.", "Count the a.m. hours: 12.", "Count the p.m. hours: 12.", "12 + 12 = 24."],
          "Frame: “There are 24 hours in 1 day.”", "Turn the hour hand on a clock 2 times.", "Saying 12. Response: “The hand goes around 2 times.”",
          say="“How many times does the hour hand go around in 1 day?”", tools=[CV([1])]),
        N("In this problem we change 2 days to hours.", "Each day is 24 hours, so 2 days is 24 + 24 = 48 hours.", ["1 day = 24 hours.", "Add 24 more.", "Write 48."],
          "Frame: “2 days = 48 hours.”", "Use base 10 for 24 + 24.", "Writing 26 (24 + 2). Response: “Add a whole day: 24.”", tools=[CV([1, 2])]),
        N("In this problem we change hours to days.", "48 is 2 groups of 24, so 48 hours is 2 days.", ["Find 48 in the table.", "Count the 24s: 24, 48.", "Write 2."],
          "Frame: “48 hours = 2 days.”", "Point to each row.", "Writing 48. Response: “How many 24s?”", tools=[CV([1, 2])]),
    ],
    "wedo": [
        N("In this problem we change 3 days to hours.", "Add 24 for each day: 48 + 24 = 72.", ["2 days = 48.", "Add 24.", "Write 72."],
          "Frame: “3 days = 72 hours.”", "Use base 10: 48 and 24.", "Writing 62. Response: “4 + 8 = 12 ones: make a ten.”", tools=[CV([1, 2, 3])]),
        N("In this problem we order the times of day.", "A day goes morning, midday, afternoon, evening.", ["Start with morning: 1.", "Then midday: 2.", "Then afternoon: 3.", "Last evening: 4."],
          "Frame: “First morning, then midday.”", "Use the day line: point to each part.", "Putting evening before afternoon. Response: “Is it dark in the afternoon?”", tools=[CK("12:00")]),
        N("In this problem we test a fact.", "1 day is 24 hours, so 12 hours is only half a day.", ["Think: 1 day = 24 hours.", "Is 12 the same as 24?", "Circle False."],
          "Frame: “1 day is 24 hours, not 12.”", "Show the day line.", "Circling True. Response: “The clock goes around 2 times.”", tools=[CV([1]), CK("12:00")]),
        N("In this problem we decide if we can tell.", "11 o’clock happens 2 times a day: 11 a.m. and 11 p.m.", ["Find 11 a.m. on the day line.", "Find 11 p.m.", "Circle We cannot tell."],
          "Frame: “It could be 11 a.m. or 11 p.m.”", "Point to both on the day line.", "Circling right. Response: “Is it a.m. or p.m.?”",
          tools=[CK("11:00")]),
    ],
    "youdo": [
        N("In this problem we write the fact.", "The hour hand goes around the clock 2 times in a day, 12 hours each time, so 1 day = 24 hours.", ["Say the fact.", "Write 24."], "Frame: “1 day = 24 hours.”", "Show the day line.",
          "Writing 12. Response: “Around 2 times.”", tell="“Think of the hour hand going around 2 times.”", tools=[CV([1]), CK("12:00")]),
        N("In this problem we choose the answer.", "24 is the number of hours in 1 day.", ["Read the 4 answers.", "Find 24.", "Circle c."], "Frame: “1 day = 24 hours.”",
          "Cover 7 and 60 first.", "Circling 12. Response: “12 is half a day.”", tell="“Read all 4 answers first.”", tools=[CV([1])]),
        N("In this problem we change 2 days to hours.", "Each day is 24 hours, so 2 days is 24 and 24 more: 48.", ["Add the tens.", "Add the ones.", "Write 48."], "Frame: “2 days = 48 hours.”",
          "Use base 10.", "Writing 44. Response: “Add the tens too.”", tell="“Add 24 for each day.”", tools=[CV([1, 2])]),
        N("In this problem we change hours to days.", "72 hours is 3 groups of 24: 3 days.", ["Read the table.", "Find 72.", "Write 3."], "Frame: “72 hours = 3 days.”",
          "Count the rows.", "Writing 72. Response: “How many days?”", tell="“Count the rows to 72.”", tools=[CV([1, 2, 3])]),
        N("In this problem we compare hours and a day.", "1 day = 24 hours; 30 is more than 24.", ["Change 1 day to 24 hours.", "Compare 30 and 24.", "Write &gt;."],
          "Frame: “30 hours is more than 1 day.”", "Use the day line.", "Writing &lt; (1 is less than 30). Response: “Change the day to hours first.”",
          tell="“Make the units the same first.”", tools=[{"k": "compare", "a": 30, "b": 24}, CV([1])]),
        N("In this problem we circle all that are true.", "3 facts are true; 1 day is not 60 hours.", ["Read each fact.", "Check it.", "Circle all the true ones."],
          "Frame: “1 day = 24 hours is true.”", "Read each card aloud.", "Circling only 1. Response: “Circle all that are true.”",
          tell="“There can be more than 1 answer.”", tools=[CV([1]), {"k": "convert", "pair": "wk-d", "rows": [1]}, {"k": "convert", "pair": "h-min", "rows": [1]}]),
        N("In this problem we do 2 steps.", "School hours: 6 + 6 + 6 + 6 = 24. Full days: 4 × 24 = 96. 96 − 24 = 72 more.",
          ["Add 6 four times: 24.", "Find 4 days in hours: 96.", "Subtract: 96 − 24 = 72."], "Frame: “Sara is at school for 24 hours.”",
          "Draw 4 bars of 6.", "Stopping after step 1. Response: “Read part 2.”", tell="“Do step 1, then step 2.”",
          reveals="Uses hours in a day in a 2-step problem. Skip if overloaded.", tools=[CV([1, 2, 3, 4]), GR]),
        N("In this problem we check Maha’s idea.", "Each day is 24 hours, so 2 days is 24 + 24 = 48 hours: Maha is right.", ["1 day = 24 hours.", "Add 24 + 24.", "Circle Yes."],
          "Frame: “Maha is right because 24 + 24 = 48.”", "Use the table.", "Circling No. Response: “Check: 24 + 24.”", tell="“Prove it with the table.”",
          tools=[CV([1, 2])]),
    ],
    "exit": [
        N("In this problem we write 2 facts.", "The hour hand goes around 2 times in a day, so 1 day = 24 hours; Sunday to Saturday is 7 days, so 1 week = 7 days.", ["Write 24.", "Write 7."], "Read the question aloud.",
          "Read aloud; no prompting.", "Swapping 24 and 7. Note it.", reveals="Knows the facts.", tools=[CV([1]), {"k": "convert", "pair": "wk-d", "rows": [1]}]),
        N("In this problem we change 4 days to hours.", "Each day adds 24 hours, so 4 days is 3 days (72) and 24 more: 96.", ["Add 24 to 72.", "Write 96."], "Read the question aloud.",
          "Read aloud.", "Writing 86. Note it.", reveals="Adds 24 for each day.", tools=[CV([1, 2, 3, 4])]),
    ],
})
# ---------------------------------------------------------------- 26 Nov: support card on every problem + warm-up guides
from lessons import _gd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = p["guide"] + _gd(support=s)


NLJ = lambda a, b, st, j: {"k": "numberline", "from": a, "to": b, "step": st, "labels": "all", "jumps": j}
B24 = lambda n: {"k": "barmodel", "mode": "equal", "groups": n, "each": 24, "total": "?", "unit": "hours", "answer": 24 * n}
DAYS = ["Turn the hour hand on a geared clock from 12 midnight.", "Go around once: 12 hours (a.m.).", "Go around again: 12 more hours (p.m.).", "12 + 12 = 24 hours."]
_add_support(L, {
    "prereq": [
        _S(["Lay out 7 day cards: Sunday to Saturday.", "Touch and count: 7."], ["Draw 7 boxes in a row, one for each day.", "Count the boxes: 7."],
           "“Sunday to Saturday is 7 days: 1 week.”", [{"k": "calendar", "month": "November", "highlight": [1, 2, 3, 4, 5, 6, 7]}, {"k": "convert", "pair": "wk-d", "rows": [1]}]),
        _S(["Hold a real clock.", "Touch each big number and count: 1 to 12."], ["Draw a circle. Write 12 at the top, 6 at the bottom, then the rest.", "Count the numbers: 12."],
           "“A clock face has 12 numbers.”", [CK("12:00")]),
        _S(["Make 24 with 2 rods and 4 cubes. Make another 24.", "Push the rods together: 4 tens. Cubes: 8 ones.", "48."], ["Draw a number line 0 to 50.", "Start at 24. Jump 20 to 44, then 4 to 48."],
           "“Tens with tens, ones with ones.”", [{"k": "bundles", "tens": 4, "ones": 8}, NLJ(0, 50, 2, [[24, 44, "+20"], [44, 48, "+4"]])]),
    ],
    "ido": [
        _S(DAYS, ["Draw a day line: 12 midnight, 12 noon, 12 midnight.", "Count 12 hours in a.m. and 12 in p.m.", "12 + 12 = 24."],
           "“The hour hand goes around 2 times in 1 day.”", [CK("12:00"), CV([1])]),
        _S(["Make 1 day as 24 with 2 rods and 4 cubes.", "Make a second day the same.", "Count: 4 tens and 8 ones. 48 hours."], ["Draw 2 bars, each 24 hours.", "24 + 24 = 48."],
           "“Each day is 24 hours. 2 days: 24 and 24.”", [B24(2), CV([1, 2])]),
        _S(["Make 48 with base 10.", "Take out groups of 24 (2 rods, 4 cubes).", "Count the groups: 2. 2 days."], ["Draw a number line 0 to 48.", "Jump 24, then 24. Count the jumps: 2."],
           "“How many 24s make 48?”", [NLJ(0, 48, 4, [[0, 24, "1 day"], [24, 48, "1 day"]]), CV([1, 2])]),
    ],
    "wedo": [
        _S(["Make 48 with base 10 (2 days).", "Add 24 more: 2 rods, 4 cubes.", "8 + 4 = 12 ones: swap 10 for a rod.", "7 tens and 2 ones: 72."],
           ["Draw 3 bars of 24.", "24 + 24 = 48. 48 + 24 = 72."], "“Add 24 for each day.”", [B24(3), CV([1, 2, 3])]),
        _S(["Give 4 picture cards: sunrise, lunch, after school, dinner.", "Students put them in order of their day.", "Match the words: morning, midday, afternoon, evening."],
           ["Draw the day line.", "Draw a sun low, high, lower, then a moon.", "Write 1, 2, 3, 4 under them."], "“What do you do first in the day?”", [CK("12:00")]),
        _S(DAYS, ["Draw the day line.", "Shade 12 hours: only half of it.", "So 1 day is not 12 hours."], "“12 hours is half a day.”", [CV([1]), CK("12:00")]),
        _S(["Set a clock to 11:00.", "Turn the hour hand on 12 hours.", "It shows 11:00 again: now it is the other half of the day."],
           ["Draw the day line.", "Mark 11 a.m. and 11 p.m.", "Both are 11 o’clock."], "“11 o’clock comes 2 times a day.”", [CK("11:00")]),
    ],
    "youdo": [
        _S(DAYS, ["Draw the day line: a.m. half and p.m. half.", "12 + 12 = 24."], "“2 turns of 12 hours.”", [CV([1]), CK("12:00")]),
        _S(DAYS, ["Draw the day line.", "Write 12 on each half. The whole day: 24."], "“A whole day: 24 hours.”", [CV([1])]),
        _S(["Make 24 two times with base 10.", "Count: 48."], ["Draw 2 bars of 24.", "24 + 24 = 48."], "“2 days: add 24 two times.”", [B24(2), CV([1, 2])]),
        _S(["Make 72 with base 10.", "Take out groups of 24.", "Count the groups: 3."], ["Draw a number line 0 to 72.", "Jump 24, 24, 24. Count the jumps: 3."],
           "“How many 24s make 72?”", [NLJ(0, 72, 4, [[0, 24, "1 day"], [24, 48, "1 day"], [48, 72, "1 day"]]), CV([1, 2, 3])]),
        _S(["Make 1 day: 24 cubes in a tower.", "Make 30 cubes in a tower.", "The 30 tower is taller."], ["Draw a bar of 24 and a bar of 30.", "30 is longer: 30 hours &gt; 1 day."],
           "“Change 1 day to 24 hours. Then compare.”", [{"k": "compare", "a": 30, "b": 24}, CV([1])]),
        _S(["Check each card with a clock and a calendar.", "Turn the clock 2 times: 24 hours.", "Count the days on the calendar: 7."],
           ["Draw the day line for 24 hours.", "Draw 7 boxes for a week.", "Cross out 1 day = 60 hours."], "“Check each fact. 60 is minutes in an hour.”",
           [CV([1]), {"k": "convert", "pair": "wk-d", "rows": [1]}, {"k": "convert", "pair": "h-min", "rows": [1]}]),
        _S(["Build 4 towers of 6 cubes: school hours. Count: 24.", "Build 4 days of 24 with base 10: 96.", "Take away 24: 72."],
           ["Bar 1: 4 parts of 6 = 24.", "Bar 2: 4 parts of 24 = 96.", "Compare: 96 − 24 = 72."], "“Step 1: school hours. Step 2: whole days. Then find the difference.”",
           [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 6, "total": "?", "unit": "hours", "answer": 24},
            {"k": "barmodel", "mode": "compare", "bars": [{"label": "4 days", "value": 96}, {"label": "school", "value": 24}], "diff": "?", "answer": 72}]),
        _S(["Make 24 two times with base 10.", "Count: 48. Maha is right."], ["Draw 2 bars of 24.", "24 + 24 = 48."], "“Prove it: 2 days, 24 and 24.”", [B24(2), CV([1, 2])]),
    ],
    "exit": [
        _S(DAYS, ["Draw the day line: 24 hours.", "Draw 7 boxes: 1 week."], "“2 turns: 24 hours. Sunday to Saturday: 7 days.”", [CV([1]), {"k": "convert", "pair": "wk-d", "rows": [1]}]),
        _S(["Make 24 four times with base 10.", "Count the tens and ones: 8 tens, 16 ones.", "Swap 10 ones for a ten: 96."], ["Draw 4 bars of 24.", "24, 48, 72, 96."],
           "“Add 24 for each day.”", [B24(4), CV([1, 2, 3, 4])]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="Box 1: we multiply 5 by 4.", steps=["5 × 4 is 4 groups of 5.", "Count in 5s: 5, 10, 15, 20.", "Write 20."], point="5 × 4 means 4 equal groups of 5, so we count in 5s 4 times.",
        ell="Frame: “4 groups of 5 is ___.”", tier2="Show 4 hands.", watch="Writing 9 (adds). Response: “× means groups.”",
        tools=[{"k": "equalgroups", "groups": 4, "each": 5, "total": 20}],
        support=_S(["Make 4 groups of 5 cubes.", "Count in 5s: 20."], ["Draw 4 rings with 5 dots each.", "Count in 5s."], "“4 groups of 5 is 20.”",
                   [{"k": "equalgroups", "groups": 4, "each": 5, "total": 20}, {"k": "array", "rows": 4, "cols": 5}])),
    _gd(intro="Box 2: we tell the time.", steps=["The short hand is past 4: 4 o’clock hour.", "The long hand is on 5: count in 5s, 25.", "Write 4:25."],
        point="The minute hand moves 5 minutes from one number to the next, so we count in 5s.", ell="Frame: “It is ___:___.”",
        tier2="Count in 5s around a real clock.", watch="Writing 5:25 (reads the next hour). Response: “Has the hour hand reached 5?”",
        tools=[CK("4:25")],
        support=_S(["Set a geared clock to 4:00.", "Turn the minute hand to 5, counting 5, 10 ... 25."], ["Draw a clock.", "Write 5, 10, 15, 20, 25 by the numbers 1 to 5."],
                   "“The minute hand: count in 5s.”", [CK("4:25")])),
    _gd(intro="Box 3: we add 63 and 28.", steps=["Add the tens: 60 + 20 = 80.", "Add the ones: 3 + 8 = 11.", "80 + 11 = 91."], point="We add tens with tens and ones with ones; 11 ones make 1 ten and 1 one.",
        ell="Frame: “63 + 28 = ___.”", tier2="Use base 10.", watch="Writing 811. Response: “11 ones: make a ten.”",
        tools=[{"k": "column", "op": "+", "a": 63, "b": 28}],
        support=_S(["Make 63 and 28 with base 10.", "Put the ones together: 11. Swap 10 for a rod.", "Count: 9 tens, 1 one. 91."], ["Draw a number line 60 to 100.", "Start at 63. Jump 20 to 83, then 8 to 91."],
                   "“10 ones make 1 ten.”", [{"k": "column", "op": "+", "a": 63, "b": 28}, NLJ(60, 100, 5, [[63, 83, "+20"], [83, 91, "+8"]])])),
    _gd(intro="Box 4: we estimate the height of a door.", steps=["A centimeter is about the width of a finger.", "A meter is about 1 big step.", "A door is about 2 big steps tall: circle m."], point="Choose the unit that fits: long things in meters, short things in centimeters (2.MD.A.3).",
        ell="Frame: “A door is about 2 meters tall.”", tier2="Hold a meter stick next to a door.", watch="Circling cm. Response: “Is a door as small as 2 fingers?”",
        tools=[{"k": "ruler", "unit": "cm", "length": 30}],
        support=_S(["Hold a meter stick up to a door.", "Count: about 2 meter sticks tall."], ["Draw a door and 2 meter sticks beside it."],
                   "“A door is about 2 m tall, not 2 cm.”", [{"k": "ruler", "unit": "cm", "length": 30}])),
]

finish(L)

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The unit table first, then a double number line (days and hours), then the clock or bar.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "equalgroups", "groups": 4, "each": 5, "total": 20}, {"k": "array", "rows": 4, "cols": 5}, {"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}],
        [{"k": "clock", "time": "4:25"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [25], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"]]}],
        [{"k": "column", "op": "+", "a": 63, "b": 28}, {"k": "numberline", "from": 60, "to": 100, "step": 5, "labels": "all", "jumps": [[63, 83, "+20"], [83, 91, "+8"]]}, {"k": "base10", "a": 63, "b": 28, "op": "+"}],
        [{"k": "ruler", "unit": "cm", "length": 30}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}],
    ],
    "prereq": [
        [{"k": "convert", "pair": "wk-d", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "weeks"}, "bottom": {"from": 0, "to": 7, "step": 7, "label": "days"}, "pairs": [[1, 7]]}, {"k": "calendar", "month": "November", "highlight": [1, 2, 3, 4, 5, 6, 7]}],
        [{"k": "clock", "time": "12:00"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [12]}],
        [{"k": "numberline", "from": 0, "to": 50, "step": 2, "labels": "all", "jumps": [[24, 44, "+20"], [44, 48, "+4"]]}, {"k": "grid", "cols": 10, "rows": 6}, {"k": "bundles", "tens": 4, "ones": 8}],
    ],
    "ido": [
        [{"k": "convert", "pair": "d-h", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "days"}, "bottom": {"from": 0, "to": 24, "step": 24, "label": "hours"}, "pairs": [[1, 24]]}, {"k": "clock", "time": "12:00"}],
        [{"k": "convert", "pair": "d-h", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "days"}, "bottom": {"from": 0, "to": 48, "step": 24, "label": "hours"}, "pairs": [[1, 24], [2, 48]]}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 24, "total": "?", "unit": "hours", "answer": 48}],
        [{"k": "convert", "pair": "d-h", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "days"}, "bottom": {"from": 0, "to": 48, "step": 24, "label": "hours"}, "pairs": [[1, 24], [2, 48]]}, {"k": "numberline", "from": 0, "to": 48, "step": 4, "labels": "all", "jumps": [[0, 24, "1 day"], [24, 48, "1 day"]]}],
    ],
    "wedo": [
        [{"k": "convert", "pair": "d-h", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "days"}, "bottom": {"from": 0, "to": 72, "step": 24, "label": "hours"}, "pairs": [[1, 24], [2, 48], [3, 72]]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 24, "total": "?", "unit": "hours", "answer": 72}],
        [{"k": "clock", "time": "12:00"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [12]}],
        [{"k": "convert", "pair": "d-h", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "days"}, "bottom": {"from": 0, "to": 24, "step": 24, "label": "hours"}, "pairs": [[1, 24]]}, {"k": "clock", "time": "12:00"}],
        [{"k": "clock", "time": "11:00"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [11]}],
    ],
    "youdo": [
        [{"k": "convert", "pair": "d-h", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "days"}, "bottom": {"from": 0, "to": 24, "step": 24, "label": "hours"}, "pairs": [[1, 24]]}, {"k": "clock", "time": "12:00"}],
        [{"k": "convert", "pair": "d-h", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "days"}, "bottom": {"from": 0, "to": 24, "step": 24, "label": "hours"}, "pairs": [[1, 24]]}],
        [{"k": "convert", "pair": "d-h", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "days"}, "bottom": {"from": 0, "to": 48, "step": 24, "label": "hours"}, "pairs": [[1, 24], [2, 48]]}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 24, "total": "?", "unit": "hours", "answer": 48}],
        [{"k": "convert", "pair": "d-h", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "days"}, "bottom": {"from": 0, "to": 72, "step": 24, "label": "hours"}, "pairs": [[1, 24], [2, 48], [3, 72]]}, {"k": "numberline", "from": 0, "to": 72, "step": 4, "labels": "all", "jumps": [[0, 24, "1 day"], [24, 48, "1 day"], [48, 72, "1 day"]]}],
        [{"k": "convert", "pair": "d-h", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "days"}, "bottom": {"from": 0, "to": 24, "step": 24, "label": "hours"}, "pairs": [[1, 24]]}, {"k": "numberline", "from": 20, "to": 40, "step": 10, "labels": "ends", "marks": [30, 24]}],
        [{"k": "convert", "pair": "d-h", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "days"}, "bottom": {"from": 0, "to": 24, "step": 24, "label": "hours"}, "pairs": [[1, 24]]}],
        [{"k": "convert", "pair": "d-h", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "days"}, "bottom": {"from": 0, "to": 96, "step": 24, "label": "hours"}, "pairs": [[1, 24], [2, 48], [3, 72], [4, 96]]}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 6, "total": "?", "unit": "hours", "answer": 24}],
        [{"k": "convert", "pair": "d-h", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "days"}, "bottom": {"from": 0, "to": 48, "step": 24, "label": "hours"}, "pairs": [[1, 24], [2, 48]]}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 24, "total": "?", "unit": "hours", "answer": 48}],
    ],
    "exit": [
        [{"k": "convert", "pair": "d-h", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "days"}, "bottom": {"from": 0, "to": 24, "step": 24, "label": "hours"}, "pairs": [[1, 24]]}],
        [{"k": "convert", "pair": "d-h", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "days"}, "bottom": {"from": 0, "to": 96, "step": 24, "label": "hours"}, "pairs": [[1, 24], [2, 48], [3, 72], [4, 96]]}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 24, "total": "?", "unit": "hours", "answer": 96}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 4, "each": 5, "total": 20}, {"k": "array", "rows": 4, "cols": 5}),
        ({"k": "clock", "time": "4:25"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [25], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"]]}),
        ([{"k": "base10", "a": 63, "b": 28, "op": "+"}, {"k": "bundles", "tens": 6, "ones": 3}], {"k": "numberline", "from": 60, "to": 100, "step": 5, "labels": "all", "jumps": [[63, 83, "+20"], [83, 91, "+8"]]}),
        ({"k": "ruler", "unit": "cm", "length": 30}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}),
    ],
    "prereq": [
        ({"k": "calendar", "month": "November", "highlight": [1, 2, 3, 4, 5, 6, 7]}, {"k": "convert", "pair": "wk-d", "rows": [1]}),
        ({"k": "clock", "time": "12:00"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [12]}),
        ({"k": "bundles", "tens": 4, "ones": 8}, {"k": "numberline", "from": 0, "to": 50, "step": 2, "labels": "all", "jumps": [[24, 44, "+20"], [44, 48, "+4"]]}),
    ],
    "ido": [
        ({"k": "clock", "time": "12:00"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [12]}),
        ({"k": "barmodel", "mode": "equal", "groups": 2, "each": 24, "total": "?", "unit": "hours", "answer": 48}, {"k": "convert", "pair": "d-h", "rows": [1, 2]}),
        ({"k": "numberline", "from": 0, "to": 48, "step": 4, "labels": "all", "jumps": [[0, 24, "1 day"], [24, 48, "1 day"]]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "days"}, "bottom": {"from": 0, "to": 48, "step": 24, "label": "hours"}, "pairs": [[1, 24], [2, 48]]}, {"k": "convert", "pair": "d-h", "rows": [1, 2]}]),
    ],
    "wedo": [
        ({"k": "barmodel", "mode": "equal", "groups": 3, "each": 24, "total": "?", "unit": "hours", "answer": 72}, {"k": "convert", "pair": "d-h", "rows": [1, 2, 3]}),
        ({"k": "clock", "time": "12:00"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [12]}),
        ({"k": "clock", "time": "12:00"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [12]}),
        ({"k": "clock", "time": "11:00"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [11]}),
    ],
    "youdo": [
        ({"k": "clock", "time": "12:00"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [12]}),
        ({"k": "convert", "pair": "d-h", "rows": [1]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "days"}, "bottom": {"from": 0, "to": 24, "step": 24, "label": "hours"}, "pairs": [[1, 24]]}, {"k": "convert", "pair": "d-h", "rows": [1]}]),
        ({"k": "barmodel", "mode": "equal", "groups": 2, "each": 24, "total": "?", "unit": "hours", "answer": 48}, {"k": "convert", "pair": "d-h", "rows": [1, 2]}),
        ({"k": "numberline", "from": 0, "to": 72, "step": 4, "labels": "all", "jumps": [[0, 24, "1 day"], [24, 48, "1 day"], [48, 72, "1 day"]]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "days"}, "bottom": {"from": 0, "to": 72, "step": 24, "label": "hours"}, "pairs": [[1, 24], [2, 48], [3, 72]]}, {"k": "convert", "pair": "d-h", "rows": [1, 2, 3]}]),
        ({"k": "compare", "a": 30, "b": 24}, {"k": "convert", "pair": "d-h", "rows": [1]}),
        ({"k": "convert", "pair": "d-h", "rows": [1]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "days"}, "bottom": {"from": 0, "to": 24, "step": 24, "label": "hours"}, "pairs": [[1, 24]]}, {"k": "convert", "pair": "d-h", "rows": [1]}]),
        ({"k": "barmodel", "mode": "equal", "groups": 4, "each": 6, "total": "?", "unit": "hours", "answer": 24}, {"k": "convert", "pair": "d-h", "rows": [1, 2, 3, 4]}),
        ({"k": "barmodel", "mode": "equal", "groups": 2, "each": 24, "total": "?", "unit": "hours", "answer": 48}, {"k": "convert", "pair": "d-h", "rows": [1, 2]}),
    ],
    "exit": [
        ({"k": "convert", "pair": "d-h", "rows": [1]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "days"}, "bottom": {"from": 0, "to": 24, "step": 24, "label": "hours"}, "pairs": [[1, 24]]}, {"k": "convert", "pair": "d-h", "rows": [1]}]),
        ({"k": "barmodel", "mode": "equal", "groups": 4, "each": 24, "total": "?", "unit": "hours", "answer": 96}, {"k": "convert", "pair": "d-h", "rows": [1, 2, 3, 4]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 4 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'total': 20}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['4:20', '4:25', '4:30'], answer='4:25', correct_when='Points to or taps 4:25: 4:25', tool={'k': 'clock', 'time': '4:25'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 63 + 28 with your number cards.', choices=[90, 91, 92], answer=91, correct_when='Shows 91 (the number cards): 91', tool={'k': 'numberline', 'from': 60, 'to': 100, 'step': 5, 'labels': 'all', 'jumps': [[63, 83, '+20'], [83, 91, '+8']]}),
        dict(mode='hold_up', card='word', prompt='Show the card: cm or m?', choices=['cm', 'm'], answer='m', correct_when='Shows m: m', tool={'k': 'ruler', 'unit': 'cm', 'length': 30}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'convert', 'pair': 'wk-d', 'rows': [1]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[10, 12, 24], answer=12, correct_when='Points to or taps 12: 12', tool={'k': 'clock', 'time': '12:00'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 24 + 24 with your number cards.', choices=[47, 48, 49], answer=48, correct_when='Shows 48 (the number cards): 48', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 2, 'labels': 'all', 'jumps': [[24, 44, '+20'], [44, 48, '+4']]}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 12 + 12 with your number cards.', choices=[23, 24, 25], answer=24, correct_when='Shows 24 (the number cards): 24 hours', tool={'k': 'convert', 'pair': 'd-h', 'rows': [1]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 24 + 24 with your number cards.', choices=[47, 48, 49], answer=48, correct_when='Shows 48 (the number cards): 48 hours', tool={'k': 'convert', 'pair': 'd-h', 'rows': [1, 2]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 days (fingers or the 2 card): 2 days', tool={'k': 'convert', 'pair': 'd-h', 'rows': [1, 2]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 48 + 24 with your number cards.', choices=[71, 72, 73], answer=72, correct_when='Shows 72 (the number cards): 72 hours', tool={'k': 'convert', 'pair': 'd-h', 'rows': [1, 2, 3]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': 'then ___.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': 'then ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': 'then ___.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says it (or points while the adult says it): evening 4, morning 1, midday 2, afternoon 3', tool={'k': 'clock', 'time': '12:00'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False (1 day is 24 hours)', tool={'k': 'convert', 'pair': 'd-h', 'rows': [1]}),
        dict(mode='tap', card='word', prompt='Huda gets home at 11 o’clock and Omar says it is night: point to the answer.', choices=['Omar is right', 'Omar is wrong', 'We cannot tell'], answer='We cannot tell', correct_when='Points to We cannot tell (11 a.m. or 11 p.m.)', tool={'k': 'clock', 'time': '11:00'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[23, 24, 25], answer=24, correct_when='Shows 24 (the number cards): 24', tool={'k': 'convert', 'pair': 'd-h', 'rows': [1]}),
        dict(mode='tap', card='number', prompt='Point to the right answer.', choices=[7, 12, 24, 60], answer=24, correct_when='Points to or taps 24: c) 24', tool={'k': 'convert', 'pair': 'd-h', 'rows': [1]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[47, 48, 49], answer=48, correct_when='Shows 48 (the number cards): 48', tool={'k': 'convert', 'pair': 'd-h', 'rows': [1, 2]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'convert', 'pair': 'd-h', 'rows': [1, 2, 3]}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): > (1 day is 24 hours)', tool={'k': 'convert', 'pair': 'd-h', 'rows': [1]}),
        dict(mode='point', prompt='Point to all the facts that are true.', correct_when='Points to 1 day = 24 hours, 1 week = 7 days, 1 hour = 60 minutes', tool={'k': 'convert', 'pair': 'd-h', 'rows': [1]}),
        dict(mode='point', prompt='Point to how many more hours are in 4 whole days.', correct_when='Points to 24 hours at school (6 + 6 + 6 + 6); 4 full days = 96 hours; 96 − 24 = 72 more hours', tool={'k': 'convert', 'pair': 'd-h', 'rows': [1, 2, 3, 4]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Maha right?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes: 1 day = 24 hours, and 24 + 24 = 48', tool={'k': 'convert', 'pair': 'd-h', 'rows': [1, 2]}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [23, 24, 25], 'answer': 24, 'card': 'number'}, {'prompt': '24 and ___.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}], correct_when='Says them (or holds up the number cards): 24; 7', tool={'k': 'convert', 'pair': 'd-h', 'rows': [1]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[95, 96, 97], answer=96, correct_when='Shows 96 (the number cards): 96', tool={'k': 'convert', 'pair': 'd-h', 'rows': [1, 2, 3, 4]}),
    ],
})
