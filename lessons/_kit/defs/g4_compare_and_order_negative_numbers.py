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
    Wm(big("2 hours = {B} minutes"), "120", "2 hours = ___ minutes", "Time", "last term"),
    Wm(big("Area of a 5 cm by 3 cm rectangle = {B} square cm"), "15", "Area of a 5 cm by 3 cm rectangle = ___ square cm", "Area", "last month"),
    calc("345 + 278 =", "623", "Addition", "earlier grade"),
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
        dict(prompt=f"Luay says: “{M}10 is greater than 5 because 10 is greater than 5.” Circle True or False.", work=TF,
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
        dict(wide=True, prompt="Order from smallest to greatest (ascending).", svg=cards([2, -6, 0, -3]), work=order_line(4), a="−6, −3, 0, 2"),
    ],
)
L["student_intro"] = "In this lesson we will compare and order numbers, including negative numbers, on a number line."
finish_warm(L, WARM4, "Multiplication chart for box 1; a clock or a time number line for box 2; squared paper for box 3; base-10 blocks for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 4 · Step 4 · Compare and order negative numbers"
L["guide_url"] = "https://drive.google.com/file/d/1KkHmVEmPjrq8-kI5PRIDfouRAd6ZD57_/view"
L["guide"] = guide(
    one="Numbers are ordered by their place on a number line: further left = less, further right = greater, so −7 < −4 and every positive number is greater than every negative number: “___ is less than ___ because it is further left on the number line.”",
    dnm="order by position, not by the digit: −10 is less than −3 because it is further left.",
    model="A horizontal number line through 0, and the thermometer (higher = warmer = greater).",
    avoid="Saying “minus”; saying “bigger” (say greater, further right). Finding the difference (a later step).",
    strands=["multiplication (fluency)", "time (last term)", "area (last month)", "addition (earlier grade)"],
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
    wedo_watch=["<b>Agrees with Luay:</b> “Where is −10? Where is 5? Which is further right?”", "<b>Circles −3 as less than −3:</b> “Is −3 less than itself?”"],
    stuck="Give a number line −10 to 10. Put a finger on each number; the right finger is greater.",
    indep="Check every student's first ★ problem within 2 minutes. Number lines on the table.",
    skip="Protect: compare 2 numbers on the line and order a small set ascending. Leave ★★★ until comparing is secure.",
    exits=["−6 < −2: further left is less (negatives).", "−6, −3, 0, 2: orders a mixed set."],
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
        N("In this problem we check Luay's idea.", "−10 is left of 0 and 5 is right of 0, so −10 < 5. Luay is wrong.", ["Find −10.", "Find 5.", "Circle False."],
          "Frame: “Luay is wrong because −10 is further left.”", "Number line −10 to 10.", "Circling True. Response: “Where is −10?”", tools=[NL(-10, 10)]),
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
        N("In this problem we compare 2 negatives.", "−6 is further left, 4 steps below −2, so −6 < −2.", ["Place both.", "Write <."], "Read the problem aloud.", "Allow a number line.",
          "Writing >. Note it for tomorrow.", reveals="−6 < −2. Compares negatives by position.", tools=[NL(-7, 1, marks=[-6, -2]), CMP(-6, -2)]),
        N("In this problem we order 4 numbers.", "Each number has one place on the line; reading left to right gives smallest to greatest: −6, −3, 0, 2.", ["Place them.", "Read left to right."], "Read the problem aloud.", "Allow a number line.",
          "Ordering by digit. Note it for tomorrow.", reveals="−6, −3, 0, 2. Orders a mixed set.", tools=[NL(-7, 3, marks=[2, -6, 0, -3])]),
    ],
})
finish(L)


# ---------------------------------------------------------------- 26 Nov: support cards + warm-up guides (QA qw5)
from lessons import _gd as _gd0


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = (p.get("guide") or "") + _gd0(support=s)


FLOOR = "Make a floor number line with tape: −10 to 10, 0 in the middle."


