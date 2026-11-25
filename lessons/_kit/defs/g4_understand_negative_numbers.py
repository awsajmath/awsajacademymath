"""Grade 4 · Understand negative numbers (support block).
Sources: WRM Y5 Summer Block 4 (Negative numbers) Step 1 teaching slides, worksheet, answers, true or false, TA
pre-teach and its Guide D teaching guide (Curriculum Hub). Numbers less than 0 are negative and are written with a
minus sign (−3, read "negative 3"). Read scales below 0 one mark at a time: after 0 counting down come −1, −2, −3.
Further below 0 is smaller (−10 is less than −1); colder means a smaller number. Pictures are our own: thermometers in
°C with 0 drawn thick, number lines through 0. Test formats: multiple choice, "circle all that apply", True / False
with "Explain", ordering. Year build yb66."""
from defs._yb66 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, nline, therm, therms, htherm, pick)

NL = lambda lo, hi, marks=(), step=1: {"k": "numberline", "from": lo, "to": hi, "step": step, "labels": "all", "marks": list(marks)}

WARM4 = [
    calc("8 × 9 =", "72", "Multiplication facts", "fluency"),
    Wm(wq("Round 6.47 to 1 decimal place.") + big("{B}"), "6.5", "Round 6.47 to 1 decimal place.", "Rounding decimals", "last week"),
    calc("5,000 − 1,250 =", "3,750", "Subtract", "last month"),
    Wm(wq("Find the perimeter of a 6 cm by 4 cm rectangle.") + big("{B} cm"), "20 cm", "A rectangle is 6 cm by 4 cm. Find the perimeter.",
       "Perimeter", "last term"),
]

