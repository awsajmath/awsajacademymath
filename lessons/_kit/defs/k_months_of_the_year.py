"""Kindergarten · Months of the year (support block).
Sources: WRM Y1 Summer Block 6 (Time) Step 3 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). A year has 12 months that always come in the same order, January first and December last. Say the
month before and after, find the missing month, the months between 2 months, how many days a month has (read the last
date) and read a calendar: month, date, day. No clocks yet. Calendars start on Sunday, as in Qatar. Pictures are our
own: month cards, a year wheel and calendar pages. K: at most 2 answer lines per problem. Test formats: multiple choice,
circle all, true or false. Year build yb46 (24 Nov)."""
from defs._yb46 import (N, attach, finish_warm, guide, gd, wq, Wm, calc, fr, frs, big, choices, TF, mc, month_cards,
                        year_wheel, calendar, MONTHS, week_row)
from defs._k_w09 import trk
from defs._yb38 import row

MONTH = fr("{B}")
CARDS = lambda *m: month_cards(list(m), per=len(m) if len(m) <= 3 else 4, w=170, fs=28)

WARM4 = [
    calc("3 + 2 =", "5", "Addition", "fluency"),
    Wm(wq("Count.", trk([9, 10, 11, None], cell=64, h=60, fs=30)), "12", "Count on: 9, 10, 11, ___", "Counting", "last month"),
    Wm(wq("Circle the day after Monday.", None, None) + choices(["Sunday", "Tuesday"]), "Tuesday", "Which day comes after Monday?",
       "Days of the week", "last week"),
    Wm(wq("Circle the circle.", row(["square", "circle", "triangle"], s=80, gap=30)), "the circle", "Which shape is the circle?", "Shape", "last term"),
]

