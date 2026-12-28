"""Grade 1 · Tell time to the next hour (support block).
Sources: WRM Y2 Summer Block 2 (Time) Step 4 "Tell the time to the hour" teaching slides, worksheet, answers and its
Guide D teaching guide (Curriculum Hub). In WRM this step is the "to" times: after half past we count the minutes
left TO the next hour (25, 20, quarter, 10, 5 to). The right side of the clock is "past", the left side is "to"; the
hour hand is just before the hour we say. 5-minute times only; no times to 1 minute. Also practiced (CCSS test format,
1.MD.B.3): read and draw o'clock and half past. Pictures are our own: clocks with the past and to halves shaded,
blank clocks to draw hands on. Test formats: multiple choice, true or false, draw the hands, "Explain why". Year build
yb46 (24 Nov)."""
from defs._yb46 import (N, attach, finish_warm, guide, gd, wq, Wm, calc, fr, frs, big, choices, TF, mc, clock, labeled,
                        dclock, svg, W)
from defs._k_w09 import trk

TO = fr("{B} minutes to {B}")
CL = lambda t: {"k": "clock", "time": t, "digital": False, "hands": True}


WARM4 = [
    calc("10 − 4 =", "6", "Subtract within 10", "fluency"),
    Wm(wq("What time is it?", clock(7, 30, r=100), "half past {B}"), "half past 7", "What time does the clock show?", "Time", "last week"),
    Wm(wq("Count back in 5s.", trk([60, 55, 50, None], cell=64, h=60, fs=30)), "45", "Count back in 5s: 60, 55, 50, ___", "Counting", "last month"),
    Wm(wq("Draw the hands. Show half past 4.", clock(None, r=100, write=True)), "minute hand on 6, hour hand between 4 and 5",
       "Draw the hands to show half past 4.", "Time", "last term"),
]

