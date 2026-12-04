"""Kindergarten · Tell the time to the hour.
Sources: WRM Y1 Summer Block 6 (Time) Step 5 teaching slides, worksheet, answers, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). Kindergarten support-block lesson. A clock is a 1 to 12 number line bent into a circle; the short
hand is the hour hand and points to the hour; at o'clock the long minute hand points to 12. Read, match and draw o'clock
times; earlier and later. No half past yet. Pictures are our own big clocks (short black hour hand, long blue minute
hand). Year build yb43 (24 Nov)."""
import svg
from defs._k_w09 import trk
from defs._yb43 import (N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, nc, W, calc, mc, choices, group, rods, named, labeled,
                        clk, blank, clocks, line12, pick, CLK, svgw, shape)


def one(kind, s=120):
    return nc(svgw(s + 10, s + 10, shape(kind, 5 + s / 2, 5 + s / 2, s)))


OC = fr("It is {B} o’clock.")
DRAWH = "Draw the hands."

WARM4 = [
    Wm(wq("Count the cars.", nc(group("car", 7, s=58, per=4)), "{B}"), "7", "Count the cars.", "Counting", "fluency"),
    Wm(wq("Count the sides.", one("square"), "{B}"), "4", "How many sides does a square have?", "Shape", "last term"),
    Wm(wq("Write the number.", nc(rods(1, 7, s=20)), "{B}"), "17", "1 ten and 7 ones. Write the number.", "Place value", "last week"),
    calc("5 + 5 =", "10", "Addition", "last month"),
]

# picture fixes (4 Dec, Tim: every clock at least 3.5 cm on paper): clocks are drawn at the large picture size
from defs._k_picfix import bigpic as _bigpic  # noqa: E402
_clk0 = clk


def clk(*a, **k):
    return _bigpic(_clk0(*a, **k))


_blank0 = blank


def blank(*a, **k):
    return _bigpic(_blank0(*a, **k))


_clocks0 = clocks


def clocks(*a, **k):
    return _bigpic(_clocks0(*a, **k))

