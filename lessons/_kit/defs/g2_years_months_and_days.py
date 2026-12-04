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
    dict(q='<p class="big">72 − 31</p>', a="41", slide="72 − 31 = ___", strand="Subtract 2-digit numbers",
         when="last term", calc=True),
    Wm(wq("Complete.", None, "Half of 8 = {B}"), "4", "Half of 8 = ___", "Fractions", "last month"),   # off-grade audit 27 Nov: words, not 1/2 (3.NF.A.1)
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

# ---------- qw3 (27 Nov): visual / concrete support card on every problem, warm-up guides, tools preloaded ----------
from lessons import _gd as _g0  # noqa: E402


def _S(c, v, s, *t, i=None):
    d = dict(concrete=c, visual=v, say=s, tools=list(t))
    if i: d["ideas"] = i
    return d


def _sup(L, sups):
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            kw = getattr(p.get("guide"), "kw", None)
            if kw is not None:
                kw = dict(kw); kw.setdefault("tools", s["tools"])
                p["guide"] = _g0(**{**kw, "support": s})
            else:
                p["guide"] = p.get("guide", "") + _g0(support=s)


def _wk(n):
    """support card: n weeks in days"""
    return _S([f"Make {n} cube trains of 7 (1 train = 1 week).", f"Count all the cubes in 7s: {', '.join(str(7 * (i + 1)) for i in range(n))}."],
              [f"Draw {n} rows of 7 squares, one row a week.", f"Count in 7s down the rows: {7 * n}."], f"“Every week has 7 days, so {n} weeks is {n} × 7 = {7 * n} days.”",
              CV(list(range(1, n + 1))), {"k": "array", "rows": n, "cols": 7, "showTotal": True})


def _cmp(left, ldays, right, rdays):
    return _S([f"Build {left} with trains of 7 cubes: {ldays} cubes.", f"Build {right}: {rdays} cubes. Line them up. Which is longer?"],
              ["Draw 2 bars: change both to days first.", "Compare the numbers."], "“Change to days first. Then compare.”",
              {"k": "barmodel", "mode": "compare", "bars": [{"label": left, "value": ldays}, {"label": right, "value": rdays}], "diff": "?", "answer": abs(ldays - rdays), "unit": "days"})


def _chart(what, tool=None):
    return _S(["Lay out 12 month cards in order.", f"Find {what}. Read the days on the card."], ["Use the months chart. Point to the month. Read the number."],
              "“Each month has its own number of days: 28 or 29, 30 or 31.”", tool or {"k": "calendar", "mode": "year"})


JUNE_T = {"k": "calendar", "month": "June", "start": "Tuesday", "days": 30}
_sup(L, {
    "prereq": [_S(["Put 7 day cards in order on a line.", "Point to Monday. Move 1 card on."], ["Draw the 7 days in a circle. Draw an arrow from Monday to the next day."],
                  "“After Monday comes Tuesday.”", {"k": "calendar", "month": "June", "start": "Tuesday", "days": 30}),
               _S(["Put 12 month cards in a circle.", "Point to January. Move 1 card back."], ["Draw the months in a circle. The year goes round: December, January."],
                  "“The year goes round: December comes before January.”", {"k": "calendar", "mode": "year"}),
               _wk(2)],
    "ido": [_wk(2), _chart("April"),
            _S(["Make 4 trains of 7 cubes: 28 (4 weeks).", "Make a train of 31 (March). Line them up: 3 left over."], ["Draw March on a calendar. Ring 4 rows of 7. 3 days are left."],
               "“4 weeks is 28 days. Most months are longer.”", _cmp("4 weeks", 28, "March", 31)["tools"][0], {"k": "calendar", "month": "March", "start": 0, "days": 31})],
    "wedo": [_wk(3), _S(["Find the Mon column on the calendar.", "Put a counter on each Monday. Count the counters."], ["Shade the Mon column. Count down it: 7, 14, 21, 28."],
                       "“Each column is 1 day of the week. Count down the column.”", {**JUNE_T, "highlight": [7, 14, 21, 28]}),
             _cmp("2 weeks", 14, "14 days", 14),
             _S(["Show February on a calendar: 28 days.", "Add 1 day: February 29. Count the year: 365 + 1."], ["Draw a bar of 365. Add 1 more day."], "“A leap year has 1 extra day: 366.”",
                {"k": "calendar", "month": "February", "days": 29, "start": 0})],
    "youdo": [_S(["Count 12 month cards."], ["Point to each month on the chart and count."], "“A year has 12 months.”", {"k": "calendar", "mode": "year"}),
              _S(["Put the month cards in order. Point to June. Move 1 card on."], ["Draw the months in order. Arrow from June to the next month."], "“After June comes July.”", {"k": "calendar", "mode": "year"}),
              _wk(4), _chart("April, May, June and July"),
              _S(["Put a finger on 15.", "Slide straight up to the day name."], ["Draw a line from 15 up to the top row."], "“Each column is 1 day of the week.”", {**JUNE_T, "highlight": [15]}),
              _chart("February (28, or 29 in a leap year)", {"k": "calendar", "month": "February", "days": 29, "start": 0}),
              _cmp("5 weeks", 35, "30 days", 30), _cmp("4 weeks", 28, "January", 31)],
    "exit": [_S(["Show a year of 12 months: count 365 days on a calendar list.", "A leap year: February 29 adds 1."], ["Draw a bar of 365 and 1 more."], "“365 days. 366 in a leap year.”", {"k": "calendar", "mode": "year"}),
             _cmp("5 weeks", 35, "1 month (31)", 31)],
})

