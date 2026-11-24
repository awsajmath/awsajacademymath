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
    calc("45 + 20 =", "65", "Addition", "last term"),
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
        dict(q='The hour hand is long or short? Circle.' + f'<p class="frame">{pick("long", "short")}</p>', a="short",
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
        dict(prompt="Tiny draws half past 4. Circle True or False.", svg=clk(4, 30, hdeg=120), work=TF, a="False. The hour hand must be halfway between 4 and 5.",
             notes="The long hand is right. The short hand is ON 4. At half past it moves halfway to 5."),
    ],
    youdo=[
        dict(stars=1, prompt="What time is it?", svg=clk(7, 30), work=HP, a="7"),
        dict(stars=1, prompt="What time is it?", svg=clk(4, 0), work=OC, a="4"),
        dict(stars=1, prompt="Write the time.", svg=clk(2, 0), work=DIG, a="2:00"),
        dict(stars=2, prompt="Draw the hands. Show 9:30.", svg=clock_digi(9, 30), a="minute hand to 6; hour hand halfway between 9 and 10"),
        dict(stars=2, wide=True, prompt="Circle all the clocks that show half past.", svg=clocks([(3, 30), (6, 0), (9, 30), (12, 0)], r=60),
             work=choices(["A", "B", "C", "D"]), a="A and C"),
        dict(stars=2, prompt="Circle the time.", svg=clk(5, 30), work=mc(["5 o’clock", "half past 5", "half past 6"]), a="b) half past 5"),
        dict(stars=3, wide=True, prompt="Order the times. Start with the earliest.", work=f'<p class="frame">{pick("half past 3", "2 o’clock", "3 o’clock")}</p>'
             + fr("{B} , {B} , {B}"), a="2 o’clock, 3 o’clock, half past 3"),
        dict(stars=3, wide=True, prompt="Mo says: “It is half past 5.” Mo is wrong. Explain why.", svg=clk(4, 30),
             work=fr("It is half past {B} because the hour hand has passed {B}."), a="half past 4; it has passed 4 (it is between 4 and 5)"),
    ],
    exit=[
        dict(wide=True, prompt="Write the time.", svg=clk(8, 30), work=HP + DIG, a="half past 8; 8:30"),
        dict(wide=True, prompt="It is half past 11. Where is the hour hand? Circle.", work=mc(["on 11", "between 11 and 12", "on 12"]), a="b) between 11 and 12"),
    ],
)
L["student_intro"] = "In this lesson we will read and draw o’clock and half past. We look at the minute hand first."
finish_warm(L, WARM4, "Make 10 first with cubes; fold a paper circle into 4; turn your arm the other way; add 2 tens on a hundred square.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 2 · Step 1 · O'clock and half past"
L["guide_url"] = "https://drive.google.com/file/d/1HwOXyEQR7WSLAlHkyH5j3cCwRt1KS5Y0/view"
L["guide"] = guide(
    one="The minute hand on 12 means o’clock and on 6 means half past; the hour hand names the hour: “When the minute hand points at ___, the time is ___ (o’clock / half past).”",
    dnm="at half past the hour hand is HALFWAY between two numbers: say the number it has passed. Look at the minute hand first.",
    model="A geared clock (turn the hands together); pupil clocks; a digital card next to the clock for the test format (2:30).",
    avoid="Quarter past and to, 5-minute times (later steps).",
    strands=["addition (fluency)", "fractions (last month)", "position (last week)", "addition (last term)"],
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
    exits=["8:30: reads half past and writes it digitally.", "Between 11 and 12: places the hour hand halfway for half past."],
    show="Show half past 4 drawn with the hour hand on 4 (Tiny). “Who agrees? How do you know?” (The hour hand must be halfway.)",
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
        N("In this problem Tiny draws half past 4.", "At half past the hour hand moves halfway to the next number. Tiny left it on 4, so it is false.",
          ["Minute hand: 6. Right.", "Hour hand: on 4. Wrong.", "Circle False."], "Frame: “It is false. The hour hand must be between 4 and 5.”",
          "Turn a geared clock to half past 4 and compare.", "Circling True. Response: “At half past, is the short hand on a number?”", tools=[CLK(4, 30)]),
    ],
    "youdo": [
        N("In this problem we read half past 7.", "Minute hand on 6; hour hand passed 7.", ["Minute hand: 6.", "Hour hand: passed 7.", "Write 7."],
          "Frame: “It is half past 7.”", "A pupil clock beside the sheet.", "Writing 8. Response: “Has it reached 8?”",
          tell="“Look at the minute hand first.”", tools=[CLK(7, 30)]),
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
          tell="“There can be more than one answer.”", tools=[CLK(3, 30), CLK(9, 30)]),
        N("In this problem we choose the right time.", "★★ Minute hand on 6, hour hand passed 5: half past 5.", ["Minute hand: 6, half past.", "Hour hand: passed 5.", "Circle b."],
          "Read the 3 choices aloud.", "A pupil clock set to half past 5.", "Circling c. Response: “Has it reached 6?”",
          tell="“Check both hands.”", tools=[CLK(5, 30)]),
        N("In this problem we order 3 times.", "★★★ 2 o’clock comes first, then 3 o’clock, then half past 3 (after 3 o’clock).",
          ["Find the earliest hour: 2.", "Then 3 o’clock.", "Half past 3 is after 3 o’clock.", "Write them in order."],
          "Frame: “___ is earlier than ___.”", "Set each time on a geared clock in turn.", "Putting half past 3 before 3 o’clock. Response: “Half past comes after o’clock.”",
          tell="“Half past 3 is after 3 o’clock.”", reveals="Orders o’clock and half past. Skip if overloaded.", tools=[CLK(2), CLK(3, 30)]),
        N("In this problem Mo says half past 5. We explain why Mo is wrong.", "★★★ The hour hand is between 4 and 5 and has passed 4, so it is half past 4.",
          ["Minute hand: 6.", "Hour hand: between 4 and 5.", "It has passed 4.", "Write 4 and 4."], "Frame: “It is half past 4 because the hour hand has passed 4.”",
          "Turn a geared clock from 4 o’clock.", "Writing 5. Response: “Has the hour hand reached 5?”", tell="“Use because in your answer.”",
          reveals="Explains with the hour hand. Skip if overloaded.", tools=[CLK(4, 30)]),
    ],
    "exit": [
        N("In this problem we write half past 8 and 8:30.", "Minute hand on 6; hour hand passed 8: half past 8, 8:30.", ["Read both hands.", "Write half past 8.", "Write 8 : 30."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 9 or 30:8. Note it.", reveals="Reads half past and writes it digitally."),
        N("In this problem we place the hour hand for half past 11.", "At half past the hour hand is halfway: between 11 and 12.", ["Think: half past.", "Circle b."],
          "Read the choices aloud.", "Read aloud.", "Circling on 11. Note it.", reveals="Places the hour hand halfway for half past."),
    ],
})
finish36(L)
