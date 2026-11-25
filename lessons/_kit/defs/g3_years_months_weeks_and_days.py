"""Grade 3 · Years, months, weeks and days.
Sources: WRM Y4 Summer Block 3 (Time) Step 1 teaching slides, worksheet, answers, true / false and its Guide D teaching
guide (Curriculum Hub). The units of time are linked by facts that never change (7 days = 1 week, 12 months = 1 year,
365 days = 1 year, 366 in a leap year). Convert by multiplying or dividing by the fact, not by counting. A month is
about 4 weeks, never exactly. Leap years come every 4 years. Simplified for Grade 3 (SPED / ELL). Test formats practised:
3-option multiple choice, "circle all that apply", True / False, compare with <, > or =, "Explain". Multi-step story
problems get a working grid (multistep=True). Year build yb55. The site lists this title in G3 W24 (and W25)."""
from defs._yb55 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, choices, rect, calendar,
                        months_chart, weeks, ttable)

CMP = pick("&lt;", "&gt;", "=")
NL = lambda a, b, s=1, j=(): {"k": "numberline", "from": a, "to": b, "step": s, "labels": "all", "jumps": [list(x) for x in j]}
MC7 = {"k": "multchart", "col": 7}
MC12 = {"k": "multchart", "col": 12}

WARM4 = [
    calc("6 × 7 =", "42", "Multiplication facts", "fluency"),
    calc("450 g + 300 g =", "750 g", "Mass", "last week"),
    Wm(wq("Find the perimeter.", rect(6, 3, labels="all")) + big("{B} cm"), "18 cm", "6 + 3 + 6 + 3 = ___", "Perimeter", "last month"),
    calc("23 × 4 =", "92", "Multiply 2-digit by 1-digit", "last term"),
]