L = dict(
    id="G4_Understand_negative_numbers", warm_h=30, check_h=46,
    tools=["numberline", "grid"],
    grade="Grade 4",
    title="Understand negative numbers",
    ican="I can read and write negative numbers.",
    ccss="6.NS.C.6",
    wrm="WRM Year 5 · Summer Block 4 · Step 1",
    prereq=[
        dict(q=wq("Count back. Write the next number.") + big("3, 2, 1, {B}"), a="0", slide="Count back: 3, 2, 1, ___"),
        dict(q=wq("Read the temperature.", htherm(0, 10, 1, 2, value=6)) + fr("{B} °C"), a="6 °C", slide="Read the thermometer."),
        calc("23 − 23 =", "0", "Subtract", "check"),
    ],
    intro=dict(
        vocab=[("negative number", "a number less than 0: −3"), ("zero", "0: not positive, not negative"),
               ("temperature", "how hot or cold it is: −3 °C")],
        svg=nline(-5, 5, 1, w=680, fs=34, letters=[(-3, "−3")]),
        rule="Numbers below 0 are negative. We write a minus sign: −3, “negative 3”. Further below 0 is smaller: −10 is less than −1.",
        stem="___ is ___ below 0. ___ is colder than ___.",
    ),
    ido=[
        dict(prompt="Read the temperature. Count down from 0.", svg=htherm(-6, 6, 1, 2, value=-3), work=fr("{B} °C"), a="−3 °C",
             notes="Each mark is 1 degree. The red stops 3 marks below 0: −3 °C, “negative 3 degrees”."),
        dict(wide=True, prompt="Write the missing numbers.", svg=nline(-5, 3, 1, w=560, fs=34, boxes=[-1, -3, -5]), a="−1, −3, −5",
             notes="Count back from 0: −1, −2, −3, −4, −5. After 0 comes −1, not −10."),
        dict(prompt="Which is colder? Circle it.", svg=therms([dict(lo=-6, hi=4, step=1, label_every=2, value=-2, h=260, fs=34),
                                                              dict(lo=-6, hi=4, step=1, label_every=2, value=-5, h=260, fs=34)]),
             work=f'<p class="frame">{pick("A: −2 °C", "B: −5 °C")}</p>', a="B: −5 °C",
             notes="−5 is further below 0 than −2, so −5 °C is colder. −5 is less than −2."),
    ],
    wedo=[
        dict(prompt="Read the temperature.", svg=htherm(-10, 4, 1, 2, value=-7), work=fr("{B} °C"), a="−7 °C"),
        dict(wide=True, prompt="Write the missing numbers. The line counts in 2s.", svg=nline(-10, 6, 2, w=560, fs=34, boxes=[-2, -6]), a="−2, −6"),
        dict(prompt="Tiny counts down: “2, 1, 0, −10.” Circle True or False. Explain.", work=TF + fr("After 0 comes {B}."),
             a="False. After 0 comes −1. −10 is 10 below 0."),
        dict(prompt="Which is the coldest? Circle it.", work=mc(["−1 °C", "4 °C", "−8 °C", "0 °C"]), a="c) −8 °C"),
    ],
    youdo=[
        dict(stars=1, prompt="Read the temperature.", svg=htherm(-6, 6, 1, 2, value=-4), work=fr("{B} °C"), a="−4 °C"),
        dict(stars=1, prompt="Write the number at A.", svg=nline(-5, 5, 1, w=600, fs=32, letters=[(-3, "A")]), work=big("A = {B}"), a="−3"),
        dict(stars=1, prompt="Count back in 1s. Write the next 2 numbers.", work=big("2, 1, 0, {B}, {B}"), a="−1, −2"),
        dict(stars=2, prompt="Circle all the negative numbers.", work=mc(["−6", "6", "0", "−12"]), a="a) −6 and d) −12"),
        dict(stars=2, prompt="Order from coldest to warmest.", work=big("3 °C, −5 °C, −1 °C") + fr("{B}, {B}, {B}"), a="−5 °C, −1 °C, 3 °C"),
        dict(stars=2, prompt="It is 4 °C. The temperature falls by 6 degrees. Find the new temperature.", svg=nline(-5, 5, 1, w=600, fs=32),
             work=fr("{B} °C"), a="−2 °C (4 back to 0, then 2 more)"),
        dict(stars=3, prompt="Find the difference between −3 °C and 4 °C.", svg=nline(-5, 5, 1, w=600, fs=32), work=fr("{B} degrees"),
             a="7 degrees (3 up to 0, then 4 more)"),
        dict(stars=3, prompt="Sam says: “−10 is greater than −1, because 10 is greater than 1.” Circle True or False. Explain.",
             work=TF + fr("{B} is greater."), a="False. −1 is greater. −10 is further below 0."),
    ],
    exit=[
        dict(wide=True, prompt="Read the temperature.", svg=htherm(-6, 6, 1, 2, value=-3), work=fr("{B} °C"), a="−3 °C"),
        dict(wide=True, prompt="Which is colder, −2 °C or −5 °C? Circle it. Explain.", work=f'<p class="frame">{pick("−2 °C", "−5 °C")}</p>' + fr("{B} is further below 0."),
             a="−5 °C. −5 is further below 0."),
    ],
)
L["student_intro"] = "In this lesson we will read and write negative numbers. They are less than 0."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a number line for box 2, a place value chart for box 3 and a ruler for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 4 · Step 1 · Understand negative numbers"
L["guide_url"] = "https://drive.google.com/file/d/1m6_caq3-l34ZA28IaLH92KxvvXjPdBfG/view"
L["guide"] = guide(
    one="Numbers less than 0 are negative; we write them with a minus sign and read scales below 0 one mark at a time: “___ is ___ below 0.”",
    dnm="after 0, counting down, comes −1, −2, −3 (not −10). Further below 0 is smaller: −10 is less than −1, and colder means smaller.",
    model="A thermometer in °C with 0 drawn thick, then a number line through 0 (left is smaller).",
    avoid="Adding and subtracting negative numbers as a rule; the word “minus” for the sign of a number (say “negative”).",
    strands=["multiplication facts (fluency)", "rounding decimals (last week)", "subtract (last month)", "perimeter (last term)"],
    checks=["3, 2, 1, 0.", "The thermometer shows 6 °C.", "23 − 23 = 0."],
    gate="if counting back to 0 or reading a scale is shaky, stop. Count down a vertical ruler together, one mark at a time.",
    vocab=[("negative number", "a number less than 0: −3"), ("zero", "0: not positive, not negative"), ("temperature", "how hot or cold it is: −3 °C")],
    words=["“What does the scale go up in? Point to each mark.”", "“Is it above or below 0?”", "“After 0, what comes next going down?”",
           "“Which is colder? How do you know?”"],
    routine="Find 0, read what 1 mark is worth, count from 0 one mark at a time, write the − sign, say “negative ___”.",
    route=["Negative means less than 0.", "Real contexts: thermometer, a lift below the ground floor.", "Write the − sign: −3 is “negative 3”.",
           "Read a scale below 0 one mark at a time.", "Fill a number line through 0.", "Size: −10 is less than −1 (further below 0)."],
    ido_watch=["<b>Writes 3 °C:</b> “It is below 0. Write the − sign.”", "<b>Writes −10 after 0:</b> “After 0 going down comes −1.”"],
    talk="Partner A reads the temperature. Partner B says if it is above or below 0 and by how much.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Count down 1 mark at a time: 0, −1, −2.”", "<b>Circles 0 °C:</b> “Which is furthest below 0?”"],
    stuck="Give a vertical number line strip from 10 to −10. Count down with a finger from 0.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud.",
    skip="Protect: reading below 0, writing the − sign, −10 < −1. Leave the difference problem (★★★) until reading scales is secure.",
    exits=["−3 °C.", "−5 °C: it is further below 0."],
    show="Show a thermometer with −10 written next to 0. “What mistake has Tiny made? How do you know?”",
    stems="“The temperature is ___ °C.” “It is ___ degrees below 0.” “___ is colder than ___.” “___ is less than ___.”",
    support="Vertical number line strips, a classroom thermometer, a lift picture (ground floor 0).",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: negative number, zero and temperature.",
                      point="0 is in the middle. To the left are numbers less than 0: −1, −2, −3. −3 is 3 steps below 0, so it is smaller than −1.",
                      ell="Point to 0, then −3: “negative 3”. Students echo. Gesture down for negative, up for positive.",
                      student="“−3 is 3 below 0.” Choral, partner, alone.",
                      tier2="Walk a floor number line: stand on 0, step back 3 times, say “negative 3”.",
                      watch="Students who read −3 as 3. Response: “Which side of 0? Say negative.”")

