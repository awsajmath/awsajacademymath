"""Grade 1 · Quarter past and quarter to.
Sources: WRM Y2 Summer Block 2 (Time) Step 2 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). The clock face splits into 4 quarters: the minute hand on 3 is quarter past (a
quarter of the way round), on 9 it is quarter to the next hour. The right side is "past", the left side is "to"; at
quarter to, the hour hand is nearly at the next number. Test formats practiced: 3-option multiple choice, circle all
that apply, ordering, "explain why". Pictures are our own big clocks with the quarter shaded and a past / to arrow.
Year build yb43 (24 Nov)."""
import svg
from lessons import yes_no
from defs._yb43 import (N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, nc, W, calc, mc, choices, clk, blank, clocks, pick, pie, CLK,
                        SF, finish36)

Q = SF(1, 4)
QP = fr("It is quarter past {B}.")
QT = fr("It is quarter to {B}.")

WARM4 = [
    calc("9 + 6 =", "15", "Addition", "fluency"),
    Wm(wq("What time is it?", clk(5, 30, r=50), "half past {B}"), "5", "What time is it? half past ___", "Time", "last week"),
    Wm(wq("How many quarters make a whole?", pie(4, 0, r=44), "{B}"), "4", "How many quarters make a whole?", "Fractions", "last month"),
    calc("63 − 30 =", "33", "Subtraction", "last term"),
]

