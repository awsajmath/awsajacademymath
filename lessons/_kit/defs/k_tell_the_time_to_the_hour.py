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
    gate="if students cannot read a 1 to 12 number line, stay here. Play the TA pre-teach game (“What time is it, Mr Wolf?” on a 1 to 12 line), then show a clock face.",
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
          stuck="Gate: if 1 to 12 in order is not secure, play the TA number line game first."),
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