attach(L, {
    "prereq": [
        N("In this problem we count back.", "Counting back 1 each time: 3, 2, 1, 0.", ["Say 3, 2, 1.", "1 less than 1 is 0."], "Frame: “1 less than 1 is 0.”",
          "Count back on fingers.", "Writing −1. Response: “What is 1 less than 1?”", tools=[NL(0, 10)]),
        N("In this problem we read a thermometer.", "Each mark is 1 degree. The red stops at 6: 6 °C.", ["Find what 1 mark is worth.", "Count up from 0: 6."],
          "Frame: “The temperature is ___ °C.”", "Point to each mark.", "Writing 3 (counted labels). Response: “Count every mark.”", tools=[NL(0, 10, [6])]),
        N("In this problem we make 0.", "Take away all 23 and nothing is left: 0.", ["23 − 23.", "0."], "Frame: “23 − 23 = 0.”", "23 counters, take all away.",
          "Writing 23. Response: “How many are left?”"),
    ],
    "ido": [
        N("In this problem we read a temperature below 0.", "The red stops 3 marks below 0. Below 0 is negative: −3 °C.", ["Find 0.", "Count down 1 mark at a time: −1, −2, −3.", "Write −3 °C."],
          "Frame: “It is 3 degrees below 0. −3 °C.”", "Count down with a finger from 0.", "Writing 3 °C. Response: “Is it above or below 0? Write the − sign.”",
          say="“Is it above or below 0?”", tools=[NL(-10, 10, [-3])]),
        N("In this problem we complete a number line.", "Left of 0 the numbers go −1, −2, −3 ... They are less than 0.", ["Start at 0.", "Count back: −1, −2, −3, −4, −5."],
          "Frame: “1 less than 0 is −1.”", "Point to each mark from 0.", "Writing 1, 4, 6. Response: “Left of 0, write the − sign.”", tools=[NL(-5, 3)]),
        N("In this problem we compare 2 temperatures.", "−5 is 5 below 0. −2 is 2 below 0. −5 is further down, so it is colder.", ["Read A: −2 °C.", "Read B: −5 °C.", "Further below 0: B."],
          "Frame: “−5 °C is colder than −2 °C.”", "Point to how far below 0 each one is.", "Circling A because 2 < 5. Response: “Which red is lower?”",
          tools=[NL(-10, 10, [-2, -5])]),
    ],
    "wedo": [
        N("In this problem we read a temperature below 0.", "The red stops 7 marks below 0: −7 °C.", ["Find 0.", "Count down: 7 marks.", "−7 °C."],
          "Frame: “It is 7 degrees below 0.”", "Count each mark, not only the labels.", "Writing −6 or −8. Response: “Count every mark.”", tools=[NL(-10, 10, [-7])]),
        N("In this problem we count in 2s through 0.", "The line goes up in 2s: −10, −8, −6, −4, −2, 0, 2 ...", ["Count from 0 back in 2s: −2, −4, −6.", "Fill the boxes."],
          "Frame: “2 less than 0 is −2.”", "Count back in 2s on fingers.", "Writing −1. Response: “The line counts in 2s.”", tools=[NL(-10, 10, step=2)]),
        N("In this problem we test Tiny's counting.", "Counting down 1 each time: 2, 1, 0, −1. −10 is 10 steps below 0.", ["1 less than 0 is −1.", "Circle False."],
          "Frame: “After 0 comes −1.”", "Count down on a number line.", "Circling True. Response: “Count 1 step from 0.”", tools=[NL(-10, 2)]),
        N("In this problem we find the coldest.", "−8 °C is the furthest below 0, so it is the coldest.", ["Find the numbers below 0.", "Which is furthest below 0? −8."],
          "Frame: “___ is the coldest.”", "Mark each on a number line.", "Circling −1. Response: “Which is further below 0?”", tools=[NL(-10, 5, [-1, 4, -8, 0])]),
    ],
    "youdo": [
        N("In this problem we read a temperature.", "The red stops 4 marks below 0: −4 °C.", ["Find 0.", "Count down 4 marks.", "−4 °C."], "Frame: “It is ___ °C.”",
          "Count each mark.", "Writing 4 °C. Response: “Below 0: write the − sign.”", tell="“Start at 0.”", tools=[NL(-10, 10, [-4])]),
        N("In this problem we read a number line.", "A is 3 to the left of 0: −3.", ["Find 0.", "Count left 3.", "−3."], "Frame: “A is ___.”",
          "Count the jumps from 0.", "Writing 3. Response: “Left of 0 is negative.”", tell="“Left of 0 is negative.”", tools=[NL(-5, 5, [-3])]),
        N("In this problem we count back past 0.", "2, 1, 0, −1, −2.", ["1 less than 0 is −1.", "1 less than −1 is −2."], "Frame: “1 less than ___ is ___.”",
          "Number line strip.", "Writing −10. Response: “Count 1 step.”", tell="“After 0 comes −1.”", tools=[NL(-5, 5)]),
        N("In this problem we circle all the negative numbers.", "Negative numbers are less than 0 and have a − sign: −6 and −12. 0 is not negative.",
          ["Look for the − sign.", "Circle −6 and −12."], "Frame: “___ is negative because ___.”", "Mark each on a number line.",
          "Circling 0. Response: “0 is not positive and not negative.”", tell="“0 is not negative.”"),
        N("In this problem we order temperatures.", "−5 is the lowest, then −1, then 3.", ["Find the furthest below 0: −5.", "Then −1.", "Then 3."],
          "Frame: “___ is colder than ___.”", "Mark each on a number line.", "Writing −1, −5, 3. Response: “Which is further below 0?”",
          tell="“Coldest is furthest below 0.”", tools=[NL(-6, 4, [3, -5, -1])]),
        N("In this problem we count down past 0.", "From 4 count back 6: 4 to 0 is 4, then 2 more: −2 °C.", ["Start at 4.", "4 jumps to 0.", "2 more jumps: −2."],
          "Frame: “4 °C, falls 6 degrees, is ___ °C.”", "Draw the jumps on the line.", "Writing 2 °C. Response: “Did you go past 0?”",
          tell="“Falls means go down.”", tools=[{"k": "numberline", "from": -5, "to": 5, "step": 1, "labels": "all", "jumps": [[4, 0, "4"], [0, -2, "2"]]}]),
        N("In this problem we find a difference through 0.", "−3 to 0 is 3. 0 to 4 is 4. 3 + 4 = 7 degrees.", ["−3 up to 0: 3.", "0 up to 4: 4.", "7 degrees."],
          "Frame: “The difference is ___ degrees.”", "Draw 2 jumps on the line.", "Writing 1 (4 − 3). Response: “Count the steps from −3 to 4.”",
          tell="“Jump to 0 first.”", tools=[{"k": "numberline", "from": -5, "to": 5, "step": 1, "labels": "all", "jumps": [[-3, 0, "3"], [0, 4, "4"]]}],
          reveals="Bridges 0."),
        N("In this problem we test Sam's idea.", "−1 is 1 below 0. −10 is 10 below 0. −10 is further down, so −1 is greater.", ["Mark both on a line.", "−1 is to the right.", "Circle False."],
          "Frame: “−1 is greater because ___.”", "Number line −10 to 0.", "Circling True. Response: “Which is further below 0?”", tell="“Further below 0 is smaller.”",
          tools=[NL(-10, 0, [-10, -1])], reveals="Orders negative numbers."),
    ],
    "exit": [
        N("In this problem we read a temperature below 0.", "3 marks below 0: −3 °C.", ["Find 0.", "Count down 3."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 3 °C. Note it.", reveals="Reads a scale below 0."),
        N("In this problem we compare 2 temperatures.", "−5 is further below 0 than −2, so −5 °C is colder.", ["Circle −5 °C.", "Write −5."], "Read the question aloud.",
          "Read aloud.", "Circling −2. Note it.", reveals="Orders negative numbers."),
    ],
})
