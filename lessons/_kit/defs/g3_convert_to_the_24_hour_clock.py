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
    Wm(wq("Write the mass in grams.", None, "2 kg = {B} g"), "2,000", "2 kg = ___ g", "Mass", "last month"),
    dict(q='<p class="big">4,250 + 1,380 =</p>', a="5,630", slide="4,250 + 1,380 = ___", strand="Add 4-digit numbers", when="last term", calc=True),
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
        dict(prompt="Write 8:45 a.m. on the 24-hour clock.", svg=hstack(dclock("8:45", sky="day"), gap=0), work=fr("{B}"), a="08:45",
             notes="a.m., so the hour stays 8. Write 4 digits: 08:45."),
        dict(prompt="Write 8:45 p.m. on the 24-hour clock.", svg=dclock("8:45", sky="night"), work=fr("{B}"), a="20:45",
             notes="p.m., so add 12 to the hour: 8 + 12 = 20. The minutes stay 45: 20:45."),
        dict(wide=True, prompt="Write 12:41 a.m. on the 24-hour clock.", svg=day24([(0.68, "12:41 a.m.")]), work=fr("{B}"), a="00:41",
             notes="12:41 a.m. is just after midnight, the start of the day. Midnight is 00:00, so 00:41."),
    ],
    wedo=[
        dict(prompt="Write 3:15 p.m. on the 24-hour clock.", svg=None, work=fr("{B}"), a="15:15"),
        dict(prompt="Write 7:05 a.m. on the 24-hour clock.", svg=None, work=fr("{B}"), a="07:05"),
        dict(prompt="Tiny says: “10:22 a.m. is 22:10.” Circle True or False.", svg=dclock("22:10"), work=TF,
             a="False. a.m., so the hour stays 10: 10:22. Tiny swapped the hours and minutes."),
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
        dict(wide=True, prompt="Write 2:35 p.m. on the 24-hour clock.", svg=None, work=fr("{B}"), a="14:35"),
        dict(wide=True, prompt="Write 8:45 a.m. on the 24-hour clock.", svg=None, work=fr("{B}"), a="08:45"),
    ],
)
L["student_intro"] = "In this lesson we will write times on the 24-hour clock. We use 4 digits and no a.m. or p.m."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, the conversion table for box 2, a kg and g table for box 3 and grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 3 · Step 4 · Convert to the 24 hour clock"
L["guide_url"] = "https://drive.google.com/file/d/1kfqPpQ8-O9Dk7lXogNzEjbQkc0sBMHrQ/view"
L["guide"] = guide(
    one="The 24-hour clock counts every hour of the day from 00 to 23 with 4 digits; a.m. keeps the hour and p.m. adds 12: “It is p.m., so I add 12 to the hour.”",
    dnm="Add 12 only to p.m. times. Midnight is 00:00 (not 12:00 or 24:00). Always 4 digits: 08:45, not 8:45. No a.m. or p.m. on a 24-hour time.",
    model="A day number line: 12-hour times (a.m. half, p.m. half) on top and 24-hour times below, read straight down.",
    avoid="“Always add 12.” Writing 20:45 p.m. Converting back from the 24-hour clock (next step).",
    strands=["multiply (fluency)", "time (last week)", "mass (last month)", "add 4-digit numbers (last term)"],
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
    wedo_watch=["<b>Agrees with Tiny (22:10):</b> “Hours first, then minutes. Is it a.m. or p.m.?”",
                "<b>Writes 24:45 for 12:45 a.m.:</b> “After 23:59 the day starts again at 00:00.”"],
    stuck="Forced choice “keep the hour or add 12?”; o'clock times before times with minutes; keep the day line on the desk.",
    indep="Check every student's first ★ problem within 2 minutes. Day line strip on every desk. Read each question aloud.",
    skip="Protect: a.m. keeps the hour, p.m. adds 12, 4 digits. Leave the ★★★ added-time problem until the rule is secure.",
    exits=["2:35 p.m. = 14:35: adds 12 for p.m.", "8:45 a.m. = 08:45: keeps the hour, writes 4 digits."],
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

attach(L, {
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
        N("In this problem we check Tiny.", "Tiny swapped the hours and minutes; 10:22 a.m. keeps the hour: 10:22.", ["Hours first: 10.", "a.m.: keep it.", "Circle False."],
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
    ],
    "exit": [
        N("In this problem we write a p.m. time.", "2 + 12 = 14: 14:35.", ["p.m.: add 12."], "Read the question aloud.", "Read aloud; no prompting.", "Writing 02:35. Note it.",
          reveals="Adds 12 for p.m."),
        N("In this problem we write an a.m. time.", "Keep 8, 4 digits: 08:45.", ["a.m.: keep the hour."], "Read the question aloud.", "Read aloud.", "Writing 20:45 or 8:45. Note it.",
          reveals="Keeps the hour; writes 4 digits."),
    ],
})
