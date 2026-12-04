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
TM20 = {"k": "timer", "label": "Timer"}
TM60 = {"k": "timer", "label": "Timer: 1 minute"}
RACE = lambda rows: {"k": "datatable", "cols": ["Name", "Seconds"], "rows": [r[0] for r in rows], "data": [[r[1]] for r in rows], "title": "Race times"}
NT = lambda a, b: {"k": "numbertrack", "from": a, "to": b}

WARM4 = [
    calc("4 + 3 =", "7", "Addition", "fluency"),
    Wm(wq("What comes next?", trk([12, 13, 14, None], cell=64, h=60, fs=30)), "15", "12, 13, 14, ___", "Counting", "last week"),
    Wm(wq("What time is it?", clk(3, 0, r=80)) + fr("It is {B} o’clock."), "3", "What time is it? The short hand points to 3.", "Time", "last month"),
    Wm(wq("Write the number.", nc(rods(1, 4, s=20))) + fr("{B}"), "14", "1 ten and 4 ones. Write the number.", "Place value", "last term"),
]

# picture fixes (4 Dec, Tim: every clock at least 3.5 cm on paper): clocks are drawn at the large picture size
from defs._k_picfix import bigpic as _bigpic  # noqa: E402
_clk0 = clk


def clk(*a, **k):
    return _bigpic(_clk0(*a, **k))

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
        dict(wide=True, prompt="Wash your hands. Circle the unit.", svg=None, work=U3, a="seconds"),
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
    exits=["seconds: picks a sensible unit (washing hands).", "True: knows 1 minute is 60 seconds."],
    show="Show a picture of a short book. “Read it in seconds? Too short. Hours? Too long. So minutes.”",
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
          "Frame: “Breakfast comes first.”", "Show picture cards of a day.", "Circling lunch. Response: “What do we eat when we wake up?”", tools=[CK("7:00"), dict(CK("12:00"), label="Clock: lunch")]),
        N("In this problem we count on.", "After 9 comes 10.", ["Say 7, 8, 9.", "Say the next number.", "Write 10."],
          "Frame: “10 comes after 9.”", "Use a number track.", "Writing 8. Response: “After means next.”", tools=[NT(1, 10)]),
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
          "Frame: “We measure sleep in hours.”", "Show a sky picture: night.", "Circling seconds. Response: “Is sleep very short?”", tools=[dict(CK("8:00"), label="Clock: bedtime")]),
        N("In this problem we find the unit for brushing teeth.", "Brushing teeth takes a short time: about 2 minutes.", ["Think: brush your teeth.", "Short.", "Circle minutes."],
          "Frame: “We measure brushing teeth in minutes.”", "Act it out for 1 minute.", "Circling hours. Response: “Is it a whole morning?”", tools=[TM]),
        N("In this problem we check Tiny’s idea.", "An hour is longer than a minute, so Tiny is wrong.", ["Think: 1 hour is long.", "1 minute is short.", "Circle False."],
          "Frame: “1 hour is longer than 1 minute.”", "Use the unit cards in order.", "Circling True. Response: “Which is a whole morning?”", tools=[TM60, dict(CK("8:00"), to="9:00")]),
        N("In this problem we find the faster child.", "9 seconds is less time than 12 seconds, so Ali was faster.", ["Read the times.", "9 is less than 12.", "Circle Ali."],
          "Frame: “Ali was faster.”", "Count 9 claps and 12 claps.", "Circling Sara (bigger number). Response: “Fast means less time.”", tools=[RACE([("Ali", 9), ("Sara", 12)]), NT(0, 12)]),
    ],
    "youdo": [
        N("In this problem we find the unit for a blink.", "A blink is very quick: seconds.", ["Blink.", "Very short.", "Circle seconds."], "Frame: “We measure a blink in seconds.”",
          "Blink together.", "Circling minutes. Response: “Was it very short?”", tell="“Very short is seconds.”", tools=[TM20]),
        N("In this problem we find the unit for a school day.", "A school day is long: hours.", ["Think: a school day.", "Long.", "Circle hours."],
          "Frame: “We measure a school day in hours.”", "Show a picture of the school day.", "Circling minutes. Response: “Is it a whole day?”", tell="“Long is hours.”", tools=[dict(CK("7:00"), label="Clock: school starts")]),
        N("In this problem we find the unit for lunch.", "Eating lunch is short: minutes.", ["Think: eat lunch.", "Short.", "Circle minutes."],
          "Frame: “We measure lunch in minutes.”", "Act it out.", "Circling seconds. Response: “Can you eat lunch in 1 clap?”", tell="“Short is minutes.”", tools=[dict(CK("12:00"), to="12:20")]),
        N("In this problem we compare a second and a minute.", "A minute is longer than a second.", ["Clap: 1 second.", "Sit still: 1 minute.", "Circle 1 minute."],
          "Frame: “1 minute is longer than 1 second.”", "Run a timer.", "Circling 1 second. Response: “Which takes more time?”", tell="“Longer means more time.”", tools=[TM]),
        N("In this problem we read a stopwatch.", "The stopwatch shows 12 seconds.", ["Find the s.", "Read the number above it.", "Write 12."],
          "Frame: “It shows 12 seconds.”", "Point to the s.", "Writing 00. Response: “Read the number above s.”", tell="“Look above the s for seconds.”", tools=[TM]),
        N("In this problem we find the fastest.", "Sara took the least time (9 seconds).", ["Read the 3 times.", "Find the smallest: 9.", "Circle Sara."],
          "Frame: “Sara was fastest.”", "Count claps for each time.", "Circling Ali (24). Response: “Fastest means the least time.”", tell="“Fastest is the smallest number.”", tools=[RACE([("Ali", 24), ("Sara", 9), ("Omar", 12)]), NT(0, 25)]),
        N("In this problem we circle all that take seconds.", "A clap and a jump are very quick; sleep and a school day are long.", ["Look at each card.", "Very short?", "Circle clap and jump."],
          "Frame: “A jump takes seconds.”", "Act each one.", "Circling 1 only. Response: “Circle all that are very short.”",
          tell="“There can be more than 1 answer.”", tools=[TM20]),
    ],
    "exit": [
        N("In this problem we pick a unit.", "Washing hands is very short: about 20 seconds. So we use seconds.", ["Think: wash your hands.", "Very short.", "Circle seconds."],
          "Read the question aloud.", "Read aloud; no prompting.", "Circling hours. Note it.", reveals="Picks a sensible unit.", tools=[TM20]),
        N("In this problem we check a fact.", "60 seconds make 1 minute, so True.", ["Think: 60 seconds.", "Circle True."],
          "Read the question aloud.", "Read aloud.", "Circling False. Note it.", reveals="Knows 1 minute = 60 seconds.", tools=[TM60, CK("3:01")]),
    ],
})
finish(L)

