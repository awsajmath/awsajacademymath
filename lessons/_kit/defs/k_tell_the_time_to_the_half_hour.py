"""Kindergarten · Tell the time to the half hour.
Sources: WRM Y1 Summer Block 6 (Time) Step 6 teaching slides, worksheet, answers, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). Kindergarten support-block lesson. Half past: the minute hand points to 6 and the hour hand is
HALFWAY between two numbers; read the number it has just passed (between 1 and 2: half past 1). Read, match and show half
past. No minutes past or digital times. Pictures are our own big clocks and a 1 to 12 number line with a halfway arrow.
Year build yb43 (24 Nov)."""
import svg
from defs._yb43 import (N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, nc, W, calc, mc, choices, group, named, clk, blank,
                        clocks, line12, pick, CLK, svgw, shape)
from defs._yb40 import turn


def one(kind, s=120):
    return nc(svgw(s + 10, s + 10, shape(kind, 5 + s / 2, 5 + s / 2, s)))


HP = fr("It is half past {B}.")
BETW = fr("The hour hand is between {B} and {B}.")

# picture fixes (4 Dec, Tim): every clock is the ONE shared clock (clock.py), at least 3.5 cm on paper
from defs._k_picfix import kclk as clk, kblank as blank, kclocks as clocks  # noqa: E402

WARM4 = [
    Wm(wq("Count the balls.", nc(group("ball", 8, s=56, per=4)), "{B}"), "8", "Count the balls.", "Counting", "fluency"),
    Wm(wq("Circle the turn.", turn("up", 0.5, s=150)) + f'<p class="frame">{pick("quarter turn", "half turn")}</p>', "half turn",
       "Is it a quarter turn or a half turn?", "Position", "last week"),
    Wm(wq("Circle the <b>bigger</b> number.") + choices([9, 4]), "9", "Circle the bigger number: 9 or 4.", "Compare", "last month"),
    calc("6 + 2 =", "8", "Addition", "last month"),
]


