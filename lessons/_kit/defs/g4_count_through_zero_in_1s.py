"""Grade 4 · Count through zero in 1s (support-block lesson).
Sources: WRM Y5 Summer Block 4 (Negative numbers) Step 2 teaching slides, worksheet, TA pre-teach, true or false and
its Guide D teaching guide (Curriculum Hub). Count forwards and backwards through zero in 1s on a number line:
“... 2, 1, 0, −1, −2 ...”. Zero is always included; after 0 going down comes −1 (never a mirror of the start). The line
can be horizontal or vertical (a thermometer). Money in Qatari riyals (QR). Test formats: circle 1 answer (a, b, c),
True / False, "Explain". Pictures are our own: number lines through zero, number tracks, thermometers in °C.
Year build yb63."""
from defs._yb63 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, choices, TF, wq, Wm, calc, mc, tf_rows,
                        finish, nline, vline, thermo, thermo_h, track, M)

NL = lambda a, b, jumps=None, **k: {"k": "numberline", "from": a, "to": b, **({"jumps": jumps} if jumps else {}), **k}


def back(start, n):
    return [[start - i, start - i - 1, "−1"] for i in range(n)]


def on(start, n):
    return [[start + i, start + i + 1, "+1"] for i in range(n)]


WARM4 = [
    calc("7 × 8 =", "56", "Multiplication", "fluency"),
    Wm(big("1 hour = {B} minutes"), "60", "1 hour = ___ minutes", "Time", "last week"),
    Wm(big("Perimeter of a 6 cm by 4 cm rectangle = {B} cm"), "20", "Perimeter of a 6 cm by 4 cm rectangle = ___ cm", "Perimeter", "last month"),
    calc("615 − 238 =", "377", "Subtraction", "last term"),
]

