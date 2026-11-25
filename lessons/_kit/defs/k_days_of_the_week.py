"""Kindergarten · Days of the week (support block).
Sources: WRM Y1 Summer Block 6 (Time) Step 2 teaching slides, worksheet, answers, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). The 7 days of the week always come in the same order, and the week repeats (after Saturday
comes Sunday again). Yesterday is one day back, tomorrow is one day on. Adapted for Qatar (as the PK lesson "Order and
sequence time"): the week strip starts on Sunday, school days are Sunday to Thursday and the weekend is Friday and
Saturday (WRM: Monday to Friday, weekend Saturday and Sunday). No clocks or months. Pictures are our own week strips.
Test formats: True / False, "circle all that apply". Year build yb45 (24 Nov)."""
from defs._yb45 import (N, attach, finish_warm, guide, gd, wq, Wm, TF, choices, fr, big_boxes, finish, wstrip, rc, MS)
from defs._yb01 import group
from defs._k_w09 import trk

TRK = {"k": "numbertrack", "from": 1, "to": 7}
WEEKEND = '<p class="choices">' + "".join(f'<span class="ch">{d}</span>' for d in ["Sunday", "Friday", "Monday", "Saturday"]) + '</p>'

WARM4 = [
    Wm(wq("How many apples?", group("apple", 9, s=40, per=5), "{B}"), "9", "Count the apples.", "Count", "fluency"),
    Wm(wq("Circle what happens first.", rc(["school", "wake"], s=110)) + choices(["school", "wake up"]), "wake up",
       "What happens first: school or wake up?", "Before and after", "last week"),
    Wm(wq("What comes next?", trk([37, 38, 39, None], cell=64, h=60, fs=30)), "40", "37, 38, 39, ___", "Count to 50", "last month"),
    Wm(wq("Take away.", group("ball", 8, s=40, per=4), "8 − 3 = {B}"), "5", "8 − 3 = ___", "Subtract within 10", "last term"),
]