L = dict(
    id="K_Tell_the_time_to_the_hour", warm_h=30, check_h=48,
    tools=["clock", "numbertrack", "timer"],
    grade="Kindergarten",
    title="Tell the time to the hour",
    ican="I can tell the time to the hour. I can draw the hands for o’clock.",
    ccss="1.MD.B.3",
    wrm="WRM Year 1 · Summer Block 6 · Step 5",
    prereq=[
        dict(q=wq("What comes after 11?", trk([9, 10, 11, None], cell=64, h=60, fs=30)), a="12", slide="9, 10, 11, ___"),
        dict(q=wq("Circle the long hand.", clk(3, 0, r=70, ticks=False)) + f'<p class="frame">{pick("blue hand", "black hand")}</p>', a="blue hand",
             slide="Which hand is longer: the blue hand or the black hand?"),
        dict(q='Circle what comes first in a day.' + f'<p class="frame">{pick("breakfast", "lunch")}</p>', a="breakfast",
             slide="Which comes first: breakfast or lunch?"),
    ],
    intro=dict(
        vocab=[("hour hand", "the short hand"), ("minute hand", "the long hand"), ("o’clock", "the minute hand points to 12")],
        svg=svg.side_by_side(clk(3, 0, r=88), line12(3, unit=34, fs=22), gap=30),
        rule="The clock has the numbers 1 to 12, like a number line in a circle. The hour hand points to 3. The minute hand points to 12. It is 3 o’clock.",
        stem="The hour hand is pointing to ___. The minute hand is pointing to 12. The time is ___ o’clock.",
    ),
    ido=[
        dict(wide=True, prompt="What time is it?", svg=clk(3, 0), work=frs("The hour hand points to {B}.", "It is {B} o’clock."), a="3; 3",
             notes="Point to the short hand: it points to 3. Point to the long hand: it points to 12. 3 o’clock."),
        dict(prompt="Draw the hands. Show 10 o’clock.", svg=blank(), a="minute hand to 12, hour hand to 10",
             notes="Long hand to 12 first. Then the short hand to 10. Make the short hand shorter."),
    ],
    wedo=[
        dict(wide=True, prompt="Circle the clock that shows 9 o’clock.", svg=clocks([(5, 0), (9, 0), (2, 0)]), work=choices(["A", "B", "C"]), a="B",
             notes="All 3 long hands point to 12. Look at the short hands: 5, 9, 2. B shows 9 o’clock."),
        dict(prompt="What time is it?", svg=clk(8, 0), work=OC, a="8",
             notes="The long hand is on 12: o’clock. The short hand points to 8: 8 o’clock."),
        dict(prompt="Draw the hands. Show 4 o’clock.", svg=blank(), a="minute hand to 12, hour hand to 4",
             notes="Long hand to 12. Short hand to 4."),
        dict(wide=True, prompt="Tiny says: “It is 12 o’clock.” Circle True or False.", svg=clk(5, 0), work=TF + OC, a="False. It is 5 o’clock.",
             notes="Tiny read the long hand. The SHORT hand tells the hour: 5. It is 5 o’clock."),
    ],
    youdo=[
        dict(stars=1, prompt="What time is it?", svg=clk(2, 0), work=OC, a="2"),
        dict(stars=1, prompt="What time is it?", svg=clk(6, 0), work=OC, a="6"),
        dict(stars=1, wide=True, prompt="Circle the time.", svg=clk(11, 0), work=f'<p class="frame">{pick("11 o’clock", "12 o’clock")}</p>',
             a="11 o’clock"),
        dict(stars=2, prompt="Draw the hands. Show 1 o’clock.", svg=blank(), a="minute hand to 12, hour hand to 1"),
        dict(stars=2, wide=True, prompt="Look at the pattern. What time comes next?", svg=clocks([(1, 0), (2, 0), (3, 0)], r=62, letters=False),
             work=OC, a="4"),
        dict(stars=2, wide=True, prompt="Mo eats lunch at school. Circle the clock with the better time.", svg=clocks([(3, 0), (12, 0)]),
             work=choices(["A", "B"]), a="B (12 o’clock)"),
        dict(stars=3, wide=True, prompt="Tiny says: “It is 12 o’clock.” Circle True or False.", svg=clk(4, 0), work=TF + OC, a="False. It is 4 o’clock."),
        dict(stars=3, wide=True, prompt="Kay goes to bed at 6 o’clock. Ben goes to bed at 8 o’clock. Who goes to bed first?",
             svg=named([clk(6, 0, r=64), clk(8, 0, r=64)], ["Kay", "Ben"], gap=60), work=mc(["Kay", "Ben"]), a="a) Kay"),
    ],
    exit=[
        dict(wide=True, prompt="What time is it?", svg=clk(2, 0), work=OC, a="2"),
        dict(wide=True, prompt="At 5 o’clock, where does the minute hand point? Circle.", work=choices(["5", "12", "6"]), a="12"),
    ],
)
L["student_intro"] = "In this lesson we will tell the time to the hour. At o’clock the long hand points to 12."
finish_warm(L, WARM4, "Touch each car once; trace the square and count its sides; count the rod in 10, then count on the cubes; make 5 and 5 with fingers.")

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 6 · Step 5 · Tell the time to the hour"
L["guide_url"] = "https://drive.google.com/file/d/1ZtsRQSj1P5Tn1RPctnKsRwvTHjQ8l7ks/view"
L["guide"] = guide(
    one="At o’clock the minute hand points to 12 and the hour hand points to the hour: “The hour hand is pointing to ___. The minute hand is pointing to 12. The time is ___ o’clock.”",
    dnm="read the hour from the SHORT hand. At o’clock the long hand is always on 12. Draw the hour hand shorter.",
    model="A geared clock (turn the minute hand a full circle and the hour hand moves to the next number); a 1 to 12 number line bent into a circle.",
    avoid="Half past and minutes (next step). Drawing both hands the same length.",
    strands=["counting (fluency)", "shape (last term)", "place value (last week)", "addition (last month)"],
    checks=["After 11 comes 12.", "The blue hand is the long hand.", "Breakfast comes before lunch."],
    gate="if students cannot read a 1 to 12 number line, stay here. Play the instructional assistant pre-teach game (“What time is it, Mr Wolf?” on a 1 to 12 line), then show a clock face.",
    vocab=[("hour hand", "the short hand"), ("minute hand", "the long hand"), ("o’clock", "the minute hand points to 12")],
    words=["“Point to the short hand. That is the hour hand.”", "“The long hand is the minute hand. Where does it point?”",
           "“When the long hand is on 12, we say o’clock.”", "“What number does the hour hand point to?”"],
    routine="Point to the long hand (12: o’clock), point to the short hand (the hour), say the stem.",
    route=["Show a 1 to 12 number line; bend it into a circle: a clock.", "Name the hour hand (short): what number does it point to?",
           "Name the minute hand (long): at o’clock it points to 12.", "Read the whole clock with the stem.",
           "Match times to clocks, then draw the hands.", "Compare o’clock times: earlier and later."],
    ido_watch=["<b>Reads the hour from the long hand (says 12 o’clock every time):</b> “The SHORT hand tells the hour.”",
               "<b>Draws both hands the same length:</b> “Long hand to 12. Short hand to the hour.”"],
    talk="Partner A sets a clock to an o’clock time. Partner B points to each hand and says “The hour hand is pointing to ___. It is ___ o’clock.” Swap.",
    wedo_watch=["<b>Agrees with Tiny (12 o’clock):</b> “Which hand is short? Where does it point?”",
                "<b>Puts the long hand on the hour:</b> “The long hand goes to 12 for o’clock.”"],
    stuck="Use a geared clock. Turn the long hand once around and watch the short hand move to the next number.",
    indep="Check every student's first ★ problem within 2 minutes. Keep a demo clock and pupil clocks on the tables. Read each question aloud.",
    skip="Protect: read and draw o’clock. Leave the lunch time and bedtime problems (★★ and ★★★) until reading is secure.",
    exits=["2 o’clock: reads the hour hand.", "12: knows the minute hand is on 12 at o’clock."],
    show="Show 3 clocks at 9, 6 and 8 o’clock. “Who goes to bed first? Last? How do you know?”",
    stems="“The hour hand is pointing to ___.” “The minute hand is pointing to 12.” “The time is ___ o’clock.” “___ o’clock is earlier than ___ o’clock.”",
    support="A geared demo clock, pupil clocks, a 1 to 12 number line.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: hour hand, minute hand, o’clock.",
                      point="The clock is a 1 to 12 number line in a circle. The short hand points to the hour. When the long hand is on 12, it is exactly that hour: o’clock.",
                      ell="Hold up a short pencil: “hour hand.” A long pencil: “minute hand.” Point the long one up to 12: “o’clock.” Students echo.",
                      student="“The hour hand is pointing to 3. The minute hand is pointing to 12. The time is 3 o’clock.” Rehearse: choral, partner, on your own.",
                      tier2="Use a geared clock. Turn the long hand a full turn: the short hand moves to the next number.")

