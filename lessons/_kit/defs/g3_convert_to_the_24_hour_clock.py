"""Grade 3 · Convert to the 24 hour clock.
Sources: WRM Y4 Summer Block 3 (Time) Step 4 teaching slides and its Guide D teaching guide (Curriculum Hub).
The 24-hour clock counts the hours of the day from 00 to 23 and always uses 4 digits: a.m. times keep the hour
(8:45 a.m. = 08:45), p.m. times add 12 to the hour (8:45 p.m. = 20:45); midnight is 00:00, noon is 12:00; no a.m. or
p.m. on a 24-hour time. CCSS 3.MD.A.1. Test formats: 4-option multiple choice, True / False, "Explain why", elapsed
time on a grid. Simplified for Grade 3 (SPED / ELL). Pictures are our own. Year build yb56."""
from defs._yb56 import (N, attach, finish_warm, guide, gd, big, fr, choices, TF, wq, Wm, calc, mc, clock, dclock, day24,
                        hstack, tools_clock as CL)
from defs._yb47 import sky

AP = choices(["a.m.", "p.m."])
DL = {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}

WARM4 = [
    calc("7 × 8 =", "56", "Multiply", "fluency"),
    Wm(wq("Convert 3 minutes to seconds.", None, "{B} seconds"), "180", "3 minutes = ___ seconds", "Time", "last week"),
    Wm(wq("Add the masses.", None, "350 g + 400 g = {B} g"), "750", "350 g + 400 g = ___ g", "Mass", "last month"),   # off-grade audit 27 Nov: was 2 kg = 2,000 g (kg to g is 4.MD.A.1)
    dict(q='<p class="big">425 + 138 =</p>', a="563", slide="425 + 138 = ___", strand="Add", when="last term", calc=True),
]

