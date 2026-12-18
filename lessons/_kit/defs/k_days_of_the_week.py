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
        dict(prompt="Badr says: “After Saturday, the week stops.” Circle True or False.", svg=wstrip(start=4, n=5, s=96), wide=True, work=TF,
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
        dict(stars=2, prompt="Khadija says: “Tuesday comes after Wednesday.” Circle True or False.", svg=wstrip(start=1, n=4, s=110), wide=True, work=TF,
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
        N("In this problem we check Badr.", "The week repeats: after Saturday comes Sunday again.", ["Look at the strip.", "What comes after Saturday?", "Circle False."],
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
        N("In this problem we check Khadija.", "★★ Tuesday comes before Wednesday, not after.", ["Find both days.", "Which is first?", "Circle False."],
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


# ---------- QA qw1 (27 Nov): tools preloaded, visual / concrete support cards, warm-up teacher notes ----------
from lessons import _gd as _lgd

DAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]


def CAL(*days, label=None):      # a week calendar that starts on Sunday (the 1st), with these days highlighted (8 = next Sunday)
    hl = [d if isinstance(d, int) else DAYS.index(d) + 1 for d in days]
    return {"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": hl, "weekStart": "Sunday",
            "label": label or ("Calendar: " + ", ".join(DAYS[(h - 1) % 7] for h in hl))}


def _set(p, **upd):
    kw = dict(getattr(p.get("guide"), "kw", None) or {})
    assert kw, p.get("prompt") or p.get("q")
    kw.update(upd); p["guide"] = gd(**kw)


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def step(day, n, word):          # 1 day on (n=1) or back (n=-1) from day
    i = DAYS.index(day); ans = DAYS[(i + n) % 7]
    return _S([f"Lay 7 day cards in a line, Sunday first. Join the ends into a ring.", f"Stand a counter on {day}.",
               f"{word.capitalize()}: move the counter 1 card {'on' if n > 0 else 'back'}.", f"Read the card: {ans}."],
              ["Point to the week strip, day by day, from Sunday.", f"Draw an arrow from {day} {'to the next day' if n > 0 else 'to the day before'}: {ans}."],
              f"“The days always come in the same order. {word.capitalize()} is 1 day {'after' if n > 0 else 'before'}, so it is {ans}.”",
              [CAL(day, DAYS[(i + n) % 7] if (i + n) >= 0 else 7)])


def missing(day):
    i = DAYS.index(day)
    return _S(["Lay the 7 day cards in order. Turn one card face down.", "Say the days aloud, touching each card.", f"Say the missing one: {day}. Turn it over."],
              [f"Read the strip: {DAYS[i - 1]}, ___, {DAYS[(i + 1) % 7]}.", f"The day between them is {day}."],
              f"“The days are always in the same order, so the gap must be the day after {DAYS[i - 1]}: {day}.”", [CAL(day)])


WK = _S(["Use 7 day cards: 5 blue (Sunday to Thursday) and 2 pink (Friday, Saturday).", "Put the pink cards in a pile: the weekend.", "Read them: Friday, Saturday."],
        ["Color the weekend days pink on a week strip.", "Ring the pink days."], "“In Qatar we go to school Sunday to Thursday. Friday and Saturday are the weekend.”",
        [CAL("Friday", "Saturday", label="Calendar: weekend")])
SCH = _S(["Use 7 day cards. Put the blue school days in a line: Sunday to Thursday.", "Touch and count: 1, 2, 3, 4, 5."], ["Color the school days blue on a week strip. Count them: 5."],
         "“School days are Sunday, Monday, Tuesday, Wednesday and Thursday: 5 days.”", [CAL("Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", label="Calendar: school days")])

for p, s in zip(L["prereq"], [
    _S(["Lay number cards 1 to 7. Finger on 4.", "Step 1 on: 5."], ["Number track 1 to 7: draw an arrow from 4 to the next box."], "“After 4 comes 5. After is the next one.”",
       [{"k": "numbertrack", "from": 1, "to": 7, "marker": 4}]),
    _S(["Lay number cards 1 to 7. Finger on 7.", "Step 1 back: 6."], ["Number track 1 to 7: draw an arrow from 7 back 1 box."], "“Before 7 comes 6. Before is the one just behind.”",
       [{"k": "numbertrack", "from": 1, "to": 7, "marker": 7}]),
    _S(["Put a counter on each star.", "Count the counters as you move them: 1 to 7."], ["Draw a dot on each star as you count: 4 and 3."], "“The last number tells how many: 7. A week has 7 days too.”",
       [{"k": "objects", "kind": "star", "n": 7}]),
]): _set(p, support=s, tools=s["tools"])
for p, s in zip(L["ido"], [missing("Tuesday"), step("Wednesday", 1, "tomorrow")]): _set(p, support=s, tools=s["tools"])
w3 = _S(["Lay the 7 day cards in a line, Sunday to Saturday.", "Bend the line into a ring: Saturday touches Sunday.", "Walk a counter past Saturday: Sunday again."],
        ["Draw the week as a circle with 7 days.", "Draw an arrow from Saturday to Sunday."], "“The week does not stop. After Saturday, a new week starts with Sunday.”", [CAL("Saturday", 8)])
w4 = _S(["Lay 7 day cards. Touch each card and count: 1 to 7."], ["Point to each day on the strip and count. Write 7."], "“A week is always 7 days, Sunday to Saturday.”",
        [CAL(*range(1, 8), label="Calendar: 1 week")])
for p, s in zip(L["wedo"], [step("Monday", -1, "yesterday"), WK, w3, w4]): _set(p, support=s, tools=s["tools"])
y7 = _S(["Lay the 7 day cards. Put a counter on Monday (tomorrow).", "Today is 1 day before tomorrow: move the counter back 1.", "Read the card: Sunday."],
        ["Write “tomorrow” under Monday on the strip.", "Draw an arrow back 1 day: Sunday is today."], "“Today comes just before tomorrow. 1 day before Monday is Sunday.”", [CAL("Sunday", "Monday")])
for p, s in zip(L["youdo"], [step("Sunday", 1, "the day after"), step("Thursday", -1, "the day before"), SCH, missing("Friday"),
                            _S(["Lay day cards: Monday, Tuesday, Wednesday, Thursday.", "Point: Tuesday comes first, then Wednesday."],
                               ["On the strip, draw an arrow from Tuesday to Wednesday."], "“Tuesday is before Wednesday, so Khadija is not right.”", [CAL("Tuesday", "Wednesday")]),
                            SCH, y7, step("Saturday", 1, "tomorrow")]): _set(p, support=s, tools=s["tools"])
_set(L["youdo"][7], tools=[CAL("Saturday", 8)]); L["youdo"][7]["guide"].kw["support"]["tools"] = [CAL("Saturday", 8)]; _set(L["youdo"][7])
for p, s in zip(L["exit"], [step("Monday", 1, "tomorrow"), WK]): _set(p, support=s, tools=s["tools"])

L["warm4_guides"] = [
    _lgd(intro="In this box we count the apples.", steps=["Touch each apple once.", "Count: 1 to 9.", "Write 9."], point="The last number we say is how many apples.",
         ell="Frame: “There are ___ apples.”", tier2="Put a counter on each apple, then count the counters.", watch="Counting an apple twice. Response: “Touch each one once.”",
         tools=[{"k": "objects", "kind": "apple", "n": 9}],
         support=_S(["Put 9 counters in a line.", "Move each one as you count."], ["Draw a dot on each apple: 5 on top, 4 below."], "“The last number tells how many: 9.”",
                    [{"k": "objects", "kind": "apple", "n": 9}, {"k": "tenframe", "count": 9}])),
    _lgd(intro="In this box we find what happens first.", steps=["Look at both pictures.", "Which do we do earlier?", "Circle wake up."], point="We wake up before we go to school: first is earlier.",
         ell="Frame: “First, I ___.”", tier2="Act it out: wake up, then walk to school.", watch="Circling school. Response: “Can we go to school before we wake up?”",
         tools=[{"k": "numcards", "from": 1, "to": 2, "label": "Order cards 1, 2"}],
         support=_S(["Act out: wake up, then go to school.", "Put the wake up card first, the school card next."], ["Write 1 under wake up and 2 under school."],
                    "“We wake up earlier, so it is first.”", [{"k": "numcards", "from": 1, "to": 2, "label": "Order cards 1, 2"}])),
    _lgd(intro="In this box we find the number after 39.", steps=["Read 37, 38, 39.", "Say the next number: 40.", "Write 40."], point="After 39 the ones are full: 4 tens make forty.",
         ell="Frame: “After 39 comes ___.”", tier2="Count along a number track with a finger.", watch="Writing 30 or 310. Response: “39, then a new ten: forty.”",
         tools=[{"k": "numbertrack", "from": 35, "to": 42, "marker": 39}],
         support=_S(["Show 39 as 3 ten rods and 9 cubes.", "Add 1 cube: 10 cubes make a new ten.", "Now 4 tens: 40."], ["Number track 37 to 40: step 1 right from 39."],
                    "“10 ones make a new ten. 4 tens is 40.”", [{"k": "numbertrack", "from": 35, "to": 42, "marker": 39}, {"k": "bundles", "tens": 3, "ones": 9}])),
    _lgd(intro="In this box we take 3 away from 8.", steps=["Count 8 balls.", "Cross out 3.", "Count what is left: 5.", "Write 5."], point="Take away: 8 take away 3 leaves 5.",
         ell="Frame: “8 take away 3 is ___.”", tier2="Use 8 real counters and move 3 away.", watch="Writing 11 (adding). Response: “Take away makes it smaller.”",
         tools=[{"k": "tenframe", "count": 8}],
         support=_S(["Put 8 counters on a ten frame.", "Take 3 away.", "Count what is left: 5."], ["Draw 8 dots. Cross out 3. Count the rest."],
                    "“We take 3 away, so there are fewer: 5 are left.”", [{"k": "tenframe", "count": 8}, {"k": "fingers", "n": 8}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "objects", "kind": "apple", "n": 9}, {"k": "countmat", "n": 9, "kind": "apple", "layout": "scatter"}, {"k": "tenframe", "count": 9}],
        [{"k": "numcards", "from": 1, "to": 2, "label": "Order cards 1, 2"}, {"k": "numbertrack", "from": 1, "to": 2}, {"k": "numberline", "from": 1, "to": 2, "labels": "all"}],
        [{"k": "numbertrack", "from": 35, "to": 42, "marker": 39}, {"k": "numberline", "from": 35, "to": 42, "labels": "all", "marks": [39]}, {"k": "numcards", "from": 35, "to": 42}],
        [{"k": "tenframe", "count": 8}, {"k": "numberline", "from": 3, "to": 9, "labels": "all", "marks": [8], "jumps": [[8, 5, "-3"]]}, {"k": "dotcards", "n": 8, "layout": "frame"}],
    ],
    "prereq": [
        [{"k": "numbertrack", "from": 1, "to": 7, "marker": 4}, {"k": "numberline", "from": 1, "to": 7, "labels": "all", "marks": [4]}, {"k": "numcards", "from": 1, "to": 7}],
        [{"k": "numbertrack", "from": 1, "to": 7, "marker": 7}, {"k": "numberline", "from": 1, "to": 7, "labels": "all", "marks": [7]}, {"k": "numcards", "from": 1, "to": 7}],
        [{"k": "objects", "kind": "star", "n": 7}, {"k": "countmat", "n": 7, "kind": "star", "layout": "scatter"}, {"k": "tenframe", "count": 7}],
    ],
    "ido": [
        [{"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [3], "weekStart": "Sunday", "label": "Calendar: Tuesday"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week", "find": "Tuesday"}, {"k": "numcards", "from": 1, "to": 7}],
        [{"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [4, 5], "weekStart": "Sunday", "label": "Calendar: Wednesday, Thursday"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week", "find": "Thursday"}, {"k": "numcards", "from": 1, "to": 7}],
    ],
    "wedo": [
        [{"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [2, 1], "weekStart": "Sunday", "label": "Calendar: Monday, Sunday"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week", "find": "Sunday"}, {"k": "numcards", "from": 1, "to": 7}],
        [{"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [6, 7], "weekStart": "Sunday", "label": "Calendar: weekend"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week", "find": "Friday"}, {"k": "numcards", "from": 1, "to": 7}],
        [{"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [7, 8], "weekStart": "Sunday", "label": "Calendar: Saturday, Sunday"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week"}, {"k": "numcards", "from": 1, "to": 7}],
        [{"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [1, 2, 3, 4, 5, 6, 7], "weekStart": "Sunday", "label": "Calendar: 1 week"}, {"k": "tenframe", "count": 7}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week"}],
    ],
    "youdo": [
        [{"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [1, 2], "weekStart": "Sunday", "label": "Calendar: Sunday, Monday"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week", "find": "Monday"}, {"k": "numcards", "from": 1, "to": 7}],
        [{"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [5, 4], "weekStart": "Sunday", "label": "Calendar: Thursday, Wednesday"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week", "find": "Wednesday"}, {"k": "numcards", "from": 1, "to": 7}],
        [{"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [1, 2, 3, 4, 5], "weekStart": "Sunday", "label": "Calendar: school days"}, {"k": "tenframe", "count": 5}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week"}],
        [{"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [6], "weekStart": "Sunday", "label": "Calendar: Friday"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week", "find": "Friday"}, {"k": "numcards", "from": 1, "to": 7}],
        [{"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [3, 4], "weekStart": "Sunday", "label": "Calendar: Tuesday, Wednesday"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week"}, {"k": "numcards", "from": 1, "to": 7}],
        [{"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [1, 2, 3, 4, 5], "weekStart": "Sunday", "label": "Calendar: school days"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week", "find": "Sunday"}, {"k": "numcards", "from": 1, "to": 7}],
        [{"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [1, 2], "weekStart": "Sunday", "label": "Calendar: Sunday, Monday"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week", "find": "Sunday"}, {"k": "numcards", "from": 1, "to": 7}],
        [{"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [7, 8], "weekStart": "Sunday", "label": "Calendar: Saturday, Sunday"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week", "find": "Sunday"}, {"k": "numcards", "from": 1, "to": 7}],
    ],
    "exit": [
        [{"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [2, 3], "weekStart": "Sunday", "label": "Calendar: Monday, Tuesday"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week", "find": "Tuesday"}, {"k": "numcards", "from": 1, "to": 7}],
        [{"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [6, 7], "weekStart": "Sunday", "label": "Calendar: weekend"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week", "find": "Friday"}, {"k": "numcards", "from": 1, "to": 7}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "countmat", "n": 9, "kind": "counter", "layout": "line"}, {"k": "counters", "n": 5}),
        ({"k": "numcards", "from": 1, "to": 2, "label": "Order cards 1, 2"}, {"k": "numbertrack", "from": 1, "to": 2}),
        ({"k": "bundles", "tens": 3, "ones": 9}, {"k": "numbertrack", "from": 37, "to": 40}),
        ({"k": "tenframe", "count": 8}, {"k": "dotcards", "n": 8, "layout": "line"}),
    ],
    "prereq": [
        ({"k": "numcards", "from": 1, "to": 7}, {"k": "numbertrack", "from": 1, "to": 7}),
        ({"k": "numcards", "from": 1, "to": 7}, {"k": "numbertrack", "from": 1, "to": 7}),
        ({"k": "countmat", "n": 1, "kind": "star", "layout": "scatter"}, {"k": "dotcards", "n": 4, "layout": "line"}),
    ],
    "ido": [
        ({"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [3], "weekStart": "Sunday", "label": "Calendar: Tuesday"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week", "find": "Tuesday"}),
        ({"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [4, 5], "weekStart": "Sunday", "label": "Calendar: Wednesday, Thursday"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week", "find": "Thursday"}),
    ],
    "wedo": [
        ({"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [2, 1], "weekStart": "Sunday", "label": "Calendar: Monday, Sunday"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week", "find": "Sunday"}),
        ({"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [6, 7], "weekStart": "Sunday", "label": "Calendar: weekend"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week", "find": "Friday"}),
        ({"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [7, 8], "weekStart": "Sunday", "label": "Calendar: Saturday, Sunday"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week"}),
        ({"k": "numcards", "from": 0, "to": 8}, {"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [1, 2, 3, 4, 5, 6, 7], "weekStart": "Sunday", "label": "Calendar: 1 week"}),
    ],
    "youdo": [
        ({"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [1, 2], "weekStart": "Sunday", "label": "Calendar: Sunday, Monday"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week", "find": "Monday"}),
        ({"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [5, 4], "weekStart": "Sunday", "label": "Calendar: Thursday, Wednesday"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week", "find": "Wednesday"}),
        ({"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [1, 2, 3, 4, 5], "weekStart": "Sunday", "label": "Calendar: school days"}, {"k": "tenframe", "count": 5}),
        ({"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [6], "weekStart": "Sunday", "label": "Calendar: Friday"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week", "find": "Friday"}),
        ({"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [3, 4], "weekStart": "Sunday", "label": "Calendar: Tuesday, Wednesday"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week"}),
        ({"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [1, 2, 3, 4, 5], "weekStart": "Sunday", "label": "Calendar: school days"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week", "find": "Sunday"}),
        ({"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [1, 2], "weekStart": "Sunday", "label": "Calendar: Sunday, Monday"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week", "find": "Sunday"}),
        ({"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [7, 8], "weekStart": "Sunday", "label": "Calendar: Saturday, Sunday"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week", "find": "Sunday"}),
    ],
    "exit": [
        ({"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [2, 3], "weekStart": "Sunday", "label": "Calendar: Monday, Tuesday"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week", "find": "Tuesday"}),
        ({"k": "calendar", "month": "November", "start": "Sunday", "days": 30, "highlight": [6, 7], "weekStart": "Sunday", "label": "Calendar: weekend"}, {"k": "sequencecards", "cards": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "mode": "week", "find": "Friday"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many apples with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'objects', 'kind': 'apple', 'n': 9}),
        dict(mode='hold_up', card='word', prompt='Show the school card or the wake up card.', choices=['school', 'wake up'], answer='wake up', correct_when='Shows wake up: wake up', tool={'k': 'numcards', 'from': 1, 'to': 2, 'label': 'Order cards 1, 2'}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[39, 40, 41], answer=40, correct_when='Points to or taps 40: 40', tool={'k': 'numbertrack', 'from': 35, 'to': 42, 'marker': 39}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 8}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[3, 5], answer=5, correct_when='Points to or taps 5: 5', tool={'k': 'numbertrack', 'from': 1, 'to': 7, 'marker': 4}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[6, 8], answer=6, correct_when='Points to or taps 6: 6', tool={'k': 'numbertrack', 'from': 1, 'to': 7, 'marker': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show how many stars with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'objects', 'kind': 'star', 'n': 7}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the day that is missing.', correct_when='Points to Tuesday', tool={'k': 'calendar', 'month': 'November', 'start': 'Sunday', 'days': 30, 'highlight': [3], 'weekStart': 'Sunday', 'label': 'Calendar: Tuesday'}),
        dict(mode='point', prompt='Point to tomorrow.', correct_when='Points to Thursday', tool={'k': 'calendar', 'month': 'November', 'start': 'Sunday', 'days': 30, 'highlight': [4, 5], 'weekStart': 'Sunday', 'label': 'Calendar: Wednesday, Thursday'}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to yesterday.', correct_when='Points to Sunday', tool={'k': 'calendar', 'month': 'November', 'start': 'Sunday', 'days': 30, 'highlight': [2, 1], 'weekStart': 'Sunday', 'label': 'Calendar: Monday, Sunday'}),
        dict(mode='tap', card='word', prompt='Point to all the weekend days.', choices=['Sunday', 'Friday', 'Monday', 'Saturday'], answers=['Friday', 'Saturday'], correct_when='Points to Friday and Saturday', tool={'k': 'calendar', 'month': 'November', 'start': 'Sunday', 'days': 30, 'highlight': [6, 7], 'weekStart': 'Sunday', 'label': 'Calendar: weekend'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Badr right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. After Saturday comes Sunday again.', tool={'k': 'calendar', 'month': 'November', 'start': 'Sunday', 'days': 30, 'highlight': [7, 8], 'weekStart': 'Sunday', 'label': 'Calendar: Saturday, Sunday'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many days with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'calendar', 'month': 'November', 'start': 'Sunday', 'days': 30, 'highlight': [1, 2, 3, 4, 5, 6, 7], 'weekStart': 'Sunday', 'label': 'Calendar: 1 week'}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the day after Sunday.', correct_when='Points to Monday', tool={'k': 'calendar', 'month': 'November', 'start': 'Sunday', 'days': 30, 'highlight': [1, 2], 'weekStart': 'Sunday', 'label': 'Calendar: Sunday, Monday'}),
        dict(mode='point', prompt='Point to the day before Thursday.', correct_when='Points to Wednesday', tool={'k': 'calendar', 'month': 'November', 'start': 'Sunday', 'days': 30, 'highlight': [5, 4], 'weekStart': 'Sunday', 'label': 'Calendar: Thursday, Wednesday'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'calendar', 'month': 'November', 'start': 'Sunday', 'days': 30, 'highlight': [1, 2, 3, 4, 5], 'weekStart': 'Sunday', 'label': 'Calendar: school days'}),
        dict(mode='point', prompt='Point to the day that is missing.', correct_when='Points to Friday', tool={'k': 'calendar', 'month': 'November', 'start': 'Sunday', 'days': 30, 'highlight': [6], 'weekStart': 'Sunday', 'label': 'Calendar: Friday'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Khadija right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. Tuesday comes before Wednesday.', tool={'k': 'calendar', 'month': 'November', 'start': 'Sunday', 'days': 30, 'highlight': [3, 4], 'weekStart': 'Sunday', 'label': 'Calendar: Tuesday, Wednesday'}),
        dict(mode='tap', card='word', prompt='Point to all the school days.', choices=['Sunday', 'Friday', 'Tuesday', 'Saturday', 'Thursday'], answers=['Sunday', 'Tuesday', 'Thursday'], correct_when='Points to Sunday, Tuesday, Thursday', tool={'k': 'calendar', 'month': 'November', 'start': 'Sunday', 'days': 30, 'highlight': [1, 2, 3, 4, 5], 'weekStart': 'Sunday', 'label': 'Calendar: school days'}),
        dict(mode='point', prompt='Point to today.', correct_when='Points to Sunday', tool={'k': 'calendar', 'month': 'November', 'start': 'Sunday', 'days': 30, 'highlight': [1, 2], 'weekStart': 'Sunday', 'label': 'Calendar: Sunday, Monday'}),
        dict(mode='point', prompt='Point to tomorrow.', correct_when='Points to Sunday (the week starts again)', tool={'k': 'calendar', 'month': 'November', 'start': 'Sunday', 'days': 30, 'highlight': [7, 8], 'weekStart': 'Sunday', 'label': 'Calendar: Saturday, Sunday'}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to tomorrow.', correct_when='Points to Tuesday', tool={'k': 'calendar', 'month': 'November', 'start': 'Sunday', 'days': 30, 'highlight': [2, 3], 'weekStart': 'Sunday', 'label': 'Calendar: Monday, Tuesday'}),
        dict(mode='tap', card='word', prompt='Point to the 2 weekend days.', choices=['Sunday', 'Friday', 'Monday', 'Saturday'], answers=['Friday', 'Saturday'], correct_when='Points to Friday and Saturday', tool={'k': 'calendar', 'month': 'November', 'start': 'Sunday', 'days': 30, 'highlight': [6, 7], 'weekStart': 'Sunday', 'label': 'Calendar: weekend'}),
    ],
})
