"""Grade 2 · Tell the time to the minute.
Sources: WRM Y3 Summer Block 3 (Time) Step 3 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). The clock edge has 60 minute marks. Find the 5-minute number just before the minute hand, then count
on in ones (23 minutes past). On the "to" side count back in ones to the 12 (8 minutes to). Minutes past + minutes to =
60 (41 past 1 is 19 to 2). Name the next hour for "to" times. Draw hands to the minute and to 5 minutes (CCSS test
format 2.MD.C.7, e.g. 10:40). No digital clocks (next step) and no a.m. / p.m. Pictures are our own: clocks with all 60
marks, part-whole bars to 60. Test formats: multiple choice, true or false, draw the hands, "Explain why". Year build
yb46 (24 Nov)."""
from defs._yb46 import (N, attach, finish_warm, guide, gd, wq, Wm, calc, fr, frs, big, choices, TF, mc, clock, labeled,
                        dclock, min_bar, svg, W)
from defs._k_w09 import trk

PAST = fr("{B} minutes past {B}")
TO = fr("{B} minutes to {B}")
CL = lambda t: {"k": "clock", "time": t, "digital": False, "hands": True}


def drawt(txt):
    """a time in big type beside a blank clock: students draw the hands."""
    return W(svg.side_by_side(dclock(txt, w=220, h=110, fs=56), clock(None, r=110, write=True), gap=36))


WARM4 = [
    calc("7 × 5 =", "35", "Multiply", "fluency"),
    Wm(wq("What time is it?", clock(8, 20, r=100), "{B} minutes past 8"), "20", "What time does the clock show?", "Time", "last week"),
    Wm(wq("Complete.", None, "40 + {B} = 60"), "20", "40 + ___ = 60", "Number bonds", "last month"),
    dict(q='<p class="big">52 − 14</p>', a="38", slide="52 − 14 = ___ (column method)", strand="Subtract 2-digit numbers", when="last term", calc=True),
]