L = dict(
    id="G1_Tell_time_to_the_hour", warm_h=30, check_h=46,
    tools=["clock", "numberline", "hundred"],
    grade="Grade 1",
    title="Tell time to the next hour",
    ican="I can tell the time when it is minutes to the next hour.",
    ccss="1.MD.B.3, 2.MD.C.7 (readiness)",
    wrm="WRM Year 2 · Summer Block 2 · Step 4",
    prereq=[
        dict(q=wq("What time is it?", clock(2, 20, r=100), "{B} minutes past 2"), a="20", slide="What time is it? ___ minutes past 2"),
        dict(q=wq("Quarter to: where is the minute hand? Circle it.", None, None) + choices(["3", "6", "9"]), a="9",
             slide="At quarter to, where is the minute hand?"),
        dict(q=wq("Count back in 5s.", trk([20, 15, 10, None], cell=64, h=60, fs=30)), a="5", slide="Count back in 5s: 20, 15, 10, ___"),
    ],
    intro=dict(
        vocab=[("minute hand", "the long hand on a clock"), ("hour hand", "the short hand on a clock"), ("quarter to", "15 minutes before the hour")],
        svg=clock(6, 40, r=120, sides=True),
        rule="After half past, count the minutes left to the next hour. Say “___ minutes to ___”.",
        stem="The minute hand is on ___. It is ___ minutes to ___.",
    ),
    ido=[
        dict(prompt="Write the time.", svg=clock(6, 40, r=110, sides=True), work=TO, a="20 minutes to 7",
             notes="The minute hand is on the left: “to”. Count back in 5s from 12 to 8: 5, 10, 15, 20. The hour hand is nearly at 7. 20 minutes to 7."),
        dict(prompt="Write the time.", svg=clock(4, 50, r=110, sides=True), work=TO, a="10 minutes to 5",
             notes="Count back from 12 to 10: 5, 10. The hour hand is just before 5. 10 minutes to 5."),
        dict(prompt="Draw the hands. Show quarter to 3.", svg=clock(None, r=120, write=True), work="",
             a="minute hand on 9; hour hand just before 3",
             notes="Quarter to: the minute hand is on 9, 15 minutes before 12. The hour hand is nearly at 3, just before it."),
    ],
    wedo=[
        dict(prompt="Write the time.", svg=clock(8, 35, r=110, sides=True), work=TO, a="25 minutes to 9"),
        dict(prompt="Write the time.", svg=clock(10, 55, r=110), work=TO, a="5 minutes to 11"),
        dict(prompt="Circle the time.", svg=clock(1, 45, r=110), work=mc(["quarter past 1", "quarter to 1", "quarter to 2"]), a="c) quarter to 2"),
        dict(prompt="Luay says: “It is 20 minutes to 5.” Circle True or False.", svg=clock(5, 40, r=110), work=TF + TO,
             a="False. 20 minutes to 6."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the time.", svg=clock(3, 50, r=110, sides=True), work=TO, a="10 minutes to 4"),
        dict(stars=1, prompt="Write the time.", svg=clock(11, 45, r=110, sides=True), work=fr("quarter to {B}"), a="12"),
        dict(stars=1, prompt="Draw the hands. Show 7 o'clock.", svg=clock(None, r=120, write=True), work="",
             a="minute hand on 12; hour hand on 7"),
        dict(stars=2, prompt="Write the time.", svg=clock(9, 40, r=110), work=TO, a="20 minutes to 10"),
        dict(stars=2, prompt="Write the time.", svg=clock(2, 35, r=110), work=TO, a="25 minutes to 3"),
        dict(stars=2, prompt="Draw the hands. Show 10 minutes to 6.", svg=clock(None, r=120, write=True), work="",
             a="minute hand on 10; hour hand just before 6"),
        dict(stars=3, wide=True, prompt="Circle all the clocks that show a time “to” the hour.",
             svg=labeled([clock(5, 10, r=90), clock(5, 40, r=90), clock(8, 55, r=90), clock(8, 25, r=90)], gap=24),
             work=choices(["A", "B", "C", "D"]), a="B and C"),
        dict(stars=3, wide=True, prompt="Rania says: “The minute hand is on 7, so it is 35 minutes to 4.” Explain why Rania is wrong.",
             svg=clock(3, 35, r=100), work=frs("It is {B} minutes to 4.", "Count back from 12 to 7 in 5s."), a="25"),
    ],
    exit=[
        dict(wide=True, prompt="Write the time.", svg=clock(7, 50, r=110), work=TO, a="10 minutes to 8"),
        dict(wide=True, prompt="Draw the hands. Show quarter to 5.", svg=clock(None, r=120, write=True), work="",
             a="minute hand on 9; hour hand just before 5"),
    ],
)
L["student_intro"] = "In this lesson we will tell the time to the next hour. We count the minutes left to the hour."
finish_warm(L, WARM4, "Give cubes for box 1, a clock for box 2, a number line for box 3 and a clock to copy for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 2 · Step 4 · Tell the time to the hour"
L["guide_url"] = "https://drive.google.com/file/d/1KW5V0nXD6mc6ZAqxU8FmfhlOn1zXjEoz/view"
L["guide"] = guide(
    one="After half past we count the minutes left until the next hour and say “___ minutes to ___”; the hour hand is just before the hour we say.",
    dnm="say the NEXT hour: at 20 minutes to 7 the hour hand is between 6 and 7, nearly at 7. Never say “35 past”; never “half to”.",
    model="A whole clock face with the right half (past) and the left half (to) shaded; the hour hand nearly at the next number.",
    avoid="Times to 1 minute (later); “half to”; digital times (G2).",
    strands=["subtract within 10 (fluency)", "half past (last week)", "counting back in 5s (last month)", "drawing half past (last term)"],
    checks=["Read 20 minutes past.", "Quarter past or quarter to.", "Count back in 5s."],
    gate="if “past” times are not secure, recap minutes past the hour on the right side before any “to” times.",
    vocab=[("minute hand", "the long hand on a clock"), ("hour hand", "the short hand on a clock"), ("quarter to", "15 minutes before the hour")],
    words=["“When do we start saying “to”?”", "“How many minutes are left to the 12?”", "“Which hour is next?”"],
    routine="Which side? Left: to. Count back in 5s to 12. Name the next hour. Say: “___ minutes to ___.”",
    route=["Recap past times; count in 5s.", "Right side is past; left side is to.", "After half past, count the minutes to the next hour.",
           "The hour hand is just before the next number.", "Read: side, minutes, next hour.", "Quarter to: the minute hand on 9. Draw the hands."],
    ido_watch=["<b>Says 40 minutes past 6:</b> “It is on the left. Count back to 12: how many minutes to 7?”",
               "<b>Says 20 to 6:</b> “Which hour is the hour hand going to next?”"],
    talk="Partner A sets a “to” time on a clock. Partner B says “___ minutes to ___”. Swap.",
    wedo_watch=["<b>Agrees with Luay:</b> “Look at the hour hand. Which number is it nearly at?”", "<b>Says quarter to 1:</b> “Is the hour hand going to 1 or 2?”"],
    stuck="Shade the left half of a paper clock. Count back from 12 in 5s with a finger, then point to the next hour.",
    indep="Check every student's first ★ problem within 2 minutes. Teaching clocks at a station. Read each question aloud.",
    skip="Protect: 10 to, 20 to, quarter to. Leave “circle all” and Explain why until the next hour is secure.",
    exits=["10 minutes to 8: counts back and names the next hour.", "Quarter to 5: draws the hour hand just before 5."],
    show="Show 20 minutes to 6 and a clock at 5:40. “Luay says 20 to 5. Who is right?”",
    stems="“It is ___ minutes to ___.” “The minute hand is on ___.” “The hour hand is nearly at ___.”",
    support="Teaching clocks, a paper clock with the past and to halves shaded, a number line from 0 to 60.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: minute hand, hour hand, quarter to.",
                      point="After half past, the next hour is closer, so we count the minutes left TO it; the hour hand is nearly at that number.",
                      ell="Point to each half: “past”, “to”. Students echo with a hand on each side. Hold up 15 fingers: “quarter to”.",
                      student="“It is quarter to 3.” Rehearse: choral, partner, on your own.",
                      tier2="Students move the minute hand back from 12 in 5s and say the minutes left.",
                      watch="Students who say the hour the hand has passed. Response: “Which hour is next?”")

attach(L, {
    "prereq": [
        N("In this problem we read past.", "The minute hand is on 4: 20 minutes past.", ["Count in 5s to 4.", "Write 20."], "Frame: “It is 20 minutes past 2.”",
          "Use a teaching clock.", "Writing 4. Response: “Count in 5s.”", tools=[CL("2:20")]),
        N("In this problem we find quarter to.", "Quarter to is 15 minutes before 12: the minute hand is on 9.", ["Count back 15 from 12.", "Circle 9."],
          "Frame: “At quarter to, the minute hand is on 9.”", "Use a clock.", "Circling 3. Response: “3 is quarter past.”", tools=[CL("7:45")]),
        N("In this problem we count back in 5s.", "We count back to find minutes to the hour.", ["Say 20, 15, 10.", "Write 5."], "Choral count.",
          "Use a number line.", "Writing 9. Response: “Jump back 5.”", tools=[{"k": "numberline", "from": 0, "to": 20, "step": 5, "jumps": [[20, 15, "−5"], [15, 10, "−5"], [10, 5, "−5"]]}]),
    ],
    "ido": [
        N("In this problem we read a “to” time.", "The minute hand is on the left. 20 minutes are left to 7.", ["Left side: to.", "Count back from 12: 5, 10, 15, 20.", "Next hour: 7."],
          "Frame: “It is 20 minutes to 7.”", "Shade the left half of a paper clock.", "Saying 40 past 6. Response: “Count to the 12.”",
          say="“When do we start saying “to”?”", tools=[CL("6:40")]),
        N("In this problem we read 10 to.", "From 10 to 12 is 10 minutes. The hour hand is just before 5.", ["Count back: 5, 10.", "Next hour: 5.", "Write 10 to 5."],
          "Frame: “It is 10 minutes to 5.”", "Use a clock.", "Saying 10 to 4. Response: “Which hour is next?”", say="“Which hour is next?”", tools=[CL("4:50")]),
        N("In this problem we draw quarter to.", "Quarter to: the minute hand on 9. The hour hand is just before 3.", ["Draw the long hand to 9.", "Draw the short hand just before 3."],
          "Frame: “The minute hand is on 9.”", "Set a teaching clock first.", "Hour hand on 3. Response: “It is not 3 yet. Just before.”", tools=[CL("2:45")]),
    ],
    "wedo": [
        N("In this problem we read 25 to.", "From 7 back to 12 is 25 minutes. Next hour: 9.", ["Count back: 5, 10, 15, 20, 25.", "Next hour: 9."],
          "Partner counts back aloud.", "Shade the left half.", "Saying 35 past 8. Response: “Count to the 12.”", tools=[CL("8:35")]),
        N("In this problem we read 5 to.", "1 jump back to 12: 5 minutes to 11.", ["Count back: 5.", "Next hour: 11."], "Frame: “It is 5 minutes to 11.”",
          "Use a clock.", "Saying 5 to 10. Response: “Which hour is next?”", tools=[CL("10:55")]),
        N("In this problem we choose quarter to.", "The minute hand is on 9; the next hour is 2.", ["Minute hand on 9: quarter to.", "Next hour: 2.", "Circle c."],
          "Frame: “It is quarter to 2.”", "Use a clock.", "Circling quarter to 1. Response: “Is the hour hand going to 2?”", tools=[CL("1:45")]),
        N("In this problem we check Luay.", "The hour hand is nearly at 6, so it is 20 minutes to 6.", ["Count back: 20.", "Next hour: 6.", "Circle False."],
          "Frame: “False. It is 20 minutes to 6.”", "Use a clock.", "Agreeing with Luay. Response: “Look at the hour hand.”", tools=[CL("5:40")]),
    ],
    "youdo": [
        N("In this problem we read 10 to.", "10 minutes to 4.", ["Count back: 5, 10.", "Next hour: 4."], "Frame: “It is 10 minutes to 4.”",
          "Shade the left half.", "Saying 10 to 3. Response: “Which hour is next?”", tell="“Count back to 12. Then find the next hour.”", tools=[CL("3:50")]),
        N("In this problem we read quarter to.", "Minute hand on 9; next hour 12.", ["Minute hand on 9.", "Next hour: 12."], "Frame: “It is quarter to 12.”",
          "Use a clock.", "Writing 11. Response: “Which hour is next?”", tell="“On 9 means quarter to.”", tools=[CL("11:45")]),
        N("In this problem we draw o'clock.", "7 o'clock: the minute hand on 12, the hour hand on 7.", ["Long hand to 12.", "Short hand to 7."],
          "Frame: “The hour hand is on 7.”", "Set a clock first.", "Hands swapped. Response: “The long hand is the minute hand.”",
          tell="“Long hand: minutes. Short hand: hours.”", tools=[CL("7:00")]),
        N("In this problem we read 20 to.", "From 8 to 12 is 20 minutes. Next hour 10.", ["Count back: 20.", "Next hour: 10."], "Frame: “It is 20 minutes to 10.”",
          "Use a clock.", "Saying 40 past 9. Response: “Count to the 12.”", tell="“Left side: say “to”.”", tools=[CL("9:40")]),
        N("In this problem we read 25 to.", "From 7 to 12 is 25 minutes. Next hour 3.", ["Count back: 25.", "Next hour: 3."], "Frame: “It is 25 minutes to 3.”",
          "Use a clock.", "Saying 25 to 2. Response: “Which hour is next?”", tell="“Count back in 5s.”", tools=[CL("2:35")]),
        N("In this problem we draw 10 to.", "10 minutes to 6: minute hand on 10, hour hand just before 6.", ["Long hand to 10.", "Short hand just before 6."],
          "Frame: “The minute hand is on 10.”", "Set a clock first.", "Minute hand on 2. Response: “10 to is on the left side.”",
          tell="“To times are on the left.”", tools=[CL("5:50")]),
        N("In this problem we find all the “to” times.", "B and C have the minute hand on the left side.", ["Look at each minute hand.", "Left side: to.", "Circle B and C."],
          "Frame: “The minute hand is on the left.”", "Shade the left half of a paper clock.", "Circling A. Response: “Is 2 on the left?”",
          tell="“There can be more than 1 answer.”", reveals="Knows past and to sides. Skip if overloaded.", tools=[CL("5:40")]),
        N("In this problem Rania is wrong.", "From 7 back to 12 is 25 minutes, so 25 minutes to 4.", ["Count back from 12 to 7.", "Write 25."],
          "Frame: “It is 25 minutes to 4.”", "Count back on a real clock.", "Writing 35. Response: “Count to the 12, not from it.”",
          tell="“Count back to the 12.”", reveals="Explains “to”. Skip if overloaded.", tools=[CL("3:35")]),
    ],
    "exit": [
        N("In this problem we read 10 to.", "10 minutes to 8.", ["Count back.", "Next hour."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 10 to 7. Note it.", reveals="Names the next hour."),
        N("In this problem we draw quarter to.", "Minute hand on 9, hour hand just before 5.", ["Minute hand to 9.", "Hour hand before 5."], "Read the question aloud.",
          "Read aloud.", "Hour hand on 5. Note it.", reveals="Draws a “to” time."),
    ],
})


# ---------- 26 Nov additions (qw2 part05): support cards, warm4_guides, tools pre-loaded ----------
from lessons import _gd as _gd26


def _s(c, v, say, tools, ideas=None):
    d = dict(concrete=c, visual=v, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add(sec, sups):
    assert len(sups) == len(L[sec]), (sec, len(sups), len(L[sec]))
    for p, s in zip(L[sec], sups): p["guide"] = p.get("guide", "") + _gd26(support=s)


def NLb(left):
    """minutes left to the hour: count back in 5s from 60."""
    return {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "jumps": [[60 - i, 55 - i, ""] for i in range(0, left, 5)], "marks": [60 - left]}


def _to(h, m, draw=False):
    left = 60 - m; n = m // 5; nxt = h % 12 + 1
    name = "quarter" if left == 15 else f"{left} minutes"
    c = [f"Shade the left half of a paper clock: the “to” side.", f"Put the long hand on {n}." if draw else f"Find the long hand: on {n}.",
         f"Count back in 5s from {n} to 12: {left} minutes.", f"Put the short hand just before {nxt}." if draw else f"The short hand is nearly at {nxt}."]
    return _s(c, [f"Draw a number line 0 to 60 in 5s.", f"Start at 60. Jump back to {m}: {left // 5} jumps of 5.", f"{left} minutes are left to the hour."],
              f"“After half past we count the minutes left to the next hour. It is {name} to {nxt}.”", [CL(f"{h}:{m:02d}"), NLb(left)],
              "Students stand at 12 on a floor clock and walk back in 5s.")


_add("prereq", [
    _s(["Set a clock to 2 o’clock.", "Turn the long hand to 4, counting 5, 10, 15, 20.", "The short hand moves just past 2."], ["Draw a number line 0 to 60 in 5s.", "Jump 4 times: 20."], "“Each number is 5 minutes. On 4 is 20 minutes past.”", [CL("2:20")]),
    _s(["Set a clock to 7 o’clock.", "Turn the long hand back a quarter of the way: to 9.", "15 minutes are left to 8."], ["Shade 9 to 12 on a clock: a quarter."], "“Quarter to: a quarter of the hour is left. The long hand is on 9.”", [CL("7:45"), NLb(15)]),
    _s(["Make 4 towers of 5 cubes: 20.", "Take 1 tower away each time: 15, 10, 5."], ["Draw a number line 0 to 20 in 5s.", "Jump back 5 each time."], "“Counting back in 5s takes 5 away each time.”", [{"k": "numberline", "from": 0, "to": 20, "step": 5, "jumps": [[20, 15, "−5"], [15, 10, "−5"], [10, 5, "−5"]]}]),
])
_add("ido", [_to(6, 40), _to(4, 50), _to(2, 45, True)])
_add("wedo", [_to(8, 35), _to(10, 55), _to(1, 45),
              _s(["Set a clock to 5:40.", "Count back to 12: 20 minutes.", "Look at the short hand: nearly at 6, not 5."], ["Draw a number line from 5 o’clock to 6 o’clock.", "Mark 40 minutes: nearer to 6."], "“The hour hand is going to 6. So it is 20 minutes to 6.”", [CL("5:40"), NLb(20)])])
_add("youdo", [_to(3, 50), _to(11, 45), _s(["Set a clock to 7 o’clock.", "Long hand on 12, short hand on 7."], ["Draw a clock. Long hand up to 12, short hand to 7."], "“At o’clock the minute hand is on 12.”", [CL("7:00")]),
               _to(9, 40), _to(2, 35), _to(5, 50, True),
               _s(["Shade the left half of a paper clock.", "Set each time on a clock: 5:10, 5:40, 8:55, 8:25.", "Is the long hand on the shaded half? Then it is a “to” time."], ["Draw a line from 12 to 6 on each clock.", "Circle clocks with the long hand on the left."], "“Left side: to. Right side: past.”", [CL("5:40"), CL("8:55")]),
               _to(3, 35)])
_add("exit", [_to(7, 50), _to(4, 45, True)])
for p, t in zip(L["exit"], [[CL("7:50"), NLb(10)], [CL("4:45"), NLb(15)]]):
    p["guide"] = _gd26(tools=t) + p["guide"]

L["warm4_guides"] = [
    _gd26(intro="In this box we take 4 from 10.", steps=["Show 10 on a ten frame.", "Take away 4.", "Count what is left: 6."], point="10 is 6 and 4, so 10 take away 4 leaves 6.",
          ell="Frame: “10 take away 4 is ___.”", tier2="10 cubes.", watch="Writing 14. Response: “Take away makes fewer.”",
          tools=[{"k": "tenframe", "count": 10}], support=_s(["Put 10 counters on a ten frame.", "Take 4 away.", "Count what is left: 6."], ["Draw a ten frame. Cross out 4."], "“10 is 6 and 4. Take the 4 away: 6.”", [{"k": "tenframe", "count": 10}, {"k": "partwhole", "whole": 10, "parts": [4, "?"]}])),
    _gd26(intro="In this box we read half past.", steps=["Long hand on 6: half past.", "Short hand between 7 and 8.", "Write 7."], point="Half past: the long hand has gone half way around; the short hand is half way to the next hour.",
          ell="Frame: “It is half past ___.”", tier2="A student clock set to the time.", watch="Writing 8. Response: “It is past 7, not 8 yet.”",
          tools=[CL("7:30")], support=_s(["Set a clock to 7 o’clock.", "Turn the long hand half way around, to 6.", "The short hand moves half way to 8."], ["Shade half a clock face, 12 to 6."], "“Half way around is half past 7.”", [CL("7:30")])),
    _gd26(intro="In this box we count back in 5s.", steps=["Say 60, 55, 50.", "Take 5 more away.", "Write 45."], point="Counting back in 5s takes 5 away each time.",
          ell="Frame: “After 50 comes ___.”", tier2="Number line in 5s.", watch="Writing 49. Response: “Jump back 5, not 1.”",
          tools=[{"k": "numberline", "from": 40, "to": 60, "step": 5, "jumps": [[60, 55, "−5"], [55, 50, "−5"], [50, 45, "−5"]]}],
          support=_s(["Make 12 towers of 5 cubes: 60.", "Take 1 tower away each time: 55, 50, 45."], ["Draw a number line 40 to 60 in 5s.", "Jump back 5 each time."], "“Each jump back takes 5 away.”", [{"k": "hundred", "multiples": 5, "window": [41, 60]}])),
    _gd26(intro="In this box we draw half past 4.", steps=["Long hand to 6.", "Short hand between 4 and 5."], point="Half past: the long hand is half way around, so the short hand is half way from 4 to 5.",
          ell="Frame: “The long hand is on 6.”", tier2="Set a student clock first.", watch="Short hand on 4. Response: “Half the hour has gone: half way to 5.”",
          tools=[CL("4:30")], support=_s(["Set a clock to 4 o’clock.", "Turn the long hand to 6.", "Copy where the short hand is: between 4 and 5."], ["Shade half a clock face, 12 to 6."], "“Half past 4: half way from 4 to 5.”", [CL("4:30")])),
]

for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Minutes to the hour (20 minutes to 7) is Grade 2 (2.MD.C.7)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 10 − 4 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='tap', card='word', prompt='Point to the right time.', choices=["7 o'clock", 'half past 7', "8 o'clock"], answer='half past 7', correct_when='Points to or taps half past 7: half past 7', tool={'k': 'clock', 'time': '7:30', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[44, 45, 46], answer=45, correct_when='Shows 45 (the number cards): 45', tool={'k': 'numberline', 'from': 40, 'to': 60, 'step': 5, 'jumps': [[60, 55, '−5'], [55, 50, '−5'], [50, 45, '−5']]}),
        dict(mode='build', prompt='Move the clock hands to show half past 4.', correct_when='Builds it: minute hand on 6, hour hand between 4 and 5', tool={'k': 'clock', 'time': '4:30', 'digital': False, 'hands': True}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[19, 20, 21], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'clock', 'time': '2:20', 'digital': False, 'hands': True}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[3, 6, 9], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'clock', 'time': '7:45', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the next number on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 5, 'jumps': [[20, 15, '−5'], [15, 10, '−5'], [10, 5, '−5']]}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ minutes to ...', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': '20 minutes to ___.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}], correct_when='Says 20 and 7 (or holds up the cards): 20 minutes to 7', tool={'k': 'clock', 'time': '6:40', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ minutes to ...', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': '10 minutes to ___.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says 10 and 5 (or holds up the cards): 10 minutes to 5', tool={'k': 'clock', 'time': '4:50', 'digital': False, 'hands': True}),
        dict(mode='build', prompt='Move the clock hands to show quarter to 3.', correct_when='Builds it: minute hand on 9; hour hand just before 3', tool={'k': 'clock', 'time': '2:45', 'digital': False, 'hands': True}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ minutes to ...', 'choices': [24, 25, 26], 'answer': 25, 'card': 'number'}, {'prompt': '25 minutes to ___.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}], correct_when='Says 25 and 9 (or holds up the cards): 25 minutes to 9', tool={'k': 'clock', 'time': '8:35', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ minutes to ...', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 minutes to ___.', 'choices': [10, 11, 12], 'answer': 11, 'card': 'number'}], correct_when='Says 5 and 11 (or holds up the cards): 5 minutes to 11', tool={'k': 'clock', 'time': '10:55', 'digital': False, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the right time.', choices=['quarter past 1', 'quarter to 1', 'quarter to 2'], answer='quarter to 2', correct_when='Points to or taps quarter to 2: c) quarter to 2', tool={'k': 'clock', 'time': '1:45', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 20 minutes to 6.', tool={'k': 'clock', 'time': '5:40', 'digital': False, 'hands': True}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ minutes to ...', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': '10 minutes to ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says 10 and 4 (or holds up the cards): 10 minutes to 4', tool={'k': 'clock', 'time': '3:50', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'clock', 'time': '11:45', 'digital': False, 'hands': True}),
        dict(mode='build', prompt="Move the clock hands to show 7 o'clock.", correct_when='Builds it: minute hand on 12; hour hand on 7', tool={'k': 'clock', 'time': '7:00', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ minutes to ...', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': '20 minutes to ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says 20 and 10 (or holds up the cards): 20 minutes to 10', tool={'k': 'clock', 'time': '9:40', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ minutes to ...', 'choices': [24, 25, 26], 'answer': 25, 'card': 'number'}, {'prompt': '25 minutes to ___.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 25 and 3 (or holds up the cards): 25 minutes to 3', tool={'k': 'clock', 'time': '2:35', 'digital': False, 'hands': True}),
        dict(mode='build', prompt='Move the clock hands to show 10 minutes to 6.', correct_when='Builds it: minute hand on 10; hour hand just before 6', tool={'k': 'clock', 'time': '5:50', 'digital': False, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to all the clocks that show a time “to” the hour.', choices=['A', 'B', 'C', 'D'], answers=['B', 'C'], correct_when='Points to B and C', tool={'k': 'clock', 'time': '5:40', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[24, 25, 26], answer=25, correct_when='Shows 25 (the number cards): 25', tool={'k': 'clock', 'time': '3:35', 'digital': False, 'hands': True}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ minutes to ...', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': '10 minutes to ___.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}], correct_when='Says 10 and 8 (or holds up the cards): 10 minutes to 8', tool={'k': 'clock', 'time': '7:50', 'digital': False, 'hands': True}),
        dict(mode='build', prompt='Move the clock hands to show quarter to 5.', correct_when='Builds it: minute hand on 9; hour hand just before 5', tool={'k': 'clock', 'time': '4:45', 'digital': False, 'hands': True}),
    ],
})
