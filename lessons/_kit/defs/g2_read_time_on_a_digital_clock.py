"""Grade 2 · Read time on a digital clock.
Sources: WRM Y3 Summer Block 3 (Time) Step 4 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). A 12-hour digital clock shows the hour, a colon, then the minutes PAST the hour (3:10 is 10 past 3).
Digital never shows "to": 5 to 6 is 55 minutes past 5, so 5:55. Write the hour first, use a colon and keep the zero
(8:07). Match analog and digital clocks; draw the hands for a digital time (CCSS test format 2.MD.C.7, e.g. 10:40).
No 24-hour clock and no a.m. / p.m. yet. Pictures are our own: analog and digital clocks. Test formats: multiple choice,
true or false, draw the hands, "Explain why". Year build yb46 (24 Nov)."""
from defs._yb46 import (N, attach, finish_warm, guide, gd, wq, Wm, calc, fr, frs, big, choices, TF, mc, clock, labeled,
                        dclock, clock_pair, svg, W)

DIG = fr("{B} : {B}")
CL = lambda t, d=True: {"k": "clock", "time": t, "digital": d, "hands": True}


def drawd(txt):
    """a digital time beside a blank analog clock: students draw the hands."""
    return W(svg.side_by_side(dclock(txt, w=220, h=110, fs=56), clock(None, r=110, write=True), gap=36))


WARM4 = [
    calc("6 × 5 =", "30", "Multiply", "fluency"),
    Wm(wq("What time is it?", clock(4, 20, r=100), "{B} minutes past 4"), "20", "What time does the clock show?", "Time", "last week"),
    Wm(wq("Complete.", None, "45 + {B} = 60"), "15", "45 + ___ = 60", "Number bonds", "last month"),
    dict(q='<p class="big">300 + 450</p>', a="750", slide="300 + 450 = ___", strand="Add 3-digit numbers", when="last term", calc=True),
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
        dict(prompt="Tiny writes 20 past 4 as 20:4. Circle True or False.", svg=None, work=TF + DIG, a="False. 4:20"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the time on the digital clock.", svg=clock(7, 10, r=110), work=DIG, a="7:10"),
        dict(stars=1, prompt="Write the time on the digital clock.", svg=clock(2, 30, r=110), work=DIG, a="2:30"),
        dict(stars=1, prompt="Circle the time the digital clock shows.", svg=dclock("9:15"),
             work=mc(["15 minutes past 9", "9 minutes past 15", "15 minutes to 9"]), a="a) 15 minutes past 9"),
        dict(stars=2, prompt="Write the time on the digital clock.", svg=clock(1, 5, r=110), work=DIG, a="1:05"),
        dict(stars=2, prompt="Write the time on the digital clock.", svg=clock(10, 50, r=110), work=DIG, a="10:50"),
        dict(stars=2, prompt="Draw the hands. Show the time.", svg=drawd("4:25"), work="", a="minute hand on 5; hour hand between 4 and 5"),
        dict(stars=3, wide=True, prompt="Circle all the clocks that show 6:35.",
             svg=labeled([clock(6, 35, r=90), dclock("6:35", w=200, h=100, fs=50), clock(7, 35, r=90), dclock("7:25", w=200, h=100, fs=50)], gap=24),
             work=choices(["A", "B", "C", "D"]), a="A and B"),
        dict(stars=3, wide=True, prompt="Tiny says: “5 minutes to 6 is 6:05.” Explain why Tiny is wrong.", svg=clock(5, 55, r=100),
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
    wedo_watch=["<b>Draws the hour hand on 10:</b> “40 minutes past: is it nearly 11?”", "<b>Agrees with Tiny:</b> “Hour first, then minutes.”"],
    stuck="Give a digital frame card: hour box, colon, minutes box. Count the minutes past in 5s on the clock.",
    indep="Check every student's first ★ problem within 2 minutes. Clocks and digital frame cards at a station. Read each question aloud.",
    skip="Protect: hour first, minutes past, keep the zero. Leave “circle all” and Explain why until past times are secure.",
    exits=["9:45: writes a “to” time as minutes past.", "10:40: draws the hands for a digital time."],
    show="Show 5 to 6. “Tiny writes 6:05. What should it be? Why?”",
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
          "Count round a clock in 5s.", "Writing 100. Response: “Count in 5s round the clock.”", tools=[CL("12:00", False)]),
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
        N("In this problem we check Tiny.", "The hour comes first: 4:20.", ["Hour first.", "Circle False.", "Write 4 : 20."], "Frame: “False. It is 4:20.”",
          "Frame card.", "Agreeing with Tiny. Response: “Which comes first?”", tools=[CL("4:20")]),
    ],
    "youdo": [
        N("In this problem we write a past time.", "7:10.", ["Hour: 7.", "Minutes: 10."], "Frame: “It is 10 minutes past 7.”", "Frame card.",
          "Writing 10:7. Response: “Hour first.”", tell="“Hour first, then minutes.”", tools=[CL("7:10")]),
        N("In this problem we write half past.", "2:30.", ["Hour: 2.", "Minutes: 30."], "Frame: “It is half past 2.”", "Frame card.",
          "Writing 2:50. Response: “Half past is 30 minutes.”", tell="“Half past is 30 minutes past.”", tools=[CL("2:30")]),
        N("In this problem we read a digital clock.", "9:15 is 15 minutes past 9.", ["Hour: 9.", "Minutes past: 15.", "Circle a."],
          "Frame: “9:15 is 15 minutes past 9.”", "Point to each part.", "Circling b. Response: “The first number is the hour.”",
          tell="“Digital is always past.”", tools=[CL("9:15")]),
        N("In this problem the minutes need a zero.", "5 minutes past 1: 1:05.", ["Hour: 1.", "Minutes: 05."], "Frame: “It is 5 minutes past 1.”",
          "Show 2 minute boxes.", "Writing 1:5 or 1:50. Response: “Minutes have 2 digits.”", tell="“Keep the zero.”", tools=[CL("1:05")]),
        N("In this problem a “to” time becomes past.", "10 to 11 is 50 minutes past 10: 10:50.", ["Hour: 10.", "60 − 10 = 50.", "Write 10 : 50."],
          "Frame: “10 to 11 is 10:50.”", "Count in 5s to 10 on the clock.", "Writing 11:10. Response: “Has it reached 11?”",
          tell="“Count minutes past the hour.”", tools=[CL("10:50")]),
        N("In this problem we draw the hands.", "4:25: minute hand on 5; hour hand a little less than halfway from 4 to 5.", ["Count in 5s to 25: 5.", "Hour hand past 4.", "Draw both."],
          "Frame: “The minute hand is on 5.”", "Set a clock first.", "Minute hand on 25 (no number). Response: “Count in 5s.”",
          tell="“Minutes: count in 5s to find the number.”", tools=[CL("4:25")]),
        N("In this problem we find all the 6:35s.", "A (analog) and B (digital) show 6:35.", ["Read each clock.", "Check hour and minutes.", "Circle A and B."],
          "Frame: “A shows 6:35.”", "Write each time under its clock.", "Circling C (7:35). Response: “Check the hour hand.”",
          tell="“There can be more than 1 answer.”", reveals="Matches analog and digital. Skip if overloaded.", tools=[CL("6:35")]),
        N("In this problem Tiny is wrong.", "It is not 6 yet. 60 − 5 = 55 minutes past 5: 5:55.", ["60 − 5 = 55.", "Hour: 5.", "Write 5 : 55."],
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
