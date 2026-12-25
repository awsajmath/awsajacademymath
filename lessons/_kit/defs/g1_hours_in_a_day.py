"""Grade 1 · Hours in a day (support block).
Sources: WRM Y2 Summer Block 2 (Time) Step 7 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). The hour hand goes around the clock twice in a day: 12 + 12 = 24 hours. A day includes the night.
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
        dict(q=wq("Circle the night.", None, None) + choices(["sun up", "moon up"]), a="moon up", slide="When is it night: sun up or moon up?"),
    ],
    intro=dict(
        vocab=[("hour", "60 minutes"), ("day", "24 hours, the day and the night"), ("hour hand", "the short hand on a clock")],
        svg=day_bar([(12, "night and morning", SLEEP), (12, "afternoon and night", HOME)], whole="1 day = 24 hours"),
        rule="The hour hand goes around the clock 2 times in 1 day. 12 + 12 = 24 hours in a day.",
        stem="There are ___ hours in a day. Each time happens ___ times a day.",
    ),
    ido=[
        dict(prompt="The hour hand goes around 2 times. Add the hours.", svg=labeled([clock(12, 0, r=100), clock(12, 0, r=100)], gap=40),
             work=frs("12 + 12 = {B}", "{B} hours"), a="24; 24 hours",
             notes="The hour hand goes all the way around once: 12 hours. It goes around again: 12 more. 12 + 12 = 24 hours."),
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
        dict(prompt="Khadija says: “A day is 12 hours.” Circle True or False.", svg=None, work=TF + HRS, a="False. 24 hours."),
    ],
    youdo=[
        dict(stars=1, prompt="How many hours in 1 day?", svg=None, work=HRS, a="24 hours"),
        dict(stars=1, prompt="Circle noon.", svg=None, work=mc(["12 in the day", "12 at night"]), a="a) 12 in the day"),
        dict(stars=1, prompt="Circle the unit.", svg=None, work=fr("Clap 1 time: " + '<span class="pick">seconds</span> <span class="pick">minutes</span> <span class="pick">hours</span>'),
             a="seconds"),
        dict(stars=2, prompt="Work it out.", svg=None, work=frs("12 + 12 = {B} hours"), calc=True, a="24"),
        dict(stars=2, prompt="Circle the times at night.", svg=labeled([clock(2, 0, r=90), clock(10, 30, r=90)], gap=40),
             work=mc(["2 at night", "2 in the day", "half past 10 at night", "half past 10 in the morning"]), a="a) and c)"),
        dict(stars=2, prompt="Circle the unit.", svg=None, work=fr("A school day: " + '<span class="pick">seconds</span> <span class="pick">minutes</span> <span class="pick">hours</span>'),
             a="hours"),
        dict(stars=3, wide=True, prompt="Lina sleeps 11 hours. Lina is at school 6 hours. How many hours are left?",
             svg=day_bar([(11, "sleep", SLEEP), (6, "school", SCHOOL), (7, "?", HOME)]), work=HRS, a="7 hours", multistep=True),
        dict(stars=3, wide=True, prompt="Explain why there are 24 hours in a day.", svg=None,
             work=frs("The hour hand goes around {B} times.", "12 + 12 = {B}"), a="2; 24"),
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
    one="The hour hand goes around the clock 2 times a day, so 12 + 12 = 24 hours: “There are 24 hours in a day. Each time on a clock happens 2 times every day.”",
    dnm="a day is not only the time we are awake: the clock keeps going while we sleep. A new day starts at midnight, not when we wake up.",
    model="A geared clock turned all the way around 2 times, then a day bar from midnight to midnight.",
    avoid="The 24-hour clock (13:00) and a.m. / p.m. (later).",
    strands=["doubles (fluency)", "minutes in an hour (last week)", "counting in 2s (last month)", "subtract (last term)"],
    checks=["Read 8 o'clock.", "60 minutes in an hour.", "Night and day."],
    gate="if reading o'clock is not secure, practice o'clock on a teaching clock before the hour hand goes around.",
    vocab=[("hour", "60 minutes"), ("day", "24 hours, the day and the night"), ("hour hand", "the short hand on a clock")],
    words=["“The clock keeps checking off while you sleep.”", "“Is 8 o'clock now in the morning or at night?”",
           "“How many times does the hour hand go around in a day?”"],
    routine="Turn the hour hand once: 12. Turn it again: 12. 12 + 12 = 24.",
    route=["Recap o'clock and 60 minutes in an hour.", "Turn the hour hand once around: 12 hours.", "Both hands back at 12: is it noon or midnight?",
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
                      point="A day is 24 hours because the hour hand goes around the 12 numbers 2 times: once for 12 hours, then 12 more.",
                      ell="Turn the hour hand on a real clock. Say “1 hour” at each number. Students echo “hour hand”.",
                      student="“There are 24 hours in a day.” Rehearse: choral, partner, on your own.",
                      tier2="Students turn the hour hand around 2 times and put a cube down for each hour, then count 24 cubes.",
                      watch="Students who think a day is only when they are awake. Response: “The clock keeps going at night.”")

attach(L, {
    "prereq": [
        N("In this problem we read o'clock.", "The minute hand is on 12, the hour hand is on 8.", ["Minute hand on 12: o'clock.", "Hour hand on 8.", "Write 8."],
          "Frame: “It is 8 o'clock.”", "Use a teaching clock.", "Writing 12. Response: “Read the short hand.”", tools=[CL("8:00")]),
        N("In this problem we recall a fact.", "60 minutes in 1 hour.", ["Remember: count in 5s around the clock.", "Circle 60."],
          "Frame: “1 hour is 60 minutes.”", "Count around a clock in 5s.", "Circling 12. Response: “Each number is 5 minutes.”", tools=[CL("12:00")]),
        N("In this problem we find night.", "The moon is up at night.", ["Think: night.", "Circle moon up."], "Gesture: sleep.",
          "Show day and night pictures.", "Circling sun up. Response: “When do we sleep?”"),
    ],
    "ido": [
        N("In this problem we add 2 turns.", "One turn of the hour hand is 12 hours. 2 turns is 24 hours.", ["1 turn: 12.", "2 turns: 12 + 12.", "Write 24."],
          "Frame: “12 and 12 is 24.”", "Put a cube down for each hour.", "Writing 12. Response: “It goes around 2 times.”",
          say="“How many times does the hour hand go around in a day?”", tools=[CL("12:00")]),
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
        N("In this problem we check Khadija.", "12 hours is one turn. The hour hand turns 2 times: 24.", ["Turn once: 12.", "Turn again.", "Circle False."],
          "Frame: “False. A day is 24 hours.”", "Turn a real clock 2 times.", "Agreeing with Khadija. Response: “Does the day stop at 12?”", tools=[CL("12:00")]),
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
          "Look at the class schedule.", "Circling minutes. Response: “Is it more than 1 hour?”", tell="“Long times: hours.”"),
        N("In this problem we find the hours left.", "11 + 6 = 17. 24 − 17 = 7.", ["Add 11 and 6.", "Take it from 24.", "Write 7."],
          "Frame: “7 hours are left.”", "Bar of 24 squares.", "Writing 17. Response: “What is left?”",
          tell="“Find the missing part.”", reveals="Reads a day bar. Skip if overloaded.", tools=[{"k": "bar", "parts": [11, 6, 7]}]),
        N("In this problem we explain why.", "The hour hand goes around 2 times; 12 + 12 = 24.", ["Write 2.", "Write 24."],
          "Frame: “It goes around 2 times.”", "Turn a real clock.", "Writing 1. Response: “Does the day stop at 12?”",
          tell="“Think of the hour hand.”", reveals="Explains 24 hours. Skip if overloaded.", tools=[CL("12:00")]),
    ],
    "exit": [
        N("In this problem we write the fact.", "24 hours.", ["Write 24."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 12. Note it.", reveals="Knows 24 hours."),
        N("In this problem we find a new day.", "Midnight.", ["Circle b."], "Read the question aloud.",
          "Read aloud.", "Circling noon. Note it.", reveals="Knows midnight."),
    ],
})


# ---- 27 Nov (content gaps): Visual / concrete support and tools on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, BUN, HUND, CLOCK, BARPW, COL  # noqa: E402
_CK = lambda t: CLOCK(t, digital=False, hands=True)
_DAY = NL(0, 24, [0, 12, "12 hours"], [12, 24, "12 hours"], step=1, labels=[0, 6, 12, 18, 24])
_TIMER = {"k": "timer", "label": "Timer: 1 minute"}
_DAYBAR = lambda a, b: BARPW(24, [a, b, "?"], "hours")

add_support(L, {
    "prereq": [
        S(["Set a toy clock to 8 o’clock.", "Point to the short hand: 8. The long hand: 12."], ["Draw a clock face.", "Draw the hour hand to 8, the minute hand to 12."],
          "“The hour hand points to 8: 8 o’clock.”", [_CK("8:00")]),
        S(["Move the minute hand on a toy clock all the way around.", "Count the minutes in 5s: 5, 10 ... 60."], ["Draw a clock. Write 5, 10, 15 ... round the edge.", "All the way around: 60."],
          "“1 hour is 60 minutes.”", [_CK("12:00"), NL(0, 60, step=5, labels=[0, 15, 30, 45, 60])]),
        S(["Show a sun card and a moon card.", "Act it out: sun up, play. Moon up, sleep."], ["Draw a day line: day, then night.", "Put the moon on the night part."],
          "“The moon is up at night.”", [_DAY]),
    ],
    "ido": [
        S(["Turn the hour hand of a toy clock round once: 12 hours.", "Turn it around again: 12 more.", "12 + 12 = 24."], ["Draw 2 clocks: day and night.", "Write 12 under each. 12 + 12 = 24."],
          "“The hour hand goes around 2 times in 1 day.”", [_CK("12:00"), _DAY]),
        S(["Set a toy clock to 8.", "Say: 8 in the morning, I go to school.", "Say: 8 at night, I go to bed."], ["Draw a day line 0 to 24.", "Mark 8 in the morning and 8 at night."],
          "“The clock shows 8 two times each day.”", [_CK("8:00"), NL(0, 24, step=1, labels=[0, 8, 12, 20, 24], marks=[8, 20])]),
        S(["Set a toy clock to 12.", "12 at night: midnight, we sleep.", "12 in the day: noon, we eat lunch."], ["Draw a day line.", "Mark midnight at the start and noon in the middle."],
          "“Midnight is 12 at night. Noon is 12 in the day.”", [_CK("12:00"), _DAY]),
    ],
    "wedo": [
        S(["Set a toy clock to 12.", "Act out midnight: sleeping, a new day starts."], ["Draw a day line.", "Mark midnight at 0: the start."], "“A new day starts at midnight.”", [_CK("12:00"), _DAY]),
        S(["Make a train of 24 cubes: 1 day.", "Take 10 for sleep and 7 for school.", "Count the rest: 7."], ["Draw a bar of 24.", "Mark 10 and 7. The rest is 7."],
          "“Take the hours we know from 24.”", [_DAYBAR(10, 7), NL(0, 24, [24, 14, "−10"], [14, 7, "−7"], labels=[0, 7, 14, 24])]),
        S(["Act it out: a clap (1 second), a song (minutes), a night of sleep (hours).", "Which one is long? Sleep."], ["Draw 3 bars: short, middle, long.", "Write seconds, minutes, hours."],
          "“Sleep at night takes hours.”", [_TIMER, _DAY]),
        S(["Turn the hour hand of a toy clock round 2 times.", "Count: 12, then 24."], ["Draw 2 clocks. Write 12 under each.", "12 + 12 = 24, not 12."], "“A day is 24 hours: 12 day and 12 night.”",
          [_CK("12:00"), _DAY]),
    ],
    "youdo": [
        S(["Turn the hour hand around 2 times.", "12 + 12 = 24."], ["Draw a day line 0 to 24."], "“1 day is 24 hours.”", [_CK("12:00"), _DAY]),
        S(["Set a toy clock to 12.", "Act out lunch time: noon."], ["Draw a day line.", "Mark noon in the middle."], "“Noon is 12 in the day.”", [_CK("12:00"), _DAY]),
        S(["Clap 1 time. Use a timer: 1 second.", "It is very short."], ["Draw a short bar for seconds.", "Draw long bars for minutes and hours."], "“A clap takes 1 second.”", [_TIMER]),
        S(["Make 2 trains of 12 cubes.", "Join them: 24."], ["Draw a number line.", "Start at 12. Jump 12: 24."], "“12 + 12 = 24.”", [NL(0, 30, [12, 24, "+12"]), TF(10, 2)]),
        S(["Set a toy clock to 2, then to half past 10.", "Ask: at night or in the day? Night: asleep."], ["Draw a day line.", "Mark 2 at night and half past 10 at night."],
          "“At night we sleep.”", [_CK("2:00"), _CK("10:30"), _DAY]),
        S(["Act out a school day.", "It is longer than a song: hours."], ["Draw 3 bars: short, middle, long.", "A school day is the long one."], "“A school day takes hours.”", [_TIMER, _DAY]),
        S(["Make a train of 24 cubes: 1 day.", "Take 11 for sleep and 6 for school.", "Count the rest: 7."], ["Draw a bar of 24.", "Mark 11 and 6. The rest is 7."],
          "“Take the hours we know from 24.”", [_DAYBAR(11, 6), NL(0, 24, [24, 13, "−11"], [13, 7, "−6"], labels=[0, 7, 13, 24])]),
        S(["Turn the hour hand round once: 12 hours.", "Round again: 12 more."], ["Draw 2 clocks. Write 12 under each.", "12 + 12 = 24."], "“2 times around: 24 hours.”", [_CK("12:00"), _DAY]),
    ],
    "exit": [
        S(["Turn the hour hand around 2 times.", "12 + 12 = 24."], ["Draw a day line 0 to 24."], "“1 day is 24 hours.”", [_CK("12:00"), _DAY]),
        S(["Set a toy clock to 12.", "Act out midnight: a new day starts."], ["Draw a day line.", "Mark midnight at 0."], "“A new day starts at midnight.”", [_CK("12:00"), _DAY]),
    ],
})

warm_guides(L, [
    W("In this box we add 12 and 12.", ["12 + 12 is double 12.", "Add the tens: 10 + 10 = 20.", "Add the ones: 2 + 2 = 4. Write 24."], "Double 12 is 24.",
      "Frame: “12 + 12 = ___.”", "Build 12 twice with rods and cubes.", "Writing 14. Response: “Add the tens too.”", [BUN(12), COL("+", 12, 12)],
      S(["Build 12 twice with rods and cubes.", "Push them together: 2 rods and 4 cubes."], ["Draw 1 stick and 2 dots, twice.", "Count: 24."], "“12 and 12 is 24.”", [BUN(24), COL("+", 12, 12)])),
    W("In this box we say the minutes in 1 hour.", ["The minute hand goes all the way around.", "Count in 5s: 5, 10 ... 60.", "Write 60 minutes."], "1 hour = 60 minutes.",
      "Frame: “1 hour is ___ minutes.”", "Move the minute hand on a toy clock.", "Writing 12 or 100. Response: “Count in 5s around the clock.”", [_CK("12:00")],
      S(["Move the minute hand around a toy clock.", "Count in 5s at each number: 60."], ["Draw a clock. Write 5, 10 ... 60 round it."], "“All the way around is 60 minutes.”", [_CK("12:00")])),
    W("In this box we count in 2s.", ["Say 18, 20, 22.", "Add 2 each time.", "Next is 24."], "Counting in 2s: 2 more each time.",
      "Frame: “After 22 comes ___.”", "Use a hundred square.", "Writing 23. Response: “We count in 2s.”", [NL(16, 26, [18, 20, "+2"], [20, 22, "+2"], [22, 24, "+2"]), HUND([18, 20, 22, 24])],
      S(["Put out pairs of cubes.", "Count on in 2s from 18: 20, 22, 24."], ["Draw jumps of 2 on a number line.", "Write each number."], "“2 more each time.”",
        [NL(16, 26, [18, 20, "+2"], [20, 22, "+2"], [22, 24, "+2"])])),
    W("In this box we take 10 from 24.", ["24 is 2 tens and 4 ones.", "Take 1 ten away: 1 ten.", "The ones stay 4: 14."], "Take 10: the tens digit goes down 1.",
      "Frame: “10 less than 24 is ___.”", "Build 24 and take 1 rod.", "Writing 23 (took 1). Response: “10 is 1 ten.”", [BUN(24), HUND([24, 14])],
      S(["Build 24 with rods and cubes.", "Take away 1 rod. Count: 14."], ["Find 24 on a hundred square.", "Go up 1 row: 14."], "“Only the tens change.”", [BUN(14), HUND([24, 14])])),
])


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "bundles", "tens": 1, "ones": 2}, {"k": "column", "op": "+", "a": 12, "b": 12}, {"k": "base10", "a": 12, "b": 12, "op": "+", "cols": ["T", "O"], "answer": 24}],
        [{"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "clock", "time": "12:00", "digital": True}],
        [{"k": "numberline", "from": 16, "to": 26, "jumps": [[18, 20, "+2"], [20, 22, "+2"], [22, 24, "+2"]]}, {"k": "hundred", "shade": [18, 20, 22, 24]}, {"k": "numbertrack", "from": 16, "to": 26}],
        [{"k": "bundles", "tens": 2, "ones": 4}, {"k": "hundred", "shade": [24, 14]}, {"k": "base10", "a": 24, "b": 10, "op": "-", "cols": ["T", "O"], "answer": 14}],
    ],
    "prereq": [
        [{"k": "clock", "time": "8:00", "digital": False, "hands": True}, {"k": "clock", "time": "8:00", "digital": True}],
        [{"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": [0, 15, 30, 45, 60]}],
        [{"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 6, 12, 18, 24], "jumps": [[0, 12, "12 hours"], [12, 24, "12 hours"]]}, {"k": "sequencecards", "cards": ["wake up", "school", "lunch", "bed"], "slots": ["First", "Then", "Next", "Last"]}],
    ],
    "ido": [
        [{"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 6, 12, 18, 24], "jumps": [[0, 12, "12 hours"], [12, 24, "12 hours"]]}],
        [{"k": "clock", "time": "8:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 8, 12, 20, 24], "marks": [8, 20]}],
        [{"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 6, 12, 18, 24], "jumps": [[0, 12, "12 hours"], [12, 24, "12 hours"]]}],
    ],
    "wedo": [
        [{"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 6, 12, 18, 24], "jumps": [[0, 12, "12 hours"], [12, 24, "12 hours"]]}],
        [{"k": "numberline", "from": 0, "to": 24, "labels": [0, 7, 14, 24], "jumps": [[24, 14, "−10"], [14, 7, "−7"]]}, {"k": "bar", "parts": [10, 7, 7]}, {"k": "partwhole", "whole": 24, "parts": [10, 7, "?"]}],
        [{"k": "clock", "time": "12:00"}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 6, 12, 18, 24], "jumps": [[0, 12, "12 hours"], [12, 24, "12 hours"]]}, {"k": "timer", "label": "Timer: 1 minute"}],
        [{"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 6, 12, 18, 24], "jumps": [[0, 12, "12 hours"], [12, 24, "12 hours"]]}],
    ],
    "youdo": [
        [{"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 6, 12, 18, 24], "jumps": [[0, 12, "12 hours"], [12, 24, "12 hours"]]}],
        [{"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 6, 12, 18, 24], "jumps": [[0, 12, "12 hours"], [12, 24, "12 hours"]]}],
        [{"k": "clock", "time": "12:00"}, {"k": "timer", "label": "Timer: 1 minute"}],
        [{"k": "numberline", "from": 0, "to": 30}, {"k": "tenframe", "count": 10, "frames": 2, "count2": 2}, {"k": "base10", "a": 12, "b": 12, "op": "+", "cols": ["T", "O"]}],
        [{"k": "clock", "time": "2:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 6, 12, 18, 24], "jumps": [[0, 12, "12 hours"], [12, 24, "12 hours"]]}, {"k": "fractioncircles", "den": 2, "shaded": 1}],
        [{"k": "clock", "time": "12:00"}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 6, 12, 18, 24], "jumps": [[0, 12, "12 hours"], [12, 24, "12 hours"]]}, {"k": "timer", "label": "Timer: 1 minute"}],
        [{"k": "numberline", "from": 0, "to": 24, "labels": [0, 7, 13, 24], "jumps": [[24, 13, "−11"], [13, 7, "−6"]]}, {"k": "bar", "parts": [11, 6, 7]}, {"k": "partwhole", "whole": 24, "parts": [11, 6, "?"]}],
        [{"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 6, 12, 18, 24], "jumps": [[0, 12, "12 hours"], [12, 24, "12 hours"]]}],
    ],
    "exit": [
        [{"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 6, 12, 18, 24], "jumps": [[0, 12, "12 hours"], [12, 24, "12 hours"]]}],
        [{"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 6, 12, 18, 24], "jumps": [[0, 12, "12 hours"], [12, 24, "12 hours"]]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "base10", "a": 12, "b": 12, "op": "+", "cols": ["T", "O"], "answer": 24}, {"k": "bundles", "tens": 2, "ones": 4}),
        ({"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "clock", "time": "12:00", "digital": True}),
        ({"k": "numberline", "from": 16, "to": 26, "jumps": [[18, 20, "+2"], [20, 22, "+2"], [22, 24, "+2"]]}, {"k": "hundred", "shade": [18, 20, 22, 24]}),
        ({"k": "base10", "a": 24, "b": 10, "op": "-", "cols": ["T", "O"], "answer": 14}, {"k": "hundred", "shade": [24, 14]}),
    ],
    "prereq": [
        ({"k": "clock", "time": "8:00", "digital": False, "hands": True}, {"k": "clock", "time": "8:00", "digital": True}),
        ({"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "clock", "time": "12:00", "digital": True}),
        ({"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 6, 12, 18, 24], "jumps": [[0, 12, "12 hours"], [12, 24, "12 hours"]]}, {"k": "sequencecards", "cards": ["wake up", "school", "lunch", "bed"], "slots": ["First", "Then", "Next", "Last"]}),
    ],
    "ido": [
        ({"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "clock", "time": "12:00", "digital": True}),
        ({"k": "clock", "time": "8:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 8, 12, 20, 24], "marks": [8, 20]}),
        ({"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 6, 12, 18, 24], "jumps": [[0, 12, "12 hours"], [12, 24, "12 hours"]]}),
    ],
    "wedo": [
        ({"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 6, 12, 18, 24], "jumps": [[0, 12, "12 hours"], [12, 24, "12 hours"]]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 24, "parts": [10, 7, "?"], "unit": "hours"}, {"k": "bar", "parts": [10, 7, 7]}),
        ({"k": "timer", "label": "Timer: 1 minute"}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 6, 12, 18, 24], "jumps": [[0, 12, "12 hours"], [12, 24, "12 hours"]]}),
        ({"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "clock", "time": "12:00", "digital": True}),
    ],
    "youdo": [
        ({"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 6, 12, 18, 24], "jumps": [[0, 12, "12 hours"], [12, 24, "12 hours"]]}),
        ({"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 6, 12, 18, 24], "jumps": [[0, 12, "12 hours"], [12, 24, "12 hours"]]}),
        ({"k": "timer", "label": "Timer: 1 minute"}, {"k": "clock", "time": "12:00"}),
        ({"k": "numberline", "from": 0, "to": 30, "jumps": [[12, 24, "+12"]]}, {"k": "numberline", "from": 0, "to": 30}),
        ({"k": "clock", "time": "2:00", "digital": False, "hands": True}, {"k": "fractioncircles", "den": 2, "shaded": 1}),
        ({"k": "timer", "label": "Timer: 1 minute"}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 6, 12, 18, 24], "jumps": [[0, 12, "12 hours"], [12, 24, "12 hours"]]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 24, "parts": [11, 6, "?"], "unit": "hours"}, {"k": "bar", "parts": [11, 6, 7]}),
        ({"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "clock", "time": "12:00", "digital": True}),
    ],
    "exit": [
        ({"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 6, 12, 18, 24], "jumps": [[0, 12, "12 hours"], [12, 24, "12 hours"]]}),
        ({"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 6, 12, 18, 24], "jumps": [[0, 12, "12 hours"], [12, 24, "12 hours"]]}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 12 + 12 with your number cards.', choices=[23, 24, 25], answer=24, correct_when='Shows 24 (the number cards): 24', tool={'k': 'bundles', 'tens': 1, 'ones': 2}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[59, 60, 61], answer=60, correct_when='Shows 60 (the number cards): 60 minutes', tool={'k': 'clock', 'time': '12:00', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[22, 24, 26], answer=24, correct_when='Shows 24 (the number cards): 24', tool={'k': 'numberline', 'from': 16, 'to': 26, 'jumps': [[18, 20, '+2'], [20, 22, '+2'], [22, 24, '+2']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 24 − 10 with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14', tool={'k': 'bundles', 'tens': 2, 'ones': 4}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'clock', 'time': '8:00', 'digital': False, 'hands': True}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[12, 60, 100], answer=60, correct_when='Points to or taps 60: 60', tool={'k': 'clock', 'time': '12:00', 'digital': False, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['sun up', 'moon up'], answer='moon up', correct_when='Points to or taps moon up: moon up', tool={'k': 'numberline', 'from': 0, 'to': 24, 'step': 1, 'labels': [0, 6, 12, 18, 24], 'jumps': [[0, 12, '12 hours'], [12, 24, '12 hours']]}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '12 + 12 = ___.', 'choices': [23, 24, 25], 'answer': 24, 'card': 'number'}, {'prompt': '___ hours.', 'choices': [23, 24, 25], 'answer': 24, 'card': 'number'}], correct_when='Says 24 and 24 (or holds up the cards): 24; 24 hours', tool={'k': 'clock', 'time': '12:00', 'digital': False, 'hands': True}),
        dict(mode='point', prompt='Point to the 2 times this clock shows in 1 day.', correct_when='Points to 8 in the morning and 8 at night', tool={'k': 'clock', 'time': '8:00', 'digital': False, 'hands': True}),
        dict(mode='say', prompt='Tell me the answer.', frame='12 at night is ___., 12 in the day is ___.', correct_when='Says it (or points while the adult says it): midnight; noon', tool={'k': 'clock', 'time': '12:00', 'digital': False, 'hands': True}),
    ],
    "wedo": [
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['noon', 'midnight', '8 in the morning'], answer='midnight', correct_when='Points to or taps midnight: b) midnight', tool={'k': 'clock', 'time': '12:00', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7 hours', tool={'k': 'numberline', 'from': 0, 'to': 24, 'labels': [0, 7, 14, 24], 'jumps': [[24, 14, '−10'], [14, 7, '−7']]}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['seconds', 'minutes', 'hours'], answer='hours', correct_when='Points to or taps hours: hours', tool={'k': 'clock', 'time': '12:00'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 24 hours.', tool={'k': 'clock', 'time': '12:00', 'digital': False, 'hands': True}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[23, 24, 25], answer=24, correct_when='Shows 24 (the number cards): 24 hours', tool={'k': 'clock', 'time': '12:00', 'digital': False, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['12 in the day', '12 at night'], answer='12 in the day', correct_when='Points to or taps 12 in the day: a) 12 in the day', tool={'k': 'clock', 'time': '12:00', 'digital': False, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['seconds', 'minutes', 'hours'], answer='seconds', correct_when='Points to or taps seconds: seconds', tool={'k': 'clock', 'time': '12:00'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[23, 24, 25], answer=24, correct_when='Shows 24 (the number cards): 24', tool={'k': 'numberline', 'from': 0, 'to': 30}),
        dict(mode='tap', card='word', prompt='Point to the times at night.', choices=['2 at night', '2 in the day', 'half past 10 at night', 'half past 10 in the morning'], answers=['2 at night', 'half past 10 at night'], correct_when='Points to a) and c)', tool={'k': 'clock', 'time': '2:00', 'digital': False, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['seconds', 'minutes', 'hours'], answer='hours', correct_when='Points to or taps hours: hours', tool={'k': 'clock', 'time': '12:00'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many hours on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7 hours', tool={'k': 'numberline', 'from': 0, 'to': 24, 'labels': [0, 7, 13, 24], 'jumps': [[24, 13, '−11'], [13, 7, '−6']]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'The hour hand goes around ___ times.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '12 + 12 = ___.', 'choices': [23, 24, 25], 'answer': 24, 'card': 'number'}], correct_when='Says 2 and 24 (or holds up the cards): 2; 24', tool={'k': 'clock', 'time': '12:00', 'digital': False, 'hands': True}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[23, 24, 25], answer=24, correct_when='Shows 24 (the number cards): 24 hours', tool={'k': 'clock', 'time': '12:00', 'digital': False, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['noon', 'midnight'], answer='midnight', correct_when='Points to or taps midnight: b) midnight', tool={'k': 'clock', 'time': '12:00', 'digital': False, 'hands': True}),
    ],
})