L = dict(
    id="G4_Count_through_zero_in_1s", warm_h=30, check_h=46,
    tools=["numberline", "numbertrack", "coins"],
    grade="Grade 4",
    title="Count through zero in 1s",
    ican="I can count forwards and backwards through zero in 1s.",
    ccss="",
    wrm="WRM Year 5 · Summer Block 4 · Step 2",
    prereq=[
        dict(q=wq("Count back. Write the missing number.", track([5, 4, 3, 2, None])), a="1", slide="Count back: 5, 4, 3, 2, ___"),
        dict(q=f'Circle the smaller number.{choices([6, 2])}', a="2", slide="Circle the smaller number: 6 or 2."),
        dict(q=big("1 less than 1 is {B}"), a="0", slide="1 less than 1 is ___"),
    ],
    intro=dict(
        vocab=[("negative number", "a number less than 0, like −3"), ("positive number", "a number greater than 0"),
               ("zero", "0 is between the positive and negative numbers")],
        svg=nline(-5, 5, w=560),
        rule="Count down: 2, 1, 0, −1, −2. Never skip 0. Say “negative 2”.",
        stem="One less than ___ is ___. After 0 comes −1.",
    ),
    ido=[
        dict(prompt="Count back from 3 to −3.", svg=nline(-5, 5, w=560, jumps=[(3, 2), (2, 1), (1, 0), (0, -1), (-1, -2), (-2, -3)]),
             work=big(f"3, 2, 1, 0, {{B}}, {{B}}, {M}3"), a="−1, −2",
             notes="Jump back 1 each time. Land on 0. Keep going: negative 1, negative 2, negative 3."),
        dict(prompt="The temperature is 2 °C. It gets 4 degrees colder. What is the temperature now?",
             svg=thermo_h(2, lo=-6, hi=6), work=fr("The temperature is {B} °C."), a="−2 °C",
             notes="Count down the thermometer 4 marks from 2: 1, 0, −1, −2. Colder means down."),
    ],
    wedo=[
        dict(prompt="Write the missing numbers.", svg=track([2, 1, None, None, -2, -3]), a="0, −1",
             notes="2, 1, then 0. After 0 comes −1. Do not skip 0."),
        dict(prompt="Count on from −4 to 2. Write the missing numbers.", svg=track([-4, None, -2, None, 0, None, 2]), a="−3, −1, 1",
             notes="Counting on: the numbers get greater. −4, −3, −2, −1, 0, 1, 2."),
        dict(prompt="Jassim counts back: 3, 2, 1, −1, −2. Circle True or False: Jassim is right.", work=TF,
             a="False. Jassim skipped 0: 3, 2, 1, 0, −1, −2.", notes="Show it on the number line: one less than 1 is 0, not −1."),
        dict(prompt="Write the missing numbers.", svg=vline(-4, 2, blanks=[1, -2], unit=40), a="1 and −2",
             notes="A vertical line works the same way: greater at the top. Count down from 2: 1, 0, −1, −2."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the missing numbers.", svg=track([3, 2, 1, None, None, -2]), a="0, −1"),
        dict(stars=1, prompt="Write the missing numbers.", svg=nline(-5, 3, w=560, blanks=[-1, -4]), a="−1 and −4"),
        dict(stars=1, prompt="Count on. Write the missing numbers.", svg=track([-5, -4, None, -2, None, 0]), a="−3, −1"),
        dict(stars=2, prompt="Continue the count.", svg=track([-6, -7, -8, -9, None, None]), a="−10, −11"),
        dict(stars=2, prompt="It is 1 °C. It gets 5 degrees colder. What is the temperature now?",
             svg=thermo_h(1, lo=-5, hi=2, w=420, fs=30), work=fr("The temperature is {B} °C."), a="−4 °C"),
        dict(stars=2, prompt="Count back 6 from 4. Where do you land? Circle 1 answer.", work=mc([f"{M}2", "2", f"{M}1"]),
             a="a) −2 (4, 3, 2, 1, 0, −1, −2)"),
        dict(stars=3, wide=True, prompt="Circle True or False.",
             work=tf_rows(f"1 less than 0 is {M}1.", f"1 less than {M}3 is {M}2.", f"{M}5 is 5 away from 0."),
             a="True · False (−4) · True"),
        dict(stars=3, wide=True, work=True, multistep=True,
             prompt="Amira has QR 3. She spends QR 5. 1. Count back 5 from 3. 2. Explain what the answer means.",
             a="3, 2, 1, 0, −1, −2: she ends at −2. She owes QR 2."),
    ],
    exit=[
        dict(wide=True, prompt="Write the missing numbers.", svg=track([1, 0, None, None, -3]), a="−1, −2"),
        dict(wide=True, prompt="Count on. Write the missing numbers.", svg=track([-3, None, -1, 0, None]), a="−2, 1"),
    ],
)
L["student_intro"] = "In this lesson we will count forwards and backwards through zero in 1s."
finish_warm(L, WARM4, "Multiplication chart for box 1; a clock for box 2; draw the rectangle for box 3; column method on grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 4 · Step 2 · Count through zero in 1s"
L["guide_url"] = "https://drive.google.com/file/d/1mFwviBO7krh-iBIyzAdiFnflDpX1EKxL/view"
L["guide"] = guide(
    one="Students count forwards and backwards through zero in 1s on a number line, saying “... 2, 1, 0, −1, −2 ...”: zero sits between the positive and the negative numbers.",
    dnm="always land on 0. After 0 going down comes −1, then −2. Never mirror the start (0, −3, −2, −1).",
    model="A number line through 0, horizontal and vertical (a thermometer). Point to each mark as you say it.",
    avoid="Saying “minus 3” (say “negative 3”); writing 3− (write −3). Adding and subtracting negatives (later).",
    strands=["multiplication (fluency)", "time (last week)", "perimeter (last month)", "subtraction (last term)"],
    checks=["Count back to 1: 5, 4, 3, 2, 1.", "Compare: 2 is smaller than 6.", "1 less than 1 is 0."],
    gate="if a student cannot count back to 0 or skips 0, stay with a 0 to 10 line and land a finger on 0 before crossing.",
    vocab=[("negative number", "a number less than 0, like −3"), ("positive number", "a number greater than 0"),
           ("zero", "0 is between the positive and negative numbers")],
    words=["“Count down: 3, 2, 1 ... what comes next?”", "“Don't forget zero. Where is it on the line?”",
           "“After 0 going down, what number?”", "“Say negative 3, not minus 3.”"],
    routine="Find 0, count in 1s, say each number, cross 0, keep going.",
    route=["Count back to 0 on the line.", "Keep going: −1, −2, −3.", "Count on from a negative number to a positive one.",
           "Do it on a vertical line (a thermometer).", "Fill missing numbers; spot Jassim's skipped 0."],
    ido_watch=["<b>Skips 0 (1, −1):</b> “One less than 1 is 0. Then −1.”", "<b>Writes 3−:</b> “The sign goes before the number: −3.”"],
    talk="Partner A points to each mark; partner B says the number. Swap at 0.",
    wedo_watch=["<b>Mirrors after 0 (0, −3, −2):</b> “After 0 comes −1. Count each step.”", "<b>Up means smaller:</b> “Up the thermometer is warmer and greater.”"],
    stuck="Count together landing on 0, then let them take one step at a time.",
    indep="Check every student's first ★ problem within 2 minutes. Number lines on the table.",
    skip="Protect: count through 0 both ways without skipping 0. Leave the money problem (★★★) until counting is secure.",
    exits=["1, 0, −1, −2, −3: counts down through 0.", "−3, −2, −1, 0, 1: counts up through 0."],
    show="Show Jassim's count “4, 3, 2, 1, −1, −2”. “What mistake has Jassim made?” (He skipped 0.)",
    stems="“One less than ___ is ___.” “After 0 comes −1.” “The numbers are getting greater / smaller.”",
    support="Number line −10 to 10, a thermometer, a number track, mini whiteboards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: negative number, positive number, zero.",
                      point="Zero is the boundary: numbers to the right are positive, numbers to the left are negative, so counting back from 1 lands on 0 before −1.",
                      ell="Point left of 0: “negative”. Point right: “positive”. Students echo “negative 3”.",
                      student="“One less than 0 is −1.” Choral, partner, alone.",
                      tier2="Walk a floor number line: step back from 2 to −2, saying each number.",
                      watch="Students who skip 0. Response: “Land on 0 first.”")

attach(L, {
    "prereq": [
        N("In this problem we count back.", "Counting back each number is 1 less: 5, 4, 3, 2, 1.", ["Say 5, 4, 3, 2.", "1 less than 2 is 1.", "Write 1."],
          "Chorus the count with a finger on each cell.", "Number track to touch.", "Writing 0. Response: “1 less than 2.”", tools=[{"k": "numbertrack", "from": 5, "to": 0}]),
        N("In this problem we find the smaller number.", "On a number line 2 is further left than 6, so 2 is smaller.", ["Find 6 and 2 on the line.", "Which is further left?", "Circle 2."],
          "Frame: “2 is less than 6.”", "Point to both on a number line.", "Circling 6. Response: “Smaller is further left.”", tools=[NL(0, 8)]),
        N("In this problem we find 1 less than 1.", "1 less than 1 is 0: nothing is left.", ["Start at 1.", "Jump back 1.", "Land on 0."],
          "Frame: “1 less than 1 is 0.”", "Hold up 1 finger, put it down.", "Writing −1. Response: “Land on 0 first.”",
          stuck="Gate: if counting back to 0 is not secure, practice on a 0 to 10 line first.", tools=[NL(0, 5, back(1, 1))]),
    ],
    "ido": [
        N("In this problem we count back past 0.", "Each jump back is 1 less. After 0 the numbers are negative: −1, −2, −3.",
          ["Jump back from 3.", "Land on 0.", "Keep going: −1, −2, −3."], "Point and say each number; students echo “negative 1”.",
          "Use a floor number line.", "Writing 1, 2 after 0. Response: “Left of 0 the numbers are negative.”",
          say="“After 0 going down, what number?”", student="“One less than 0 is −1.”", tools=[NL(-5, 5, back(3, 6))]),
        N("In this problem the temperature gets colder.", "Colder means down the thermometer: 2, 1, 0, −1, −2 is 4 steps down.",
          ["Start at 2.", "Count 4 marks down.", "Land on −2."], "Gesture down: “colder”.", "Finger on each mark.",
          "Landing on 2 below (counts 0 twice). Response: “Count the jumps, not the marks.”", tools=[NL(-6, 6, back(2, 4))]),
    ],
    "wedo": [
        N("In this problem we fill missing numbers.", "2, 1, 0, −1: zero comes between 1 and −1.", ["Say 2, 1.", "Next is 0.", "Then −1."],
          "Chorus the count.", "Number line beside the track.", "Writing −1, −2. Response: “Don't skip 0.”", tools=[NL(-3, 3)]),
        N("In this problem we count on.", "Counting on from −4 the numbers get greater until 0, then positive.", ["−4, −3.", "−2, −1.", "0, 1, 2."],
          "Frame: “The numbers are getting greater.”", "Point along the line to the right.", "Writing −5. Response: “Counting on goes right.”", tools=[NL(-5, 3, on(-4, 6))]),
        N("In this problem we check Jassim's count.", "Jassim went from 1 to −1 and skipped 0, so he is wrong.", ["Say Jassim's numbers.", "Find where 0 should be.", "Circle False."],
          "Frame: “Jassim is wrong because he skipped 0.”", "Show it on the line.", "Circling True. Response: “What is 1 less than 1?”", tools=[NL(-3, 4, back(3, 5))]),
        N("In this problem we use a vertical line.", "Greater numbers are at the top; count down 2, 1, 0, −1, −2.", ["Start at the top: 2.", "Count down.", "Write 1 and −2."],
          "Point up: “greater”; down: “less”.", "Turn the horizontal line upright.", "Writing 2 for −2. Response: “Below 0 is negative.”", tools=[NL(-4, 2)]),
    ],
    "youdo": [
        N("In this problem we count back through 0.", "3, 2, 1, 0, −1, −2.", ["1. Say the numbers.", "2. Write 0.", "3. Write −1."],
          "Frame: “After 0 comes −1.”", "Number line.", "Skipping 0. Response: “Land on 0.”", tell="“Don't skip 0.”", tools=[NL(-3, 3)]),
        N("In this problem we fill a number line.", "Count from 0 to the left: −1, then on to −4.", ["1. Find 0.", "2. Count left.", "3. Write −1 and −4."],
          "Frame: “Left of 0 is negative.”", "Count marks with a finger.", "Writing 1 and 4. Response: “Left of 0 is negative.”", tell="“Write the − sign before the number.”", tools=[NL(-5, 3)]),
        N("In this problem we count on.", "−5, −4, −3, −2, −1, 0: getting greater.", ["1. Say the numbers.", "2. Write −3.", "3. Write −1."],
          "Frame: “The numbers get greater.”", "Number track.", "Writing −6. Response: “Count on goes up.”", tell="“Counting on: −3 comes after −4.”", tools=[NL(-5, 1)]),
        N("In this problem we continue the count.", "★★ The numbers go down by 1: −9, −10, −11.", ["1. Is it going up or down?", "2. 1 less than −9.", "3. 1 less again."],
          "Frame: “The numbers are getting smaller.”", "Number line to −12.", "Writing −8. Response: “It is going down.”", tell="“Check: up or down?”", tools=[NL(-12, 0)]),
        N("In this problem the temperature drops.", "★★ 5 steps down from 1: 0, −1, −2, −3, −4.", ["1. Start at 1.", "2. Count 5 marks down.", "3. Write −4."],
          "Gesture down: “colder”.", "Finger on the thermometer.", "Writing −5. Response: “Count jumps, not marks.”", tell="“Colder: count down.”", tools=[NL(-6, 6, back(1, 5))]),
        N("In this problem we circle 1 answer.", "★★ 6 back from 4: 3, 2, 1, 0, −1, −2.", ["1. Count back 6 on the line.", "2. Land on −2.", "3. Circle a)."],
          "Read the 3 choices aloud.", "Number line.", "Circling 2. Response: “Did you cross 0?”", tell="“Count every jump.”", tools=[NL(-4, 5, back(4, 6))]),
        N("In this problem we decide true or false.", "★★★ Use the line for each: 1 less than 0 is −1 (true); 1 less than −3 is −4 (false); −5 is 5 jumps from 0 (true).",
          ["1. Read each line.", "2. Check on the number line.", "3. Circle True or False."], "Read each statement aloud.", "Number line.",
          "1 less than −3 is −2. Response: “Less goes left: −4.”", tell="“Check each one on the line.”", reveals="Reasons about negatives. Skip if overloaded.", tools=[NL(-6, 6)]),
        N("In this problem we count back with money.", "★★★ Spending 5 from 3: 3, 2, 1, 0, −1, −2. −2 means she owes QR 2.",
          ["1. Start at 3.", "2. Count back 5.", "3. Land on −2.", "4. Explain: she owes QR 2."], "Frame: “She ends at −2. She owes QR 2.”",
          "Number line in riyals.", "Saying 2. Response: “Did you cross 0?”", tell="“Show the jumps on the grid.”", reveals="Applies negatives to money. Skip if overloaded.", tools=[NL(-3, 4, back(3, 5))]),
    ],
    "exit": [
        N("In this problem we count back through 0.", "1, 0, −1, −2, −3: after 0 going down comes −1.", ["Count back from 1.", "Write −1 and −2."], "Read the problem aloud.", "Allow a number line.",
          "Writing 1, 2 after 0. Note it for tomorrow.", reveals="−1, −2. Counts down through zero.", tools=[NL(-4, 2)]),
        N("In this problem we count on through 0.", "−3, −2, −1, 0, 1: counting on, the numbers get greater.", ["Count on from −3.", "Write −2 and 1."], "Read the problem aloud.", "Allow a number line.",
          "Writing −4 or skipping 0. Note it for tomorrow.", reveals="−2, 1. Counts up through zero.", tools=[NL(-4, 2)]),
    ],
})
from lessons import _gd


def sup(c, v, say, tools):
    return dict(concrete=c, visual=v, say=say, tools=tools)


def NT(a, b, **k):
    return {"k": "numbertrack", "from": a, "to": b, **k}


SUP = {
    "prereq": [
        sup(["Make a track of 5 cards: 5, 4, 3, 2 and a blank card.", "Step a finger back one card at a time, saying each number.", "1 less than 2 is 1: write it."],
            ["Draw 5 dots. Cross one out at a time: 5, 4, 3, 2, 1."], "“Each step back is 1 less.”", [NT(5, 1, hide=[1])]),
        sup(["Make a tower of 6 cubes and a tower of 2 cubes.", "Stand them side by side.", "The shorter tower is the smaller number."],
            ["Mark 2 and 6 on a number line.", "The number further left is smaller."], "“Which tower is shorter? That number is smaller.”", [NL(0, 8, marks=[2, 6])]),
        sup(["Put 1 counter on the table.", "Take 1 away.", "How many are left? None: 0."], ["Number line 0 to 5: start at 1, jump back 1, land on 0."],
            "“1 take away 1 leaves nothing. Nothing is 0.”", [{"k": "counters", "n": 1}, NL(0, 5, back(1, 1))]),
    ],
    "ido": [
        sup(["Lay a floor number line −5 to 5 with tape.", "A student stands on 3 and steps back 1 each time, saying the number.", "Stop on 0, then keep going: −1, −2, −3."],
            ["Draw the line −5 to 5.", "Draw a jump back for each step from 3 to −3.", "Count the jumps: 6."], "“0 is a number. We land on it. Then the numbers are negative.”", [NL(-5, 5, back(3, 6))]),
        sup(["Use a real or paper thermometer with a clip at 2 °C.", "Move the clip down 1 mark for each degree: 1, 0, −1, −2.", "Count 4 moves."],
            ["Draw a vertical line from 3 to −3.", "Draw 4 jumps down from 2.", "Write where you land: −2."], "“Colder means the number goes down. Below 0 the temperature is negative.”", [NL(-6, 6, back(2, 4))]),
    ],
    "wedo": [
        sup(["Number cards 3 to −3 in a row, face up.", "Point and say 2, 1, then find the next card: 0, −1."], ["Draw the number line −3 to 3 under the track.", "Match each box to a mark."],
            "“1 less than 1 is 0. 1 less than 0 is −1.”", [NT(2, -3, hide=[0, -1])]),
        sup(["Floor number line: start on −4 and step right.", "Say each number: −4, −3, −2, −1, 0, 1, 2."], ["Draw jumps forward from −4 to 2 on a line.", "Write each landing number."],
            "“Counting on we move right. The numbers get greater.”", [NL(-5, 3, on(-4, 6))]),
        sup(["Act out Jassim's count on the floor line: 3, 2, 1, then jump to −1.", "Did he stand on 0?"], ["Draw jumps back from 3 on a line.", "Circle the mark Jassim missed: 0."],
            "“Every step back is 1. From 1 back 1 is 0, so Jassim skipped a number.”", [NL(-3, 4, back(3, 5))]),
        sup(["Hold a ruler up and down, with sticky notes 2 to −4.", "Slide a finger down 1 note at a time: 2, 1, 0, −1, −2."], ["Draw the vertical line.", "Up is greater, down is less."],
            "“A vertical line works like a thermometer: greater at the top.”", [NL(-4, 2)]),
    ],
    "youdo": [
        sup(["Cards 3 to −2 in a row; turn two face down.", "Say the count and turn each card over to check."], ["Draw a number line 3 to −2 and write the missing marks."],
            "“After 1 comes 0, then −1.”", [NT(3, -2, hide=[0, -1])]),
        sup(["Floor line: start on 0 and step left, counting −1, −2, −3, −4."], ["Number the marks left of 0: −1, −2, −3, −4.", "Find the empty boxes."],
            "“Left of 0 each step is 1 less: the numbers are negative.”", [NL(-5, 3, marks=[{"at": -1, "show": "?"}, {"at": -4, "show": "?"}])]),
        sup(["Floor line: start on −5 and step right 1 each time."], ["Draw jumps forward from −5 to 0 and write each number."],
            "“Counting on, −4 then −3: the numbers get closer to 0.”", [NL(-5, 1, on(-5, 5))]),
        sup(["Cards −6 to −11 in order; step along saying each one."], ["Draw jumps back from −6 to −11 on a line."],
            "“The numbers go down by 1. 1 less than −9 is −10.”", [NL(-12, -5, back(-6, 5))]),
        sup(["Paper thermometer with a clip on 1 °C.", "Move the clip down 5 marks, counting each move."], ["Draw a line 2 to −5 and 5 jumps down from 1."],
            "“5 degrees colder is 5 steps down.”", [NL(-6, 6, back(1, 5))]),
        sup(["Floor line: stand on 4 and take 6 steps back, counting the steps."], ["Draw 6 jumps back from 4.", "Land on −2."],
            "“Count the jumps, not the marks.”", [NL(-4, 5, back(4, 6))]),
        sup(["Floor line: test each sentence by standing and stepping.", "1 less than −3: step left from −3."], ["Mark −3, −4 and −5 on a line; count jumps from −5 to 0."],
            "“Less means move left on the line.”", [NL(-6, 6, marks=[-4, -5])]),
        sup(["Give 3 riyal coins, then pay 5: she pays 3 and still needs 2 more.", "Write −2 for the 2 she owes."], ["Draw 5 jumps back from 3 on a line: land on −2."],
            "“Below 0 means she owes money.”", [NL(-3, 4, back(3, 5)), {"k": "coins", "bills": [1, 1, 1]}]),
    ],
    "exit": [
        sup(["Cards 1 to −3; turn two face down; count back to check."], ["Draw jumps back from 1 to −3."], "“After 0 comes −1.”", [NL(-4, 2, back(1, 4))]),
        sup(["Floor line: step right from −3 to 1."], ["Draw jumps forward from −3 to 1."], "“Counting on, we cross 0 to 1.”", [NL(-4, 2, on(-3, 4))]),
    ],
}
for sec, lst in SUP.items():
    assert len(lst) == len(L[sec]), (sec, len(lst))
    for p, sp in zip(L[sec], lst):
        p["guide"] = gd(**{**p["guide"].kw, "support": sp})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 7 × 8.", steps=["Think 7 × 8 as 8 groups of 7.", "Use a fact you know: 7 × 4 = 28.", "Double it: 56."],
        point="7 × 8 is double 7 × 4, because 8 groups is 2 lots of 4 groups.", ell="Frame: “7 times 8 is 56.”", tier2="Use the multiplication chart: row 7, column 8.",
        watch="Writing 54 or 48. Response: “Double 28.”", tools=[{"k": "multchart", "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8, "split": 4}],
        support=sup(["Make 8 rows of 7 counters.", "Split into 2 groups of 4 rows: 28 and 28."], ["Draw a 7 by 8 array split after 4 columns."], "“Two 28s make 56.”",
                    [{"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}])),
    _gd(intro="In this box we remember how many minutes are in 1 hour.", steps=["Look at a clock.", "The minute hand goes all the way around once.", "That is 60 minutes."],
        point="The minute hand goes around once in 1 hour, passing 60 minute marks.", ell="Frame: “1 hour is 60 minutes.”", tier2="Count the 5s around a clock: 5, 10 ... 60.",
        watch="Writing 100. Response: “Count the minute marks.”", tools=[{"k": "clock", "time": "8:00", "to": "9:00"}],
        support=sup(["Move the minute hand of a geared clock from 8:00 to 9:00.", "Count in 5s at each number."], ["Draw a clock face and write 5, 10, ... 60 around it."],
                    "“From 8 o'clock to 9 o'clock is 1 hour: 60 minutes.”", [{"k": "clock", "time": "8:00", "to": "9:00"}])),
    _gd(intro="In this box we find the perimeter of a rectangle.", steps=["Sketch the rectangle: 6 cm and 4 cm.", "Label all 4 sides: 6, 4, 6, 4.", "Add: 6 + 4 + 6 + 4 = 20."],
        point="Perimeter is the distance all the way around, so we add all 4 sides, not only 2.", ell="Frame: “The perimeter is 20 cm.”", tier2="Trace around the rectangle with a finger, saying each side.",
        watch="Writing 10 (only 2 sides) or 24 (area). Response: “Go all the way around.”", tools=[{"k": "grid", "cols": 8, "rows": 6}],
        support=sup(["Make the rectangle with straws: two 6 cm and two 4 cm.", "Lay the straws end to end along a ruler: 20 cm."], ["Draw the rectangle on cm grid paper; count the edge lengths."],
                    "“Perimeter is the length of the edge all the way around.”", [{"k": "grid", "cols": 8, "rows": 6}, {"k": "ruler", "unit": "cm", "length": 20, "start": 0, "end": 20}])),
    _gd(intro="In this box we subtract 615 − 238.", steps=["Write 615 above 238, ones under ones.", "Ones: 5 − 8 needs an exchange: 15 − 8 = 7.", "Tens: 0 − 3 needs an exchange: 10 − 3 = 7.", "Hundreds: 5 − 2 = 3. Answer 377."],
        point="When a column has too few, we exchange 1 from the next column for 10, so the value stays 615.", ell="Frame: “615 minus 238 is 377.”", tier2="Use place value counters and exchange.",
        watch="Taking the smaller digit from the bigger (5 − 8 as 8 − 5). Response: “Top minus bottom. Exchange.”", tools=[{"k": "column", "op": "-", "a": 615, "b": 238}],
        support=sup(["Show 615 with place value counters.", "Take away 238, exchanging 1 hundred for 10 tens and 1 ten for 10 ones."], ["Bar model: 615 whole, 238 one part, ? the other part."],
                    "“We exchange, we do not change the number: 615 is still 615.”", [{"k": "pvchart", "digits": 615}, {"k": "barmodel", "mode": "partwhole", "whole": 615, "parts": [238, "?"], "answer": 377}])),
]
finish(L)

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 4 CCSS: Negative numbers are Grade 6 (6.NS.C.6)."