def _cmp(a, b, lo, hi):
    lt = a if a < b else b
    return _S([FLOOR, f"One student stands on {a}, one on {b}.", f"The student further left ({lt}) is on the less number."],
              [f"Draw a number line from {lo} to {hi}.", f"Mark {a} and {b} with dots.", "The open side of the sign faces the dot further right."],
              "“Further left is less, further right is greater.”", [NL(lo, hi, marks=[a, b]), CMP(a, b)])


def _ord(nums, lo, hi, desc=False):
    first = "right" if desc else "left"
    return _S([FLOOR, "Give each student one number card: " + ", ".join(str(n).replace("-", "−") for n in nums) + ".", "Students stand on their numbers.", f"Read the names from the {first}."],
              [f"Draw a number line {lo} to {hi}.", "Mark each number with a dot.", f"Write them from the {first} end."],
              "“The number line puts them in order for us.”", [NL(lo, hi, marks=list(nums)), {"k": "numcards", "from": lo, "to": hi}])


_add_support(L, {
    "prereq": [
        _S(["Build 24 and 42 with base-10 blocks.", "42 has more tens."], ["Mark 24 and 42 on a 0 to 50 number line."], "“42 is further right, so 24 < 42.”", [NL(0, 50, step=2, marks=[24, 42]), CMP(24, 42)]),
        _S([FLOOR, "Walk back 1 step at a time: 1, 0, −1, −2."], ["Draw a number line −3 to 3. Jump back from 1."], "“1 less than 0 is −1.”",
           [NL(-3, 3, jumps=[[1, 0, "−1"], [0, -1, "−1"], [-1, -2, "−1"]])]),
        _S(["Build 35, 53 and 5 with base-10 blocks.", "53 has the most tens."], ["Mark 5, 35 and 53 on a 0 to 60 number line."], "“53 is furthest right.”", [NL(0, 60, step=5, marks=[5, 35, 53])]),
    ],
    "ido": [
        _cmp(-7, -4, -8, 2),
        _S(["Stand a ruler upright as a thermometer, 0 in the middle.", "Put a clip at −3 and at −1.", "The higher clip is warmer."], ["Draw a thermometer from −6 to 2.", "Color up to −3 and −1."],
           "“Higher is warmer is greater.”", [NL(-6, 2, marks=[-3, -1]), CMP(-3, -1)]),
        _ord([3, -5, 0, -1], -6, 4),
    ],
    "wedo": [
        _S([FLOOR, "Stand on −2 and 1, then −6 and −9.", "The student further right is on the greater number."], ["Draw −10 to 2. Mark all 4 numbers."], "“Positive is right of 0, so it is greater.”",
           [NL(-10, 2, marks=[-2, 1, -6, -9])]),
        _cmp(-10, 5, -10, 10),
        _ord([-4, 6, -7, 0, 3], -8, 7, desc=True),
        _S([FLOOR, "One student stands on −3.", "Students with −1, −8, 2, −5, −3 cards step on.", "Who is left of −3?"], ["Draw −9 to 3. Shade everything left of −3."],
           "“Less than −3 is further left. −3 is not less than itself.”", [NL(-9, 3, marks=[-1, -8, 2, -5, -3])]),
    ],
    "youdo": [
        _cmp(-5, -2, -6, 0),
        _S([FLOOR, "Stand on −3 and 2, then 0 and −4."], ["Draw −5 to 3. Mark the 4 numbers."], "“0 is right of every negative number.”", [NL(-5, 3, marks=[-3, 2, 0, -4])]),
        _S(["Stand a ruler upright as a thermometer.", "Clip −6 and −2. The higher clip is warmer."], ["Draw a thermometer −8 to 0. Color to −6 and to −2."],
           "“−2 is closer to 0, so it is warmer.”", [NL(-8, 0, marks=[-6, -2])]),
        _ord([-2, 4, -8, 1], -9, 5),
        _ord([-3, -9, 5, -1], -10, 6, desc=True),
        _S([FLOOR, "Stand on −4, 0, −10 and 3.", "Who is furthest left?"], ["Draw −10 to 4. Mark the 4 choices."], "“The smallest number is furthest left.”", [NL(-10, 4, marks=[-4, 0, -10, 3])]),
        _S(["Use the floor line for −8 and −3, then −1 and 0.", "For −45 and −81 use cards on a −90 to 60 line drawn in 10s."], ["Draw −90 to 60 in steps of 10. Mark −81, −45, 0, 56."],
           "“−81 is further left than −45, so it comes first.”", [NL(-90, 60, step=10, marks=[-81, -45, 0, 56])]),
        _S([FLOOR, "One student on −4, one on 0.", "Other students stand between them."], ["Draw −6 to 2. Shade between −4 and 0."], "“Between −4 and 0 means right of −4 and left of 0.”",
           [NL(-6, 2, marks=[-4, 0])]),
    ],
    "exit": [
        _cmp(-6, -2, -7, 1),
        _ord([2, -6, 0, -3], -7, 3),
    ],
})

