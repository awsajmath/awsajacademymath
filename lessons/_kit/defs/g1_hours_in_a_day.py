"""Grade 1 · Hours in a day (support block).
Sources: WRM Y2 Summer Block 2 (Time) Step 7 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). The hour hand goes round the clock twice in a day: 12 + 12 = 24 hours. A day includes the night.
Each clock time happens 2 times a day (8 o'clock in the morning and 8 o'clock in the evening). Midnight (12 at night,
a new day starts) and noon (12 in the middle of the day). Read a day as a bar (sleep, school, home). Choose seconds,
minutes or hours. No 24-hour clock and no a.m. / p.m. yet. Pictures are our own: clocks, a day bar, picture cards.
Test formats: multiple choice, true or false, "Explain why". Year build yb46 (24 Nov)."""
from defs._yb46 import (N, attach, finish_warm, guide, gd, wq, Wm, calc, fr, frs, big, choices, TF, mc, clock, labeled,
                        day_bar, min_bar)
from defs._k_w09 import trk

HRS = fr("{B} hours")
CL = lambda t="12:00": {"k": "clock", "time": t, "digital": False, "hands": True}
NL = lambda a, b: {"k": "numberline", "from": a, "to": b}
SLEEP, SCHOOL, HOME, PLAY = "#c8d6f0", "#fde9c4", "#d6ecd0", "#f6d0dc"

WARM4 = [
    calc("12 + 12 =", "24", "Doubles", "fluency"),
    Wm(wq("How many minutes in 1 hour?", clock(12, 0, r=100, fives=True), "{B} minutes"), "60 minutes", "How many minutes in 1 hour?",
       "Time", "last week"),
    Wm(wq("Count in 2s.", trk([18, 20, 22, None], cell=64, h=60, fs=30)), "24", "Count in 2s: 18, 20, 22, ___", "Counting", "last month"),
    dict(q='<p class="big">24 − 10</p>', a="14", slide="24 − 10 = ___", strand="Subtract", when="last term", calc=True),
]

