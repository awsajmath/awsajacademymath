"""Grade 2 · Years, months and days.
Sources: WRM Y3 Summer Block 3 (Time) Step 6 teaching slides, worksheet, answers, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). 7 days in a week (× 7 gives the days in some weeks), 12 months in a year, 365 days in a year
(366 in a leap year, every 4 years, when February has 29 days), the days in each month from a months chart, reading a
month calendar, and comparing weeks and days by changing them to days first. No adding or subtracting durations
(later). Simplified for Grade 2 (SPED / ELL). CCSS 2.MD.C.7 as listed on the site. Test formats practised: 4-option
multiple choice, "circle all", True / False, &lt; &gt; =, "Explain why". Pictures are our own. Year build yb47."""
from defs._yb47 import (N, attach, finish_warm, guide, gd, big, fr, frs, choices, TF, wq, Wm, calc, mc,
                        calendar, months_chart, weeks, clock)

CV = lambda rows: {"k": "convert", "pair": "wk-d", "rows": rows}
GR = {"k": "grid", "cols": 10, "rows": 6}
JUNE = dict(name="June", start=2, ndays=30)

WARM4 = [
    calc("4 × 10 =", "40", "Multiply", "fluency"),
    Wm(wq("Write the time.", clock(10, 40, r=96), "{B}"), "10:40", "What time does the clock show?", "Time", "last week"),
    dict(q='<p class="big">72 − 35</p>', a="37", slide="72 − 35 = ___ (column method)", strand="Subtract 2-digit numbers",
         when="last term", calc=True),
    Wm(wq("Complete.", None, "1/2 of 8 = {B}"), "4", "1/2 of 8 = ___", "Fractions", "last month"),
]