L = dict(
    id="K_Months_of_the_year", warm_h=30, check_h=48,
    tools=["calendar", "numcards", "numberline", "counters"],
    grade="Kindergarten",
    title="Months of the year",
    ican="I can say the 12 months in order. I can say the month before and after.",
    ccss="K.CC.A.1 (readiness)",
    wrm="WRM Year 1 · Summer Block 6 · Step 3",
    prereq=[
        dict(q=wq("How many days in a week?", None, "{B} days"), a="7", slide="How many days are in a week?"),
        dict(q=wq("Circle the day before Friday.", None, None) + mc(["Thursday", "Saturday"]), a="a) Thursday", slide="Which day comes before Friday?"),
        dict(q=wq("Count.", trk([10, 11, None], cell=64, h=60, fs=30)), a="12", slide="Count on: 10, 11, ___"),
    ],
    intro=dict(
        vocab=[("month", "a part of the year"), ("year", "12 months"), ("calendar", "it shows the days of a month")],
        svg=year_wheel(hi="January"),
        rule="A year has 12 months. They always go in the same order. January is first. December is last.",
        stem="The month after ___ is ___. The month before ___ is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Count the months.", svg=month_cards(MONTHS, per=4, w=170, fs=28), work=fr("{B} months"), a="12",
             notes="Point to each card and count: 12 months in 1 year. January is first, December is last."),
        dict(wide=True, prompt="Circle the month after April.", svg=CARDS("March", "April", "?"), work=choices(["May", "June"]), a="May",
             notes="Say the months: March, April, May. The month after April is May."),
    ],
    wedo=[
        dict(prompt="Circle the missing month.", svg=CARDS("January", "", "March"), work=choices(["February", "April"]), a="February"),
        dict(prompt="Circle the month before July.", svg=None, work=choices(["June", "August"]), a="June"),
        dict(wide=True, prompt="Look at 14 June. Circle the day.", svg=week_row("June", 14, mark=14),
             work=choices(["Sunday", "Monday", "Tuesday"]), a="Sunday"),
        dict(prompt="Tiny says: “A year has 10 months.” Circle True or False.", svg=None, work=TF + fr("{B} months"), a="False. 12 months."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the first month of the year.", svg=None, work=choices(["January", "December"]), a="January"),
        dict(stars=1, prompt="How many months in a year?", svg=None, work=fr("{B} months"), a="12"),
        dict(stars=1, prompt="Circle the month after March.", svg=CARDS("February", "March", "?"), work=choices(["April", "January"]), a="April"),
        dict(stars=2, prompt="Circle the missing month.", svg=CARDS("May", "", "July"), work=choices(["June", "August"]), a="June"),
        dict(stars=2, prompt="Circle the month before October.", svg=None, work=choices(["September", "November"]), a="September"),
        dict(stars=2, wide=True, prompt="How many days in April?", svg=calendar("April", 3, 30), work=fr("{B} days"), a="30"),
        dict(stars=3, prompt="Circle all the months between April and August.", svg=None, work=choices(["May", "June", "July", "September"]),
             a="May, June, July"),
        dict(stars=3, wide=True, prompt="Look at 3 March. Circle the day.", svg=week_row("March", 1, mark=3),
             work=choices(["Monday", "Tuesday", "Wednesday"]), a="Tuesday"),
    ],
    exit=[
        dict(wide=True, prompt="Circle the month after May.", svg=CARDS("April", "May", "?"), work=choices(["June", "March"]), a="June"),
        dict(wide=True, prompt="Circle the missing month.", svg=CARDS("October", "", "December"), work=choices(["November", "September"]), a="November"),
    ],
)
L["student_intro"] = "In this lesson we will say the 12 months of the year in order. We find the month before and after."
finish_warm(L, WARM4, "Give cubes for box 1, a number track for box 2, day cards for box 3 and shapes to touch for box 4.")

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 6 · Step 3 · Months of the year"
L["guide_url"] = "https://drive.google.com/file/d/1cjHh2qyopQ1zikaIOjjQvfPlpKeGEKfY/view"
L["guide"] = guide(
    one="A year has 12 months that always come in the same order, January first and December last: “There are 12 months in a year. The month after ___ is ___.”",
    dnm="the months never change order, and after December comes January again. On a calendar, find the date, then read up its column for the day.",
    model="A strip (or wheel) of 12 month cards in order and a real calendar with one month on each page.",
    avoid="Telling the time (later); learning the days in each month by heart.",
    strands=["addition (fluency)", "counting (last month)", "days of the week (last week)", "shape (last term)"],
    checks=["7 days in a week.", "The day before Friday.", "Count to 12."],
    gate="if a student cannot say the days of the week in order, sing the days song with day cards before months.",
    vocab=[("month", "a part of the year"), ("year", "12 months"), ("calendar", "it shows the days of a month")],
    words=["“There are 12 months in a year.”", "“What comes after March?”", "“Find the date. Go up the column. What day is it?”"],
    routine="Chant the months with the strip. Point to the month. Say before and after.",
    route=["Chant the months in order with the strip.", "Count: 12 months; January first, December last.", "Say the month before and after.",
           "The rhyme: “30 days has September, April, June and November.”", "Read a calendar: month, date, then the day.",
           "Then the sheet, with the strip and a calendar on the table."],
    ido_watch=["<b>Says June after April:</b> “Say them in order: April, May ...”", "<b>Reads the date as the day:</b> “Find 14, then go up to the top.”"],
    talk="Partner A points to a month card. Partner B says the month before and after. Swap.",
    wedo_watch=["<b>Chooses August before July:</b> “Before means it comes first.”", "<b>Agrees with Tiny:</b> “Count the cards together.”"],
    stuck="Keep the month strip next to the sheet; the student points along it and says the months aloud.",
    indep="Check every student's first ★ problem within 2 minutes. Read every question aloud. Month strips and calendars on each table.",
    skip="Protect: 12 months, before and after. Leave the calendar day questions until before and after are secure.",
    exits=["June: says the month after.", "November: finds the missing month."],
    show="Show the strip with one card turned over. “Which month is missing? How do you know?”",
    stems="“There are 12 months in a year.” “The month after ___ is ___.” “The month before ___ is ___.”",
    support="12 month cards, a month strip or wheel, a real calendar, the months song.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: month, year, calendar.",
                      point="The 12 months always come in the same order and then the year starts again, so we can say what comes before and after.",
                      ell="Hold up each month card; students echo the name. Show a calendar page: “calendar”.",
                      student="“There are 12 months in a year.” Rehearse: choral, partner, on your own.",
                      tier2="Students put 12 month cards in order on a strip with a picture cue for each month.",
                      watch="Students who say the months out of order. Response: “Point to each card as you say it.”")

