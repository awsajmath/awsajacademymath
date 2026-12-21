"""Grade 3 · Convert from the 24 hour clock.
Sources: WRM Y4 Summer Block 3 (Time) Step 5 teaching slides and its Guide D teaching guide (Curriculum Hub).
A 24-hour time before 12:00 is a.m., 12:00 and after is p.m.; subtract 12 from the hour only when it is 13 or more
(18:10 = 6:10 p.m.), keep it for 00 to 12 (09:00 = 9:00 a.m.); 00:45 is 12:45 a.m. and 12:30 is 12:30 p.m.; the
minutes never change; then show the time on an analog clock. CCSS 3.MD.A.1 (test: draw the hands, elapsed time).
Test formats: 4-option multiple choice, True / False, "Explain why". Simplified for Grade 3 (SPED / ELL).
Pictures are our own. Year build yb56."""
from defs._yb56 import (N, attach, finish_warm, guide, gd, big, fr, choices, TF, wq, Wm, calc, mc, clock, dclock, day24,
                        hstack, tools_clock as CL)

DL = {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}

WARM4 = [
    calc("9 × 4 =", "36", "Multiply", "fluency"),
    Wm(wq("Write 3:15 p.m. on the 24-hour clock.", None, "{B}"), "15:15", "3:15 p.m. on the 24-hour clock?", "Time", "last week"),
    Wm(wq("You pay QR 5. It costs QR 3 and 40 dh. Find the change.", None, "QR {B} and {B} dh"), "QR 1 and 60 dh", "Pay QR 5 for QR 3 and 40 dh: change?", "Money", "last month"),
    dict(q='<p class="big">500 − 125 =</p>', a="375", slide="500 − 125 = ___", strand="Subtract", when="last term", calc=True),
]

