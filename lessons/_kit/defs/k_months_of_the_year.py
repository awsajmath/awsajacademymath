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
        dict(wide=True, prompt="Circle the month before July.", svg=CARDS("?", "July", "August"), work=choices(["June", "August"]), a="June"),
        dict(wide=True, prompt="Look at 14 June. Circle the day.", svg=week_row("June", 14, mark=14),
             work=choices(["Sunday", "Monday", "Tuesday"]), a="Sunday"),
        dict(prompt="Jassim says: “A year has 10 months.” Circle True or False.", svg=None, work=TF + fr("{B} months"), a="False. 12 months."),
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
    wedo_watch=["<b>Chooses August before July:</b> “Before means it comes first.”", "<b>Agrees with Jassim:</b> “Count the cards together.”"],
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
        N("In this problem we check Jassim.", "Count the month cards: 12, not 10.", ["Count the cards.", "Circle False.", "Write 12."],
          "Frame: “False. A year has 12 months.”", "Count the cards together.", "Agreeing with Jassim. Response: “Count them.”"),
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

# ---------- 26 Nov additions (QA qw1 w4): per-problem tools + Visual / concrete support card ----------
from lessons import _gd
YR = {"k": "calendar", "mode": "year", "year": 2026}


def _seq(first, mid, last, ask):
    """Support: 3 months in order; ask = the one to find."""
    return dict(concrete=["Lay the 12 month cards in a line, January first.", f"Children hold the cards {first}, {mid}, {last} and stand in order.",
                          f"Point and chant: {first}, {mid}, {last}. The one we need is {ask}."],
                visual=["Draw 3 boxes in a row.", f"Write {first}, {mid}, {last} in order.", f"Ring {ask}."],
                say=f"“The months always go in the same order: {first}, {mid}, {last}.”", tools=[YR])


def _day(month, d, day, start):
    return dict(concrete=[f"Use a real calendar page for {month}.", f"Put a counter on {d}.", "Slide the counter straight up to the top row."],
                visual=[f"Draw an arrow from {d} up to the day names.", f"Read the day: {day}."],
                say=f"“Find the date, then go up its column. {d} {month} is a {day}.”",
                tools=[{"k": "calendar", "month": month, "year": 2026, "start": start, "highlight": [d]}])