L["warm4_guides"] = [
    gd(intro="We multiply by 10.", steps=["4 × 10 is 4 groups of 10.", "Count in 10s: 10, 20, 30, 40.", "Write 40."],
       point="4 groups of 10 is 4 tens: 40.", ell="Frame: “4 tens is ___.”", tier2="Count 4 rods in 10s.",
       watch="Writing 14. Response: “Count in 10s.”", tools=[{"k": "equalgroups", "groups": 4, "each": 10, "total": 40}],
       support=_S(["Lay 4 rods.", "Count in 10s."], ["Draw 4 sticks. Count 10, 20, 30, 40."], "“4 tens is 40.”", {"k": "bundles", "tens": 4, "ones": 0})),
    gd(intro="We read the clock.", steps=["The short hand is past 10: the hour is 10.", "The long hand is on 8: count in 5s, 40.", "Write 10:40."],
       point="The long hand counts minutes in 5s, so on the 8 it shows 8 fives, 40 minutes.", ell="Frame: “It is ___ : ___.”", tier2="Count in 5s around the clock to the 8.",
       watch="Writing 8:10. Response: “Short hand: hour. Long hand: minutes.”", tools=[{"k": "clock", "time": "10:40"}],
       support=_S(["Set a clock to 10:00.", "Move the long hand to the 8, counting 5, 10 ... 40."], ["Draw the clock. Write 5, 10 ... 40 by the numbers 1 to 8."], "“The long hand on 8 is 40 minutes.”",
                  {"k": "clock", "time": "10:40"})),
    gd(intro="We subtract 31 from 72.", steps=["Ones: 2 − 1 = 1.", "Tens: 7 − 3 = 4.", "Write 41."],
       point="Ones from ones and tens from tens, because they are different sizes.", ell="Frame: “72 take away 31 is ___.”", tier2="Build 72 with rods and cubes.",
       watch="Writing 103 (added). Response: “Take away.”", tools=[{"k": "column", "op": "-", "a": 72, "b": 31}],
       support=_S(["Build 72: 7 rods, 2 cubes.", "Take away 3 rods and 1 cube."], ["Draw 7 sticks and 2 dots. Cross out 3 sticks and 1 dot."], "“4 tens and 1 one: 41.”", {"k": "bundles", "tens": 7, "ones": 2})),
    gd(intro="We find half of 8.", steps=["Share 8 into 2 equal groups.", "Count 1 group: 4.", "Write 4."],
       point="Half means 2 equal parts; 4 and 4 make 8.", ell="Frame: “Half of 8 is ___.”", tier2="Share 8 counters into 2 cups.",
       watch="Writing 16. Response: “Half: share into 2.”", tools=[{"k": "barmodel", "mode": "share", "total": 8, "groups": 2, "each": "?", "answer": 4}],
       support=_S(["Share 8 counters into 2 cups.", "Count 1 cup."], ["Draw a bar of 8 split into 2 equal parts."], "“2 equal parts of 8 are 4 each.”", {"k": "counters", "n": 8, "rows": 4})),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The calendar first, then the months as sequence cards, then the unit table.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "equalgroups", "groups": 4, "each": 10, "total": 40}, {"k": "bundles", "tens": 4, "ones": 0}, {"k": "array", "rows": 4, "cols": 10}],
        [{"k": "clock", "time": "10:40"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [40], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"]]}],
        [{"k": "column", "op": "-", "a": 72, "b": 31}, {"k": "bundles", "tens": 7, "ones": 2}, {"k": "base10", "a": 72, "b": 31, "op": "-"}],
        [{"k": "barmodel", "mode": "share", "total": 8, "groups": 2, "each": "?", "answer": 4}, {"k": "counters", "n": 8, "rows": 4}, {"k": "tenframe", "count": 8}],
    ],
    "prereq": [
        [{"k": "calendar", "month": "June", "start": "Tuesday", "days": 30}, {"k": "seqcards", "set": "days", "marker": "Monday", "ask": "after"}],
        [{"k": "calendar", "mode": "year"}, {"k": "seqcards", "set": "months", "marker": "January", "ask": "before", "count": True}],
        [{"k": "convert", "pair": "wk-d", "rows": [1, 2]}, {"k": "numberline", "from": 0, "to": 21, "step": 7}, {"k": "array", "rows": 2, "cols": 7, "showTotal": True}],
    ],
    "ido": [
        [{"k": "convert", "pair": "wk-d", "rows": [1, 2, 3]}, {"k": "numberline", "from": 0, "to": 14, "step": 7, "labels": "all", "jumps": [[0, 7, "+7"], [7, 14, "+7"]]}, {"k": "array", "rows": 2, "cols": 7, "showTotal": True}],
        [{"k": "calendar", "mode": "year"}, {"k": "seqcards", "set": "months", "marker": "April", "count": True}],
        [{"k": "calendar", "month": "March", "start": 0, "days": 31}, {"k": "seqcards", "set": "months", "count": True}, {"k": "convert", "pair": "wk-d", "rows": [4]}],
    ],
    "wedo": [
        [{"k": "convert", "pair": "wk-d", "rows": [1, 2, 3]}, {"k": "numberline", "from": 0, "to": 21, "step": 7, "labels": "all", "jumps": [[0, 7, "+7"], [7, 14, "+7"], [14, 21, "+7"]]}, {"k": "array", "rows": 3, "cols": 7, "showTotal": True}],
        [{"k": "calendar", "month": "June", "start": "Tuesday", "days": 30}, {"k": "seqcards", "set": "months", "marker": "June", "count": True}],
        [{"k": "convert", "pair": "wk-d", "rows": [2]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "2 weeks", "value": 14}, {"label": "14 days", "value": 14}], "diff": "?", "answer": 0, "unit": "days"}],
        [{"k": "calendar", "month": "February", "days": 29, "start": 0}, {"k": "seqcards", "set": "months", "count": True}],
    ],
    "youdo": [
        [{"k": "calendar", "mode": "year"}, {"k": "seqcards", "set": "months", "count": True}],
        [{"k": "calendar", "mode": "year"}, {"k": "seqcards", "set": "months", "marker": "June", "ask": "after", "count": True}],
        [{"k": "convert", "pair": "wk-d", "rows": [4]}, {"k": "numberline", "from": 0, "to": 28, "step": 7, "labels": "all", "jumps": [[0, 7, "+7"], [7, 14, "+7"], [14, 21, "+7"], [21, 28, "+7"]]}, {"k": "array", "rows": 4, "cols": 7, "showTotal": True}],
        [{"k": "calendar", "mode": "year"}, {"k": "seqcards", "set": "months", "count": True}],
        [{"k": "calendar", "month": "June", "start": "Tuesday", "days": 30, "highlight": [15]}, {"k": "seqcards", "set": "months", "marker": "June", "count": True}],
        [{"k": "calendar", "month": "February", "days": 29, "start": 0}, {"k": "seqcards", "set": "months", "marker": "February", "count": True}],
        [{"k": "convert", "pair": "wk-d", "rows": [5]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "5 weeks", "value": 35}, {"label": "30 days", "value": 30}], "diff": "?", "answer": 5, "unit": "days"}, {"k": "grid", "cols": 10, "rows": 6}],
        [{"k": "convert", "pair": "wk-d", "rows": [4]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "4 weeks", "value": 28}, {"label": "January", "value": 31}], "diff": "?", "answer": 3, "unit": "days"}],
    ],
    "exit": [
        [{"k": "calendar", "mode": "year"}, {"k": "seqcards", "set": "months", "count": True}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "5 weeks", "value": 35}, {"label": "1 month (31)", "value": 31}], "diff": "?", "answer": 4, "unit": "days"}, {"k": "barbuilder", "story": "Write &lt;, &gt; or =.", "target": {"mode": "compare", "bars": [{"label": "5 weeks", "value": 35}, {"label": "1 month (31)", "value": 31}], "diff": "?", "answer": 4, "unit": "days"}}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ([{"k": "base10", "a": 40, "op": "show"}, {"k": "pvchart", "digits": 40}], {"k": "bundles", "tens": 4, "ones": 0}),
        ({"k": "clock", "time": "10:40"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [40], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"]]}),
        ([{"k": "base10", "a": 72, "b": 31, "op": "-"}, {"k": "pvchart", "digits": 72}], {"k": "bundles", "tens": 7, "ones": 2}),
        ([{"k": "sharemat", "total": 8, "groups": 2, "mode": "share", "pairs": True}, {"k": "counters", "n": 8, "rows": 4}], {"k": "barmodel", "mode": "share", "total": 8, "groups": 2, "each": "?", "answer": 4}),
    ],
    "prereq": [
        ({"k": "calendar", "month": "June", "start": "Tuesday", "days": 30}, [{"k": "seqcards", "set": "days", "marker": "Monday", "ask": "after"}, {"k": "calendar", "month": "June", "start": "Tuesday", "days": 30}]),
        ({"k": "calendar", "mode": "year"}, [{"k": "seqcards", "set": "months", "marker": "January", "ask": "before", "count": True}, {"k": "calendar", "mode": "year"}]),
        ({"k": "array", "rows": 2, "cols": 7, "showTotal": True}, {"k": "convert", "pair": "wk-d", "rows": [1, 2]}),
    ],
    "ido": [
        ({"k": "array", "rows": 2, "cols": 7, "showTotal": True}, {"k": "convert", "pair": "wk-d", "rows": [1, 2]}),
        ({"k": "calendar", "mode": "year"}, [{"k": "seqcards", "set": "months", "marker": "April", "count": True}, {"k": "calendar", "mode": "year"}]),
        ({"k": "calendar", "month": "March", "start": 0, "days": 31}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "4 weeks", "value": 28}, {"label": "March", "value": 31}], "diff": "?", "answer": 3, "unit": "days"}),
    ],
    "wedo": [
        ({"k": "array", "rows": 3, "cols": 7, "showTotal": True}, {"k": "convert", "pair": "wk-d", "rows": [1, 2, 3]}),
        ({"k": "calendar", "month": "June", "start": "Tuesday", "days": 30}, [{"k": "seqcards", "set": "months", "marker": "June", "count": True}, {"k": "calendar", "month": "June", "start": "Tuesday", "days": 30}]),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "2 weeks", "value": 14}, {"label": "14 days", "value": 14}], "diff": "?", "answer": 0, "unit": "days"}, {"k": "convert", "pair": "wk-d", "rows": [2]}),
        ({"k": "calendar", "month": "February", "days": 29, "start": 0}, [{"k": "seqcards", "set": "months", "count": True}, {"k": "calendar", "month": "February", "days": 29, "start": 0}]),
    ],
    "youdo": [
        ({"k": "calendar", "mode": "year"}, [{"k": "seqcards", "set": "months", "count": True}, {"k": "calendar", "mode": "year"}]),
        ({"k": "calendar", "mode": "year"}, [{"k": "seqcards", "set": "months", "marker": "June", "ask": "after", "count": True}, {"k": "calendar", "mode": "year"}]),
        ({"k": "array", "rows": 4, "cols": 7, "showTotal": True}, {"k": "convert", "pair": "wk-d", "rows": [1, 2, 3, 4]}),
        ({"k": "calendar", "mode": "year"}, [{"k": "seqcards", "set": "months", "count": True}, {"k": "calendar", "mode": "year"}]),
        ({"k": "calendar", "month": "June", "start": "Tuesday", "days": 30, "highlight": [15]}, [{"k": "seqcards", "set": "months", "marker": "June", "count": True}, {"k": "calendar", "month": "June", "start": "Tuesday", "days": 30, "highlight": [15]}]),
        ({"k": "calendar", "month": "February", "days": 29, "start": 0}, [{"k": "seqcards", "set": "months", "marker": "February", "count": True}, {"k": "calendar", "month": "February", "days": 29, "start": 0}]),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "5 weeks", "value": 35}, {"label": "30 days", "value": 30}], "diff": "?", "answer": 5, "unit": "days"}, {"k": "convert", "pair": "wk-d", "rows": [5]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "4 weeks", "value": 28}, {"label": "January", "value": 31}], "diff": "?", "answer": 3, "unit": "days"}, {"k": "convert", "pair": "wk-d", "rows": [4]}),
    ],
    "exit": [
        ({"k": "calendar", "mode": "year"}, [{"k": "seqcards", "set": "months", "count": True}, {"k": "calendar", "mode": "year"}]),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "5 weeks", "value": 35}, {"label": "1 month (31)", "value": 31}], "diff": "?", "answer": 4, "unit": "days"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "5 weeks", "value": 35}, {"label": "1 month (31)", "value": 31}], "diff": "?", "answer": 4, "unit": "days"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 10 with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'equalgroups', 'groups': 4, 'each': 10, 'total': 40}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['10:35', '10:40', '10:45'], answer='10:40', correct_when='Points to or taps 10:40: 10:40', tool={'k': 'clock', 'time': '10:40'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 72 − 31 with your number cards.', choices=[40, 41, 42], answer=41, correct_when='Shows 41 (the number cards): 41', tool={'k': 'bundles', 'tens': 7, 'ones': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'barmodel', 'mode': 'share', 'total': 8, 'groups': 2, 'each': '?', 'answer': 4}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the one: which day comes after Monday?', correct_when='Points to Tuesday', tool={'k': 'calendar', 'month': 'June', 'start': 'Tuesday', 'days': 30}),
        dict(mode='point', prompt='Point to the one: which month comes before January?', correct_when='Points to December', tool={'k': 'calendar', 'mode': 'year'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 2 × 7 with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14', tool={'k': 'convert', 'pair': 'wk-d', 'rows': [1, 2]}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 2 × 7 with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14 days', tool={'k': 'convert', 'pair': 'wk-d', 'rows': [1, 2, 3]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'calendar', 'mode': 'year'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[27, 28, 29], answer=28, correct_when='Shows 28 (the number cards): 28; 31; No', tool={'k': 'calendar', 'month': 'March', 'start': 0, 'days': 31}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 7 with your number cards.', choices=[20, 21, 22], answer=21, correct_when='Shows 21 (the number cards): 21 days', tool={'k': 'convert', 'pair': 'wk-d', 'rows': [1, 2, 3]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'calendar', 'month': 'June', 'start': 'Tuesday', 'days': 30}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='=', correct_when='Shows = (equal to): =', tool={'k': 'convert', 'pair': 'wk-d', 'rows': [2]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True', tool={'k': 'calendar', 'month': 'February', 'days': 29, 'start': 0}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'calendar', 'mode': 'year'}),
        dict(mode='say', prompt='Tell me your answer.', frame='It is ___.', correct_when='Says it (or points while the adult says it): July', tool={'k': 'calendar', 'mode': 'year'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 7 with your number cards.', choices=[27, 28, 29], answer=28, correct_when='Shows 28 (the number cards): 28 days', tool={'k': 'convert', 'pair': 'wk-d', 'rows': [4]}),
        dict(mode='tap', card='word', prompt='Point to all the months with 30 days.', choices=['April', 'May', 'June', 'July'], answers=['April', 'June'], correct_when='Points to April and June', tool={'k': 'calendar', 'mode': 'year'}),
        dict(mode='say', prompt='Tell me your answer.', frame='It is ___.', correct_when='Says it (or points while the adult says it): Tuesday', tool={'k': 'calendar', 'month': 'June', 'start': 'Tuesday', 'days': 30, 'highlight': [15]}),
        dict(mode='tap', card='number', prompt='Point to the right answer.', choices=[28, 29, 30, 31], answer=29, correct_when='Points to or taps 29: b) 29', tool={'k': 'calendar', 'month': 'February', 'days': 29, 'start': 0}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 days (the number cards): 35 days; more than 30 days', tool={'k': 'convert', 'pair': 'wk-d', 'rows': [5]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [27, 28, 29], 'answer': 28, 'card': 'number'}, {'prompt': '28 and ___.', 'choices': [30, 31, 32], 'answer': 31, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 28; 31', tool={'k': 'convert', 'pair': 'wk-d', 'rows': [4]}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [364, 365, 366], 'answer': 365, 'card': 'number'}, {'prompt': '365 and ___.', 'choices': [365, 366, 367], 'answer': 366, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 365; 366', tool={'k': 'calendar', 'mode': 'year'}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): > (5 weeks = 35 days, more than any month)', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': '5 weeks', 'value': 35}, {'label': '1 month (31)', 'value': 31}], 'diff': '?', 'answer': 4, 'unit': 'days'}),
    ],
})