L = dict(
    id="G2_Years_months_and_days", warm_h=30, check_h=46,
    tools=["calendar", "convert", "multchart", "numberline"],
    grade="Grade 2",
    title="Years, months and days",
    ican="I can use days, weeks, months and years.",
    ccss="2.MD.C.7",
    wrm="WRM Year 3 · Summer Block 3 · Step 6",
    prereq=[
        dict(q=wq("Write the day after Monday.", None, None) + fr("{B}"), a="Tuesday", slide="Which day comes after Monday?"),
        dict(q=wq("Write the month before January.", None, None) + fr("{B}"), a="December", slide="Which month comes before January?"),
        calc("2 × 7 =", "14", "Multiply", "check"),
    ],
    intro=dict(
        vocab=[("month", "1 of the 12 parts of a year"), ("year", "12 months, or 365 days"),
               ("leap year", "a year with 366 days: February has 29 days")],
        svg=months_chart(),
        rule="1 week = 7 days. 1 year = 12 months = 365 days. A leap year has 366 days.",
        stem="There are 7 days in a week, so 7 × ___ = ___ days in ___ weeks.",
    ),
    ido=[
        dict(prompt="Find the days in 2 weeks.", svg=weeks(2), work=big("2 × 7 = {B}"), a="14 days",
             notes="1 row is 1 week: 7 days. 2 rows: 2 × 7 = 14 days."),
        dict(prompt="Use the chart. Write the days in April.", wide=True, svg=months_chart(), work=fr("April has {B} days."), a="30",
             notes="Find April in the chart. It has 30 days."),
        dict(prompt="Is 1 month the same as 4 weeks? Circle Yes or No.", svg=None,
             work=fr("4 weeks = {B} days") + fr("March has {B} days.") + choices(["Yes", "No"]), a="28; 31; No",
             notes="4 × 7 = 28. March has 31 days, so 1 month is not always 4 weeks. Only February can be 4 weeks."),
    ],
    wedo=[
        dict(prompt="Find the days in 3 weeks.", svg=weeks(3), work=big("3 × 7 = {B}"), a="21 days"),
        dict(prompt="Use the calendar. Count the Mondays in June.", wide=True, svg=calendar(**JUNE, shade_col=1), work=fr("{B} Mondays"), a="4"),
        dict(prompt="Compare 2 weeks and 14 days. Write &lt;, &gt; or =.", wide=True, svg=None, work=fr("2 weeks {B} 14 days"), a="="),
        dict(prompt="A leap year has 366 days. Circle True or False.", svg=None, work=TF, a="True"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the months in 1 year.", svg=None, work=fr("{B} months"), a="12"),
        dict(stars=1, prompt="Write the month after June.", svg=None, work=fr("{B}"), a="July"),
        dict(stars=1, prompt="Find the days in 4 weeks.", svg=weeks(4), work=big("4 × 7 = {B}"), a="28 days"),
        dict(stars=2, prompt="Circle all the months with 30 days.", svg=None, work=choices(["April", "May", "June", "July"]),
             a="April and June"),
        dict(stars=2, prompt="Use the calendar. Write the day for June 15.", wide=True, svg=calendar(**JUNE, ring=(15,)), work=fr("June 15 is a {B}."),
             a="Tuesday"),
        dict(stars=2, prompt="Circle the days in February in a leap year.", svg=None, work=mc(["28", "29", "30", "31"]), a="b) 29"),
        dict(stars=3, prompt="Change 5 weeks to days. Then circle.", svg=None, multistep=True,
             work=fr("{B} days") + choices(["more than 30 days", "less than 30 days"]), a="35 days; more than 30 days"),
        dict(stars=3, prompt="Tiny says: “Every month has 4 weeks.” Explain why Tiny is wrong.", svg=None,
             work=fr("4 weeks = {B} days.") + fr("January has {B} days."), a="28; 31"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", svg=None, work=fr("A year has {B} days.") + fr("A leap year has {B} days."), a="365; 366"),
        dict(wide=True, prompt="Write &lt;, &gt; or =.", svg=None, work=fr("5 weeks {B} 1 month"), a="> (5 weeks = 35 days, more than any month)"),
    ],
)
L["student_intro"] = "In this lesson we will learn the days in a week, the months in a year and the days in each month."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a clock for box 2, grid paper for box 3 and 8 counters for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 3 · Step 6 · Years, months and days"
L["guide_url"] = "https://drive.google.com/file/d/1bC8zIhm3s0nzP3vsRJThL3XjTWNuN68E/view"
L["guide"] = guide(
    one="A week has 7 days, a year has 12 months and 365 days (366 in a leap year), and each month has its own number of days: “There are 7 days in a week, so 7 × ___ = ___ days.”",
    dnm="a month is not exactly 4 weeks: 4 weeks is 28 days, only February. To compare weeks and days, change the weeks to days first.",
    model="A months chart (days in each month) and a real calendar; rows of 7 squares for weeks.",
    avoid="Adding or subtracting durations (later); saying every month has 30 days; saying all months change in a leap year.",
    strands=["multiply (fluency)", "time (last week)", "subtract 2-digit numbers (last term)", "fractions (last month)"],
    checks=["Says the day after Monday.", "Says the month before January.", "2 × 7 = 14."],
    gate="if the order of the months is not secure, stay here: order 12 month cards and say them aloud first.",
    vocab=[("month", "1 of the 12 parts of a year"), ("year", "12 months, or 365 days"),
           ("leap year", "a year with 366 days: February has 29 days")],
    words=["“How many days in a week? How many months in a year?”", "“How many days does February have? When does it have 29?”",
           "“Is 1 month the same as 4 weeks? How do you know?”"],
    routine="Read it, find it on the chart or calendar, say the fact, write it.",
    route=["Recap: 7 days in a week, 12 months in a year, the month order.", "Weeks to days: rows of 7, so × 7.",
           "Days in each month from the chart (or the rhyme “30 days has September”).", "Leap year: 366 days, February 29, every 4 years.",
           "Test it: is 1 month 4 weeks? 4 × 7 = 28: only February.", "Read a calendar, then compare by changing weeks to days."],
    ido_watch=["<b>Says every month has 30 days:</b> “Check the chart: which months have 31?”",
               "<b>Says 1 month = 4 weeks:</b> “4 × 7 = 28. How many days does March have?”"],
    talk="Partner A finds the fact on the chart or calendar, partner B says it in a full sentence. Swap.",
    wedo_watch=["<b>Counts every square, not the Mondays:</b> “Find the Mon column. Count down.”",
                "<b>Compares 2 and 14:</b> “Change the weeks to days first: 2 × 7.”"],
    stuck="Give the months chart and the weeks rows. Forced choice: “28 or 29?” before “How do you know?”",
    indep="Check every student's first ★ problem within 2 minutes. Months chart on every desk. Read each question aloud.",
    skip="Protect: 7 days a week, 12 months a year, 365 and 366, days per month. Leave the compare and Explain items until the facts are secure.",
    exits=["365 and 366: knows the year facts.", "5 weeks > 1 month: changes weeks to days (35) to compare."],
    show="Show the months chart. “Which months have 30 days? Which has 28 or 29? Prove it on the chart.”",
    stems="“There are 7 days in a week, so 7 × ___ = ___ days.” “There are 12 months in a year.” “The month after ___ is ___.”",
    support="A months chart, a real calendar, month cards, rows of 7 squares for weeks.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: month, year, leap year.",
                      point="A year is 12 months; the months are not all the same length, so a year has 365 days, and 1 more (366) in a leap year.",
                      ell="Point to each month on the chart and say it; students echo. Hold up 12 fingers for 12 months.",
                      student="“There are 12 months in a year.” Rehearse: choral, partner, on your own.",
                      tier2="Students put 12 month cards in order, then find February on the chart.",
                      watch="Students who think all months change in a leap year. Response: “Only February: 28, then 29.”")

attach(L, {
    "prereq": [
        N("In this problem we say the days in order.", "The days come in the same order every week: Monday, then Tuesday.", ["Say the days from Sunday.", "Stop after Monday.", "Write Tuesday."],
          "Frame: “The day after Monday is Tuesday.”", "Give 7 day cards in order.", "Writing Sunday. Response: “After means next.”"),
        N("In this problem we say the months in order.", "The year ends with December, then January starts again.", ["Say the months.", "The month before January is the last one.", "Write December."],
          "Frame: “The month before January is December.”", "Give 12 month cards in a circle.", "Writing February. Response: “Before means the one in front.”"),
        N("In this problem we multiply by 7.", "2 weeks is 2 sevens: 7 + 7 = 14.", ["Count 7, 14.", "Write 14."], "Frame: “2 times 7 is 14.”",
          "Count on a number line in 7s.", "Writing 9 (2 + 7). Response: “2 groups of 7.”", tools=[{"k": "numberline", "from": 0, "to": 21, "step": 7}]),
    ],
    "ido": [
        N("In this problem we change weeks to days.", "Each row is 1 week of 7 days, so 2 rows are 2 × 7 = 14 days.", ["Count the rows: 2 weeks.", "Each row has 7 days.", "2 × 7 = 14."],
          "Frame: “There are 7 days in a week, so 7 × 2 = 14 days in 2 weeks.”", "Touch each square and count.", "Writing 9. Response: “Count the squares in 2 rows.”",
          say="“How many days are in 1 week? In 2 weeks?”", tools=[CV([1, 2, 3])]),
        N("In this problem we read the months chart.", "Each month has its own number of days; April has 30.", ["Find April.", "Read the days.", "Write 30."],
          "Frame: “April has 30 days.”", "Point to April with a finger.", "Writing 31. Response: “Read the number in the April box.”", tools=[{"k": "calendar", "mode": "year"}]),
        N("In this problem we test an idea.", "4 weeks is 28 days; March has 31 days, so a month is longer than 4 weeks.", ["4 × 7 = 28.", "Find March: 31.", "28 is not 31: No."],
          "Frame: “4 weeks is 28 days. March has 31 days.”", "Lay 4 rows of 7 on March in a calendar.", "Circling Yes. Response: “Is 28 the same as 31?”",
          student="“Only February can be 4 weeks.”", tools=[CV([4])]),
    ],
    "wedo": [
        N("In this problem we change 3 weeks to days.", "3 rows of 7: 3 × 7 = 21 days.", ["3 weeks.", "3 × 7.", "Write 21."],
          "Frame: “7 × 3 = 21 days in 3 weeks.”", "Count in 7s: 7, 14, 21.", "Writing 10 (3 + 7). Response: “3 groups of 7.”", tools=[CV([1, 2, 3])]),
        N("In this problem we read a calendar.", "Each column is a day of the week; the Mon column shows every Monday.", ["Find the Mon column.", "Count down: 7, 14, 21, 28.", "Write 4."],
          "Frame: “June has 4 Mondays.”", "Slide a finger down the yellow column.", "Counting all the dates. Response: “Only the Mon column.”", tools=[{"k": "calendar", "month": "June", "start": "Tuesday", "days": 30}]),
        N("In this problem we compare weeks and days.", "Change weeks to days: 2 × 7 = 14, so 2 weeks = 14 days.", ["Change 2 weeks to days.", "Compare 14 and 14.", "Write =."],
          "Frame: “2 weeks is 14 days, so they are equal.”", "Use rows of 7 squares.", "Writing < (2 < 14). Response: “Change the weeks to days first.”", tools=[CV([2])]),
        N("In this problem we check a leap year fact.", "A leap year has 1 extra day, February 29, so 366 days.", ["A year: 365 days.", "A leap year: 1 more.", "Circle True."],
          "Frame: “A leap year has 366 days.”", "Show February with 29 days.", "Circling False. Response: “Which day is extra?”"),
    ],
    "youdo": [
        N("In this problem we count the months.", "12 months make 1 year.", ["Count the months on the chart.", "Write 12."],
          "Frame: “There are 12 months in a year.”", "Count month cards.", "Writing 365. Response: “Months, not days.”", tell="“Months, not days.”"),
        N("In this problem we say the months in order.", "July comes after June.", ["Say the months.", "Stop after June.", "Write July."],
          "Frame: “The month after June is July.”", "Give month cards.", "Writing May. Response: “After means next.”", tell="“After means next.”"),
        N("In this problem we change 4 weeks to days.", "4 rows of 7: 4 × 7 = 28 days.", ["4 weeks.", "4 × 7.", "Write 28."],
          "Frame: “7 × 4 = 28 days in 4 weeks.”", "Count in 7s.", "Writing 11. Response: “4 groups of 7.”", tell="“Count in 7s.”", tools=[CV([4])]),
        N("In this problem we circle all that fit.", "April and June have 30 days; May and July have 31.", ["Find each month on the chart.", "Read the days.", "Circle the 30s."],
          "Frame: “April has 30 days.”", "Tick each month on the chart.", "Circling one only. Response: “Circle all that fit.”", tell="“There can be more than 1 answer.”"),
        N("In this problem we read a calendar.", "15 is in the Tue column, so June 15 is a Tuesday.", ["Find 15.", "Go up to the day name.", "Write Tuesday."],
          "Frame: “June 15 is a Tuesday.”", "Slide a finger up from 15.", "Writing Monday. Response: “Go straight up.”", tell="“Go straight up to the day.”", tools=[{"k": "calendar", "month": "June", "start": "Tuesday", "days": 30, "highlight": [15]}]),
        N("In this problem we use leap years.", "In a leap year February has 1 extra day: 28 + 1 = 29.", ["February has 28 days.", "Leap year: 1 more.", "Circle 29."],
          "Frame: “In a leap year February has 29 days.”", "Show the chart: 28 or 29.", "Circling 28. Response: “A leap year adds 1 day.”", tell="“Leap year: 1 more day.”"),
        N("In this problem we compare weeks and days.", "5 weeks = 5 × 7 = 35 days; 35 is more than 30.", ["Change 5 weeks to days: 5 × 7.", "Write 35.", "Circle more than 30 days."],
          "Frame: “5 weeks is 35 days, so it is more.”", "Use rows of 7.", "Circling less (5 is less than 30). Response: “Change the weeks first.”",
          tell="“Change the weeks to days first.”", reveals="Compares by changing units. Skip if overloaded.", tools=[CV([5]), GR]),
        N("In this problem Tiny is wrong.", "4 weeks is only 28 days; January has 31 days, so it is more than 4 weeks.", ["4 × 7 = 28.", "January: 31.", "Write both."],
          "Frame: “4 weeks is 28 days. January has 31 days.”", "Lay 4 rows of 7 on January.", "Writing 30. Response: “Check the chart.”",
          tell="“Use the chart to prove it.”", reveals="Explains with days. Skip if overloaded.", tools=[CV([4])]),
    ],
    "exit": [
        N("In this problem we write the year facts.", "365 days; a leap year has 1 more: 366.", ["Write 365.", "Write 366."], "Read the question aloud.",
          "Read aloud; no prompting.", "Swapping 365 and 366. Note it.", reveals="Knows the year facts."),
        N("In this problem we compare weeks and a month.", "5 weeks = 35 days; no month has 35 days, so >.", ["Change to days.", "Write >."], "Read the question aloud.",
          "Read aloud.", "Writing <. Note it.", reveals="Changes weeks to days to compare."),
    ],
})