L = dict(
    id="K_Days_of_the_week", warm_h=30, check_h=48,
    tools=["numbertrack", "numcards", "timer"],
    grade="Kindergarten",
    title="Days of the week",
    ican="I can say the days of the week in order.",
    ccss="K.MD (readiness: time words)",
    wrm="WRM Year 1 · Summer Block 6 · Step 2",
    prereq=[
        dict(q=wq("What number comes <b>after</b> 4?") + choices([3, 5]), a="5", slide="What number comes after 4: 3 or 5?"),
        dict(q=wq("What number comes <b>before</b> 7?") + choices([6, 8]), a="6", slide="What number comes before 7: 6 or 8?"),
        dict(q=wq("How many stars?", group("star", 7, s=40, per=4), "{B}"), a="7", slide="Count the stars."),
    ],
    intro=dict(
        vocab=[("week", "7 days in order"), ("yesterday", "the day before today"), ("tomorrow", "the day after today")],
        svg=wstrip(s=84),
        rule="There are 7 days in a week. They always come in the same order. After Saturday, the week starts again with Sunday.",
        stem="Today is ___. Yesterday was ___. Tomorrow is ___.",
    ),
    ido=[
        dict(prompt="Which day is missing? Circle it.", svg=wstrip(blanks=(2,), s=84), wide=True, work=choices(["Monday", "Tuesday", "Friday"]),
             a="Tuesday"),
        dict(prompt="Today is Wednesday. Circle tomorrow.", svg=wstrip(hl=3, s=84, mark={3: "today"}), wide=True,
             work=choices(["Tuesday", "Thursday"]), a="Thursday"),
    ],
    wedo=[
        dict(prompt="Today is Monday. Circle yesterday.", svg=wstrip(hl=1, s=84, mark={1: "today"}), wide=True, work=choices(["Sunday", "Tuesday"]),
             a="Sunday"),
        dict(prompt="The pink days are the weekend. Circle all the weekend days.", svg=wstrip(s=84), wide=True, work=WEEKEND,
             a="Friday and Saturday"),
        dict(prompt="Tiny says: “After Saturday, the week stops.” Circle True or False.", svg=wstrip(start=4, n=5, s=96), wide=True, work=TF,
             a="False. After Saturday comes Sunday again."),
        dict(prompt="How many days are in a week? Count.", svg=wstrip(s=84), wide=True, work=fr("{B} days"), a="7"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the day <b>after</b> Sunday.", svg=wstrip(n=3, s=110), wide=True, work=choices(["Monday", "Saturday"]), a="Monday"),
        dict(stars=1, prompt="Circle the day <b>before</b> Thursday.", svg=wstrip(start=2, n=4, s=110), wide=True, work=choices(["Wednesday", "Friday"]),
             a="Wednesday"),
        dict(stars=1, prompt="The blue days are school days. Count them.", svg=wstrip(s=84), wide=True, work=fr("{B} school days"), a="5"),
        dict(stars=2, prompt="Which day is missing? Circle it.", svg=wstrip(blanks=(5,), s=84), wide=True, work=choices(["Thursday", "Friday", "Saturday"]),
             a="Friday"),
        dict(stars=2, prompt="Tiny says: “Tuesday comes after Wednesday.” Circle True or False.", svg=wstrip(start=1, n=4, s=110), wide=True, work=TF,
             a="False. Tuesday comes before Wednesday."),
        dict(stars=2, prompt="Circle all the school days.", wide=True,
             work='<p class="choices">' + "".join(f'<span class="ch">{d}</span>' for d in ["Sunday", "Friday", "Tuesday", "Saturday", "Thursday"]) + '</p>',
             a="Sunday, Tuesday, Thursday"),
        dict(stars=3, prompt="Tomorrow is Monday. Circle today.", svg=wstrip(s=84), wide=True, work=choices(["Sunday", "Tuesday"]), a="Sunday"),
        dict(stars=3, prompt="Today is Saturday. Circle tomorrow.", svg=wstrip(start=4, n=4, s=110, hl=6, mark={6: "today"}), wide=True,
             work=choices(["Friday", "Sunday"]), a="Sunday (the week starts again)"),
    ],
    exit=[
        dict(wide=True, prompt="Today is Monday. Circle tomorrow.", svg=wstrip(n=4, s=100, hl=1, mark={1: "today"}), work=choices(["Sunday", "Tuesday"]),
             a="Tuesday"),
        dict(wide=True, prompt="Circle the 2 weekend days.", work=WEEKEND, a="Friday and Saturday"),
    ],
)
L["student_intro"] = "In this lesson we will say the days of the week in order."
finish_warm(L, WARM4, "Give counters for boxes 1 and 4, routine cards for box 2 and a number track for box 3.")

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 6 · Step 2 · Days of the week (adapted to the Qatar school week)"
L["guide_url"] = ""
L["guide"] = guide(
    one="The 7 days of the week always come in the same order and the week repeats: “Today is Monday. Yesterday was Sunday. Tomorrow is Tuesday.”",
    dnm="the week loops: after Saturday comes Sunday. Yesterday is one step back, tomorrow one step on. In Qatar the weekend is Friday and Saturday.",
    model="A week strip that starts on Sunday (school days blue, the weekend pink), with today marked in yellow.",
    avoid="Telling the time and months (later steps).",
    strands=["count (fluency)", "before and after (last week)", "count to 50 (last month)", "subtract within 10 (last term)"],
    checks=["5 comes after 4.", "6 comes before 7.", "7 stars: 7 days in a week."],
    gate="if a student cannot say the days in order, stay on the strip and the days song before yesterday and tomorrow.",
    vocab=[("week", "7 days in order"), ("yesterday", "the day before today"), ("tomorrow", "the day after today")],
    words=["“Which day comes after Monday?”", "“Today is ___. Step back: yesterday. Step on: tomorrow.”", "“What comes after Saturday?”"],
    routine="Sing the days → point along the strip → find today → step back for yesterday → step on for tomorrow → say the stem.",
    route=["The missing day: Monday, ___, Wednesday: Tuesday.", "Today is Wednesday: step on: Thursday."],
    ido_watch=["<b>Mixes yesterday and tomorrow:</b> “Yesterday is behind: step back. Tomorrow is ahead: step on.”",
               "<b>Reads a day name wrongly:</b> “Look at the first sound: Tu- is Tuesday, Th- is Thursday.”"],
    talk="A points to a day and says it. B says “after ___ comes ___.” Swap. Then play “today is ...”.",
    wedo_watch=["<b>Says the week stops at Saturday:</b> “Loop the strip: after Saturday it starts again.”",
                "<b>Weekend = any day off:</b> “The weekend is always Friday and Saturday.”"],
    stuck="Walk along 7 day cards on the floor: step back for yesterday, step on for tomorrow.",
    indep="Check every student's first ★ problem within 2 minutes. A week strip on every desk. Read each problem and every day name aloud.",
    skip="Protect: the order of the days, before and after. Leave the ★★★ (today from tomorrow, Saturday to Sunday) until the order is secure.",
    exits=["Monday → Tuesday: tomorrow on the strip.", "Friday and Saturday: the weekend."],
    show="Show the strip with Wednesday as today. “What was yesterday? What is tomorrow?” (Tuesday, Thursday.)",
    stems="“___ comes before ___.” “___ comes after ___.” “Today is ___, so yesterday was ___ and tomorrow is ___.”",
    support="Day cards, a week strip, the class timetable, a days of the week song.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: week, yesterday and tomorrow.",
                      point="The days always come in the same order, so if we know today we can find yesterday (one back) and tomorrow (one on).",
                      ell="Gesture: point behind for yesterday, in front for tomorrow. Choral read the 7 day cards. Arabic: ams (yesterday), ghadan (tomorrow).",
                      student="“Today is Monday. Yesterday was Sunday. Tomorrow is Tuesday.” Choral, partner, on your own.",
                      tier2="Day cards on the floor: stand on today and step back and on.",
                      watch="Students who swap yesterday and tomorrow. Response: “Yesterday is behind us.”")

attach(L, {
    "prereq": [
        N("In this problem we find the number after 4.", "After means the next number: 5.", ["Count: 3, 4 ...", "Circle 5."], "Gesture: step forward for after.",
          "Number track and a finger.", "Circling 3. Response: “3 is before 4.”", tools=[TRK]),
        N("In this problem we find the number before 7.", "Before means the number just behind: 6.", ["Count: 5, 6, 7.", "Circle 6."],
          "Gesture: step back for before.", "Number track and a finger.", "Circling 8. Response: “8 is after 7.”", tools=[TRK]),
        N("In this problem we count 7 stars.", "There are 7 stars, like the 7 days in a week.", ["Touch and count.", "Write 7."], "Frame: “There are 7 stars.”",
          "Cross off each star.", "Counting a star twice. Response: “Touch, count, cross off.”",
          stuck="Gate: if the days cannot be said in order, sing the days song with the strip first.", tools=[TRK]),
    ],
    "ido": [
        N("In this problem we find the missing day.", "Monday, then Tuesday, then Wednesday: Tuesday is missing.", ["Read the day before the gap.", "Say the next day.", "Circle Tuesday."],
          "Frame: “Tuesday comes after Monday.”", "Sing the days and point.", "Circling Friday. Response: “What comes after Monday?”",
          say="“Which day comes after Monday?”", tools=[TRK]),
        N("In this problem we find tomorrow.", "Today is Wednesday. Tomorrow is one step on: Thursday.", ["Find today (yellow).", "Step on 1 day.", "Circle Thursday."],
          "Frame: “Today is Wednesday. Tomorrow is Thursday.”", "Day cards on the floor.", "Circling Tuesday. Response: “Tomorrow is ahead: step on.”",
          say="“Step on: tomorrow.”", tools=[TRK]),
    ],
    "wedo": [
        N("In this problem we find yesterday.", "Today is Monday. Yesterday is one step back: Sunday.", ["Find today.", "Step back 1 day.", "Circle Sunday."],
          "Frame: “Yesterday was Sunday.”", "Day cards on the floor.", "Circling Tuesday. Response: “Yesterday is behind.”", tools=[TRK]),
        N("In this problem we find the weekend.", "In Qatar the weekend is Friday and Saturday: no school.", ["Find the pink days.", "Circle Friday and Saturday."],
          "Frame: “The weekend is Friday and Saturday.”", "Color the weekend on a strip.", "Circling Sunday. Response: “Do we come to school on Sunday?”",
          tools=[TRK]),
        N("In this problem we check Tiny.", "The week repeats: after Saturday comes Sunday again.", ["Look at the strip.", "What comes after Saturday?", "Circle False."],
          "Frame: “False. After Saturday comes Sunday.”", "Make the strip into a loop.", "Circling True. Response: “What day is it after Saturday?”", tools=[TRK]),
        N("In this problem we count the days.", "There are 7 days in a week.", ["Touch each day.", "Count to 7."], "Frame: “There are 7 days in a week.”",
          "Count with a finger.", "Writing 5. Response: “Count the pink days too.”", tools=[TRK]),
    ],
    "youdo": [
        N("In this problem we find the day after Sunday.", "★ After Sunday comes Monday.", ["Find Sunday.", "Step on 1.", "Circle Monday."],
          "Frame: “Monday comes after Sunday.”", "Point on the strip.", "Circling Saturday. Response: “After means step on.”", tell="“After: step on.”", tools=[TRK]),
        N("In this problem we find the day before Thursday.", "★ Before Thursday is Wednesday.", ["Find Thursday.", "Step back 1.", "Circle Wednesday."],
          "Frame: “Wednesday comes before Thursday.”", "Point on the strip.", "Circling Friday. Response: “Before means step back.”", tell="“Before: step back.”", tools=[TRK]),
        N("In this problem we count the school days.", "★ Sunday to Thursday: 5 school days.", ["Touch each blue day.", "Count to 5."],
          "Frame: “There are 5 school days.”", "Count with a finger.", "Writing 7. Response: “Only the blue days.”", tell="“Count only the blue days.”", tools=[TRK]),
        N("In this problem we find the missing day.", "★★ After Thursday comes Friday.", ["Read the day before the gap.", "Say the next day.", "Circle Friday."],
          "Frame: “Friday comes after Thursday.”", "Sing the days and point.", "Circling Saturday. Response: “What comes after Thursday?”",
          tell="“Say the days in order.”", tools=[TRK]),
        N("In this problem we check Tiny.", "★★ Tuesday comes before Wednesday, not after.", ["Find both days.", "Which is first?", "Circle False."],
          "Frame: “False. Tuesday comes before Wednesday.”", "Point on the strip.", "Circling True. Response: “Which day is first on the strip?”",
          tell="“Look at the strip.”", tools=[TRK]),
        N("In this problem we find all the school days.", "★★ Sunday, Tuesday and Thursday are school days. Friday and Saturday are the weekend.",
          ["Read each day.", "School day? Circle it.", "Check every day."], "Frame: “___ is a school day.”", "Use the strip with colors.",
          "Circling Friday. Response: “Friday is the weekend.”", tell="“Circle all that apply.”", tools=[TRK]),
        N("In this problem we find today from tomorrow.", "★★★ Tomorrow is Monday, so today is one step back: Sunday.", ["Find Monday.", "Step back 1.", "Circle Sunday."],
          "Frame: “Tomorrow is Monday, so today is Sunday.”", "Day cards on the floor.", "Circling Tuesday. Response: “Today comes before tomorrow.”",
          tell="“Today is before tomorrow.”", reveals="Reasons with yesterday, today and tomorrow. Skip if overloaded.", tools=[TRK]),
        N("In this problem the week starts again.", "★★★ After Saturday comes Sunday.", ["Find Saturday.", "Step on: the week starts again.", "Circle Sunday."],
          "Frame: “Tomorrow is Sunday.”", "Make the strip into a loop.", "Circling Friday. Response: “Friday is yesterday.”",
          tell="“After Saturday, start again.”", reveals="Knows the week repeats. Skip if overloaded.", tools=[TRK]),
    ],
    "exit": [
        N("In this problem we find tomorrow.", "Monday → Tuesday.", ["Step on 1 day."], "Read it aloud.", "Read aloud; allow the strip.",
          "Circling Sunday. Note it.", reveals="Finds tomorrow on the strip."),
        N("In this problem we find the weekend.", "Friday and Saturday.", ["Circle 2 days."], "Read each day aloud.", "Read aloud.",
          "Circling Sunday. Note it.", reveals="Knows the weekend."),
    ],
})
big_boxes(L)
finish(L)