L = dict(
    id="G1_Hours_in_a_day", warm_h=30, check_h=46,
    tools=["clock", "numberline", "bar"],
    grade="Grade 1",
    title="Hours in a day",
    ican="I can say there are 24 hours in a day. I know each time happens 2 times in a day.",
    ccss="1.MD.B.3 (readiness), 2.MD.C.7 (readiness)",
    wrm="WRM Year 2 · Summer Block 2 · Step 7",
    prereq=[
        dict(q=wq("What time is it?", clock(8, 0, r=100), "{B} o'clock"), a="8", slide="What time does the clock show?"),
        dict(q=wq("How many minutes in 1 hour?", None, None) + choices(["12", "60", "100"]), a="60", slide="How many minutes in 1 hour?"),
        dict(q=wq("Circle the night.", None, None) + choices(["sun up", "moon up"]), a="moon up", slide="Is it night when the moon is up?"),
    ],
    intro=dict(
        vocab=[("hour", "60 minutes"), ("day", "24 hours, the day and the night"), ("hour hand", "the short hand on a clock")],
        svg=day_bar([(12, "night and morning", SLEEP), (12, "afternoon and night", HOME)], whole="1 day = 24 hours"),
        rule="The hour hand goes round the clock 2 times in 1 day. 12 + 12 = 24 hours in a day.",
        stem="There are ___ hours in a day. Each time happens ___ times a day.",
    ),
    ido=[
        dict(prompt="The hour hand goes round 2 times. Add the hours.", svg=labeled([clock(12, 0, r=100), clock(12, 0, r=100)], gap=40),
             work=frs("12 + 12 = {B}", "{B} hours"), a="24; 24 hours",
             notes="The hour hand goes all the way round once: 12 hours. It goes round again: 12 more. 12 + 12 = 24 hours."),
        dict(prompt="Circle the 2 times this clock shows in 1 day.", svg=clock(8, 0, r=110),
             work=choices(["8 in the morning", "8 at night", "12 noon"]), a="8 in the morning and 8 at night",
             notes="8 o'clock comes 2 times a day: in the morning before school and at night before bed."),
        dict(prompt="Complete.", svg=clock(12, 0, r=110), work=frs("12 at night is {B}.", "12 in the day is {B}."), a="midnight; noon",
             notes="Midnight is 12 at night: a new day starts. Noon is 12 in the middle of the day."),
    ],
    wedo=[
        dict(prompt="Circle the time when a new day starts.", svg=None, work=mc(["noon", "midnight", "8 in the morning"]), a="b) midnight"),
        dict(prompt="Sami sleeps 10 hours. Sami is at school 7 hours. Find the hours left.",
             svg=day_bar([(10, "sleep", SLEEP), (7, "school", SCHOOL), (7, "?", HOME)]),
             work=HRS, a="7 hours", multistep=True),
        dict(prompt="Circle the unit.", svg=None, work=fr("Sleep at night: " + '<span class="pick">seconds</span> <span class="pick">minutes</span> <span class="pick">hours</span>'),
             a="hours"),
        dict(prompt="Tiny says: “A day is 12 hours.” Circle True or False.", svg=None, work=TF + HRS, a="False. 24 hours."),
    ],
    youdo=[
        dict(stars=1, prompt="How many hours in 1 day?", svg=None, work=HRS, a="24 hours"),
        dict(stars=1, prompt="Circle noon.", svg=None, work=mc(["12 in the day", "12 at night"]), a="a) 12 in the day"),
        dict(stars=1, prompt="Circle the unit.", svg=None, work=fr("Clap 1 time: " + '<span class="pick">seconds</span> <span class="pick">minutes</span> <span class="pick">hours</span>'),
             a="seconds"),
        dict(stars=2, prompt="", svg=None, work='<p class="big">12 + 12</p>', calc=True, a="24"),
        dict(stars=2, prompt="Circle the times you could be asleep.", svg=labeled([clock(2, 0, r=90), clock(10, 30, r=90)], gap=40),
             work=mc(["2 at night", "2 in the day", "half past 10 at night", "half past 10 in the morning"]), a="a) and c)"),
        dict(stars=2, prompt="Circle the unit.", svg=None, work=fr("A school day: " + '<span class="pick">seconds</span> <span class="pick">minutes</span> <span class="pick">hours</span>'),
             a="hours"),
        dict(stars=3, wide=True, prompt="Lina sleeps 11 hours. Lina is at school 6 hours. How many hours are left?",
             svg=day_bar([(11, "sleep", SLEEP), (6, "school", SCHOOL), (7, "?", HOME)]), work=HRS, a="7 hours", multistep=True),
        dict(stars=3, wide=True, prompt="Explain why there are 24 hours in a day.", svg=None,
             work=frs("The hour hand goes round {B} times.", "12 + 12 = {B}"), a="2; 24"),
    ],
    exit=[
        dict(wide=True, prompt="How many hours in 1 day?", svg=None, work=HRS, a="24 hours"),
        dict(wide=True, prompt="Circle the time when a new day starts.", svg=None, work=mc(["noon", "midnight"]), a="b) midnight"),
    ],
)
L["student_intro"] = "In this lesson we will learn there are 24 hours in a day. Each time happens 2 times a day."
finish_warm(L, WARM4, "Give cubes for box 1, a clock for box 2, a number line for box 3 and ten rods for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 2 · Step 7 · Hours in a day"
L["guide_url"] = "https://drive.google.com/file/d/1cjZSHUTLgSCMbQMhV__qAERK77Z8njG8/view"
L["guide"] = guide(
    one="The hour hand goes round the clock 2 times a day, so 12 + 12 = 24 hours: “There are 24 hours in a day. Each time on a clock happens 2 times every day.”",
    dnm="a day is not only the time we are awake: the clock keeps going while we sleep. A new day starts at midnight, not when we wake up.",
    model="A geared clock turned all the way round 2 times, then a day bar from midnight to midnight.",
    avoid="The 24-hour clock (13:00) and a.m. / p.m. (later).",
    strands=["doubles (fluency)", "minutes in an hour (last week)", "counting in 2s (last month)", "subtract (last term)"],
    checks=["Read 8 o'clock.", "60 minutes in an hour.", "Night and day."],
    gate="if reading o'clock is not secure, practice o'clock on a teaching clock before the hour hand goes round.",
    vocab=[("hour", "60 minutes"), ("day", "24 hours, the day and the night"), ("hour hand", "the short hand on a clock")],
    words=["“The clock keeps ticking while you sleep.”", "“Is 8 o'clock now in the morning or at night?”",
           "“How many times does the hour hand go round in a day?”"],
    routine="Turn the hour hand once: 12. Turn it again: 12. 12 + 12 = 24.",
    route=["Recap o'clock and 60 minutes in an hour.", "Turn the hour hand once round: 12 hours.", "Both hands back at 12: is it noon or midnight?",
           "Each time happens 2 times: morning and night.", "Turn again: 12 + 12 = 24.", "Midnight and noon; read a day as a bar."],
    ido_watch=["<b>Says a day is 12 hours:</b> “Turn the hour hand again. Has the day finished?”",
               "<b>Thinks the day starts when we wake up:</b> “The new day starts at midnight.”"],
    talk="Partner A shows a time on a clock. Partner B says 2 things that happen at that time: one in the day, one at night. Swap.",
    wedo_watch=["<b>Adds all 3 parts:</b> “We know 2 parts. Which part is missing?”", "<b>Chooses minutes for sleep:</b> “Is sleep short or long?”"],
    stuck="Use the day bar with the 24 hour marks drawn; count the empty part in 1s.",
    indep="Check every student's first ★ problem within 2 minutes. Clocks and day bar strips at a station. Read each question aloud.",
    skip="Protect: 24 hours, midnight and noon. Leave the bar problem and Explain why until 12 + 12 is secure.",
    exits=["24 hours: knows the fact.", "Midnight: knows when a new day starts."],
    show="Show a clock at 8 o'clock. “When could this be? Tell me 2 times.”",
    stems="“There are 24 hours in a day.” “It could be ___ in the morning or ___ at night.” “A new day starts at midnight.”",
    support="A geared teaching clock, a day bar strip with 24 hour marks, picture cards of the day.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: hour, day, hour hand.",
                      point="A day is 24 hours because the hour hand goes round the 12 numbers 2 times: once for 12 hours, then 12 more.",
                      ell="Turn the hour hand on a real clock. Say “1 hour” at each number. Students echo “hour hand”.",
                      student="“There are 24 hours in a day.” Rehearse: choral, partner, on your own.",
                      tier2="Students turn the hour hand round 2 times and put a cube down for each hour, then count 24 cubes.",
                      watch="Students who think a day is only when they are awake. Response: “The clock keeps going at night.”")

attach(L, {
    "prereq": [
        N("In this problem we read o'clock.", "The minute hand is on 12, the hour hand is on 8.", ["Minute hand on 12: o'clock.", "Hour hand on 8.", "Write 8."],
          "Frame: “It is 8 o'clock.”", "Use a teaching clock.", "Writing 12. Response: “Read the short hand.”", tools=[CL("8:00")]),
        N("In this problem we recall a fact.", "60 minutes in 1 hour.", ["Remember: count in 5s round the clock.", "Circle 60."],
          "Frame: “1 hour is 60 minutes.”", "Count round a clock in 5s.", "Circling 12. Response: “Each number is 5 minutes.”", tools=[CL("12:00")]),
        N("In this problem we find night.", "The moon is up at night.", ["Think: night.", "Circle moon up."], "Gesture: sleep.",
          "Show day and night pictures.", "Circling sun up. Response: “When do we sleep?”"),
    ],
    "ido": [
        N("In this problem we add 2 turns.", "One turn of the hour hand is 12 hours. 2 turns is 24 hours.", ["1 turn: 12.", "2 turns: 12 + 12.", "Write 24."],
          "Frame: “12 and 12 is 24.”", "Put a cube down for each hour.", "Writing 12. Response: “It goes round 2 times.”",
          say="“How many times does the hour hand go round in a day?”", tools=[CL("12:00")]),
        N("In this problem 8 o'clock comes 2 times.", "8 o'clock is in the morning and at night.", ["Read 8 o'clock.", "Morning: circle.", "Night: circle."],
          "Frame: “8 o'clock in the morning and 8 o'clock at night.”", "Picture cards: breakfast and bed.", "Circling only one. Response: “When else is it 8 o'clock?”",
          tools=[CL("8:00")]),
        N("In this problem we name the 2 twelves.", "12 at night is midnight; 12 in the day is noon.", ["Night: midnight.", "Day: noon."],
          "Frame: “Midnight is 12 at night.”", "Picture cards: moon and sun.", "Swapping them. Response: “Mid-night: the middle of the night.”", tools=[CL("12:00")]),
    ],
    "wedo": [
        N("In this problem we find the start of a day.", "A new day starts at midnight.", ["Think: 12 at night.", "Circle b."], "Frame: “A new day starts at midnight.”",
          "Use a day bar.", "Circling 8 in the morning. Response: “The day starts at midnight, not when we wake up.”"),
        N("In this problem we find the hours left.", "10 + 7 = 17 hours used. 24 − 17 = 7 hours left.", ["Add sleep and school: 17.", "24 − 17.", "Write 7."],
          "Frame: “7 hours are left.”", "Count the empty part on a bar of 24 squares.", "Writing 17. Response: “That is the 2 parts. What is left?”",
          tools=[{"k": "bar", "parts": [10, 7, 7]}]),
        N("In this problem we choose a unit.", "Sleep is long, so hours.", ["Think: long or short?", "Circle hours."], "Frame: “We sleep for hours.”",
          "Clap for a second, wait for a minute.", "Circling minutes. Response: “Is sleep short?”"),
        N("In this problem we check Tiny.", "12 hours is one turn. The hour hand turns 2 times: 24.", ["Turn once: 12.", "Turn again.", "Circle False."],
          "Frame: “False. A day is 24 hours.”", "Turn a real clock 2 times.", "Agreeing with Tiny. Response: “Does the day stop at 12?”", tools=[CL("12:00")]),
    ],
    "youdo": [
        N("In this problem we write the fact.", "24 hours.", ["Write 24."], "Frame: “A day is 24 hours.”", "Use 24 cubes.",
          "Writing 12. Response: “2 turns.”", tell="“Remember 12 + 12.”", tools=[CL("12:00")]),
        N("In this problem we find noon.", "Noon is 12 in the day.", ["Think: day.", "Circle a."], "Frame: “Noon is 12 in the day.”",
          "Sun picture card.", "Circling b. Response: “Midnight is at night.”", tell="“Noon: the sun is up.”"),
        N("In this problem we choose a unit.", "A clap is very short: seconds.", ["Clap.", "Circle seconds."], "Frame: “A clap takes 1 second.”",
          "Clap together.", "Circling hours. Response: “Is a clap long?”", tell="“Short or long?”"),
        N("In this problem we add 12 and 12.", "12 + 12 = 24.", ["Double 12.", "Write 24."], "Frame: “Double 12 is 24.”",
          "Use 2 ten rods and 4 cubes.", "Writing 14. Response: “Add the tens.”", tell="“Double 12.”", tools=[NL(0, 30)]),
        N("In this problem the same time happens 2 times.", "We sleep at 2 at night and at half past 10 at night.", ["Read each clock.", "Think: night or day?", "Circle a and c."],
          "Frame: “At 2 at night I am asleep.”", "Picture cards: moon and sun.", "Circling day times. Response: “Are you asleep at school time?”",
          tell="“Each time happens 2 times a day.”", tools=[CL("2:00"), CL("10:30")]),
        N("In this problem we choose a unit.", "A school day is long: hours.", ["Think: long.", "Circle hours."], "Frame: “A school day is hours.”",
          "Look at the class timetable.", "Circling minutes. Response: “Is it more than 1 hour?”", tell="“Long times: hours.”"),
        N("In this problem we find the hours left.", "11 + 6 = 17. 24 − 17 = 7.", ["Add 11 and 6.", "Take it from 24.", "Write 7."],
          "Frame: “7 hours are left.”", "Bar of 24 squares.", "Writing 17. Response: “What is left?”",
          tell="“Find the missing part.”", reveals="Reads a day bar. Skip if overloaded.", tools=[{"k": "bar", "parts": [11, 6, 7]}]),
        N("In this problem we explain why.", "The hour hand goes round 2 times; 12 + 12 = 24.", ["Write 2.", "Write 24."],
          "Frame: “It goes round 2 times.”", "Turn a real clock.", "Writing 1. Response: “Does the day stop at 12?”",
          tell="“Think of the hour hand.”", reveals="Explains 24 hours. Skip if overloaded.", tools=[CL("12:00")]),
    ],
    "exit": [
        N("In this problem we write the fact.", "24 hours.", ["Write 24."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 12. Note it.", reveals="Knows 24 hours."),
        N("In this problem we find a new day.", "Midnight.", ["Circle b."], "Read the question aloud.",
          "Read aloud.", "Circling noon. Note it.", reveals="Knows midnight."),
    ],
})