L = dict(
    id="G3_Convert_from_the_24_hour_clock", warm_h=30, check_h=46,
    tools=["clock", "numberline", "grid"],
    grade="Grade 3",
    title="Convert from the 24 hour clock",
    ican="I can write 24-hour clock times as a.m. and p.m. times.",
    ccss="3.MD.A.1",
    wrm="WRM Year 4 · Summer Block 3 · Step 5",
    prereq=[
        dict(q=wq("Write 3:00 p.m. on the 24-hour clock.", None, "{B}"), a="15:00", slide="3:00 p.m. on the 24-hour clock?"),
        dict(q='<p class="big">18 − 12 =</p>', a="6", slide="18 − 12 = ___", calc=True),
        dict(q="8:00 p.m. is in the ... Circle one." + choices(["morning", "evening"]), a="evening", slide="Is 8:00 p.m. in the morning or the evening?"),
    ],
    intro=dict(
        vocab=[("24-hour clock", "counts the hours of the day from 00 to 23"), ("a.m.", "before 12 noon: 00:00 to 11:59"),
               ("p.m.", "12 noon and after: 12:00 to 23:59")],
        svg=day24([(7, "07:00"), (19, "19:00")]),
        rule="Hour 00 to 11: a.m. Hour 12 to 23: p.m. Hour 13 or more: subtract 12. The minutes stay the same.",
        stem="The hour is 18, so 18 − 12 = 6. It is 6:10 p.m.",
    ),
    ido=[
        dict(prompt="Write 09:00 as a 12-hour time.", svg=dclock("09:00"), work=fr("{B} a.m."), a="9:00 a.m.",
             notes="The hour 09 is before 12, so it is a.m. Do not subtract: 9:00 a.m."),
        dict(prompt="Write 18:10 as a 12-hour time.", svg=dclock("18:10"), work=fr("{B} p.m."), a="6:10 p.m.",
             notes="The hour 18 is 13 or more: 18 − 12 = 6. The minutes stay 10: 6:10 p.m."),
        dict(wide=True, prompt="Write 00:45 as a 12-hour time.", svg=day24([(0.75, "00:45")]), work=fr("{B} a.m."), a="12:45 a.m.",
             notes="00 is midnight, the start of the day. Midnight is 12 a.m., so 00:45 is 12:45 a.m."),
    ],
    wedo=[
        dict(prompt="Write 21:12 as a 12-hour time.", svg=dclock("21:12"), work=fr("{B} p.m."), a="9:12 p.m."),
        dict(prompt="Dalal says: “12:30 is 12:30 a.m.” Circle True or False.", svg=dclock("12:30"), work=TF,
             a="False. 12:00 and after is p.m.: 12:30 p.m."),
        dict(wide=True, prompt="Draw the hands to show 19:50.", svg=hstack(dclock("19:50"), clock(None, r=110, write=True), gap=30), work="",
             a="7:50 p.m.: minute hand on 10, hour hand nearly at 8."),
        dict(prompt="A train leaves at 16:45. It arrives 30 minutes later. Write the arrival time as a 12-hour time.", svg=None, work=True, multistep=True,
             a="16:45 + 15 minutes = 17:00. + 15 minutes = 17:15. 17 − 12 = 5: 5:15 p.m."),
    ],
    youdo=[
        dict(stars=1, prompt="Write 15:00 as a 12-hour time.", svg=dclock("15:00"), work=fr("{B} p.m."), a="3:00 p.m."),
        dict(stars=1, prompt="Write 07:20 as a 12-hour time.", svg=dclock("07:20"), work=fr("{B} a.m."), a="7:20 a.m."),
        dict(stars=1, prompt="Write 23:05 as a 12-hour time.", svg=dclock("23:05"), work=fr("{B} p.m."), a="11:05 p.m."),
        dict(stars=2, prompt="Which is the same as 20:40? Circle one.", svg=None, work=mc(["2:40 p.m.", "8:40 a.m.", "8:40 p.m.", "10:40 p.m."]), a="c) 8:40 p.m."),
        dict(stars=2, prompt="Joud says: “07:00 is 7:00 p.m.” Circle True or False.", svg=None, work=TF, a="False. 07 is before 12: 7:00 a.m."),
        dict(stars=2, wide=True, prompt="Draw the hands to show 14:25.", svg=hstack(dclock("14:25"), clock(None, r=110, write=True), gap=30), work="",
             a="2:25 p.m.: minute hand on 5, hour hand just past 2."),
        dict(stars=3, prompt="Lunch starts at 11:50. It lasts 40 minutes. Write the end time as a 12-hour time.", svg=None, work=True, multistep=True,
             a="11:50 + 10 minutes = 12:00. + 30 minutes = 12:30. 12:30 is p.m.: 12:30 p.m."),
        dict(stars=3, prompt="Majid says: “To change a 24-hour time, always subtract 12.” Explain why Majid is wrong.", svg=None,
             work=fr("09:00 is {B} a.m.") + fr("Subtract 12 only when the hour is {B} or more."), a="9:00; 13"),
    ],
    exit=[
        dict(wide=True, prompt="Write 22:35 as a 12-hour time.", svg=None, work=fr("{B} p.m."), a="10:35 p.m."),
        dict(wide=True, prompt="Write 00:20 as a 12-hour time.", svg=None, work=fr("{B} a.m."), a="12:20 a.m."),
    ],
)
L["student_intro"] = "In this lesson we will change 24-hour clock times to a.m. and p.m. times."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, the day line for box 2, QR notes and coins for box 3 and grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 3 · Step 5 · Convert from the 24 hour clock"
L["guide_url"] = "https://drive.google.com/file/d/1K5fO3Q7SPTRo9pRlzTb82jKsV3TuTpEx/view"
L["guide"] = guide(
    one="A 24-hour time before 12:00 is a.m. and 12:00 or later is p.m.; subtract 12 from the hour only when it is 13 or more: “The hour is 18, so 18 − 12 = 6. It is 6:10 p.m.”",
    dnm="Do not subtract 12 from every time: 07:00 is 7:00 a.m. 00:30 is 12:30 a.m. and 12:30 is 12:30 p.m. The minutes never change.",
    model="The day number line from Step 4 read upward: 24-hour times below, 12-hour times above; then set the hands on a clock.",
    avoid="“Always take 12.” Changing the minutes. Writing 0:30 or 24:00.",
    strands=["multiply (fluency)", "time (last week)", "money (last month)", "subtract (last term)"],
    checks=["3:00 p.m. = 15:00.", "18 − 12 = 6.", "8:00 p.m. is in the evening."],
    gate="if students are unsure that before 12:00 is a.m. and 12:00 and after is p.m., fix that on the day line before any subtracting.",
    vocab=[("24-hour clock", "counts the hours of the day from 00 to 23"), ("a.m.", "before 12 noon: 00:00 to 11:59"),
           ("p.m.", "12 noon and after: 12:00 to 23:59")],
    words=["“Is this time before 12:00, or 12:00 and after? So a.m. or p.m.?”", "“Is the hour 13 or more? Then subtract 12.”",
           "“What happens to the minutes?” (nothing)", "“Show me midnight. Show me noon.”"],
    routine="Read the hours and minutes, decide a.m. or p.m., subtract 12 only for 13 to 23, keep the minutes, write the label.",
    route=["Read the 24-hour time aloud: hours, then minutes.", "Before 12:00 is a.m.; 12:00 and after is p.m.", "Hour 13 or more: subtract 12.",
           "Keep the minutes.", "Special times: 00:xx is 12:xx a.m.; 12:xx is 12:xx p.m.", "Then show it on an analog clock."],
    ido_watch=["<b>Subtracts from 09:00:</b> “Is the hour 13 or more? No: keep it. 9:00 a.m.”",
               "<b>Writes 0:45:</b> “We never say 0 o'clock. 00 is midnight: 12:45 a.m.”"],
    talk="Partner A reads the 24-hour time; partner B asks “Is the hour 13 or more?” and writes the 12-hour time. Swap.",
    wedo_watch=["<b>Agrees with Dalal (12:30 a.m.):</b> “12:00 and after is p.m. Find 12:30 on the line.”",
                "<b>Draws the hour hand on 19:</b> “Change to a 12-hour time first: 7:50.”"],
    stuck="Forced choice “subtract 12 or keep it?”; whole hours before hours with minutes; day line on the desk.",
    indep="Check every student's first ★ problem within 2 minutes. Day line strip on every desk. Read each question aloud.",
    skip="Protect: the a.m. or p.m. decision and subtracting 12 for 13 to 23. Leave drawing the hands and the ★★★ problems until the digital change is secure.",
    exits=["22:35 = 10:35 p.m.: subtracts 12, keeps the minutes.", "00:20 = 12:20 a.m.: midnight."],
    show="Show 07:00 and 19:00. “Which one needs − 12? Change both.” (7:00 a.m., 7:00 p.m.)",
    stems="“It is before 12:00, so it is a.m.” “The hour is 18, so 18 − 12 = 6, it is p.m.” “The minutes stay the same.”",
    support="A day number line strip, digital display cards, geared clocks, a 12 to 23 subtraction strip (13 → 1 ... 23 → 11).",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: 24-hour clock, a.m., p.m.",
                      point="The 24-hour clock keeps counting after noon, so to get back to the 12-hour clock we take away the 12 hours already gone: 19 − 12 = 7.",
                      ell="Point to the a.m. half: “before 12:00”. Point to the p.m. half: “12:00 and after”. Students echo.",
                      student="“07:00 is 7:00 a.m. 19:00 is 7:00 p.m.” Rehearse: choral, partner, on your own.",
                      tier2="Give the day line strip; students find the 24-hour time below and read the 12-hour time straight above it.",
                      watch="Students who subtract 12 from 07:00. Response: “Is 07 13 or more? Then keep it.”")

