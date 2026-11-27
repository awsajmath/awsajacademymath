"""Kindergarten · Hours, minutes and seconds.
Sources: WRM Y1 Summer Block 6 (Time) Step 4 teaching slides, worksheet, answers, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). Kindergarten support-block lesson. Seconds, minutes and hours are units of time of different
lengths: a second is very short (1 clap), a minute is short (brush your teeth), an hour is long (a school morning).
Choose a sensible unit for an activity, compare (1 hour is longer than 1 minute), read a stopwatch in seconds and order
race times (the fewest seconds is the fastest). 60 seconds = 1 minute is met as a fact only. At most 2 lines in a
problem. CCSS 1.MD.B.3 as listed on the site (above grade). Test formats practised: 3-option choices, "circle all
that apply", True / False. Pictures are our own: activity cards, unit cards, a stopwatch, a race table. Year build yb49."""
from defs._k_w09 import trk
from defs._yb43 import clk, rods, pick
from defs._yb49 import (N, attach, finish_warm, guide, gd, fr, TF, wq, Wm, nc, calc, choices, finish,
                        act, acts, unit_cards, stopwatch, table)

U3 = choices(["seconds", "minutes", "hours"])
TM = {"k": "timer"}
CK = lambda t: {"k": "clock", "time": t}

WARM4 = [
    calc("4 + 3 =", "7", "Addition", "fluency"),
    Wm(wq("What comes next?", trk([12, 13, 14, None], cell=64, h=60, fs=30)), "15", "12, 13, 14, ___", "Counting", "last week"),
    Wm(wq("What time is it?", clk(3, 0, r=80)) + fr("It is {B} o’clock."), "3", "What time is it? The short hand points to 3.", "Time", "last month"),
    Wm(wq("Write the number.", nc(rods(1, 4, s=20))) + fr("{B}"), "14", "1 ten and 4 ones. Write the number.", "Place value", "last term"),
]