L = dict(
    id="G3_Years_months_weeks_and_days", warm_h=30, check_h=46,
    tools=["calendar", "datatable", "numberline", "multchart", "clock"],
    grade="Grade 3",
    title="Years, months, weeks and days",
    ican="I can change between years, months, weeks and days.",
    ccss="3.MD.A.1",
    wrm="WRM Year 4 · Summer Block 3 · Step 1",
    prereq=[
        dict(q=frs("Write the missing month.", "January, February, {B}, April"), a="March",
             slide="January, February, ___, April"),
        dict(q=wq("Count the days in 1 week.", weeks(1, cell=54, fs=24)) + big("1 week = {B} days"), a="7",
             slide="How many days are in 1 week?"),
        dict(q=big("7 × 4 = {B}"), a="28", slide="7 × 4 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("week", "7 days"), ("year", "12 months, or 365 days"), ("leap year", "a year with 366 days: February has 29 days")],
        svg=months_chart(),
        rule="Weeks to days: multiply by 7. Days to weeks: divide by 7.",
        stem="There are 7 days in a week, so in ___ weeks there are 7 × ___ = ___ days.",
    ),
    ido=[
        dict(prompt="Complete.", svg=weeks(3, cell=50, fs=22), work=big("3 weeks = {B} days"), a="21",
             notes="1 week = 7 days. 3 weeks is 3 groups of 7: 7 × 3 = 21."),
        dict(prompt="Complete.", work=big("2 years = {B} months"), a="24",
             notes="1 year = 12 months. 2 years: 12 × 2 = 24."),
        dict(prompt="2020 was a leap year. Is 2024 a leap year? Circle Yes or No.", work=fr("2020 + 4 = {B}") + fr(pick("Yes", "No")),
             a="2024. Yes", notes="Leap years come every 4 years: 2020, 2024, 2028."),
    ],
    wedo=[
        dict(wide=True, prompt="Write &lt;, &gt; or =.", work=frs("1 week {B} 8 days", "12 months {B} 1 year"), a="&lt;; ="),
        dict(prompt="Jack's birthday is the third Friday in September. Write the date.", svg=calendar("September", 1, 30, cell=78, ch=48, fs=26),
             work=fr("September {B}"), a="September 19"),
        dict(prompt="Circle all the months with 31 days.", work=choices(["April", "May", "June", "July"]), a="May and July"),
        dict(prompt="Amir goes to camp for 2 weeks and 3 days. How many days is that?", work=fr("{B} days"), a="17 days (14 + 3)",
             multistep=True),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.", svg=weeks(5, cell=44, fs=20), work=big("5 weeks = {B} days"), a="35"),
        dict(stars=1, prompt="Write the days.", svg=ttable(["Month", "Days"], [["January", 31], ["March", None], ["June", 30], ["November", None]], w0=190, w=130, rh=56, fs=28),
             work="",
             a="31; 30"),
        dict(stars=1, prompt="Circle True or False. A month is always 4 weeks.", work=TF, a="False. 4 weeks = 28 days. Most months have 30 or 31 days."),
        dict(stars=2, prompt="Complete the table.", svg=ttable(["Weeks", "Days"], [[2, None], [4, None], [6, None]], w0=150, w=150, rh=60, fs=30),
             work="", a="14, 28, 42"),
        dict(stars=2, prompt="Complete.", work=big("56 days = {B} weeks"), a="8"),
        dict(stars=2, wide=True, prompt="Write &lt;, &gt; or =.", work=frs("15 days {B} 2 weeks", "20 months {B} 2 years"), a="&gt;; &lt;"),
        dict(stars=3, prompt="2020 was a leap year. Is 2032 a leap year? Explain.", work=fr(pick("Yes", "No")) + frs("2032 − 2020 = {B}", "{B} ÷ 4 = {B}"),
             a="Yes. 2032 − 2020 = 12. 12 ÷ 4 = 3, so it is 3 jumps of 4.", multistep=True),
        dict(stars=3, prompt="Tiny says: “2 months is the same as 61 days.” Circle your answer. Explain.",
             work=mc(["always true", "sometimes true", "never true"]) + fr("Example: {B} days + {B} days = 61 days"),
             a="b) sometimes true. March + April: 31 + 30 = 61 (July + August is 62)."),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=frs("6 weeks = {B} days", "60 months = {B} years"), a="42; 5"),
        dict(wide=True, prompt="2016 was a leap year. Is 2040 a leap year? Circle Yes or No.", work=fr(pick("Yes", "No")) + fr("2040 − 2016 = {B}"),
             a="Yes. 2040 − 2016 = 24 and 24 ÷ 4 = 6."),
    ],
)
L["student_intro"] = "In this lesson we will change years, months, weeks and days. We use the facts 7 days = 1 week and 12 months = 1 year."
finish_warm(L, WARM4, "Give a multiplication chart for boxes 1 and 4, base 10 blocks for box 2 and grid paper for box 3.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 3 · Step 1 · Years, months, weeks and days"
L["guide_url"] = "https://drive.google.com/file/d/1Ze9g3q8n69dRkRnBvb6XJ0NaVYgyorcr/view"
L["guide"] = guide(
    one="Units of time are linked by facts that never change: “7 days = 1 week, 12 months = 1 year”. Multiply or divide by the fact to convert.",
    dnm="convert by × or ÷ the fact, not by counting one by one. A month is about 4 weeks, never exactly 4 weeks.",
    model="A week strip (rows of 7 days) and the months chart, with the fact written above: 1 week = 7 days.",
    avoid="Hours, minutes and seconds (next lesson); saying “1 month = 4 weeks”.",
    strands=["multiplication facts (fluency)", "mass (last week)", "perimeter (last month)", "multiply 2-digit by 1-digit (last term)"],
    checks=["Says the months in order.", "1 week = 7 days.", "7 × 4 = 28."],
    gate="if 7 days = 1 week and 12 months = 1 year are not automatic, put them on the wall and practice before converting.",
    vocab=[("week", "7 days"), ("year", "12 months, or 365 days"), ("leap year", "366 days, February has 29 days")],
    words=["“Find the fact: 1 week = 7 days.”", "“Weeks to days: multiply by 7.”", "“Days to weeks: divide by 7.”"],
    routine="Read it, find the fact, decide × or ÷, solve it, say the sentence.",
    route=["Say the facts: 7 days, 12 months, 365 and 366 days.", "Days in each month: the months chart.",
           "Weeks to days: × 7. Years to months: × 12.", "Days to weeks: ÷ 7. Months to years: ÷ 12.",
           "Leap years: every 4 years; count on in 4s.", "Compare with &lt;, &gt;, = and read a calendar."],
    ido_watch=["<b>Adds 7 + 3 for 3 weeks:</b> “3 weeks is 3 groups of 7. Multiply.”",
               "<b>Says 1 month = 4 weeks:</b> “4 weeks is 28 days. Does any month have 28 days only?”"],
    talk="Partner A reads the fact, partner B says “× or ÷?”, then both say the sentence.",
    wedo_watch=["<b>Compares only the numbers (1 &lt; 8):</b> “Change weeks to days first.”",
                "<b>Counts the first Friday wrong:</b> “Put your finger on the Friday column. Count down.”"],
    stuck="Use the week strip: shade 1 row for each week and count the rows of 7.",
    indep="Check every student's first ★ problem within 2 minutes. Keep the months chart and the facts on display.",
    skip="Protect: convert weeks and days, years and months. Leave the leap year Explain and the “sometimes true” item until it is secure.",
    exits=["42 days; 5 years.", "Yes: 24 ÷ 4 = 6."],
    show="Show “30 months ◯ 2 years”. “Which is greater? Change one unit to check.” (2 years = 24 months, so 30 months &gt; 2 years.)",
    stems="“There are 7 days in a week, so in ___ weeks there are 7 × ___ = ___ days.” “There are 12 months in a year.”",
    support="Week strips, months chart, a real calendar, multiplication chart, number line counting in 4s.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: week, year, leap year.",
                      point="The facts never change, so we can multiply or divide by them: 7 days make 1 week every time.",
                      ell="Point to a calendar row for “week”, the whole calendar for “year”. Choral: “1 week = 7 days.”",
                      student="“There are 7 days in a week.” “There are 12 months in a year.” Rehearse: choral, partner, on your own.",
                      tier2="Give a week strip and the months chart to keep on the desk.",
                      watch="Students who say a month is 4 weeks. Response: “4 weeks is 28 days. Look at the chart.”")

attach(L, {
    "prereq": [
        N("In this problem we say the months in order.", "The months always come in the same order: January, February, March.",
          ["Say the months from January.", "Write the missing one."], "Frame: “After February comes March.”", "Use the months chart.",
          "Writing May. Response: “Say them from January.”", tools=[{"k": "clock"}]),
        N("In this problem we count the days in a week.", "1 week is always 7 days: 1 row of the strip.", ["Count the squares.", "Write 7."],
          "Frame: “1 week = 7 days.”", "Touch each day and say its name.", "Writing 5 (school days). Response: “Count all 7 days.”",
          tools=[NL(0, 7)]),
        N("In this problem we multiply by 7.", "7 × 4 is 4 weeks of 7 days: 28.", ["Count in 7s: 7, 14, 21, 28."],
          "Frame: “7 × 4 = 28.”", "Use the multiplication chart: column 7, down to row 4.", "Writing 11 (7 + 4). Response: “4 groups of 7.”",
          tools=[MC7]),
    ],
    "ido": [
        N("In this problem we change weeks to days.", "Each row is 1 week of 7 days. 3 rows is 3 groups of 7: 7 × 3 = 21.",
          ["Say the fact: 1 week = 7 days.", "Weeks to days: multiply.", "7 × 3 = 21."], "Frame: “In 3 weeks there are 7 × 3 = 21 days.”",
          "Count the rows, then count in 7s.", "Adding 7 + 3. Response: “3 weeks is 3 groups of 7.”",
          say="“There are 7 days in a week, so in 3 weeks there are 7 × 3 days.”", tools=[NL(0, 21, 1, [(0, 7, "+7"), (7, 14, "+7"), (14, 21, "+7")]), MC7]),
        N("In this problem we change years to months.", "1 year = 12 months, so 2 years is 2 groups of 12: 24.",
          ["Say the fact: 1 year = 12 months.", "Multiply: 12 × 2 = 24."], "Frame: “In 2 years there are 12 × 2 = 24 months.”",
          "Count the months chart twice.", "Writing 14. Response: “2 groups of 12, not 12 + 2.”", tools=[MC12]),
        N("In this problem we find a leap year.", "Leap years come every 4 years. Count on 4 from 2020: 2024.",
          ["Start at 2020.", "Count on 4.", "2024 is a leap year."], "Frame: “2020 + 4 = 2024, so 2024 is a leap year.”",
          "Count on 4 on fingers: 2021, 2022, 2023, 2024.", "Counting on 1. Response: “Leap years are 4 years apart.”",
          tools=[NL(2020, 2032, 1, [(2020, 2024, "+4"), (2024, 2028, "+4"), (2028, 2032, "+4")])]),
    ],
    "wedo": [
        N("In this problem we compare times.", "Change to the same unit first: 1 week = 7 days, and 7 &lt; 8. 12 months is 1 year.",
          ["Change 1 week to days.", "Compare 7 and 8.", "Write the sign."], "Frame: “7 days is less than 8 days.”",
          "Write the days above “1 week” first.", "Writing &gt; because 1 &lt; 8 looks wrong. Response: “Same unit first.”", tools=[NL(0, 10)]),
        N("In this problem we read a calendar.", "Fridays are in one column. The third one down is the 19th.",
          ["Find Fri at the top.", "Count down: 1st, 2nd, 3rd Friday.", "Read the date."], "Frame: “The third Friday is September 19.”",
          "Put a finger on the Friday column and move down.", "Counting from the first row with no Friday. Response: “Start at the first date in the column.”",
          tools=[{"k": "calendar", "month": "September", "start": "Monday", "days": 30}, {"k": "clock"}]),
        N("In this problem we circle all the months with 31 days.", "May and July have 31 days; April and June have 30.",
          ["Look at the months chart.", "Circle each month with 31 days."], "Frame: “May has 31 days.”", "Use the knuckles: a knuckle month has 31 days.",
          "Circling only one. Response: “Circle all. There may be more than 1.”"),
        N("In this problem there are 2 steps.", "Step 1: 2 weeks = 14 days. Step 2: 14 + 3 = 17 days.",
          ["1. Change 2 weeks to days: 7 × 2 = 14.", "2. Add the 3 days: 14 + 3 = 17."], "Frame: “2 weeks and 3 days is 17 days.”",
          "Draw 2 rows of 7 and 3 more squares on the grid.", "Writing 5 (2 + 3). Response: “Change the weeks to days first.”",
          tools=[{"k": "grid", "cols": 10, "rows": 4}, NL(0, 20)]),
    ],
    "youdo": [
        N("In this problem we change weeks to days.", "5 rows of 7: 7 × 5 = 35.", ["1. Weeks to days: multiply by 7.", "2. 7 × 5 = 35."],
          "Frame: “In 5 weeks there are 35 days.”", "Count in 7s down the rows.", "Writing 12. Response: “5 groups of 7.”",
          tell="“Weeks to days: multiply by 7.”", tools=[MC7]),
        N("In this problem we write the days in a month.", "March has 31 days; November has 30.", ["1. Find the month.", "2. Use the rhyme or your knuckles."],
          "Frame: “March has 31 days.”", "Use the knuckle method.", "Writing 30 for March. Response: “Check the knuckles.”",
          tell="“Check the months chart.”", tools=[{"k": "datatable", "cols": ["Days"], "rows": ["January", "March", "June", "November"], "data": [[31], [""], [30], [""]], "corner": "Month"}]),
        N("In this problem we check a statement.", "4 weeks = 28 days. Only February has 28 days, so it is false.",
          ["1. Change 4 weeks to days: 28.", "2. Do months have 28 days?", "3. Circle False."], "Frame: “A month is about 4 weeks.”",
          "Lay 4 week strips on a month of the calendar.", "Circling True. Response: “How many days in July?”", tell="“About 4 weeks is not exactly 4 weeks.”"),
        N("In this problem we complete a table.", "Each row multiplies by 7: 14, 28, 42.", ["1. Read the weeks.", "2. Multiply by 7.", "3. Write the days."],
          "Frame: “2 weeks = 14 days.”", "Count in 7s on the number line.", "Adding 7 each row instead of × 7. Response: “4 weeks is 4 groups of 7.”",
          tell="“Multiply each row by 7.”", tools=[{"k": "datatable", "cols": ["Days"], "rows": ["2", "4", "6"], "data": [[""], [""], [""]], "corner": "Weeks"}, MC7]),
        N("In this problem we change days to weeks.", "Days to weeks: divide by 7. 56 ÷ 7 = 8.", ["1. Days to weeks: divide.", "2. 56 ÷ 7 = 8."],
          "Frame: “56 days is 8 weeks.”", "Count in 7s to 56 and count the jumps.", "Multiplying 56 × 7. Response: “Days are smaller. Divide.”",
          tell="“Days to weeks: divide by 7.”", tools=[NL(0, 56, 7)]),
        N("In this problem we compare times.", "2 weeks = 14 days, so 15 &gt; 14. 2 years = 24 months, so 20 &lt; 24.",
          ["1. Change to the same unit.", "2. Compare.", "3. Write the sign."], "Frame: “15 days is greater than 2 weeks.”",
          "Write the converted number above.", "Comparing 15 and 2. Response: “Same unit first.”", tell="“Change one side first.”"),
        N("In this problem we test a leap year.", "Leap years are 4 apart. 2032 − 2020 = 12 and 12 ÷ 4 = 3, so yes.",
          ["1. Find the gap: 2032 − 2020 = 12.", "2. Divide by 4: 12 ÷ 4 = 3.", "3. No remainder: yes."], "Frame: “It is a leap year because 12 ÷ 4 = 3.”",
          "Count on in 4s from 2020 on a number line.", "Counting on 1 year at a time. Response: “Jump 4 each time.”",
          tell="“Find the gap, then divide by 4.”", reveals="Uses ÷ 4 to test a year. Skip if overloaded.", tools=[NL(2020, 2032, 1, [(2020, 2024, "+4"), (2024, 2028, "+4"), (2028, 2032, "+4")])]),
        N("In this problem we test Tiny's idea.", "Months have different days. March + April = 61, but July + August = 62: sometimes true.",
          ["1. Pick 2 months next to each other.", "2. Add their days.", "3. Find one pair that makes 61."], "Frame: “It is sometimes true because ___.”",
          "Give the months chart and try 2 pairs.", "Choosing always. Response: “Try July and August.”",
          tell="“Try more than 1 pair of months.”", reveals="Knows months differ in length. Skip if overloaded."),
    ],
    "exit": [
        N("In this problem we convert both ways.", "6 × 7 = 42 days; 60 ÷ 12 = 5 years.", ["Find the fact.", "Multiply or divide."], "Read the question aloud.",
          "Read aloud; no prompting.", "Multiplying 60 × 12. Note it.", reveals="Converts both ways with the facts."),
        N("In this problem we test a leap year.", "24 years is 6 jumps of 4: yes.", ["Find the gap.", "Divide by 4."], "Read the question aloud.",
          "Read aloud.", "Circling No. Note it.", reveals="Tests a year with ÷ 4."),
    ],
})