attach(L, {
    "prereq": [
        N("In this problem we recall the days.", "There are 7 days in a week.", ["Say the days.", "Count them: 7."], "Choral: the days song.",
          "Use 7 day cards.", "Writing 5. Response: “Count all the day cards.”", tools=[{"k": "numcards", "from": 1, "to": 7}]),
        N("In this problem we find the day before.", "Thursday comes before Friday.", ["Say the days.", "Circle Thursday."], "Frame: “Thursday is before Friday.”",
          "Use day cards.", "Circling Saturday. Response: “Before means it comes first.”"),
        N("In this problem we count to 12.", "After 11 comes 12: there are 12 months.", ["Say 10, 11.", "Write 12."], "Choral count.",
          "Use a number track.", "Writing 13. Response: “Count on 1.”", tools=[{"k": "numberline", "from": 0, "to": 12}]),
    ],
    "ido": [
        N("In this problem we count the months.", "12 months in a year, always in the same order.", ["Point to each card.", "Count to 12.", "Write 12."],
          "Choral: the months song.", "Touch each card.", "Writing 10. Response: “Touch each card once.”",
          say="“There are 12 months in a year.”", tools=[{"k": "calendar", "mode": "year"}, {"k": "numcards", "from": 1, "to": 12}]),
        N("In this problem we find the month after.", "March, April, May: May comes after April.", ["Say the months in order.", "Stop after April.", "Circle May."],
          "Frame: “The month after April is May.”", "Point along the strip.", "Circling June. Response: “Say them in order.”",
          say="“What comes after April?”", tools=[{"k": "calendar", "mode": "year"}]),
    ],
    "wedo": [
        N("In this problem we find a missing month.", "January, February, March.", ["Say the months.", "Find the gap.", "Circle February."],
          "Partner points and says each month.", "Use the month strip.", "Circling April. Response: “Say them in order.”", tools=[{"k": "calendar", "mode": "year"}]),
        N("In this problem we find the month before.", "June comes just before July.", ["Say the months to July.", "Circle June."],
          "Frame: “The month before July is June.”", "Use the strip.", "Circling August. Response: “Before means it comes first.”"),
        N("In this problem we read a calendar.", "Find 14, then go up its column: Sunday.", ["Find 14.", "Go up to the top.", "Circle Sunday."],
          "Frame: “14 June is a Sunday.”", "Trace up with a finger.", "Circling Monday. Response: “Go straight up.”"),
        N("In this problem we check Tiny.", "Count the month cards: 12, not 10.", ["Count the cards.", "Circle False.", "Write 12."],
          "Frame: “False. A year has 12 months.”", "Count the cards together.", "Agreeing with Tiny. Response: “Count them.”"),
    ],
    "youdo": [
        N("In this problem we find the first month.", "January is first.", ["Look at the strip.", "Circle January."], "Frame: “January is first.”",
          "Point to the start of the strip.", "Circling December. Response: “December is last.”", tell="“The year starts with January.”"),
        N("In this problem we write the fact.", "12 months.", ["Write 12."], "Frame: “There are 12 months.”", "Count the cards.",
          "Writing 7 (days). Response: “Months, not days.”", tell="“Count the month cards.”", tools=[{"k": "numcards", "from": 1, "to": 12}]),
        N("In this problem we find the month after.", "April comes after March.", ["Say the months.", "Circle April."], "Frame: “The month after March is April.”",
          "Use the strip.", "Circling January. Response: “After means next.”", tell="“After means next.”", tools=[{"k": "calendar", "mode": "year"}]),
        N("In this problem we find a missing month.", "May, June, July.", ["Say the months.", "Circle June."], "Frame: “June is missing.”",
          "Use the strip.", "Circling August. Response: “Say them in order.”", tell="“Say them in order.”", tools=[{"k": "calendar", "mode": "year"}]),
        N("In this problem we find the month before.", "September comes before October.", ["Say the months.", "Circle September."], "Frame: “September is before October.”",
          "Use the strip.", "Circling November. Response: “Before means it comes first.”", tell="“Before means it comes first.”"),
        N("In this problem we find the days in a month.", "The last date in April is 30, so April has 30 days.", ["Find the last number.", "Write 30."],
          "Frame: “April has 30 days.”", "Trace to the last number.", "Writing 31 or 5 (rows). Response: “Find the last date.”", tell="“Find the last number.”", tools=[{"k": "calendar", "month": "April", "start": "Wednesday", "days": 30}]),
        N("In this problem we circle all the months between.", "Between April and August: May, June, July.", ["Say April to August.", "Circle the months in the middle."],
          "Frame: “May, June and July are between.”", "Cover April and August on the strip.", "Circling September. Response: “Is it before August?”",
          tell="“There can be more than 1 answer.”", reveals="Orders months. Skip if overloaded."),
        N("In this problem we read a calendar.", "Find 3, go up its column: Tuesday.", ["Find 3.", "Go up.", "Circle Tuesday."],
          "Frame: “3 March is a Tuesday.”", "Trace up with a finger.", "Circling Monday. Response: “Go straight up from 3.”",
          tell="“Find the date, then go up.”", reveals="Reads a calendar. Skip if overloaded."),
    ],
    "exit": [
        N("In this problem we find the month after.", "June.", ["Circle June."], "Read the question aloud.",
          "Read aloud; no prompting.", "Circling March. Note it.", reveals="Says the month after.", tools=[{"k": "calendar", "mode": "year"}]),
        N("In this problem we find a missing month.", "November.", ["Circle November."], "Read the question aloud.",
          "Read aloud.", "Circling September. Note it.", reveals="Knows the order.", tools=[{"k": "calendar", "mode": "year"}]),
    ],
})
