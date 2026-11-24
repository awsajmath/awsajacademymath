"""Grade 2 · Tell the time to 5 minutes (2.MD.C.7).
Sources: WRM Y3 Summer Block 3 (Time) Step 2 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Pictures redrawn: big plain clock faces, a ring of minute labels (5, 10 ...),
a past / to face, blank faces to draw the hands on, a plain digital display. CCSS test types added (MD test Q8:
draw the hands for a digital time, 10:40) in We Do, You Do and Exit, plus multiple choice, true or false and
"Explain" items. Year build yb44 (24 Nov)."""
from lessons import lines, money_svg
from defs._yb19 import gd, N, attach, finish_warm, guide, big, fr, pick, wq, Wm, calc, TF, choices, keep_amounts, W
from defs._yb18 import rect_parts
from defs._yb44 import clk, blank, digital, clocks, show_time, tool

PAST = fr("{B} minutes past {B}")
TOO = fr("{B} minutes to {B}")
EITHER = fr("{B} minutes") + fr(pick("past", "to") + " {B}")


def show(h, m, r=100):
    """a digital time above a blank clock face: draw the hands to show it (test format)."""
    return show_time(h, m, r=r)


def show_w(h, m, r=100):
    """wide cells: the digital time beside the blank face."""
    return W(clocks(digital(h, m, w=150, hgt=70, fs=42), blank(r=r), gap=40))


WARM4 = [
    calc("8 × 5 =", "40", "Multiplication", "fluency"),
    Wm(wq("How much money?", money_svg(coins=[50, 25, 10]), "{B} dh"), "85 dh", "How much money? 50 dh, 25 dh, 10 dh", "Money", "last week"),
    calc("245 + 130 =", "375", "Addition", "last month"),
    calc("18 ÷ 2 =", "9", "Division", "last term"),
]