L = dict(
    id="G1_Quarter_past_and_quarter_to", warm_h=30, check_h=46,
    tools=["clock", "fractioncircles", "timer"],
    grade="Grade 1",
    title="Quarter past and quarter to",
    ican="I can read and draw quarter past and quarter to.",
    ccss="2.MD.C.7",
    wrm="WRM Year 2 · Summer Block 2 · Step 2",
    prereq=[
        dict(q=wq("It is half past what? Write the hour.", clk(7, 30, r=46), "{B}"), a="7 (half past 7)", slide="What time is it? half past ___"),
        dict(q=wq(f"Is {Q} shaded? Circle.", pie(4, 1, r=38)) + yes_no(), a="yes", slide="Is 1 quarter of the circle shaded?"),
        dict(q=wq("Write the number on the right side.", clk(None, hands=False, r=42), "{B}"), a="3", slide="Which number is on the right side of the clock?"),
    ],
    intro=dict(
        vocab=[("quarter past", "the minute hand points to 3"), ("quarter to", "the minute hand points to 9"), ("past / to", "the right side / the left side")],
        svg=svg.side_by_side(clk(4, 15, r=80, shade=(0, 15), arc="past"), clk(4, 45, r=80, shade=(45, 60), arc="to"), gap=20),
        rule="The minute hand moves a quarter of the way round to 3: quarter past 4. It points to 9: a quarter more to go to 5, so quarter to 5.",
        stem="The time shown is quarter past ___. The time shown is quarter to ___.",
    ),
    ido=[
        dict(prompt="What time is it?", svg=clk(4, 15, shade=(0, 15)), work=QP, a="4",
             notes="The minute hand moved a quarter of the way round, to 3. The hour hand is just past 4. Quarter past 4."),
        dict(prompt="What time is it?", svg=clk(4, 45, shade=(45, 60)), work=QT, a="5",
             notes="The minute hand is on 9: a quarter more to go. The hour hand is nearly at 5. Quarter to 5."),
    ],
    wedo=[
        dict(wide=True, prompt="Circle the clock that shows quarter to 5.", svg=clocks([(4, 45), (4, 15), (5, 15)]), work=choices(["A", "B", "C"]), a="A",
             notes="Quarter to has the minute hand on 9: only A. B is quarter past 4. C is quarter past 5."),
        dict(prompt="What time is it?", svg=clk(8, 15), work=QP, a="8", notes="Minute hand on 3: quarter past. Hour hand just past 8."),
        dict(prompt="Draw the hands. Show quarter past 3.", svg=blank(), a="minute hand to 3; hour hand just past 3",
             notes="Long hand to 3. Short hand just past 3, not on it."),
        dict(wide=True, prompt="Complete the sentences.", svg=clk(4, 45),
             work=frs("At quarter to 5, the minute hand points to {B}.", "The hour hand is between {B} and {B}."), a="9; 4 and 5",
             notes="Minute hand on 9. The hour hand is between 4 and 5, nearly at 5."),
    ],
    youdo=[
        dict(stars=1, prompt="What time is it?", svg=clk(2, 15), work=QP, a="2"),
        dict(stars=1, prompt="What time is it?", svg=clk(10, 45), work=QT, a="11"),
        dict(stars=1, prompt="Circle the time.", svg=clk(6, 45), work=f'<p class="frame">{pick("quarter past 6", "quarter to 7")}</p>', a="quarter to 7"),
        dict(stars=2, prompt="Draw the hands. Show quarter to 9.", svg=blank(), a="minute hand to 9; hour hand nearly at 9 (between 8 and 9)"),
        dict(stars=2, prompt="Circle the time.", svg=clk(11, 15), work=mc(["quarter past 11", "quarter to 11", "quarter past 12"]), a="a) quarter past 11"),
        dict(stars=2, wide=True, prompt="Circle all the clocks that show quarter past.", svg=clocks([(1, 15), (3, 45), (7, 15), (9, 0)], r=60),
             work=choices(["A", "B", "C", "D"]), a="A and C"),
        dict(stars=3, wide=True, prompt="Order the times. Start with the earliest.", work=f'<p class="frame">{pick("quarter past 4", "quarter to 4", "4 o’clock")}</p>'
             + fr("{B} , {B} , {B}"), a="quarter to 4, 4 o’clock, quarter past 4"),
        dict(stars=3, wide=True, prompt="Jo says: “It is quarter past 9.” Jo is wrong. Explain why.", svg=clk(3, 45),
             work=fr("It is quarter to {B} because the minute hand points to {B}."), a="quarter to 4; the minute hand points to 9"),
    ],
    exit=[
        dict(wide=True, prompt="Draw the hands. Show quarter past 3.", svg=blank(), a="minute hand to 3; hour hand just past 3"),
        dict(wide=True, prompt="Circle past or to. Write the hour.", svg=clk(8, 45), work=f'<p class="frame">{pick("quarter past", "quarter to")}</p>' + fr("{B}"),
             a="quarter to 9"),
    ],
)
L["student_intro"] = "In this lesson we will read quarter past and quarter to. The minute hand points to 3 or to 9."
finish_warm(L, WARM4, "Make 10 first with cubes; set half past 5 on a clock; fold a paper circle into 4; count back 3 tens on a hundred square.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 2 · Step 2 · Quarter past and quarter to"
L["guide_url"] = "https://drive.google.com/file/d/1ZgsJP1Xx6KEdlVzalX8-BxFD_maP1UKb/view"
L["guide"] = guide(
    one="The minute hand on 3 means quarter past and on 9 means quarter to the next hour: “The time shown is quarter past / quarter to ___.”",
    dnm="right side = past, left side = to. At quarter to, say the NEXT hour (quarter to 5: the hour hand is nearly at 5).",
    model="A geared clock with the first quarter shaded and a past / to arrow round the face.",
    avoid="5-minute times and “15 minutes past” (next step).",
    strands=["addition (fluency)", "time (last week)", "fractions (last month)", "subtraction (last term)"],
    checks=["Half past 7.", "A circle in 4 equal parts, 1 shaded: a quarter.", "3 is on the right side of the clock."],
    gate="if o’clock and half past are not secure, stay on the last step. Run the TA pre-teach (4 quarters; quarter past only) first.",
    vocab=[("quarter past", "the minute hand points to 3"), ("quarter to", "the minute hand points to 9"), ("past / to", "the right side / the left side")],
    words=["“The minute hand has moved a quarter of the way round: quarter past.”", "“When the minute hand points to 9, it is quarter to.”",
           "“Is the minute hand on the past side or the to side?”", "“Which hour is the hour hand nearly at?”"],
    routine="Minute hand first (3 or 9), say past or to, then the hour from the hour hand.",
    route=["Recap o’clock and half past and a quarter of a whole.", "Shade the first quarter; turn the minute hand to 3: quarter past.",
           "Go on to 6 (half past), then to 9: quarter to.", "Name the sides: right = past, left = to.",
           "Read the hour: past = just past the hour; to = nearly at the next number.", "Students read, show and draw."],
    ido_watch=["<b>Says quarter to 4 for 4:45:</b> “Quarter to: the hour hand is nearly at which number? 5.”",
               "<b>Mixes past and to:</b> “Which side is the minute hand on? Right side: past.”"],
    talk="Partner A sets quarter past or quarter to on a pupil clock. Partner B says “The time shown is ___.” Swap.",
    wedo_watch=["<b>Puts the hour hand on the number:</b> “At quarter past it is just past the number.”",
                "<b>Reads the minute hand as 3 o’clock:</b> “The short hand tells the hour.”"],
    stuck="Turn a geared clock from 4 o’clock to quarter past 4, then on round to quarter to 5. Say each time.",
    indep="Check every student's first ★ problem within 2 minutes. Pupil clocks on the tables. Read each question aloud.",
    skip="Protect: read and draw quarter past and quarter to. Leave ordering and Jo (★★★) until reading is secure.",
    exits=["Draw quarter past 3: minute hand on 3, hour hand just past 3.", "Quarter to 9: reads “to” and the next hour."],
    show="Show quarter to 4. Jo says “quarter past 9”. “What did Jo read wrong?” (Jo read the hands the wrong way round.)",
    stems="“The time shown is quarter past ___.” “The time shown is quarter to ___.” “The minute hand is on the past / to side.”",
    support="A geared demo clock, pupil clocks, a paper circle folded into 4.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: quarter past, quarter to, past and to.",
                      point="The clock face is a whole cut into 4 quarters. A quarter of the way round from 12 is 3: quarter past. At 9 there is one quarter left to the next hour: quarter to.",
                      ell="Shade a quarter of a paper clock: “a quarter.” Point to the right side: “past.” Left side: “to.” Students echo.",
                      student="“The time shown is quarter past 4.” “The time shown is quarter to 5.” Rehearse: choral, partner, on your own.",
                      tier2="Fold a paper circle into 4 and lay it on the clock. Turn the minute hand one quarter at a time.")

attach(L, {
    "prereq": [
        N("In this problem we read half past 7.", "Minute hand on 6; hour hand passed 7.", ["Minute hand: 6.", "Hour hand: passed 7.", "Write 7."],
          "Frame: “It is half past 7.”", "A pupil clock set to half past 7.", "Writing 8. Response: “Which number has it passed?”", tools=[CLK(7, 30)],
          stuck="Gate: if half past is not secure, reteach the last step first."),
        N("In this problem we check a quarter.", "4 equal parts, 1 shaded: a quarter.", ["Count the parts: 4.", "1 is shaded.", "Circle yes."],
          "Frame: “1 of 4 equal parts is a quarter.”", "Fold a paper circle into 4.", "Circling no. Response: “Are the 4 parts equal?”"),
        N("In this problem we find 3 on the clock.", "3 is on the right side, a quarter of the way round.", ["Find 12 at the top.", "Go round to the right side.", "Write 3."],
          "Frame: “3 is on the right side.”", "Count round from 12.", "Writing 9. Response: “9 is on the left side.”"),
    ],
    "ido": [
        N("In this problem we read quarter past 4.", "From 12 to 3 is a quarter of the way round, so the minute hand on 3 shows quarter past. The hour hand has just passed 4.",
          ["Minute hand: 3, quarter past.", "Hour hand: just past 4.", "Write 4."], "Point to the shaded quarter. Frame: “The time shown is quarter past 4.”",
          "Turn a geared clock from 4 o’clock a quarter turn.", "Saying 3 o’clock. Response: “The long hand shows the minutes.”",
          say="“The minute hand has moved a quarter of the way round.”", student="“The time shown is quarter past 4.”", tools=[CLK(4, 15)]),
        N("In this problem we read quarter to 5.", "On 9 the minute hand has one quarter left to go round to 12, so it is a quarter TO the next hour. The hour hand is nearly at 5.",
          ["Minute hand: 9, quarter to.", "Hour hand: nearly at 5.", "Write 5."], "Frame: “The time shown is quarter to 5.”",
          "Turn the geared clock on to 9. Shade the last quarter.", "Writing 4. Response: “Which number is the hour hand nearly at?”", tools=[CLK(4, 45)]),
    ],
    "wedo": [
        N("In this problem we find quarter to 5.", "Quarter to needs the minute hand on 9: only A.", ["Find minute hands on 9.", "Only A.", "Circle A."],
          "Partner talk: “The minute hand is on ___, so it is quarter ___.”", "Set quarter to 5 on a pupil clock and compare.",
          "Circling C. Response: “Is the minute hand on 3 or 9?”", tools=[CLK(4, 45)]),
        N("In this problem we read quarter past 8.", "Minute hand on 3; hour hand just past 8.", ["Minute hand: 3.", "Hour hand: just past 8.", "Write 8."],
          "Frame: “It is quarter past 8.”", "A pupil clock set to the time.", "Writing 3. Response: “The short hand tells the hour.”", tools=[CLK(8, 15)]),
        N("In this problem we draw quarter past 3.", "Minute hand to 3; hour hand just past 3.", ["Long hand to 3.", "Short hand just past 3."],
          "Frame: “Long hand to 3. Short hand just past 3.”", "Set a pupil clock first.", "Both hands on 3. Response: “The short hand moves a little past.”",
          tools=[CLK(3, 15)]),
        N("In this problem we describe quarter to 5.", "At quarter to 5 the minute hand is on 9 and the hour hand is between 4 and 5.",
          ["Minute hand: 9.", "Hour hand: between 4 and 5.", "Write 9, 4 and 5."], "Frame: “The minute hand points to 9.”",
          "Point to the hour hand and the 2 numbers.", "Writing 5 and 6. Response: “It has not reached 5 yet.”", tools=[CLK(4, 45)]),
    ],
    "youdo": [
        N("In this problem we read quarter past 2.", "Minute hand on 3; hour hand just past 2.", ["Minute hand: 3.", "Hour hand: just past 2.", "Write 2."],
          "Frame: “It is quarter past 2.”", "A pupil clock beside the sheet.", "Writing 3. Response: “The short hand tells the hour.”",
          tell="“3 on the minute hand means quarter past.”", tools=[CLK(2, 15)]),
        N("In this problem we read quarter to 11.", "Minute hand on 9; hour hand nearly at 11.", ["Minute hand: 9, quarter to.", "Hour hand: nearly at 11.", "Write 11."],
          "Frame: “It is quarter to 11.”", "A pupil clock beside the sheet.", "Writing 10. Response: “Quarter TO the next hour.”",
          tell="“Quarter to: say the next hour.”", tools=[CLK(10, 45)]),
        N("In this problem we choose past or to.", "Minute hand on 9 is quarter to: quarter to 7.", ["Minute hand: 9.", "Circle quarter to 7."],
          "Read both choices aloud.", "Point to the left side of the clock: to.", "Circling quarter past 6. Response: “Which side is the minute hand on?”",
          tell="“Right side: past. Left side: to.”", tools=[CLK(6, 45)]),
        N("In this problem we draw quarter to 9.", "★★ Minute hand to 9; hour hand nearly at 9, between 8 and 9.", ["Long hand to 9.", "Short hand nearly at 9."],
          "Frame: “Long hand to 9. Short hand nearly at 9.”", "Set a pupil clock first.", "Short hand past 9. Response: “Quarter TO 9: not there yet.”",
          tell="“The short hand is nearly at 9.”", tools=[CLK(8, 45)]),
        N("In this problem we choose the right time.", "★★ Minute hand on 3, hour hand just past 11: quarter past 11.", ["Minute hand: 3, past.", "Hour hand: just past 11.", "Circle a."],
          "Read the 3 choices aloud.", "A pupil clock set to the time.", "Circling b. Response: “Is the minute hand on the past side?”",
          tell="“Check both hands.”", tools=[CLK(11, 15)]),
        N("In this problem we circle all the quarter past clocks.", "★★ Quarter past has the minute hand on 3: A and C.", ["Look at each minute hand.", "On 3: A and C.", "Circle A and C."],
          "Read: “all” means more than one.", "Point to each long hand.", "Circling B (on 9). Response: “9 is quarter to.”",
          tell="“There can be more than one answer.”", tools=[CLK(1, 15), CLK(7, 15)]),
        N("In this problem we order 3 times.", "★★★ Quarter to 4 comes before 4 o’clock; quarter past 4 comes after.",
          ["Quarter to 4: before 4.", "Then 4 o’clock.", "Then quarter past 4.", "Write them in order."], "Frame: “Quarter to 4 is earlier than 4 o’clock.”",
          "Turn a geared clock from quarter to 4 on to quarter past 4.", "Putting quarter past 4 first. Response: “Is quarter to 4 before or after 4 o’clock?”",
          tell="“Quarter to 4 is before 4 o’clock.”", reveals="Orders past and to times. Skip if overloaded.", tools=[CLK(3, 45), CLK(4, 15)]),
        N("In this problem Jo says quarter past 9. We explain why Jo is wrong.", "★★★ The minute hand points to 9 and the hour hand is nearly at 4: quarter to 4. Jo swapped the hands.",
          ["Minute hand: 9, quarter to.", "Hour hand: nearly at 4.", "Write 4 and 9."], "Frame: “It is quarter to 4 because the minute hand points to 9.”",
          "Set the time on a pupil clock.", "Writing 9. Response: “Which hand tells the hour?”", tell="“Use because in your answer.”",
          reveals="Explains with both hands. Skip if overloaded.", tools=[CLK(3, 45)]),
    ],
    "exit": [
        N("In this problem we draw quarter past 3.", "Minute hand to 3; hour hand just past 3.", ["Draw the long hand to 3.", "Draw the short hand just past 3."],
          "Read the question aloud.", "Read aloud; no prompting.", "Long hand to 9. Note it.", reveals="Shows quarter past correctly."),
        N("In this problem we read quarter to 9.", "Minute hand on 9: quarter to; hour hand nearly at 9.", ["Circle quarter to.", "Write 9."],
          "Read the question aloud.", "Read aloud.", "Writing quarter past 8. Note it.", reveals="Reads “to” and the next hour."),
    ],
})
finish36(L)