L = dict(
    id="K_Hours_minutes_and_seconds", warm_h=30, check_h=48,
    tools=["timer", "clock", "numbertrack"],
    grade="Kindergarten",
    title="Hours, minutes and seconds",
    ican="I can say if something takes seconds, minutes or hours.",
    ccss="1.MD.B.3",
    wrm="WRM Year 1 · Summer Block 6 · Step 4",
    prereq=[
        dict(q='Circle what comes first in a day.' + f'<p class="frame">{pick("lunch", "breakfast")}</p>', a="breakfast",
             slide="Which comes first: lunch or breakfast?"),
        dict(q=wq("What comes after 9?", trk([7, 8, 9, None], cell=64, h=60, fs=30)), a="10", slide="7, 8, 9, ___"),
        dict(q=wq("Circle the short hand.", clk(3, 0, r=70)) + f'<p class="frame">{pick("blue hand", "black hand")}</p>', a="black hand",
             slide="Which hand is shorter: the blue hand or the black hand?"),
    ],
    intro=dict(
        vocab=[("second", "very short: 1 clap"), ("minute", "short: brush your teeth"), ("hour", "long: a school morning")],
        svg=unit_cards(),
        rule="A second is shorter than a minute. A minute is shorter than an hour.",
        stem="We measure ___ in ___.",
    ),
    ido=[
        dict(prompt="Clap 1 time. Circle the unit.", svg=act("clap"), work=U3, a="seconds",
             notes="1 clap is very quick: 1 second. We measure a clap in seconds."),
        dict(prompt="Circle the longer time.", svg=None, work=choices(["1 minute", "1 hour"]), a="1 hour",
             notes="An hour is long: about a school morning. A minute is short. 1 hour is longer."),
    ],
    wedo=[
        dict(prompt="Sleep at night. Circle the unit.", svg=act("sleep"), work=U3, a="hours"),
        dict(prompt="Brush your teeth. Circle the unit.", svg=act("teeth"), work=U3, a="minutes"),
        dict(prompt="Tiny says: “1 hour is shorter than 1 minute.” Circle True or False.", wide=True, svg=None, work=TF, a="False"),
        dict(prompt="Who was faster? Circle the name.", wide=True,
             svg=table(["Name", "Time"], [["Ali", "9 seconds"], ["Sara", "12 seconds"]], cw=[170, 240], fs=36, rh=62),
             work=choices(["Ali", "Sara"]), a="Ali (9 seconds is less time)"),
    ],
    youdo=[
        dict(stars=1, prompt="Blink. Circle the unit.", svg=act("blink"), work=U3, a="seconds"),
        dict(stars=1, prompt="A school day. Circle the unit.", svg=act("school"), work=U3, a="hours"),
        dict(stars=1, prompt="Eat lunch. Circle the unit.", svg=act("eat"), work=U3, a="minutes"),
        dict(stars=2, prompt="Circle the longer time.", svg=None, work=choices(["1 second", "1 minute"]), a="1 minute"),
        dict(stars=2, prompt="Read the stopwatch.", svg=stopwatch("00:12"), work=fr("{B} seconds"), a="12"),
        dict(stars=2, prompt="Who was fastest? Circle the name.", wide=True,
             svg=table(["Name", "Time"], [["Ali", "24 seconds"], ["Sara", "9 seconds"], ["Omar", "12 seconds"]], cw=[170, 240], fs=36, rh=60),
             work=choices(["Ali", "Sara", "Omar"]), a="Sara"),
        dict(stars=3, prompt="Circle all the things that take seconds.", wide=True, svg=acts(["clap", "sleep", "jump", "school"], s=140),
             work=choices(["clap", "sleep", "jump", "school day"]), a="clap and jump"),
    ],
    exit=[
        dict(wide=True, prompt="A football game. Circle the unit.", svg=None, work=U3, a="minutes"),
        dict(wide=True, prompt="1 minute is 60 seconds. Circle True or False.", svg=None, work=TF, a="True"),
    ],
)
L["student_intro"] = "In this lesson we will learn 3 units of time: seconds, minutes and hours."
finish_warm(L, WARM4, "Give cubes for box 1, a number track for box 2, a clock for box 3 and base 10 for box 4.")

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 6 · Step 4 · Hours, minutes and seconds"
L["guide_url"] = "https://drive.google.com/file/d/1292KXxzRzsZwdEfrXBfT4FHVDC5HmV0Q/view"
L["guide"] = guide(
    one="Seconds, minutes and hours are units of time of different lengths: a second is very short, a minute is short and an hour is long: “We measure ___ in ___.”",
    dnm="a second is shorter than a minute, and a minute is shorter than an hour. In a race, the fewest seconds is the fastest.",
    model="A timer: feel 1 second (1 clap) and 1 minute (sit still). Activity cards sorted into 3 unit cards.",
    avoid="Changing minutes to seconds; reading clocks to the minute.",
    strands=["addition (fluency)", "counting (last week)", "time to the hour (last month)", "place value (last term)"],
    checks=["Breakfast comes before lunch.", "10 comes after 9.", "The short hand is the black hand."],
    gate="if students cannot order the events of a day, stay here: order 3 picture cards (wake up, school, sleep) first.",
    vocab=[("second", "very short: 1 clap"), ("minute", "short: brush your teeth"), ("hour", "long: a school morning")],
    words=["“Is it very short, short or long?”", "“Would you count a school day in seconds? Too many.”", "“Who took the least time?”"],
    routine="Do it or picture it, say very short, short or long, pick the unit, say the sentence.",
    route=["Feel 1 second: clap once.", "Feel 1 minute: sit still while the timer runs.", "An hour: a school morning, much longer.",
           "Sort activities into seconds, minutes and hours.", "Compare: which is longer?", "Races: the fewest seconds is the fastest."],
    ido_watch=["<b>Says a clap takes minutes:</b> “Clap. Was it very short? That is 1 second.”",
               "<b>Says 1 minute is longer than 1 hour:</b> “An hour is a whole school morning.”"],
    talk="Partner A acts an activity, partner B says “We measure ___ in ___.” Swap.",
    wedo_watch=["<b>Picks the bigger number as fastest:</b> “Fast means less time.”",
                "<b>Says sleep is minutes:</b> “You sleep all night. That is many hours.”"],
    stuck="Use a real timer. Forced choice: “very short or long?” before “seconds, minutes or hours?”",
    indep="Check every student's first ★ problem within 2 minutes. Read each question aloud. Unit cards on every desk.",
    skip="Protect: very short = seconds, short = minutes, long = hours. Leave the race tables and True or False items until the units are secure.",
    exits=["minutes: picks a sensible unit.", "True: knows 1 minute is 60 seconds."],
    show="Show a football game. “Seconds? Too many. Hours? Too long. So minutes.”",
    stems="“We measure ___ in ___.” “A ___ is shorter than a ___.” “___ was fastest.”",
    support="A timer, a clock, activity picture cards, 3 unit cards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: second, minute, hour.",
                      point="Seconds, minutes and hours are different lengths of time, so we pick the one that fits.",
                      ell="Clap for a second, sit still for a minute, show a picture of a school morning for an hour. Students echo each word.",
                      student="“A second is shorter than a minute.” Rehearse: choral, partner, on your own.",
                      tier2="Run a 1 minute timer while students clap; count how many claps fit in 1 minute.",
                      watch="Students who think a minute is longer than an hour. Response: “An hour is a whole school morning.”")

