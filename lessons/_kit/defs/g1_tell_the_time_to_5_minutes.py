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
    Wm(wq("What time is it?", clk(3, 30, r=70), "half past {B}"), "half past 3", "What time is it? (half past 3)", "Time", "last week"),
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
        dict(q=big("30, 35, 40, {B}, {B}, {B}"), a="45, 50, 55", slide="Count in 5s: 30, 35, 40, ___, ___, ___"),
        dict(q=wq("Circle the minute hand.", clk(2, 15, r=80)) + fr(pick("long hand", "short hand")), a="long hand",
             slide="Circle the minute hand: the long hand or the short hand?"),
        dict(q=wq("What time is it?", clk(4, 15, r=70), "quarter past {B}"), a="quarter past 4", slide="What time is it? (quarter past 4)"),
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
    gate="if counting in 5s to 60 is not quick, stop: run the TA pre-teach (count in 5s round the clock) first.",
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
                      tier2="Use the labelled face. Touch each number and count 5, 10, 15 before reading the time.")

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
          stuck="Gate: if counting in 5s is not secure, run the TA pre-teach first.", tools=[T(4, 15)]),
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
          "Frame: “It is false because ___.”", "Count in 5s on the labelled face.", "Circling true. Response: “Is each number 1 minute or 5 minutes?”", tools=[T(6, 10)]),
    ],
    "youdo": [
        N("In this problem we read a time past the hour.", "Minute hand on 1: 5 minutes past 8.", ["Point to the minute hand.", "Count in 5s: 5.", "Past. Hour: 8."],
          "Frame: “It is 5 minutes past 8.”", "Use the labels outside the face.", "Writing 1 minute past 8. Response: “Each number is 5 minutes.”",
          tell="“Count in 5s. Then look at the short hand.”", tools=[T(8, 5)]),
        N("In this problem we read a time past the hour.", "Minute hand on 5: 25 minutes past 1.", ["Count 5, 10, 15, 20, 25.", "Right side: past.", "Hour: 1."],
          "Frame: “It is 25 minutes past 1.”", "Give a labelled clock to compare.", "Writing 25 minutes past 2. Response: “The short hand is just after 1.”",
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
          "Frame: “Sam is not correct because ___.”", "Count in 5s on the labelled face.", "Saying yes. Response: “Is each number 1 minute or 5 minutes?”",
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
