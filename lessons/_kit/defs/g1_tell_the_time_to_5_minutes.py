"""Grade 1 · Tell the time to 5 minutes (support block; site lists it above grade, 2.MD.C.7).
Sources: WRM Y2 Summer Block 2 (Time) Step 5 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Pictures redrawn: big plain clock faces with a ring of minute labels
(5, 10, 15 ...), a past / to face, blank faces to draw the hands on. CCSS test formats added: 3-option multiple
choice, true or false, an "Explain" item. Year build yb44 (24 Nov)."""
from lessons import lines
from defs._yb19 import gd, N, attach, finish_warm, guide, big, fr, pick, wq, Wm, calc, TF, choices, keep_amounts, vis
from defs._yb18 import rect_parts
from defs._yb44 import clk, blank, clocks, tool
import svg

PAST = fr("{B} minutes past {B}")
TOO = fr("{B} minutes to {B}")
EITHER = fr("{B} minutes " + pick("past", "to") + " {B}")

WARM4 = [
    Wm(big("5, 10, 15,") + big("{B}, {B}"), "20, 25", "5, 10, 15, ___, ___", "Counting", "fluency"),
    calc("30 + 20 =", "50", "Addition", "last month"),
    Wm(wq("What time is it?", clk(3, 30, r=70), "half past {B}"), "half past 3", "What time is it? It is half past ___.", "Time", "last week"),
    Wm(wq("Color half of the shape.", rect_parts([1, 1], w=200, h=80, write=True)), "1 part of 2 colored", "Color half of the shape.",
       "Fractions", "last term"),
]