# ---------- Visual / concrete support cards + warm-up wording and tools (QA qw1, 26 Nov additions) ----------
from lessons import _gd


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, c in zip(L[sec], lst):
            kw = dict(getattr(p["guide"], "kw", {}) or {}); kw["support"] = c; p["guide"] = gd(**kw)


SORT = ["Put 3 unit cards on the desk: seconds, minutes, hours.", "Put them in order: very short, short, long."]


def UNIT(act, feel, unit, tools, ideas=None):
    """support card: pick the unit for an activity by feeling how long it takes."""
    return S([f"{feel}", SORT[0], f"Put the {act} card under {unit}."],
             ["Draw 3 boxes: very short, short, long.", f"Draw the {act} in the box that fits.", f"Very short = seconds, short = minutes, long = hours: {unit}."],
             f"“{act[0].upper() + act[1:]} is {'very short' if unit == 'seconds' else 'short' if unit == 'minutes' else 'long'}. We measure it in {unit}.”", tools, ideas)


def RACEC(names, times, ask):
    best = names[times.index(min(times))]
    return S([f"Make a cube tower for each time: {', '.join(f'{n} {t}' for n, t in zip(names, times))}.", "Stand the towers side by side.",
              f"The shortest tower is the least time: {best}."],
             [f"Find the smallest number of seconds: {min(times)}.", f"Mark it on a number track. {best} took the least time."],
             f"“{ask} means the least time. {best} was {ask.lower()}.”", [RACE(list(zip(names, times))), NT(0, max(times))])