_SUP = {
    "prereq": [dict(concrete=["Lay out 7 day cards, Sunday first.", "Touch each card and count: 7."], visual=["Draw 7 boxes. Write a day in each.", "Count the boxes: 7."],
                    say="“There are 7 days in a week.”", tools=[{"k": "numcards", "from": 1, "to": 7}]),
               dict(concrete=["Lay the 7 day cards in order.", "Point to Friday. Step 1 card back: Thursday."], visual=["Write Thursday, Friday, Saturday in a row.", "Ring the one before Friday."],
                    say="“Before means it comes first: Thursday, then Friday.”", tools=[{"k": "calendar", "month": "June", "year": 2026}]),
               dict(concrete=["Put a counter on 11 on a number track.", "Move 1 step: 12."], visual=["Draw a track 9 to 13. Ring 11.", "Jump 1 right: 12."],
                    say="“10, 11, 12. The next number is 12.”", tools=[{"k": "numbertrack", "from": 9, "to": 13, "marker": 11}])],
    "ido": [dict(concrete=["Lay the 12 month cards in a line.", "Turn each card over as you count: 1 to 12."], visual=["Write 1 to 12 under the cards.", "The last number is 12."],
                 say="“There are 12 months in a year. January is first, December is last.”", tools=[YR, {"k": "numcards", "from": 1, "to": 12}]),
            _seq("March", "April", "May", "May")],
    "wedo": [_seq("January", "February", "March", "February"), _seq("June", "July", "August", "June"), _day("June", 14, "Sunday", "Monday"),
             dict(concrete=["Lay the 12 month cards in a line.", "Count them together: 12.", "Jassim said 10: Jassim is wrong."], visual=["Write 1 to 12 under the cards.", "12 cards, not 10."],
                  say="“Count them: 12 months. A year has 12 months.”", tools=[YR, {"k": "numcards", "from": 1, "to": 12}])],
    "youdo": [dict(concrete=["Lay the month cards in order.", "Put a finger on the very first card: January."], visual=["Draw the strip of months.", "Ring the first one: January."],
                   say="“The year starts with January.”", tools=[YR]),
              dict(concrete=["Lay the 12 month cards in a line.", "Count them: 12."], visual=["Write 1 to 12 under the cards."], say="“There are 12 months in a year.”",
                   tools=[{"k": "numcards", "from": 1, "to": 12}, YR]),
              _seq("February", "March", "April", "April"), _seq("May", "June", "July", "June"), _seq("September", "October", "November", "September"),
              dict(concrete=["Use a real April calendar page.", "Put a finger on 1 and slide to the last date: 30."], visual=["Ring the last number on the calendar.", "Write 30."],
                   say="“The last date tells how many days. April has 30 days.”", tools=[{"k": "calendar", "month": "April", "year": 2026, "start": "Wednesday", "days": 30, "highlight": [30]}]),
              dict(concrete=["Children hold the cards April to August in order.", "April and August step out.", "The ones left in the middle: May, June, July."],
                   visual=["Write April, May, June, July, August.", "Cover April and August. Ring the rest."], say="“Between means in the middle: May, June, July.”", tools=[YR]),
              _day("March", 3, "Tuesday", "Sunday")],
    "exit": [_seq("April", "May", "June", "June"), _seq("October", "November", "December", "November")],
}
for _k, _lst in _SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _g = _p["guide"]
        if not _g.startswith('<div class="gtools"'): _g = _gd(tools=_s["tools"]) + _g
        _p["guide"] = _g + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we add 3 and 2.", steps=["Show 3 fingers.", "Show 2 more.", "Count all: 5."],
        point="3 and 2 make 5: we put the parts together.", ell="Frame: “3 and 2 make 5.”", tier2="Use 3 red and 2 yellow cubes.",
        watch="Writing 32 or 1. Say: “Plus means put together.”", tools=[{"k": "fingers", "n": 5}],
        support=dict(concrete=["Put 3 red cubes and 2 yellow cubes in a line.", "Count all: 5."], visual=["Draw 3 dots and 2 dots.", "Count all: 5."],
                     say="“3 and 2 more make 5.”", tools=[{"k": "partwhole", "whole": 5, "parts": [3, 2]}, {"k": "tenframe", "count": 5}])),
    _gd(intro="In this box we count on from 9.", steps=["Say 9, 10, 11.", "Say the next number: 12.", "Write 12."],
        point="Counting on, each number is 1 more.", ell="Frame: “After 11 comes 12.”", tier2="Count on a number track with a finger.",
        watch="Writing 21. Say: “1, then 2: 12.”", tools=[{"k": "numbertrack", "from": 9, "to": 12, "hide": [12]}],
        support=dict(concrete=["Put a counter on 9 on a number track.", "Step 1 box at a time: 10, 11, 12."], visual=["Draw a track 9 to 12.", "Write 12 in the last box."],
                     say="“9, 10, 11, 12. Each step is 1 more.”", tools=[{"k": "numbertrack", "from": 9, "to": 13, "marker": 11}])),
    _gd(intro="In this box we find the day after Monday.", steps=["Say the days from Sunday.", "Stop at Monday.", "The next day is Tuesday."],
        point="The days always go in the same order: Monday, then Tuesday.", ell="Frame: “After Monday comes Tuesday.”", tier2="Use 7 day cards in a line.",
        watch="Circling Sunday (the day before). Say: “After means next.”", tools=[{"k": "calendar", "month": "June", "year": 2026}],
        support=dict(concrete=["Lay 7 day cards in order.", "Point to Monday. Step 1 card on: Tuesday."], visual=["Write Sunday, Monday, Tuesday.", "Ring the one after Monday."],
                     say="“After Monday comes Tuesday.”", tools=[{"k": "calendar", "month": "June", "year": 2026}])),
    _gd(intro="In this box we find the circle.", steps=["Look at each shape.", "Find the round shape with no corners.", "Circle it."],
        point="A circle is round. It has no corners.", ell="Frame: “This is a circle.”", tier2="Touch real shapes.",
        watch="Circling the square. Say: “Does it have corners?”", tools=[{"k": "shapes2d", "shapes": ["square", "circle", "triangle"]}],
        support=dict(concrete=["Give a square, circle and triangle block.", "Run a finger around each edge."], visual=["Put a dot on each corner.", "0 dots: the circle."],
                     say="“A circle is round. It has no corners.”", tools=[{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["vertices"]}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The months as an ordered strip of cards (planned seqcards: the children-holding-cards activity, before / after /
# missing) first; the calendar's year view (built: the real months with their days) second; the month numbers 1 to 12
# (number cards) or the month page third. Days of the week: the same cards with the days set.
from lessons import set_best, set_support_tools  # noqa: E402
MO = lambda **k: dict({"k": "seqcards", "set": "months"}, **k)
DA = lambda **k: dict({"k": "seqcards", "set": "days"}, **k)
YR = {"k": "calendar", "mode": "year", "year": 2026}
N12 = lambda **k: dict({"k": "numcards", "from": 1, "to": 12}, **k)
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 3, "count2": 2}, {"k": "fingers", "n": 5}, {"k": "partwhole", "whole": "?", "parts": [3, 2], "answer": 5}],
        [{"k": "numbertrack", "from": 9, "to": 13, "hide": [12], "marker": 11}, {"k": "tenframe", "count": 12, "frames": 2}, {"k": "numcards", "from": 9, "to": 13, "hide": [12]}],
        [DA(marker="Monday", ask="after", answer="Tuesday"), {"k": "calendar", "month": "June", "year": 2026}],
        [{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["vertices"]}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
    ],
    "prereq": [
        [DA(count=True, answer=7), {"k": "calendar", "month": "June", "year": 2026}, {"k": "numcards", "from": 1, "to": 7}],
        [DA(marker="Friday", ask="before", answer="Thursday"), {"k": "calendar", "month": "June", "year": 2026}],
        [{"k": "numbertrack", "from": 9, "to": 13, "marker": 11, "hide": [12]}, {"k": "numberline", "from": 0, "to": 12, "marks": [{"at": 12, "show": "?", "answer": 12}]}],
    ],
    "ido": [
        [MO(count=True, answer=12), YR, N12()],
        [MO(marker="April", ask="after", answer="May"), YR, N12(hide=[5])],
    ],
    "wedo": [
        [MO(hide=["February"], answer="February"), YR, N12(hide=[2])],
        [MO(marker="July", ask="before", answer="June"), YR, N12(hide=[6])],
        [{"k": "calendar", "month": "June", "year": 2026, "start": "Monday", "highlight": [14]}, DA(marker="Sunday")],
        [MO(count=True, answer=12), YR, N12()],
    ],
    "youdo": [
        [MO(marker="January"), YR],
        [MO(count=True, answer=12), N12(), YR],
        [MO(marker="March", ask="after", answer="April"), YR, N12(hide=[4])],
        [MO(hide=["June"], answer="June"), YR, N12(hide=[6])],
        [MO(marker="October", ask="before", answer="September"), YR, N12(hide=[9])],
        [{"k": "calendar", "month": "April", "year": 2026, "start": "Wednesday", "days": 30, "highlight": [30]}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "marks": [{"at": 30, "show": "?", "answer": 30}]}],
        [MO(marker="April", to="August", ask="between", answer="May, June, July"), YR, N12(hide=[5, 6, 7])],
        [{"k": "calendar", "month": "March", "year": 2026, "start": "Sunday", "highlight": [3]}, DA(marker="Tuesday")],
    ],
    "exit": [
        [MO(marker="May", ask="after", answer="June"), YR, N12(hide=[6])],
        [MO(hide=["November"], answer="November"), YR, N12(hide=[11])],
    ],
})
S3 = lambda a, b, c: (MO(marker=b), {"k": "seqcards", "set": "events", "cards": [a, b, c]})
set_support_tools(L, {
    "warm": [
        ({"k": "cube", "towers": [3, 2]}, {"k": "dotcards", "n": 5, "layout": "line", "parts": [3, 2]}),
        ({"k": "numbertrack", "from": 9, "to": 13, "marker": 9}, {"k": "numbertrack", "from": 9, "to": 12, "hide": [12]}),
        (DA(marker="Monday"), {"k": "seqcards", "set": "events", "cards": ["Sunday", "Monday", "Tuesday"]}),
        ({"k": "patternblocks", "pieces": ["square", "triangle"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["vertices"]}),
    ],
    "prereq": [(DA(count=True), {"k": "numcards", "from": 1, "to": 7}), (DA(marker="Friday"), {"k": "seqcards", "set": "events", "cards": ["Thursday", "Friday", "Saturday"]}),
               ({"k": "numbertrack", "from": 9, "to": 13, "marker": 11}, {"k": "numbertrack", "from": 9, "to": 13, "marker": 11})],
    "ido": [(MO(count=True), N12()), S3("March", "April", "May")],
    "wedo": [S3("January", "February", "March"), S3("June", "July", "August"),
             ({"k": "calendar", "month": "June", "year": 2026, "start": "Monday", "highlight": [14]}, {"k": "calendar", "month": "June", "year": 2026, "start": "Monday", "highlight": [14]}),
             (MO(count=True), N12())],
    "youdo": [(MO(marker="January"), YR), (MO(count=True), N12()), S3("February", "March", "April"), S3("May", "June", "July"),
              S3("September", "October", "November"),
              ({"k": "calendar", "month": "April", "year": 2026, "start": "Wednesday", "days": 30}, {"k": "calendar", "month": "April", "year": 2026, "start": "Wednesday", "days": 30, "highlight": [30]}),
              (MO(marker="April", to="August", ask="between"), {"k": "seqcards", "set": "events", "cards": ["April", "May", "June", "July", "August"]}),
              ({"k": "calendar", "month": "March", "year": 2026, "start": "Sunday", "highlight": [3]}, {"k": "calendar", "month": "March", "year": 2026, "start": "Sunday", "highlight": [3]})],
    "exit": [S3("April", "May", "June"), S3("October", "November", "December")],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 3, 'count2': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[11, 12, 13], answer=12, correct_when='Shows the 12 card: 12', tool={'k': 'numbertrack', 'from': 9, 'to': 13, 'hide': [12], 'marker': 11}),
        dict(mode='tap', card='word', prompt='Point to the day after Monday.', choices=['Sunday', 'Tuesday'], answer='Tuesday', correct_when='Points to or taps Tuesday: Tuesday', tool={'k': 'calendar', 'month': 'June', 'year': 2026}),
        dict(mode='point', prompt='Point to the circle.', correct_when='Points to the circle', tool={'k': 'shapes2d', 'shapes': ['square', 'circle', 'triangle'], 'show': ['vertices']}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many days with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'calendar', 'month': 'June', 'year': 2026}),
        dict(mode='point', prompt='Point to the day before Friday.', correct_when='Points to a) Thursday', tool={'k': 'calendar', 'month': 'June', 'year': 2026}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[11, 12, 13], answer=12, correct_when='Shows the 12 card: 12', tool={'k': 'numbertrack', 'from': 9, 'to': 13, 'marker': 11, 'hide': [12]}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many months.', choices=[11, 12, 13], answer=12, correct_when='Shows the 12 card: 12', tool={'k': 'calendar', 'mode': 'year', 'year': 2026}),
        dict(mode='point', prompt='Point to the month after April.', correct_when='Points to May', tool={'k': 'calendar', 'mode': 'year', 'year': 2026}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the missing month.', correct_when='Points to February', tool={'k': 'calendar', 'mode': 'year', 'year': 2026}),
        dict(mode='point', prompt='Point to the month before July.', correct_when='Points to June', tool={'k': 'calendar', 'mode': 'year', 'year': 2026}),
        dict(mode='point', prompt='Point to the day.', correct_when='Points to Sunday', tool={'k': 'calendar', 'month': 'June', 'year': 2026, 'start': 'Monday', 'highlight': [14]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Jassim right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. 12 months.', tool={'k': 'calendar', 'mode': 'year', 'year': 2026}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the first month of the year.', correct_when='Points to January', tool={'k': 'calendar', 'mode': 'year', 'year': 2026}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many months.', choices=[11, 12, 13], answer=12, correct_when='Shows the 12 card: 12', tool={'k': 'numcards', 'from': 1, 'to': 12}),
        dict(mode='point', prompt='Point to the month after March.', correct_when='Points to April', tool={'k': 'calendar', 'mode': 'year', 'year': 2026}),
        dict(mode='point', prompt='Point to the missing month.', correct_when='Points to June', tool={'k': 'calendar', 'mode': 'year', 'year': 2026}),
        dict(mode='point', prompt='Point to the month before October.', correct_when='Points to September', tool={'k': 'calendar', 'mode': 'year', 'year': 2026}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many days.', choices=[29, 30, 31], answer=30, correct_when='Shows the 30 card: 30', tool={'k': 'calendar', 'month': 'April', 'year': 2026, 'start': 'Wednesday', 'days': 30, 'highlight': [30]}),
        dict(mode='tap', card='word', prompt='Point to all the months between April and August.', choices=['May', 'June', 'July', 'September'], answers=['May', 'June', 'July'], correct_when='Points to May, June, July', tool={'k': 'calendar', 'mode': 'year', 'year': 2026}),
        dict(mode='point', prompt='Point to the day.', correct_when='Points to Tuesday', tool={'k': 'calendar', 'month': 'March', 'year': 2026, 'start': 'Sunday', 'highlight': [3]}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to the month after May.', correct_when='Points to June', tool={'k': 'calendar', 'mode': 'year', 'year': 2026}),
        dict(mode='point', prompt='Point to the missing month.', correct_when='Points to November', tool={'k': 'calendar', 'mode': 'year', 'year': 2026}),
    ],
})