L = dict(
    id="K_Tell_the_time_to_the_half_hour", warm_h=30, check_h=48,
    tools=["clock", "numberline", "timer"],
    grade="Kindergarten",
    title="Tell the time to the half hour",
    ican="I can tell the time to half past the hour.",
    ccss="1.MD.B.3",
    wrm="WRM Year 1 · Summer Block 6 · Step 6",
    prereq=[
        dict(q=wq("Write the hour.", clk(4, 0, r=56), "{B}"), a="4 (4 o’clock)", slide="What time is it? ___ o’clock"),
        dict(q=wq("Is the minute hand long or short? Circle.", clk(3, 0, r=56, ticks=False)) + f'<p class="frame">{pick("long", "short")}</p>', a="long",
             slide="Which is the minute hand: the long hand or the short hand?"),
        dict(q=wq("The arrow is halfway between 5 and", line12(5.5, unit=40, fs=24, lo=3, hi=8), "{B}"), a="6", slide="The arrow is halfway between 5 and ___."),
    ],
    intro=dict(
        vocab=[("half past", "the minute hand points to 6"), ("halfway", "in the middle"), ("hour hand", "the short hand")],
        svg=svg.side_by_side(clk(1, 30, r=88), line12(1.5, unit=34, fs=22), gap=30),
        rule="The minute hand points to 6. The hour hand is halfway between 1 and 2. It has just passed 1. It is half past 1.",
        stem="The hour hand is halfway between ___ and ___. The time is half past ___.",
    ),
    ido=[
        dict(wide=True, prompt="What time is it?", svg=clk(1, 30), work=frs("The hour hand is between {B} and {B}.", "It is half past {B}."),
             a="1 and 2; half past 1", notes="The long hand is on 6: half past. The short hand is between 1 and 2. It has passed 1: half past 1."),
        dict(wide=True, prompt="What time is it?", svg=clk(7, 30), work=HP, a="7",
             notes="Between 7 and 8. Read the number it has passed: 7. Half past 7, not half past 8."),
    ],
    wedo=[
        dict(wide=True, prompt="Circle the clock that shows half past 3.", svg=clocks([(3, 30), (3, 0), (4, 30)]), work=choices(["A", "B", "C"]), a="A",
             notes="B is 3 o’clock (long hand on 12). C is half past 4. A: long hand on 6, short hand between 3 and 4."),
        dict(prompt="What time is it?", svg=clk(9, 30), work=HP, a="9", notes="Long hand on 6: half past. Short hand between 9 and 10: half past 9."),
        dict(prompt="Draw the hands. Show half past 2.", svg=blank(), a="minute hand to 6; hour hand halfway between 2 and 3",
             notes="Long hand to 6. Short hand halfway between 2 and 3, not on the 2."),
        dict(wide=True, prompt="Jassim says: “It is half past 2.” Circle True or False.", svg=clk(1, 30), work=TF + HP, a="False. It is half past 1.",
             notes="The short hand is between 1 and 2. It has passed 1, not 2: half past 1."),
    ],
    youdo=[
        dict(stars=1, prompt="What time is it?", svg=clk(4, 30), work=HP, a="4"),
        dict(stars=1, prompt="What time is it?", svg=clk(10, 30), work=HP, a="10"),
        dict(stars=1, wide=True, prompt="Circle the time.", svg=clk(6, 30), work=f'<p class="frame">{pick("6 o’clock", "half past 6")}</p>', a="half past 6"),
        dict(stars=2, prompt="Draw the hands. Show half past 5.", svg=blank(), a="minute hand to 6; hour hand halfway between 5 and 6"),
        dict(stars=2, wide=True, prompt="Circle the clock that shows half past 8.", svg=clocks([(8, 0), (9, 30), (8, 30)]), work=choices(["A", "B", "C"]), a="C"),
        dict(stars=2, wide=True, prompt="At half past, where does the minute hand point? Circle.", work=choices(["12", "6", "3"]), a="6"),
        dict(stars=3, wide=True, prompt="Nouf draws half past 11. Is it right? Circle True or False.", svg=clk(11, 30, hdeg=330), work=TF,
             a="False. The hour hand must be halfway between 11 and 12."),
        dict(stars=3, wide=True, prompt="Saad wakes up at 7 o’clock. Ali wakes up at half past 7. Who wakes up first?",
             svg=named([clk(7, 0, r=64), clk(7, 30, r=64)], ["Saad", "Ali"], gap=60), work=mc(["Saad", "Ali"]), a="a) Saad"),
    ],
    exit=[
        dict(wide=True, prompt="What time is it?", svg=clk(8, 30), work=HP, a="8"),
        dict(wide=True, prompt="Draw the hands. Show half past 11.", svg=blank(), a="minute hand to 6; hour hand halfway between 11 and 12"),
    ],
)
L["student_intro"] = "In this lesson we will tell the time to half past. At half past the long hand points to 6."
finish_warm(L, WARM4, "Touch each ball once; turn your arm a half turn; build towers of 9 and 4 cubes; count on 2 from 6 with cubes.")

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 6 · Step 6 · Tell the time to the half hour"
L["guide_url"] = "https://drive.google.com/file/d/13j13HL7kXHrQ0PJ6RGqbUCTgGWujb9cJ/view"
L["guide"] = guide(
    one="At half past the minute hand points to 6 and the hour hand is halfway between two numbers; we read the number it has passed: “The hour hand is halfway between ___ and ___. The time is half past ___.”",
    dnm="read the EARLIER number (between 1 and 2: half past 1, not 2). At half past the hour hand is not on a number.",
    model="A geared clock (turn the long hand halfway around: the short hand moves halfway); a 1 to 12 number line with an arrow halfway.",
    avoid="Minutes past, digital times, “quarter”. Leaving the hour hand on a number.",
    strands=["counting (fluency)", "position (last week)", "compare (last month)", "addition (last month)"],
    checks=["4 o’clock.", "The long hand is the minute hand.", "Halfway between 5 and 6."],
    gate="if “halfway between two numbers” is not secure, run the instructional assistant pre-teach number line first (halfway between 5 and 6, 9 and 10).",
    vocab=[("half past", "the minute hand points to 6"), ("halfway", "in the middle"), ("hour hand", "the short hand")],
    words=["“Where is the long hand? On 6: half past.”", "“The short hand is between which 2 numbers?”",
           "“Which number has it just passed?”", "“It is half past ___.”"],
    routine="Point to the long hand (6: half past), point to the short hand (between 2 numbers), say the earlier number.",
    route=["Recap o’clock: long hand on 12.", "Show halfway on a number line (between 1 and 2).", "Show the short hand halfway between 1 and 2.",
           "Say the stem: halfway between 1 and 2, half past 1.", "Add the long hand: it points to 6.", "Read the earlier number, then show and draw half past."],
    ido_watch=["<b>Says half past 2 for half past 1:</b> “Which number has the hour hand passed? 1.”",
               "<b>Puts the long hand on 12:</b> “At half past, the long hand points to 6.”"],
    talk="Partner A sets a student clock to half past. Partner B says “The hour hand is halfway between ___ and ___. The time is half past ___.” Swap.",
    wedo_watch=["<b>Agrees with Jassim:</b> “Point to the 2 numbers. Which one has it passed?”",
                "<b>Draws the hour hand on the number:</b> “Halfway: in the middle of the 2 numbers.”"],
    stuck="Turn a geared clock slowly from 2 o’clock to half past 2. Watch the short hand move halfway.",
    indep="Check every student's first ★ problem within 2 minutes. Keep student clocks on the tables. Read each question aloud.",
    skip="Protect: read half past and draw it. Leave Nouf's clock and the wake-up problem (★★★) until reading is secure.",
    exits=["Half past 8: reads the earlier number and the minute hand on 6.", "Half past 11: long hand to 6, short hand halfway between 11 and 12."],
    show="Show half past 1. Mo says “half past 2”. “Who is right? How do you know?” (Half past 1: the hour hand has passed 1.)",
    stems="“The hour hand is halfway between ___ and ___.” “The minute hand points to 6.” “The time is half past ___.”",
    support="A geared demo clock, student clocks, a 1 to 12 number line.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: half past, halfway, hour hand.",
                      point="When the long hand has gone half way around (to 6), the short hand has gone half way to the next number. So it is half past the number it has passed.",
                      ell="Point to the middle of 2 fingers: “halfway.” Point the long hand to 6: “half past.” Students echo.",
                      student="“The hour hand is halfway between 1 and 2. The time is half past 1.” Rehearse: choral, partner, on your own.",
                      tier2="Use a geared clock. Turn the long hand from 12 to 6 and watch the short hand move halfway.")