L = dict(
    id="G3_Convert_to_the_24_hour_clock", warm_h=30, check_h=46,
    tools=["clock", "numberline", "grid"],
    grade="Grade 3",
    title="Convert to the 24 hour clock",
    ican="I can write a.m. and p.m. times as 24-hour clock times.",
    ccss="3.MD.A.1",
    wrm="WRM Year 4 · Summer Block 3 · Step 4",
    prereq=[
        dict(q="School ends at 2:30. Circle a.m. or p.m." + AP, a="p.m.", slide="School ends at 2:30: a.m. or p.m.?"),
        dict(q='<p class="big">12 + 8 =</p>', a="20", slide="12 + 8 = ___", calc=True),
        dict(q=wq("Write the time.", clock(4, 15, r=96), "{B}"), a="4:15", slide="What time does the clock show?"),
    ],
    intro=dict(
        vocab=[("24-hour clock", "counts the hours of the day from 00 to 23"), ("midnight", "12 a.m., 00:00 on the 24-hour clock"),
               ("noon", "12 p.m., 12:00 on the 24-hour clock")],
        svg=day24([(8, "8 a.m."), (20, "8 p.m.")]),
        rule="a.m.: keep the hour and write 4 digits (8:45 a.m. = 08:45). p.m.: add 12 to the hour (8:45 p.m. = 20:45). The minutes stay the same.",
        stem="It is p.m., so I add 12 to the hour. It is a.m., so the hour stays the same.",
    ),
    ido=[
        dict(prompt="Write 8:45 a.m. on the 24-hour clock.", svg=dclock("8:45", sky="day"), work=fr("{B}"), a="08:45",
             notes="a.m., so the hour stays 8. Write 4 digits: 08:45."),
        dict(prompt="Write 8:45 p.m. on the 24-hour clock.", svg=dclock("8:45", sky="night"), work=fr("{B}"), a="20:45",
             notes="p.m., so add 12 to the hour: 8 + 12 = 20. The minutes stay 45: 20:45."),
        dict(wide=True, prompt="Write 12:41 a.m. on the 24-hour clock.", svg=day24([(0.68, "12:41 a.m.")]), work=fr("{B}"), a="00:41",
             notes="12:41 a.m. is just after midnight, the start of the day. Midnight is 00:00, so 00:41."),
    ],
    wedo=[
        dict(prompt="Write 3:15 p.m. on the 24-hour clock.", svg=None, work=fr("{B}"), a="15:15"),
        dict(prompt="Write 7:05 a.m. on the 24-hour clock.", svg=None, work=fr("{B}"), a="07:05"),
        dict(prompt="Wafa says: “10:22 a.m. is 22:10.” Circle True or False.", svg=dclock("22:10"), work=TF,
             a="False. a.m., so the hour stays 10: 10:22. Wafa swapped the hours and minutes."),
        dict(prompt="It is 11:30 p.m. Find the time 1 hour 15 minutes later. Write it on the 24-hour clock.", svg=None, work=True, multistep=True,
             a="11:30 p.m. + 30 minutes = 12:00 midnight. + 45 minutes = 12:45 a.m. = 00:45."),
    ],
    youdo=[
        dict(stars=1, prompt="Write 4:00 p.m. on the 24-hour clock.", svg=None, work=fr("{B}"), a="16:00"),
        dict(stars=1, prompt="Write 9:30 a.m. on the 24-hour clock.", svg=None, work=fr("{B}"), a="09:30"),
        dict(stars=1, prompt="It is evening. Write the time on the 24-hour clock.", svg=hstack(clock(6, 20, r=110), sky("night"), gap=30), work=fr("{B}"), a="18:20"),
        dict(stars=2, prompt="Which is 2:35 p.m.? Circle one.", svg=None, work=mc(["02:35", "12:35", "14:35", "20:35"]), a="c) 14:35"),
        dict(stars=2, prompt="Write 12:15 p.m. on the 24-hour clock.", svg=None, work=fr("{B}"), a="12:15 (just after noon)"),
        dict(stars=2, prompt="Mo says: “Midnight is 24:00.” Circle True or False.", svg=None, work=TF, a="False. Midnight is 00:00."),
        dict(stars=3, prompt="School starts at 7:30 a.m. It ends 6 hours 30 minutes later. Write the end time on the 24-hour clock.", svg=None,
             work=True, multistep=True, a="7:30 + 6 hours = 13:30. + 30 minutes = 14:00."),
        dict(stars=3, prompt="Sara says: “To use the 24-hour clock, always add 12.” Explain why Sara is wrong.", svg=None,
             work=fr("8:00 a.m. = {B}") + fr("We add 12 only for {B} times."), a="08:00; p.m."),
    ],
    exit=[
        dict(wide=True, prompt="Write 5:50 p.m. on the 24-hour clock.", svg=None, work=fr("{B}"), a="17:50"),
        dict(wide=True, prompt="Write 6:10 a.m. on the 24-hour clock.", svg=None, work=fr("{B}"), a="06:10"),
    ],
)
# Extra Practice (Tim, 16 Dec): new problems that always go on the Extra Practice sheet
L["youdo"] += [
    dict(stars=1, extra=True, prompt="Write 7:40 p.m. on the 24-hour clock.", svg=None, work=fr("{B}"), a="19:40"),
    dict(stars=1, extra=True, prompt="It is morning. Write the time on the 24-hour clock.", svg=hstack(clock(10, 25, r=110), sky("day"), gap=30), work=fr("{B}"), a="10:25"),
    dict(stars=2, extra=True, prompt="Which is 9:10 p.m.? Circle one.", svg=None, work=mc(["09:10", "19:10", "21:10", "22:10"]), a="c) 21:10"),
    dict(stars=2, extra=True, prompt="Noor says: “3:45 p.m. is 03:45.” Circle True or False.", svg=None, work=TF, a="False. p.m., so add 12: 15:45."),
    dict(stars=3, extra=True, prompt="A desert trip starts at 10:30 a.m. It ends 4 hours 15 minutes later. Write the end time on the 24-hour clock.", svg=None,
         work=True, multistep=True, a="10:30 + 4 hours = 14:30. + 15 minutes = 14:45."),
]
L["student_intro"] = "In this lesson we will write times on the 24-hour clock. We use 4 digits and no a.m. or p.m."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, the conversion table for box 2, a number line in 50s for box 3 and grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 3 · Step 4 · Convert to the 24 hour clock"
L["guide_url"] = "https://drive.google.com/file/d/1kfqPpQ8-O9Dk7lXogNzEjbQkc0sBMHrQ/view"
L["guide"] = guide(
    one="The 24-hour clock counts every hour of the day from 00 to 23 with 4 digits; a.m. keeps the hour and p.m. adds 12: “It is p.m., so I add 12 to the hour.”",
    dnm="Add 12 only to p.m. times. Midnight is 00:00 (not 12:00 or 24:00). Always 4 digits: 08:45, not 8:45. No a.m. or p.m. on a 24-hour time.",
    model="A day number line: 12-hour times (a.m. half, p.m. half) on top and 24-hour times below, read straight down.",
    avoid="“Always add 12.” Writing 20:45 p.m. Converting back from the 24-hour clock (next step).",
    strands=["multiply (fluency)", "time (last week)", "mass (last month)", "add (last term)"],
    checks=["School ends at 2:30 p.m.", "12 + 8 = 20.", "Reads 4:15 on a clock."],
    gate="if a.m. and p.m. are not secure, sort day events (breakfast, lunch, bed) into a.m. and p.m. before the +12 rule.",
    vocab=[("24-hour clock", "counts the hours of the day from 00 to 23"), ("midnight", "12 a.m., 00:00 on the 24-hour clock"),
           ("noon", "12 p.m., 12:00 on the 24-hour clock")],
    words=["“Is this time a.m. or p.m.?”", "“Do we always add 12? When do we add 12?”", "“How many digits does a 24-hour time have?”",
           "“What is midnight on the 24-hour clock?”"],
    routine="Read the time, check a.m. or p.m., keep the hour or add 12, write 4 digits, check: no a.m. or p.m.",
    route=["Walk the day line from 00:00 to 23:00: the hours keep counting after noon.", "Always 4 digits: 08:00.", "a.m.: keep the hour.",
           "p.m.: add 12 to the hour; the minutes stay the same.", "Special times: midnight 00:00, noon 12:00.", "Add time, then write it on the 24-hour clock."],
    ido_watch=["<b>Adds 12 to an a.m. time (20:45 for 8:45 a.m.):</b> “Only p.m. times add 12. Find it on the day line.”",
               "<b>Writes 8:45:</b> “4 boxes, 4 digits: 08:45.”"],
    talk="Partner A says a.m. or p.m.; partner B says “keep the hour” or “add 12” and writes the 4 digits. Swap.",
    wedo_watch=["<b>Agrees with Wafa (22:10):</b> “Hours first, then minutes. Is it a.m. or p.m.?”",
                "<b>Writes 24:45 for 12:45 a.m.:</b> “After 23:59 the day starts again at 00:00.”"],
    stuck="Forced choice “keep the hour or add 12?”; o'clock times before times with minutes; keep the day line on the desk.",
    indep="Check every student's first ★ problem within 2 minutes. Day line strip on every desk. Read each question aloud.",
    skip="Protect: a.m. keeps the hour, p.m. adds 12, 4 digits. Leave the ★★★ added-time problem until the rule is secure.",
    exits=["5:50 p.m. = 17:50: adds 12 for p.m.", "6:10 a.m. = 06:10: keeps the hour, writes 4 digits."],
    show="“Do we always add 12?” Show 8:00 a.m. and 8:00 p.m. on the day line: 08:00 and 20:00.",
    stems="“It is p.m., so I add 12 to the hour.” “It is a.m., so the hour stays the same.” “A 24-hour time has 4 digits and no a.m. or p.m.”",
    support="A day number line strip (12-hour above, 24-hour below), digital display cards with 4 boxes, geared clocks.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: 24-hour clock, midnight, noon.",
                      point="After noon the 24-hour clock keeps counting (13, 14, ... 23) instead of starting at 1 again, so each p.m. hour is 12 more.",
                      ell="Point along the day line and count the 24-hour times aloud: “00, 01, 02 ...”. Students echo.",
                      student="“8 p.m. is 20:00. 8 a.m. is 08:00.” Rehearse: choral, partner, on your own.",
                      tier2="Give a strip with 12-hour times on top and 24-hour times below; students slide a finger straight down.",
                      watch="Students who add 12 to every time. Response: “Find 8 a.m. on the line. What is below it?”")

