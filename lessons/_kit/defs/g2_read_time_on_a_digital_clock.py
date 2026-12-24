"""Grade 2 · Read time on a digital clock.
Sources: WRM Y3 Summer Block 3 (Time) Step 4 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). A 12-hour digital clock shows the hour, a colon, then the minutes PAST the hour (3:10 is 10 past 3).
Digital never shows "to": 5 to 6 is 55 minutes past 5, so 5:55. Write the hour first, use a colon and keep the zero
(8:07). Match analog and digital clocks; draw the hands for a digital time (CCSS test format 2.MD.C.7, e.g. 10:40).
No 24-hour clock and no a.m. / p.m. yet. Pictures are our own: analog and digital clocks. Test formats: multiple choice,
true or false, draw the hands, "Explain why". Year build yb46 (24 Nov)."""
import svg
from defs._yb46 import (N, attach, finish_warm, guide, gd, wq, Wm, calc, fr, frs, big, choices, TF, mc, clock, labeled,
                        dclock, clock_pair, svg, W)

DIG = fr("{B} : {B}")
CL = lambda t, d=True: {"k": "clock", "time": t, "digital": d, "hands": True}


def drawd(txt):
    """a digital time beside a blank analog clock: students draw the hands."""
    return W(svg.side_by_side(dclock(txt, w=220, h=110, fs=56), clock(None, r=110, write=True), gap=36))


WARM4 = [
    calc("6 × 5 =", "30", "Multiply", "fluency"),
    Wm(wq("What time is it?", clock(4, 20, r=100), "{B} minutes past 4"), "20 minutes past 4", "What time does the clock show?", "Time", "last week"),
    Wm(wq("Complete.", None, "45 + {B} = 60"), "15", "45 + ___ = 60", "Number bonds", "last month"),
    dict(q='<p class="big">30 + 45</p>', a="75", slide="30 + 45 = ___", strand="Add tens", when="last term", calc=True),
]

