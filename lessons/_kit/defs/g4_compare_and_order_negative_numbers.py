"""Grade 4 · Compare and order negative numbers (support-block lesson).
Sources: WRM Y5 Summer Block 4 (Negative numbers) Step 4 teaching slides, worksheet, TA pre-teach, true or false and
its Guide D teaching guide (Curriculum Hub). Numbers are ordered by their place on a number line: further left = less,
further right = greater, so −7 < −4, and every positive number is greater than every negative number. Thermometers:
higher = warmer = greater. Write < > =; order ascending (smallest first) and descending (greatest first).
Test formats: circle 1 answer (a, b, c, d), circle all that apply, True / False, "Explain". Pictures are our own:
number lines through zero, thermometers in °C, number cards. Year build yb63."""
from defs._yb63 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, choices, TF, wq, Wm, calc, mc, tf_rows,
                        finish, vst, nline, thermo_h, thermos, track, cards, M, ns)

NL = lambda a, b, **k: {"k": "numberline", "from": a, "to": b, **k}
CMP = lambda a, b: {"k": "compare", "a": a, "b": b, "towers": False}


def cq(a, b):
    """compare two numbers: a ○ b with a box for the sign."""
    return big(f"{ns(a)} {{B}} {ns(b)}")


def order_line(n):
    return fr(" , ".join(["{B}"] * n))


WARM4 = [
    calc("9 × 6 =", "54", "Multiplication", "fluency"),
    Wm(wq("Count back.", track([2, 1, 0, None])), "−1", "Count back: 2, 1, 0, ___", "Negative numbers", "last week"),
    Wm(big("Area of a 5 cm by 3 cm rectangle = {B} square cm"), "15", "Area of a 5 cm by 3 cm rectangle = ___ square cm", "Area", "last month"),
    calc("3.45 + 2.7 =", "6.15", "Decimals", "last term"),
]

