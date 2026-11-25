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
    calc("4,215 − 1,830 =", "2,385", "Subtraction", "last term"),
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
        dict(prompt="Jack counts back: 3, 2, 1, −1, −2. Circle True or False: Jack is right.", work=TF,
             a="False. Jack skipped 0: 3, 2, 1, 0, −1, −2.", notes="Show it on the number line: one less than 1 is 0, not −1."),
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
             work=tf_rows(f"After 0 comes {M}1.", f"1 less than {M}3 is {M}2.", f"{M}5 is 5 away from 0."),
             a="True · False (−4) · True"),
        dict(stars=3, wide=True, work=True, multistep=True,
             prompt="Amira has QR 3. She spends QR 5. 1. Count back 5 from 3. 2. Explain what the answer means.",
             a="3, 2, 1, 0, −1, −2: she ends at −2. She owes QR 2."),
    ],
    exit=[
        dict(wide=True, prompt="Write the missing numbers.", svg=track([2, 1, None, None, -2]), a="0, −1"),
        dict(wide=True, prompt="Continue the count.", svg=track([-6, -7, -8, -9, None]), a="−10"),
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
           "Do it on a vertical line (a thermometer).", "Fill missing numbers; spot Jack's skipped 0."],
    ido_watch=["<b>Skips 0 (1, −1):</b> “One less than 1 is 0. Then −1.”", "<b>Writes 3−:</b> “The sign goes before the number: −3.”"],
    talk="Partner A points to each mark; partner B says the number. Swap at 0.",
    wedo_watch=["<b>Mirrors after 0 (0, −3, −2):</b> “After 0 comes −1. Count each step.”", "<b>Up means smaller:</b> “Up the thermometer is warmer and greater.”"],
    stuck="Count together landing on 0, then let them take one step at a time.",
    indep="Check every student's first ★ problem within 2 minutes. Number lines on the table.",
    skip="Protect: count through 0 both ways without skipping 0. Leave the money problem (★★★) until counting is secure.",
    exits=["2, 1, 0, −1, −2: counts down through 0.", "−9, −10: extends a negative count."],
    show="Show Jack's count “4, 3, 2, 1, −1, −2”. “What mistake has Jack made?” (He skipped 0.)",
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
        N("In this problem we check Jack's count.", "Jack went from 1 to −1 and skipped 0, so he is wrong.", ["Say Jack's numbers.", "Find where 0 should be.", "Circle False."],
          "Frame: “Jack is wrong because he skipped 0.”", "Show it on the line.", "Circling True. Response: “What is 1 less than 1?”", tools=[NL(-3, 4, back(3, 5))]),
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
        N("In this problem we decide true or false.", "★★★ Use the line for each: after 0 is −1 (true); 1 less than −3 is −4 (false); −5 is 5 jumps from 0 (true).",
          ["1. Read each line.", "2. Check on the number line.", "3. Circle True or False."], "Read each statement aloud.", "Number line.",
          "1 less than −3 is −2. Response: “Less goes left: −4.”", tell="“Check each one on the line.”", reveals="Reasons about negatives. Skip if overloaded.", tools=[NL(-6, 6)]),
        N("In this problem we count back with money.", "★★★ Spending 5 from 3: 3, 2, 1, 0, −1, −2. −2 means she owes QR 2.",
          ["1. Start at 3.", "2. Count back 5.", "3. Land on −2.", "4. Explain: she owes QR 2."], "Frame: “She ends at −2. She owes QR 2.”",
          "Number line in riyals.", "Saying 2. Response: “Did you cross 0?”", tell="“Show the jumps on the grid.”", reveals="Applies negatives to money. Skip if overloaded.", tools=[NL(-3, 4, back(3, 5))]),
    ],
    "exit": [
        N("In this problem we count back through 0.", "2, 1, 0, −1, −2.", ["Count back.", "Write 0 and −1."], "Read the problem aloud.", "Allow a number line.",
          "Skipping 0. Note it for tomorrow.", reveals="0, −1. Counts down through zero."),
        N("In this problem we continue the count.", "−6, −7, −8, −9, −10.", ["Going down.", "Write −10."], "Read the problem aloud.", "Allow a number line.",
          "Writing −8. Note it for tomorrow.", reveals="−10. Extends a negative count."),
    ],
})
finish(L)