L = dict(
    id="G2_Tell_the_time_to_5_minutes", warm_h=30, check_h=46,
    tools=["clock", "numbertrack", "multchart"],
    grade="Grade 2",
    title="Tell the time to 5 minutes",
    ican="I can tell and show the time to 5 minutes.",
    ccss="2.MD.C.7",
    wrm="WRM Year 3 · Summer Block 3 · Step 2",
    prereq=[
        dict(q=big("1 hour = {B} minutes"), a="60", slide="1 hour = ___ minutes"),
        dict(q=big("7 × 5 = {B}"), a="35", slide="7 × 5 = ___"),
        dict(q=big("Quarter past 3. The minute hand points to {B}."), a="3",
             slide="Quarter past 3. The minute hand points to ___."),
    ],
    intro=dict(
        vocab=[("minute hand", "the long hand"), ("past", "after the hour"), ("to", "before the next hour")],
        svg=clk(4, 35, r=110, minutes=True, halves=True),
        rule="The clock has 12 equal parts. 60 ÷ 12 = 5, so each number is 5 minutes. Right side: past. Left side: to.",
        stem="The minute hand points to ___. ___ × 5 = ___ minutes. It is ___ minutes past / to ___.",
    ),
    ido=[
        dict(prompt="What time is it?", svg=clk(2, 10, r=100, minutes=True), work=PAST, a="10 minutes past 2",
             notes="Minute hand on 2: 2 × 5 = 10. Right side: past. Hour hand just after 2. 10 minutes past 2."),
        dict(prompt="What time is it?", svg=clk(4, 35, r=100, minutes=True), work=TOO, a="25 minutes to 5",
             notes="Minute hand on 7: left side, so to. From 7 to 12 is 5 numbers: 5 × 5 = 25. Hour hand nearly at 5. 25 minutes to 5."),
    ],
    wedo=[
        dict(prompt="What time is it?", svg=clk(8, 50, r=100), work=TOO, a="10 minutes to 9",
             notes="Minute hand on 10: 2 numbers to the 12, 2 × 5 = 10. Left side: to. Hour hand nearly at 9."),
        dict(prompt="Draw the hands. Show 10:40.", svg=show_w(10, 40), a="Long hand on 8. Short hand between 10 and 11, nearly at 11.",
             notes="40 minutes: 40 ÷ 5 = 8, so the long hand points to 8. 10:40 is 20 minutes to 11: the short hand is between 10 and 11."),
        dict(prompt="Circle the time.", svg=clk(3, 25, r=95), work=choices(["25 minutes past 3", "5 minutes past 3", "25 minutes to 4"]),
             a="25 minutes past 3", notes="Minute hand on 5: 5 × 5 = 25. Right side: past. 25 minutes past 3."),
        dict(prompt="Draw the hands. Show quarter to 9.", svg=blank(r=105), a="Long hand on 9. Short hand nearly at 9.",
             notes="Quarter to: the long hand on 9. The short hand is nearly at 9, a little before it."),
    ],
    youdo=[
        dict(stars=1, prompt="What time is it?", svg=clk(5, 20, r=100, minutes=True), work=PAST, a="20 minutes past 5"),
        dict(stars=1, prompt="What time is it?", svg=clk(11, 5, r=100), work=PAST, a="5 minutes past 11"),
        dict(stars=1, prompt="Draw the hands. Show 7:35.", svg=show(7, 35), a="Long hand on 7. Short hand between 7 and 8."),
        dict(stars=2, prompt="What time is it?", svg=clk(1, 45, r=100), work=EITHER, a="15 minutes to 2 (quarter to 2)"),
        dict(stars=2, prompt="Tiny says: “It is 2 minutes past 5.” True or false? Explain.", svg=clk(5, 10, r=90), work=TF + lines(1),
             a="False. 2 × 5 = 10: it is 10 minutes past 5."),
        dict(stars=2, prompt="Draw the hands. Show 20 minutes to 4.", svg=blank(r=105), a="Long hand on 8. Short hand nearly at 4."),
        dict(stars=3, prompt="Huda says it is 50 minutes past 5. Omar says it is 10 minutes to 6. Who is correct? Explain why.",
             svg=clk(5, 50, r=90), work=fr(pick("Huda", "Omar", "Both")) + lines(2),
             a="Both. 50 minutes past 5 and 10 minutes to 6 are the same time: 50 + 10 = 60."),
        dict(stars=3, prompt="A lesson starts at 10 minutes past 9. It lasts 30 minutes. What time does it end? Draw the hands.",
             svg=blank(r=95), work=EITHER, a="40 minutes past 9 = 20 minutes to 10 (9:40)", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Draw the hands. Show 10:40.", svg=show_w(10, 40, r=95), a="Long hand on 8. Short hand between 10 and 11."),
        dict(wide=True, prompt="What time is it?", svg=clk(5, 20, r=90), work=PAST, a="20 minutes past 5"),
    ],
)
L["student_intro"] = "In this lesson we will tell and show the time to 5 minutes. Each number on the clock is 5 minutes."
finish_warm(L, WARM4, "Count in 5s on a number track for 8 × 5; count coins from the biggest; use base 10 for 245 + 130; share 18 counters into 2 groups.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 3 · Step 2 · Tell the time to 5 minutes"
L["guide_url"] = "https://drive.google.com/file/d/1qp54w7DDbZE5tNlS8Y_IrbrM6-Kyz75a/view"
L["guide"] = guide(
    one="The clock face has 12 equal parts and 60 ÷ 12 = 5, so each number is 5 minutes: “The minute hand points to ___, so it is ___ minutes past / to ___.”",
    dnm="the number under the minute hand is how many fives. Number 4 is 4 × 5 = 20 minutes, never “4 minutes”.",
    model="A geared clock with 5, 10 ... 55 around the outside; right half past, left half to; a plain digital display for the test format 10:40.",
    avoid="Reading the number as the minutes. Saying “15 past” or “30 past”: say quarter past, half past. Hour hand right on the number for a to time.",
    strands=["multiplication (fluency)", "money (last week)", "addition (last month)", "division (last term)"],
    checks=["1 hour = 60 minutes.", "7 × 5 = 35.", "Quarter past 3: the minute hand points to 3."],
    gate="if counting in 5s or the 5 times-table is shaky, stop: run the TA pre-teach (5-minute steps past the hour) first.",
    vocab=[("minute hand", "the long hand"), ("past", "after the hour"), ("to", "before the next hour")],
    words=["“Each number on the clock is 5 minutes.”", "“The minute hand points to ___. What is ___ × 5?”",
           "“Are we counting past the hour or to the next hour?”", "“We say quarter past and half past, not 15 or 30 past.”"],
    routine="Point to the minute hand, multiply by 5 (or count in 5s), choose past or to, check the hour hand, say the time.",
    route=["Show the 12 equal parts: 60 ÷ 12 = 5.", "Point to a number: × 5 for the minutes.", "Count in 5s round the clock.",
           "Split the face: past on the right, to on the left.", "Read 25 minutes to 5. Then draw hands for a digital time."],
    ido_watch=["<b>Says “2 minutes past”:</b> “Each number is 5 minutes. 2 × 5 = 10.”",
               "<b>Says “35 minutes to 5”:</b> “Left side: count to the 12, not from it.”"],
    talk="Partner A points to the minute hand and says “___ × 5 = ___”. Partner B says past or to and the time. Swap.",
    wedo_watch=["<b>10:40 drawn with the long hand on 10:</b> “40 minutes. 40 ÷ 5 = 8. The long hand points to 8.”",
                "<b>Short hand right on 9 for quarter to 9:</b> “It is not 9 yet. The hour hand is nearly at 9.”"],
    stuck="Give a geared clock. Turn the minute hand one number at a time and count in 5s aloud; watch the hour hand move.",
    indep="Check every student's first ★ problem within 2 minutes. Keep labelled clocks and the 5 times-table on the tables. Read each question aloud.",
    skip="Protect: read past times and draw a digital time. Leave the ★★★ “Explain why” and lesson-time items until reading times is secure.",
    exits=["10:40: long hand on 8, short hand between 10 and 11.", "20 minutes past 5: number × 5 on the past side."],
    show="Set the clock to 25 minutes to 3. “Is this 25 minutes to 3 or 25 minutes past 3? How do you know?”",
    stems="“The minute hand points to ___.” “___ × 5 = ___ minutes.” “It is ___ minutes past / to ___.”",
    support="Clocks with minute labels, a past / to face, a 5 times-table strip and mini whiteboards on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: minute hand, past, to.",
                      point="The long hand shows the minutes. 12 equal parts make 60 minutes, so each number is 5 minutes. Right side: past. Left side: to.",
                      ell="Trace the long hand: “minute hand”. Sweep the right side: “past”. Sweep the left side: “to”. Students echo and point.",
                      student="“The minute hand points to 7. It is 25 minutes to 5.” Choral, partner, alone.",
                      tier2="Use the labelled face. Touch each number and count 5, 10, 15 before reading the time.")

T = tool
attach(L, {
    "prereq": [
        N("In this problem we remember the minutes in 1 hour.", "60 minutes make 1 hour: the minute hand goes all the way round once.",
          ["Turn the minute hand once round.", "Count in 5s: 60.", "1 hour = 60 minutes."], "Frame: “1 hour is 60 minutes.”",
          "Count in 5s round a real clock.", "Writing 100. Response: “Time is not in 100s. Count round the clock.”", tools=[T(3, 0)]),
        N("In this problem we use the 5 times-table.", "7 × 5 = 35: 7 jumps of 5.", ["Count in 5s 7 times.", "5, 10, 15, 20, 25, 30, 35."],
          "Frame: “7 fives are 35.”", "Use fingers for the 7 jumps.", "Writing 12 (adds). Response: “7 groups of 5.”",
          tools=[{"k": "numbertrack", "from": 0, "to": 40}]),
        N("In this problem we remember quarter past.", "Quarter past: the minute hand has gone a quarter of the way round, to the 3.",
          ["Show quarter past 3 on a clock.", "Look at the long hand.", "It points to 3."], "Frame: “At quarter past, the minute hand points to 3.”",
          "Shade a quarter of a clock.", "Writing 15. Response: “Which number does the long hand point to?”",
          stuck="Gate: if counting in 5s is not secure, run the TA pre-teach first.", tools=[T(3, 15)]),
    ],
    "ido": [
        N("In this problem we read a time past the hour.", "12 equal parts, each 5 minutes: the hand on 2 is 2 × 5 = 10 minutes past.",
          ["Minute hand on 2.", "2 × 5 = 10.", "Right side: past.", "Hour hand just after 2.", "10 minutes past 2."],
          "Point to the labels outside the face. Frame: “2 × 5 = 10 minutes.”", "Touch each number as you count in 5s.",
          "Saying “2 minutes past 2”. Response: “Each number is 5 minutes.”", say="“The minute hand points to 2. What is 2 × 5?”",
          student="“It is 10 minutes past 2.”", tools=[T(2, 10)]),
        N("In this problem we read a time to the hour.", "On the left side we count the minutes left to the next hour: 7 to 12 is 5 numbers, 25 minutes.",
          ["Minute hand on 7: left side, to.", "Count to the 12: 5 numbers.", "5 × 5 = 25.", "Hour hand nearly at 5.", "25 minutes to 5."],
          "Frame: “It is 25 minutes to 5.” Gesture: sweep from 7 up to 12.", "Cover the right side. Count only the left side.",
          "Saying “35 minutes to 5” or “25 to 4”. Response: “Count to the 12. Which hour comes next?”", student="“It is 25 minutes to 5.”",
          tools=[T(4, 35)]),
    ],
    "wedo": [
        N("In this problem we read a time to the hour.", "Hand on 10: 2 numbers to the 12, 2 × 5 = 10. Hour hand nearly at 9.",
          ["Left side: to.", "2 numbers: 10 minutes.", "10 minutes to 9."], "Partner A counts, partner B says the time.",
          "Count back on a real clock.", "Writing 10 minutes to 8. Response: “The hour hand is nearly at 9.”", tools=[T(8, 50)]),
        N("In this problem we draw the hands for a digital time.", "40 minutes is 8 fives, so the long hand points to 8. 40 is past half past, so the short hand is nearly at 11.",
          ["Read 10:40: 10 hours, 40 minutes.", "40 ÷ 5 = 8: long hand to 8.", "Short hand between 10 and 11."],
          "Frame: “40 minutes: the long hand points to 8.”", "Count in 5s on a labelled clock until you say 40.",
          "Long hand on 10 or on 4. Response: “40 minutes. Count in 5s to 40.”", tools=[T(10, 40, digital_=True)]),
        N("In this problem we choose the time.", "Hand on 5: 5 × 5 = 25. Right side: past.", ["5 × 5 = 25.", "Past.", "Circle 25 minutes past 3."],
          "Read each choice aloud.", "Cross out the wrong choices first.", "Circling 5 minutes past 3. Response: “5 fives is how many?”", tools=[T(3, 25)]),
        N("In this problem we draw quarter to.", "Quarter to: the long hand on 9. The hour is not 9 yet, so the short hand is nearly at 9.",
          ["Long hand to 9.", "Short hand a little before 9."], "Frame: “Quarter to 9: the long hand is on 9.”",
          "Set a real clock first, then copy it.", "Short hand right on 9 or on 8. Response: “Is it 9 o'clock yet?”", tools=[T(8, 45)]),
    ],
    "youdo": [
        N("In this problem we read a time past the hour.", "Hand on 4: 4 × 5 = 20. 20 minutes past 5.", ["Minute hand on 4.", "4 × 5 = 20.", "Past. Hour: 5."],
          "Frame: “It is 20 minutes past 5.”", "Use the labels outside the face.", "Writing 4 minutes past 5. Response: “Each number is 5 minutes.”",
          tell="“Multiply by 5. Then look at the short hand.”", tools=[T(5, 20)]),
        N("In this problem we read a time past the hour.", "Hand on 1: 5 minutes past 11.", ["1 × 5 = 5.", "Past.", "Hour: 11."],
          "Frame: “It is 5 minutes past 11.”", "Give a labelled clock.", "Writing 5 minutes past 12. Response: “The short hand is just after 11.”",
          tell="“Check the short hand.”", tools=[T(11, 5)]),
        N("In this problem we draw the hands for a digital time.", "35 minutes is 7 fives: the long hand on 7. Short hand between 7 and 8.",
          ["35 ÷ 5 = 7.", "Long hand to 7.", "Short hand between 7 and 8."], "Frame: “35 minutes: the long hand points to 7.”",
          "Count in 5s on a labelled clock to 35.", "Long hand on 35 or 3. Response: “Count in 5s to 35.”",
          tell="“Minutes first: long hand. Then the short hand.”", tools=[T(7, 35, digital_=True)]),
        N("In this problem we choose past or to.", "Hand on 9 is on the left side: 3 numbers to the 12, 15 minutes to 2 (quarter to 2).",
          ["Left side: to.", "3 × 5 = 15.", "15 minutes to 2."], "Frame: “It is 15 minutes to 2.”", "Cover the right side.",
          "Writing 45 minutes to 2. Response: “Count to the 12.”", tell="“Left side: circle to.”", tools=[T(1, 45)]),
        N("In this problem we check what Tiny says.", "The number 2 means 2 fives: 10 minutes. Tiny is wrong.", ["Minute hand on 2.", "2 × 5 = 10.", "False: 10 minutes past 5."],
          "Frame: “It is false because 2 × 5 = 10.”", "Count in 5s on a labelled face.", "Circling true. Response: “Is each number 1 minute or 5 minutes?”",
          tell="“Work it out first. Then decide.”", tools=[T(5, 10)]),
        N("In this problem we draw a time to the hour.", "20 minutes to: 4 numbers back from 12, so the long hand on 8. Short hand nearly at 4.",
          ["Count back from 12: 4 numbers.", "Long hand to 8.", "Short hand nearly at 4."], "Frame: “20 minutes to 4: the long hand is on 8.”",
          "Count the left side aloud on a real clock.", "Long hand on 4 (past side). Response: “To is on the left side.”",
          tell="“To: count back from the 12.”", tools=[T(3, 40)]),
        N("In this problem we explain why 2 times match.", "50 minutes past 5 and 10 minutes to 6 are the same time because 50 + 10 = 60.",
          ["Read it past: 10 × 5 = 50.", "Read it to: 2 numbers to 12 = 10.", "Both are correct."], "Frame: “Both are correct because ___.”",
          "Use a geared clock; count both ways.", "Choosing only one. Response: “Count past. Then count to. Same time?”",
          tell="“Count past. Then count to.”", reveals="Links past and to times. Skip if overloaded.", tools=[T(5, 50)]),
        N("In this problem we find an end time.", "2 steps: start at 9:10, then add 30 minutes (6 jumps of 5): 9:40, 20 minutes to 10.",
          ["Draw the start: 10 minutes past 9.", "Add 30 minutes: 6 jumps of 5.", "End: 40 minutes past 9 = 20 minutes to 10.", "Draw the hands."],
          "Frame: “It ends at ___.”", "Turn a geared clock 6 numbers.", "Writing 9:30 (adds wrongly). Response: “Start at 10 past, then 30 more.”",
          tell="“Step 1: start time. Step 2: add 30 minutes.”", reveals="Plans 2 steps. Skip if overloaded.", tools=[T(9, 10)]),
    ],
    "exit": [
        N("In this problem we draw the hands for 10:40.", "Long hand on 8, short hand between 10 and 11.", ["40 ÷ 5 = 8.", "Long hand on 8.", "Short hand nearly at 11."],
          "Read the question aloud.", "Read aloud.", "Long hand on 4 or 10. Note it for tomorrow.", reveals="Shows a digital time on a clock."),
        N("In this problem we read a time.", "20 minutes past 5.", ["4 × 5 = 20.", "Past. Hour: 5."], "Read the question aloud.", "Read aloud.",
          "Writing 4 minutes past 5. Note it; do not correct now.", reveals="Number × 5 on the past side."),
    ],
})
keep_amounts(L)