L = dict(
    id="G2_Tell_the_time_to_the_minute", warm_h=30, check_h=46,
    tools=["clock", "numberline", "barmodel"],
    grade="Grade 2",
    title="Tell the time to the minute",
    ican="I can tell the time to the minute. I can say it as minutes past or minutes to.",
    ccss="2.MD.C.7, 3.MD.A.1",
    wrm="WRM Year 3 · Summer Block 3 · Step 3",
    prereq=[
        dict(q=wq("What time is it?", clock(3, 45, r=100)) + choices(["quarter past 3", "quarter to 4"]), a="quarter to 4",
             slide="What time does the clock show?"),
        dict(q=big("41 + {B} = 60"), a="19", slide="41 + ___ = 60"),
        dict(q=wq("Count on in 1s.", trk([20, 21, 22, None], cell=64, h=60, fs=30)), a="23", slide="Count on: 20, 21, 22, ___"),
    ],
    intro=dict(
        vocab=[("minute", "each small mark on the clock is 1 minute"), ("past", "minutes after the hour"), ("to", "minutes before the next hour")],
        svg=clock(1, 23, r=120, fives=True),
        rule="Find the 5s number just before the minute hand. Then count on the small marks in 1s.",
        stem="It is ___ minutes past ___. It is ___ minutes to ___.",
    ),
    ido=[
        dict(wide=True, prompt="Write the time.", svg=clock(1, 7, r=120), work=PAST, a="7 minutes past 1",
             notes="The minute hand is just past the 1: that is 5. Count on the small marks: 6, 7. It is 7 minutes past 1."),
        dict(wide=True, prompt="Write the time.", svg=clock(4, 23, r=120), work=PAST, a="23 minutes past 4",
             notes="Count in 5s to the 4: 20. Then count on in 1s: 21, 22, 23. It is 23 minutes past 4."),
        dict(wide=True, prompt="Write the time.", svg=clock(9, 52, r=120), work=TO, a="8 minutes to 10",
             notes="The hand is on the left: count back to the 12. From 10: 9, 8. Or 60 − 52 = 8. The next hour is 10: 8 minutes to 10."),
    ],
    wedo=[
        dict(wide=True, prompt="Write the time.", svg=clock(6, 14, r=120), work=PAST, a="14 minutes past 6"),
        dict(wide=True, prompt="Write the time.", svg=clock(11, 47, r=120), work=TO, a="13 minutes to 12"),
        dict(prompt="Find the minutes to. 41 minutes past 1 is ___ minutes to 2.", svg=min_bar([(41, "41"), (19, "?")], whole="60"),
             work=fr("{B} minutes to 2"), a="19"),
        dict(wide=True, prompt="Draw the hands. Show the time.", svg=drawt("10:40"), work="", a="minute hand on 8; hour hand between 10 and 11"),
    ],
    youdo=[
        dict(wide=True, stars=1, prompt="Write the time.", svg=clock(2, 12, r=120), work=PAST, a="12 minutes past 2"),
        dict(wide=True, stars=1, prompt="Write the time.", svg=clock(7, 3, r=120), work=PAST, a="3 minutes past 7"),
        dict(wide=True, stars=1, prompt="Circle the time.", svg=clock(5, 28, r=120), work=mc(["28 minutes past 5", "28 minutes to 5", "32 minutes past 5"]),
             a="a) 28 minutes past 5"),
        dict(wide=True, stars=2, prompt="Write the time.", svg=clock(8, 56, r=120), work=TO, a="4 minutes to 9"),
        dict(wide=True, stars=2, prompt="Write the time.", svg=clock(3, 38, r=120), work=TO, a="22 minutes to 4"),
        dict(wide=True, stars=2, prompt="Draw the hands. Show the time.", svg=drawt("2:17"), work="", a="minute hand 2 marks past 3; hour hand just past 2"),
        dict(stars=3, wide=True, prompt="35 minutes past 10 is the same as 25 minutes to 11. Circle True or False.", svg=min_bar([(35, "35"), (25, "25")], whole="60"),
             work=TF, a="True. 35 + 25 = 60"),
        dict(stars=3, wide=True, prompt="Joud says: “It is 29 minutes to 2.” Explain why Joud is wrong.", svg=clock(2, 31, r=110),
             work=frs("The hour hand is going to {B}.", "It is 29 minutes to {B}."), a="3; 3"),
    ],
    exit=[
        dict(wide=True, prompt="Write the time.", svg=clock(6, 18, r=120), work=PAST, a="18 minutes past 6"),
        dict(wide=True, prompt="Write the time.", svg=clock(12, 54, r=120), work=TO, a="6 minutes to 1"),
    ],
)
L["student_intro"] = "In this lesson we will tell the time to the minute. We count the small marks."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a clock for box 2, a number line to 60 for box 3 and base ten for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 3 · Step 3 · Tell the time to the minute"
L["guide_url"] = "https://drive.google.com/file/d/1XX2FK6MGIGDFwoR5Ke7U7KU9jkv7-ZIa/view"
L["guide"] = guide(
    one="Read the time to the minute by finding the 5-minute number first, then counting on in ones: “It is ___ minutes past ___” or “___ minutes to ___”; minutes past + minutes to = 60.",
    dnm="on the “to” side count BACK to the 12, and name the next hour: 31 minutes past 2 is 29 minutes to 3, not to 2.",
    model="A clock with all 60 minute marks and the 5s around the outside; a part-whole bar of 60 (41 and 19).",
    avoid="Digital clocks (next step); bonds to 100 instead of 60.",
    strands=["multiply (fluency)", "time (last week)", "number bonds to 60 (last month)", "subtract 2-digit numbers (last term)"],
    checks=["Read quarter to.", "41 + 19 = 60.", "Count on in 1s."],
    gate="if telling the time to 5 minutes or bonds to 60 are not secure, practice them first.",
    vocab=[("minute", "each small mark on the clock is 1 minute"), ("past", "minutes after the hour"), ("to", "minutes before the next hour")],
    words=["“Each little mark is 1 minute.”", "“Which 5s number is just before the hand?”", "“Which hour is the hour hand going to?”"],
    routine="Which side? Find the 5s number before the hand. Count on (past) or back (to) in 1s. Name the hour.",
    route=["Show the 60 small marks around the edge.", "Find the 5s number just before the hand.", "Count on in 1s: 23 past.",
           "Left side: count back to 12 in 1s: 8 to.", "Past + to = 60: 41 past 1 is 19 to 2.", "Name the right hour; draw the hands."],
    ido_watch=["<b>Counts up on the to side:</b> “Count back to the 12.”", "<b>Uses 100:</b> “There are 60 minutes in an hour, not 100.”"],
    talk="Partner A sets a time. Partner B says it past and to, and checks they add to 60. Swap.",
    wedo_watch=["<b>Says 13 to 11:</b> “Which hour is next?”", "<b>Draws the minute hand on 4 for 40:</b> “Count in 5s to 40.”"],
    stuck="Cover all but the 5s number before the hand and the marks after it. Count with a finger.",
    indep="Check every student's first ★ problem within 2 minutes. Clocks with 60 marks at a station. Read each question aloud.",
    skip="Protect: past times to the minute. Leave True or False and Explain why until “to” times are secure.",
    exits=["18 past 6: finds 15 and counts on.", "6 to 1: counts back and names the next hour."],
    show="Show 2:31. “Joud says 29 minutes to 2. Who is right? Which hour is next?”",
    stems="“It is ___ minutes past ___.” “It is ___ minutes to ___.” “___ past and ___ to make 60.”",
    support="Geared teaching clocks with 60 marks, a number line from 0 to 60, part-whole bars.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: minute, past, to.",
                      point="There are 60 small marks because an hour is 60 minutes; the 5s numbers help us count fast, then the marks count the single minutes.",
                      ell="Trace the small marks: “1 minute, 1 minute”. Point right: “past”. Point left: “to”. Students echo.",
                      student="“It is 23 minutes past 1.” Rehearse: choral, partner, on your own.",
                      tier2="Students put a finger on the 5s number, then tap each small mark aloud.",
                      watch="Students who count each mark as 5. Response: “The small marks are 1 minute each.”")

