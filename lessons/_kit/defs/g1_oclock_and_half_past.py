"""Grade 1 · O'clock and half past.
Sources: WRM Y2 Summer Block 2 (Time) Step 1 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). The minute hand on 12 means o'clock, on 6 means half past; the hour hand names
the hour, and at half past it is halfway between two numbers (read the number it has passed). Read, show and draw.
Test formats added (CCSS G1 Measurement & Data test Q6 and Q7, 1.MD.B.3): read an analog clock and write the digital time
(10:30, 2:00); draw the hands for a digital time (4:30); also circle all that apply, 3-option multiple choice, ordering
and "explain why". Pictures are our own big clocks and digital cards. Year build yb43 (24 Nov)."""
import svg
from lessons import yes_no
from defs._yb43 import (N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, nc, W, calc, mc, choices, big, clk, blank, clocks, clock_digi,
                        digi, named, pick, pie, CLK, SF, finish36)
from defs._yb40 import turn

Q = SF(1, 4)
DIG = fr("{B} : {B}")
HP = fr("It is half past {B}.")
OC = fr("It is {B} o’clock.")
CLD = lambda h, m: {"k": "clock", "time": f"{h}:{m:02d}", "digital": True}

WARM4 = [
    calc("8 + 5 =", "13", "Addition", "fluency"),
    Wm(wq(f"Is {Q} shaded? Circle.", pie(4, 1, r=52)) + yes_no(), "yes", "Is 1 quarter shaded?", "Fractions", "last month"),
    Wm(wq("Circle the turn.", turn("up", 0.25, cw=False, s=140)) + f'<p class="frame">{pick("clockwise", "counterclockwise")}</p>',
       "counterclockwise", "Is it a turn clockwise or counterclockwise?", "Position", "last week"),
    calc("50 + 30 =", "80", "Adding tens", "last term"),
]

