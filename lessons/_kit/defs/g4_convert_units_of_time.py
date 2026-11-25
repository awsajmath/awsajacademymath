"""G4 · Convert units of time (G4 W30; WRM Year 5 content).
Sources: WRM Y5 Summer Block 5 (Converting units) Step 5 teaching slides, worksheet, answers, true or false and its
Guide D teaching guide (Curriculum Hub). Pictures are our own: the time unit ladder (second, minute, hour, day, week),
double number lines (weeks and days, years and months) and a bar of weeks of 7 days with the extra days.
CCSS test type added (4.MD.A.1, MD test Q2 style): a 4-option "best estimate" multiple choice across time units.
Year build yb61 (25 Nov)."""
from defs._yb61 import (uniq, fr, frs, big, calc, Wm, vis, W, choices, tf_rows, big_boxes, finish, N, attach, finish_warm,
                        guide, gd, pick, lines, mc)
from defs._yb61_c import ladder, dnl, week_bar

CV = lambda pair, rows: {"k": "convert", "pair": pair, "rows": rows}
CVX = lambda big_, small, k, rows: {"k": "convert", "from": big_, "to": small, "factor": k, "rows": rows}
NL7 = lambda to: {"k": "numberline", "from": 0, "to": to, "step": 7, "labels": "all",
                  "jumps": [[i * 7, i * 7 + 7, "7"] for i in range(to // 7)]}
CLK = lambda t, to=None: dict({"k": "clock", "time": t}, **({"to": to} if to else {}))
LAD = uniq(ladder(hi=None))

WARM4 = [
    calc("7 × 8 =", "56", "Multiply", "fluency"),
    calc("3,600 ÷ 60 =", "60", "Divide", "last week"),
    Wm(big("1 kilogram = {B} grams"), "1,000", "1 kilogram = ___ grams", "Measure", "last month"),
    calc("36 × 24 =", "864", "Multiply", "last term"),
]

L = dict(
    id="G4_Convert_units_of_time", warm_h=30, check_h=46,
    tools=["convert", "numberline", "clock", "barmodel"],
    grade="Grade 4",
    title="Convert units of time",
    ican="I can convert units of time. I multiply to change to a smaller unit and divide to change to a larger unit.",
    ccss="4.MD.A.1",
    wrm="WRM Year 5 · Summer Block 5 · Step 5",
    prereq=[
        dict(q=big("1 minute = {B} seconds"), a="60", slide="1 minute = ___ seconds"),
        dict(q=big("1 hour = {B} minutes"), a="60", slide="1 hour = ___ minutes"),
        dict(q=big("1 week = {B} days"), a="7", slide="1 week = ___ days"),
    ],
    intro=dict(
        vocab=[("convert", "change to a different unit"), ("larger unit", "a longer time: 1 hour is larger than 1 minute"),
               ("leap year", "a year with 366 days")],
        svg=LAD,
        rule="To a smaller unit, multiply. To a larger unit, divide. Time does not use tens: 60, 60, 24, 7, 12.",
        stem="1 ___ = ___ ___. So ___ ___ = ___ × ___ = ___ ___.",
    ),
    ido=[
        dict(wide=True, prompt="Complete the time facts.",
             work=frs("1 day = {B} hours", "1 year = {B} months", "1 year = {B} weeks", "1 year = {B} days"),
             a="24 hours. 12 months. 52 weeks. 365 days (366 in a leap year)."),
        dict(wide=True, prompt="Complete the double number line. Then complete.", svg=uniq(dnl("weeks", "days", ["0", "1", "2", "3"], ["0", "7", "14", None], w=600)),
             work=fr("3 weeks = {B} days"), a="21. 3 × 7 = 21 days."),
        dict(wide=True, prompt="How many weeks and days are in 52 days?", svg=uniq(week_bar(7, 3, total="52 days")),
             work=fr("52 days = {B} weeks and {B} days"), a="7 weeks and 3 days (7 × 7 = 49, 52 − 49 = 3)."),
    ],
    wedo=[
        dict(wide=True, prompt="Complete the double number line.", svg=uniq(dnl("years", "months", ["0", "1", "2", "3", "4"], ["0", "12", "24", None, None], w=640)),
             a="36, 48 (× 12)."),
        dict(prompt="Convert 5 minutes to seconds.", work=fr("5 minutes = {B} seconds"), a="300 (5 × 60)."),
        dict(prompt="Convert 180 minutes to hours.", work=fr("180 minutes = {B} hours"), a="3 (180 ÷ 60)."),
        dict(wide=True, prompt="Circle True or False.", work=tf_rows("1 hour = 100 minutes", "2 weeks = 14 days", "2 days = 48 hours"),
             a="False (60 minutes). True. True."),
    ],
    youdo=[
        dict(stars=1, prompt="Convert 2 days to hours.", work=fr("2 days = {B} hours"), a="48 (2 × 24)."),
        dict(stars=1, prompt="Convert 4 weeks to days.", work=fr("4 weeks = {B} days"), a="28 (4 × 7)."),
        dict(stars=1, prompt="Convert 3 hours to minutes.", work=fr("3 hours = {B} minutes"), a="180 (3 × 60)."),
        dict(stars=2, prompt="Convert 240 seconds to minutes.", work=fr("240 seconds = {B} minutes"), a="4 (240 ÷ 60)."),
        dict(stars=2, wide=True, prompt="How many weeks and days are in 30 days?", svg=uniq(week_bar(4, 2, total="30 days")),
             work=fr("30 days = {B} weeks and {B} days"), a="4 weeks and 2 days."),
        dict(stars=2, prompt="What is the best estimate for a school day? Circle.", work=mc(["6 seconds", "6 minutes", "6 hours", "6 weeks"]), a="c) 6 hours"),
        dict(stars=3, prompt="Jo says 52 days cannot be written in weeks because 52 is not a multiple of 7. Is Jo right? Explain why.",
             work=fr(pick("Yes", "No")) + lines(2), a="No. 52 days = 7 weeks and 3 days. Some days are left over."),
        dict(stars=3, work=True, multistep=True,
             prompt="Mo runs a race in 5 minutes and 6 seconds. Eva runs it in 298 seconds. Who is faster?",
             a="5 × 60 = 300. 300 + 6 = 306 seconds. 298 is less than 306, so Eva is faster."),
    ],
    exit=[
        dict(prompt="Convert 5 minutes to seconds.", work=fr("5 minutes = {B} seconds"), a="300"),
        dict(prompt="Convert 45 days to weeks and days.", work=fr("45 days = {B} weeks and {B} days"), a="6 weeks and 3 days"),
    ],
)
L["student_intro"] = "In this lesson we will convert units of time. We multiply to change to a smaller unit. We divide to change to a larger unit."

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 5 · Step 5 · Convert units of time"
L["guide_url"] = "https://drive.google.com/file/d/1r8FXXaEG1Wcl9qP_XXYu6apF1wXmyxKR/view"
L["guide"] = guide(
    one="Each time unit has its own factor (60, 60, 24, 7, 12), not tens: multiply to change to a smaller unit, divide to change to a larger unit. “1 week = 7 days, so 3 weeks = 3 × 7 = 21 days.”",
    dnm="Ask first: “Bigger or smaller unit? So multiply or divide?” A remainder stays in the smaller unit: 52 days = 7 weeks and 3 days, never 7.4 weeks. A leap year has 366 days.",
    model="The unit ladder (second, minute, hour, day, week) and double number lines (weeks and days, years and months).",
    avoid="Multiplying by 10 or 100. Writing a remainder as a decimal of the unit. Saying a year is always 365 days.",
    strands=["multiply facts (fluency)", "divide by 60 (last week)", "mass units (last month)", "long multiplication (last term)"],
    checks=["1 minute = 60 seconds.", "1 hour = 60 minutes.", "1 week = 7 days."],
    gate="if the time facts are not secure, stay here. Build the unit ladder together and say each fact aloud.",
    vocab=[("convert", "change to a different unit"), ("larger unit", "a longer time: 1 hour is larger than 1 minute"), ("leap year", "a year with 366 days")],
    words=["“Which fact do we need?”", "“Bigger or smaller unit? So multiply or divide?”", "“How many are left over?”", "“Does the answer make sense?”"],
    routine="1. Find the fact. 2. Bigger to smaller: multiply. Smaller to bigger: divide. 3. Left over: write it in the smaller unit. 4. Check it makes sense.",
    route=["Order the units: second, minute, hour, day, week, year.", "Learn the 6 facts.", "Weeks to days (× 7) on a double number line.",
           "Years to months (× 12).", "Days to weeks (÷ 7) with days left over.", "Mixed units: 5 minutes and 6 seconds."],
    ido_watch=["<b>Uses 100 for an hour:</b> “Time does not use tens. Look at the clock: 60 minutes.”",
               "<b>Writes 7.4 weeks:</b> “Weeks and days: 7 weeks and 3 days.”"],
    talk="Partner A says a time fact (“1 day = 24 hours”). Partner B says “multiply” or “divide” to go the other way. Swap.",
    wedo_watch=["<b>Multiplies when going to a larger unit:</b> “Hours are bigger. Will there be more or fewer?”", "<b>Forgets the extra seconds:</b> “Add the 6 seconds too.”"],
    stuck="Give the unit ladder. Point to the 2 units. Say the fact, then choose multiply or divide.",
    indep="Check every student's first ★ problem within 2 minutes. The unit ladder on every table. Read each question aloud. The ★★★ race problem has grid paper.",
    skip="Protect: the 6 time facts and single conversions (× or ÷ by 60, 24, 7, 12). Leave weeks and days with a remainder and the ★★★ problems until single conversions are secure.",
    exits=["5 minutes = 300 seconds: larger to smaller (× 60).", "45 days = 6 weeks and 3 days: smaller to larger (÷ 7) with a remainder."],
    show="Show “5 minutes and 6 seconds = ___ seconds”. “Which fact? Multiply or divide? Then add.” (306 seconds)",
    stems="“1 ___ = ___ ___.” “It is a smaller unit, so I multiply.” “It is a larger unit, so I divide.” “___ days = ___ weeks and ___ days.”",
    support="The unit ladder, a clock, a calendar, the convert tool, a number line in 7s.",
)
finish_warm(L, WARM4, "Times table chart for box 1; 1 hour = 60 minutes for box 2; grid paper for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: convert, larger unit and leap year.",
                      point="Convert means change the unit, not the amount of time. A smaller unit needs more of them, so we multiply; a larger unit needs fewer, so we divide.",
                      ell="Point along the ladder: “smaller, larger.” Echo each fact: “1 week = 7 days.” Show a calendar for weeks and leap years.",
                      student="“It is a smaller unit, so I multiply.” Choral, partner, alone.",
                      tier2="Give the unit ladder card. Cover all but the 2 units in the question.",
                      watch="Using tens for time. Response: “Time is not tens. Which fact do we need?”")

attach(L, {
    "prereq": [
        N("In this problem we recall a time fact.", "1 minute is 60 seconds: watch the second hand go once round.", ["Think of the second hand.", "Once round is 60 seconds."],
          "Frame: “1 minute = 60 seconds.”", "Use a clock with a second hand.", "Writing 100. Response: “Time does not use tens.”", tools=[CV("min-s", [1])]),
        N("In this problem we recall a time fact.", "1 hour is 60 minutes: the minute hand goes once round.", ["Think of the minute hand.", "Once round is 60 minutes."],
          "Frame: “1 hour = 60 minutes.”", "Use a clock.", "Writing 100. Response: “Count the minutes on the clock.”", tools=[CV("h-min", [1]), CLK("8:00", "9:00")]),
        N("In this problem we recall a time fact.", "1 week is 7 days: say the days of the week.", ["Say the days: Sunday to Saturday.", "Count them: 7."],
          "Frame: “1 week = 7 days.”", "Point to a calendar row.", "Writing 5 (school days). Response: “Count every day.”",
          stuck="Gate: if the time facts are not secure, build the unit ladder together first.", tools=[CV("wk-d", [1])]),
    ],
    "ido": [
        N("In this problem we learn the time facts.", "Each unit has its own number: 24 hours in a day, 12 months, 52 weeks and 365 days in a year (366 in a leap year).",
          ["1 day: 24 hours.", "1 year: 12 months.", "1 year: 52 weeks.", "1 year: 365 days."], "Frame: “1 ___ = ___ ___.” Echo each fact.",
          "Show a calendar.", "Writing 100 or 10. Response: “Time does not use tens.”", say="“Which fact do we need?”", tools=[CV("d-h", [1]), CVX("years", "months", 12, [1])]),
        N("In this problem we convert weeks to days.", "Days are a smaller unit, so there are more of them: multiply by 7. The double number line keeps them lined up.",
          ["1 week = 7 days.", "Count on 7 each time.", "3 × 7 = 21.", "3 weeks = 21 days."], "Frame: “It is a smaller unit, so I multiply.”",
          "Count in 7s on the line.", "Writing 10 (3 + 7). Response: “3 groups of 7.”", say="“Bigger or smaller unit? So multiply or divide?”", tools=[CV("wk-d", [1, 2, 3]), NL7(21)]),
        N("In this problem we convert days to weeks.", "Weeks are larger, so divide by 7: 7 weeks is 49 days, and 3 days are left over.",
          ["7 × 7 = 49.", "52 − 49 = 3.", "7 weeks and 3 days."], "Frame: “52 days = 7 weeks and 3 days.”",
          "Count the 7s in the bar.", "Writing 7.4 weeks. Response: “The 3 days stay as days.”", say="“How many are left over?”", tools=[NL7(49)]),
    ],
    "wedo": [
        N("In this problem we convert years to months.", "Each year adds 12 months: 3 years = 36, 4 years = 48.", ["1 year = 12 months.", "Count on 12.", "36, 48."],
          "Frame: “3 years = ___ months.”", "Count in 12s.", "Writing 30. Response: “Each step is 12.”", tools=[CVX("years", "months", 12, [1, 2, 3, 4])]),
        N("In this problem we convert minutes to seconds.", "Seconds are smaller, so multiply: 5 × 60 = 300.", ["1 minute = 60 seconds.", "Smaller unit: multiply.", "5 × 60 = 300."],
          "Frame: “It is a smaller unit, so I multiply.”", "Use the ladder card.", "Writing 500 (× 100). Response: “60, not 100.”", tools=[CV("min-s", [1, 5])]),
        N("In this problem we convert minutes to hours.", "Hours are larger, so divide: 180 ÷ 60 = 3.", ["1 hour = 60 minutes.", "Larger unit: divide.", "180 ÷ 60 = 3."],
          "Frame: “It is a larger unit, so I divide.”", "Count in 60s: 60, 120, 180.", "Writing 10800 (multiplied). Response: “More or fewer hours than minutes?”", tools=[CV("h-min", [1, 2, 3])]),
        N("In this problem we check 3 equations.", "1 hour is 60 minutes (false); 2 weeks = 14 days (true); 2 days = 48 hours (true).", ["Read one equation.", "Check the fact.", "Circle True or False."],
          "Teach True = right, False = not right.", "Use the ladder card.", "Circling True for 100 minutes. Response: “Look at the clock.”", tools=[CV("d-h", [1, 2])]),
    ],
    "youdo": [
        N("In this problem we convert days to hours.", "★ Hours are smaller: 2 × 24 = 48.", ["1 day = 24 hours.", "Multiply: 2 × 24."], "Frame: “2 days = ___ hours.”",
          "Use the ladder card.", "Writing 26. Response: “2 groups of 24.”", tell="“Smaller unit: multiply.”", tools=[CV("d-h", [2])]),
        N("In this problem we convert weeks to days.", "★ Days are smaller: 4 × 7 = 28.", ["1 week = 7 days.", "Multiply: 4 × 7."], "Frame: “4 weeks = ___ days.”",
          "Count in 7s.", "Writing 11. Response: “4 groups of 7.”", tell="“Smaller unit: multiply.”", tools=[CV("wk-d", [4])]),
        N("In this problem we convert hours to minutes.", "★ Minutes are smaller: 3 × 60 = 180.", ["1 hour = 60 minutes.", "Multiply: 3 × 60."], "Frame: “3 hours = ___ minutes.”",
          "Count in 60s.", "Writing 300 (× 100). Response: “60, not 100.”", tell="“Time does not use tens.”", tools=[CV("h-min", [3])]),
        N("In this problem we convert seconds to minutes.", "★★ Minutes are larger: 240 ÷ 60 = 4.", ["1 minute = 60 seconds.", "Divide: 240 ÷ 60.", "4."], "Frame: “It is a larger unit, so I divide.”",
          "Count in 60s: 60, 120, 180, 240.", "Writing 2.4. Response: “60 seconds, not 100.”", tell="“Larger unit: divide.”", tools=[CV("min-s", [4])]),
        N("In this problem we convert days to weeks and days.", "★★ 4 weeks is 28 days; 2 days are left over.", ["4 × 7 = 28.", "30 − 28 = 2.", "4 weeks and 2 days."],
          "Frame: “30 days = ___ weeks and ___ days.”", "Count the 7s in the bar.", "Writing 4.2 weeks. Response: “The 2 days stay as days.”", tell="“Left over? Write them as days.”", tools=[NL7(28)]),
        N("In this problem we choose the best estimate.", "★★ A school day is about 6 hours: seconds and minutes are too short, weeks too long.",
          ["Think: what do we do in 6 seconds? 6 minutes?", "Cross out the ones that are too short or too long.", "Circle 1 answer."],
          "Read each option aloud.", "Compare with known times: a lesson is about 1 hour.", "Circling 6 minutes. Response: “Is a school day shorter than a lesson?”",
          tell="“Think about real times.”", tools=[CLK("7:00", "13:00")]),
        N("In this problem we explain why.", "★★★ 52 ÷ 7 is 7 weeks with 3 days left over: we write weeks and days.",
          ["7 × 7 = 49.", "52 − 49 = 3.", "Circle No.", "Write: “52 days = 7 weeks and 3 days.”"], "Frame: “Jo is not right because ___.”",
          "Use the week bar.", "Agreeing with Jo. Response: “Can we have days left over?”", tell="“Weeks and days.”", reveals="Remainders in time. Skip if overloaded.", tools=[NL7(49)]),
        N("In this problem we solve a 2-step problem.", "★★★ Change Mo's time to seconds: 300 + 6 = 306. 298 is less, so Eva is faster.",
          ["Step 1: 5 × 60 = 300.", "Step 2: 300 + 6 = 306 seconds.", "Step 3: compare 306 and 298.", "Fewer seconds is faster."],
          "Frame: “___ is faster because ___.”", "Write each step on the grid.", "Choosing Mo (306 is bigger). Response: “Faster means less time.”",
          tell="“Same unit first. Then compare.”", reveals="Converts, then compares. Skip if overloaded.", tools=[CV("min-s", [5])]),
    ],
    "exit": [
        N("In this problem we convert minutes to seconds.", "300: 5 × 60.", ["Smaller unit: multiply."], "Read the question aloud.", "Read aloud.",
          "Writing 500. Note it; reteach the time facts.", reveals="Larger to smaller (× 60)."),
        N("In this problem we convert days to weeks and days.", "6 weeks and 3 days: 6 × 7 = 42, 45 − 42 = 3.", ["Larger unit: divide by 7."], "Read the question aloud.", "Read aloud.",
          "Writing 6.3 weeks. Note it for tomorrow.", reveals="Smaller to larger (÷ 7) with a remainder."),
    ],
})
big_boxes(L)
finish(L)
