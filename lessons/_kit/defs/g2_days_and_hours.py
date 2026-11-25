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
    calc("6 × 4 =", "24", "Multiply", "fluency"),
    Wm(wq("Write the time.", clock(4, 25, r=96)) + big("{B}"), "4:25", "Write the time: the clock shows 4:25.", "Time", "last week"),
    dict(q='<p class="big">63 + 28</p>', a="91", slide="63 + 28 = ___ (column method)", strand="Add 2-digit numbers", when="last term", calc=True),
    Wm(wq("Complete.", None, "1 kg = {B} g"), "1,000", "1 kg = ___ g", "Mass", "last month"),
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
        dict(q=wq("Circle the numbers on a clock face.", None, None) + choices(["10", "12", "24"]), a="12", slide="How many numbers are on a clock face: 10, 12 or 24?"),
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
        dict(stars=3, prompt="A school day is 6 hours. Sara goes to school 4 days. 1. Find the hours at school. 2. How many more hours in 4 full days?",
             multistep=True, work=True, a="24 hours at school (6 + 6 + 6 + 6); 4 full days = 96 hours; 96 − 24 = 72 more hours"),
        dict(stars=3, prompt="Tiny says: “2 days is 48 hours.” Is Tiny right? Explain why.", svg=None,
             work=choices(["Yes", "No"]) + fr("I know because ___."), a="Yes: 1 day = 24 hours, and 24 + 24 = 48"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", svg=None, work=fr("1 day = {B} hours") + fr("1 week = {B} days"), a="24; 7"),
        dict(wide=True, prompt="Find the hours in 4 days. Add 24 for each day.", svg=None, work=fr("4 days = {B} hours"), a="96"),
    ],
)
L["student_intro"] = "In this lesson we will learn that 1 day is 24 hours. We will change days to hours."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a clock for box 2, grid paper for box 3 and a 1 kg weight for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 3 · Step 7 · Days and hours"
L["guide_url"] = "https://drive.google.com/file/d/1Xs7NiFtuj99SgEsprl8z3Eq9_JXYSaIS/view"
L["guide"] = guide(
    one="1 day = 24 hours because the hour hand goes around the clock 2 times; we add 24 for each day to change days to hours: “There are 24 hours in 1 day, so ___ days = ___ hours.”",
    dnm="1 day is 24 hours, not 12: the clock shows 12 hours, but the hour hand goes around 2 times (a.m., then p.m.).",
    model="A day time line (12 midnight, 12 noon, 12 midnight) and a days and hours table that adds 24 each row.",
    avoid="168 hours in a week and hours in a month (later); saying 1 day = 12 hours.",
    strands=["multiply (fluency)", "time (last week)", "add 2-digit numbers (last term)", "mass (last month)"],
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
        N("In this problem we say the days in a week.", "Monday to Sunday is 7 days: 1 week.", ["Say the days.", "Count them.", "Write 7."],
          "Frame: “1 week = 7 days.”", "Give 7 day cards.", "Writing 5 (school days). Response: “Count Saturday and Sunday too.”"),
        N("In this problem we count the hours on a clock.", "A clock face shows 12 hours, from 1 to 12.", ["Picture a clock.", "Count 1 to 12.", "Circle 12."],
          "Frame: “A clock has 12 numbers.”", "Give a real clock.", "Writing 60. Response: “Count the big numbers.”", tools=[CK("3:00")]),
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
        N("In this problem we change hours to days.", "48 is 2 lots of 24, so 48 hours is 2 days.", ["Find 48 in the table.", "Count the 24s: 24, 48.", "Write 2."],
          "Frame: “48 hours = 2 days.”", "Point to each row.", "Writing 48. Response: “How many 24s?”", tools=[CV([1, 2])]),
    ],
    "wedo": [
        N("In this problem we change 3 days to hours.", "Add 24 for each day: 48 + 24 = 72.", ["2 days = 48.", "Add 24.", "Write 72."],
          "Frame: “3 days = 72 hours.”", "Use base 10: 48 and 24.", "Writing 62. Response: “4 + 8 = 12 ones: make a ten.”", tools=[CV([1, 2, 3])]),
        N("In this problem we order the times of day.", "A day goes morning, midday, afternoon, evening.", ["Start with morning: 1.", "Then midday: 2.", "Then afternoon: 3.", "Last evening: 4."],
          "Frame: “First morning, then midday.”", "Use the day line: point to each part.", "Putting evening before afternoon. Response: “Is it dark in the afternoon?”"),
        N("In this problem we test a fact.", "1 day is 24 hours, so 12 hours is only half a day.", ["Think: 1 day = 24 hours.", "Is 12 the same as 24?", "Circle False."],
          "Frame: “1 day is 24 hours, not 12.”", "Show the day line.", "Circling True. Response: “The clock goes around 2 times.”"),
        N("In this problem we decide if we can tell.", "11 o’clock happens 2 times a day: 11 a.m. and 11 p.m.", ["Find 11 a.m. on the day line.", "Find 11 p.m.", "Circle We cannot tell."],
          "Frame: “It could be 11 a.m. or 11 p.m.”", "Point to both on the day line.", "Circling right. Response: “Is it a.m. or p.m.?”",
          tools=[CK("11:00")]),
    ],
    "youdo": [
        N("In this problem we write the fact.", "1 day = 24 hours.", ["Say the fact.", "Write 24."], "Frame: “1 day = 24 hours.”", "Show the day line.",
          "Writing 12. Response: “Around 2 times.”", tell="“Think of the hour hand going around 2 times.”"),
        N("In this problem we choose the answer.", "24 is the number of hours in 1 day.", ["Read the 4 answers.", "Find 24.", "Circle c."], "Frame: “1 day = 24 hours.”",
          "Cover 7 and 60 first.", "Circling 12. Response: “12 is half a day.”", tell="“Read all 4 answers first.”"),
        N("In this problem we change 2 days to hours.", "24 + 24 = 48.", ["Add the tens.", "Add the ones.", "Write 48."], "Frame: “2 days = 48 hours.”",
          "Use base 10.", "Writing 44. Response: “Add the tens too.”", tell="“Add 24 for each day.”", tools=[CV([1, 2])]),
        N("In this problem we change hours to days.", "72 hours is 3 lots of 24: 3 days.", ["Read the table.", "Find 72.", "Write 3."], "Frame: “72 hours = 3 days.”",
          "Count the rows.", "Writing 72. Response: “How many days?”", tell="“Count the rows to 72.”", tools=[CV([1, 2, 3])]),
        N("In this problem we compare hours and a day.", "1 day = 24 hours; 30 is more than 24.", ["Change 1 day to 24 hours.", "Compare 30 and 24.", "Write &gt;."],
          "Frame: “30 hours is more than 1 day.”", "Use the day line.", "Writing &lt; (1 is less than 30). Response: “Change the day to hours first.”",
          tell="“Make the units the same first.”"),
        N("In this problem we circle all that are true.", "3 facts are true; 1 day is not 60 hours.", ["Read each fact.", "Check it.", "Circle all the true ones."],
          "Frame: “1 day = 24 hours is true.”", "Read each card aloud.", "Circling only 1. Response: “Circle all that are true.”",
          tell="“There can be more than 1 answer.”"),
        N("In this problem we do 2 steps.", "School hours: 6 + 6 + 6 + 6 = 24. Full days: 4 × 24 = 96. 96 − 24 = 72 more.",
          ["Add 6 four times: 24.", "Find 4 days in hours: 96.", "Subtract: 96 − 24 = 72."], "Frame: “Sara is at school for 24 hours.”",
          "Draw 4 bars of 6.", "Stopping after step 1. Response: “Read part 2.”", tell="“Do step 1, then step 2.”",
          reveals="Uses hours in a day in a 2-step problem. Skip if overloaded.", tools=[CV([1, 2, 3, 4]), GR]),
        N("In this problem we check Tiny’s idea.", "24 + 24 = 48, so Tiny is right.", ["1 day = 24 hours.", "Add 24 + 24.", "Circle Yes."],
          "Frame: “Tiny is right because 24 + 24 = 48.”", "Use the table.", "Circling No. Response: “Check: 24 + 24.”", tell="“Prove it with the table.”",
          tools=[CV([1, 2])]),
    ],
    "exit": [
        N("In this problem we write 2 facts.", "1 day = 24 hours; 1 week = 7 days.", ["Write 24.", "Write 7."], "Read the question aloud.",
          "Read aloud; no prompting.", "Swapping 24 and 7. Note it.", reveals="Knows the facts."),
        N("In this problem we change 4 days to hours.", "72 + 24 = 96.", ["Add 24 to 72.", "Write 96."], "Read the question aloud.",
          "Read aloud.", "Writing 86. Note it.", reveals="Adds 24 for each day."),
    ],
})
finish(L)