L = dict(
    id="G4_Compare_and_order_negative_numbers", warm_h=30, check_h=46,
    tools=["numberline", "compare", "numcards"],
    grade="Grade 4",
    title="Compare and order negative numbers",
    ican="I can compare and order numbers, including negative numbers.",
    ccss="",
    wrm="WRM Year 5 · Summer Block 4 · Step 4",
    prereq=[
        dict(q=cq(24, 42), a="<", slide="24 ___ 42. Write < > or ="),
        dict(q=wq("Write the missing number.", track([1, 0, None, -2])), a="−1", slide="1, 0, ___, −2"),
        dict(q=f'Circle the greatest number.{choices([35, 53, 5])}', a="53", slide="Circle the greatest: 35, 53, 5"),
    ],
    intro=dict(
        vocab=[("less than", "further left on the number line"), ("greater than", "further right on the number line"),
               ("ascending", "in order from the smallest to the greatest")],
        svg=nline(-8, 8, w=560, dots=[-7, -4]),
        rule="Further left is less. Further right is greater. Every positive number is greater than every negative number.",
        stem="___ is less than ___ because it is further left on the number line.",
    ),
    ido=[
        dict(prompt=f"Compare {M}7 and {M}4. Write < or >.", svg=nline(-8, 0, fs=40, unit=62, dots=[-7, -4]), work=cq(-7, -4), a="−7 < −4",
             notes="7 is greater than 4, but −7 is further left than −4, so −7 is less."),
        dict(prompt="Which temperature is warmer? Write < or >.", svg=vst(thermo_h(-3, lo=-6, hi=2, fs=32, name="Monday"), thermo_h(-1, lo=-6, hi=2, fs=32, name="Tuesday")),
             work=cq(-3, -1), a="−3 < −1: Tuesday is warmer",
             notes="Higher on the scale is warmer and greater. −1 is further right than −3."),
        dict(prompt="Order from smallest to greatest (ascending).", svg=cards([3, -5, 0, -1]), work=order_line(4), a="−5, −1, 0, 3",
             notes="Put each number on the line, then read from left to right."),
    ],
    wedo=[
        dict(prompt="Write < or >.", work=cq(-2, 1) + cq(-6, -9), a="−2 < 1 · −6 > −9",
             notes="A positive number is always greater than a negative number. −6 is further right than −9."),
        dict(prompt=f"Tiny says: “{M}10 is greater than 5 because 10 is greater than 5.” Circle True or False.", work=TF,
             a="False. −10 is left of 0, 5 is right of 0. −10 < 5.", notes="Any positive number is greater than any negative number."),
        dict(prompt="Order from greatest to smallest (descending).", svg=cards([-4, 6, -7, 0, 3]), work=order_line(5), a="6, 3, 0, −4, −7",
             notes="Descending: start at the right of the number line and move left."),
        dict(prompt="Circle all the numbers less than −3.", work=choices([f"{M}1", f"{M}8", "2", f"{M}5", f"{M}3"]), a="−8 and −5",
             notes="Less than −3 means further left than −3. −3 is not less than itself."),
    ],
    youdo=[
        dict(stars=1, prompt="Write < or >.", svg=nline(-6, 0, fs=40, unit=74, dots=[-5, -2]), work=cq(-5, -2), a="−5 < −2"),
        dict(stars=1, prompt="Write < or >.", work=cq(-3, 2) + cq(0, -4), a="−3 < 2 · 0 > −4"),
        dict(stars=1, prompt="Circle the warmer temperature.", svg=vst(thermo_h(-6, lo=-8, hi=0, fs=32, name="A"), thermo_h(-2, lo=-8, hi=0, fs=32, name="B")),
             work=choices([f"A: {M}6 °C", f"B: {M}2 °C"]), a="B: −2 °C"),
        dict(stars=2, prompt="Order from smallest to greatest (ascending).", svg=cards([-2, 4, -8, 1]), work=order_line(4), a="−8, −2, 1, 4"),
        dict(stars=2, prompt="Order from greatest to smallest (descending).", svg=cards([-3, -9, 5, -1]), work=order_line(4), a="5, −1, −3, −9"),
        dict(stars=2, prompt="Which is the smallest number? Circle 1 answer.", work=mc([f"{M}4", "0", f"{M}10", "3"]), a="c) −10"),
        dict(stars=3, wide=True, prompt="Circle True or False.",
             work=tf_rows(f"{M}8 &lt; {M}3", f"{M}1 &gt; 0", f"{M}45, {M}81, 0, 56 is in ascending order."),
             a="True · False · False (−81, −45, 0, 56)"),
        dict(stars=3, wide=True, work=True, multistep=True,
             prompt=f"Write 3 numbers that are greater than {M}4 and less than 0. Explain how you know.",
             a="−3, −2, −1: they are right of −4 and left of 0."),
    ],
    exit=[
        dict(wide=True, prompt="Write < or >.", work=cq(-6, -2), a="−6 < −2"),
        dict(wide=True, prompt="Order from smallest to greatest (ascending).", svg=cards([3, -5, 0, -1]), work=order_line(4), a="−5, −1, 0, 3"),
    ],
)
L["student_intro"] = "In this lesson we will compare and order numbers, including negative numbers, on a number line."
finish_warm(L, WARM4, "Multiplication chart for box 1; a number line through 0 for box 2; squared paper for box 3; a place value chart for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 4 · Step 4 · Compare and order negative numbers"
L["guide_url"] = "https://drive.google.com/file/d/1KkHmVEmPjrq8-kI5PRIDfouRAd6ZD57_/view"
L["guide"] = guide(
    one="Numbers are ordered by their place on a number line: further left = less, further right = greater, so −7 < −4 and every positive number is greater than every negative number: “___ is less than ___ because it is further left on the number line.”",
    dnm="order by position, not by the digit: −10 is less than −3 because it is further left.",
    model="A horizontal number line through 0, and the thermometer (higher = warmer = greater).",
    avoid="Saying “minus”; saying “bigger” (say greater, further right). Finding the difference (a later step).",
    strands=["multiplication (fluency)", "negative numbers (last week)", "area (last month)", "decimals (last term)"],
    checks=["24 < 42.", "1, 0, −1, −2.", "The greatest of 35, 53, 5 is 53."],
    gate="if a student says −10 > −3 “because 10 > 3”, stop: build 0 to 10, then −10 to 0, and read greater = further right.",
    vocab=[("less than", "further left on the number line"), ("greater than", "further right on the number line"),
           ("ascending", "in order from the smallest to the greatest")],
    words=["“Which number is further left? That one is less.”", "“7 > 4, but is −7 > −4? What is different?”",
           "“Are positive numbers ever less than negative numbers?”", "“The open side of the sign faces the greater number.”"],
    routine="Place both numbers on the line, choose the one further right, write the sign, say the stem.",
    route=["Compare positives: further right is greater.", "Compare negatives: −7 < −4.", "Across 0: every positive beats every negative.",
           "Thermometer: higher is warmer is greater.", "Order a set: place on the line, read left to right; descending reverses it."],
    ido_watch=["<b>−7 > −4 “because 7 > 4”:</b> “Put both on the line. Which is further left?”", "<b>Reads < backwards:</b> “The open side faces the greater number.”"],
    talk="Partner A places the numbers on the line; partner B writes the sign and says the stem. Swap.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Where is −10? Where is 5? Which is further right?”", "<b>Circles −3 as less than −3:</b> “Is −3 less than itself?”"],
    stuck="Give a number line −10 to 10. Put a finger on each number; the right finger is greater.",
    indep="Check every student's first ★ problem within 2 minutes. Number lines on the table.",
    skip="Protect: compare 2 numbers on the line and order a small set ascending. Leave ★★★ until comparing is secure.",
    exits=["−6 < −2: further left is less (negatives).", "−5, −1, 0, 3: orders a mixed set."],
    show="Show “−45, −81, 0, 56 is in ascending order”. True or false? (False: −81 is less than −45.)",
    stems="“___ is less than ___ because it is further left.” “Positive numbers are always greater than negative numbers.” “Ascending means smallest to greatest.”",
    support="Number line −10 to 10, thermometer pictures, number cards, mini whiteboards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: less than, greater than, ascending.",
                      point="The number line shows size by position: every step right is 1 more, so the number further right is greater, even for negatives (−4 is right of −7).",
                      ell="Point left: “less”; point right: “greater”. Students echo and point.",
                      student="“−7 is less than −4 because it is further left.” Choral, partner, alone.",
                      tier2="Number line on the desk; two fingers on two numbers; the right finger wins.",
                      watch="Students who compare the digits only. Response: “Where is it on the line?”")