_NOTES = {
    "prereq": [
        N("In this problem we choose a.m. or p.m.", "School ends in the afternoon, after noon: p.m.", ["Think: after noon?", "Circle p.m."], "Frame: “School ends after noon, so p.m.”",
          "Point to the p.m. half of the day line.", "Circling a.m. Response: “Is 2:30 before or after lunch?”", tools=[DL]),
        N("In this problem we add 12.", "12 + 8 = 20: this is the p.m. rule.", ["Start at 12.", "Count on 8.", "Write 20."], "Frame: “12 + 8 = 20.”",
          "Count on from 12 on a number line.", "Writing 4 (12 − 8). Response: “Add: count on.”", tools=[{"k": "numberline", "from": 0, "to": 24, "step": 1}]),
        N("In this problem we read a clock.", "The hour hand is past 4; the minute hand on 3 is 15 minutes.", ["Read the hour.", "Count in 5s.", "Write 4:15."], "Frame: “The time is 4:15.”",
          "Count in 5s with a finger.", "Writing 3:20. Response: “Short hand: hour.”", tools=[CL("4:15")]),
    ],
    "ido": [
        N("In this problem we write an a.m. time.", "a.m. hours are the same on both clocks; 4 digits need a 0 in front: 08:45.", ["It is a.m.: keep 8.", "Write 4 digits: 08.", "Minutes stay: 08:45."],
          "Frame: “It is a.m., so the hour stays the same.”", "Point to 8 a.m. on the day line, then straight down: 08:00.", "Writing 8:45. Response: “4 boxes: 0, 8, 4, 5.”",
          say="“How many digits does a 24-hour time have?”", tools=[DL]),
        N("In this problem we write a p.m. time.", "After noon the hours keep counting: 8 p.m. is 12 + 8 = 20.", ["It is p.m.: add 12.", "8 + 12 = 20.", "Minutes stay: 20:45."],
          "Frame: “It is p.m., so I add 12 to the hour.”", "Point to 8 p.m. on the day line, then down: 20:00.", "Writing 20:45 p.m. Response: “24-hour times have no a.m. or p.m.”", tools=[DL]),
        N("In this problem we write a time just after midnight.", "Midnight starts the day at 00:00, so 12:41 a.m. is 00:41.", ["12 a.m. is midnight.", "Midnight is 00.", "Write 00:41."],
          "Frame: “Midnight is 00:00.”", "Point to the start of the day line.", "Writing 12:41 or 24:41. Response: “Where does the day start?”", student="“12:41 a.m. is 00:41.”", tools=[DL]),
    ],
    "wedo": [
        N("In this problem we write a p.m. time.", "p.m.: 3 + 12 = 15; the minutes stay 15.", ["p.m.: add 12.", "3 + 12 = 15.", "Write 15:15."], "Frame: “It is p.m., so I add 12.”",
          "Find 3 p.m. on the day line.", "Writing 03:15. Response: “Is it a.m. or p.m.?”", tools=[DL]),
        N("In this problem we write an a.m. time.", "a.m.: the hour stays 7; write 4 digits: 07:05.", ["a.m.: keep 7.", "Write 07.", "Minutes: 05."], "Frame: “It is a.m., so the hour stays 7.”",
          "Give 4 boxes to fill.", "Writing 19:05. Response: “Only p.m. adds 12.”", tools=[DL]),
        N("In this problem we check Wafa.", "Wafa swapped the hours and minutes; 10:22 a.m. keeps the hour: 10:22.", ["Hours first: 10.", "a.m.: keep it.", "Circle False."],
          "Frame: “Hours first, then minutes.”", "Point to the hour boxes, then the minute boxes.", "Circling True. Response: “Is 22:10 in the morning?”", tools=[DL]),
        N("In this problem we add time across midnight.", "11:30 p.m. + 30 minutes = midnight; + 45 more = 12:45 a.m. = 00:45.", ["Jump to midnight: 30 minutes.", "75 − 30 = 45 more.", "12:45 a.m. = 00:45."],
          "Frame: “After midnight the day starts at 00:00.”", "Draw a time line on the grid.", "Writing 24:45. Response: “Midnight is 00:00.”", tools=[CL("11:30", "12:45"), DL]),
    ],
    "youdo": [
        N("In this problem we write a p.m. time.", "4 + 12 = 16: 16:00.", ["p.m.: add 12.", "Write 16:00."], "Frame: “4 p.m. is 16:00.”", "Use the day line.",
          "Writing 04:00. Response: “p.m. adds 12.”", tell="“Check a.m. or p.m. first.”", tools=[DL]),
        N("In this problem we write an a.m. time.", "a.m.: keep 9; 4 digits: 09:30.", ["a.m.: keep 9.", "Write 09:30."], "Frame: “9:30 a.m. is 09:30.”", "Give 4 boxes.",
          "Writing 21:30. Response: “a.m. keeps the hour.”", tell="“Use 4 digits.”", tools=[DL]),
        N("In this problem we read a clock in the evening.", "The clock shows 6:20; evening is p.m., so 6 + 12 = 18: 18:20.", ["Read the clock: 6:20.", "Evening: p.m.", "6 + 12 = 18: write 18:20."],
          "Frame: “6:20 p.m. is 18:20.”", "Read the clock first, then use the day line.", "Writing 06:20. Response: “It is evening.”", tell="“Read the clock. Then think a.m. or p.m.”", tools=[CL("6:20"), DL]),
        N("In this problem we choose the 24-hour time.", "2:35 p.m.: 2 + 12 = 14, so 14:35.", ["p.m.: add 12.", "2 + 12 = 14.", "Circle c."], "Frame: “2:35 p.m. is 14:35.”",
          "Cross out the a.m. looking answer 02:35.", "Circling 12:35. Response: “Add 12 to the hour 2.”", tell="“Read all 4 answers.”", tools=[DL]),
        N("In this problem we write a time just after noon.", "Noon is 12:00, so 12:15 p.m. is 12:15: we do not add 12.", ["12 p.m. is noon.", "Noon is 12:00.", "Write 12:15."],
          "Frame: “Noon is 12:00.”", "Point to noon on the day line.", "Writing 24:15. Response: “Find noon on the line.”", tell="“Look out for 12.”", tools=[DL]),
        N("In this problem we check Mo.", "The day starts at 00:00, so midnight is 00:00, not 24:00.", ["Find midnight on the line.", "Circle False."], "Frame: “Midnight is 00:00.”",
          "Point to the start of the day line.", "Circling True. Response: “What comes after 23:59?”", tell="“Think about where the day starts.”", tools=[DL]),
        N("In this problem we find an end time.", "7:30 + 6 hours = 13:30; + 30 minutes = 14:00.", ["7:30 + 6 hours = 13:30.", "+ 30 minutes = 14:00.", "Write 14:00."],
          "Frame: “First I add the hours. Then I add the minutes.”", "Count the hours on the day line.", "Writing 1:30. Response: “Write it on the 24-hour clock.”",
          tell="“Add the hours first.”", reveals="Adds time and converts. Skip if overloaded.", tools=[CL("7:30", "2:00"), DL]),
        N("In this problem Sara is wrong.", "a.m. times keep the hour (8:00 a.m. = 08:00); only p.m. times add 12.", ["8:00 a.m. = 08:00.", "Add 12 only for p.m.", "Write the words."],
          "Frame: “We add 12 only for p.m. times.”", "Show 8 a.m. and 8 p.m. on the day line.", "Writing 20:00. Response: “Is 8:00 a.m. in the evening?”",
          tell="“Use an a.m. example.”", reveals="Explains when to add 12. Skip if overloaded.", tools=[DL]),
        N("In this problem we write a p.m. time.", "7 + 12 = 19: 19:40.", ["p.m.: add 12.", "7 + 12 = 19.", "Write 19:40."], "Frame: “7:40 p.m. is 19:40.”", "Use the day line.",
          "Writing 07:40. Response: “p.m. adds 12.”", tell="“Check a.m. or p.m. first.”", tools=[DL]),
        N("In this problem we read a clock in the morning.", "The clock shows 10:25; morning is a.m., so the hour stays 10: 10:25.", ["Read the clock: 10:25.", "Morning: a.m.", "Keep 10: write 10:25."],
          "Frame: “10:25 a.m. is 10:25.”", "Read the clock first, then use the day line.", "Writing 22:25. Response: “It is morning.”", tell="“Read the clock. Then think a.m. or p.m.”", tools=[DL]),
        N("In this problem we choose the 24-hour time.", "★★ 9:10 p.m.: 9 + 12 = 21, so 21:10.", ["p.m.: add 12.", "9 + 12 = 21.", "Circle c."], "Frame: “9:10 p.m. is 21:10.”",
          "Cross out the a.m. looking answer 09:10.", "Circling 19:10. Response: “Count on 12 from 9.”", tell="“Read all 4 answers.”", tools=[DL]),
        N("In this problem we check Noor.", "★★ 03:45 is in the night; 3:45 p.m. adds 12: 15:45.", ["It is p.m.: add 12.", "3 + 12 = 15.", "Circle False."], "Frame: “3:45 p.m. is 15:45.”",
          "Point to 03:00 and 15:00 on the day line.", "Circling True. Response: “Is 03:45 in the afternoon?”", tell="“Check a.m. or p.m. first.”", tools=[DL]),
        N("In this problem we find an end time.", "★★★ 10:30 + 4 hours = 14:30; + 15 minutes = 14:45.", ["10:30 + 4 hours = 14:30.", "+ 15 minutes = 14:45.", "Write 14:45."],
          "Frame: “First I add the hours. Then I add the minutes.”", "Count the hours on the day line.", "Writing 2:45. Response: “Write it on the 24-hour clock.”",
          tell="“Add the hours first.”", reveals="Adds time and converts. Skip if overloaded.", tools=[DL]),
    ],
    "exit": [
        N("In this problem we write a p.m. time.", "5 + 12 = 17: 17:50.", ["p.m.: add 12."], "Read the question aloud.", "Read aloud; no prompting.", "Writing 05:50. Note it.",
          reveals="Adds 12 for p.m."),
        N("In this problem we write an a.m. time.", "Keep 6, 4 digits: 06:10.", ["a.m.: keep the hour."], "Read the question aloud.", "Read aloud.", "Writing 18:10 or 6:10. Note it.",
          reveals="Keeps the hour; writes 4 digits."),
    ],
}