L["warm4_guides"] = [
    _gd0(intro="We find 9 × 6.", steps=["10 × 6 = 60.", "Take away 1 six: 60 − 6.", "54."], point="9 sixes is 1 six less than 10 sixes.", ell="Frame: “9 groups of 6 is ___.”",
         tier2="Multiplication chart: read down the 6 column.", watch="Writing 56. Response: “10 sixes take away 1 six.”", tools=[{"k": "multchart", "col": 6, "hit": [9, 6]}],
         support=_S(["Make 10 rows of 6 counters. Take 1 row away.", "Count: 54."], ["Draw a 9 by 6 array.", "Count in 6s down the rows."], "“9 × 6 = 54.”", [{"k": "array", "rows": 9, "cols": 6, "showTotal": True}])),
    _gd0(intro="We change 2 hours to minutes.", steps=["1 hour = 60 minutes.", "2 hours = 60 + 60.", "120 minutes."], point="Each hour is 60 minutes, so 2 hours is 2 groups of 60.", ell="Frame: “2 hours is ___ minutes.”",
         tier2="Clock: turn the minute hand around 2 times.", watch="Writing 200. Response: “How many minutes in 1 hour?”", tools=[{"k": "convert", "pair": "h-min", "rows": [1, 2]}],
         support=_S(["Turn the minute hand of a clock round 2 full times.", "Count 60, 120."], ["Draw a bar of 2 parts, 60 in each."], "“2 groups of 60 is 120.”",
                    [{"k": "clock", "time": "8:00", "to": "10:00"}, {"k": "convert", "pair": "h-min", "rows": [1, 2]}])),
    _gd0(intro="We find the area of a 5 cm by 3 cm rectangle.", steps=["3 rows of 5 squares.", "5 + 5 + 5 = 15.", "15 square cm."], point="Area counts the squares inside: 3 rows of 5 is 3 × 5.",
         ell="Frame: “The area is ___ square cm.”", tier2="Square tiles.", watch="Writing 16 (perimeter). Response: “Count the squares inside.”", tools=[{"k": "areatiles"}, {"k": "array", "rows": 3, "cols": 5}],
         support=_S(["Cover a 5 by 3 rectangle with square tiles.", "Count the tiles: 15."], ["Draw it on squared paper. Count 3 rows of 5."], "“Area is the squares inside.”", [{"k": "grid", "cols": 5, "rows": 3}])),
    _gd0(intro="We add 345 and 278.", steps=["Ones: 5 + 8 = 13. Write 3, exchange 1 ten.", "Tens: 4 + 7 + 1 = 12. Write 2, exchange 1 hundred.", "Hundreds: 3 + 2 + 1 = 6."],
         point="10 ones make 1 ten and 10 tens make 1 hundred, so we exchange.", ell="Frame: “I exchange 10 ___ for 1 ___.”", tier2="Base-10 blocks.", watch="Writing 513 (no exchange). Response: “13 ones is 1 ten and 3 ones.”",
         tools=[{"k": "column", "op": "+", "a": 345, "b": 278}],
         support=_S(["Build 345 and 278 with base-10 blocks.", "Put the ones together: 13. Exchange 10 ones for 1 ten.", "Do the same with the tens."], ["Draw the blocks as squares, sticks and dots. Ring 10 to exchange."],
                    "“345 + 278 = 623.”", [{"k": "column", "op": "+", "a": 345, "b": 278}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 345}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 4 CCSS: Ordering negative numbers is Grade 6 (6.NS.C.7)."