NT = lambda a, b: {"k": "numbertrack", "from": a, "to": b}
attach(L, {
    "prereq": [
        N("In this problem we say the number after 11.", "After 11 comes 12: the top number on a clock.", ["Say 9, 10, 11.", "Say the next number.", "Write 12."],
          "Frame: “After 11 comes 12.”", "Point along a number track.", "Writing 21. Response: “Say twelve: 1, then 2.”", tools=[NT(1, 12)],
          stuck="Gate: if 1 to 12 in order is not secure, play the instructional assistant number line game first."),
        N("In this problem we find the long hand.", "A clock has 2 hands: one is long, one is short.", ["Look at the 2 hands.", "Find the longer one.", "Circle blue hand."],
          "Frame: “The blue hand is long.”", "Lay 2 pencils side by side to compare.", "Circling the thicker hand. Response: “Which goes further from the middle?”", tools=[CLK(3)]),
        N("In this problem we say what comes first in a day.", "Breakfast comes before lunch: it is earlier.", ["Think of your day.", "Breakfast is first.", "Circle breakfast."],
          "Frame: “Breakfast comes first.”", "Show 2 pictures: breakfast, lunch.", "Circling lunch. Response: “What do you eat when you wake up?”"),
    ],
    "ido": [
        N("In this problem we read 3 o’clock.", "The long hand on 12 means o’clock: an exact hour. The short hand shows which hour: 3.",
          ["Point to the long hand: 12.", "Point to the short hand: 3.", "Write 3 and 3."],
          "Point to each hand as you name it. Frame: “The hour hand is pointing to 3. The time is 3 o’clock.”", "Use a geared clock set to 3 o’clock.",
          "Saying 12 o’clock. Response: “The short hand tells the hour.”", say="“Point to the short hand. What number does it point to?”",
          student="“The hour hand is pointing to 3. The minute hand is pointing to 12. The time is 3 o’clock.”", tools=[CLK(3)]),
        N("In this problem we draw 10 o’clock.", "At o’clock the long hand is on 12; the short hand points to the hour, 10.",
          ["Draw the long hand to 12.", "Draw a short hand to 10.", "Check: short hand is shorter."], "Frame: “Long hand to 12. Short hand to 10.”",
          "Set a pupil clock first, then draw.", "Drawing both hands long. Response: “The hour hand is short.”", tools=[CLK(10)]),
    ],
    "wedo": [
        N("In this problem we find 9 o’clock.", "All the long hands are on 12, so the short hand tells us which clock is 9 o’clock.",
          ["Look at each short hand.", "A: 5. B: 9. C: 2.", "Circle B."], "Partner talk: “The hour hand is pointing to ___.”",
          "Set 9 o’clock on a pupil clock and compare.", "Circling A or C. Response: “Read the short hand.”", tools=[CLK(9)]),
        N("In this problem we read 8 o’clock.", "The long hand on 12 means o’clock; the short hand points to 8.", ["Long hand: 12.", "Short hand: 8.", "Write 8."],
          "Frame: “It is 8 o’clock.”", "Point to each hand with a finger.", "Writing 12. Response: “Which hand is short?”", tools=[CLK(8)]),
        N("In this problem we draw 4 o’clock.", "Long hand to 12 for o’clock; short hand to 4 for the hour.", ["Long hand to 12.", "Short hand to 4."],
          "Frame: “Long hand to 12. Short hand to 4.”", "Set a pupil clock, then draw.", "Long hand to 4. Response: “The long hand goes to 12.”", tools=[CLK(4)]),
        N("In this problem Tiny says it is 12 o’clock.", "Tiny read the long hand. The short hand tells the hour: 5. So it is 5 o’clock.",
          ["Short hand: 5.", "Long hand: 12, o’clock.", "Circle False.", "Write 5."], "Frame: “Tiny is wrong. It is 5 o’clock.”",
          "Cover the long hand. Read the short hand.", "Circling True. Response: “Which hand tells the hour?”", tools=[CLK(5)]),
    ],
    "youdo": [
        N("In this problem we read 2 o’clock.", "Long hand on 12: o’clock. Short hand on 2.", ["Long hand: 12.", "Short hand: 2.", "Write 2."],
          "Frame: “It is 2 o’clock.”", "A pupil clock beside the sheet.", "Writing 12. Response: “Read the short hand.”",
          tell="“Find the short hand first.”", tools=[CLK(2)]),
        N("In this problem we read 6 o’clock.", "The short hand points down to 6; the long hand is on 12.", ["Long hand: 12.", "Short hand: 6.", "Write 6."],
          "Frame: “It is 6 o’clock.”", "A pupil clock beside the sheet.", "Writing 12 or 0. Response: “Where does the short hand point?”",
          tell="“The short hand tells the hour.”", tools=[CLK(6)]),
        N("In this problem we choose 11 o’clock or 12 o’clock.", "The short hand points to 11, so it is 11 o’clock.", ["Short hand: 11.", "Circle 11 o’clock."],
          "Read both choices aloud.", "Cover the long hand.", "Circling 12 o’clock. Response: “Is the short hand on 12?”",
          tell="“Do not read the long hand for the hour.”", tools=[CLK(11)]),
        N("In this problem we draw 1 o’clock.", "★★ Long hand to 12; short hand to 1.", ["Draw the long hand to 12.", "Draw a short hand to 1."],
          "Frame: “Long hand to 12. Short hand to 1.”", "Set a pupil clock, then draw.", "Hands the same length. Response: “Make the hour hand short.”",
          tell="“Long hand to 12 first.”", tools=[CLK(1)]),
        N("In this problem the clocks go 1, 2, 3 o’clock.", "★★ Each clock is 1 hour later. After 3 o’clock comes 4 o’clock.",
          ["Read: 1, 2, 3 o’clock.", "The next hour is 4.", "Write 4."], "Frame: “4 o’clock comes next.”", "Point along a 1 to 12 number line.",
          "Writing 3. Response: “What comes after 3?”", tell="“Count on 1 hour.”", tools=[CLK(4)]),
        N("In this problem we choose a lunch time.", "★★ We eat lunch in the middle of the day: 12 o’clock.", ["Read A: 3 o’clock.", "Read B: 12 o’clock.", "Circle B."],
          "Frame: “Lunch is at 12 o’clock.”", "Talk about the school day.", "Circling A. Response: “When do we eat lunch at school?”",
          tell="“Think about your school day.”", tools=[CLK(12)]),
        N("In this problem Tiny says it is 12 o’clock.", "★★★ The short hand points to 4: 4 o’clock. Tiny read the long hand.",
          ["Short hand: 4.", "Circle False.", "Write 4."], "Frame: “Tiny is wrong. It is 4 o’clock.”", "Cover the long hand.",
          "Circling True. Response: “Which hand tells the hour?”", tell="“Check the short hand.”", reveals="Reads the hour hand, not the minute hand. Skip if overloaded.",
          tools=[CLK(4)]),
        N("In this problem we compare bedtimes.", "★★★ 6 o’clock comes before 8 o’clock, so Kay goes to bed first.", ["Kay: 6 o’clock.", "Ben: 8 o’clock.", "6 comes before 8.", "Circle Kay."],
          "Frame: “6 o’clock is earlier than 8 o’clock.”", "Point to 6 and 8 on a number line.", "Circling Ben. Response: “Which comes first, 6 or 8?”",
          tell="“The smaller hour comes first.”", reveals="Compares o’clock times. Skip if overloaded.", tools=[CLK(6)]),
    ],
    "exit": [
        N("In this problem we read 2 o’clock.", "Short hand on 2, long hand on 12.", ["Read the short hand.", "Write 2."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 12. Note it.", reveals="Reads an o’clock time."),
        N("In this problem we say where the minute hand points at o’clock.", "At o’clock the minute hand points to 12.", ["Think: o’clock.", "Circle 12."],
          "Read the question aloud.", "Read aloud.", "Circling 5. Note it.", reveals="Knows o’clock = minute hand on 12."),
    ],
})


# ---------- QA qw1 (27 Nov): tools preloaded, visual / concrete support cards, warm-up teacher notes ----------
from lessons import _gd as _lgd


def _set(p, **upd):
    kw = dict(getattr(p.get("guide"), "kw", None) or {})
    assert kw, p.get("prompt") or p.get("q")
    kw.update(upd); p["guide"] = gd(**kw)


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def read(h):                         # read an o'clock time
    return _S([f"Use a big teaching clock. Set the long hand to 12 and the short hand to {h}.", "Put a finger on the short hand. Follow it to the number: " + str(h) + ".",
               "Put a finger on the long hand: it points to 12, so it is o’clock.", f"Say: “It is {h} o’clock.”"],
              [f"Draw an arrow along the short hand to the {h}.", "Color the long hand blue and ring the 12.", "Lay a 1 to 12 number track round the clock face: it is the same numbers."],
              f"“The short hand tells the hour. The long hand on 12 means o’clock. So it is {h} o’clock.”", [CLK(h), {"k": "numbertrack", "from": 1, "to": 12, "marker": h}])


def draw(h):                         # draw the hands for h o'clock
    return _S([f"On a teaching clock, turn the long hand to 12 first.", f"Then turn the short hand to {h}.", "Check: the short hand is shorter and points at the number."],
              [f"On the blank clock, draw a long line from the middle to 12.", f"Draw a short line from the middle to {h}."],
              f"“At {h} o’clock the long hand points to 12 and the short hand points to {h}.”", [CLK(h)])


for p, s in zip(L["prereq"], [
    _S(["Lay number cards 1 to 12 in a line. Touch and say them.", "After 11 comes 12."], ["Number track 9 to 12: step 1 right from 11."], "“The numbers on a clock go 1 to 12. After 11 is 12.”",
       [{"k": "numbertrack", "from": 1, "to": 12, "marker": 11}]),
    _S(["Lay 2 pencils, a long one and a short one, from the middle of a paper clock.", "Point to the long one."], ["Trace the long blue hand with a finger. Trace the short hand."],
       "“A clock has a long hand and a short hand. The long hand is the minute hand.”", [CLK(3)]),
    _S(["Act it out: eat breakfast, then walk to lunch.", "Put the breakfast card first."], ["Draw a sun rising next to breakfast."], "“We eat breakfast in the morning, before lunch.”",
       [{"k": "numcards", "from": 1, "to": 2, "label": "Order cards 1, 2"}]),
]): _set(p, support=s, tools=s["tools"])
for p, s in zip(L["ido"], [read(3), draw(10)]): _set(p, support=s)
w1 = read(9); w1["concrete"] = ["Set 3 teaching clocks to 5, 9 and 2 o’clock.", "All the long hands point to 12. Look at the short hands.", "The short hand on 9: that clock is 9 o’clock."]
w4 = read(5); w4["say"] = "“Tiny read the long hand. The long hand on 12 only tells o’clock. The short hand points to 5, so it is 5 o’clock.”"
for p, s in zip(L["wedo"], [w1, read(8), draw(4), w4]): _set(p, support=s)
pat = _S(["Set a teaching clock to 1 o’clock. Turn the long hand once all the way round: 2 o’clock.", "Again: 3 o’clock. Again: 4 o’clock."],
         ["Number track 1 to 12: hop 1, 2, 3, then 4."], "“Each full turn of the long hand is 1 hour. After 3 o’clock comes 4 o’clock.”", [CLK(3), CLK(4)])
lunch = _S(["Set one clock to 3 o’clock and one to 12 o’clock.", "Act out the school day: morning lessons, then lunch in the middle of the day."],
           ["Draw the sun high in the sky at 12 o’clock."], "“Lunch is in the middle of the day, at about 12 o’clock.”", [CLK(12), CLK(3)])
t4 = read(4); t4["say"] = "“The long hand points to 12, but the short hand tells the hour. It points to 4, so it is 4 o’clock, not 12 o’clock.”"
kb = _S(["Set one clock to 6 o’clock (Kay) and one to 8 o’clock (Ben).", "Turn the hands on from 6 o’clock: 7, then 8. 6 comes first."],
        ["Number track 1 to 12: ring 6 and 8. 6 comes before 8."], "“6 o’clock is earlier than 8 o’clock, so Kay goes to bed first.”",
        [{"k": "clock", "time": "6:00", "to": "8:00"}])
y = [read(2), read(6), read(11), draw(1), pat, lunch, t4, kb]
for p, s in zip(L["youdo"], y): _set(p, support=s)
_set(L["youdo"][4], tools=[CLK(3), CLK(4)])
_set(L["youdo"][5], tools=[CLK(12), CLK(3)])
_set(L["youdo"][7], tools=[{"k": "clock", "time": "6:00", "to": "8:00"}])
e2 = draw(5); e2["say"] = "“At every o’clock time the long minute hand points to 12. At 5 o’clock the short hand points to 5.”"
for p, s in zip(L["exit"], [read(2), e2]): _set(p, support=s)

L["warm4_guides"] = [
    _lgd(intro="In this box we count the cars.", steps=["Touch each car once.", "Count: 1 to 7.", "Write 7."], point="The last number we say is how many cars.",
         ell="Frame: “There are ___ cars.”", tier2="Put a counter on each car.", watch="Counting one twice. Response: “Touch each one once.”",
         tools=[{"k": "objects", "kind": "car", "n": 7}],
         support=_S(["Put 7 toy cars or counters in a line. Move each one as you count."], ["Draw a dot on each car: 4 and 3."], "“The last number tells how many: 7.”",
                    [{"k": "objects", "kind": "car", "n": 7}, {"k": "tenframe", "count": 7}])),
    _lgd(intro="In this box we count the sides of a square.", steps=["Put a finger on one side.", "Count each side: 1, 2, 3, 4.", "Write 4."], point="A square has 4 straight sides, all the same length.",
         ell="Frame: “A square has ___ sides.”", tier2="Trace a real square tile.", watch="Counting a side twice. Response: “Start at a dot. Go round once.”",
         tools=[{"k": "shapes2d", "shape": "square", "show": ["sides"]}],
         support=_S(["Make a square with 4 straws. Count the straws: 4."], ["Number each side of the square 1 to 4."], "“4 straight sides make a square.”",
                    [{"k": "shapes2d", "shape": "square", "show": ["sides"]}])),
    _lgd(intro="In this box we write the number for 1 ten and 7 ones.", steps=["The rod is 1 ten: 10.", "Count on the cubes: 11 to 17.", "Write 17."], point="1 ten and 7 ones is 17.",
         ell="Frame: “1 ten and 7 ones is ___.”", tier2="Build it with a real rod and 7 cubes.", watch="Writing 71 or 8. Response: “The rod is 10. Count on.”",
         tools=[{"k": "bundles", "tens": 1, "ones": 7}],
         support=_S(["Lay 1 ten rod and 7 cubes.", "Say 10, then count on: 11 to 17."], ["Draw a long line and 7 dots. Write 10 and 7."], "“1 ten is 10. 10 and 7 more is 17.”",
                    [{"k": "bundles", "tens": 1, "ones": 7}, {"k": "tenframe", "count": 17}])),
    _lgd(intro="In this box we add 5 and 5.", steps=["Show 5 fingers.", "Show 5 more.", "Count all: 10.", "Write 10."], point="5 and 5 fill a ten frame: 10.",
         ell="Frame: “5 and 5 make ___.”", tier2="Use 2 hands.", watch="Writing 55. Response: “Count both hands.”", tools=[{"k": "fingers", "n": 10}],
         support=_S(["Put 5 red and 5 yellow counters on a ten frame."], ["Draw a full ten frame: 2 rows of 5."], "“2 rows of 5 fill the frame: 10.”", [{"k": "tenframe", "count": 5, "count2": 5}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Telling time to the hour is Grade 1 (1.MD.B.3)."

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# O'clock: the teaching clock at that time (long hand on 12, the short hand names the hour) first; the hour on a 1 to 12
# number track (the clock face's numbers laid in a line: the short hand is a marker on it) second; the same clock with
# the time hidden as digital (tap to show) or the next hour third. Order of times / the day: a time line (planned
# timeline) and sequence cards (planned seqcards events).
from lessons import set_best, set_support_tools  # noqa: E402
CL = lambda h, **k: dict({"k": "clock", "time": f"{h}:00"}, **k)
TR = lambda h: {"k": "numbertrack", "from": 1, "to": 12, "marker": h}
OC = lambda h: [CL(h), TR(h), CL(h, digital=True)]
DR = lambda h: [CL(h), CL(12), TR(h)]
set_best(L, {
    "warm": [
        [{"k": "countmat", "n": 7, "kind": "car", "layout": "line"}, {"k": "objects", "kind": "car", "n": 7}, {"k": "tenframe", "count": 7}],
        [{"k": "shapes2d", "shape": "square", "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}],
        [{"k": "bundles", "tens": 1, "ones": 7}, {"k": "tenframe", "count": 17, "frames": 2}, {"k": "pvchart", "cols": ["T", "O"], "digits": 17, "show": "hidden"}],
        [{"k": "tenframe", "count": 5, "count2": 5}, {"k": "fingers", "n": 10}, {"k": "cube", "towers": [5, 5]}],
    ],
    "prereq": [
        [TR(11), {"k": "numcards", "from": 1, "to": 12, "hide": [12]}, CL(11)],
        [CL(3), {"k": "unitmeasure", "mode": "length", "items": [{"name": "long hand", "len": 8, "color": "blue"}, {"name": "short hand", "len": 5, "color": "black"}]}],
        [{"k": "seqcards", "set": "events", "cards": ["breakfast", "lunch"]}, {"k": "numcards", "from": 1, "to": 2}],
    ],
    "ido": [OC(3), DR(10)],
    "wedo": [[CL(9), TR(9), CL(5)], OC(8), DR(4), [CL(5), CL(12), TR(5)]],
    "youdo": [OC(2), OC(6), [CL(11), CL(12), TR(11)], DR(1),
              [CL(4), {"k": "numbertrack", "from": 1, "to": 12, "marker": 3, "hide": [4]}, {"k": "clock", "time": "3:00", "to": "4:00"}],
              [CL(12), {"k": "seqcards", "set": "events", "cards": ["wake up", "school", "lunch", "home", "bed"]}, CL(3)],
              [CL(4), CL(12), TR(4)],
              [{"k": "timeline", "start": "6:00", "end": "8:00", "ticks": 30}, CL(6, to="8:00"), {"k": "numbertrack", "from": 1, "to": 12, "marker": 6}]],
    "exit": [OC(2), [CL(5), CL(12), TR(5)]],
})
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 7}, {"k": "objects", "kind": "car", "n": 7}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}, {"k": "shapes2d", "shape": "square", "show": ["sides"]}),
        ({"k": "bundles", "tens": 1, "ones": 7}, {"k": "tenframe", "count": 17, "frames": 2}),
        ({"k": "tenframe", "count": 5, "count2": 5}, {"k": "tenframe", "count": 10}),
    ],
    "prereq": [({"k": "numcards", "from": 1, "to": 12}, {"k": "numbertrack", "from": 9, "to": 12, "marker": 11}), (CL(3), CL(3)),
               ({"k": "seqcards", "set": "events", "cards": ["breakfast", "lunch"]}, {"k": "seqcards", "set": "events", "cards": ["breakfast", "lunch"]})],
    "ido": [(CL(3), TR(3)), (CL(10), CL(10))],
    "wedo": [(CL(9), TR(9)), (CL(8), TR(8)), (CL(4), CL(4)), (CL(5), TR(5))],
    "youdo": [(CL(2), TR(2)), (CL(6), TR(6)), (CL(11), TR(11)), (CL(1), CL(1)), ({"k": "clock", "time": "1:00", "to": "4:00"}, {"k": "numbertrack", "from": 1, "to": 12, "marker": 4}),
              (CL(12), {"k": "seqcards", "set": "events", "cards": ["morning lessons", "lunch", "home"]}), (CL(4), TR(4)), (CL(6, to="8:00"), {"k": "numbertrack", "from": 1, "to": 12, "marker": 6})],
    "exit": [(CL(2), TR(2)), (CL(5), CL(5))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cars with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'countmat', 'n': 7, 'kind': 'car', 'layout': 'line'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many sides with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'shapes2d', 'shape': 'square', 'show': ['sides']}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[16, 17, 18], answer=17, correct_when='Shows the 17 card: 17', tool={'k': 'bundles', 'tens': 1, 'ones': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 5, 'count2': 5}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[11, 12, 13], answer=12, correct_when='Points to or taps 12: 12', tool={'k': 'numbertrack', 'from': 1, 'to': 12, 'marker': 11}),
        dict(mode='point', prompt='Point to the long hand.', correct_when='Points to blue hand', tool={'k': 'clock', 'time': '3:00'}),
        dict(mode='hold_up', card='word', prompt='Show the breakfast card or the lunch card.', choices=['breakfast', 'lunch'], answer='breakfast', correct_when='Shows breakfast: breakfast', tool={'k': 'numcards', 'from': 1, 'to': 2}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3; 3', tool={'k': 'clock', 'time': '3:00'}),
        dict(mode='build', prompt='Use the clock hands to show 10 o’clock.', correct_when='Builds it: minute hand to 12, hour hand to 10', tool={'k': 'clock', 'time': '10:00'}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the clock that shows 9 o’clock.', at=2, correct_when='Points to B', tool={'k': 'clock', 'time': '9:00'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'clock', 'time': '8:00'}),
        dict(mode='build', prompt='Use the clock hands to show 4 o’clock.', correct_when='Builds it: minute hand to 12, hour hand to 4', tool={'k': 'clock', 'time': '4:00'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. It is 5 o’clock.', tool={'k': 'clock', 'time': '5:00'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'clock', 'time': '2:00'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'clock', 'time': '6:00'}),
        dict(mode='tap', card='word', prompt='Point to the right time.', choices=['10 o’clock', '11 o’clock', '12 o’clock'], answer='11 o’clock', correct_when='Points to or taps 11 o’clock', tool={'k': 'clock', 'time': '11:00'}),
        dict(mode='build', prompt='Use the clock hands to show 1 o’clock.', correct_when='Builds it: minute hand to 12, hour hand to 1', tool={'k': 'clock', 'time': '1:00'}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[3, 4, 5], answer=4, correct_when='Points to or taps 4: 4', tool={'k': 'clock', 'time': '4:00'}),
        dict(mode='point', prompt='Point to the clock with the better time.', at=2, correct_when='Points to B (12 o’clock)', tool={'k': 'clock', 'time': '12:00'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. It is 4 o’clock.', tool={'k': 'clock', 'time': '4:00'}),
        dict(mode='point', prompt='Point to the answer.', correct_when='Points to a) Kay', tool={'k': 'clock', 'time': '6:00', 'to': '8:00'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'clock', 'time': '2:00'}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[11, 12, 13], answer=12, correct_when='Shows the 12 card: 12', tool={'k': 'clock', 'time': '5:00'}),
    ],
})