_NOTES = {
    "prereq": [
        N("In this problem we recall the p.m. rule.", "The 24-hour clock keeps counting after noon: 3 hours after 12 is 15. So 3:00 p.m. is 15:00.", ["p.m.: add 12.", "Write 15:00."], "Frame: “3:00 p.m. is 15:00.”",
          "Use the day line.", "Writing 03:00. Response: “p.m. adds 12.”", tools=[DL]),
        N("In this problem we subtract 12.", "18 − 12 = 6: this undoes the + 12.", ["Start at 18.", "Count back 12.", "Write 6."], "Frame: “18 − 12 = 6.”",
          "Count back on a number line.", "Writing 30. Response: “Subtract: count back.”", tools=[{"k": "numberline", "from": 0, "to": 24, "step": 1}]),
        N("In this problem we choose morning or evening.", "p.m. is after noon: 8:00 p.m. is in the evening.", ["p.m. is after noon.", "Circle evening."], "Frame: “8:00 p.m. is in the evening.”",
          "Point to the p.m. half of the day line.", "Circling morning. Response: “Is it dark at 8:00 p.m.?”", tools=[DL, CL("8:00")]),
    ],
    "ido": [
        N("In this problem the hour is before 12.", "09 is before 12, so a.m. and no subtracting: 9:00 a.m.", ["Is the hour 13 or more? No.", "Keep 9.", "Write 9:00 a.m."],
          "Frame: “It is before 12:00, so it is a.m.”", "Point to 09:00 on the day line, then up.", "Writing −3:00. Response: “Is 09 13 or more?”",
          say="“Is this time before 12:00, or 12:00 and after?”", tools=[DL]),
        N("In this problem the hour is 18.", "18 is 13 or more: 18 − 12 = 6; the minutes stay 10: 6:10 p.m.", ["Is the hour 13 or more? Yes.", "18 − 12 = 6.", "Write 6:10 p.m."],
          "Frame: “The hour is 18, so 18 − 12 = 6. It is p.m.”", "Use the subtraction strip 13 → 1 ... 23 → 11.", "Writing 6:22. Response: “Only the hour changes.”", tools=[DL]),
        N("In this problem the hour is 00.", "00 is midnight, the start of the day: 12 a.m.; so 00:45 is 12:45 a.m.", ["00 is midnight.", "Midnight is 12 a.m.", "Write 12:45 a.m."],
          "Frame: “00:45 is 12:45 a.m.”", "Point to the start of the day line.", "Writing 0:45. Response: “We never say 0 o'clock.”", student="“00:00 is 12:00 a.m.”", tools=[DL]),
    ],
    "wedo": [
        N("In this problem the hour is 21.", "21 is 13 or more: take away the 12 hours before noon, 21 − 12 = 9. The minutes stay 12: 9:12 p.m.", ["21 is 13 or more.", "21 − 12 = 9.", "Write 9:12 p.m."], "Frame: “The hour is 21, so 21 − 12 = 9.”",
          "Use the subtraction strip.", "Writing 9:00. Response: “Keep the minutes: 12.”", tools=[DL]),
        N("In this problem we check Dalal.", "12:00 and after is p.m., so 12:30 is 12:30 p.m.", ["12:30 is after noon.", "So p.m.", "Circle False."], "Frame: “12:00 and after is p.m.”",
          "Point to noon on the day line.", "Circling True. Response: “Is 12:30 before or after noon?”", tools=[DL]),
        N("In this problem we draw the hands.", "19:50 is 7:50 p.m.: the minute hand on 10 (50 minutes), the hour hand nearly at 8.", ["19 − 12 = 7: 7:50 p.m.", "Draw the long hand on 10.", "Draw the short hand nearly at 8."],
          "Frame: “19:50 is ten to 8 in the evening.”", "Set a geared clock first, then draw.", "Hour hand on 8 exactly. Response: “It is not 8 o'clock yet.”", tools=[CL("7:50")]),
        N("In this problem we add time, then convert.", "16:45 + 30 minutes = 17:15; 17 − 12 = 5: 5:15 p.m.", ["16:45 + 15 = 17:00.", "+ 15 more = 17:15.", "17 − 12 = 5: 5:15 p.m."],
          "Frame: “First I add. Then I change to a 12-hour time.”", "Draw a time line on the grid.", "Writing 16:75. Response: “60 minutes make the next hour.”", tools=[CL("4:45", "5:15"), DL]),
    ],
    "youdo": [
        N("In this problem the hour is 15.", "15 is 13 or more: 15 − 12 = 3. 3 hours after noon is 3:00 p.m.", ["15 − 12 = 3.", "Write 3:00."], "Frame: “15:00 is 3:00 p.m.”", "Use the subtraction strip.",
          "Writing 15:00 p.m. Response: “Subtract 12.”", tell="“Is the hour 13 or more?”", tools=[DL]),
        N("In this problem the hour is 07.", "07 is before 12: keep it, 7:20 a.m.", ["07 is before 12.", "Keep 7.", "Write 7:20."], "Frame: “It is before 12:00, so it is a.m.”",
          "Point to 07:00 on the day line.", "Writing 19:20. Response: “Do not add or subtract.”", tell="“Before 12:00: keep the hour.”", tools=[DL]),
        N("In this problem the hour is 23.", "23 is 13 or more: 23 − 12 = 11. Only the hour changes, so 11:05 p.m.", ["23 − 12 = 11.", "Keep 05.", "Write 11:05."], "Frame: “23:05 is 11:05 p.m.”",
          "Count back 12 on a number line.", "Writing 11:17. Response: “The minutes stay 05.”", tell="“Keep the minutes.”", tools=[DL]),
        N("In this problem we choose the 12-hour time.", "20 − 12 = 8 and it is p.m.: 8:40 p.m.", ["20 − 12 = 8.", "p.m.", "Circle c."], "Frame: “20:40 is 8:40 p.m.”",
          "Cross out the a.m. answer first.", "Circling 2:40 p.m. Response: “20 − 12 is not 2.”", tell="“Read all 4 answers.”", tools=[DL]),
        N("In this problem we check Joud.", "07 is before 12, so it is a.m.: 7:00 a.m.", ["07 is before 12.", "Circle False."], "Frame: “07:00 is 7:00 a.m.”",
          "Point to 07:00 on the day line.", "Circling True. Response: “Is 07:00 before noon?”", tell="“Before 12:00 is a.m.”", tools=[DL]),
        N("In this problem we draw the hands.", "14:25 is 2:25 p.m.: the minute hand on 5, the hour hand just past 2.", ["14 − 12 = 2: 2:25.", "Draw the long hand on 5.", "Draw the short hand just past 2."],
          "Frame: “14:25 is 2:25 p.m.”", "Change to a 12-hour time first; use a geared clock.", "Hour hand on 14 (no 14 on the clock). Response: “Change it first.”",
          tell="“Change to a 12-hour time first.”", tools=[CL("2:25")]),
        N("In this problem we find an end time.", "11:50 + 10 minutes = 12:00; + 30 = 12:30; 12:30 is p.m.", ["11:50 + 10 = 12:00.", "+ 30 = 12:30.", "12:30 is p.m."],
          "Frame: “First I jump to 12:00. Then I add 30 more.”", "Draw a time line on the grid.", "Writing 12:30 a.m. Response: “12:00 and after is p.m.”",
          tell="“Jump to the o'clock first.”", reveals="Elapsed time across noon. Skip if overloaded.", tools=[CL("11:50", "12:30"), DL]),
        N("In this problem Majid is wrong.", "09:00 is already 9:00 a.m.; subtract 12 only for 13 to 23.", ["09:00 is 9:00 a.m.", "Subtract only for 13 or more.", "Write the words."],
          "Frame: “Subtract 12 only when the hour is 13 or more.”", "Show 09:00 and 21:00 on the day line.", "Writing 12. Response: “Is 12:00 13 or more?”",
          tell="“Use an a.m. example.”", reveals="Explains when to subtract 12. Skip if overloaded.", tools=[DL]),
    ],
    "exit": [
        N("In this problem the hour is 22.", "22 is 13 or more, so we take away the 12 hours before noon: 22 − 12 = 10. The minutes stay 35: 10:35 p.m.",
          ["Is the hour 13 or more? Yes.", "22 − 12 = 10.", "Write 10:35."], "Read the question aloud.", "Read aloud; no prompting.", "Writing 10:23 or 22:35 p.m. Note it.",
          reveals="Subtracts 12; keeps the minutes.", tools=[DL, CL("10:35")]),
        N("In this problem the hour is 00.", "00 is midnight, the start of the day, and midnight is 12 a.m.: 12:20 a.m.", ["00 is midnight.", "Write 12:20."], "Read the question aloud.",
          "Read aloud.", "Writing 0:20. Note it.", reveals="Knows midnight is 12 a.m.", tools=[DL, CL("12:20")]),
    ],
}