_support(L, {
    "prereq": [S(["Put 3 picture cards in order: wake up, breakfast, lunch.", "Which do we do first? Breakfast."], ["Draw a sun rising, then breakfast, then lunch.", "Point to the first one."],
                 "“In the morning we eat breakfast. Lunch is later.”", [CK("7:00"), dict(CK("12:00"), label="Clock: lunch")]),
               S(["Walk on a floor number track: 7, 8, 9.", "One more step: 10."], ["Point along 7, 8, 9 on the track.", "The next box is 10."], "“After 9 comes 10.”", [NT(1, 10)]),
               S(["Hold a real clock. Feel the 2 hands.", "Put the hands side by side: which is shorter?"], ["Trace the short black hand with a finger.", "Trace the long blue hand."],
                 "“The short hand is the black hand. It shows the hour.”", [CK("3:00")])],
    "ido": [UNIT("a clap", "Clap 1 time together.", "seconds", [TM20]),
            S(["Sit still while a 1 minute timer runs.", "Show a picture of a whole school morning.", "Which felt longer? The morning: 1 hour."],
              ["Draw a short line for 1 minute and a very long line for 1 hour.", "Circle the long one."], "“1 hour is much longer than 1 minute.”",
              [TM60, dict(CK("8:00"), to="9:00")])],
    "wedo": [UNIT("sleep", "Show a night picture: we sleep from bedtime until morning.", "hours", [dict(CK("8:00"), label="Clock: bedtime")]),
             UNIT("brushing teeth", "Pretend to brush your teeth while a 1 minute timer runs.", "minutes", [TM60]),
             S(["Put the unit cards in order: second, minute, hour.", "Point to hour: it is at the long end."], ["Draw a short line (minute) and a long line (hour).", "Is the hour line shorter? No: False."],
               "“1 hour is longer than 1 minute, so Tiny is wrong.”", [TM60, dict(CK("8:00"), to="9:00")]),
             RACEC(["Ali", "Sara"], [9, 12], "Faster")],
    "youdo": [UNIT("a blink", "Blink together. Count: 1.", "seconds", [TM20]),
              UNIT("a school day", "Look at the class timetable: a school day is a whole morning and more.", "hours", [dict(CK("7:00"), label="Clock: school starts")]),
              UNIT("eating lunch", "Act out eating lunch. It takes longer than a clap.", "minutes", [dict(CK("12:00"), to="12:20")]),
              S(["Clap once: 1 second.", "Sit still for a 1 minute timer.", "The minute took longer."], ["Draw a dot for 1 second and a long line for 1 minute.", "Circle the long one."],
                "“1 minute is longer than 1 second.”", [TM60]),
              S(["Use a real stopwatch. Start it and stop it at 12.", "Point to the number above the s."], ["Cover the 00 with a finger.", "Read the number left: 12 seconds."],
                "“The number above the s tells the seconds.”", [TM20, NT(0, 12)]),
              RACEC(["Ali", "Sara", "Omar"], [24, 9, 12], "Fastest"),
              S(["Act each card: clap, sleep, jump, school day.", "Sort the cards onto the seconds, minutes and hours cards."], ["Put a tick on each very short card.", "Clap and jump are ticked: seconds."],
                "“Very short things take seconds.”", [TM20])],
    "exit": [UNIT("washing hands", "Wash your hands while we count: about 20.", "seconds", [TM20]),
             S(["Run a 1 minute timer.", "Count 60 claps slowly with the class while it runs."], ["Show a clock: the long blue hand goes round once in 1 minute? No: the second hand does.", "60 seconds make 1 minute."],
               "“60 seconds make 1 minute.”", [TM60])],
})
L["exit"][1]["guide"] = gd(**{**L["exit"][1]["guide"].kw, "support": S(["Run a 1 minute timer.", "Count slowly with the class while it runs, 1 a second.", "The timer stops near 60."],
                                                                        ["Draw 6 tens of dots (60 dots).", "Each dot is 1 second: 60 seconds make 1 minute."],
                                                                        "“60 seconds make 1 minute.”", [TM60])})