L = dict(
    id="G1_Tell_the_time_to_5_minutes", warm_h=30, check_h=46,
    tools=["clock", "numbertrack", "numberline"],
    grade="Grade 1",
    title="Tell the time to 5 minutes",
    ican="I can tell the time to 5 minutes.",
    ccss="2.MD.C.7",
    wrm="WRM Year 2 · Summer Block 2 · Step 5",
    prereq=[
        dict(q=fr("30, 35, 40, {B}, {B}, {B}"), a="45, 50, 55", slide="Count in 5s: 30, 35, 40, ___, ___, ___"),
        dict(q=wq("Circle the minute hand.", clk(2, 15, r=80)) + fr(pick("long hand", "short hand")), a="long hand",
             slide="Circle the minute hand: the long hand or the short hand?"),
        dict(q=wq("What time is it?", clk(4, 15, r=70), "quarter past {B}"), a="quarter past 4", slide="What time is it? It is quarter past ___."),
    ],
    intro=dict(
        vocab=[("minute hand", "the long hand"), ("minutes past", "after the hour"), ("minutes to", "before the next hour")],
        svg=clk(2, 10, r=110, minutes=True, halves=True),
        rule="Each number is 5 minutes. Count in 5s. Right side: past. Left side: to.",
        stem="The minute hand points to ___. It is ___ minutes past / to ___.",
    ),
    ido=[
        dict(prompt="What time is it?", svg=clk(2, 10, r=100, minutes=True), work=PAST, a="10 minutes past 2",
             notes="Minute hand on 2: count 5, 10. It is on the right side: past. Hour hand just after 2. 10 minutes past 2."),
        dict(prompt="What time is it?", svg=clk(3, 40, r=100, minutes=True), work=TOO, a="20 minutes to 4",
             notes="Minute hand on 8: left side, so to. Count back to 12: 5, 10, 15, 20. Hour hand nearly at 4. 20 minutes to 4."),
    ],
    wedo=[
        dict(prompt="What time is it?", svg=clk(9, 25, r=100, minutes=True), work=PAST, a="25 minutes past 9",
             notes="Minute hand on 5: 5, 10, 15, 20, 25. Right side: past. 25 minutes past 9."),
        dict(prompt="What time is it?", svg=clk(6, 55, r=100), work=TOO, a="5 minutes to 7",
             notes="Minute hand on 11: 1 step back to 12 is 5 minutes. Left side: to. Hour hand nearly at 7. 5 minutes to 7."),
        dict(prompt="Draw the hands. Show 20 minutes past 3.", svg=blank(r=105), a="Long hand on 4. Short hand just after 3.",
             notes="20 minutes: count 5, 10, 15, 20: the long hand points to 4. The short hand is just after 3."),
        dict(prompt="Tiny says: “It is 2 minutes past 6.” True or false?", svg=clk(6, 10, r=95), work=TF, a="False. It is 10 minutes past 6.",
             notes="The minute hand is on 2. Each number is 5 minutes: 2 fives is 10. So it is 10 minutes past 6, not 2."),
    ],
    youdo=[
        dict(stars=1, prompt="What time is it?", svg=clk(8, 5, r=100, minutes=True), work=PAST, a="5 minutes past 8"),
        dict(stars=1, prompt="What time is it?", svg=clk(1, 25, r=100), work=PAST, a="25 minutes past 1"),
        dict(stars=1, prompt="Draw the hands. Show 10 minutes past 11.", svg=blank(r=105), a="Long hand on 2. Short hand just after 11."),
        dict(stars=2, prompt="What time is it?", svg=clk(4, 50, r=100), work=TOO, a="10 minutes to 5"),
        dict(stars=2, prompt="Circle the time.", svg=clk(7, 20, r=95), work=choices(["20 minutes past 7", "4 minutes past 7", "20 minutes to 7"]),
             a="20 minutes past 7"),
        dict(stars=2, prompt="Draw the hands. Show 25 minutes to 6.", svg=blank(r=105), a="Long hand on 7. Short hand nearly at 6."),
        dict(stars=3, prompt="Sam says the minute hand on 4 means 4 minutes past. Is Sam correct? Explain.", svg=clk(10, 20, r=90),
             work=fr(pick("Yes", "No")) + lines(2), a="No. Each number is 5 minutes. 4 fives is 20: 20 minutes past 10."),
        dict(stars=3, prompt="Write the time 2 ways.", svg=clk(5, 45, r=95), work=fr("quarter {B} 6") + fr("{B} minutes to 6"),
             a="quarter to 6 · 15 minutes to 6"),
    ],
    exit=[
        dict(wide=True, prompt="What time is it?", svg=clk(3, 20, r=90), work=PAST, a="20 minutes past 3"),
        dict(wide=True, prompt="Draw the hands. Show 10 minutes to 8.", svg=blank(r=95), a="Long hand on 10. Short hand nearly at 8."),
    ],
)
L["student_intro"] = "In this lesson we will tell the time to 5 minutes. We count in 5s around the clock."
finish_warm(L, WARM4, "Count in 5s on a number track; use rods for 30 + 20; set a real clock to half past 3; fold a paper strip in half.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 2 · Step 5 · Tell the time to 5 minutes"
L["guide_url"] = "https://drive.google.com/file/d/1SWCGJlVKz0jaHm5UHeRvW06Togot6UH0/view"
L["guide"] = guide(
    one="Each number on the clock is a 5-minute mark, so we count in 5s to read the minutes: “The minute hand points to ___, so it is ___ minutes past / to ___.”",
    dnm="the number under the minute hand is NOT the minutes. Number 4 means 4 fives: 20 minutes.",
    model="A geared clock face with 5, 10, 15 ... written around the outside; the right half is past, the left half is to.",
    avoid="Reading the number as the minutes (“2 minutes past”). Saying “15 past” or “30 past”: keep quarter past and half past.",
    strands=["counting in 5s (fluency)", "addition (last month)", "time (last week)", "fractions (last term)"],
    checks=["30, 35, 40, 45, 50, 55.", "The minute hand is the long hand.", "Quarter past 4."],
    gate="if counting in 5s to 60 is not quick, stop: run the instructional assistant pre-teach (count in 5s round the clock) first.",
    vocab=[("minute hand", "the long hand"), ("minutes past", "after the hour"), ("minutes to", "before the next hour")],
    words=["“Each number is 5 minutes.”", "“The minute hand points to ___. Count in 5s.”", "“Right side or left side? Past or to?”",
           "“Look at the hour hand. Which hour?”"],
    routine="Point to the minute hand, count in 5s, choose past or to, check the hour hand, say the time.",
    route=["Count in 5s round the clock together.", "Show the face: right side past, left side to.", "Read 10 minutes past 2: count 5, 10.",
           "Read 20 minutes to 4: count back to 12.", "Check the hour hand: just after or nearly at."],
    ido_watch=["<b>Says “2 minutes past”:</b> “Each number is 5 minutes. 2 fives is 10.”",
               "<b>Says “40 minutes to 4”:</b> “Left side: count back to the 12.”"],
    talk="Partner A points to the minute hand and counts in 5s. Partner B says past or to and the time. Swap.",
    wedo_watch=["<b>Draws the hands the same length:</b> “Long hand for minutes, short hand for hours.”",
                "<b>Hour hand right on the number:</b> “It moves a little after the number.”"],
    stuck="Give a real clock. Turn the minute hand one number at a time and count in 5s aloud together.",
    indep="Check every student's first ★ problem within 2 minutes. Keep clocks with 5, 10, 15 ... labels on the tables. Read each question aloud.",
    skip="Protect: read past times by counting in 5s. Leave the ★★★ “Explain” and “2 ways” items until reading times is secure.",
    exits=["20 minutes past 3: counts in 5s on the past side.", "10 minutes to 8: draws the long hand on 10 and the short hand nearly at 8."],
    show="Set the clock to 25 minutes past 9. “How did you find the minutes? Is it past or to?”",
    stems="“The minute hand points to ___.” “It is ___ minutes past ___.” “It is ___ minutes to ___.”",
    support="Clocks with minute labels, a past / to face and 0 to 60 number tracks in 5s on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: minute hand, minutes past, minutes to.",
                      point="The long hand shows the minutes. Each number is 5 minutes, so we count in 5s. Right side: minutes past. Left side: minutes to.",
                      ell="Hold up a clock. Trace the long hand: “minute hand”. Sweep the right side: “past”. Sweep the left side: “to”. Students echo.",
                      student="“The minute hand points to 2. It is 10 minutes past 2.” Choral, partner, alone.",
                      tier2="Use the labeled face. Touch each number and count 5, 10, 15 before reading the time.")

T = tool
attach(L, {
    "prereq": [
        N("In this problem we count in 5s.", "Counting in 5s is how we read the minutes on a clock.", ["Say 30, 35, 40.", "Keep going: 45, 50, 55."],
          "Count in 5s together with a clap on each number.", "Use a number track in 5s.", "Writing 41, 42, 43. Response: “We jump 5 each time.”",
          tools=[{"k": "numbertrack", "from": 30, "to": 60}]),
        N("In this problem we find the minute hand.", "The long hand is the minute hand. The short hand is the hour hand.", ["Look at both hands.", "Find the long one.", "Circle “long hand”."],
          "Frame: “The minute hand is the long hand.”", "Trace each hand with a finger.", "Choosing the short hand. Response: “Which hand is longer?”",
          tools=[T(2, 15)]),
        N("In this problem we read quarter past.", "Minute hand on 3 is a quarter of the way round: quarter past.", ["Minute hand on 3.", "Hour hand just after 4.", "Quarter past 4."],
          "Frame: “It is quarter past ___.”", "Shade a quarter of the clock.", "Saying quarter past 3. Response: “Look at the short hand.”",
          stuck="Gate: if counting in 5s is not secure, run the instructional assistant pre-teach first.", tools=[T(4, 15)]),
    ],
    "ido": [
        N("In this problem we read a time past the hour.", "Each number is 5 minutes. Minute hand on 2: 5, 10. Right side, so past.",
          ["Point to the minute hand: on 2.", "Count 5, 10.", "Right side: past.", "Hour hand just after 2.", "10 minutes past 2."],
          "Point to the labels outside the face. Frame: “It is 10 minutes past 2.”", "Touch each number as you count in 5s.",
          "Saying “2 minutes past 2”. Response: “Each number is 5 minutes.”", say="“The minute hand points to 2. Count in 5s.”",
          student="“It is 10 minutes past 2.”", tools=[T(2, 10)]),
        N("In this problem we read a time to the hour.", "Minute hand on 8 is on the left side, so we count on to the 12: 20 minutes to.",
          ["Minute hand on 8: left side.", "Count to 12: 5, 10, 15, 20.", "Hour hand nearly at 4.", "20 minutes to 4."],
          "Frame: “It is 20 minutes to 4.” Gesture: sweep from 8 up to 12.", "Cover the right side. Count only the left side.",
          "Saying “40 minutes to 4” or “20 to 3”. Response: “Count to the 12. Which hour is next?”", student="“It is 20 minutes to 4.”", tools=[T(3, 40)]),
    ],
    "wedo": [
        N("In this problem we read a time past the hour.", "Minute hand on 5: 5 fives is 25. Right side: past.", ["Count 5 to 25.", "Past.", "25 minutes past 9."],
          "Partner A counts, partner B says the time.", "Use the labels outside the face.", "Writing 5 minutes past 9. Response: “Count in 5s.”", tools=[T(9, 25)]),
        N("In this problem we read a time to the hour.", "Minute hand on 11 is 1 step to the 12: 5 minutes to. Hour hand nearly at 7.",
          ["Left side: to.", "11 to 12 is 5 minutes.", "5 minutes to 7."], "Frame: “It is 5 minutes to 7.”", "Put a finger on 11 and jump to 12.",
          "Writing 5 minutes to 6. Response: “The hour hand is nearly at 7.”", tools=[T(6, 55)]),
        N("In this problem we draw the hands.", "20 minutes is 4 fives, so the long hand points to 4. The short hand is just after 3.",
          ["Count 5, 10, 15, 20: the 4.", "Draw the long hand to 4.", "Draw the short hand just after 3."], "Frame: “The long hand points to 4.”",
          "Set a real clock first, then copy it.", "Long hand on 20 or on 3. Response: “20 minutes is 4 fives.”", tools=[T(3, 20)]),
        N("In this problem we check what Tiny says.", "The number 2 means 2 fives: 10 minutes. So Tiny is wrong.", ["Minute hand on 2.", "2 fives is 10.", "False: 10 minutes past 6."],
          "Frame: “It is false because ___.”", "Count in 5s on the labeled face.", "Circling true. Response: “Is each number 1 minute or 5 minutes?”", tools=[T(6, 10)]),
    ],
    "youdo": [
        N("In this problem we read a time past the hour.", "Minute hand on 1: 5 minutes past 8.", ["Point to the minute hand.", "Count in 5s: 5.", "Past. Hour: 8."],
          "Frame: “It is 5 minutes past 8.”", "Use the labels outside the face.", "Writing 1 minute past 8. Response: “Each number is 5 minutes.”",
          tell="“Count in 5s. Then look at the short hand.”", tools=[T(8, 5)]),
        N("In this problem we read a time past the hour.", "Minute hand on 5: 25 minutes past 1.", ["Count 5, 10, 15, 20, 25.", "Right side: past.", "Hour: 1."],
          "Frame: “It is 25 minutes past 1.”", "Give a labeled clock to compare.", "Writing 25 minutes past 2. Response: “The short hand is just after 1.”",
          tell="“Touch each number as you count.”", tools=[T(1, 25)]),
        N("In this problem we draw the hands.", "10 minutes is 2 fives: long hand on 2. Short hand just after 11.", ["Count to 10: the 2.", "Long hand to 2.", "Short hand just after 11."],
          "Frame: “The long hand points to 2.”", "Set a real clock first.", "Long hand on 10. Response: “10 minutes is 2 fives.”",
          tell="“Long hand first. Then the short hand.”", tools=[T(11, 10)]),
        N("In this problem we read a time to the hour.", "Minute hand on 10: 2 steps to the 12, 10 minutes to. Hour hand nearly at 5.",
          ["Left side: to.", "Count to 12: 5, 10.", "10 minutes to 5."], "Frame: “It is 10 minutes to 5.”", "Cover the right side of the clock.",
          "Writing 10 minutes to 4. Response: “Which hour comes next?”", tell="“Left side: count to the 12.”", tools=[T(4, 50)]),
        N("In this problem we choose the time.", "Minute hand on 4: 20 minutes. Right side: past. 20 minutes past 7.", ["Count 4 fives: 20.", "Past.", "Circle 20 minutes past 7."],
          "Read each choice aloud.", "Cross out 2 wrong choices first.", "Circling 4 minutes past 7. Response: “4 fives is how many?”",
          tell="“Work it out first. Then circle.”", tools=[T(7, 20)]),
        N("In this problem we draw a time to the hour.", "25 minutes to: count back 5 fives from 12 to 7. Short hand nearly at 6.",
          ["Count back from 12: 11, 10, 9, 8, 7.", "Long hand to 7.", "Short hand nearly at 6."], "Frame: “The long hand points to 7.”",
          "Count the left side aloud on a real clock.", "Long hand on 5. Response: “To is on the left side.”", tell="“To: count back from the 12.”", tools=[T(5, 35)]),
        N("In this problem we explain a mistake.", "The number is how many fives, not the minutes: 4 fives is 20 minutes.", ["Look at the minute hand: 4.", "4 fives is 20.", "No. It is 20 minutes past 10."],
          "Frame: “Sam is not correct because ___.”", "Count in 5s on the labeled face.", "Saying yes. Response: “Is each number 1 minute or 5 minutes?”",
          tell="“Count in 5s to check.”", reveals="Knows why we count in 5s. Skip if overloaded.", tools=[T(10, 20)]),
        N("In this problem we write a time 2 ways.", "Minute hand on 9: quarter to 6 is also 15 minutes to 6.", ["Minute hand on 9: quarter to.", "Count to 12: 5, 10, 15.", "15 minutes to 6."],
          "Frame: “Quarter to 6 is 15 minutes to 6.”", "Shade the last quarter of the clock.", "Writing quarter past 6. Response: “Left side: to.”",
          tell="“Quarter to and 15 minutes to mean the same.”", reveals="Links quarter to with 15 minutes. Skip if overloaded.", tools=[T(5, 45)]),
    ],
    "exit": [
        N("In this problem we read a time.", "20 minutes past 3.", ["Count 4 fives: 20.", "Past. Hour: 3."], "Read the question aloud.", "Read aloud.",
          "Writing 4 minutes past 3. Note it; do not correct now.", reveals="Counts in 5s on the past side."),
        N("In this problem we draw the hands.", "Long hand on 10, short hand nearly at 8.", ["10 to: 2 steps back from 12.", "Long hand on 10.", "Short hand nearly at 8."],
          "Read the question aloud.", "Read aloud.", "Long hand on 2 (past side). Note it for tomorrow.", reveals="Shows a to time."),
    ],
})
keep_amounts(L)


# ---- 27 Nov (content gaps): Visual / concrete support and tools on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, NL, HUND, BUN, CLOCK, FB, SH2  # noqa: E402
_CK = lambda t: CLOCK(t, digital=False, hands=True)
_N5 = lambda m: NL(0, 60, [0, m, f"{m} minutes"], step=5, labels="all")


def _past(h, m, draw=False, say=None):
    n = m // 5
    c = ([f"Set a toy clock to {h} o’clock.", f"Move the minute hand on {n} numbers. Count in 5s: {', '.join(str(5 * i) for i in range(1, n + 1))}.", f"The hour hand moves just past {h}."] if draw else
         [f"Copy the time on a toy clock.", f"Start at 12. Count in 5s to the minute hand: {', '.join(str(5 * i) for i in range(1, n + 1))}.", f"The hour hand is just past {h}: {m} minutes past {h}."])
    return S(c, ["Draw the clock. Write 5, 10, 15 ... round the outside.", f"Shade from 12 to the minute hand. Read: {m} minutes past."],
             say or f"“Count in 5s from 12: {m} minutes past {h}.”", [_CK(f"{h}:{m:02d}"), _N5(m)])


def _to(h, m, draw=False, say=None):
    """m minutes to h (h is the next hour)."""
    n = m // 5; mm = 60 - m; hb = h - 1 if h > 1 else 12
    c = ([f"Set a toy clock to {hb} o’clock.", f"Move the minute hand round to {12 - n}. It is {n} number{'s' if n > 1 else ''} before 12.", f"The hour hand is nearly at {h}."] if draw else
         ["Copy the time on a toy clock.", f"Count back in 5s from 12 to the minute hand: {', '.join(str(5 * i) for i in range(1, n + 1))}.", f"The hour hand is nearly at {h}: {m} minutes to {h}."])
    return S(c, ["Draw the clock. Shade the left side: the “to” side.", f"Count back in 5s from 12 to the minute hand: {m}."],
             say or f"“On the left side we count back to 12: {m} minutes to {h}.”", [_CK(f"{hb}:{mm:02d}"), NL(0, 60, [60, mm, f"{m} minutes to"], step=5, labels="all")])


add_support(L, {
    "prereq": [
        S(["Hold up hands: count in 5s from 30.", "35, 40, 45, 50, 55."], ["Draw jumps of 5 on a number line.", "Write 45, 50, 55."], "“5 more each time.”",
          [NL(25, 60, [40, 45, "+5"], [45, 50, "+5"], [50, 55, "+5"], step=5, labels="all"), HUND([30, 35, 40, 45, 50, 55])]),
        S(["Hold a toy clock.", "Run a finger along each hand. The long one is the minute hand."], ["Draw both hands.", "Color the long one: minutes."], "“The long hand shows the minutes.”", [_CK("2:15")]),
        S(["Set a toy clock to 4 o’clock.", "Move the minute hand a quarter of the way: to 3.", "Quarter past 4."], ["Draw the clock. Shade from 12 to 3: a quarter."], "“A quarter of the way round: quarter past.”",
          [_CK("4:15"), FB(4, 1)]),
    ],
    "ido": [
        _past(2, 10),
        _to(4, 20),
    ],
    "wedo": [
        _past(9, 25),
        _to(7, 5),
        _past(3, 20, draw=True, say="“20 minutes: the long hand on 4. The short hand just past 3.”"),
        _past(6, 10, say="“The minute hand on 2 means 10 minutes, not 2. Each number is 5 minutes.”"),
    ],
    "youdo": [
        _past(8, 5),
        _past(1, 25),
        _past(11, 10, draw=True, say="“10 minutes: the long hand on 2. The short hand just past 11.”"),
        _to(5, 10),
        _past(7, 20, say="“The minute hand is on 4: 4 fives is 20. 20 minutes past 7.”"),
        _to(6, 25, draw=True, say="“25 minutes to 6: the long hand on 7. The short hand nearly at 6.”"),
        _past(10, 20, say="“Each number is 5 minutes. The 4 means 20 minutes past.”"),
        _to(6, 15, say="“Quarter to 6 is 15 minutes to 6.”"),
    ],
    "exit": [
        _past(3, 20),
        _to(8, 10, draw=True, say="“10 minutes to 8: the long hand on 10. The short hand nearly at 8.”"),
    ],
})

warm_guides(L, [
    W("In this box we count in 5s.", ["Say 5, 10, 15.", "Add 5 each time.", "Next: 20, 25."], "Counting in 5s: 5 more each time.",
      "Frame: “After 15 comes ___.”", "Count fingers on hands: 5 each.", "Writing 16, 17. Response: “We count in 5s.”", [NL(0, 25, [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], step=5, labels="all")],
      S(["Hold up hands one at a time.", "Count 5 fingers each: 5, 10, 15, 20, 25."], ["Draw a number line in 5s.", "Jump 5 each time."], "“5 more each time.”", [HUND([5, 10, 15, 20, 25])])),
    W("In this box we add 3 tens and 2 tens.", ["30 is 3 tens. 20 is 2 tens.", "3 tens and 2 tens is 5 tens.", "Write 50."], "Add the tens like ones: 3 + 2 = 5.",
      "Frame: “3 tens and 2 tens is ___ tens.”", "Put out 3 rods and 2 rods.", "Writing 5. Response: “5 tens is 50.”", [BUN(50), NL(0, 60, [30, 50, "+20"], step=10, labels="all")],
      S(["Put out 3 rods, then 2 more.", "Count in 10s: 50."], ["Draw 3 sticks and 2 sticks.", "Count in 10s."], "“3 + 2 = 5, so 30 + 20 = 50.”", [BUN(50)])),
    W("In this box we tell the time.", ["The minute hand points to 6.", "The hour hand is between 3 and 4.", "It is half past 3."], "Minute hand on 6 means half past.",
      "Frame: “It is half past ___.”", "Use a toy clock.", "Saying half past 4. Response: “The hour hand has gone past 3, not 4.”", [_CK("3:30")],
      S(["Set a toy clock to 3 o’clock.", "Move the minute hand half way round, to 6."], ["Draw the clock. Shade half of it."], "“Half way round: half past 3.”", [_CK("3:30")])),
    W("In this box we color half.", ["Count the parts: 2 equal parts.", "Color 1 part.", "1 of 2 equal parts is 1 half."], "Half: 1 of 2 equal parts.",
      "Frame: “I colored 1 half.”", "Fold a paper shape in half.", "Coloring both parts. Response: “Half is 1 of the 2 parts.”", [FB(2, 1), SH2("rectangle", show=["symmetry"])],
      S(["Fold a paper shape in half.", "Color 1 part."], ["Draw a line through the middle.", "Shade 1 side."], "“1 of 2 equal parts.”", [FB(2, 1)])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Time to 5 minutes is Grade 2 (2.MD.C.7)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [24, 25, 26], 'answer': 25, 'card': 'number'}], correct_when='Says 20 and 25 (or holds up the cards): 20, 25', tool={'k': 'numberline', 'from': 0, 'to': 25, 'step': 5, 'labels': 'all', 'jumps': [[10, 15, '+5'], [15, 20, '+5'], [20, 25, '+5']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 30 + 20 with your number cards.', choices=[49, 50, 51], answer=50, correct_when='Shows 50 (the number cards): 50', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
        dict(mode='tap', card='word', prompt='Point to the right time.', choices=["3 o'clock", 'half past 3', "4 o'clock"], answer='half past 3', correct_when='Points to or taps half past 3: half past 3', tool={'k': 'clock', 'time': '3:30', 'digital': False, 'hands': True}),
        dict(mode='build', prompt='Use fraction strips to show half of the shape.', correct_when='Builds it: 1 part of 2 colored', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [44, 45, 46], 'answer': 45, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [54, 55, 56], 'answer': 55, 'card': 'number'}], correct_when='Says 45, 50 and 55 (or holds up the cards): 45, 50, 55', tool={'k': 'numbertrack', 'from': 30, 'to': 60}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['long hand', 'short hand'], answer='long hand', correct_when='Points to or taps long hand: long hand', tool={'k': 'clock', 'time': '2:15', 'digital': False, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the right time.', choices=['quarter past 4', 'half past 4', 'quarter to 4'], answer='quarter past 4', correct_when='Points to or taps quarter past 4: quarter past 4', tool={'k': 'clock', 'time': '4:15', 'digital': False, 'hands': True}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ minutes past ...', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': '10 minutes past ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}], correct_when='Says 10 and 2 (or holds up the cards): 10 minutes past 2', tool={'k': 'clock', 'time': '2:10', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ minutes to ...', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': '20 minutes to ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says 20 and 4 (or holds up the cards): 20 minutes to 4', tool={'k': 'clock', 'time': '3:40', 'digital': False, 'hands': True}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ minutes past ...', 'choices': [24, 25, 26], 'answer': 25, 'card': 'number'}, {'prompt': '25 minutes past ___.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}], correct_when='Says 25 and 9 (or holds up the cards): 25 minutes past 9', tool={'k': 'clock', 'time': '9:25', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ minutes to ...', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 minutes to ___.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}], correct_when='Says 5 and 7 (or holds up the cards): 5 minutes to 7', tool={'k': 'clock', 'time': '6:55', 'digital': False, 'hands': True}),
        dict(mode='build', prompt='Move the clock hands to show 20 minutes past 3.', correct_when='Builds it: Long hand on 4. Short hand just after 3.', tool={'k': 'clock', 'time': '3:20', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. It is 10 minutes past 6.', tool={'k': 'clock', 'time': '6:10', 'digital': False, 'hands': True}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ minutes past ...', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 minutes past ___.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}], correct_when='Says 5 and 8 (or holds up the cards): 5 minutes past 8', tool={'k': 'clock', 'time': '8:05', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ minutes past ...', 'choices': [24, 25, 26], 'answer': 25, 'card': 'number'}, {'prompt': '25 minutes past ___.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}], correct_when='Says 25 and 1 (or holds up the cards): 25 minutes past 1', tool={'k': 'clock', 'time': '1:25', 'digital': False, 'hands': True}),
        dict(mode='build', prompt='Move the clock hands to show 10 minutes past 11.', correct_when='Builds it: Long hand on 2. Short hand just after 11.', tool={'k': 'clock', 'time': '11:10', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ minutes to ...', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': '10 minutes to ___.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says 10 and 5 (or holds up the cards): 10 minutes to 5', tool={'k': 'clock', 'time': '4:50', 'digital': False, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['20 minutes past 7', '4 minutes past 7', '20 minutes to 7'], answer='20 minutes past 7', correct_when='Points to or taps 20 minutes past 7: 20 minutes past 7', tool={'k': 'clock', 'time': '7:20', 'digital': False, 'hands': True}),
        dict(mode='build', prompt='Move the clock hands to show 25 minutes to 6.', correct_when='Builds it: Long hand on 7. Short hand nearly at 6.', tool={'k': 'clock', 'time': '5:35', 'digital': False, 'hands': True}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Sam correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Each number is 5 minutes. 4 fives is 20: 20 minutes past 10.', tool={'k': 'clock', 'time': '10:20', 'digital': False, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to the right time.', choices=['quarter past 5', 'half past 5', 'quarter to 6'], answer='quarter to 6', correct_when='Points to or taps quarter to 6: quarter to 6 · 15 minutes to 6', tool={'k': 'clock', 'time': '5:45', 'digital': False, 'hands': True}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ minutes past ...', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': '20 minutes past ___.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 20 and 3 (or holds up the cards): 20 minutes past 3', tool={'k': 'clock', 'time': '3:20', 'digital': False, 'hands': True}),
        dict(mode='build', prompt='Move the clock hands to show 10 minutes to 8.', correct_when='Builds it: Long hand on 10. Short hand nearly at 8.', tool={'k': 'clock', 'time': '7:50', 'digital': False, 'hands': True}),
    ],
})