# Visual / concrete support card for every problem, warm-up guides with tools (26 Nov).
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
DLM = lambda *m: {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": list(m)}
PM = lambda h, m, t12: S([f"Put a finger on {h} on the day line strip.", f"Count back 12 hours: you land on {h - 12}.", f"Set a geared clock to {t12}."],
                         [f"Draw the day line from 0 to 24.", f"Mark {h}. Draw a jump back of 12 to {h - 12}.", f"Write {t12} p.m."],
                         f"“{h} is 13 or more, so it is p.m. {h} − 12 = {h - 12}. The minutes stay {m}.”", "Use the subtraction strip: 13 → 1 ... 23 → 11.",
                         [DLM(h, h - 12), CL(t12)])
AM = lambda h, t12: S([f"Put a finger on {h} on the day line strip.", "It is before 12: the a.m. half.", f"Set a geared clock to {t12}."],
                      ["Draw the day line. Shade the a.m. half (0 to 12).", f"Mark {h}: it is in the a.m. half."],
                      f"“{h} is before 12, so we keep the hour. It is a.m.”", "Ask: is the hour 13 or more? If not, keep it.", [DLM(h), CL(t12)])
MID = lambda t12: S(["Put a finger on 0 at the start of the day line.", "Midnight starts the day.", f"Set a geared clock to {t12}."],
                    ["Draw the day line.", "Write 12 a.m. above 0."], "“00 is midnight. On the 12-hour clock midnight is 12.”", "Say: “We never say 0 o'clock.”", [DLM(0), CL(t12)])
_SUP = {
    "prereq": [
        S(["Put a finger on 12 on the day line strip.", "Count on 3 hours: 15."], ["Draw the day line.", "Jump 3 from 12 to 15."], "“After noon the 24-hour clock keeps counting: 13, 14, 15.”",
          "Count on from 12 with fingers.", [DLM(12, 15)]),
        S(["Count back 12 on a number line from 18.", "Or take 12 counters from 18."], ["Draw a jump back of 10, then 2: 18, 8, 6."], "“18 − 12: take 10, then 2.”",
          "Do 18 − 10 first.", [{"k": "numberline", "from": 0, "to": 24, "step": 1, "jumps": [[18, 8, "−10"], [8, 6, "−2"]]}]),
        S(["Show a picture of the night sky and the sun.", "Point to 8:00 p.m. on the day line strip: the evening part."], ["Draw the day line. Draw a moon over 20 (8:00 p.m.)."],
          "“p.m. is after noon. 8:00 p.m. is in the evening.”", "Talk about what students do at 8:00 p.m.", [DLM(20), CL("8:00")]),
    ],
    "ido": [AM(9, "9:00"), PM(18, 10, "6:10"), MID("12:45")],
    "wedo": [PM(21, 12, "9:12"),
             S(["Put a finger on 12 on the day line strip: noon.", "12:30 is after noon: the p.m. half."], ["Draw the day line. Shade the p.m. half from 12.", "Mark 12:30."],
               "“12:00 and after is p.m. So 12:30 is p.m.”", "Compare 11:30 (a.m.) and 12:30 (p.m.).", [DLM(12), CL("12:30")]),
             S(["Change 19:50 first: 19 − 12 = 7, so 7:50.", "Set a geared clock to 7:50.", "Copy the hands on the sheet."], ["Draw the long hand to 10.", "Draw the short hand nearly at 8."],
               "“Change to a 12-hour time first. 50 minutes: the hour hand is nearly at 8.”", "Show 7:00, then turn the hands on to 7:50.", [CL("7:50")]),
             S(["Set a geared clock to 4:45.", "Turn the minute hand 15 minutes to 5:00, then 15 more to 5:15."], ["Draw a time line from 16:45.", "Jump + 15 to 17:00, + 15 to 17:15.", "17 − 12 = 5: 5:15 p.m."],
               "“First add the time. Then change to a 12-hour time.”", "Add 30 minutes in 2 jumps of 15.", [CL("4:45", "5:15")])],
    "youdo": [PM(15, "00", "3:00"), AM(7, "7:20"), PM(23, "05", "11:05"),
              S(["Put a finger on 20 on the day line.", "Count back 12: 8.", "Cross out the a.m. answer."], ["Draw the day line. Mark 20 and 8.", "Circle the answer with 8 and p.m."],
                "“20 − 12 = 8. 20 is after noon, so p.m.”", "Check each answer: hour 8? p.m.?", [DLM(20, 8), CL("8:40")]),
              AM(7, "7:00"),
              S(["Change 14:25 first: 14 − 12 = 2, so 2:25.", "Set a geared clock to 2:25.", "Copy the hands."], ["Draw the long hand to 5.", "Draw the short hand just past 2."],
                "“There is no 14 on the clock. Change to a 12-hour time first.”", "Show 2:00, then turn on to 2:25.", [CL("2:25")]),
              S(["Set a geared clock to 11:50.", "Turn on 10 minutes to 12:00.", "Turn on 30 more to 12:30."], ["Draw a time line: 11:50, 12:00, 12:30.", "Write + 10 and + 30 on the jumps."],
                "“Jump to the o'clock first. 12:30 is after noon, so p.m.”", "Count on in 10s on the clock.", [CL("11:50", "12:30")]),
              S(["Put a finger on 09 on the day line.", "Count back 12: you go past 0. No time there!", "So keep 9: 9:00 a.m."], ["Draw the day line. Mark 9 and 21.", "Only 21 needs − 12."],
                "“We subtract 12 only for the hours after noon: 13 to 23.”", "Try Majid's rule on 09:00 and 21:00.", [DLM(9, 21)])],
    "exit": [S(["Put a finger on 22 on the day line strip.", "Count back 12: 10."], ["Draw the day line. Jump back 12 from 22 to 10."], "“22 − 12 = 10. The minutes stay 35.”",
               "Exit ticket: support only after the student tries alone.", [DLM(22, 10), CL("10:35")]),
             S(["Put a finger on 0 on the day line strip: midnight."], ["Write 12 a.m. above 0 on the day line."], "“00 is midnight: 12 a.m.”",
               "Exit ticket: support only after the student tries alone.", [DLM(0), CL("12:20")])],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
attach(L, _NOTES)

L["warm4_guides"] = [
    gd(intro="In this box we multiply.", steps=["Read 9 × 4.", "Count in 4s 9 times, or use 10 × 4 − 4.", "Write 36."], point="9 × 4 is 9 groups of 4: 10 groups of 4 is 40, take 1 group away: 36.",
       ell="Frame: “9 × 4 = ___.”", tier2="Give a multiplication chart, 4s column.", watch="Writing 13 (9 + 4). Response: “9 groups of 4.”",
       tools=[{"k": "multchart", "col": 4, "hit": [9, 4]}, {"k": "array", "rows": 9, "cols": 4, "showTotal": True}],
       support=S(["Make 9 rows of 4 counters.", "Count in 4s: 4, 8 ... 36."], ["Draw 9 rows of 4 dots.", "Count in 4s."], "“9 × 4 is 9 groups of 4.”", "Double 9 twice: 18, 36.",
                 [{"k": "array", "rows": 9, "cols": 4, "showTotal": True}])),
    gd(intro="In this box we write a p.m. time on the 24-hour clock.", steps=["3:15 p.m. is after noon.", "Add 12 to the hour: 3 + 12 = 15.", "Keep the minutes: 15:15."],
       point="The 24-hour clock keeps counting after noon, so 3 hours after noon is 15.", ell="Frame: “3:15 p.m. is ___.”", tier2="Give the day line strip.",
       watch="Writing 03:15. Response: “p.m. is after noon: add 12.”", tools=[DLM(12, 15), CL("3:15")],
       support=S(["Put a finger on 12 on the day line.", "Count on 3 hours: 15.", "Keep 15 minutes."], ["Draw the day line.", "Jump 3 from 12 to 15."], "“After noon: add 12 to the hour.”",
                 "Do 3:00 p.m. = 15:00 first.", [DLM(12, 15)])),
    gd(intro="In this box we find the change.", steps=["Start at QR 3 and 40 dh.", "Count on 60 dh to QR 4.", "Count on QR 1 to QR 5.", "Change: QR 1 and 60 dh."],
       point="Change is what we count on from the cost to the money we pay.", ell="Frame: “The change is ___.”", tier2="Give dh coins and QR notes.",
       watch="Writing QR 2 and 60 dh. Response: “Count on from QR 3 and 40 dh.”", tools=[{"k": "coins", "coins": [50, 10], "bills": [1], "price": 340}],
       support=S(["Put down QR 3 and 40 dh.", "Add coins to make QR 4: 50 dh and 10 dh.", "Add a QR 1 note to make QR 5.", "Count the coins and note you added."],
                 ["Draw a number line from QR 3 and 40 dh to QR 5.", "Jump + 60 dh, then + QR 1."], "“Count on from the cost to what you pay.”", "Make QR 4 first.",
                 [{"k": "coins", "coins": [50, 10], "bills": [1]}])),
    gd(intro="In this box we subtract.", steps=["Write 500 − 125 in columns.", "Exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", "10 − 5 = 5, 9 − 2 = 7, 4 − 1 = 3.", "Write 375."],
       point="500 has no tens or ones, so we exchange before we subtract.", ell="Frame: “500 − 125 = ___.”", tier2="Give base 10: 5 hundreds.",
       watch="Writing 425 (5 − 0 = 5 in the ones). Response: “Top number first: 0 − 5. Exchange.”",
       tools=[{"k": "column", "op": "-", "a": 500, "b": 125}, {"k": "numberline", "from": 350, "to": 500, "step": 25, "jumps": [[500, 400, "−100"], [400, 375, "−25"]]}],
       support=S(["Make 500 with 5 hundred flats.", "Exchange 1 flat for 10 tens, then 1 ten for 10 ones.", "Take away 1 hundred, 2 tens, 5 ones.", "Count: 375."],
                 ["Draw a number line.", "Jump back 100 from 500 to 400.", "Jump back 25 from 400 to 375."], "“We need ones and tens, so we exchange.”", "Do 500 − 100 first.",
                 [{"k": "column", "op": "-", "a": 500, "b": 125}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 9, "cols": 4, "showTotal": True}, {"k": "countingstick", "step": 4, "ask": [9]}, {"k": "multchart", "col": 4, "hit": [9, 4]}],
        [{"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [12, 15]}, {"k": "compare", "a": 12, "b": 15, "towers": True}, {"k": "pvchart", "cols": ["T", "O"], "digits": 12}],
        [{"k": "coins", "coins": [50, 10], "bills": [1], "price": 340}, {"k": "numberline", "from": 0, "to": 160, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 150, "+50"], [150, 160, "+10"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "dh"}, "pairs": [["QR 1 and 60 dh", "?"]], "answers": [160]}],
        [{"k": "base10", "a": 500, "b": 125, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": 500, "b": 125}, {"k": "numberline", "from": 350, "to": 500, "step": 25, "jumps": [[500, 400, "−100"], [400, 375, "−25"]]}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}, {"k": "clock", "time": "3:00"}, {"k": "compare", "a": 12, "b": 15, "towers": True}],
        [{"k": "numberline", "from": 0, "to": 24, "step": 1}, {"k": "barmodel", "mode": "partwhole", "whole": 18, "parts": [12, "?"], "answer": 6}, {"k": "column", "op": "-", "a": 18, "b": 12, "mode": "steps"}],
        [{"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}, {"k": "clock", "time": "8:00"}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "p.m."}, "bottom": {"from": 12, "to": 24, "step": 1, "label": "24-hour clock"}, "pairs": [[8, "?"]], "answers": [20]}],
    ],
    "ido": [
        [{"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}, {"k": "clock", "time": "9:00"}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "a.m."}, "bottom": {"from": 0, "to": 12, "step": 1, "label": "24-hour clock"}, "pairs": [[9, "?"]], "answers": [9]}],
        [{"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}, {"k": "clock", "time": "6:10"}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "p.m."}, "bottom": {"from": 12, "to": 24, "step": 1, "label": "24-hour clock"}, "pairs": [[6, "?"]], "answers": [18]}],
        [{"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}, {"k": "clock", "time": "12:45"}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "a.m."}, "bottom": {"from": 0, "to": 12, "step": 1, "label": "24-hour clock"}, "pairs": [[0, "?"]], "answers": [0]}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}, {"k": "clock", "time": "9:12"}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "p.m."}, "bottom": {"from": 12, "to": 24, "step": 1, "label": "24-hour clock"}, "pairs": [[9, "?"]], "answers": [21]}],
        [{"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}, {"k": "clock", "time": "12:30"}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "p.m."}, "bottom": {"from": 12, "to": 24, "step": 1, "label": "24-hour clock"}, "pairs": [[12, "?"]], "answers": [12]}],
        [{"k": "clock", "time": "7:50"}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "p.m."}, "bottom": {"from": 12, "to": 24, "step": 1, "label": "24-hour clock"}, "pairs": [[7, "?"]], "answers": [19]}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 50, "show": "?", "answer": 50}], "label": "Minutes past the hour"}],
        [{"k": "clock", "time": "4:45", "to": "5:15"}, {"k": "timeline", "start": "4:45", "end": "5:15", "ticks": 5, "clock": True}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}, {"k": "clock", "time": "3:00"}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "p.m."}, "bottom": {"from": 12, "to": 24, "step": 1, "label": "24-hour clock"}, "pairs": [[3, "?"]], "answers": [15]}],
        [{"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}, {"k": "clock", "time": "7:20"}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "a.m."}, "bottom": {"from": 0, "to": 12, "step": 1, "label": "24-hour clock"}, "pairs": [[7, "?"]], "answers": [7]}],
        [{"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}, {"k": "clock", "time": "11:05"}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "p.m."}, "bottom": {"from": 12, "to": 24, "step": 1, "label": "24-hour clock"}, "pairs": [[11, "?"]], "answers": [23]}],
        [{"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}, {"k": "clock", "time": "8:40"}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "p.m."}, "bottom": {"from": 12, "to": 24, "step": 1, "label": "24-hour clock"}, "pairs": [[8, "?"]], "answers": [20]}],
        [{"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}, {"k": "clock", "time": "7:00"}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "p.m."}, "bottom": {"from": 12, "to": 24, "step": 1, "label": "24-hour clock"}, "pairs": [[7, "?"]], "answers": [19]}],
        [{"k": "clock", "time": "2:25"}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "p.m."}, "bottom": {"from": 12, "to": 24, "step": 1, "label": "24-hour clock"}, "pairs": [[2, "?"]], "answers": [14]}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 25, "show": "?", "answer": 25}], "label": "Minutes past the hour"}],
        [{"k": "clock", "time": "11:50", "to": "12:30"}, {"k": "timeline", "start": "11:50", "end": "12:30", "ticks": 5, "clock": True}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}],
        [{"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}, {"k": "clock", "time": "9:00"}, {"k": "compare", "a": 9, "b": 21, "towers": True}],
    ],
    "exit": [
        [{"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}, {"k": "clock", "time": "10:35"}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "p.m."}, "bottom": {"from": 12, "to": 24, "step": 1, "label": "24-hour clock"}, "pairs": [[10, "?"]], "answers": [22]}],
        [{"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}, {"k": "clock", "time": "12:20"}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "a.m."}, "bottom": {"from": 0, "to": 12, "step": 1, "label": "24-hour clock"}, "pairs": [[0, "?"]], "answers": [0]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 4, "showTotal": True}, {"k": "array", "rows": 9, "cols": 4, "showTotal": True}),
        ({"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [12, 15]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [12, 15]}),
        ({"k": "coins", "coins": [50, 10], "bills": [1], "price": 340}, {"k": "numberline", "from": 0, "to": 160, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 150, "+50"], [150, 160, "+10"]], "label": "dh"}),
        ({"k": "base10", "a": 500, "b": 125, "op": "-", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 350, "to": 500, "step": 25, "jumps": [[500, 400, "−100"], [400, 375, "−25"]]}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [12, 15]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}),
        ({"k": "numberline", "from": 0, "to": 24, "step": 1}, {"k": "barmodel", "mode": "partwhole", "whole": 18, "parts": [12, "?"], "answer": 6}),
        ({"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [20]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}),
    ],
    "ido": [
        ({"k": "clock", "time": "9:00"}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}),
        ({"k": "clock", "time": "6:10"}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}),
        ({"k": "clock", "time": "12:45"}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}),
    ],
    "wedo": [
        ({"k": "clock", "time": "9:12"}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}),
        ({"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [12]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}),
        ({"k": "clock", "time": "7:50"}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "p.m."}, "bottom": {"from": 12, "to": 24, "step": 1, "label": "24-hour clock"}, "pairs": [[7, "?"]], "answers": [19]}),
        ({"k": "clock", "time": "4:45", "to": "5:15"}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}),
    ],
    "youdo": [
        ({"k": "clock", "time": "3:00"}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}),
        ({"k": "clock", "time": "7:20"}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}),
        ({"k": "clock", "time": "11:05"}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}),
        ({"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [20, 8]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}),
        ({"k": "clock", "time": "7:00"}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}),
        ({"k": "clock", "time": "2:25"}, {"k": "doublenumberline", "top": {"from": 0, "to": 12, "step": 1, "label": "p.m."}, "bottom": {"from": 12, "to": 24, "step": 1, "label": "24-hour clock"}, "pairs": [[2, "?"]], "answers": [14]}),
        ({"k": "clock", "time": "11:50", "to": "12:30"}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}),
        ({"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [9, 21]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}),
    ],
    "exit": [
        ({"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [22, 10]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}),
        ({"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all", "marks": [0]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "all"}),
    ],
})

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