L = dict(
    id="G1_Oclock_and_half_past", warm_h=30, check_h=46,
    tools=["clock", "timer", "fractioncircles"],
    grade="Grade 1",
    title="O'clock and half past",
    ican="I can read and draw o’clock and half past times.",
    ccss="1.MD.B.3",
    wrm="WRM Year 2 · Summer Block 2 · Step 1",
    prereq=[
        dict(q=wq("Write the hour.", clk(8, 0, r=50), "{B}"), a="8 (8 o’clock)", slide="What time is it? ___ o’clock"),
        dict(q='Circle the word. The hour hand is' + f'<p class="frame">{pick("long", "short")}</p>', a="short",
             slide="Is the hour hand long or short?"),
        dict(q=wq("Write the number at the bottom.", clk(None, hands=False, r=50), "{B}"), a="6", slide="Which number is at the bottom of the clock?"),
    ],
    intro=dict(
        vocab=[("o’clock", "the minute hand points to 12"), ("half past", "the minute hand points to 6"), ("hour hand", "the short hand: it tells the hour")],
        svg=svg.side_by_side(clk(2, 0, r=84), clk(2, 30, r=84), digi("2:30", w=180, h=84, fs=46), gap=34),
        rule="Minute hand on 12: o’clock. Minute hand on 6: half past. At half past the hour hand is halfway between 2 numbers: say the number it has passed.",
        stem="When the minute hand points at ___, the time is ___.",
    ),
    ido=[
        dict(prompt="What time is it?", svg=clk(2, 30), work=HP, a="half past 2 (the minute hand points at 6)",
             notes="Long hand on 6: half past. Short hand between 2 and 3: it has passed 2. Half past 2. We write 2:30."),
        dict(prompt="Draw the hands. Show 4:30.", svg=clock_digi(4, 30), a="minute hand to 6; hour hand halfway between 4 and 5",
             notes="This is a test question. 4:30 is half past 4. Long hand to 6. Short hand halfway between 4 and 5."),
    ],
    wedo=[
        dict(wide=True, prompt="Circle the clock that shows half past 7.", svg=clocks([(7, 30), (8, 30), (7, 0)]), work=choices(["A", "B", "C"]), a="A",
             notes="Long hand on 6 in A and B. A: between 7 and 8, passed 7. B is half past 8. C is 7 o’clock."),
        dict(prompt="Write the time.", svg=clk(10, 30), work=HP + DIG, a="half past 10; 10:30",
             notes="This is a test question. Half past 10 is 10:30: 10 hours and 30 minutes."),
        dict(prompt="Draw the hands. Show 11 o’clock.", svg=blank(), a="minute hand to 12; hour hand to 11",
             notes="Long hand to 12. Short hand to 11."),
        dict(prompt="Tiny draws half past 11. Circle True or False.", svg=clk(11, 30, hdeg=330), work=TF, a="False. The hour hand must be halfway between 11 and 12.",
             notes="The long hand is right. The short hand is ON 11. At half past it moves halfway to 12."),
    ],
    youdo=[
        dict(stars=1, prompt="What time is it?", svg=clk(1, 30), work=HP, a="1"),
        dict(stars=1, prompt="What time is it?", svg=clk(4, 0), work=OC, a="4"),
        dict(stars=1, prompt="Write the time.", svg=clk(2, 0), work=DIG, a="2:00"),
        dict(stars=2, prompt="Draw the hands. Show 9:30.", svg=clock_digi(9, 30), a="minute hand to 6; hour hand halfway between 9 and 10"),
        dict(stars=2, wide=True, prompt="Circle all the clocks that show half past.", svg=clocks([(3, 30), (6, 0), (10, 30), (12, 0)], r=60),
             work=choices(["A", "B", "C", "D"]), a="A and C"),
        dict(stars=2, prompt="Circle the time.", svg=clk(5, 30), work=mc(["5 o’clock", "half past 5", "half past 6"]), a="b) half past 5"),
        dict(stars=3, wide=True, prompt="Order the times. Start with the earliest.", work=f'<p class="frame">{pick("half past 3", "2 o’clock", "3 o’clock")}</p>'
             + fr("{B} , {B} , {B}"), a="2 o’clock, 3 o’clock, half past 3"),
        dict(stars=3, wide=True, prompt="Mo says: “It is half past 1.” Mo is wrong. Explain why.", svg=clk(12, 30),
             work=fr("It is half past {B} because the hour hand has passed {B}."), a="half past 12; it has passed 12 (it is between 12 and 1)"),
    ],
    exit=[
        dict(wide=True, prompt="Write the time.", svg=clk(8, 30), work=HP + DIG, a="half past 8; 8:30"),
        dict(wide=True, prompt="Draw the hands. Show 6:30.", svg=clock_digi(6, 30), a="minute hand to 6; hour hand halfway between 6 and 7"),
    ],
)
L["student_intro"] = "In this lesson we will read and draw o’clock and half past. We look at the minute hand first."
finish_warm(L, WARM4, "Make 10 first with cubes; fold a paper circle into 4; turn your arm the other way; count on 3 tens on a hundred square.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 2 · Step 1 · O'clock and half past"
L["guide_url"] = "https://drive.google.com/file/d/1HwOXyEQR7WSLAlHkyH5j3cCwRt1KS5Y0/view"
L["guide"] = guide(
    one="The minute hand on 12 means o’clock and on 6 means half past; the hour hand names the hour: “When the minute hand points at ___, the time is ___ (o’clock / half past).”",
    dnm="at half past the hour hand is HALFWAY between two numbers: say the number it has passed. Look at the minute hand first.",
    model="A geared clock (turn the hands together); pupil clocks; a digital card next to the clock for the test format (2:30).",
    avoid="Quarter past and to, 5-minute times (later steps).",
    strands=["addition (fluency)", "fractions (last month)", "position (last week)", "adding tens (last term)"],
    checks=["8 o’clock.", "The hour hand is the short hand.", "6 is at the bottom of the clock."],
    gate="if reading o’clock is not secure, stay here. Run the TA pre-teach: the minute hand always on 12, the hour hand names the hour.",
    vocab=[("o’clock", "the minute hand points to 12"), ("half past", "the minute hand points to 6"), ("hour hand", "the short hand: it tells the hour")],
    words=["“Which is the minute hand? Which is the hour hand?”", "“Where does the minute hand point?”",
           "“The hour hand is between which 2 numbers? Which one has it passed?”", "“Half past 2 is 2:30.”"],
    routine="Minute hand first (12 or 6), then the hour hand, then say and write the time.",
    route=["Name the two hands.", "Minute hand to 12: o’clock. Read the hour hand.", "Turn the minute hand to 6: half past.",
           "Show the hour hand is now halfway between two numbers.", "Read the time: the number the hour hand has passed. Write it digitally too.",
           "Students show and draw o’clock and half past."],
    ido_watch=["<b>Leaves the hour hand on the number at half past:</b> “Turn the geared clock. Where does the short hand go?”",
               "<b>Reads half past 4 as half past 5:</b> “Name the last number it has passed.”"],
    talk="Partner A sets a pupil clock. Partner B says “When the minute hand points at ___, the time is ___.” and writes it digitally. Swap.",
    wedo_watch=["<b>Writes 10:30 as 30:10:</b> “The hour comes first, then the minutes.”",
                "<b>Agrees with Tiny:</b> “At half past, is the short hand on a number?”"],
    stuck="Use a geared clock. Start at 4 o’clock and turn the long hand to 6 slowly. Watch the short hand.",
    indep="Check every student's first ★ problem within 2 minutes. Pupil clocks on the tables. Read each question aloud.",
    skip="Protect: read and draw o’clock and half past, write 2:30. Leave ordering and Mo (★★★) until reading is secure.",
    exits=["8:30: reads half past and writes it digitally.", "6:30: draws the long hand to 6 and the short hand between 6 and 7."],
    show="Show half past 11 drawn with the hour hand on 11 (Tiny). “Who agrees? How do you know?” (The hour hand must be halfway.)",
    stems="“When the minute hand points at 12, the time is ___ o’clock.” “When the minute hand points at 6, the time is half past ___.”",
    support="A geared demo clock, pupil clocks, digital time cards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: o’clock, half past, hour hand.",
                      point="The minute hand goes all the way round in 1 hour. On 12 it is exactly the hour; on 6 it has gone half way round: half past. The hour hand moves halfway too.",
                      ell="Point the long hand up: “o’clock.” Point it down: “half past.” Show 2:30 on a card: “half past 2.” Students echo.",
                      student="“When the minute hand points at 6, the time is half past 2.” Rehearse: choral, partner, on your own.",
                      tier2="Turn a geared clock from 2 o’clock to half past 2. Stop and point to each hand.")

attach(L, {
    "prereq": [
        N("In this problem we read 8 o’clock.", "Minute hand on 12: o’clock. Hour hand on 8.", ["Minute hand: 12.", "Hour hand: 8.", "Write 8."],
          "Frame: “It is 8 o’clock.”", "Set a pupil clock to 8 o’clock.", "Writing 12. Response: “The short hand tells the hour.”", tools=[CLK(8)],
          stuck="Gate: if o’clock is not secure, run the TA pre-teach first."),
        N("In this problem we name the hour hand.", "The hour hand is the short hand.", ["Look at both hands.", "Circle short."],
          "Frame: “The hour hand is short.”", "Lay a short and a long pencil on a clock.", "Circling long. Response: “Long is the minute hand.”", tools=[CLK(3)]),
        N("In this problem we find 6 on the clock.", "6 is at the bottom, half way round from 12.", ["Count round from 12.", "Find the bottom number.", "Write 6."],
          "Frame: “6 is at the bottom.”", "Count round the clock face together.", "Writing 12. Response: “12 is at the top.”"),
    ],
    "ido": [
        N("In this problem we read half past 2.", "The minute hand has gone half way round (6), so the hour hand has gone half way from 2 to 3. It has passed 2: half past 2, or 2:30.",
          ["Minute hand: 6, half past.", "Hour hand: between 2 and 3.", "It passed 2.", "Write 2."],
          "Point to each hand. Frame: “When the minute hand points at 6, the time is half past 2.”", "Turn a geared clock from 2 o’clock to half past 2.",
          "Saying half past 3. Response: “Which number has the hour hand passed?”", say="“Where does the minute hand point? Which number has the hour hand passed?”",
          student="“When the minute hand points at 6, the time is half past 2.”", tools=[CLK(2, 30)]),
        N("In this problem we draw 4:30. This is a test question.", "4:30 means 4 hours and 30 minutes: half past 4. Minute hand to 6, hour hand halfway between 4 and 5.",
          ["Read 4:30: half past 4.", "Draw the long hand to 6.", "Draw the short hand between 4 and 5."], "Frame: “4:30 is half past 4.”",
          "Set a pupil clock to 4:30 first, then draw.", "Long hand to 30 or short hand on 4. Response: “30 minutes is half past: the long hand points to 6.”",
          tools=[CLD(4, 30)]),
    ],
    "wedo": [
        N("In this problem we find half past 7.", "Half past needs the minute hand on 6 and the hour hand just past 7.",
          ["Minute hand on 6: A and B.", "A: passed 7. B: passed 8.", "Circle A."], "Partner talk: “The hour hand has passed ___.”",
          "Set half past 7 on a pupil clock and compare.", "Circling B. Response: “Which number has it passed?”", tools=[CLK(7, 30)]),
        N("In this problem we write half past 10 and 10:30. This is a test question.", "Half past 10 is 10 hours and 30 minutes, so we write 10:30.",
          ["Minute hand: 6.", "Hour hand: passed 10.", "Write half past 10.", "Write 10 : 30."], "Frame: “Half past 10 is 10:30.”",
          "Show the digital card beside the clock.", "Writing 30:10. Response: “The hour comes first.”", tools=[CLD(10, 30)]),
        N("In this problem we draw 11 o’clock.", "O’clock: minute hand to 12; hour hand to 11.", ["Long hand to 12.", "Short hand to 11."],
          "Frame: “Long hand to 12. Short hand to 11.”", "Set a pupil clock, then draw.", "Long hand to 11. Response: “The long hand goes to 12 for o’clock.”",
          tools=[CLK(11)]),
        N("In this problem Tiny draws half past 11.", "At half past the hour hand moves halfway to the next number. Tiny left it on 11, so it is false.",
          ["Minute hand: 6. Right.", "Hour hand: on 11. Wrong.", "Circle False."], "Frame: “It is false. The hour hand must be between 11 and 12.”",
          "Turn a geared clock to half past 11 and compare.", "Circling True. Response: “At half past, is the short hand on a number?”", tools=[CLK(11, 30)]),
    ],
    "youdo": [
        N("In this problem we read half past 1.", "Minute hand on 6; hour hand passed 1.", ["Minute hand: 6.", "Hour hand: passed 1.", "Write 1."],
          "Frame: “It is half past 1.”", "A pupil clock beside the sheet.", "Writing 2. Response: “Has it reached 2?”",
          tell="“Look at the minute hand first.”", tools=[CLK(1, 30)]),
        N("In this problem we read 4 o’clock.", "Minute hand on 12; hour hand on 4.", ["Minute hand: 12.", "Hour hand: 4.", "Write 4."],
          "Frame: “It is 4 o’clock.”", "A pupil clock beside the sheet.", "Writing 12. Response: “Read the short hand.”",
          tell="“12 means o’clock.”", tools=[CLK(4)]),
        N("In this problem we write 2 o’clock as 2:00. This is a test question.", "O’clock is 0 minutes, so 2 o’clock is 2:00.",
          ["Hour hand: 2.", "Minute hand: 12, 0 minutes.", "Write 2 : 00."], "Frame: “2 o’clock is 2:00.”", "Show a digital card.",
          "Writing 2:12. Response: “12 on the minute hand means 0 minutes.”", tell="“O’clock means 00 minutes.”", tools=[CLD(2, 0)]),
        N("In this problem we draw 9:30. This is a test question.", "★★ 9:30 is half past 9: minute hand to 6, hour hand between 9 and 10.",
          ["Read 9:30: half past 9.", "Long hand to 6.", "Short hand between 9 and 10."], "Frame: “9:30 is half past 9.”",
          "Set a pupil clock first.", "Short hand on 9. Response: “Halfway between 9 and 10.”", tell="“30 minutes means the long hand points to 6.”", tools=[CLD(9, 30)]),
        N("In this problem we circle all the half past clocks.", "★★ Half past has the minute hand on 6: A and C.", ["Look at each minute hand.", "On 6: A and C.", "Circle A and C."],
          "Read the question: “all” means more than one.", "Point to each long hand in turn.", "Circling only one. Response: “Check every clock.”",
          tell="“There can be more than one answer.”", tools=[CLK(3, 30), CLK(10, 30)]),
        N("In this problem we choose the right time.", "★★ Minute hand on 6, hour hand passed 5: half past 5.", ["Minute hand: 6, half past.", "Hour hand: passed 5.", "Circle b."],
          "Read the 3 choices aloud.", "A pupil clock set to half past 5.", "Circling c. Response: “Has it reached 6?”",
          tell="“Check both hands.”", tools=[CLK(5, 30)]),
        N("In this problem we order 3 times.", "★★★ 2 o’clock comes first, then 3 o’clock, then half past 3 (after 3 o’clock).",
          ["Find the earliest hour: 2.", "Then 3 o’clock.", "Half past 3 is after 3 o’clock.", "Write them in order."],
          "Frame: “___ is earlier than ___.”", "Set each time on a geared clock in turn.", "Putting half past 3 before 3 o’clock. Response: “Half past comes after o’clock.”",
          tell="“Half past 3 is after 3 o’clock.”", reveals="Orders o’clock and half past. Skip if overloaded.", tools=[CLK(2), CLK(3, 30)]),
        N("In this problem Mo says half past 1. We explain why Mo is wrong.", "★★★ The hour hand is between 12 and 1 and has passed 12, so it is half past 12.",
          ["Minute hand: 6.", "Hour hand: between 12 and 1.", "It has passed 12.", "Write 12 and 12."], "Frame: “It is half past 12 because the hour hand has passed 12.”",
          "Turn a geared clock from 12 o’clock.", "Writing 1. Response: “Has the hour hand reached 1?”", tell="“Use because in your answer.”",
          reveals="Explains with the hour hand. Skip if overloaded.", tools=[CLK(12, 30)]),
    ],
    "exit": [
        N("In this problem we write half past 8 and 8:30.", "Minute hand on 6; hour hand passed 8: half past 8, 8:30.", ["Read both hands.", "Write half past 8.", "Write 8 : 30."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 9 or 30:8. Note it.", reveals="Reads half past and writes it digitally."),
        N("In this problem we draw 6:30. This is a test question.", "6:30 is half past 6: minute hand to 6, hour hand halfway between 6 and 7.", ["Read 6:30: half past 6.", "Long hand to 6.", "Short hand between 6 and 7."],
          "Read the question aloud.", "Read aloud.", "Short hand on 6. Note it.", reveals="Draws half past with the hour hand halfway.", tools=[CLD(6, 30)]),
    ],
})
finish36(L)

# ---------------------------------------------------------------- 26 Nov: support cards, warm-up guides
from lessons import _gd as _gd_s


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def S_half(h, write=False):
    """support card for reading or drawing half past h."""
    n = h % 12 + 1
    return S([f"Set a geared clock to {h} o’clock.", "Turn the long hand slowly to 6.", f"Watch the short hand move halfway to {n}.",
              f"Say “half past {h}”" + (f", then write {h}:30." if write else ".")],
             ["Draw a circle. Draw a line from 12 down to 6: 2 halves.", f"Shade the half from 12 to 6.",
              f"Draw the short hand between {h} and {n}."],
             f"“The long hand has gone half way round. The short hand has gone half way from {h} to {n}.”",
             [CLK(h, 30), CLD(h, 30)] if write else [CLK(h, 30), {"k": "fractioncircles"}])


def S_oclock(h, write=False):
    return S([f"Set a pupil clock: long hand on 12.", f"Turn the short hand to {h}.", f"Say “{h} o’clock”" + (f", then write {h}:00." if write else ".")],
             ["Draw a clock face.", "Draw a long arrow up to 12.", f"Draw a short arrow to {h}."],
             f"“Long hand on 12 means exactly the hour. The short hand says {h}.”", [CLK(h), CLD(h, 0)] if write else [CLK(h)])


SUPPORT = {
    "prereq": [
        S_oclock(8),
        S(["Lay a short pencil and a long pencil on a paper clock.", "Hold up the short one: “hour hand”.", "Hold up the long one: “minute hand”."],
          ["Draw a clock with a short thick hand and a long thin hand.", "Write H by the short hand."], "“The short hand tells the hour.”", [CLK(3)]),
        S(["Hold a paper plate clock.", "Put a finger on 12 at the top.", "Count round to the bottom: 6."], ["Draw a clock face.", "Draw a line from 12 straight down.", "Circle the number at the end: 6."],
          "“6 is half way round from 12.”", [CLK(12, 30)]),
    ],
    "ido": [S_half(2, True), S_half(4, True)],
    "wedo": [S_half(7), S_half(10, True), S_oclock(11), S_half(11)],
    "youdo": [S_half(1), S_oclock(4), S_oclock(2, True), S_half(9, True),
              S(["Set 2 pupil clocks: 3:30 and 6 o’clock.", "Point to each long hand.", "Long hand on 6: half past. Keep that clock."],
                ["Draw a dot on the 6 of each clock picture.", "Tick the clocks whose long hand touches the dot."], "“Half past always has the long hand on 6.”",
                [CLK(3, 30), CLK(10, 30), CLK(6)]),
              S_half(5),
              S(["Set a geared clock to 2 o’clock.", "Turn on to 3 o’clock.", "Turn on to half past 3.", "Say the times in that order."],
                ["Draw a time line: 2, 3, 4.", "Mark 2 o’clock, 3 o’clock and half past 3 (halfway from 3 to 4).", "Read them left to right."],
                "“Time goes on: 2 o’clock, then 3 o’clock, then half past 3.”", [CLK(2), CLK(3), CLK(3, 30)]),
              S_half(12)],
    "exit": [S_half(8, True), S_half(6, True)],
}
for _sec, _lst in SUPPORT.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _s in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + _gd_s(support=_s)

L["warm4_guides"] = [
    _gd_s(intro="In this box we add 8 and 5.", steps=["Start at 8.", "Make 10: 8 and 2.", "3 more: 13.", "Write 13."],
          point="8 needs 2 to make 10. 5 is 2 and 3, so 8 + 5 is 10 and 3: 13.", ell="Frame: “8 and 5 is ___.”",
          tier2="Fill a ten frame with 8, add 5 counters, and fill the frame first.", watch="Writing 12. Response: “Count the counters on the second frame.”",
          tools=[{"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 13, "+3"]]}],
          support=S(["Put 8 red counters on a ten frame.", "Add 5 yellow counters: fill the frame first.", "1 full ten and 3 more: 13."],
                    ["Draw a number line 5 to 15.", "Jump 2 from 8 to 10.", "Jump 3 from 10 to 13."], "“Make 10 first. 10 and 3 is 13.”",
                    [{"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "partwhole", "whole": 5, "parts": [2, 3]}])),
    _gd_s(intro="In this box we check if 1 quarter is shaded.", steps=["Count the equal parts: 4.", "Count the shaded parts: 1.", "Circle yes."],
          point="A quarter is 1 of 4 equal parts. 1 part of 4 is shaded, so 1 quarter is shaded.", ell="Frame: “1 of 4 equal parts is 1 quarter.”",
          tier2="Fold a paper circle into 4 and shade 1 part.", watch="Circling no. Response: “How many equal parts? How many shaded?”",
          tools=[{"k": "fractionbar", "den": 4, "shaded": 1}],
          support=S(["Fold a paper circle in half, then in half again.", "Open it: 4 equal parts.", "Color 1 part: 1 quarter."],
                    ["Draw a circle with 4 equal parts.", "Shade 1 part.", "Write: 1 of 4."], "“4 equal parts. 1 is shaded: 1 quarter.”",
                    [{"k": "fractionbar", "den": 4, "shaded": 1}])),
    _gd_s(intro="In this box we name the way of a turn.", steps=["Find the start arrow.", "Follow the turn arrow.", "Is it the way clock hands go?", "Circle counterclockwise."],
          point="Clockwise is the way clock hands move. This turn goes the other way, so it is counterclockwise.", ell="Frame: “It turns counterclockwise.”",
          tier2="Stand up and turn the same way as the arrow.", watch="Circling clockwise. Response: “Which way do the clock hands go?”",
          tools=[{"k": "turns", "start": "up", "turn": "quarter", "dir": "counterclockwise", "end": True}],
          support=S(["Hold a pencil pointing up.", "Turn it a quarter turn to the left.", "Check with a clock: the hands go the other way."],
                    ["Draw a clock face.", "Draw the clockwise arrow round the top.", "Compare it with the turn in the box."], "“Clock hands go clockwise. This turn goes the other way.”",
                    [{"k": "turns", "start": "up", "turn": "quarter", "dir": "counterclockwise", "end": True}, {"k": "clock", "time": "12:15"}])),
    _gd_s(intro="In this box we add 50 and 30.", steps=["50 is 5 tens.", "30 is 3 tens.", "5 tens and 3 tens is 8 tens.", "Write 80."],
          point="We add tens like ones: 5 + 3 = 8, so 5 tens + 3 tens = 8 tens, 80.", ell="Frame: “5 tens and 3 tens is ___ tens.”",
          tier2="Count on in tens on a hundred square from 50: 60, 70, 80.", watch="Writing 8. Response: “8 what? 8 tens is 80.”",
          tools=[{"k": "bundles", "tens": 8, "ones": 0}, {"k": "hundred", "shade": [50, 60, 70, 80]}],
          support=S(["Take 5 bundles of 10 straws.", "Add 3 more bundles.", "Count in tens: 10, 20 ... 80."],
                    ["Draw 5 sticks and 3 sticks.", "Count all the sticks in tens.", "Write 80."], "“5 + 3 = 8, so 5 tens + 3 tens = 8 tens.”",
                    [{"k": "bundles", "tens": 8, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "jumps": [[50, 60, ""], [60, 70, ""], [70, 80, ""]]}])),
]
# the exit keeps one problem on the page: keep the test format "draw the hands for 6:30" there (8:30 goes to Extra Practice)
L["exit"] = L["exit"][::-1]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 13, "+3"]]}, {"k": "partwhole", "whole": 5, "parts": [2, 3]}],
        [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}],
        [{"k": "turns", "start": "up", "turn": "quarter", "dir": "counterclockwise", "end": True}, {"k": "clock", "time": "12:15"}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
        [{"k": "bundles", "tens": 8, "ones": 0}, {"k": "hundred", "shade": [50, 60, 70, 80]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "jumps": [[50, 60, ""], [60, 70, ""], [70, 80, ""]]}],
    ],
    "prereq": [
        [{"k": "clock", "time": "8:00"}, {"k": "clock", "time": "8:00", "digital": True}],
        [{"k": "clock", "time": "3:00"}, {"k": "clock", "time": "3:00", "digital": True}],
        [{"k": "clock", "time": "12:30"}, {"k": "fractioncircles", "den": 2, "shaded": 1}],
    ],
    "ido": [
        [{"k": "clock", "time": "2:30"}, {"k": "fractioncircles", "den": 2, "shaded": 1}],
        [{"k": "clock", "time": "4:30", "digital": True}, {"k": "fractioncircles", "den": 2, "shaded": 1}],
    ],
    "wedo": [
        [{"k": "clock", "time": "7:30"}, {"k": "fractioncircles"}],
        [{"k": "clock", "time": "10:30", "digital": True}, {"k": "fractioncircles", "den": 2, "shaded": 1}],
        [{"k": "clock", "time": "11:00"}, {"k": "clock", "time": "11:00", "digital": True}],
        [{"k": "clock", "time": "11:30"}, {"k": "fractioncircles"}],
    ],
    "youdo": [
        [{"k": "clock", "time": "1:30"}, {"k": "fractioncircles"}],
        [{"k": "clock", "time": "4:00"}, {"k": "clock", "time": "4:00", "digital": True}],
        [{"k": "clock", "time": "2:00", "digital": True}, {"k": "clock", "time": "2:00"}],
        [{"k": "clock", "time": "9:30", "digital": True}, {"k": "fractioncircles", "den": 2, "shaded": 1}],
        [{"k": "clock", "time": "3:30"}, {"k": "fractioncircles", "den": 2, "shaded": 1}],
        [{"k": "clock", "time": "5:30"}, {"k": "fractioncircles"}],
        [{"k": "clock", "time": "2:00"}, {"k": "fractioncircles", "den": 2, "shaded": 1}],
        [{"k": "clock", "time": "12:30"}, {"k": "fractioncircles"}],
    ],
    "exit": [
        [{"k": "clock", "time": "6:30", "digital": True}, {"k": "fractioncircles", "den": 2, "shaded": 1}],
        [{"k": "clock", "time": "8:30"}, {"k": "fractioncircles", "den": 2, "shaded": 1}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 13, "+3"]]}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "fractionbar", "den": 4, "shaded": 1}),
        ({"k": "clock", "time": "12:15"}, {"k": "clock", "time": "12:15", "digital": True}),
        ({"k": "bundles", "tens": 8, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "jumps": [[50, 60, ""], [60, 70, ""], [70, 80, ""]]}),
    ],
    "prereq": [
        ({"k": "clock", "time": "8:00"}, {"k": "clock", "time": "8:00", "digital": True}),
        ({"k": "clock", "time": "3:00"}, {"k": "clock", "time": "3:00", "digital": True}),
        ({"k": "clock", "time": "12:30"}, {"k": "clock", "time": "12:30", "digital": True}),
    ],
    "ido": [
        ({"k": "clock", "time": "2:30"}, {"k": "fractioncircles", "den": 2, "shaded": 1}),
        ({"k": "clock", "time": "4:30"}, {"k": "fractioncircles", "den": 2, "shaded": 1}),
    ],
    "wedo": [
        ({"k": "clock", "time": "7:30"}, {"k": "fractioncircles"}),
        ({"k": "clock", "time": "10:30"}, {"k": "fractioncircles", "den": 2, "shaded": 1}),
        ({"k": "clock", "time": "11:00"}, {"k": "clock", "time": "11:00", "digital": True}),
        ({"k": "clock", "time": "11:30"}, {"k": "fractioncircles"}),
    ],
    "youdo": [
        ({"k": "clock", "time": "1:30"}, {"k": "fractioncircles"}),
        ({"k": "clock", "time": "4:00"}, {"k": "clock", "time": "4:00", "digital": True}),
        ({"k": "clock", "time": "2:00"}, {"k": "clock", "time": "2:00", "digital": True}),
        ({"k": "clock", "time": "9:30"}, {"k": "fractioncircles", "den": 2, "shaded": 1}),
        ({"k": "clock", "time": "3:30"}, {"k": "clock", "time": "10:30"}),
        ({"k": "clock", "time": "5:30"}, {"k": "fractioncircles"}),
        ({"k": "clock", "time": "2:00"}, {"k": "clock", "time": "3:00"}),
        ({"k": "clock", "time": "12:30"}, {"k": "fractioncircles"}),
    ],
    "exit": [
        ({"k": "clock", "time": "6:30"}, {"k": "fractioncircles", "den": 2, "shaded": 1}),
        ({"k": "clock", "time": "8:30"}, {"k": "fractioncircles", "den": 2, "shaded": 1}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Hold up the answer to 8 + 5.', choices=[12, 13, 14], answer=13, correct_when='Holds up the 13 card (or builds 1 ten and 3 ones): 13', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 3}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is 1 quarter shaded?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: yes', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1}),
        dict(mode='hold_up', card='word', prompt='Show clockwise or counterclockwise.', choices=['clockwise', 'counterclockwise'], answer='counterclockwise', correct_when='Shows counterclockwise: counterclockwise', tool={'k': 'turns', 'start': 'up', 'turn': 'quarter', 'dir': 'counterclockwise', 'end': True}),
        dict(mode='hold_up', card='number', prompt='Hold up the answer to 50 + 30.', choices=[79, 80, 81], answer=80, correct_when='Holds up the 80 card (or builds 8 tens and 0 ones): 80', tool={'k': 'bundles', 'tens': 8, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='tap', card='clock', prompt='Point to the time it shows.', choices=['8 o’clock', 'half past 8', '9 o’clock'], answer='8 o’clock', correct_when='Points to or taps 8 o’clock: 8 (8 o’clock)', tool={'k': 'clock', 'time': '8:00'}),
        dict(mode='hold_up', card='word', prompt='Show long or short.', choices=['long', 'short'], answer='short', correct_when='Shows short: short', tool={'k': 'clock', 'time': '3:00'}),
        dict(mode='tap', card='number', prompt='Point to the number.', choices=[5, 6, 7], answer=6, correct_when='Points to or taps 6: 6', tool={'k': 'clock', 'time': '12:30'}),
    ],
    "ido": [
        dict(mode='tap', card='clock', prompt='Point to the time it shows.', choices=['half past 2', '2 o’clock', 'half past 3'], answer='half past 2', correct_when='Points to or taps half past 2: half past 2 (the minute hand points at 6)', tool={'k': 'clock', 'time': '2:30'}),
        dict(mode='build', prompt='Show 4:30 on the clock.', correct_when='Builds it: minute hand to 6; hour hand halfway between 4 and 5', tool={'k': 'clock', 'time': '4:30', 'digital': True}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the clock that shows half past 7.', choices=['A', 'B'], answer='A', correct_when='Points to A', tool={'k': 'clock', 'time': '7:30'}),
        dict(mode='tap', card='clock', prompt='Point to the time it shows.', choices=['half past 10', '10 o’clock', 'half past 11'], answer='half past 10', correct_when='Points to or taps half past 10: half past 10; 10:30', tool={'k': 'clock', 'time': '10:30', 'digital': True}),
        dict(mode='build', prompt='Show 11 o’clock on the clock.', correct_when='Builds it: minute hand to 12; hour hand to 11', tool={'k': 'clock', 'time': '11:00'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='no', correct_when='Shows no: False. The hour hand must be halfway between 11 and 12.', tool={'k': 'clock', 'time': '11:30'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the missing number on your fingers.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1', tool={'k': 'clock', 'time': '1:30'}),
        dict(mode='hold_up', card='fingers', prompt='Show the missing number on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'clock', 'time': '4:00'}),
        dict(mode='say', prompt='Tell me the time.', frame='___ : ___', correct_when='Says it (or points while the adult says it): 2:00', tool={'k': 'clock', 'time': '2:00', 'digital': True}),
        dict(mode='build', prompt='Show 9:30 on the clock.', correct_when='Builds it: minute hand to 6; hour hand halfway between 9 and 10', tool={'k': 'clock', 'time': '9:30', 'digital': True}),
        dict(mode='sort', prompt='Sort the cards: clocks that show half past or not.', groups={'clocks that show half past': ['A', 'C'], 'not clocks that show half past': ['B', 'D']}, correct_when='Sorts them: A and C', tool={'k': 'clock', 'time': '3:30'}),
        dict(mode='tap', card='clock', prompt='Point to the time it shows.', choices=['half past 5', '5 o’clock', 'half past 6'], answer='half past 5', correct_when='Points to or taps half past 5: half past 5', tool={'k': 'clock', 'time': '5:30'}),
        dict(mode='tap', card='clock', prompt='Point to the time it shows.', choices=['2 o’clock', 'half past 2', '3 o’clock'], answer='2 o’clock', correct_when='Points to or taps 2 o’clock: 2 o’clock, 3 o’clock, half past 3', tool={'k': 'clock', 'time': '2:00'}),
        dict(mode='tap', card='clock', prompt='Point to the time it shows.', choices=['half past 12', '12 o’clock', 'half past 1'], answer='half past 12', correct_when='Points to or taps half past 12: half past 12; it has passed 12 (it is between 12 and 1)', tool={'k': 'clock', 'time': '12:30'}),
    ],
    "exit": [
        dict(mode='build', prompt='Show 6:30 on the clock.', correct_when='Builds it: minute hand to 6; hour hand halfway between 6 and 7', tool={'k': 'clock', 'time': '6:30', 'digital': True}),
        dict(mode='tap', card='clock', prompt='Point to the time it shows.', choices=['half past 8', '8 o’clock', 'half past 9'], answer='half past 8', correct_when='Points to or taps half past 8: half past 8; 8:30', tool={'k': 'clock', 'time': '8:30'}),
    ],
})
