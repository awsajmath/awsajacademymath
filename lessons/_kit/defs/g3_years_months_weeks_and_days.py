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
    Wm(big("6 × 7 = {B}"), "42", "6 × 7 = ___", "Multiplication facts", "fluency"),
    Wm(big("450 g + 300 g = {B} g"), "750 g", "450 g + 300 g = ___ g", "Mass", "last week"),
    Wm(wq("Find the perimeter.", rect(6, 3, labels="all")) + big("{B} cm"), "18 cm", "6 + 3 + 6 + 3 = ___", "Perimeter", "last month"),
    calc("54 − 28 =", "26", "Subtract", "last term"),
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
        dict(wide=True, prompt="Write &lt;, &gt; or =.", work=frs("1 week {B} 8 days", "12 months {B} 1 year"), a="<; ="),
        dict(prompt="Jassim's family trip is the third Friday in September. Write the date.", svg=calendar("September", 1, 30, cell=78, ch=48, fs=26),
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
        dict(stars=2, wide=True, prompt="Write &lt;, &gt; or =.", work=frs("15 days {B} 2 weeks", "20 months {B} 2 years"), a=">; <"),
        dict(stars=3, prompt="2020 was a leap year. Is 2032 a leap year? Explain.", work=fr(pick("Yes", "No")) + frs("2032 − 2020 = {B}", "{B} ÷ 4 = {B}"),
             a="Yes. 2032 − 2020 = 12. 12 ÷ 4 = 3, so it is 3 jumps of 4.", multistep=True),
        dict(stars=3, prompt="Asma says: “2 months is the same as 61 days.” Circle your answer. Explain.",
             work=mc(["always true", "sometimes true", "never true"]) + fr("Example: {B} days + {B} days = 61 days"),
             a="b) sometimes true. March + April: 31 + 30 = 61 (July + August is 62)."),
    ],
    exit=[
        dict(prompt="Complete.", work=frs("6 weeks = {B} days", "60 months = {B} years"), a="42; 5"),
        dict(prompt="2016 was a leap year. Is 2040 a leap year? Circle Yes or No.", work=fr(pick("Yes", "No")) + fr("Gap: {B} years"),
             a="Yes. 2040 − 2016 = 24 and 24 ÷ 4 = 6."),
    ],
)
L["student_intro"] = "In this lesson we will change years, months, weeks and days. We use the facts 7 days = 1 week and 12 months = 1 year."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, base 10 blocks for boxes 2 and 4 and grid paper for box 3.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 3 · Step 1 · Years, months, weeks and days"
L["guide_url"] = "https://drive.google.com/file/d/1Ze9g3q8n69dRkRnBvb6XJ0NaVYgyorcr/view"
L["guide"] = guide(
    one="Units of time are linked by facts that never change: “7 days = 1 week, 12 months = 1 year”. Multiply or divide by the fact to convert.",
    dnm="convert by × or ÷ the fact, not by counting one by one. A month is about 4 weeks, never exactly 4 weeks.",
    model="A week strip (rows of 7 days) and the months chart, with the fact written above: 1 week = 7 days.",
    avoid="Hours, minutes and seconds (next lesson); saying “1 month = 4 weeks”.",
    strands=["multiplication facts (fluency)", "mass (last week)", "perimeter (last month)", "subtract (last term)"],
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

_NOTES = {
    "prereq": [
        N("In this problem we say the months in order.", "The months always come in the same order: January, February, March.",
          ["Say the months from January.", "Write the missing one."], "Frame: “After February comes March.”", "Use the months chart.",
          "Writing May. Response: “Say them from January.”", tools=[{"k": "calendar", "mode": "year"}]),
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
          tools=[{"k": "calendar", "month": "September", "start": "Monday", "days": 30, "highlight": [5, 12, 19]}]),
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
        N("In this problem we check a leap year.", "Leap years are 4 apart. 2032 − 2020 = 12 and 12 ÷ 4 = 3, so yes.",
          ["1. Find the gap: 2032 − 2020 = 12.", "2. Divide by 4: 12 ÷ 4 = 3.", "3. No remainder: yes."], "Frame: “It is a leap year because 12 ÷ 4 = 3.”",
          "Count on in 4s from 2020 on a number line.", "Counting on 1 year at a time. Response: “Jump 4 each time.”",
          tell="“Find the gap, then divide by 4.”", reveals="Uses ÷ 4 to test a year. Skip if overloaded.", tools=[NL(2020, 2032, 1, [(2020, 2024, "+4"), (2024, 2028, "+4"), (2028, 2032, "+4")])]),
        N("In this problem we check Asma's idea.", "Months have different days. March + April = 61, but July + August = 62: sometimes true.",
          ["1. Pick 2 months next to each other.", "2. Add their days.", "3. Find one pair that makes 61."], "Frame: “It is sometimes true because ___.”",
          "Give the months chart and try 2 pairs.", "Choosing always. Response: “Try July and August.”",
          tell="“Try more than 1 pair of months.”", reveals="Knows months differ in length. Skip if overloaded."),
    ],
    "exit": [
        N("In this problem we convert both ways.", "6 × 7 = 42 days; 60 ÷ 12 = 5 years.", ["Find the fact.", "Multiply or divide."], "Read the question aloud.",
          "Read aloud; no prompting.", "Multiplying 60 × 12. Note it.", reveals="Converts both ways with the facts."),
        N("In this problem we check a leap year.", "24 years is 6 jumps of 4: yes.", ["Find the gap.", "Divide by 4."], "Read the question aloud.",
          "Read aloud.", "Circling No. Note it.", reveals="Tests a year with ÷ 4."),
    ],
}