attach(L, {
    "prereq": [
        N("In this problem we order the day.", "We eat breakfast in the morning, before lunch.", ["Think: morning.", "Breakfast first.", "Circle breakfast."],
          "Frame: “Breakfast comes first.”", "Show picture cards of a day.", "Circling lunch. Response: “What do we eat when we wake up?”"),
        N("In this problem we count on.", "After 9 comes 10.", ["Say 7, 8, 9.", "Say the next number.", "Write 10."],
          "Frame: “10 comes after 9.”", "Use a number track.", "Writing 8. Response: “After means next.”"),
        N("In this problem we find the short hand.", "The short hand is the hour hand.", ["Look at the 2 hands.", "Find the short one.", "Circle black hand."],
          "Frame: “The short hand is black.”", "Show a real clock.", "Circling blue. Response: “Which is shorter?”", tools=[CK("3:00")]),
    ],
    "ido": [
        N("In this problem we find the unit for a clap.", "A clap is very quick, so we use seconds.", ["Clap 1 time.", "Very short.", "Circle seconds."],
          "Frame: “We measure a clap in seconds.”", "Clap together.", "Circling hours. Response: “Was the clap long?”",
          say="“Is it very short, short or long?”", tools=[TM]),
        N("In this problem we compare a minute and an hour.", "An hour is much longer than a minute.", ["Think of 1 minute: sitting still.", "Think of 1 hour: a school morning.", "Circle 1 hour."],
          "Frame: “1 hour is longer than 1 minute.”", "Run a 1 minute timer.", "Circling 1 minute. Response: “Which is a whole morning?”", tools=[TM]),
    ],
    "wedo": [
        N("In this problem we find the unit for sleep.", "We sleep all night: that is many hours.", ["Think: all night.", "Long.", "Circle hours."],
          "Frame: “We measure sleep in hours.”", "Show a sky picture: night.", "Circling seconds. Response: “Is sleep very short?”"),
        N("In this problem we find the unit for brushing teeth.", "Brushing teeth takes a short time: about 2 minutes.", ["Think: brush your teeth.", "Short.", "Circle minutes."],
          "Frame: “We measure brushing teeth in minutes.”", "Act it out for 1 minute.", "Circling hours. Response: “Is it a whole morning?”", tools=[TM]),
        N("In this problem we check Tiny’s idea.", "An hour is longer than a minute, so Tiny is wrong.", ["Think: 1 hour is long.", "1 minute is short.", "Circle False."],
          "Frame: “1 hour is longer than 1 minute.”", "Use the unit cards in order.", "Circling True. Response: “Which is a whole morning?”"),
        N("In this problem we find the faster child.", "9 seconds is less time than 12 seconds, so Ali was faster.", ["Read the times.", "9 is less than 12.", "Circle Ali."],
          "Frame: “Ali was faster.”", "Count 9 claps and 12 claps.", "Circling Sara (bigger number). Response: “Fast means less time.”"),
    ],
    "youdo": [
        N("In this problem we find the unit for a blink.", "A blink is very quick: seconds.", ["Blink.", "Very short.", "Circle seconds."], "Frame: “We measure a blink in seconds.”",
          "Blink together.", "Circling minutes. Response: “Was it very short?”", tell="“Very short is seconds.”"),
        N("In this problem we find the unit for a school day.", "A school day is long: hours.", ["Think: a school day.", "Long.", "Circle hours."],
          "Frame: “We measure a school day in hours.”", "Show a picture of the school day.", "Circling minutes. Response: “Is it a whole day?”", tell="“Long is hours.”"),
        N("In this problem we find the unit for lunch.", "Eating lunch is short: minutes.", ["Think: eat lunch.", "Short.", "Circle minutes."],
          "Frame: “We measure lunch in minutes.”", "Act it out.", "Circling seconds. Response: “Can you eat lunch in 1 clap?”", tell="“Short is minutes.”"),
        N("In this problem we compare a second and a minute.", "A minute is longer than a second.", ["Clap: 1 second.", "Sit still: 1 minute.", "Circle 1 minute."],
          "Frame: “1 minute is longer than 1 second.”", "Run a timer.", "Circling 1 second. Response: “Which takes more time?”", tell="“Longer means more time.”", tools=[TM]),
        N("In this problem we read a stopwatch.", "The stopwatch shows 12 seconds.", ["Find the s.", "Read the number above it.", "Write 12."],
          "Frame: “It shows 12 seconds.”", "Point to the s.", "Writing 00. Response: “Read the number above s.”", tell="“Look above the s for seconds.”", tools=[TM]),
        N("In this problem we find the fastest.", "Sara took the least time (9 seconds).", ["Read the 3 times.", "Find the smallest: 9.", "Circle Sara."],
          "Frame: “Sara was fastest.”", "Count claps for each time.", "Circling Ali (24). Response: “Fastest means the least time.”", tell="“Fastest is the smallest number.”"),
        N("In this problem we circle all that take seconds.", "A clap and a jump are very quick; sleep and a school day are long.", ["Look at each card.", "Very short?", "Circle clap and jump."],
          "Frame: “A jump takes seconds.”", "Act each one.", "Circling 1 only. Response: “Circle all that are very short.”",
          tell="“There can be more than 1 answer.”"),
    ],
    "exit": [
        N("In this problem we pick a unit.", "A football game is too long for seconds and shorter than many hours: minutes.", ["Think: a game.", "Circle minutes."],
          "Read the question aloud.", "Read aloud; no prompting.", "Circling seconds. Note it.", reveals="Picks a sensible unit."),
        N("In this problem we check a fact.", "60 seconds make 1 minute, so True.", ["Think: 60 seconds.", "Circle True."],
          "Read the question aloud.", "Read aloud.", "Circling False. Note it.", reveals="Knows 1 minute = 60 seconds."),
    ],
})
finish(L)
