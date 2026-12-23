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
    calc("34 + 25 =", "59", "Addition", "last month"),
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
        dict(stars=2, prompt="Hamad says: “It is 2 minutes past 5.” True or false? Explain.", svg=clk(5, 10, r=90), work=TF + lines(1),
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
finish_warm(L, WARM4, "Count in 5s on a number track for 8 × 5; count coins from the biggest; use base 10 for 34 + 25; share 18 counters into 2 groups.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 3 · Step 2 · Tell the time to 5 minutes"
L["guide_url"] = "https://drive.google.com/file/d/1qp54w7DDbZE5tNlS8Y_IrbrM6-Kyz75a/view"
L["guide"] = guide(
    one="The clock face has 12 equal parts and 60 ÷ 12 = 5, so each number is 5 minutes: “The minute hand points to ___, so it is ___ minutes past / to ___.”",
    dnm="the number under the minute hand is how many fives. Number 4 is 4 × 5 = 20 minutes, never “4 minutes”.",
    model="A geared clock with 5, 10 ... 55 around the outside; right half past, left half to; a plain digital display for the assessment format 10:40.",
    avoid="Reading the number as the minutes. Saying “15 past” or “30 past”: say quarter past, half past. Hour hand right on the number for a to time.",
    strands=["multiplication (fluency)", "money (last week)", "addition (last month)", "division (last term)"],
    checks=["1 hour = 60 minutes.", "7 × 5 = 35.", "Quarter past 3: the minute hand points to 3."],
    gate="if counting in 5s or the 5 times-table is shaky, stop: run the instructional assistant pre-teach (5-minute steps past the hour) first.",
    vocab=[("minute hand", "the long hand"), ("past", "after the hour"), ("to", "before the next hour")],
    words=["“Each number on the clock is 5 minutes.”", "“The minute hand points to ___. What is ___ × 5?”",
           "“Are we counting past the hour or to the next hour?”", "“We say quarter past and half past, not 15 or 30 past.”"],
    routine="Point to the minute hand, multiply by 5 (or count in 5s), choose past or to, check the hour hand, say the time.",
    route=["Show the 12 equal parts: 60 ÷ 12 = 5.", "Point to a number: × 5 for the minutes.", "Count in 5s around the clock.",
           "Split the face: past on the right, to on the left.", "Read 25 minutes to 5. Then draw hands for a digital time."],
    ido_watch=["<b>Says “2 minutes past”:</b> “Each number is 5 minutes. 2 × 5 = 10.”",
               "<b>Says “35 minutes to 5”:</b> “Left side: count to the 12, not from it.”"],
    talk="Partner A points to the minute hand and says “___ × 5 = ___”. Partner B says past or to and the time. Swap.",
    wedo_watch=["<b>10:40 drawn with the long hand on 10:</b> “40 minutes. 40 ÷ 5 = 8. The long hand points to 8.”",
                "<b>Short hand right on 9 for quarter to 9:</b> “It is not 9 yet. The hour hand is nearly at 9.”"],
    stuck="Give a geared clock. Turn the minute hand one number at a time and count in 5s aloud; watch the hour hand move.",
    indep="Check every student's first ★ problem within 2 minutes. Keep labeled clocks and the 5 times-table on the tables. Read each question aloud.",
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
                      tier2="Use the labeled face. Touch each number and count 5, 10, 15 before reading the time.")

T = tool
attach(L, {
    "prereq": [
        N("In this problem we remember the minutes in 1 hour.", "60 minutes make 1 hour: the minute hand goes all the way around once.",
          ["Turn the minute hand once around.", "Count in 5s: 60.", "1 hour = 60 minutes."], "Frame: “1 hour is 60 minutes.”",
          "Count in 5s around a real clock.", "Writing 100. Response: “Time is not in 100s. Count around the clock.”", tools=[T(3, 0)]),
        N("In this problem we use the 5 times-table.", "7 × 5 = 35: 7 jumps of 5.", ["Count in 5s 7 times.", "5, 10, 15, 20, 25, 30, 35."],
          "Frame: “7 fives are 35.”", "Use fingers for the 7 jumps.", "Writing 12 (adds). Response: “7 groups of 5.”",
          tools=[{"k": "numbertrack", "from": 0, "to": 40}]),
        N("In this problem we remember quarter past.", "Quarter past: the minute hand has gone a quarter of the way around, to the 3.",
          ["Show quarter past 3 on a clock.", "Look at the long hand.", "It points to 3."], "Frame: “At quarter past, the minute hand points to 3.”",
          "Shade a quarter of a clock.", "Writing 15. Response: “Which number does the long hand point to?”",
          stuck="Gate: if counting in 5s is not secure, run the instructional assistant pre-teach first.", tools=[T(3, 15)]),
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
          "Frame: “40 minutes: the long hand points to 8.”", "Count in 5s on a labeled clock until you say 40.",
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
          "Frame: “It is 5 minutes past 11.”", "Give a labeled clock.", "Writing 5 minutes past 12. Response: “The short hand is just after 11.”",
          tell="“Check the short hand.”", tools=[T(11, 5)]),
        N("In this problem we draw the hands for a digital time.", "35 minutes is 7 fives: the long hand on 7. Short hand between 7 and 8.",
          ["35 ÷ 5 = 7.", "Long hand to 7.", "Short hand between 7 and 8."], "Frame: “35 minutes: the long hand points to 7.”",
          "Count in 5s on a labeled clock to 35.", "Long hand on 35 or 3. Response: “Count in 5s to 35.”",
          tell="“Minutes first: long hand. Then the short hand.”", tools=[T(7, 35, digital_=True)]),
        N("In this problem we choose past or to.", "Hand on 9 is on the left side: 3 numbers to the 12, 15 minutes to 2 (quarter to 2).",
          ["Left side: to.", "3 × 5 = 15.", "15 minutes to 2."], "Frame: “It is 15 minutes to 2.”", "Cover the right side.",
          "Writing 45 minutes to 2. Response: “Count to the 12.”", tell="“Left side: circle to.”", tools=[T(1, 45)]),
        N("In this problem we check what Hamad says.", "The number 2 means 2 fives: 10 minutes. Hamad is wrong.", ["Minute hand on 2.", "2 × 5 = 10.", "False: 10 minutes past 5."],
          "Frame: “It is false because 2 × 5 = 10.”", "Count in 5s on a labeled face.", "Circling true. Response: “Is each number 1 minute or 5 minutes?”",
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
        N("In this problem we draw the hands for 10:40.", "Each number is 5 minutes, so 40 minutes is 8 fives: the long hand on 8; the hour is not 11 yet, so the short hand is between 10 and 11.", ["40 ÷ 5 = 8.", "Long hand on 8.", "Short hand nearly at 11."],
          "Read the question aloud.", "Read aloud.", "Long hand on 4 or 10. Note it for tomorrow.", reveals="Shows a digital time on a clock.", tools=[T(10, 40, digital_=True)]),
        N("In this problem we read a time.", "Each number is 5 minutes, so the hand on 4 is 4 × 5 = 20, on the right side: 20 minutes past 5.", ["4 × 5 = 20.", "Past. Hour: 5."], "Read the question aloud.", "Read aloud.",
          "Writing 4 minutes past 5. Note it; do not correct now.", reveals="Number × 5 on the past side.", tools=[T(5, 20)]),
    ],
})
keep_amounts(L)

# ---------------------------------------------------------------- 26 Nov: support card on every problem + warm-up guides
from lessons import _gd as _gd0


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = p["guide"] + _gd0(support=s)


def _read(h, m):
    n = m // 5
    if m <= 30:
        t, words = f"{m} minutes past {h}", f"Count in 5s from 12 to {n}: {', '.join(str(5 * i) for i in range(1, n + 1))}."
    else:
        k = (60 - m) // 5
        t, words = f"{60 - m} minutes to {h + 1}", f"Count in 5s from {n} up to 12: {', '.join(str(5 * i) for i in range(1, k + 1))}."
    return _S([f"Set a geared clock to {h}:00.", f"Turn the minute hand to {n}, counting in 5s.", "Watch the hour hand move a little.", f"Say: {t}."],
              ["Draw a clock. Write 5, 10 ... 55 outside the numbers.", words, "Right side: past. Left side: to."],
              f"“Each number is 5 minutes. {t}.”", [T(h, m), {"k": "numbertrack", "from": 0, "to": 60, "label": "Count in 5s"}])


def _draw(h, m, digi=True):
    n = m // 5
    return _S([f"Set a geared clock to {h}:00.", f"Count in 5s to {m}: the long hand stops on {n}.", f"Look: the short hand has moved past {h}."],
              [f"Draw the long hand to {n}.", f"Draw the short hand just past {h}" + (" (more than half way to the next number)." if m > 30 else ".")],
              f"“{m} minutes is {n} fives, so the long hand points to {n}.”", [T(h, m, digital_=digi)])


_add_support(L, {
    "prereq": [
        _S(["Turn the minute hand on a clock once all the way around.", "Count in 5s at each number: 60."], ["Draw a clock. Write 5, 10 ... 60 round it."], "“One turn of the minute hand is 60 minutes.”", [T(3, 0)]),
        _S(["Make 7 towers of 5 cubes.", "Count in 5s: 35."], ["Number track 0 to 40: jump 5 seven times."], "“7 fives are 35.”", [{"k": "numbertrack", "from": 0, "to": 40}, {"k": "equalgroups", "groups": 7, "each": 5, "total": 35}]),
        _S(["Fold a paper circle into 4 quarters.", "Turn the minute hand a quarter turn from 12: it stops on 3."], ["Draw a clock. Shade from 12 to 3."], "“Quarter past: a quarter of the way around.”", [T(3, 15)]),
    ],
    "ido": [_read(2, 10), _read(4, 35)],
    "wedo": [_read(8, 50), _draw(10, 40), _read(3, 25),
             _S(["Set a clock to 9:00.", "Turn it back a quarter turn: the long hand on 9.", "The short hand is just before 9."], ["Draw the long hand to 9 and the short hand nearly at 9."],
                "“Quarter to 9: it is not 9 yet.”", [T(8, 45)])],
    "youdo": [_read(5, 20), _read(11, 5), _draw(7, 35), _read(1, 45), _read(5, 10),
              _S(["Set a clock to 4:00.", "Turn it back 4 numbers from 12: the long hand on 8.", "The short hand is nearly at 4."], ["Draw the long hand to 8 and the short hand nearly at 4."],
                 "“To: count back from 12.”", [T(3, 40)]),
              _S(["Set a clock to 5:50.", "Count in 5s from 12 to 10: 50 minutes past 5.", "Count from 10 up to 12: 10 minutes to 6.", "Both are the same time."],
                 ["Draw the clock. Mark 50 on one side and 10 on the other: 50 + 10 = 60."], "“Past and to: two ways to say one time.”", [T(5, 50)]),
              _S(["Set a clock to 9:10.", "Turn the minute hand 6 numbers (30 minutes): 5, 10 ... 30.", "Read: 9:40, 20 minutes to 10."], ["Number line 9:10 to 9:40 in jumps of 5 minutes: 6 jumps."],
                 "“Start time, then add 30 minutes.”", [{"k": "clock", "time": "9:10", "to": "9:40"}])],
    "exit": [_draw(10, 40), _read(5, 20)],
})

L["warm4_guides"] = [
    _gd0(intro="Box 1: we multiply 8 by 5.", steps=["8 × 5 is 8 groups of 5.", "Count in 5s 8 times: 40."], point="8 equal groups of 5: count in 5s 8 times.", ell="Frame: “8 fives are ___.”",
         tier2="Count on a number track.", watch="Writing 13. Response: “× means groups.”", tools=[{"k": "equalgroups", "groups": 8, "each": 5, "total": 40}],
         support=_S(["Make 8 towers of 5 cubes.", "Count in 5s: 40."], ["Number track 0 to 40 in jumps of 5."], "“8 fives are 40.”", [{"k": "equalgroups", "groups": 8, "each": 5, "total": 40}])),
    _gd0(intro="Box 2: we count dirhams.", steps=["50.", "75.", "85."], point="Start with the coin worth the most, then count on.", ell="Frame: “There are ___ dh.”",
         tier2="Use play coins.", watch="Writing 3. Response: “What is each coin worth?”", tools=[{"k": "coins", "coins": [50, 25, 10]}],
         support=_S(["Lay out play coins 50, 25, 10.", "Count on: 50, 75, 85."], ["Write the count under each coin."], "“Start with the biggest coin.”", [{"k": "coins", "coins": [50, 25, 10]}])),
    _gd0(intro="Box 3: we add 34 and 25.", steps=["Ones: 4 + 5 = 9.", "Tens: 30 + 20 = 50.", "50 + 9 = 59."], point="Tens with tens, ones with ones: 5 tens and 9 ones.", ell="Frame: “34 + 25 = ___.”",
         tier2="Use base 10.", watch="Writing 95. Response: “Tens first, then ones.”", tools=[{"k": "column", "op": "+", "a": 34, "b": 25}],
         support=_S(["Make 34 and 25 with rods and cubes.", "Push the rods together: 5 tens. Cubes: 9. 59."], ["Number line: 34, jump 20 to 54, jump 5 to 59."], "“Tens with tens, ones with ones.”",
                    [{"k": "numberline", "from": 30, "to": 60, "step": 2, "labels": [30, 34, 54, 59, 60], "jumps": [[34, 54, "+20"], [54, 59, "+5"]]}])),
    _gd0(intro="Box 4: we halve 18.", steps=["Share 18 into 2 equal groups.", "9 each."], point="÷ 2 shares into 2 equal groups: 9 and 9 make 18.", ell="Frame: “18 ÷ 2 = ___.”",
         tier2="Share 18 counters onto 2 plates.", watch="Writing 16. Response: “Share, not take away.”", tools=[{"k": "barmodel", "mode": "share", "total": 18, "groups": 2, "each": "?", "answer": 9}],
         support=_S(["Share 18 counters onto 2 plates, 1 at a time.", "Count 1 plate: 9."], ["Draw a bar of 18 split into 2 equal parts: 9 each."], "“Double 9 is 18, so half of 18 is 9.”",
                    [{"k": "barmodel", "mode": "share", "total": 18, "groups": 2, "each": "?", "answer": 9}])),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The clock first, then the minutes counted in 5s on a line.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "equalgroups", "groups": 8, "each": 5, "total": 40}, {"k": "array", "rows": 8, "cols": 5}, {"k": "numberline", "from": 0, "to": 40, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"]]}],
        [{"k": "coins", "coins": [50, 25, 10]}, {"k": "numberline", "from": 50, "to": 85, "step": 5, "labels": [50, 75, 85], "jumps": [[50, 75, "+25"], [75, 85, "+10"]]}],
        [{"k": "column", "op": "+", "a": 34, "b": 25}, {"k": "numberline", "from": 30, "to": 60, "step": 2, "labels": [30, 34, 54, 59, 60], "jumps": [[34, 54, "+20"], [54, 59, "+5"]]}, {"k": "base10", "a": 34, "b": 25, "op": "+"}],
        [{"k": "barmodel", "mode": "share", "total": 18, "groups": 2, "each": "?", "answer": 9}, {"k": "barbuilder", "story": "18 ÷ 2 = ___", "target": {"mode": "share", "total": 18, "groups": 2, "each": "?", "answer": 9}}],
    ],
    "prereq": [
        [{"k": "clock", "time": "3:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [3]}],
        [{"k": "numberline", "from": 0, "to": 40, "step": 1, "labels": "all"}, {"k": "numbertrack", "from": 0, "to": 40}, {"k": "equalgroups", "groups": 7, "each": 5, "total": 35}],
        [{"k": "clock", "time": "3:15", "digital": False, "hands": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
    ],
    "ido": [
        [{"k": "clock", "time": "2:10", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [10], "jumps": [[0, 5, "+5"], [5, 10, "+5"]]}, {"k": "numbertrack", "from": 0, "to": 60, "label": "Count in 5s"}],
        [{"k": "clock", "time": "4:35", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [35], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"]]}, {"k": "numbertrack", "from": 0, "to": 60, "label": "Count in 5s"}],
    ],
    "wedo": [
        [{"k": "clock", "time": "8:50", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [50], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"], [40, 45, "+5"], [45, 50, "+5"]]}, {"k": "numbertrack", "from": 0, "to": 60, "label": "Count in 5s"}],
        [{"k": "clock", "time": "10:40", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [40], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"]]}],
        [{"k": "clock", "time": "3:25", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [25], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"]]}, {"k": "numbertrack", "from": 0, "to": 60, "label": "Count in 5s"}],
        [{"k": "clock", "time": "8:45", "digital": False, "hands": True}, {"k": "fractioncircles", "den": 4, "shaded": 3}],
    ],
    "youdo": [
        [{"k": "clock", "time": "5:20", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [20], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}, {"k": "numbertrack", "from": 0, "to": 60, "label": "Count in 5s"}],
        [{"k": "clock", "time": "11:05", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [5], "jumps": [[0, 5, "+5"]]}, {"k": "numbertrack", "from": 0, "to": 60, "label": "Count in 5s"}],
        [{"k": "clock", "time": "7:35", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [35], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"]]}],
        [{"k": "clock", "time": "1:45", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 1, "labels": "all"}, {"k": "numbertrack", "from": 0, "to": 60, "label": "Count in 5s"}],
        [{"k": "clock", "time": "5:10", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [10], "jumps": [[0, 5, "+5"], [5, 10, "+5"]]}, {"k": "numbertrack", "from": 0, "to": 60, "label": "Count in 5s"}],
        [{"k": "clock", "time": "3:40", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [40], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"]]}],
        [{"k": "clock", "time": "5:50", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [50], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"], [40, 45, "+5"], [45, 50, "+5"]]}],
        [{"k": "clock", "time": "9:10", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [10], "jumps": [[0, 5, "+5"], [5, 10, "+5"]]}, {"k": "timeline", "start": "9:10", "end": "9:40", "ticks": 5}],
    ],
    "exit": [
        [{"k": "clock", "time": "10:40", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [40], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"]]}],
        [{"k": "clock", "time": "5:20", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [20], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}, {"k": "numbertrack", "from": 0, "to": 60, "label": "Count in 5s"}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 8, "each": 5, "total": 40}, {"k": "numberline", "from": 0, "to": 40, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"]]}),
        ({"k": "coins", "coins": [50, 25, 10]}, {"k": "numberline", "from": 50, "to": 85, "step": 5, "labels": [50, 75, 85], "jumps": [[50, 75, "+25"], [75, 85, "+10"]]}),
        ([{"k": "base10", "a": 34, "b": 25, "op": "+"}, {"k": "bundles", "tens": 3, "ones": 4}], {"k": "numberline", "from": 30, "to": 60, "step": 2, "labels": [30, 34, 54, 59, 60], "jumps": [[34, 54, "+20"], [54, 59, "+5"]]}),
        ({"k": "barmodel", "mode": "share", "total": 18, "groups": 2, "each": "?", "answer": 9}, [{"k": "barbuilder", "story": "18 ÷ 2 = ___", "target": {"mode": "share", "total": 18, "groups": 2, "each": "?", "answer": 9}}, {"k": "barmodel", "mode": "share", "total": 18, "groups": 2, "each": "?", "answer": 9}]),
    ],
    "prereq": [
        ({"k": "clock", "time": "3:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [3]}),
        ({"k": "equalgroups", "groups": 7, "each": 5, "total": 35}, {"k": "numberline", "from": 0, "to": 40, "step": 1, "labels": "all"}),
        ({"k": "clock", "time": "3:15", "digital": False, "hands": True}, {"k": "clock", "time": "3:15", "digital": False, "hands": True}),
    ],
    "ido": [
        ({"k": "clock", "time": "2:10", "digital": False, "hands": True}, {"k": "numbertrack", "from": 0, "to": 60, "label": "Count in 5s"}),
        ({"k": "clock", "time": "4:35", "digital": False, "hands": True}, {"k": "numbertrack", "from": 0, "to": 60, "label": "Count in 5s"}),
    ],
    "wedo": [
        ({"k": "clock", "time": "8:50", "digital": False, "hands": True}, {"k": "numbertrack", "from": 0, "to": 60, "label": "Count in 5s"}),
        ({"k": "clock", "time": "10:40", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [40], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"]]}),
        ({"k": "clock", "time": "3:25", "digital": False, "hands": True}, {"k": "numbertrack", "from": 0, "to": 60, "label": "Count in 5s"}),
        ({"k": "clock", "time": "8:45", "digital": False, "hands": True}, {"k": "clock", "time": "8:45", "digital": False, "hands": True}),
    ],
    "youdo": [
        ({"k": "clock", "time": "5:20", "digital": False, "hands": True}, {"k": "numbertrack", "from": 0, "to": 60, "label": "Count in 5s"}),
        ({"k": "clock", "time": "11:05", "digital": False, "hands": True}, {"k": "numbertrack", "from": 0, "to": 60, "label": "Count in 5s"}),
        ({"k": "clock", "time": "7:35", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [35], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"]]}),
        ({"k": "clock", "time": "1:45", "digital": False, "hands": True}, {"k": "numbertrack", "from": 0, "to": 60, "label": "Count in 5s"}),
        ({"k": "clock", "time": "5:10", "digital": False, "hands": True}, {"k": "numbertrack", "from": 0, "to": 60, "label": "Count in 5s"}),
        ({"k": "clock", "time": "3:40", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [40], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"]]}),
        ({"k": "clock", "time": "5:50", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [50], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"], [40, 45, "+5"], [45, 50, "+5"]]}),
        ({"k": "clock", "time": "9:10", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [10], "jumps": [[0, 5, "+5"], [5, 10, "+5"]]}),
    ],
    "exit": [
        ({"k": "clock", "time": "10:40", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [40], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"]]}),
        ({"k": "clock", "time": "5:20", "digital": False, "hands": True}, {"k": "numbertrack", "from": 0, "to": 60, "label": "Count in 5s"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 × 5 with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'equalgroups', 'groups': 8, 'each': 5, 'total': 40}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['75 dh', '85 dh', '95 dh'], answer='85 dh', correct_when='Points to or taps 85 dh: 85 dh', tool={'k': 'coins', 'coins': [50, 25, 10]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 34 + 25 with your number cards.', choices=[58, 59, 60], answer=59, correct_when='Shows 59 (the number cards): 59', tool={'k': 'numberline', 'from': 30, 'to': 60, 'step': 2, 'labels': [30, 34, 54, 59, 60], 'jumps': [[34, 54, '+20'], [54, 59, '+5']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 18 ÷ 2 on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'barmodel', 'mode': 'share', 'total': 18, 'groups': 2, 'each': '?', 'answer': 9}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'clock', 'time': '3:00', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 × 5 with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 (the number cards): 35', tool={'k': 'numberline', 'from': 0, 'to': 40, 'step': 1, 'labels': 'all'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'clock', 'time': '3:15', 'digital': False, 'hands': True}),
    ],
    "ido": [
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['5 past 2', '10 past 2', 'quarter past 2'], answer='10 past 2', correct_when='Points to or taps 10 past 2: 10 minutes past 2', tool={'k': 'clock', 'time': '2:10', 'digital': False, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['half past 4', '25 to 5', '20 to 5'], answer='25 to 5', correct_when='Points to or taps 25 to 5: 25 minutes to 5', tool={'k': 'clock', 'time': '4:35', 'digital': False, 'hands': True}),
    ],
    "wedo": [
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['quarter to 9', '10 to 9', '5 to 9'], answer='10 to 9', correct_when='Points to or taps 10 to 9: 10 minutes to 9', tool={'k': 'clock', 'time': '8:50', 'digital': False, 'hands': True}),
        dict(mode='build', prompt='Use the clock to show 10:40.', correct_when='Builds it: Long hand on 8. Short hand between 10 and 11, nearly at 11.', tool={'k': 'clock', 'time': '10:40', 'digital': True, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the right time.', choices=['20 past 3', '25 past 3', 'half past 3'], answer='25 past 3', correct_when='Points to or taps 25 past 3: 25 minutes past 3', tool={'k': 'clock', 'time': '3:25', 'digital': False, 'hands': True}),
        dict(mode='build', prompt='Use the clock to show quarter to 9.', correct_when='Builds it: Long hand on 9. Short hand nearly at 9.', tool={'k': 'clock', 'time': '8:45', 'digital': False, 'hands': True}),
    ],
    "youdo": [
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['quarter past 5', '20 past 5', '25 past 5'], answer='20 past 5', correct_when='Points to or taps 20 past 5: 20 minutes past 5', tool={'k': 'clock', 'time': '5:20', 'digital': False, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=["11 o'clock", '5 past 11', '10 past 11'], answer='5 past 11', correct_when='Points to or taps 5 past 11: 5 minutes past 11', tool={'k': 'clock', 'time': '11:05', 'digital': False, 'hands': True}),
        dict(mode='build', prompt='Use the clock to show 7:35.', correct_when='Builds it: Long hand on 7. Short hand between 7 and 8.', tool={'k': 'clock', 'time': '7:35', 'digital': True, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['20 to 2', 'quarter to 2', '10 to 2'], answer='quarter to 2', correct_when='Points to or taps quarter to 2: 15 minutes to 2 (quarter to 2)', tool={'k': 'clock', 'time': '1:45', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 2 × 5 = 10: it is 10 minutes past 5.', tool={'k': 'clock', 'time': '5:10', 'digital': False, 'hands': True}),
        dict(mode='build', prompt='Use the clock to show 20 minutes to 4.', correct_when='Builds it: Long hand on 8. Short hand nearly at 4.', tool={'k': 'clock', 'time': '3:40', 'digital': False, 'hands': True}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): Both. 50 minutes past 5 and 10 minutes to 6 are the same time: 50 + 10 = 60.', tool={'k': 'clock', 'time': '5:50', 'digital': False, 'hands': True}),
        dict(mode='build', prompt='Use the clock to show the hands.', correct_when='Builds it: 40 minutes past 9 = 20 minutes to 10 (9:40)', tool={'k': 'clock', 'time': '9:10', 'digital': False, 'hands': True}),
    ],
    "exit": [
        dict(mode='build', prompt='Use the clock to show 10:40.', correct_when='Builds it: Long hand on 8. Short hand between 10 and 11.', tool={'k': 'clock', 'time': '10:40', 'digital': True, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['quarter past 5', '20 past 5', '25 past 5'], answer='20 past 5', correct_when='Points to or taps 20 past 5: 20 minutes past 5', tool={'k': 'clock', 'time': '5:20', 'digital': False, 'hands': True}),
    ],
})