# 26 Nov: tools pre-loaded for every problem and a visual / concrete support card on every problem.
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
CONV = lambda pair, rows: {"k": "convert", "pair": pair, "rows": rows}
YEAR = {"k": "calendar", "mode": "year"}
J7 = lambda n: NL(0, 7 * n, 7, [(7 * i, 7 * i + 7, "+7") for i in range(n)])
LEAP = lambda a, b: NL(a, b, 4, [(y, y + 4, "+4") for y in range(a, b, 4)])
_NOTES["ido"][0]["tools"] = [CONV("wk-d", [1, 2, 3]), J7(3)]
_NOTES["ido"][1]["tools"] = [{"k": "convert", "from": "years", "to": "months", "factor": 12, "rows": [1, 2]}, MC12]
_NOTES["wedo"][0]["tools"] = [CONV("wk-d", [1]), {"k": "compare", "a": 7, "b": 8}]
_NOTES["wedo"][2]["tools"] = [YEAR]
_NOTES["wedo"][3]["tools"] = [J7(2), NL(0, 20, 1, [(0, 14, "2 weeks"), (14, 17, "+3")])]
_NOTES["youdo"][0]["tools"] = [CONV("wk-d", [5]), MC7]
_NOTES["youdo"][1]["tools"].append(YEAR)
_NOTES["youdo"][2]["tools"] = [{"k": "calendar", "month": "July", "start": "Sunday", "days": 31}, CONV("wk-d", [4])]
_NOTES["youdo"][3]["tools"] = [CONV("wk-d", [2, 4, 6]), MC7]
_NOTES["youdo"][4]["tools"] = [J7(8), {"k": "barmodel", "mode": "group", "total": 56, "each": 7, "groups": "?", "answer": 8}]
_NOTES["youdo"][5]["tools"] = [CONV("wk-d", [2]), {"k": "compare", "a": 15, "b": 14}, {"k": "compare", "a": 20, "b": 24}]
_NOTES["youdo"][7]["tools"] = [YEAR]
_NOTES["exit"][0]["tools"] = [CONV("wk-d", [6]), {"k": "barmodel", "mode": "group", "total": 60, "each": 12, "groups": "?", "answer": 5}]
_NOTES["exit"][1]["tools"] = [LEAP(2016, 2040)]
_NOTES["ido"][2]["tools"] = [LEAP(2020, 2032)]
_NOTES["youdo"][6]["tools"] = [LEAP(2020, 2032)]
_SUP = {
    "prereq": [
        S(["Hold 12 month cards. Put them in order from January.", "Find the gap after February."], ["Look at the months chart.", "Point and say each month."],
          "“The months always come in the same order.”", "Sing or chant the months.", [YEAR]),
        S(["Touch each day on a week strip and say its name.", "Count: 7."], ["Look at 1 row of a calendar: 7 days."], "“1 week is always 7 days.”", "Count the school days and the weekend days: 5 + 2.", [NL(0, 7)]),
        S(["Make 4 rows of 7 counters (4 weeks).", "Count in 7s: 7, 14, 21, 28."], ["Draw 4 rows of 7 squares."], "“7 × 4 is 4 groups of 7.”", "Double 7 × 2 = 14.", [MC7]),
    ],
    "ido": [
        S(["Lay out 3 week strips (3 rows of 7).", "Count in 7s: 7, 14, 21."], ["Shade 3 rows of a calendar.", "Write 7 at the end of each row and add."],
          "“Weeks to days: each week is 7 days, so multiply by 7.”", "Count in 7s on a number line.", [J7(3)]),
        S(["Lay out the 12 month cards 2 times.", "Count all the cards: 24."], ["Draw 2 bars of 12 months."], "“1 year is 12 months, so 2 years is 2 groups of 12.”", "12 + 12.", [MC12]),
        S(["Count on 4 on fingers from 2020: 2021, 2022, 2023, 2024."], ["Draw a number line in 4s from 2020.", "Mark 2024."], "“Leap years come every 4 years.”", "Say the next leap year after 2024: 2028.", [LEAP(2020, 2032)]),
    ],
    "wedo": [
        S(["Make 1 week strip (7 squares) and a strip of 8 days.", "Which is longer? 8 days."], ["Write 7 days above 1 week.", "Compare 7 and 8."],
          "“Change to the same unit, then compare.”", "12 months and 1 year: same length, so =.", [CONV("wk-d", [1]), {"k": "compare", "a": 7, "b": 8}]),
        S(["Put a finger on Fri at the top of the calendar.", "Move down: 1st Friday 5, 2nd 12, 3rd 19."], ["Ring every Friday.", "Number them 1, 2, 3."],
          "“The Fridays are in 1 column. The third one down is the third Friday.”", "Say first, second, third as you move.", [{"k": "calendar", "month": "September", "start": "Monday", "days": 30, "highlight": [5, 12, 19]}]),
        S(["Make a fist. Say the months on the knuckles and the gaps.", "Knuckle months have 31 days: May and July."], ["Use the months chart. Ring each month with 31."],
          "“Check each month. More than 1 can be right.”", "Do April first: 30 days.", [YEAR]),
        S(["Lay out 2 week strips: 14 days.", "Add 3 more days: 17."], ["Draw 2 rows of 7 squares and 3 more squares.", "Count all: 17."], "“Change the weeks to days, then add the days.”",
          "Step 1, check, then step 2.", [J7(2)]),
    ],
    "youdo": [
        S(["Lay out 5 week strips.", "Count in 7s: 35."], ["Count the 5 rows in 7s."], "“5 weeks is 5 groups of 7.”", "Use 5 × 7 = 35 from the 5s.", [J7(5)]),
        S(["Use the knuckles: March is a knuckle (31), November is a gap (30)."], ["Find March and November in the months chart."], "“Each month has its own number of days.”",
          "Say the rhyme: 30 days has September ...", [YEAR]),
        S(["Lay 4 week strips on a month of a calendar: 28 days.", "July has 31 days: 3 days are left over."], ["Shade 4 rows of a 31-day calendar. Count the days not shaded."],
          "“4 weeks is 28 days. Most months are longer, so a month is about 4 weeks.”", "Try February: the only month that can be exactly 4 weeks.", [{"k": "calendar", "month": "July", "start": "Sunday", "days": 31}]),
        S(["Lay out 2, then 4, then 6 week strips.", "Count each in 7s."], ["Write 7 × 2, 7 × 4, 7 × 6 next to the rows."], "“Each row multiplies by 7.”", "6 weeks is 4 weeks and 2 weeks: 28 + 14.", [CONV("wk-d", [2, 4, 6])]),
        S(["Take 56 counters. Make groups of 7.", "Count the groups: 8."], ["Draw a number line in 7s to 56.", "Count the jumps: 8."], "“Days to weeks: how many groups of 7? Divide by 7.”",
          "Use 7 × 8 = 56 from the chart.", [J7(8)]),
        S(["Make 15 days and 2 weeks (14 days) with cubes.", "Compare the towers."], ["Write 14 above 2 weeks and 24 above 2 years.", "Compare."], "“Change to the same unit first.”",
          "Do 1 comparison at a time.", [{"k": "compare", "a": 15, "b": 14}, {"k": "compare", "a": 20, "b": 24}]),
        S(["Count on in 4s from 2020 on a number line: 2024, 2028, 2032."], ["Draw jumps of 4 from 2020 to 2032.", "Count the jumps: 3."], "“If you land on 2032 with jumps of 4, it is a leap year.”",
          "12 ÷ 4 = 3: 3 jumps.", [LEAP(2020, 2032)]),
        S(["Use month cards with their days.", "Add 2 months next to each other: March + April = 61, July + August = 62."], ["Write the days of 3 pairs. Ring a pair that makes 61."],
          "“Some pairs make 61, some do not: sometimes true.”", "Try a pair with February: 59 or 60.", [YEAR]),
    ],
    "exit": [
        S(["Lay out 6 week strips.", "Share 60 month cards into groups of 12."], ["Count in 7s 6 times. Count in 12s to 60."], "“Multiply or divide by the fact.”",
          "Exit ticket: support only after the student tries alone.", [CONV("wk-d", [6])]),
        S(["Count on in 4s from 2016."], ["Draw jumps of 4 from 2016 to 2040."], "“Leap years are 4 apart.”", "Exit ticket: support only after the student tries alone.", [LEAP(2016, 2040)]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
attach(L, _NOTES)

L["warm4_guides"] = [
    gd(intro="In this box we multiply 6 by 7.", steps=["Read 6 × 7.", "5 × 7 = 35, 1 more 7: 42.", "Write 42."], point="6 × 7 is 6 groups of 7.", ell="Frame: “6 × 7 = ___.”",
       tier2="Give a multiplication chart, 7s column.", watch="Writing 13 (6 + 7). Response: “6 groups of 7.”", tools=[{"k": "multchart", "col": 7, "hit": [6, 7]}],
       support=S(["Make 6 rows of 7 counters.", "Count 5 rows: 35. 1 more row: 42."], ["Draw 6 rows of 7 dots."], "“5 sevens and 1 more seven.”", "Count in 7s.",
                 [{"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}])),
    gd(intro="In this box we add 2 masses.", steps=["Add the hundreds: 400 + 300 = 700.", "Add the 50: 750.", "Write 750 g."], point="Add masses like numbers; the unit g stays the same.",
       ell="Frame: “450 g + 300 g = ___ g.”", tier2="Give base 10 blocks.", watch="Writing 480 (adding 3 tens). Response: “300 is 3 hundreds.”",
       tools=[{"k": "scale", "mode": "dial", "value": 750, "max": 1000, "step": 100, "minor": 2, "unit": "g"}, {"k": "numberline", "from": 400, "to": 800, "step": 50, "labels": "all", "marks": [450], "jumps": [[450, 750, "+300"]]}],
       support=S(["Make 450 with 4 flats and 5 rods. Add 3 flats.", "Count: 7 flats and 5 rods = 750."], ["Jump + 300 from 450 on a number line."], "“Add the hundreds: 4 + 3 = 7 hundreds.”",
                 "Do 400 + 300 first.", [{"k": "scale", "mode": "dial", "value": 750, "max": 1000, "step": 100, "minor": 2, "unit": "g"}])),
    gd(intro="In this box we find the perimeter of a rectangle.", steps=["Write the length on all 4 sides: 6, 3, 6, 3.", "Add: 6 + 3 + 6 + 3 = 18.", "Write 18 cm."],
       point="Perimeter is the distance all the way around: add every side.", ell="Frame: “The perimeter is ___ cm.”", tier2="Give grid paper to draw the rectangle.",
       watch="Writing 9 (2 sides) or 18 squares as area. Response: “All 4 sides.”", tools=[{"k": "areatiles", "w": 6, "h": 3}, {"k": "grid", "cols": 8, "rows": 5}],
       support=S(["Lay strips of 6, 3, 6 and 3 squares around the rectangle.", "Count all the edge units: 18."], ["Draw the rectangle on grid paper. Count the edge units."],
                 "“Go all the way around.”", "Double 6 + 3: 9 + 9.", [{"k": "areatiles", "w": 6, "h": 3}])),
    gd(intro="In this box we subtract 28 from 54.", steps=["Ones: 4 − 8? Exchange 1 ten for 10 ones.", "14 − 8 = 6.", "4 tens − 2 tens = 2 tens: 26."],
       point="We exchange 1 ten for 10 ones when there are not enough ones.", ell="Frame: “54 − 28 = ___.”", tier2="Give base 10 blocks to make 54.",
       watch="Writing 34 (8 − 4). Response: “Top number first: 4 − 8. Exchange.”",
       tools=[{"k": "column", "op": "-", "a": 54, "b": 28}, {"k": "numberline", "from": 20, "to": 55, "step": 5, "marks": [54], "jumps": [[54, 34, "−20"], [34, 26, "−8"]]}],
       support=S(["Make 54 with 5 rods and 4 cubes.", "Exchange 1 rod for 10 cubes.", "Take away 2 rods and 8 cubes: 26."], ["Jump back 20 from 54, then 8."],
                 "“Not enough ones: exchange a ten.”", "Do 54 − 20 first.", [{"k": "bundles", "tens": 5, "ones": 4}])),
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
        [{"k": "scale", "mode": "dial", "value": 750, "max": 1000, "step": 100, "minor": 2, "unit": "g"}, {"k": "numberline", "from": 0, "to": 1000, "step": 50, "labels": [0, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000], "marks": [{"at": 750, "show": "?", "answer": 750}], "label": "g"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [450, 300], "answer": 750}],
        [{"k": "areatiles", "cols": 8, "rows": 5}, {"k": "grid", "cols": 8, "rows": 5}, {"k": "array", "rows": 5, "cols": 8, "showTotal": True}],
        [{"k": "base10", "a": 54, "b": 28, "op": "-", "cols": ["T", "O"]}, {"k": "column", "op": "-", "a": 54, "b": 28}, {"k": "numberline", "from": 20, "to": 55, "step": 5, "marks": [54], "jumps": [[54, 34, "−20"], [34, 26, "−8"]]}],
    ],
    "prereq": [
        [{"k": "calendar", "mode": "year"}, {"k": "seqcards", "set": "months", "ring": True, "hide": ["March"]}],
        [{"k": "calendar", "month": "February", "start": "Sunday", "days": 28, "from": 1, "to": 7}, {"k": "seqcards", "set": "days", "count": True}, {"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": "all"}],
        [{"k": "multchart", "col": 7}, {"k": "countingstick", "step": 7}, {"k": "hundred", "end": 100, "multiples": 7}],
    ],
    "ido": [
        [{"k": "convert", "pair": "wk-d", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "weeks"}, "bottom": {"from": 0, "to": 21, "step": 7, "label": "days"}}, {"k": "countingstick", "step": 7}],
        [{"k": "convert", "from": "years", "to": "months", "factor": 12, "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "years"}, "bottom": {"from": 0, "to": 36, "step": 12, "label": "months"}}, {"k": "countingstick", "step": 12}],
        [{"k": "numberline", "from": 2020, "to": 2032, "step": 4, "labels": "all", "jumps": [[2020, 2024, "+4"], [2024, 2028, "+4"], [2028, 2032, "+4"]]}, {"k": "countingstick", "step": 4}, {"k": "barmodel", "mode": "partwhole", "whole": 2032, "parts": [2020, "?"], "answer": 12}],
    ],
    "wedo": [
        [{"k": "convert", "pair": "wk-d", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "weeks"}, "bottom": {"from": 0, "to": 21, "step": 7, "label": "days"}}, {"k": "numberline", "from": 7, "to": 8, "step": 1, "labels": "ends", "marks": [7, 8]}],
        [{"k": "calendar", "month": "September", "start": "Monday", "days": 30, "highlight": [5, 12, 19]}, {"k": "numberline", "from": 5, "to": 19, "step": 1, "labels": [5, 12, 19], "jumps": [[5, 12, "+7"], [12, 19, "+7"]]}, {"k": "countingstick", "step": 7}],
        [{"k": "calendar", "mode": "year"}, {"k": "seqcards", "set": "months", "ring": True, "hide": ["May", "July"]}],
        [{"k": "numberline", "from": 0, "to": 14, "step": 7, "labels": "all", "jumps": [[0, 7, "+7"], [7, 14, "+7"]]}, {"k": "countingstick", "step": 7}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 7], "answer": 14}],
    ],
    "youdo": [
        [{"k": "convert", "pair": "wk-d", "rows": [5]}, {"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "weeks"}, "bottom": {"from": 0, "to": 35, "step": 7, "label": "days"}}, {"k": "countingstick", "step": 7}],
        [{"k": "datatable", "cols": ["Days"], "rows": ["January", "March", "June", "November"], "data": [[31], [""], [30], [""]], "corner": "Month"}, {"k": "calendar", "mode": "year"}, {"k": "seqcards", "set": "months", "ring": True}],
        [{"k": "calendar", "month": "July", "start": "Sunday", "days": 31}, {"k": "convert", "pair": "wk-d", "rows": [4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "weeks"}, "bottom": {"from": 0, "to": 28, "step": 7, "label": "days"}}],
        [{"k": "convert", "pair": "wk-d", "rows": [2, 4, 6]}, {"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "weeks"}, "bottom": {"from": 0, "to": 42, "step": 7, "label": "days"}}, {"k": "countingstick", "step": 7}],
        [{"k": "numberline", "from": 0, "to": 56, "step": 7, "labels": "all", "jumps": [[0, 7, "+7"], [7, 14, "+7"], [14, 21, "+7"], [21, 28, "+7"], [28, 35, "+7"], [35, 42, "+7"], [42, 49, "+7"], [49, 56, "+7"]]}, {"k": "countingstick", "step": 7}, {"k": "hundred", "end": 100, "multiples": 7}],
        [{"k": "convert", "pair": "wk-d", "rows": [2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "weeks"}, "bottom": {"from": 0, "to": 21, "step": 7, "label": "days"}}, {"k": "numberline", "from": 14, "to": 15, "step": 1, "labels": "ends", "marks": [15, 14]}],
        [{"k": "numberline", "from": 2020, "to": 2032, "step": 4, "labels": "all", "jumps": [[2020, 2024, "+4"], [2024, 2028, "+4"], [2028, 2032, "+4"]]}, {"k": "countingstick", "step": 4}, {"k": "barmodel", "mode": "partwhole", "whole": 2032, "parts": [2020, "?"], "answer": 12}],
        [{"k": "calendar", "mode": "year"}, {"k": "seqcards", "set": "months", "ring": True, "hide": ["March", "April"]}],
    ],
    "exit": [
        [{"k": "convert", "pair": "wk-d", "rows": [6]}, {"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "weeks"}, "bottom": {"from": 0, "to": 42, "step": 7, "label": "days"}}, {"k": "array", "rows": 5, "cols": 12, "showTotal": True}],
        [{"k": "numberline", "from": 2016, "to": 2040, "step": 4, "labels": "all", "jumps": [[2016, 2020, "+4"], [2020, 2024, "+4"], [2024, 2028, "+4"], [2028, 2032, "+4"], [2032, 2036, "+4"], [2036, 2040, "+4"]]}, {"k": "countingstick", "step": 4}, {"k": "barmodel", "mode": "partwhole", "whole": 2040, "parts": [2016, "?"], "answer": 24}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}, {"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 450}, {"k": "numberline", "from": 400, "to": 800, "step": 50, "labels": "all", "marks": [450], "jumps": [[450, 750, "+300"]]}),
        ({"k": "areatiles", "w": 6, "h": 3}, {"k": "grid", "cols": 8, "rows": 5}),
        ({"k": "base10", "a": 54, "b": 28, "op": "-", "cols": ["T", "O"]}, {"k": "column", "op": "-", "a": 54, "b": 28}),
    ],
    "prereq": [
        ({"k": "calendar", "mode": "year"}, {"k": "seqcards", "set": "months", "ring": True, "hide": ["March"]}),
        ({"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": "all", "jumps": []}, {"k": "calendar", "month": "February", "start": "Sunday", "days": 28, "from": 1, "to": 7}),
        ({"k": "multchart", "col": 7}, {"k": "countingstick", "step": 7}),
    ],
    "ido": [
        ({"k": "numberline", "from": 0, "to": 21, "step": 7, "labels": "all", "jumps": [[0, 7, "+7"], [7, 14, "+7"], [14, 21, "+7"]]}, {"k": "convert", "pair": "wk-d", "rows": [1, 2, 3]}),
        ({"k": "multchart", "col": 12}, {"k": "convert", "from": "years", "to": "months", "factor": 12, "rows": [1, 2]}),
        ({"k": "numberline", "from": 2020, "to": 2032, "step": 4, "labels": "all", "jumps": [[2020, 2024, "+4"], [2024, 2028, "+4"], [2028, 2032, "+4"]]}, {"k": "numberline", "from": 2020, "to": 2032, "step": 4, "labels": "all", "jumps": [[2020, 2024, "+4"], [2024, 2028, "+4"], [2028, 2032, "+4"]]}),
    ],
    "wedo": [
        ({"k": "convert", "pair": "wk-d", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "weeks"}, "bottom": {"from": 0, "to": 21, "step": 7, "label": "days"}}),
        ({"k": "calendar", "month": "September", "start": "Monday", "days": 30, "highlight": [5, 12, 19]}, {"k": "numberline", "from": 5, "to": 19, "step": 1, "labels": [5, 12, 19], "jumps": [[5, 12, "+7"], [12, 19, "+7"]]}),
        ({"k": "calendar", "mode": "year"}, {"k": "seqcards", "set": "months", "ring": True, "hide": ["May", "July"]}),
        ({"k": "numberline", "from": 0, "to": 14, "step": 7, "labels": "all", "jumps": [[0, 7, "+7"], [7, 14, "+7"]]}, {"k": "countingstick", "step": 7}),
    ],
    "youdo": [
        ({"k": "numberline", "from": 0, "to": 35, "step": 7, "labels": "all", "jumps": [[0, 7, "+7"], [7, 14, "+7"], [14, 21, "+7"], [21, 28, "+7"], [28, 35, "+7"]]}, {"k": "convert", "pair": "wk-d", "rows": [5]}),
        ({"k": "calendar", "mode": "year"}, {"k": "datatable", "cols": ["Days"], "rows": ["January", "March", "June", "November"], "data": [[31], [""], [30], [""]], "corner": "Month"}),
        ({"k": "calendar", "month": "July", "start": "Sunday", "days": 31}, {"k": "convert", "pair": "wk-d", "rows": [4]}),
        ({"k": "convert", "pair": "wk-d", "rows": [2, 4, 6]}, {"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "weeks"}, "bottom": {"from": 0, "to": 42, "step": 7, "label": "days"}}),
        ({"k": "equalgroups", "groups": "?", "each": 7, "total": 56, "answer": 8}, {"k": "numberline", "from": 0, "to": 56, "step": 7, "labels": "all", "jumps": [[0, 7, "+7"], [7, 14, "+7"], [14, 21, "+7"], [21, 28, "+7"], [28, 35, "+7"], [35, 42, "+7"], [42, 49, "+7"], [49, 56, "+7"]]}),
        ({"k": "compare", "a": 15, "b": 14}, {"k": "convert", "pair": "wk-d", "rows": [2]}),
        ({"k": "numberline", "from": 2020, "to": 2032, "step": 4, "labels": "all", "jumps": [[2020, 2024, "+4"], [2024, 2028, "+4"], [2028, 2032, "+4"]]}, {"k": "countingstick", "step": 4}),
        ({"k": "calendar", "mode": "year"}, {"k": "seqcards", "set": "months", "ring": True, "hide": ["March", "April"]}),
    ],
    "exit": [
        ({"k": "sharemat", "total": 60, "each": 12, "mode": "group", "answer": 5}, {"k": "convert", "pair": "wk-d", "rows": [6]}),
        ({"k": "numberline", "from": 2016, "to": 2040, "step": 4, "labels": "all", "jumps": [[2016, 2020, "+4"], [2020, 2024, "+4"], [2024, 2028, "+4"], [2028, 2032, "+4"], [2032, 2036, "+4"], [2036, 2040, "+4"]]}, {"k": "countingstick", "step": 4}),
    ],
})