# Problem tools pre-loaded with each problem's time (27 Nov): the clock shows the time, the day line marks the hour
# (and the + 12 jump for p.m.).
def DLm(h, pm=False, to=None):
    d = dict(DL, marks=[h])
    if pm: d["jumps"] = [[h, h + 12, "+ 12"]]
    if to is not None: d["jumps"] = [[h, to, "later"]]
    return d


S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
_TOOLS = {
    "prereq": [[DLm(14.5), CL("2:30 p.m.")], [{"k": "numberline", "from": 0, "to": 24, "step": 1, "marks": [12], "jumps": [[12, 20, "+ 8"]]}], [CL("4:15")]],
    "ido": [[CL("8:45 a.m."), DLm(8)], [CL("8:45 p.m."), DLm(8, pm=True)], [CL("12:41 a.m."), DLm(0)]],
    "wedo": [[CL("3:15 p.m."), DLm(3, pm=True)], [CL("7:05 a.m."), DLm(7)], [CL("10:22 a.m."), DLm(10)], [CL("11:30 p.m.", "12:45 a.m."), DLm(23.5, to=24.75)]],
    "youdo": [[CL("4:00 p.m."), DLm(4, pm=True)], [CL("9:30 a.m."), DLm(9)], [CL("6:20 p.m."), DLm(6, pm=True)], [CL("2:35 p.m."), DLm(2, pm=True)],
              [CL("12:15 p.m."), DLm(12)], [CL("12:00 a.m."), DLm(0)], [CL("7:30 a.m.", "2:00 p.m."), DLm(7.5, to=14)], [CL("8:00 a.m."), DLm(8), DLm(8, pm=True)],
              [CL("7:40 p.m."), DLm(7, pm=True)], [CL("10:25 a.m."), DLm(10)], [CL("9:10 p.m."), DLm(9, pm=True)], [CL("3:45 p.m."), DLm(3, pm=True)], [CL("10:30 a.m.", "2:45 p.m."), DLm(10.5, to=14.75)]],
    "exit": [[CL("5:50 p.m."), DLm(5, pm=True)], [CL("6:10 a.m."), DLm(6)]],
}
_SUP = {
    "prereq": [
        S(["Put day cards in order: breakfast, school, lunch, school ends, bed.", "Put a line after lunch: noon.", "School ends after the line: p.m."], ["Draw a day line.", "Shade the morning yellow (a.m.), the afternoon blue (p.m.)."],
          "“a.m. is before noon. p.m. is after noon.”", "Ask: “Is it light or dark? Before or after lunch?”", _TOOLS["prereq"][0]),
        S(["Make 12 with a ten rod and 2 cubes.", "Add 8 cubes: 20."], ["Draw a number line from 12.", "Jump 8: land on 20."], "“Start at 12. Count on 8.”", "Use 2 + 8 = 10 to help.", _TOOLS["prereq"][1]),
        S(["Use a geared clock set to 4:15.", "Point to the short hand: just past 4.", "Count the long hand in 5s: 15."], ["Draw the clock.", "Color the hour hand red, the minute hand blue."],
          "“The short hand shows the hour. The long hand shows the minutes.”", "Count in 5s around the clock first.", _TOOLS["prereq"][2]),
    ],
    "ido": [
        S(["Use 4 digit cards: 0, 8, 4, 5.", "Put them in 4 boxes: 08:45."], ["Find 8 a.m. on the day line.", "Look straight down: 08:00."], "“a.m.: the hour stays the same. Write 4 digits.”", "Fill the 0 first.", _TOOLS["ido"][0]),
        S(["Count 12 hours on a clock from 8 a.m. to 8 p.m.", "Add 12 cubes to 8 cubes: 20.", "Write 20:45 with digit cards."], ["Find 8 p.m. on the day line.", "Look straight down: 20:00."], "“p.m.: add 12 to the hour.”", "Do 8 + 12 on fingers: 8, then 10 more, then 2 more.", _TOOLS["ido"][1]),
        S(["Put a counter at the start of the day line: midnight, 00:00.", "Move it 41 minutes along."], ["Draw the day line.", "Mark 00:00 at the start.", "Write 00:41 just after it."], "“The day starts at midnight: 00:00.”", "Ask: “Is 12:41 a.m. in the night or the day?”", _TOOLS["ido"][2]),
    ],
    "wedo": [
        S(["Use digit cards.", "3 + 12 = 15: put 1 and 5 in the hour boxes.", "Put 1 and 5 in the minute boxes."], ["Find 3 p.m. on the day line.", "Look down: 15:00."], "“p.m., so I add 12 to the hour.”", "Use a 12 + ___ number line.", _TOOLS["wedo"][0]),
        S(["Use digit cards: 0, 7, 0, 5.", "Hours first, then minutes."], ["Find 7 a.m. on the day line.", "Look down: 07:00."], "“a.m.: keep 7. 4 digits: 07:05.”", "Point: 2 boxes for hours, 2 boxes for minutes.", _TOOLS["wedo"][1]),
        S(["Make 10:22 with digit cards: 1, 0, 2, 2.", "Make Wafa's 22:10. Are the cards in the same places?"], ["Find 10 a.m. and 22:00 on the day line.", "22:00 is at night."], "“Hours first, then minutes. 22:10 is at night.”", "Ask: “Is 10:22 a.m. in the morning?”", _TOOLS["wedo"][2]),
        S(["Set a geared clock to 11:30.", "Turn it 30 minutes: midnight.", "Turn it 45 more minutes: 12:45."], ["Draw a time line: 11:30, 12:00, 12:45.", "Write the jumps: 30 minutes, 45 minutes."],
          "“After midnight the day starts again at 00:00.”", "Split 1 hour 15 minutes into 30 and 45.", _TOOLS["wedo"][3]),
    ],
    "youdo": [
        S(["Use digit cards: 4 + 12 = 16.", "Put 1, 6, 0, 0 in the boxes."], ["Find 4 p.m. on the day line.", "Look down: 16:00."], "“p.m.: add 12.”", "Count on 12 from 4.", _TOOLS["youdo"][0]),
        S(["Use digit cards: 0, 9, 3, 0."], ["Find 9 a.m. on the day line.", "Look down: 09:00."], "“a.m.: keep the hour. Write 4 digits.”", "Fill the 0 first.", _TOOLS["youdo"][1]),
        S(["Set a geared clock to 6:20.", "It is evening: p.m.", "6 + 12 = 18."], ["Draw the clock and a moon.", "Find 6 p.m. on the day line. Look down: 18:00."], "“Read the clock first. Evening is p.m.”", "Read the hour, then count the minutes in 5s.", _TOOLS["youdo"][2]),
        S(["Use digit cards: 2 + 12 = 14.", "Make 14:35. Find the same card."], ["Find 2 p.m. on the day line.", "Look down: 14:00."], "“p.m.: add 12. The minutes stay 35.”", "Cross out 02:35: that is a.m.", _TOOLS["youdo"][3]),
        S(["Point to noon on the day line: 12:00.", "Move 15 minutes: 12:15."], ["Draw the day line.", "Mark noon in the middle: 12:00."], "“Noon is 12:00. We do not add 12.”", "Ask: “What is 12 + 12? Is that a time?”", _TOOLS["youdo"][4]),
        S(["Walk a finger along the day line to 23:59.", "The next minute starts a new day: 00:00."], ["Draw the day line.", "Write 00:00 at the start."], "“The day starts at 00:00.”", "A digital clock goes from 23:59 to 00:00.", _TOOLS["youdo"][5]),
        S(["Set a geared clock to 7:30.", "Turn it 6 hours: 1:30 p.m. = 13:30.", "Turn it 30 more minutes: 14:00."], ["Draw a time line: 7:30, 13:30, 14:00.", "Write the jumps: 6 hours, 30 minutes."],
          "“Add the hours first. Then the minutes.”", "Count 6 hours on fingers.", _TOOLS["youdo"][6]),
        S(["Show 8:00 a.m. and 8:00 p.m. on 2 clocks.", "Find each on the day line."], ["Draw the day line.", "Mark 08:00 and 20:00."], "“Add 12 only for p.m. times.”", "Use the Show call: 8 a.m. and 8 p.m.", _TOOLS["youdo"][7]),
        S(["Use digit cards: 7 + 12 = 19.", "Put 1, 9, 4, 0 in the boxes."], ["Find 7 p.m. on the day line.", "Look down: 19:00."], "“p.m.: add 12.”", "Count on 12 from 7.", _TOOLS["youdo"][8]),
        S(["Set a geared clock to 10:25.", "It is morning: a.m.", "Keep 10."], ["Draw the clock and a sun.", "Find 10 a.m. on the day line. Look down: 10:00."], "“Read the clock first. Morning is a.m.”", "Read the hour, then count the minutes in 5s.", _TOOLS["youdo"][9]),
        S(["Use digit cards: 9 + 12 = 21.", "Make 21:10. Find the same card."], ["Find 9 p.m. on the day line.", "Look down: 21:00."], "“p.m.: add 12. The minutes stay 10.”", "Cross out 09:10: that is a.m.", _TOOLS["youdo"][10]),
        S(["Make Noor's 03:45 with digit cards.", "3 + 12 = 15: make 15:45.", "Compare the 2 times."], ["Find 3 a.m. and 3 p.m. on the day line.", "03:00 is at night."], "“p.m.: add 12. 03:45 is at night.”", "Ask: “Is 3:45 p.m. in the afternoon?”", _TOOLS["youdo"][11]),
        S(["Set a geared clock to 10:30.", "Turn it 4 hours: 2:30 p.m. = 14:30.", "Turn it 15 more minutes: 14:45."], ["Draw a time line: 10:30, 14:30, 14:45.", "Write the jumps: 4 hours, 15 minutes."],
          "“Add the hours first. Then the minutes.”", "Count 4 hours on fingers.", _TOOLS["youdo"][12]),
    ],
    "exit": [
        S(["Use digit cards: 5 + 12 = 17."], ["Find 5 p.m. on the day line."], "“p.m.: add 12.”", "Exit ticket: support only after the student tries alone.", _TOOLS["exit"][0]),
        S(["Use digit cards: 0, 6, 1, 0."], ["Find 6 a.m. on the day line."], "“a.m.: keep the hour. 4 digits.”", "Exit ticket: support only after the student tries alone.", _TOOLS["exit"][1]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]) == len(_TOOLS[_sec]), _sec
    for _n, _s, _t in zip(_NOTES[_sec], _ss, _TOOLS[_sec]):
        _n["tools"] = _t
        _n["support"] = _s
attach(L, _NOTES)

# Warm-up teacher wording, tools and support for each of the 4 boxes (27 Nov).
L["warm4_guides"] = [
    gd(intro="In this box we multiply.", steps=["Read 7 × 8.", "Think 7 × 7 = 49, then 7 more.", "Write 56."],
       point="7 × 8 is 8 groups of 7.", ell="Frame: “7 × 8 = ___.”", tier2="Give a multiplication chart.",
       watch="Writing 15 (7 + 8). Response: “8 groups of 7, not 7 add 8.”", tools=[{"k": "multchart", "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True}],
       support=S(["Make 7 rows of 8 counters.", "Count 5 rows (40), then 2 rows (16): 56."], ["Draw the array.", "Split it after 5 rows."],
                 "“7 × 8 is 5 × 8 and 2 × 8.”", "5 × 8 = 40 first.", [{"k": "array", "rows": 7, "cols": 8, "showTotal": True}])),
    gd(intro="In this box we change minutes to seconds.", steps=["1 minute = 60 seconds.", "3 minutes = 60 + 60 + 60.", "Write 180."],
       point="Each minute is 60 seconds, so 3 minutes is 3 groups of 60.", ell="Frame: “3 minutes = ___ seconds.”", tier2="Give a table: 1 minute = 60 seconds.",
       watch="Writing 3 or 30. Response: “How many seconds in 1 minute?”", tools=[{"k": "equalgroups", "groups": 3, "each": 60, "total": "?", "answer": 180}],
       support=S(["Use a timer: 1 minute.", "Count the seconds in 1 minute: 60.", "Add 3 lots of 60."], ["Draw 3 bars of 60.", "Add: 60 + 60 + 60 = 180."],
                 "“1 minute is 60 seconds.”", "Count in 60s: 60, 120, 180.", [{"k": "timer"}])),
    gd(intro="In this box we add 2 masses in grams.", steps=["350 g + 400 g: add the hundreds: 300 + 400 = 700.", "Add the 50: 750.", "Write 750 g."],
       point="Masses in the same unit add like numbers.", ell="Frame: “350 g and 400 g is ___ g.”", tier2="Use a number line in 50s from 0 to 800.",
       watch="Writing 390 (added 35 + 4). Response: “350 is 3 hundreds and 5 tens. Add the hundreds.”", tools=[{"k": "numberline", "from": 0, "to": 800, "step": 50, "jumps": [[0, 350, "350"], [350, 750, "+400"]]}],
       support=S(["Put a 350 g bag and a 400 g bag on a scale together.", "Read the scale: 750 g."], ["Draw a bar: 350 g and 400 g.", "Write the total above: 750 g."],
                 "“Same unit, so we add: 350 + 400 = 750.”", "Do 300 g + 400 g first.", [{"k": "numberline", "from": 0, "to": 800, "step": 50, "jumps": [[0, 350, "350"], [350, 750, "+400"]]}])),
    gd(intro="In this box we add.", steps=["Write 425 + 138 in columns.", "Ones: 5 + 8 = 13. Write 3, exchange 10 ones for 1 ten.", "Tens: 2 + 3 + 1 = 6.", "Hundreds: 4 + 1 = 5. Write 563."],
       point="13 ones is 1 ten and 3 ones, so we exchange.", ell="Frame: “425 + 138 = ___.”", tier2="Give base 10 blocks.",
       watch="Writing 5,513 (no regrouping). Response: “13 ones: make a ten.”", tools=[{"k": "column", "op": "+", "a": 425, "b": 138, "mode": "steps"}],
       support=S(["Make 425 and 138 with base 10 blocks.", "Put the ones together: 13. Swap 10 ones for 1 ten.", "Count: 563."], ["Draw a number line.", "Jump 100 from 425, then 30, then 8."],
                 "“10 ones make 1 ten.”", "Add 425 + 100 first.", [{"k": "column", "op": "+", "a": 425, "b": 138, "mode": "steps"},
                                                                    {"k": "numberline", "from": 420, "to": 570, "step": 10, "marks": [425], "jumps": [[425, 525, "+100"], [525, 555, "+30"], [555, 563, "+8"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 7, "cols": 8, "showTotal": True}, {"k": "countingstick", "step": 8, "ask": [7]}, {"k": "multchart", "hit": [7, 8]}],
        [{"k": "equalgroups", "groups": 3, "each": 60, "total": "?", "answer": 180}, {"k": "barmodel", "mode": "equal", "total": "?", "groups": 3, "each": 60, "answer": 180}],
        [{"k": "numberline", "from": 0, "to": 800, "step": 50, "jumps": [[0, 350, "350"], [350, 750, "+400"]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [350, 400], "answer": 750}],
        [{"k": "base10", "a": 425, "b": 138, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "op": "+", "a": 425, "b": 138, "mode": "steps"}, {"k": "numberline", "from": 420, "to": 570, "step": 10, "marks": [425], "jumps": [[425, 525, "+100"], [525, 555, "+30"], [555, 563, "+8"]]}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": ["14 1/2"]}, {"k": "clock", "time": "2:30 p.m."}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "p.m."}, "bottom": {"from": 12, "to": 24, "step": 1, "label": "24-hour clock"}, "pairs": [[2, "?"]], "answers": [14]}],
        [{"k": "numberline", "from": 0, "to": 24, "step": 1, "marks": [12], "jumps": [[12, 20, "+ 8"]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12, 8], "answer": 20}, {"k": "column", "op": "+", "a": 12, "b": 8, "mode": "steps"}],
        [{"k": "clock", "time": "4:15"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 15, "show": "?", "answer": 15}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [3]}],
    ],
    "ido": [
        [{"k": "clock", "time": "8:45 a.m."}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "a.m."}, "bottom": {"from": 0, "to": 12, "step": 1, "label": "24-hour clock"}, "pairs": [[8, "?"]], "answers": [8]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [8]}],
        [{"k": "clock", "time": "8:45 p.m."}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "p.m."}, "bottom": {"from": 12, "to": 24, "step": 1, "label": "24-hour clock"}, "pairs": [[8, "?"]], "answers": [20]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [8], "jumps": [[8, 20, "+ 12"]]}],
        [{"k": "clock", "time": "12:41 a.m."}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "a.m."}, "bottom": {"from": 0, "to": 12, "step": 1, "label": "24-hour clock"}, "pairs": [[0, "?"]], "answers": [0]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [0]}],
    ],
    "wedo": [
        [{"k": "clock", "time": "3:15 p.m."}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "p.m."}, "bottom": {"from": 12, "to": 24, "step": 1, "label": "24-hour clock"}, "pairs": [[3, "?"]], "answers": [15]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [3], "jumps": [[3, 15, "+ 12"]]}],
        [{"k": "clock", "time": "7:05 a.m."}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "a.m."}, "bottom": {"from": 0, "to": 12, "step": 1, "label": "24-hour clock"}, "pairs": [[7, "?"]], "answers": [7]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [7]}],
        [{"k": "clock", "time": "10:22 a.m."}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "p.m."}, "bottom": {"from": 12, "to": 24, "step": 1, "label": "24-hour clock"}, "pairs": [[10, "?"]], "answers": [22]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [10]}],
        [{"k": "clock", "time": "11:30 p.m.", "to": "12:45 a.m."}, {"k": "timeline", "start": "11:30 p.m.", "end": "12:45 a.m.", "ticks": 5, "clock": True}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": ["23 1/2"], "jumps": [["23 1/2", "24 3/4", "later"]]}],
    ],
    "youdo": [
        [{"k": "clock", "time": "4:00 p.m."}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "p.m."}, "bottom": {"from": 12, "to": 24, "step": 1, "label": "24-hour clock"}, "pairs": [[4, "?"]], "answers": [16]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [4], "jumps": [[4, 16, "+ 12"]]}],
        [{"k": "clock", "time": "9:30 a.m."}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "a.m."}, "bottom": {"from": 0, "to": 12, "step": 1, "label": "24-hour clock"}, "pairs": [[9, "?"]], "answers": [9]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [9]}],
        [{"k": "clock", "time": "6:20 p.m."}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "p.m."}, "bottom": {"from": 12, "to": 24, "step": 1, "label": "24-hour clock"}, "pairs": [[6, "?"]], "answers": [18]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [6], "jumps": [[6, 18, "+ 12"]]}],
        [{"k": "clock", "time": "2:35 p.m."}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "p.m."}, "bottom": {"from": 12, "to": 24, "step": 1, "label": "24-hour clock"}, "pairs": [[2, "?"]], "answers": [14]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [2], "jumps": [[2, 14, "+ 12"]]}],
        [{"k": "clock", "time": "12:15 p.m."}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "p.m."}, "bottom": {"from": 12, "to": 24, "step": 1, "label": "24-hour clock"}, "pairs": [[12, "?"]], "answers": [12]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [12]}],
        [{"k": "clock", "time": "12:00 a.m."}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "a.m."}, "bottom": {"from": 0, "to": 12, "step": 1, "label": "24-hour clock"}, "pairs": [[0, "?"]], "answers": [0]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [0]}],
        [{"k": "clock", "time": "7:30 a.m.", "to": "2:00 p.m."}, {"k": "timeline", "start": "7:30 a.m.", "end": "2:00 p.m.", "ticks": 5, "clock": True}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": ["7 1/2"], "jumps": [["7 1/2", 14, "later"]]}],
        [{"k": "clock", "time": "8:00 a.m."}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "p.m."}, "bottom": {"from": 12, "to": 24, "step": 1, "label": "24-hour clock"}, "pairs": [[8, "?"]], "answers": [20]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [8]}],

        [{"k": "clock", "time": "7:40 p.m."}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "p.m."}, "bottom": {"from": 12, "to": 24, "step": 1, "label": "24-hour clock"}, "pairs": [[7, "?"]], "answers": [19]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [7], "jumps": [[7, 19, "+ 12"]]}],
        [{"k": "clock", "time": "10:25 a.m."}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "a.m."}, "bottom": {"from": 0, "to": 12, "step": 1, "label": "24-hour clock"}, "pairs": [[10, "?"]], "answers": [10]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [10]}],
        [{"k": "clock", "time": "9:10 p.m."}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "p.m."}, "bottom": {"from": 12, "to": 24, "step": 1, "label": "24-hour clock"}, "pairs": [[9, "?"]], "answers": [21]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [9], "jumps": [[9, 21, "+ 12"]]}],
        [{"k": "clock", "time": "3:45 p.m."}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "p.m."}, "bottom": {"from": 12, "to": 24, "step": 1, "label": "24-hour clock"}, "pairs": [[3, "?"]], "answers": [15]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [3], "jumps": [[3, 15, "+ 12"]]}],
        [{"k": "clock", "time": "10:30 a.m.", "to": "2:45 p.m."}, {"k": "timeline", "start": "10:30 a.m.", "end": "2:45 p.m.", "ticks": 5, "clock": True}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": ["10 1/2"], "jumps": [["10 1/2", "14 3/4", "later"]]}],
    ],
    "exit": [
        [{"k": "clock", "time": "5:50 p.m."}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "p.m."}, "bottom": {"from": 12, "to": 24, "step": 1, "label": "24-hour clock"}, "pairs": [[5, "?"]], "answers": [17]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [5], "jumps": [[5, 17, "+ 12"]]}],
        [{"k": "clock", "time": "6:10 a.m."}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "a.m."}, "bottom": {"from": 0, "to": 12, "step": 1, "label": "24-hour clock"}, "pairs": [[6, "?"]], "answers": [6]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [6]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 8, "showTotal": True}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True}),
        ({"k": "timer"}, {"k": "barmodel", "mode": "equal", "total": "?", "groups": 3, "each": 60, "answer": 180}),
        ({"k": "numberline", "from": 0, "to": 800, "step": 50, "jumps": [[0, 350, "350"], [350, 750, "+400"]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [350, 400], "answer": 750}),
        ({"k": "base10", "a": 425, "b": 138, "op": "+", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 420, "to": 570, "step": 10, "marks": [425], "jumps": [[425, 525, "+100"], [525, 555, "+30"], [555, 563, "+8"]]}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": ["14 1/2"]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": ["14 1/2"]}),
        ({"k": "base10", "a": 12, "b": 8, "op": "+", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "marks": [12], "jumps": [[12, 20, "+ 8"]]}),
        ({"k": "clock", "time": "4:15"}, {"k": "clock", "time": "4:15"}),
    ],
    "ido": [
        ({"k": "clock", "time": "8:45 a.m."}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [8]}),
        ({"k": "clock", "time": "8:45 p.m."}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [8], "jumps": [[8, 20, "+ 12"]]}),
        ({"k": "clock", "time": "12:41 a.m."}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [0]}),
    ],
    "wedo": [
        ({"k": "clock", "time": "3:15 p.m."}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [3], "jumps": [[3, 15, "+ 12"]]}),
        ({"k": "clock", "time": "7:05 a.m."}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [7]}),
        ({"k": "clock", "time": "10:22 a.m."}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [10]}),
        ({"k": "clock", "time": "11:30 p.m.", "to": "12:45 a.m."}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": ["23 1/2"], "jumps": [["23 1/2", "24 3/4", "later"]]}),
    ],
    "youdo": [
        ({"k": "clock", "time": "4:00 p.m."}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [4], "jumps": [[4, 16, "+ 12"]]}),
        ({"k": "clock", "time": "9:30 a.m."}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [9]}),
        ({"k": "clock", "time": "6:20 p.m."}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [6], "jumps": [[6, 18, "+ 12"]]}),
        ({"k": "clock", "time": "2:35 p.m."}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [2], "jumps": [[2, 14, "+ 12"]]}),
        ({"k": "clock", "time": "12:15 p.m."}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [12]}),
        ({"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [0]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [0]}),
        ({"k": "clock", "time": "7:30 a.m.", "to": "2:00 p.m."}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": ["7 1/2"], "jumps": [["7 1/2", 14, "later"]]}),
        ({"k": "clock", "time": "8:00 a.m."}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [8]}),

        ({"k": "clock", "time": "7:40 p.m."}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [7], "jumps": [[7, 19, "+ 12"]]}),
        ({"k": "clock", "time": "10:25 a.m."}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [10]}),
        ({"k": "clock", "time": "9:10 p.m."}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [9], "jumps": [[9, 21, "+ 12"]]}),
        ({"k": "clock", "time": "3:45 p.m."}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [3], "jumps": [[3, 15, "+ 12"]]}),
        ({"k": "clock", "time": "10:30 a.m.", "to": "2:45 p.m."}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": ["10 1/2"], "jumps": [["10 1/2", "14 3/4", "later"]]}),
    ],
    "exit": [
        ({"k": "clock", "time": "5:50 p.m."}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [5], "jumps": [[5, 17, "+ 12"]]}),
        ({"k": "clock", "time": "6:10 a.m."}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [6]}),
    ],
})

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