attach(L, {
    "prereq": [
        N("In this problem we read quarter to.", "Minute hand on 9; the next hour is 4.", ["Minute hand on 9.", "Next hour: 4.", "Circle quarter to 4."],
          "Frame: “It is quarter to 4.”", "Use a clock.", "Circling quarter past 3. Response: “Which side is the minute hand on?”", tools=[CL("3:45")]),
        N("In this problem we find a bond to 60.", "41 + 19 = 60: count to 50 (9), then 10 more.", ["41 to 50: 9.", "50 to 60: 10.", "Write 19."],
          "Frame: “41 and 19 make 60.”", "Use a number line to 60.", "Writing 59 (bond to 100). Response: “To 60, not 100.”", tools=[{"k": "numberline", "from": 40, "to": 60}]),
        N("In this problem we count on in 1s.", "After 22 comes 23.", ["Say 20, 21, 22.", "Write 23."], "Choral count.",
          "Use a number line.", "Writing 25 (5s). Response: “Count in 1s.”", tools=[{"k": "numberline", "from": 15, "to": 30}]),
    ],
    "ido": [
        N("In this problem we count on past 5.", "The hand is just past 1, which is 5. 6, 7: 7 minutes past.", ["Find 5 (the 1).", "Count on: 6, 7.", "Hour: 1."],
          "Frame: “It is 7 minutes past 1.”", "Tap each small mark.", "Saying 35 past (7 × 5). Response: “The small marks are 1 each.”",
          say="“Each little mark is 1 minute.”", tools=[CL("1:07")]),
        N("In this problem we count on past 20.", "Count 5s to 20, then 21, 22, 23.", ["5s to the 4: 20.", "1s: 21, 22, 23.", "Hour: 4."],
          "Frame: “It is 23 minutes past 4.”", "Tap each small mark.", "Saying 4 minutes past (the number). Response: “The 4 is 20 minutes.”",
          say="“Which 5s number is just before the hand?”", tools=[CL("4:23")]),
        N("In this problem we count back to 12.", "From 52 to 60 is 8 minutes: 8 to 10.", ["Left side: to.", "Count back from 10 to 12: 8.", "Next hour: 10."],
          "Frame: “It is 8 minutes to 10.”", "Use a number line from 50 to 60.", "Saying 8 to 9. Response: “Which hour is next?”",
          say="“Which hour is the hour hand going to?”", tools=[CL("9:52")]),
    ],
    "wedo": [
        N("In this problem we read past.", "10, then 11, 12, 13, 14: 14 past 6.", ["5s to the 2: 10.", "1s to 14.", "Hour: 6."],
          "Partner taps the marks.", "Tap each mark.", "Saying 12 past. Response: “Count every mark.”", tools=[CL("6:14")]),
        N("In this problem we read to.", "60 − 47 = 13: 13 to 12.", ["Count back to 12: 13.", "Next hour: 12."], "Frame: “It is 13 minutes to 12.”",
          "Number line 45 to 60.", "Saying 13 to 11. Response: “Which hour is next?”", tools=[CL("11:47")]),
        N("In this problem past and to make 60.", "41 + 19 = 60, so 41 past 1 is 19 to 2.", ["The whole is 60.", "60 − 41 = 19.", "Write 19."],
          "Frame: “41 past is 19 to.”", "Use a part-whole bar.", "Writing 59. Response: “The whole is 60.”", tools=[{"k": "barmodel", "mode": "partwhole", "whole": 60, "parts": [41, "?"], "unit": "minutes", "answer": 19}]),
        N("In this problem we draw 10:40.", "40 minutes: count in 5s to 8. The hour hand is past 10, nearer 11.", ["Minute hand to 8.", "Hour hand past 10.", "Draw both."],
          "Frame: “The minute hand is on 8.”", "Set a clock first.", "Minute hand on 4. Response: “Count in 5s to 40.”", tools=[CL("10:40")]),
    ],
    "youdo": [
        N("In this problem we read past.", "10, 11, 12: 12 past 2.", ["5s to 10.", "1s: 11, 12.", "Hour: 2."], "Frame: “It is 12 minutes past 2.”",
          "Tap each mark.", "Saying 10 past. Response: “Count on the marks.”", tell="“5s first, then 1s.”", tools=[CL("2:12")]),
        N("In this problem we read past.", "1, 2, 3: 3 past 7.", ["Count 3 marks.", "Hour: 7."], "Frame: “It is 3 minutes past 7.”",
          "Tap each mark.", "Saying 15 past. Response: “Small marks are 1.”", tell="“Each small mark is 1 minute.”", tools=[CL("7:03")]),
        N("In this problem we choose the time.", "25, then 26, 27, 28: 28 past 5.", ["5s to 25.", "1s to 28.", "Circle a."], "Frame: “It is 28 minutes past 5.”",
          "Tap the marks.", "Circling b. Response: “Right side is past.”", tell="“Which side is the hand on?”", tools=[CL("5:28")]),
        N("In this problem we read to.", "56 to 60 is 4: 4 to 9.", ["Count back to 12: 4.", "Next hour: 9."], "Frame: “It is 4 minutes to 9.”",
          "Number line 55 to 60.", "Saying 4 to 8. Response: “Which hour is next?”", tell="“Count back to the 12.”", tools=[CL("8:56")]),
        N("In this problem we read to.", "60 − 38 = 22: 22 to 4.", ["Count back: 5s then 1s.", "Next hour: 4."], "Frame: “It is 22 minutes to 4.”",
          "Part-whole bar of 60.", "Saying 38 to 4. Response: “Count to the 12.”", tell="“Past and to make 60.”", tools=[CL("3:38")]),
        N("In this problem we draw 2:17.", "17 minutes: 15 is the 3, then 2 marks. The hour hand is just past 2.", ["Find 15 (the 3).", "2 more marks.", "Hour hand past 2."],
          "Frame: “The minute hand is 2 marks past the 3.”", "Set a clock first.", "Minute hand on 17 or 1. Response: “5s first, then 1s.”",
          tell="“Draw the long hand carefully.”", tools=[CL("2:17")]),
        N("In this problem we check past and to.", "35 + 25 = 60, so it is True.", ["Add 35 and 25.", "60: True."], "Frame: “35 and 25 make 60.”",
          "Part-whole bar.", "Circling False. Response: “Do they make 60?”", tell="“Check: do they make 60?”", reveals="Links past and to. Skip if overloaded.",
          tools=[{"k": "barmodel", "mode": "partwhole", "whole": 60, "parts": [35, 25], "unit": "minutes"}]),
        N("In this problem Joud is wrong.", "The hour hand is going to 3, so it is 29 minutes to 3.", ["Look at the hour hand.", "Next hour: 3.", "Write 3, 3."],
          "Frame: “It is 29 minutes to 3.”", "Show the clock.", "Writing 2. Response: “Which hour is next?”",
          tell="“Look at the hour hand.”", reveals="Names the next hour. Skip if overloaded.", tools=[CL("2:31")]),
    ],
    "exit": [
        N("In this problem we read past.", "15, then 16, 17, 18.", ["5s to 15.", "1s to 18."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 15 or 20. Note it.", reveals="Counts on in 1s.", tools=[CL("6:18")]),
        N("In this problem we read to.", "6 to 1.", ["Count back to 12.", "Next hour: 1."], "Read the question aloud.",
          "Read aloud.", "Writing 6 to 12. Note it.", reveals="Names the next hour.", tools=[CL("12:54")]),
    ],
})


# ---------------------------------------------------------------- 26 Nov: support cards, warm-up guides (def-only)
from lessons import _gd as _gd_s


class _Gs(str):
    pass


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _G(**kw):
    g = _Gs(_gd_s(**kw)); g.kw = kw
    return g


def _add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide")
            kw = dict(getattr(g, "kw", None) or {})
            if kw:
                kw["support"] = s
                p["guide"] = _G(**kw)
            else:                                   # an older note string: add the card after it
                assert g, (L["id"], sec, "no guide")
                p["guide"] = str(g) + _gd_s(support=s)


def _past(h, m, extra=None):
    """support card: read m minutes past h."""
    f = m // 5 * 5
    return _S([f"Set a geared clock to {h}:{m:02d}.", f"Move a finger around from the 12 in 5s to {f}." if f else "Start at the 12.",
               f"Then tap each small mark in 1s to {m}." if m % 5 else "The hand is on the number."],
              [f"Draw a number line 0 to 60 (the clock edge opened out).", f"Jump in 5s to {f}, then in 1s to {m}." if f else f"Jump in 1s to {m}."],
              f"“Each small mark is 1 minute. It is {m} minutes past {h}.”", [CL(f"{h}:{m:02d}"), {"k": "numberline", "from": 0, "to": 60, "step": 5, "marks": [m]}], extra)


def _to(h, m, extra=None):
    """support card: read 60 − m minutes to the next hour."""
    n = 60 - m
    nh = h % 12 + 1
    return _S([f"Set a geared clock to {h}:{m:02d}.", f"Move a finger from the minute hand back to the 12, tapping each mark: {n}.", f"The hour hand is going to {nh}."],
              [f"Draw a bar of 60 split into {m} and ?.", f"60 − {m} = {n}."],
              f"“On the left side we count to the next hour: {n} minutes to {nh}.”",
              [CL(f"{h}:{m:02d}"), {"k": "barmodel", "mode": "partwhole", "whole": 60, "parts": [m, "?"], "unit": "minutes", "answer": n}], extra)


L["warm4_guides"] = [
    _G(intro="In this box we multiply 7 by 5.", steps=["7 groups of 5.", "Count in 5s 7 times: 5 ... 35.", "Write 35."],
       point="7 × 5 is 7 groups of 5, so we count in 5s 7 times.", ell="Frame: “7 groups of 5 is ___.”", tier2="Hands of 5 fingers.",
       watch="Writing 12 (adds). Response: “× means groups of.”", tools=[{"k": "array", "rows": 7, "cols": 5}],
       support=_S(["Put 5 counters on each of 7 plates.", "Count in 5s: 35."], ["Draw 7 rows of 5 dots.", "Count in 5s."], "“7 groups of 5 is 35.”",
                  [{"k": "equalgroups", "groups": 7, "each": 5, "total": 35}])),
    _G(intro="In this box we read the clock.", steps=["The minute hand is on 4.", "Count in 5s to the 4: 20.", "It is 20 minutes past 8."],
       point="Each number on the clock is 5 minutes more, so the 4 is 20 minutes.", ell="Frame: “It is ___ minutes past 8.”", tier2="A real clock.",
       watch="Writing 4. Response: “Count in 5s to the 4.”", tools=[CL("8:20")],
       support=_S(["Set a clock to 8:20.", "Count in 5s from 12 to the 4: 20."], ["Write 5, 10, 15, 20 by the numbers on a clock drawing."], "“The 4 means 20 minutes.”", [CL("8:20")])),
    _G(intro="In this box we make 60.", steps=["4 + 2 = 6.", "So 40 + 20 = 60.", "Write 20."],
       point="4 tens and 2 tens make 6 tens: 60.", ell="Frame: “40 + ___ = 60.”", tier2="Rods.",
       watch="Writing 2. Response: “2 tens: 20.”", tools=[{"k": "barmodel", "mode": "partwhole", "whole": 60, "parts": [40, "?"]}],
       support=_S(["Lay 6 rods: 60.", "Cover 4 rods: 40.", "2 rods are left: 20."], ["Draw a bar of 60 split into 40 and ?."], "“4 tens and 2 tens make 6 tens.”",
                  [{"k": "bundles", "tens": 6, "ones": 0}])),
    _G(intro="In this box we subtract 14 from 52.", steps=["Take 10: 42.", "Take 2: 40.", "Take 2 more: 38."],
       point="We take 14 as 10 and 4, and stop at 40 to cross the ten.", ell="Frame: “52 − 14 = ___.”", tier2="Rods and cubes; swap a rod for 10 cubes.",
       watch="Writing 42 (2 − 4 turned around). Response: “Swap a ten for 10 ones.”", tools=[{"k": "column", "op": "-", "a": 52, "b": 14}],
       support=_S(["Show 52: 5 rods, 2 cubes.", "Take 1 rod: 42.", "Swap a rod for 10 cubes. Take 4 cubes: 38."], ["Draw a line 38 to 52.", "Jump −10, −2, −2."], "“Swap 1 ten for 10 ones to take 4.”",
                  [{"k": "bundles", "tens": 5, "ones": 2}, {"k": "numberline", "from": 35, "to": 55, "step": 1, "jumps": [[52, 42, "−10"], [42, 40, "−2"], [40, 38, "−2"]]}])),
]

_add_support(L, {
    "prereq": [_S(["Set a clock to 3:45.", "The minute hand is on the 9: on the left side.", "The hour hand is near 4: quarter to 4."], ["Shade the last quarter of a clock drawing: 9 to 12."],
                  "“A quarter more turn makes 4 o’clock.”", [CL("3:45")]),
               _S(["Lay 4 rods and 1 cube: 41.", "Add 9 cubes: 50 (swap for a rod).", "Add 1 rod: 60. You added 19."], ["Draw a line 41 to 60.", "Jump +9 to 50, +10 to 60."],
                  "“41 and 19 make 60.”", [{"k": "numberline", "from": 40, "to": 60, "step": 1, "jumps": [[41, 50, "+9"], [50, 60, "+10"]]}]),
               _S(["Count cubes into a line: 20, 21, 22, 23."], ["Draw a line 20 to 25. Jump 1."], "“1 more each time.”", [{"k": "numberline", "from": 15, "to": 30, "step": 1}])],
    "ido": [_past(1, 7), _past(4, 23), _to(9, 52)],
    "wedo": [_past(6, 14), _to(11, 47),
             _S(["Use a geared clock at 1:41.", "Count the marks from the hand to the 12: 19.", "41 and 19 make 60."], ["Draw a bar of 60: 41 and ?.", "60 − 41 = 19."],
                "“Past and to make 60 minutes.”", [CL("1:41"), {"k": "barmodel", "mode": "partwhole", "whole": 60, "parts": [41, "?"], "unit": "minutes", "answer": 19}]),
             _S(["Set a geared clock to 10:00.", "Turn the minute hand to the 8: 40 minutes.", "See the hour hand move past 10."], ["Draw the long hand to the 8.", "Draw the short hand between 10 and 11."],
                "“40 minutes: the 8. The hour hand moves too.”", [CL("10:40")])],
    "youdo": [_past(2, 12), _past(7, 3), _past(5, 28, "The hand is on the right side, so it is past."), _to(8, 56), _to(3, 38),
              _S(["Set a geared clock to 2:00.", "Turn the minute hand to the 3 (15), then 2 marks: 17.", "See the hour hand just past 2."], ["Draw the long hand 2 marks past the 3.", "Draw the short hand just past 2."],
                 "“15 and 2 more is 17.”", [CL("2:17")]),
              _S(["Set a clock to 10:35.", "Count the marks to the 12: 25.", "35 and 25 make 60: True."], ["Draw a bar of 60: 35 and 25."], "“Past and to make 60.”",
                 [CL("10:35"), {"k": "barmodel", "mode": "partwhole", "whole": 60, "parts": [35, 25], "unit": "minutes"}]),
              _to(2, 31, "Joud named the hour just passed. The hour hand is going to 3.")],
    "exit": [_past(6, 18), _to(12, 54)],
})

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Time to the nearest minute is Grade 3 (3.MD.A.1); Grade 2 tells time to 5 minutes (2.MD.C.7)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 × 5 with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 (the number cards): 35', tool={'k': 'array', 'rows': 7, 'cols': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'clock', 'time': '8:20', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show the missing number with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 60, 'parts': [40, '?']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 52 − 14 with your number cards.', choices=[37, 38, 39], answer=38, correct_when='Shows 38 (the number cards): 38'),
    ],
    "prereq": [
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['20 to 4', 'quarter to 4', '10 to 4'], answer='quarter to 4', correct_when='Points to or taps quarter to 4: quarter to 4', tool={'k': 'clock', 'time': '3:45', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show the missing number with your number cards.', choices=[18, 19, 20], answer=19, correct_when='Shows 19 (the number cards): 19', tool={'k': 'numberline', 'from': 40, 'to': 60}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[22, 23, 24], answer=23, correct_when='Shows 23 (the number cards): 23', tool={'k': 'numberline', 'from': 15, 'to': 30}),
    ],
    "ido": [
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['6 past 1', '7 past 1', '8 past 1'], answer='7 past 1', correct_when='Points to or taps 7 past 1: 7 minutes past 1', tool={'k': 'clock', 'time': '1:07', 'digital': False, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['22 past 4', '23 past 4', '24 past 4'], answer='23 past 4', correct_when='Points to or taps 23 past 4: 23 minutes past 4', tool={'k': 'clock', 'time': '4:23', 'digital': False, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['9 to 10', '8 to 10', '7 to 10'], answer='8 to 10', correct_when='Points to or taps 8 to 10: 8 minutes to 10', tool={'k': 'clock', 'time': '9:52', 'digital': False, 'hands': True}),
    ],
    "wedo": [
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['13 past 6', '14 past 6', 'quarter past 6'], answer='14 past 6', correct_when='Points to or taps 14 past 6: 14 minutes past 6', tool={'k': 'clock', 'time': '6:14', 'digital': False, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['14 to 12', '13 to 12', '12 to 12'], answer='13 to 12', correct_when='Points to or taps 13 to 12: 13 minutes to 12', tool={'k': 'clock', 'time': '11:47', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[18, 19, 20], answer=19, correct_when='Shows 19 (the number cards): 19', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 60, 'parts': [41, '?'], 'unit': 'minutes', 'answer': 19}),
        dict(mode='build', prompt='Use the clock to show the time.', correct_when='Builds it: minute hand on 8; hour hand between 10 and 11', tool={'k': 'clock', 'time': '10:40', 'digital': False, 'hands': True}),
    ],
    "youdo": [
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['11 past 2', '12 past 2', '13 past 2'], answer='12 past 2', correct_when='Points to or taps 12 past 2: 12 minutes past 2', tool={'k': 'clock', 'time': '2:12', 'digital': False, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['2 past 7', '3 past 7', '4 past 7'], answer='3 past 7', correct_when='Points to or taps 3 past 7: 3 minutes past 7', tool={'k': 'clock', 'time': '7:03', 'digital': False, 'hands': True}),
        dict(mode='point', prompt='Point to the time.', correct_when='Points to a) 28 minutes past 5', tool={'k': 'clock', 'time': '5:28', 'digital': False, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['5 to 9', '4 to 9', '3 to 9'], answer='4 to 9', correct_when='Points to or taps 4 to 9: 4 minutes to 9', tool={'k': 'clock', 'time': '8:56', 'digital': False, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['23 to 4', '22 to 4', '21 to 4'], answer='22 to 4', correct_when='Points to or taps 22 to 4: 22 minutes to 4', tool={'k': 'clock', 'time': '3:38', 'digital': False, 'hands': True}),
        dict(mode='build', prompt='Use the clock to show the time.', correct_when='Builds it: minute hand 2 marks past 3; hour hand just past 2', tool={'k': 'clock', 'time': '2:17', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. 35 + 25 = 60', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 60, 'parts': [35, 25], 'unit': 'minutes'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 and ___.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says them (or holds up the number cards): 3; 3', tool={'k': 'clock', 'time': '2:31', 'digital': False, 'hands': True}),
    ],
    "exit": [
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['17 past 6', '18 past 6', '19 past 6'], answer='18 past 6', correct_when='Points to or taps 18 past 6: 18 minutes past 6', tool={'k': 'clock', 'time': '6:18', 'digital': False, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['7 to 1', '6 to 1', '5 to 1'], answer='6 to 1', correct_when='Points to or taps 6 to 1: 6 minutes to 1', tool={'k': 'clock', 'time': '12:54', 'digital': False, 'hands': True}),
    ],
})

# g2-sheet-pictures (5 Dec): every clock face at least 4.5 cm across on paper, also in a picture of 2 or 4 clocks (defs/_pic_size.py).
from defs._pic_size import clock_faces_on_paper as _faces  # noqa: E402
_faces(L, 45, which=[('ido', 2), ('youdo', 4)])