attach(L, {
    "prereq": [
        N("In this problem we read 4 o’clock.", "Long hand on 12: o’clock. Short hand on 4.", ["Long hand: 12.", "Short hand: 4.", "Write 4."],
          "Frame: “It is 4 o’clock.”", "A student clock set to 4 o’clock.", "Writing 12. Response: “The short hand tells the hour.”", tools=[CLK(4)]),
        N("In this problem we find the minute hand.", "The minute hand is the long hand.", ["Find the long hand.", "Circle long."],
          "Frame: “The minute hand is long.”", "Lay 2 pencils side by side.", "Circling short. Response: “The minute hand is the long hand.”", tools=[CLK(3)]),
        N("In this problem we find halfway between 5 and 6.", "Halfway is in the middle of 2 numbers.", ["Find 5 and 6.", "The arrow is in the middle.", "Write 6."],
          "Frame: “It is halfway between 5 and 6.”", "Walk along a floor number line and stop halfway.", "Writing 5. Response: “5 and what?”",
          stuck="Gate: if halfway is not secure, run the instructional assistant pre-teach number line first."),
    ],
    "ido": [
        N("In this problem we read half past 1.", "The long hand has gone half way around, to 6. The short hand has gone half way from 1 to 2. It has passed 1, so it is half past 1.",
          ["Long hand: 6, half past.", "Short hand: between 1 and 2.", "It has passed 1.", "Write 1 and 2, then 1."],
          "Point to each hand as you name it. Frame: “The hour hand is halfway between 1 and 2. The time is half past 1.”", "Turn a geared clock from 1 o’clock to half past 1.",
          "Saying half past 2. Response: “Which number has it passed?”", say="“Where is the long hand? Where is the short hand?”",
          student="“The hour hand is halfway between 1 and 2. The time is half past 1.”", tools=[CLK(1, 30)]),
        N("In this problem we read half past 7.", "The short hand is between 7 and 8. It has passed 7: half past 7.",
          ["Long hand: 6.", "Short hand: between 7 and 8.", "Read the number it passed: 7.", "Write 7."], "Frame: “It is half past 7.”",
          "Put a finger on 7, then slide to the short hand.", "Writing 8. Response: “It has not reached 8 yet.”", tools=[CLK(7, 30)]),
    ],
    "wedo": [
        N("In this problem we find half past 3.", "Half past has the long hand on 6; then the short hand must be between 3 and 4.",
          ["Find the long hands on 6: A and C.", "A: between 3 and 4.", "C: between 4 and 5.", "Circle A."],
          "Partner talk: “The long hand points to ___.”", "Set half past 3 on a student clock and compare.", "Circling B (3 o’clock). Response: “Where is the long hand at half past?”",
          tools=[CLK(3, 30)]),
        N("In this problem we read half past 9.", "Long hand on 6; short hand between 9 and 10, passed 9.", ["Long hand: 6.", "Short hand: between 9 and 10.", "Write 9."],
          "Frame: “It is half past 9.”", "Point to 9 and 10.", "Writing 10. Response: “Which number did it pass?”", tools=[CLK(9, 30)]),
        N("In this problem we draw half past 2.", "Long hand to 6; short hand halfway between 2 and 3.", ["Long hand to 6.", "Short hand between 2 and 3."],
          "Frame: “Long hand to 6. Short hand between 2 and 3.”", "Set a student clock, then draw.", "Short hand on 2. Response: “Halfway: in the middle of 2 and 3.”",
          tools=[CLK(2, 30)]),
        N("In this problem Jassim says half past 2.", "The short hand is between 1 and 2: it has passed 1. So it is half past 1, and Jassim is wrong.",
          ["Short hand: between 1 and 2.", "It passed 1.", "Circle False.", "Write 1."], "Frame: “Jassim is wrong. It is half past 1.”",
          "Turn a geared clock from 1 o’clock.", "Circling True. Response: “Has it reached 2 yet?”", tools=[CLK(1, 30)]),
    ],
    "youdo": [
        N("In this problem we read half past 4.", "Long hand on 6; short hand between 4 and 5.", ["Long hand: 6.", "Short hand: passed 4.", "Write 4."],
          "Frame: “It is half past 4.”", "A student clock beside the sheet.", "Writing 5. Response: “Which number did it pass?”",
          tell="“Read the number the short hand has passed.”", tools=[CLK(4, 30)]),
        N("In this problem we read half past 10.", "Long hand on 6; short hand between 10 and 11.", ["Long hand: 6.", "Short hand: passed 10.", "Write 10."],
          "Frame: “It is half past 10.”", "A student clock beside the sheet.", "Writing 11. Response: “Has it reached 11?”",
          tell="“Look for the long hand on 6 first.”", tools=[CLK(10, 30)]),
        N("In this problem we choose 6 o’clock or half past 6.", "The long hand points to 6, so it is half past, not o’clock.", ["Long hand: 6.", "Circle half past 6."],
          "Read both choices aloud.", "Point to the long hand.", "Circling 6 o’clock. Response: “Is the long hand on 12?”",
          tell="“Check the long hand: 12 or 6?”", tools=[CLK(6, 30)]),
        N("In this problem we draw half past 5.", "★★ Long hand to 6; short hand halfway between 5 and 6.", ["Long hand to 6.", "Short hand between 5 and 6."],
          "Frame: “Long hand to 6. Short hand between 5 and 6.”", "Set a student clock, then draw.", "Short hand on 5. Response: “Halfway.”",
          tell="“The short hand goes in the middle.”", tools=[CLK(5, 30)]),
        N("In this problem we find half past 8.", "★★ Long hand on 6 and short hand between 8 and 9: C.", ["Long hand on 6: B and C.", "C: between 8 and 9.", "Circle C."],
          "Read the question aloud.", "Set half past 8 on a student clock.", "Circling A (8 o’clock). Response: “Where is the long hand?”",
          tell="“Check both hands.”", tools=[CLK(8, 30)]),
        N("In this problem we say where the minute hand points at half past.", "★★ Half way around the clock is 6.", ["Think: half past.", "Circle 6."],
          "Read the choices aloud.", "Turn a clock half way around.", "Circling 12. Response: “12 is o’clock.”",
          tell="“Half way around the clock.”", tools=[CLK(12, 30)]),
        N("In this problem Nouf draws half past 11.", "★★★ Nouf left the short hand on 11. At half past it must be halfway between 11 and 12: false.",
          ["Long hand: 6. Good.", "Short hand: on 11. Not halfway.", "Circle False."], "Frame: “It is false. The hour hand must be between 11 and 12.”",
          "Set half past 11 on a geared clock and compare.", "Circling True. Response: “Where is the short hand at half past?”",
          tell="“Check the short hand.”", reveals="Knows the hour hand moves halfway. Skip if overloaded.", tools=[CLK(11, 30)]),
        N("In this problem we compare wake-up times.", "★★★ 7 o’clock comes before half past 7, so Saad wakes up first.",
          ["Saad: 7 o’clock.", "Ali: half past 7.", "7 o’clock is earlier.", "Circle Saad."], "Frame: “7 o’clock is earlier than half past 7.”",
          "Turn a geared clock from 7 o’clock to half past 7.", "Circling Ali. Response: “Which comes first?”",
          tell="“Half past 7 is after 7 o’clock.”", reveals="Orders o’clock and half past. Skip if overloaded.", tools=[CLK(7, 30)]),
    ],
    "exit": [
        N("In this problem we read half past 8.", "Long hand on 6; short hand passed 8.", ["Read both hands.", "Write 8."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 9. Note it.", reveals="Reads the earlier number and the minute hand on 6."),
        N("In this problem we draw half past 11.", "Long hand to 6; short hand halfway between 11 and 12.", ["Draw the long hand to 6.", "Draw the short hand between 11 and 12."],
          "Read the question aloud.", "Read aloud.", "Short hand on 11 or 12. Note it.", reveals="Shows half past accurately."),
    ],
})


# ---- 26 Nov additions: visual / concrete support card on every problem, warm-up teacher wording and tools
def _hp(h, task="read"):
    """support: half past h on a geared clock and a 1 to 12 line."""
    n = h % 12 + 1
    con = [f"Set a geared clock to {h} o’clock.", "Turn the long hand half way around, to 6.", f"Watch the short hand move to halfway between {h} and {n}."]
    if task == "draw":
        con.append("Copy the hands onto the paper clock.")
    vis = [f"Draw a 1 to 12 number line. Mark halfway between {h} and {n}.", f"The short hand has passed {h}, but not reached {n}.",
           ("Draw the long hand to 6 and the short hand in the middle of " + f"{h} and {n}." if task == "draw" else f"Say: half past {h}.")]
    return dict(concrete=con, visual=vis, say=f"“The long hand points to 6: half past. The short hand has passed {h}. It is half past {h}.”",
                ideas="Fold a paper plate clock in half: the fold goes through 12 and 6. Half way around is 6.",
                tools=[CLK(h, 30), {"k": "numberline", "from": 1, "to": 12, "labels": "all", "marks": [h + 0.5]}])


_SUP = {
    "prereq": [dict(concrete=["Set a student clock to 4 o’clock.", "Long hand on 12, short hand on 4.", "Read the short hand: 4."],
                    visual=["Point to the short hand. Follow it to the number: 4."], say="“Long hand on 12: o’clock. Short hand on 4: 4 o’clock.”", tools=[CLK(4)]),
               dict(concrete=["Lay a long pencil and a short pencil side by side.", "The long one is the minute hand.", "Point to the long hand on a student clock."],
                    visual=["Trace the long hand in red.", "Circle long."], say="“The minute hand is the long hand.”", tools=[CLK(3)]),
               dict(concrete=["Walk from 5 to 6 on a floor number line.", "Stop in the middle.", "You are halfway between 5 and 6."],
                    visual=["Point to 5 and 6 on the line.", "The arrow is in the middle: write 6."], say="“Halfway between 5 and 6.”",
                    tools=[{"k": "numberline", "from": 3, "to": 8, "labels": "all", "marks": [5.5]}])],
    "ido": [_hp(1), _hp(7)],
    "wedo": [dict(_hp(3), visual=["Look for the long hand on 6: A and C.", "A: short hand between 3 and 4.", "Circle A."]), _hp(9), _hp(2, "draw"),
             dict(_hp(1), say="“The short hand has passed 1, not 2. It is half past 1. Jassim is wrong.”")],
    "youdo": [_hp(4), _hp(10), dict(_hp(6), visual=["Is the long hand on 12 or on 6?", "On 6: half past.", "Circle half past 6."]), _hp(5, "draw"),
              dict(_hp(8), visual=["Look for the long hand on 6: B and C.", "C: short hand between 8 and 9.", "Circle C."]),
              dict(concrete=["Turn the long hand of a clock from 12 half way around.", "Where does it stop? 6."], visual=["Draw a clock. Fold it in half from 12.", "The fold goes through 6."],
                   say="“Half way around the clock is 6.”", tools=[CLK(12, 30)]),
              dict(_hp(11), concrete=["Set a geared clock to half past 11.", "Compare with Nouf's clock: Nouf's short hand is on 11.", "At half past it must be between 11 and 12: False."],
                   say="“The long hand points to 6: half past. At half past 11, the short hand is halfway between 11 and 12. This short hand points right at 11, so it is false.”"),
              dict(concrete=["Set one clock to 7 o’clock and one to half past 7.", "Turn a clock from 7 o’clock: half past 7 comes after.", "Saad wakes up first."],
                   visual=["Draw a time line: 7 o’clock, then half past 7.", "The first one on the line is earlier."], say="“7 o’clock comes before half past 7. Saad is first.”",
                   tools=[{"k": "clock", "time": "7:00", "to": "7:30"}])],
    "exit": [_hp(8), _hp(11, "draw")],
}
for _sec, _lst in _SUP.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _s in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + gd(support=_s)

L["warm4_guides"] = [
    gd(intro="In this box we count balls.", steps=["Touch each ball once.", "Count 4, then 4 more: 8.", "Write 8."], point="2 rows of 4 make 8. The last number is how many.",
       ell="Frame: “There are 8 balls.”", tier2="Put a counter on each ball.", watch="Counting a ball twice. Response: “Touch each one once.”",
       tools=[{"k": "objects", "kind": "ball", "n": 8}],
       support=dict(concrete=["Put a counter on each ball.", "Move them to a ten frame: 8."], visual=["Cross each ball as you count."], say="“4 and 4 make 8.”",
                    tools=[{"k": "tenframe", "count": 8}])),
    gd(intro="In this box we name the turn.", steps=["The arrow starts up.", "It ends down.", "Up to down is a half turn."], point="A half turn faces the opposite way.",
       ell="Frame: “It is a half turn.”", tier2="Stand up and turn to face the back wall.", watch="Circling quarter turn. Response: “A quarter turn faces the side.”",
       tools=[{"k": "turns", "start": "up", "turn": "half", "end": True, "hide": True}],
       support=dict(concrete=["Stand facing the board.", "Turn to face the back wall: a half turn."], visual=["Draw the arrow up, then down.", "Half way around: a half turn."],
                    say="“Up to down is a half turn.”", tools=[{"k": "turns", "start": "up", "turn": "half"}])),
    gd(intro="In this box we compare 9 and 4.", steps=["Read 9 and 4.", "Which comes later when we count?", "Circle 9."], point="9 comes after 4, so 9 is bigger.",
       ell="Frame: “9 is bigger than 4.”", tier2="Build towers of 9 and 4 cubes.", watch="Circling 4. Response: “Which tower is taller?”",
       tools=[{"k": "compare", "a": 9, "b": 4}],
       support=dict(concrete=["Build towers of 9 and 4 cubes.", "The taller tower is 9."], visual=["Draw 9 dots and 4 dots. Match them: 9 has more."],
                    say="“9 is bigger than 4.”", tools=[{"k": "compare", "a": 9, "b": 4}])),
    gd(intro="In this box we add 6 and 2.", steps=["Start at 6.", "Count on 2: 7, 8.", "Write 8."], point="Count on from the bigger number: 6, then 7, 8.",
       ell="Frame: “6 + 2 = 8.”", tier2="6 cubes and 2 more.", watch="Writing 7 (counted on 1). Response: “Count on 2: 7, 8.”",
       tools=[{"k": "numberline", "from": 0, "to": 10, "labels": "all", "jumps": [[6, 7, ""], [7, 8, ""]]}],
       support=dict(concrete=["Put 6 counters on a ten frame.", "Add 2 more.", "Count: 8."], visual=["Ring 6 on a number line.", "Draw 2 jumps: 7, 8."],
                    say="“6 and 2 more is 8.”", tools=[{"k": "tenframe", "count": 8}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Telling time to the half hour is Grade 1 (1.MD.B.3)."

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Half past: the geared clock at that time (the long hand half way around to 6, the short hand halfway between the
# hours) first; the hours as a 1 to 12 number line with the halfway point marked (the short hand has passed 3 but not
# reached 4) second; a circle cut in half with one half shaded (the long hand has gone half way around) third.
# Which is first: a time line from the o'clock to the half past (planned timeline).
from lessons import set_best, set_support_tools  # noqa: E402
CL = lambda h, m=30: {"k": "clock", "time": f"{h}:{m:02d}"}
HL = lambda h: {"k": "numberline", "from": 1, "to": 12, "labels": "all", "marks": [h + 0.5] if h < 12 else [12]}
HALF = {"k": "fractioncircles", "den": 2, "shaded": 1}
HP = lambda h: [CL(h), HL(h), HALF]
set_best(L, {
    "warm": [
        [{"k": "countmat", "n": 8, "kind": "ball", "layout": "scatter"}, {"k": "objects", "kind": "ball", "n": 8}, {"k": "tenframe", "count": 8}],
        [{"k": "turns", "start": "up", "turn": "half", "end": True, "hide": True}, {"k": "turns", "start": "up", "turn": "quarter"}, HALF],
        [{"k": "compare", "a": 9, "b": 4}, {"k": "cube", "towers": [9, 4]}, {"k": "matchline", "a": 9, "b": 4, "kind_a": "counter", "kind_b": "counter", "spread": "even"}],
        [{"k": "numberline", "from": 0, "to": 10, "labels": "all", "jumps": [[6, 7, ""], [7, 8, ""]], "marks": [{"at": 8, "show": "?", "answer": 8}]}, {"k": "tenframe", "count": 6, "count2": 2}, {"k": "fingers", "n": 8}],
    ],
    "prereq": [
        [CL(4, 0), {"k": "numberline", "from": 1, "to": 12, "labels": "all", "marks": [4]}],
        [CL(3, 0), {"k": "unitmeasure", "mode": "length", "items": [{"name": "minute hand", "len": 8, "color": "red"}, {"name": "hour hand", "len": 5, "color": "blue"}]}],
        [{"k": "numberline", "from": 3, "to": 8, "labels": "all", "marks": [5.5]}, {"k": "numbertrack", "from": 3, "to": 8, "marker": 5}],
    ],
    "ido": [HP(1), HP(7)],
    "wedo": [HP(3), HP(9), HP(2), [CL(1), HL(1), CL(2)]],
    "youdo": [HP(4), HP(10), [CL(6), CL(6, 0), HL(6)], HP(5), HP(8), [CL(12), HALF, {"k": "clock", "time": "12:00", "to": "12:30"}], [CL(11), HL(11), CL(11, 0)],
              [{"k": "timeline", "start": "7:00", "end": "7:30", "ticks": 30}, {"k": "clock", "time": "7:00", "to": "7:30"}, CL(7)]],
    "exit": [HP(8), HP(11)],
})
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 8}, {"k": "objects", "kind": "ball", "n": 8}),
        ({"k": "turns", "start": "up", "turn": "half"}, HALF),
        ({"k": "cube", "towers": [9, 4]}, {"k": "matchline", "a": 9, "b": 4, "kind_a": "counter", "kind_b": "counter", "spread": "even"}),
        ({"k": "tenframe", "count": 6, "count2": 2}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "jumps": [[6, 7, ""], [7, 8, ""]]}),
    ],
    "prereq": [(CL(4, 0), CL(4, 0)), ({"k": "unitmeasure", "mode": "length", "items": [{"name": "long pencil", "len": 8, "color": "blue"}, {"name": "short pencil", "len": 5, "color": "red"}]}, CL(3, 0)),
               ({"k": "numbertrack", "from": 3, "to": 8, "marker": 5}, {"k": "numberline", "from": 3, "to": 8, "labels": "all", "marks": [5.5]})],
    "ido": [(CL(1), HL(1)), (CL(7), HL(7))],
    "wedo": [(CL(3), HL(3)), (CL(9), HL(9)), (CL(2), HL(2)), (CL(1), HL(1))],
    "youdo": [(CL(4), HL(4)), (CL(10), HL(10)), (CL(6), HL(6)), (CL(5), HL(5)), (CL(8), HL(8)), (CL(12), HALF), (CL(11), HL(11)),
              ({"k": "clock", "time": "7:00", "to": "7:30"}, {"k": "timeline", "start": "7:00", "end": "7:30", "ticks": 30})],
    "exit": [(CL(8), HL(8)), (CL(11), HL(11))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many balls with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'countmat', 'n': 8, 'kind': 'ball', 'layout': 'scatter'}),
        dict(mode='hold_up', card='word', prompt='Show the card for the turn.', choices=['quarter turn', 'half turn', 'three-quarter turn', 'full turn'], answer='half turn', correct_when='Shows half turn: half turn', tool={'k': 'turns', 'start': 'up', 'turn': 'half', 'end': True, 'hide': True}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[9, 4], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'compare', 'a': 9, 'b': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'all', 'jumps': [[6, 7, ''], [7, 8, '']], 'marks': [{'at': 8, 'show': '?', 'answer': 8}]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 (4 o’clock)', tool={'k': 'clock', 'time': '4:00'}),
        dict(mode='hold_up', card='word', prompt='Show the long card or the short card.', choices=['long', 'short'], answer='long', correct_when='Shows long: long', tool={'k': 'clock', 'time': '3:00'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[5, 6, 7], answer=6, correct_when='Points to or taps 6: 6', tool={'k': 'numberline', 'from': 3, 'to': 8, 'labels': 'all', 'marks': [5.5]}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me the time.', frame='It is half past ___.', correct_when='Says it: 1 and 2; half past 1', tool={'k': 'clock', 'time': '1:30'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'clock', 'time': '7:30'}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the clock that shows half past 3.', at=1, correct_when='Points to A', tool={'k': 'clock', 'time': '3:30'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'clock', 'time': '9:30'}),
        dict(mode='build', prompt='Use the clock hands to show half past 2.', correct_when='Builds it: minute hand to 6; hour hand halfway between 2 and 3', tool={'k': 'clock', 'time': '2:30'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Jassim right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. It is half past 1.', tool={'k': 'clock', 'time': '1:30'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'clock', 'time': '4:30'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'clock', 'time': '10:30'}),
        dict(mode='tap', card='word', prompt='Point to the right time.', choices=['half past 5', 'half past 6', 'half past 7'], answer='half past 6', correct_when='Points to or taps half past 6', tool={'k': 'clock', 'time': '6:30'}),
        dict(mode='build', prompt='Use the clock hands to show half past 5.', correct_when='Builds it: minute hand to 6; hour hand halfway between 5 and 6', tool={'k': 'clock', 'time': '5:30'}),
        dict(mode='point', prompt='Point to the clock that shows half past 8.', at=3, correct_when='Points to C', tool={'k': 'clock', 'time': '8:30'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'clock', 'time': '12:30'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. The hour hand must be halfway between 11 and 12.', tool={'k': 'clock', 'time': '11:30'}),
        dict(mode='point', prompt='Point to the answer.', correct_when='Points to a) Saad', tool={'k': 'clock', 'time': '7:00', 'to': '7:30'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'clock', 'time': '8:30'}),
        dict(mode='build', prompt='Use the clock hands to show half past 11.', correct_when='Builds it: minute hand to 6; hour hand halfway between 11 and 12', tool={'k': 'clock', 'time': '11:30'}),
    ],
})