L["warm4_guides"] = [
    _gd(intro="Add 4 and 3.", steps=["Start at 4.", "Count on 3: 5, 6, 7.", "Write 7."], point="Start at 4 and count on 3 more.",
        ell="Frame: “4 and 3 make 7.”", tier2="Show 4 fingers and 3 fingers.", watch="Writing 6 (counting 4 again). Response: “Say 4, then count on.”",
        tools=[{"k": "numberline", "from": 0, "to": 10, "jumps": [[4, 5, "+1"], [5, 6, "+1"], [6, 7, "+1"]]}],
        support=S(["Put 4 red and 3 yellow counters on a ten frame.", "Count them all: 7."], ["Draw 4 dots and 3 dots.", "Count all the dots: 7."],
                  "“4 and 3 more.”", [{"k": "tenframe", "count": 7}])),
    _gd(intro="What comes after 14?", steps=["Say 12, 13, 14.", "Say the next number.", "Write 15."], point="Numbers go in order: after 14 comes 15.",
        ell="Frame: “After 14 comes 15.”", tier2="Point along a number track.", watch="Writing 51. Response: “Say it: fifteen. 1 then 5.”",
        tools=[{"k": "numbertrack", "from": 10, "to": 20, "hide": [15]}],
        support=S(["Step along a floor number track: 12, 13, 14.", "One more step: 15."], ["Point to each number on a track.", "The next box is 15."],
                  "“After 14 comes 15.”", [{"k": "numbertrack", "from": 10, "to": 20, "marker": 14}])),
    _gd(intro="What time is it?", steps=["Find the short hand: it points to 3.", "The long hand points to 12.", "It is 3 o'clock."],
        point="When the long hand points to 12, the short hand tells the o'clock time.", ell="Frame: “It is 3 o'clock.”", tier2="Use a real clock.",
        watch="Writing 12. Response: “Read the short hand.”", tools=[{"k": "clock", "time": "3:00"}],
        support=S(["Set a real clock to 3 o'clock.", "Point to the short hand: 3.", "Point to the long hand: 12."], ["Trace the short hand to its number: 3."],
                  "“Long hand on 12: o'clock. Short hand on 3: 3 o'clock.”", [{"k": "clock", "time": "3:00"}])),
    _gd(intro="Write the number.", steps=["A rod is 10.", "Count on the cubes: 11, 12, 13, 14.", "Write 14."], point="1 ten and 4 ones make 14.",
        ell="Frame: “1 ten and 4 ones is 14.”", tier2="Use a real rod and 4 cubes.", watch="Writing 5 (1 + 4). Response: “The rod is 10.”",
        tools=[{"k": "bundles", "tens": 1, "ones": 4}],
        support=S(["Lay a ten rod and 4 cubes on the desk.", "Say 10, then 11, 12, 13, 14."], ["Draw a long rod and 4 small squares.", "Write 10 on the rod. Count on."],
                  "“10 and 4 is 14.”", [{"k": "bundles", "tens": 1, "ones": 4}, {"k": "tenframe", "count": 10, "count2": 4, "frames": 2}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Telling and measuring time is Grade 1 (1.MD.B.3); minutes and seconds as units are later (3.MD.A.1, 4.MD.A.1)."

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "numberline", "from": 0, "to": 10, "jumps": [[4, 5, "+1"], [5, 6, "+1"], [6, 7, "+1"]]}, {"k": "numbertrack", "from": 0, "to": 10}, {"k": "tenframe", "count": 10}],
        [{"k": "numbertrack", "from": 10, "to": 20, "hide": [15]}, {"k": "numberline", "from": 10, "to": 20, "labels": "all", "marks": [{"at": 15, "show": "?", "answer": 15}]}, {"k": "numcards", "from": 10, "to": 20, "hide": [15]}],
        [{"k": "clock", "time": "3:00"}, {"k": "tenframe", "count": 3}],
        [{"k": "bundles", "tens": 1, "ones": 4}, {"k": "base10", "a": 14, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 14, "frames": 2}],
    ],
    "prereq": [
        [{"k": "sequencecards", "cards": ["breakfast", "lunch"], "order": [0, 1], "slots": ["First", "Then"], "mode": "order"}, {"k": "clock", "time": "7:00"}, {"k": "clock", "time": "12:00"}],
        [{"k": "numbertrack", "from": 1, "to": 10}, {"k": "numberline", "from": 1, "to": 10, "labels": "all"}, {"k": "numcards", "from": 1, "to": 10}],
        [{"k": "clock", "time": "3:00"}, {"k": "timer"}, {"k": "sorter", "items": ["clap", "blink", "brush teeth", "eat lunch", "sleep", "school day"], "groups": ["seconds", "minutes", "hours"]}],
    ],
    "ido": [
        [{"k": "sorter", "items": ["clap", "blink", "brush teeth", "eat lunch", "sleep", "school day"], "groups": ["seconds", "minutes", "hours"]}, {"k": "timer"}, {"k": "clock", "time": "8:00", "to": "9:00"}],
        [{"k": "timer"}, {"k": "clock", "time": "8:00", "to": "9:00"}, {"k": "sorter", "items": ["clap", "blink", "brush teeth", "eat lunch", "sleep", "school day"], "groups": ["seconds", "minutes", "hours"]}],
    ],
    "wedo": [
        [{"k": "sorter", "items": ["clap", "blink", "brush teeth", "eat lunch", "sleep", "school day"], "groups": ["seconds", "minutes", "hours"]}, {"k": "clock", "time": "8:00", "label": "Clock: bedtime"}, {"k": "timer"}],
        [{"k": "sorter", "items": ["clap", "blink", "brush teeth", "eat lunch", "sleep", "school day"], "groups": ["seconds", "minutes", "hours"]}, {"k": "timer"}, {"k": "clock", "time": "8:00", "to": "9:00"}],
        [{"k": "timer", "label": "Timer: 1 minute"}, {"k": "clock", "time": "8:00", "to": "9:00"}, {"k": "sorter", "items": ["clap", "blink", "brush teeth", "eat lunch", "sleep", "school day"], "groups": ["seconds", "minutes", "hours"]}],
        [{"k": "datatable", "cols": ["Name", "Seconds"], "rows": ["Ali", "Sara"], "data": [[9], [12]], "title": "Race times"}, {"k": "barchart", "cats": ["Ali", "Sara"], "vals": [9, 12], "step": 2, "title": "Seconds"}, {"k": "timer"}],
    ],
    "youdo": [
        [{"k": "sorter", "items": ["clap", "blink", "brush teeth", "eat lunch", "sleep", "school day"], "groups": ["seconds", "minutes", "hours"]}, {"k": "timer", "label": "Timer"}, {"k": "clock", "time": "8:00", "to": "9:00"}],
        [{"k": "sorter", "items": ["clap", "blink", "brush teeth", "eat lunch", "sleep", "school day"], "groups": ["seconds", "minutes", "hours"]}, {"k": "clock", "time": "7:00", "label": "Clock: school starts"}, {"k": "timer"}],
        [{"k": "sorter", "items": ["clap", "blink", "brush teeth", "eat lunch", "sleep", "school day"], "groups": ["seconds", "minutes", "hours"]}, {"k": "clock", "time": "12:00", "to": "12:20"}, {"k": "timer"}],
        [{"k": "timer"}, {"k": "clock", "time": "8:00", "to": "9:00"}, {"k": "sorter", "items": ["clap", "blink", "brush teeth", "eat lunch", "sleep", "school day"], "groups": ["seconds", "minutes", "hours"]}],
        [{"k": "timer"}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [{"at": 12, "show": "?", "answer": 12}]}, {"k": "tenframe", "count": 12, "frames": 2}],
        [{"k": "datatable", "cols": ["Name", "Seconds"], "rows": ["Ali", "Sara", "Omar"], "data": [[24], [9], [12]], "title": "Race times"}, {"k": "barchart", "cats": ["Ali", "Sara", "Omar"], "vals": [24, 9, 12], "step": 2, "title": "Seconds"}, {"k": "timer"}],
        [{"k": "sorter", "items": ["clap", "blink", "brush teeth", "eat lunch", "sleep", "school day"], "groups": ["seconds", "minutes", "hours"]}, {"k": "timer", "label": "Timer"}, {"k": "clock", "time": "8:00", "to": "9:00"}],
    ],
    "exit": [
        [{"k": "sorter", "items": ["clap", "blink", "brush teeth", "eat lunch", "sleep", "school day"], "groups": ["seconds", "minutes", "hours"]}, {"k": "timer", "label": "Timer"}, {"k": "clock", "time": "8:00", "to": "9:00"}],
        [{"k": "timer", "label": "Timer: 1 minute"}, {"k": "clock", "time": "8:00", "to": "9:00"}, {"k": "sorter", "items": ["clap", "blink", "brush teeth", "eat lunch", "sleep", "school day"], "groups": ["seconds", "minutes", "hours"]}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 4, "count2": 3}, {"k": "dotcards", "n": 4, "layout": "line", "parts": [4, 3]}),
        ({"k": "numbertrack", "from": 12, "to": 14}, {"k": "numbertrack", "from": 10, "to": 20, "hide": [15]}),
        ({"k": "clock", "time": "3:00"}, {"k": "tenframe", "count": 3}),
        ({"k": "bundles", "tens": 1, "ones": 4}, {"k": "base10", "a": 14, "op": "show", "cols": ["T", "O"]}),
    ],
    "prereq": [
        ({"k": "numcards", "from": 2, "to": 4}, {"k": "sequencecards", "cards": ["breakfast", "lunch"], "order": [0, 1], "slots": ["First", "Then"], "mode": "order"}),
        ({"k": "numbertrack", "from": 7, "to": 9}, {"k": "numbertrack", "from": 1, "to": 10}),
        ({"k": "clock", "time": "3:00"}, {"k": "timer"}),
    ],
    "ido": [
        ({"k": "numcards", "from": 0, "to": 4}, {"k": "sorter", "items": ["clap", "blink", "brush teeth", "eat lunch", "sleep", "school day"], "groups": ["seconds", "minutes", "hours"]}),
        ({"k": "clock", "time": "8:00", "to": "9:00"}, {"k": "timer"}),
    ],
    "wedo": [
        ({"k": "numcards", "from": 2, "to": 4}, {"k": "sorter", "items": ["clap", "blink", "brush teeth", "eat lunch", "sleep", "school day"], "groups": ["seconds", "minutes", "hours"]}),
        ({"k": "numcards", "from": 0, "to": 4}, {"k": "sorter", "items": ["clap", "blink", "brush teeth", "eat lunch", "sleep", "school day"], "groups": ["seconds", "minutes", "hours"]}),
        ({"k": "clock", "time": "8:00", "to": "9:00"}, {"k": "timer", "label": "Timer: 1 minute"}),
        ({"k": "cube", "towers": [9, 12]}, {"k": "numbertrack", "from": 0, "to": 12}),
    ],
    "youdo": [
        ({"k": "numcards", "from": 0, "to": 4}, {"k": "sorter", "items": ["clap", "blink", "brush teeth", "eat lunch", "sleep", "school day"], "groups": ["seconds", "minutes", "hours"]}),
        ({"k": "numcards", "from": 2, "to": 4}, {"k": "sorter", "items": ["clap", "blink", "brush teeth", "eat lunch", "sleep", "school day"], "groups": ["seconds", "minutes", "hours"]}),
        ({"k": "numcards", "from": 2, "to": 4}, {"k": "sorter", "items": ["clap", "blink", "brush teeth", "eat lunch", "sleep", "school day"], "groups": ["seconds", "minutes", "hours"]}),
        ({"k": "clock", "time": "8:00", "to": "9:00"}, {"k": "dotcards", "n": 1, "layout": "line"}),
        ({"k": "countmat", "n": 12, "kind": "star", "layout": "scatter"}, {"k": "timer"}),
        ({"k": "cube", "towers": [9, 12]}, {"k": "numbertrack", "from": 0, "to": 25}),
        ({"k": "timer", "label": "Timer"}, {"k": "sorter", "items": ["clap", "blink", "brush teeth", "eat lunch", "sleep", "school day"], "groups": ["seconds", "minutes", "hours"]}),
    ],
    "exit": [
        ({"k": "numcards", "from": 2, "to": 21}, {"k": "sorter", "items": ["clap", "blink", "brush teeth", "eat lunch", "sleep", "school day"], "groups": ["seconds", "minutes", "hours"]}),
        ({"k": "clock", "time": "8:00", "to": "9:00"}, {"k": "dotcards", "n": 6, "layout": "line"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'numberline', 'from': 0, 'to': 10, 'jumps': [[4, 5, '+1'], [5, 6, '+1'], [6, 7, '+1']]}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[14, 15, 16], answer=15, correct_when='Points to or taps 15: 15', tool={'k': 'numbertrack', 'from': 10, 'to': 20, 'hide': [15]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'clock', 'time': '3:00'}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[13, 14, 15], answer=14, correct_when='Shows the 14 card: 14', tool={'k': 'bundles', 'tens': 1, 'ones': 4}),
    ],
    "prereq": [
        dict(mode='hold_up', card='word', prompt='Show the lunch card or the breakfast card.', choices=['lunch', 'breakfast'], answer='breakfast', correct_when='Shows breakfast: breakfast', tool={'k': 'clock', 'time': '7:00'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[9, 10, 11], answer=10, correct_when='Points to or taps 10: 10', tool={'k': 'numbertrack', 'from': 1, 'to': 10}),
        dict(mode='point', prompt='Point to the short hand.', correct_when='Points to black hand', tool={'k': 'clock', 'time': '3:00'}),
    ],
    "ido": [
        dict(mode='hold_up', card='word', prompt='Show the seconds card, the minutes card or the hours card.', choices=['seconds', 'minutes', 'hours'], answer='seconds', correct_when='Shows seconds: seconds', tool={'k': 'sorter', 'items': ['clap', 'blink', 'brush teeth', 'eat lunch', 'sleep', 'school day'], 'groups': ['seconds', 'minutes', 'hours']}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1 hour', tool={'k': 'timer'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='word', prompt='Show the seconds card, the minutes card or the hours card.', choices=['seconds', 'minutes', 'hours'], answer='hours', correct_when='Shows hours: hours', tool={'k': 'sorter', 'items': ['clap', 'blink', 'brush teeth', 'eat lunch', 'sleep', 'school day'], 'groups': ['seconds', 'minutes', 'hours']}),
        dict(mode='hold_up', card='word', prompt='Show the seconds card, the minutes card or the hours card.', choices=['seconds', 'minutes', 'hours'], answer='minutes', correct_when='Shows minutes: minutes', tool={'k': 'sorter', 'items': ['clap', 'blink', 'brush teeth', 'eat lunch', 'sleep', 'school day'], 'groups': ['seconds', 'minutes', 'hours']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False', tool={'k': 'timer', 'label': 'Timer: 1 minute'}),
        dict(mode='point', prompt='Point to the answer.', correct_when='Points to Ali (9 seconds is less time)', tool={'k': 'datatable', 'cols': ['Name', 'Seconds'], 'rows': ['Ali', 'Sara'], 'data': [[9], [12]], 'title': 'Race times'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='word', prompt='Show the seconds card, the minutes card or the hours card.', choices=['seconds', 'minutes', 'hours'], answer='seconds', correct_when='Shows seconds: seconds', tool={'k': 'sorter', 'items': ['clap', 'blink', 'brush teeth', 'eat lunch', 'sleep', 'school day'], 'groups': ['seconds', 'minutes', 'hours']}),
        dict(mode='hold_up', card='word', prompt='Show the seconds card, the minutes card or the hours card.', choices=['seconds', 'minutes', 'hours'], answer='hours', correct_when='Shows hours: hours', tool={'k': 'sorter', 'items': ['clap', 'blink', 'brush teeth', 'eat lunch', 'sleep', 'school day'], 'groups': ['seconds', 'minutes', 'hours']}),
        dict(mode='hold_up', card='word', prompt='Show the seconds card, the minutes card or the hours card.', choices=['seconds', 'minutes', 'hours'], answer='minutes', correct_when='Shows minutes: minutes', tool={'k': 'sorter', 'items': ['clap', 'blink', 'brush teeth', 'eat lunch', 'sleep', 'school day'], 'groups': ['seconds', 'minutes', 'hours']}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1 minute', tool={'k': 'timer'}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[11, 12, 13], answer=12, correct_when='Shows the 12 card: 12', tool={'k': 'timer'}),
        dict(mode='point', prompt='Point to the answer.', correct_when='Points to Sara', tool={'k': 'datatable', 'cols': ['Name', 'Seconds'], 'rows': ['Ali', 'Sara', 'Omar'], 'data': [[24], [9], [12]], 'title': 'Race times'}),
        dict(mode='tap', card='word', prompt='Point to all the things that take seconds.', choices=['clap', 'sleep', 'jump', 'school', 'day'], answers=['clap', 'jump'], correct_when='Points to clap and jump', tool={'k': 'sorter', 'items': ['clap', 'blink', 'brush teeth', 'eat lunch', 'sleep', 'school day'], 'groups': ['seconds', 'minutes', 'hours']}),
    ],
    "exit": [
        dict(mode='hold_up', card='word', prompt='Show the seconds card, the minutes card or the hours card.', choices=['seconds', 'minutes', 'hours'], answer='seconds', correct_when='Shows seconds: seconds', tool={'k': 'sorter', 'items': ['clap', 'blink', 'brush teeth', 'eat lunch', 'sleep', 'school day'], 'groups': ['seconds', 'minutes', 'hours']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): True', tool={'k': 'timer', 'label': 'Timer: 1 minute'}),
    ],
})