L = dict(
    id="G2_Read_time_on_a_digital_clock", warm_h=30, check_h=46,
    tools=["clock", "numberline", "hundred"],
    grade="Grade 2",
    title="Read time on a digital clock",
    ican="I can read and write the time on a digital clock.",
    ccss="2.MD.C.7",
    wrm="WRM Year 3 · Summer Block 3 · Step 4",
    prereq=[
        dict(q=wq("What time is it?", clock(9, 15, r=100)) + choices(["quarter past 9", "quarter to 9"]), a="quarter past 9",
             slide="What time does the clock show?"),
        dict(q=wq("Complete.", None, "1 hour = {B} minutes"), a="60", slide="1 hour = ___ minutes"),
        dict(q=big("60 − 5 = {B}"), a="55", slide="60 − 5 = ___"),
    ],
    intro=dict(
        vocab=[("digital", "a clock that shows the time with digits"), ("hour", "the number before the colon"), ("minute", "the number after the colon")],
        svg=clock_pair(3, 10),
        rule="A digital clock shows the hour, then the minutes past the hour. 3:10 is 10 minutes past 3.",
        stem="The hour is ___. It is ___ minutes past ___.",
    ),
    ido=[
        dict(prompt="Write the time on the digital clock.", svg=clock(3, 20, r=110), work=DIG, a="3:20",
             notes="The hour hand is just past 3, so the hour is 3. The minute hand is on 4: 20 minutes past. Write 3, a colon, then 20: 3:20."),
        dict(prompt="Write the time on the digital clock.", svg=clock(8, 7, r=110), work=DIG, a="8:07",
             notes="7 minutes past 8. The minutes always have 2 digits, so we write 07: 8:07, not 8:7."),
        dict(prompt="Write the time on the digital clock.", svg=clock(5, 55, r=110), work=DIG, a="5:55",
             notes="The analog time is 5 minutes to 6. Digital only counts past: 60 − 5 = 55 minutes past 5. So 5:55, not 6:05."),
    ],
    wedo=[
        dict(prompt="Write the time on the digital clock.", svg=clock(11, 30, r=110), work=DIG, a="11:30"),
        dict(prompt="Write the time on the digital clock.", svg=clock(6, 45, r=110), work=DIG, a="6:45"),
        dict(prompt="Draw the hands. Show the time.", svg=drawd("10:40"), work="", a="minute hand on 8; hour hand between 10 and 11"),
        dict(prompt="Khawla writes 20 past 4 as 20:4. Circle True or False.", svg=None, work=TF + DIG, a="False. 4:20"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the time on the digital clock.", svg=clock(7, 10, r=110), work=DIG, a="7:10"),
        dict(stars=1, prompt="Write the time on the digital clock.", svg=clock(2, 30, r=110), work=DIG, a="2:30"),
        dict(stars=1, prompt="Circle the time the digital clock shows.", svg=dclock("9:15"),
             work=mc(["15 minutes past 9", "9 minutes past 15", "15 minutes to 9"]), a="a) 15 minutes past 9"),
        dict(stars=2, prompt="The hands show a time. Write it on the digital clock.", svg=clock(8, 5, r=110), work=DIG, a="8:05"),
        dict(stars=2, prompt="Write the time on the digital clock.", svg=clock(10, 50, r=110), work=DIG, a="10:50"),
        dict(stars=2, prompt="Draw the hands. Show the time.", svg=drawd("4:25"), work="", a="minute hand on 5; hour hand between 4 and 5"),
        dict(stars=3, wide=True, prompt="Circle all the clocks that show 6:35.",
             svg=svg.stack(labeled([clock(6, 35, r=90), dclock("6:35", w=200, h=100, fs=50)], gap=60),   # 2 rows of 2: bigger clocks (audit G2)
                           str(labeled([clock(7, 35, r=90), dclock("7:25", w=200, h=100, fs=50)], gap=60)).replace(">A</text>", ">C</text>").replace(">B</text>", ">D</text>"), gap=24),
             work=choices(["A", "B", "C", "D"]), a="A and B"),
        dict(stars=3, wide=True, prompt="Tariq says: “5 minutes to 6 is 6:05.” Explain why Tariq is wrong.", svg=clock(5, 55, r=100),
             work=frs("60 − 5 = {B}", "It is {B} : {B}"), a="55; 5:55"),
    ],
    exit=[
        dict(wide=True, prompt="Write the time on the digital clock.", svg=clock(9, 45, r=110), work=DIG, a="9:45"),
        dict(wide=True, prompt="Draw the hands. Show the time.", svg=drawd("10:40"), work="", a="minute hand on 8; hour hand between 10 and 11"),
    ],
)
L["student_intro"] = "In this lesson we will read and write the time on a digital clock."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a clock for box 2, a number line to 60 for box 3 and base ten for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 3 · Step 4 · Read time on a digital clock"
L["guide_url"] = "https://drive.google.com/file/d/1UcuKF3AN4wouL3F6vttAEeCsZ0vV1cVQ/view"
L["guide"] = guide(
    one="A digital clock shows the hour, then the minutes past the hour (hh:mm): “The hour is ___. It is ___ minutes past ___.”",
    dnm="digital never shows “to”: 5 to 6 is 55 minutes past 5, so 5:55. Write the hour first and keep the zero: 8:07.",
    model="An analog clock beside a digital clock showing the same time (3:10).",
    avoid="The 24-hour clock and a.m. / p.m. (later); a dot instead of a colon (8.07).",
    strands=["multiply (fluency)", "time (last week)", "number bonds to 60 (last month)", "add 3-digit numbers (last term)"],
    checks=["Read quarter past.", "1 hour = 60 minutes.", "60 − 5 = 55."],
    gate="if reading the analog clock to 5 minutes is not secure, practice past times in 5s first.",
    vocab=[("digital", "a clock that shows the time with digits"), ("hour", "the number before the colon"), ("minute", "the number after the colon")],
    words=["“Which number is the hour? Which is the minutes?”", "“How many minutes past the hour?”", "“5 to 6: how many minutes past 5?”"],
    routine="Find the hour. Count the minutes past. Write hour, colon, minutes (2 digits).",
    route=["Show the same time on an analog and a digital clock.", "First number: hour. Second: minutes past.", "Read easy past times: 3:20, 8:07.",
           "Digital only shows past. Half past is the switch on analog.", "A “to” time: 60 − minutes, the hour stays: 5:55.",
           "Write digital from analog; draw the hands from digital."],
    ido_watch=["<b>Writes 20:3:</b> “Which comes first on a digital clock, the hour or the minutes?”",
               "<b>Writes 6:05 for 5 to 6:</b> “Has it got to 6 yet? How many minutes past 5?”"],
    talk="Partner A sets an analog clock. Partner B writes the digital time and reads it: “___ minutes past ___.” Swap.",
    wedo_watch=["<b>Draws the hour hand on 10:</b> “40 minutes past: is it nearly 11?”", "<b>Agrees with Khawla:</b> “Hour first, then minutes.”"],
    stuck="Give a digital frame card: hour box, colon, minutes box. Count the minutes past in 5s on the clock.",
    indep="Check every student's first ★ problem within 2 minutes. Clocks and digital frame cards at a station. Read each question aloud.",
    skip="Protect: hour first, minutes past, keep the zero. Leave “circle all” and Explain why until past times are secure.",
    exits=["9:45: writes a “to” time as minutes past.", "10:40: draws the hands for a digital time."],
    show="Show 5 to 6. “Tariq writes 6:05. What should it be? Why?”",
    stems="“The hour is ___. It is ___ minutes past ___.” “60 − ___ = ___ minutes past.”",
    support="Teaching clocks, a digital clock or frame card, a number line from 0 to 60.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: digital, hour, minute.",
                      point="A digital clock counts the minutes up from the last hour, so it always shows minutes past, never minutes to.",
                      ell="Point to the digits: “hour”, colon, “minutes”. Students echo while pointing.",
                      student="“3:10 is 10 minutes past 3.” Rehearse: choral, partner, on your own.",
                      tier2="Students set an analog clock and copy the time into a digital frame card: hour box, colon, minutes box.",
                      watch="Students who write the minutes first. Response: “Hour first, then minutes.”")

attach(L, {
    "prereq": [
        N("In this problem we read quarter past.", "The minute hand on 3 is quarter past.", ["Minute hand on 3.", "Hour: 9.", "Circle quarter past 9."],
          "Frame: “It is quarter past 9.”", "Use a teaching clock.", "Circling quarter to. Response: “Which side is the minute hand on?”", tools=[CL("9:15", False)]),
        N("In this problem we recall a fact.", "60 minutes in 1 hour.", ["Write 60."], "Frame: “1 hour is 60 minutes.”",
          "Count around a clock in 5s.", "Writing 100. Response: “Count in 5s around the clock.”", tools=[CL("12:00", False)]),
        N("In this problem we subtract from 60.", "60 − 5 = 55: we use this for “to” times.", ["Start at 60.", "Count back 5.", "Write 55."],
          "Frame: “60 take away 5 is 55.”", "Use a number line to 60.", "Writing 65. Response: “Count back.”", tools=[{"k": "numberline", "from": 50, "to": 60}]),
    ],
    "ido": [
        N("In this problem we write a past time.", "The hour is 3; 20 minutes past. Hour, colon, minutes: 3:20.", ["Hour: 3.", "Minutes past: 20.", "Write 3 : 20."],
          "Frame: “The hour is 3. It is 20 minutes past 3.”", "Use a digital frame card.", "Writing 20:3. Response: “Hour first.”",
          say="“Which number is the hour?”", tools=[CL("3:20")]),
        N("In this problem the minutes need a zero.", "7 minutes is written 07, so 8:07.", ["Hour: 8.", "Minutes: 7, written 07.", "Write 8 : 07."],
          "Frame: “It is 7 minutes past 8.”", "Show the 2 minute boxes.", "Writing 8:7 or 8:70. Response: “Minutes have 2 digits.”", tools=[CL("8:07")]),
        N("In this problem a “to” time becomes past.", "5 to 6 is 60 − 5 = 55 minutes past 5: 5:55.", ["The hour hand has not reached 6: hour 5.", "60 − 5 = 55.", "Write 5 : 55."],
          "Frame: “5 to 6 is 55 minutes past 5.”", "Count on from 5 o'clock in 5s on a clock.", "Writing 6:05. Response: “Has it got to 6 yet?”",
          say="“How many minutes past 5?”", tools=[CL("5:55")]),
    ],
    "wedo": [
        N("In this problem we write half past.", "Half past 11 is 30 minutes past: 11:30.", ["Hour: 11.", "Minutes: 30."], "Partner reads aloud.",
          "Use a frame card.", "Writing 11:50. Response: “Half past is 30.”", tools=[CL("11:30")]),
        N("In this problem quarter to becomes past.", "Quarter to 7 is 45 minutes past 6: 6:45.", ["Hour: 6.", "60 − 15 = 45.", "Write 6 : 45."],
          "Frame: “Quarter to 7 is 6:45.”", "Count in 5s from 12 to 9.", "Writing 7:15. Response: “Has it reached 7?”", tools=[CL("6:45")]),
        N("In this problem we draw the hands.", "10:40: minute hand on 8; hour hand past 10, nearer 11.", ["Minutes 40: count in 5s to 8.", "Hour hand past 10.", "Draw both."],
          "Frame: “The minute hand is on 8.”", "Set a teaching clock first.", "Minute hand on 4 (40 read as 4). Response: “Count in 5s to 40.”", tools=[CL("10:40")]),
        N("In this problem we check Khawla.", "The hour comes first: 4:20.", ["Hour first.", "Circle False.", "Write 4 : 20."], "Frame: “False. It is 4:20.”",
          "Frame card.", "Agreeing with Khawla. Response: “Which comes first?”", tools=[CL("4:20")]),
    ],
    "youdo": [
        N("In this problem we write a past time.", "7:10.", ["Hour: 7.", "Minutes: 10."], "Frame: “It is 10 minutes past 7.”", "Frame card.",
          "Writing 10:7. Response: “Hour first.”", tell="“Hour first, then minutes.”", tools=[CL("7:10")]),
        N("In this problem we write half past.", "2:30.", ["Hour: 2.", "Minutes: 30."], "Frame: “It is half past 2.”", "Frame card.",
          "Writing 2:50. Response: “Half past is 30 minutes.”", tell="“Half past is 30 minutes past.”", tools=[CL("2:30")]),
        N("In this problem we read a digital clock.", "9:15 is 15 minutes past 9.", ["Hour: 9.", "Minutes past: 15.", "Circle a."],
          "Frame: “9:15 is 15 minutes past 9.”", "Point to each part.", "Circling b. Response: “The first number is the hour.”",
          tell="“Digital is always past.”", tools=[CL("9:15")]),
        N("In this problem the minutes need a zero.", "5 minutes past 8: 8:05.", ["Hour: 8.", "Minutes: 05."], "Frame: “It is 5 minutes past 8.”",
          "Show 2 minute boxes.", "Writing 8:5 or 8:50. Response: “Minutes have 2 digits.”", tell="“Keep the zero.”", tools=[CL("8:05")]),
        N("In this problem a “to” time becomes past.", "10 to 11 is 50 minutes past 10: 10:50.", ["Hour: 10.", "60 − 10 = 50.", "Write 10 : 50."],
          "Frame: “10 to 11 is 10:50.”", "Count in 5s to 10 on the clock.", "Writing 11:10. Response: “Has it reached 11?”",
          tell="“Count minutes past the hour.”", tools=[CL("10:50")]),
        N("In this problem we draw the hands.", "4:25: minute hand on 5; hour hand a little less than halfway from 4 to 5.", ["Count in 5s to 25: 5.", "Hour hand past 4.", "Draw both."],
          "Frame: “The minute hand is on 5.”", "Set a clock first.", "Minute hand on 25 (no number). Response: “Count in 5s.”",
          tell="“Minutes: count in 5s to find the number.”", tools=[CL("4:25")]),
        N("In this problem we find all the 6:35s.", "A (analog) and B (digital) show 6:35.", ["Read each clock.", "Check hour and minutes.", "Circle A and B."],
          "Frame: “A shows 6:35.”", "Write each time under its clock.", "Circling C (7:35). Response: “Check the hour hand.”",
          tell="“There can be more than 1 answer.”", reveals="Matches analog and digital. Skip if overloaded.", tools=[CL("6:35")]),
        N("In this problem Tariq is wrong.", "It is not 6 yet. 60 − 5 = 55 minutes past 5: 5:55.", ["60 − 5 = 55.", "Hour: 5.", "Write 5 : 55."],
          "Frame: “It is 55 minutes past 5.”", "Show the clock at 5:55.", "Writing 6:05. Response: “Has the hour hand got to 6?”",
          tell="“Digital counts past the hour.”", reveals="Explains to as past. Skip if overloaded.", tools=[CL("5:55")]),
    ],
    "exit": [
        N("In this problem quarter to becomes past.", "9:45.", ["Hour: 9.", "Minutes: 45."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 10:15. Note it.", reveals="Writes a “to” time as past."),
        N("In this problem we draw the hands.", "10:40: minute hand on 8, hour hand nearer 11.", ["Minute hand on 8.", "Hour hand past 10."], "Read the question aloud.",
          "Read aloud.", "Minute hand on 4. Note it.", reveals="Draws a digital time."),
    ],
})


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W as Wn, warm, NL, EQ, ARR, BUN, PW, CLK, HUND


def _dig(t):
    h, m = t.split(":")
    mm = int(m)
    return S([f"Set a toy clock to {t}: short hand just past {h}, long hand on the {mm // 5 if mm % 5 == 0 else 'mark for ' + str(mm)}.",
              f"Count the minutes in 5s from 12: {mm} minutes past {h}.", f"Write the hour, then 2 digits for the minutes: {t}."],
             [f"Draw a digital box: {h} : {m}.", "Hours on the left. Minutes on the right."], f"“{mm} minutes past {h} is {t}.”",
             [CLK(t, digital=True, hands=True), NL(0, 60, 5, marks=[mm])])


def _draw(t):
    h, m = t.split(":")
    mm = int(m)
    return S([f"Read {t}: {mm} minutes past {h}.", f"Count in 5s around a toy clock to {mm}: the long hand points to {mm // 5}.",
              f"Put the short hand just past {h}, a bit more than half way to the next number." if mm > 30 else f"Put the short hand just past {h}."],
             [f"Draw the long hand to {mm // 5}. Draw a short hand between {h} and {int(h) % 12 + 1}."], "“Long hand: minutes. Short hand: hours.”",
             [CLK(t, digital=True, hands=True)])


sup(L, {
    "prereq": [
        S(["Set a toy clock: long hand on 3, short hand just past 9.", "A quarter of the way around: quarter past 9."], ["Draw a clock. Shade the quarter from 12 to 3."],
          "“Long hand on 3: quarter past.”", [CLK("9:15", digital=False, hands=True)]),
        S(["Turn the long hand once around a clock.", "Count the minutes in 5s: 5, 10 ... 60."], ["Draw a clock. Write 5, 10 ... 60 round it."],
          "“Once around is 60 minutes: 1 hour.”", [CLK("12:00", digital=False, hands=True), NL(0, 60, 5, marks=[60])]),
        S(["Put 60 cubes in 6 rods. Take away 5 cubes.", "55 are left."], ["Jump back 5 from 60 on a number line: 55."], "“60 take away 5 is 55.”",
          [NL(50, 60, marks=[55], jumps=[[60, 55, "−5"]])]),
    ],
    "ido": [_dig("3:20"), _dig("8:07"), _dig("5:55")],
    "wedo": [_dig("11:30"), _dig("6:45"), _draw("10:40"),
             S(["Set a toy clock to 20 past 4.", "The hour goes first: 4. Then the minutes: 20. 4:20."], ["Draw a digital box: 4 : 20.", "Label: hour, minutes."],
               "“Hour first, then minutes.”", [CLK("4:20", digital=True, hands=True)])],
    "youdo": [_dig("7:10"), _dig("2:30"),
              S(["Read the digital clock: 9:15.", "9 is the hour. 15 is the minutes past: 15 minutes past 9."], ["Draw a clock with the long hand on 3."],
                "“The number after the dots is minutes past.”", [CLK("9:15", digital=True, hands=True)]),
              _dig("8:05"), _dig("10:50"), _draw("4:25"),
              S(["Set a toy clock to 6:35. Hold it by each picture.", "A and B match. C shows 7:35. D shows 7:25."], ["Write the time under each clock. Circle the 6:35s."],
                "“Check the hour and the minutes.”", [CLK("6:35", digital=True, hands=True), CLK("7:35", digital=True, hands=True)]),
              S(["Set a toy clock to 5 minutes to 6.", "It is not yet 6: still in the 5 o’clock hour.", "60 − 5 = 55: 5:55."],
                ["Jump back 5 from 60 on a number line: 55.", "Write 5:55."], "“5 minutes to 6 is 55 minutes past 5.”",
                [CLK("5:55", digital=True, hands=True), NL(50, 60, marks=[55], jumps=[[60, 55, "−5"]])])],
    "exit": [_dig("9:45"), _draw("10:40")],
})

warm(L, [
    Wn("In this box we find 6 × 5.", ["6 groups of 5.", "Count in 5s: 5, 10 ... 30.", "Write 30."],
       "6 × 5 is 6 equal groups of 5.", "Frame: “6 groups of 5 is ___.”", "Count in 5s on fingers.",
       "Writing 11 (6 + 5). Response: “× means groups. Count in 5s.”", [EQ(6, 5), ARR(6, 5)],
       S(["Make 6 groups of 5 counters.", "Count in 5s: 5, 10 ... 30."], ["Draw 6 rows of 5 dots."], "“6 fives is 30.”", [ARR(6, 5)])),
    Wn("In this box we read minutes past 4.", ["The long hand points to 4.", "Count in 5s from 12: 5, 10, 15, 20.", "20 minutes past 4."],
       "Each number on the clock is 5 more minutes.", "Frame: “It is ___ minutes past 4.”", "Point to each number as you count in 5s.",
       "Writing 4 (the number it points to). Response: “Count the minutes in 5s.”", [CLK("4:20", digital=False, hands=True)],
       S(["Move the long hand of a toy clock from 12 to 4.", "Count in 5s as it moves: 20."], ["Draw a clock. Write 5, 10, 15, 20 by the numbers 1 to 4."],
         "“Count in 5s around the clock.”", [CLK("4:20", digital=False, hands=True), NL(0, 60, 5, marks=[20])])),
    Wn("In this box we find the bond to 60.", ["Start at 45.", "Count on in 5s to 60: 50, 55, 60.", "That is 15."],
       "Count on from 45 to 60 to find the missing part.", "Frame: “45 and ___ make 60.”", "Use a number line from 40 to 60.",
       "Writing 25. Response: “Count on to 60, not 70.”", [NL(40, 60, 5, jumps=[[45, 60, "+15"]]), PW(60, [45, "?"], answer=15)],
       S(["Put a counter on 45. Jump in 5s to 60: 3 jumps.", "3 fives is 15."], ["Draw a bar of 60. Mark 45. The rest is 15."], "“Count on to 60.”",
         [NL(40, 60, 5, jumps=[[45, 50, "+5"], [50, 55, "+5"], [55, 60, "+5"]]), PW(60, [45, "?"], answer=15)])),
    Wn("In this box we add 30 and 45.", ["30 is 3 tens.", "45 is 4 tens and 5 ones.", "7 tens and 5 ones: 75."],
       "Add the tens, then the ones.", "Frame: “3 tens and 4 tens is 7 tens.”", "Build both numbers with base 10.",
       "Writing 48 (30 as 3). Response: “30 is 3 tens.”", [BUN(75), HUND([45, 55, 65, 75])],
       S(["Build 45. Add 3 rods. Count in 10s: 55, 65, 75."], ["Find 45 on a 100 square. Jump down 3 rows: 75."], "“Only the tens change.”",
         [BUN(75), HUND([45, 55, 65, 75])])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The clock (digital shown) first, then the minutes as a number line in 5s.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "equalgroups", "groups": 6, "each": 5, "total": "?", "answer": 30}, {"k": "array", "rows": 6, "cols": 5, "showTotal": True}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"]]}],
        [{"k": "clock", "time": "4:20", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [20]}, {"k": "pvchart", "digits": 20}],
        [{"k": "numberline", "from": 40, "to": 60, "step": 5, "labels": "all", "jumps": [[45, 60, "+15"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 60, "parts": [45, "?"], "answer": 15}, {"k": "base10", "a": 45, "b": 15, "op": "+"}],
        [{"k": "bundles", "tens": 7, "ones": 5}, {"k": "hundred", "shade": [45, 55, 65, 75]}, {"k": "base10", "a": 30, "b": 45, "op": "+"}],
    ],
    "prereq": [
        [{"k": "clock", "time": "9:15", "digital": False, "hands": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
        [{"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [60]}],
        [{"k": "numberline", "from": 50, "to": 60}, {"k": "pvchart", "digits": 60}],
    ],
    "ido": [
        [{"k": "clock", "time": "3:20", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [20]}],
        [{"k": "clock", "time": "8:07", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [7]}],
        [{"k": "clock", "time": "5:55", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [55]}],
    ],
    "wedo": [
        [{"k": "clock", "time": "11:30", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [30]}],
        [{"k": "clock", "time": "6:45", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [45]}],
        [{"k": "clock", "time": "10:40", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [40], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"]]}],
        [{"k": "clock", "time": "4:20", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [20], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}],
    ],
    "youdo": [
        [{"k": "clock", "time": "7:10", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [10]}],
        [{"k": "clock", "time": "2:30", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [30]}],
        [{"k": "clock", "time": "9:15", "digital": True, "hands": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
        [{"k": "clock", "time": "8:05", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [5]}],
        [{"k": "clock", "time": "10:50", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [50]}],
        [{"k": "clock", "time": "4:25", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [25], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"]]}],
        [{"k": "clock", "time": "6:35", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [35], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"]]}],
        [{"k": "clock", "time": "5:55", "digital": True, "hands": True}, {"k": "numberline", "from": 50, "to": 60, "step": 1, "labels": "all", "marks": [55], "jumps": [[60, 55, "−5"]]}],
    ],
    "exit": [
        [{"k": "clock", "time": "9:45", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [45]}],
        [{"k": "clock", "time": "10:40", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [40], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"]]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 6, "each": 5, "total": "?", "answer": 30}, {"k": "array", "rows": 6, "cols": 5, "showTotal": True}),
        ({"k": "clock", "time": "4:20", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [20]}),
        ({"k": "numberline", "from": 40, "to": 60, "step": 5, "labels": "all", "jumps": [[45, 50, "+5"], [50, 55, "+5"], [55, 60, "+5"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 60, "parts": [45, "?"], "answer": 15}),
        ([{"k": "base10", "a": 30, "b": 45, "op": "+"}, {"k": "bundles", "tens": 3, "ones": 0}], {"k": "numberline", "from": 40, "to": 80, "step": 1, "labels": [45, 55, 65, 75], "jumps": [[45, 55, "+10"], [55, 65, "+10"], [65, 75, "+10"]]}),
    ],
    "prereq": [
        ({"k": "clock", "time": "9:15", "digital": False, "hands": True}, {"k": "clock", "time": "9:15", "digital": False, "hands": True}),
        ({"k": "clock", "time": "12:00", "digital": False, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [60]}),
        ({"k": "numberline", "from": 50, "to": 60, "step": 1, "labels": "all", "marks": [55], "jumps": [[60, 55, "−5"]]}, {"k": "numberline", "from": 50, "to": 60, "step": 1, "labels": "all", "marks": [55], "jumps": [[60, 55, "−5"]]}),
    ],
    "ido": [
        ({"k": "clock", "time": "3:20", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [20]}),
        ({"k": "clock", "time": "8:07", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [7]}),
        ({"k": "clock", "time": "5:55", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [55]}),
    ],
    "wedo": [
        ({"k": "clock", "time": "11:30", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [30]}),
        ({"k": "clock", "time": "6:45", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [45]}),
        ({"k": "clock", "time": "10:40", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [40], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"]]}),
        ({"k": "clock", "time": "4:20", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [20], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}),
    ],
    "youdo": [
        ({"k": "clock", "time": "7:10", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [10]}),
        ({"k": "clock", "time": "2:30", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [30]}),
        ({"k": "clock", "time": "9:15", "digital": True, "hands": True}, {"k": "clock", "time": "9:15", "digital": True, "hands": True}),
        ({"k": "clock", "time": "8:05", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [5]}),
        ({"k": "clock", "time": "10:50", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [50]}),
        ({"k": "clock", "time": "4:25", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [25], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"]]}),
        ({"k": "clock", "time": "6:35", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [35], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"]]}),
        ({"k": "clock", "time": "5:55", "digital": True, "hands": True}, {"k": "numberline", "from": 50, "to": 60, "step": 1, "labels": "all", "marks": [55], "jumps": [[60, 55, "−5"]]}),
    ],
    "exit": [
        ({"k": "clock", "time": "9:45", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [45]}),
        ({"k": "clock", "time": "10:40", "digital": True, "hands": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [40], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"]]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 × 5 with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'equalgroups', 'groups': 6, 'each': 5, 'total': '?', 'answer': 30}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'clock', 'time': '4:20', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show the missing number with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'numberline', 'from': 40, 'to': 60, 'step': 5, 'labels': 'all', 'jumps': [[45, 60, '+15']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 30 + 45 with your number cards.', choices=[74, 75, 76], answer=75, correct_when='Shows 75 (the number cards): 75', tool={'k': 'bundles', 'tens': 7, 'ones': 5}),
    ],
    "prereq": [
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['10 past 9', 'quarter past 9', '20 past 9'], answer='quarter past 9', correct_when='Points to or taps quarter past 9: quarter past 9', tool={'k': 'clock', 'time': '9:15', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'clock', 'time': '12:00', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 60 − 5 with your number cards.', choices=[54, 55, 56], answer=55, correct_when='Shows 55 (the number cards): 55', tool={'k': 'numberline', 'from': 50, 'to': 60}),
    ],
    "ido": [
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['3:15', '3:20', '3:25'], answer='3:20', correct_when='Points to or taps 3:20: 3:20', tool={'k': 'clock', 'time': '3:20', 'digital': True, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['8:06', '8:07', '8:08'], answer='8:07', correct_when='Points to or taps 8:07: 8:07', tool={'k': 'clock', 'time': '8:07', 'digital': True, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['5:50', '5:55', '6:00'], answer='5:55', correct_when='Points to or taps 5:55: 5:55', tool={'k': 'clock', 'time': '5:55', 'digital': True, 'hands': True}),
    ],
    "wedo": [
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['10:30', '11:30', '12:30'], answer='11:30', correct_when='Points to or taps 11:30: 11:30', tool={'k': 'clock', 'time': '11:30', 'digital': True, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['6:40', '6:45', '6:50'], answer='6:45', correct_when='Points to or taps 6:45: 6:45', tool={'k': 'clock', 'time': '6:45', 'digital': True, 'hands': True}),
        dict(mode='build', prompt='Use the clock to show the time.', correct_when='Builds it: minute hand on 8; hour hand between 10 and 11', tool={'k': 'clock', 'time': '10:40', 'digital': True, 'hands': True}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 4:20', tool={'k': 'clock', 'time': '4:20', 'digital': True, 'hands': True}),
    ],
    "youdo": [
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['7:05', '7:10', '7:15'], answer='7:10', correct_when='Points to or taps 7:10: 7:10', tool={'k': 'clock', 'time': '7:10', 'digital': True, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['1:30', '2:30', '3:30'], answer='2:30', correct_when='Points to or taps 2:30: 2:30', tool={'k': 'clock', 'time': '2:30', 'digital': True, 'hands': True}),
        dict(mode='point', prompt='Point to the time the digital clock shows.', correct_when='Points to a) 15 minutes past 9', tool={'k': 'clock', 'time': '9:15', 'digital': True, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['8:00', '8:05', '8:10'], answer='8:05', correct_when='Points to or taps 8:05: 8:05', tool={'k': 'clock', 'time': '8:05', 'digital': True, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['10:45', '10:50', '10:55'], answer='10:50', correct_when='Points to or taps 10:50: 10:50', tool={'k': 'clock', 'time': '10:50', 'digital': True, 'hands': True}),
        dict(mode='build', prompt='Use the clock to show the time.', correct_when='Builds it: minute hand on 5; hour hand between 4 and 5', tool={'k': 'clock', 'time': '4:25', 'digital': True, 'hands': True}),
        dict(mode='point', prompt='Point to all the clocks that show 6:35.', correct_when='Points to A and B', tool={'k': 'clock', 'time': '6:35', 'digital': True, 'hands': True}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): 55; 5:55', tool={'k': 'clock', 'time': '5:55', 'digital': True, 'hands': True}),
    ],
    "exit": [
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['9:40', '9:45', '9:50'], answer='9:45', correct_when='Points to or taps 9:45: 9:45', tool={'k': 'clock', 'time': '9:45', 'digital': True, 'hands': True}),
        dict(mode='build', prompt='Use the clock to show the time.', correct_when='Builds it: minute hand on 8; hour hand between 10 and 11', tool={'k': 'clock', 'time': '10:40', 'digital': True, 'hands': True}),
    ],
})

# g2-sheet-pictures (5 Dec): every clock face at least 4.5 cm across on paper, also in a picture of 2 or 4 clocks (defs/_pic_size.py).
from defs._pic_size import clock_faces_on_paper as _faces  # noqa: E402
_faces(L, 45, which=[('youdo', 6)])