attach(L, {
    "prereq": [
        N("In this problem we compare 2 numbers.", "24 is further left than 42, so 24 < 42.", ["Look at the tens: 2 tens and 4 tens.", "24 is less.", "Write <."],
          "Frame: “24 is less than 42.”", "Place both on a number line.", "Writing >. Response: “The open side faces the greater number.”", tools=[CMP(24, 42)]),
        N("In this problem we count back through 0.", "1, 0, then −1: one less than 0 is −1.", ["Say 1, 0.", "One less: −1.", "Write −1."],
          "Frame: “One less than 0 is −1.”", "Number line.", "Writing 1. Response: “After 0 going down is −1.”", tools=[NL(-3, 3)]),
        N("In this problem we find the greatest number.", "53 has the most tens, so it is the greatest.", ["Look at the tens.", "53 has 5 tens.", "Circle 53."],
          "Frame: “53 is the greatest.”", "Base 10 blocks.", "Circling 35. Response: “Compare the tens first.”",
          stuck="Gate: if comparing positives is not secure, use a number line first.", tools=[NL(0, 60)]),
    ],
    "ido": [
        N("In this problem we compare 2 negative numbers.", "−7 is further left than −4, so −7 is less, even though 7 > 4.",
          ["Find −7 and −4 on the line.", "Which is further left? −7.", "Write −7 < −4."], "Point and echo: “further left, less”.", "Two fingers on the line.",
          "Writing >. Response: “7 > 4, but −7 is further left.”", say="“Which number is further left?”", student="“−7 is less than −4 because it is further left.”",
          tools=[NL(-8, 2), CMP(-7, -4)]),
        N("In this problem we compare temperatures.", "Higher on the thermometer is warmer and greater: −1 > −3.", ["Read Monday: −3.", "Read Tuesday: −1.", "−1 is higher: warmer.", "Write −3 < −1."],
          "Gesture up: “warmer”.", "Turn the line upright like a thermometer.", "Saying −3 is warmer. Response: “Which is closer to 0 and higher?”", tools=[NL(-6, 4)]),
        N("In this problem we order numbers.", "Place each number on the line, then read left to right: −5, −1, 0, 3.", ["Place 3, −5, 0, −1.", "Start at the left.", "Write −5, −1, 0, 3."],
          "Frame: “Ascending means smallest to greatest.”", "Number cards on a floor line.", "Writing −1, −5. Response: “Which is further left?”", tools=[NL(-6, 4)]),
    ],
    "wedo": [
        N("In this problem we compare across 0.", "Positive numbers are right of 0, so −2 < 1. −6 is right of −9, so −6 > −9.", ["Place both.", "Choose the one further right.", "Write the sign."],
          "Partner A places, B writes.", "Number line.", "Writing −6 < −9. Response: “Which is further left?”", tools=[NL(-10, 2)]),
        N("In this problem we check Tiny's idea.", "−10 is left of 0 and 5 is right of 0, so −10 < 5. Tiny is wrong.", ["Find −10.", "Find 5.", "Circle False."],
          "Frame: “Tiny is wrong because −10 is further left.”", "Number line −10 to 10.", "Circling True. Response: “Where is −10?”", tools=[NL(-10, 10)]),
        N("In this problem we order descending.", "Descending: start at the right and move left: 6, 3, 0, −4, −7.", ["Place the numbers.", "Start at the right.", "Write 6, 3, 0, −4, −7."],
          "Frame: “Descending means greatest to smallest.”", "Number cards.", "Writing −7 before −4. Response: “Which is further right?”", tools=[NL(-8, 7)]),
        N("In this problem we circle all that apply.", "Less than −3 means further left: −8 and −5.", ["Find −3.", "Look left of −3.", "Circle −8 and −5."],
          "Read: “circle ALL”.", "Number line.", "Circling −1. Response: “Is −1 left of −3?”", tools=[NL(-9, 3)]),
    ],
    "youdo": [
        N("In this problem we compare 2 negatives.", "−5 is further left, so −5 < −2.", ["1. Find both.", "2. Which is further left?", "3. Write <."], "Frame: “−5 is less than −2.”",
          "Two fingers on the line.", "Writing >. Response: “Further left is less.”", tell="“Look at the line, not the digit.”", tools=[CMP(-5, -2)]),
        N("In this problem we compare across 0.", "−3 < 2 (positive beats negative); 0 > −4 (0 is right of −4).", ["1. Is it positive or negative?", "2. Place both.", "3. Write the sign."],
          "Frame: “___ is greater because it is further right.”", "Number line.", "Writing 0 < −4. Response: “0 is right of −4.”", tell="“Positive is always greater than negative.”", tools=[NL(-5, 3)]),
        N("In this problem we choose the warmer temperature.", "−2 is higher than −6, so −2 °C is warmer.", ["1. Find −6.", "2. Find −2.", "3. Circle the higher one."],
          "Gesture up: “warmer”.", "Thermometer picture.", "Circling −6. Response: “Which is closer to 0?”", tell="“Warmer is higher.”", tools=[NL(-8, 2)]),
        N("In this problem we order ascending.", "★★ Left to right: −8, −2, 1, 4.", ["1. Place the cards.", "2. Start at the left.", "3. Write the order."],
          "Frame: “Smallest first.”", "Cut-out cards on a line.", "Writing −2, −8. Response: “Which is further left?”", tell="“Cross off each card as you use it.”", tools=[NL(-9, 5)]),
        N("In this problem we order descending.", "★★ Right to left: 5, −1, −3, −9.", ["1. Place the cards.", "2. Start at the right.", "3. Write the order."],
          "Frame: “Greatest first.”", "Cards on a line.", "Writing −9 before −3. Response: “Which is further right?”", tell="“Descending: start with the greatest.”", tools=[NL(-10, 6)]),
        N("In this problem we circle 1 answer.", "★★ −10 is furthest left, so it is the smallest.", ["1. Place all 4.", "2. Find the furthest left.", "3. Circle c)."],
          "Read the choices aloud.", "Number line.", "Circling 0. Response: “Is anything left of 0?”", tell="“Smallest is furthest left.”", tools=[NL(-10, 4)]),
        N("In this problem we decide true or false.", "★★★ −8 is left of −3 (true); −1 is left of 0 (false); −81 is less than −45, so the order is wrong (false).",
          ["1. Read each one.", "2. Check on the line.", "3. Circle True or False."], "Read each line aloud.", "Number line.", "Calling −1 > 0 true. Response: “Where is −1?”",
          tell="“Check every number on the line.”", reveals="Rejects the bigger digit error. Skip if overloaded.", tools=[NL(-90, 60)]),
        N("In this problem we find numbers between.", "★★★ Between −4 and 0 are −3, −2, −1: right of −4 and left of 0.", ["1. Find −4 and 0.", "2. Look between them.", "3. Write 3 numbers.", "4. Explain."],
          "Frame: “___ is greater than −4 and less than 0.”", "Number line.", "Writing −5. Response: “Is −5 right of −4?”", tell="“Explain with the number line.”",
          reveals="Reasons about a range. Skip if overloaded.", tools=[NL(-6, 2)]),
    ],
    "exit": [
        N("In this problem we compare 2 negatives.", "−6 is further left: −6 < −2.", ["Place both.", "Write <."], "Read the problem aloud.", "Allow a number line.",
          "Writing >. Note it for tomorrow.", reveals="−6 < −2. Compares negatives by position."),
        N("In this problem we order 4 numbers.", "−5, −1, 0, 3.", ["Place them.", "Read left to right."], "Read the problem aloud.", "Allow a number line.",
          "Ordering by digit. Note it for tomorrow.", reveals="−5, −1, 0, 3. Orders a mixed set."),
    ],
})
finish(L)
