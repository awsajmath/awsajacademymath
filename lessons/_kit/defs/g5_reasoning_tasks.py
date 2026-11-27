"""Grade 5 · Reasoning tasks. End-of-year review (G5 W38), custom lesson (no WRM step), CCSS 5.OA.A.1.
Reasoning with the year's number work: always, sometimes or never; true or false with "Explain"; spot the mistake;
odd one out; find all the possibilities; find 2 numbers from clues. One routine: try examples, look for a pattern,
explain with math words and a model, and test a counterexample. Test formats practised: multiple choice, "circle all
that apply", True / False with "Explain", a multi-step puzzle with its own working grid. Year build yb71."""
from defs._yb71 import N, attach, finish_warm, guide, gd, fr, TF, wq, Wm, calc, mc, choices

ASN = choices(["always", "sometimes", "never"])
GRID = {"k": "grid"}

WARM4 = [
    calc("9 × 7 =", "63", "Multiplication facts", "fluency"),
    Wm(wq("Circle the 3D shape a net of 5 squares can make.") + choices(["cube", "open box", "pyramid"]), "open box", "A net of 5 squares makes ___.", "Nets", "last week"),
    calc("1/10 of 90 =", "9", "Fractions", "last month"),
    calc("2/3 + 1/6 =", "5/6", "Add fractions", "last term"),
]

L = dict(
    id="G5_Reasoning_tasks", warm_h=30, check_h=46,
    tools=["grid", "counters", "fractionbar", "numberline"],
    grade="Grade 5",
    title="Reasoning tasks",
    ican="I can explain my thinking with examples and math words.",
    ccss="5.OA.A.1",
    wrm="Custom end-of-year lesson · no WRM step",
    prereq=[
        calc("0.5 + 0.25 =", "0.75", "Add decimals", "check"),
        dict(q=wq("Is 15 odd or even? Circle.") + choices(["odd", "even"]), a="odd", slide="Is 15 odd or even?"),
        dict(q=wq("Circle the multiple of 4.") + choices(["18", "24", "30"]), a="24", slide="Which is a multiple of 4: 18, 24 or 30?"),
    ],
    intro=dict(
        vocab=[("reason", "explain why with math"), ("example", "one case that shows an idea"), ("always / sometimes / never", "true every time / some times / no times")],
        rule="Try examples. Look for a pattern. Explain with math words. 1 example that does not work shows it is not always true.",
        stem="It is ___ true because ___. For example, ___.",
    ),
    ido=[
        dict(prompt="The sum of 2 odd numbers is even. Circle always, sometimes or never.", work=ASN,
             a="always (3 + 5 = 8, 7 + 9 = 16: the 2 odd ones make a pair)", notes="Try examples: 3 + 5 = 8, 1 + 7 = 8, 11 + 9 = 20. Each odd number has 1 left over; 2 left overs make a pair."),
        dict(multistep=True, prompt="Tiny says: “Multiplying always makes a number bigger.” Circle True or False. Explain.", work=TF,
             a="False. 6 × 1 = 6 and 6 × 0.5 = 3. 1 example shows it is not always true.", notes="Look for a counterexample: × 1 keeps it the same; × 0.5 makes it smaller."),
        dict(multistep=True, prompt="Circle the odd one out. Explain.", work=mc(["1/2", "0.5", "5/10", "0.05"]), a="d) 0.05 (the others are all one half)",
             notes="1/2 = 0.5 = 5/10. 0.05 is 5 hundredths, not 5 tenths."),
    ],
    wedo=[
        dict(prompt="A multiple of 6 is a multiple of 3. Circle always, sometimes or never.", work=ASN, a="always (6 = 2 × 3, so every multiple of 6 is a multiple of 3)"),
        dict(prompt="A rectangle is a square. Circle always, sometimes or never.", work=ASN, a="sometimes (only when all 4 sides are equal)"),
        dict(multistep=True, prompt="Kim says: “3.4 × 10 = 3.40.” Circle True or False. Explain.", work=TF, a="False. Each digit moves 1 place to the left: 3.4 × 10 = 34."),
        dict(prompt="Use the digits 1, 2 and 3 once each. How many 3-digit numbers can you make? Circle.", work=mc(["3", "6", "9", "12"]),
             a="b) 6 (123, 132, 213, 231, 312, 321)"),
    ],
    youdo=[
        dict(stars=1, prompt="An even number ends in 0, 2, 4, 6 or 8. Circle always, sometimes or never.", work=ASN, a="always"),
        dict(multistep=True, stars=1, prompt="3/4 is greater than 2/3. Circle True or False. Explain.", work=TF, a="True. 3/4 = 9/12 and 2/3 = 8/12."),
        dict(multistep=True, stars=1, prompt="Circle the odd one out. Explain.", work=mc(["12", "18", "24", "32"]), a="d) 32 (the others are multiples of 6)"),
        dict(stars=2, prompt="The product of 2 even numbers is a multiple of 4. Circle always, sometimes or never.", work=ASN,
             a="always (each even number has a factor 2, so 2 × 2 = 4 is a factor)"),
        dict(multistep=True, stars=2, prompt="Tiny says: “0.25 is greater than 0.3, because 25 is greater than 3.” Circle True or False. Explain.", work=TF,
             a="False. 0.3 = 0.30 and 30 hundredths is more than 25 hundredths."),
        dict(stars=2, prompt="Circle all the numbers equal to 1/4.", work=choices(["0.25", "25/100", "2/8", "0.4"]), a="0.25, 25/100 and 2/8"),
        dict(stars=3, prompt="2 numbers have a sum of 20 and a product of 96. Find the numbers.", work=fr("{B} and {B}"), a="8 and 12 (8 + 12 = 20, 8 × 12 = 96)",
             multistep=True),
        dict(multistep=True, stars=3, prompt="Tiny says: “Add 1 to the numerator and the denominator. The fraction stays equal.” Circle True or False. Explain.", work=TF,
             a="False. 1/2 becomes 2/3, and 2/3 is not equal to 1/2."),
    ],
    exit=[
        dict(wide=True, prompt="The sum of 3 odd numbers is odd. Circle always, sometimes or never.", work=ASN, a="always"),
        dict(wide=True, prompt="0.6 is greater than 0.58. Circle True or False.", work=TF, a="True (0.60 > 0.58)"),
    ],
)
L["student_intro"] = "In this lesson we will reason about numbers. We explain our thinking with examples."

L["guide_src"] = "Awsaj custom guide (Guide D format) · 5.OA.A.1"
L["guide_url"] = ""
L["guide"] = guide(
    one="We reason by trying examples, finding the pattern and explaining with math words: “It is ___ true because ___. For example, ___.”",
    dnm="1 example that does not work proves “not always”. Many examples that work are a pattern; a model (pairs of counters, a fraction bar) shows why.",
    model="Counters in pairs for odd and even; place value charts for decimals; fraction bars for comparing fractions.",
    avoid="Answering from a feeling (“it looks bigger”). Saying “always” after only 1 example.",
    strands=["multiplication facts (fluency)", "nets (last week)", "fractions of amounts (last month)", "add fractions (last term)"],
    checks=["0.5 + 0.25 = 0.75.", "15 is odd.", "24 is a multiple of 4."],
    gate="if students cannot sort odd and even numbers, stop: build each number with counters in pairs; an odd number has 1 left over.",
    vocab=[("reason", "explain why with math"), ("example", "one case that shows an idea"), ("always / sometimes / never", "true every time / some times / no times")],
    words=["“Try 3 examples. What do you notice?”", "“Can you find 1 example where it does not work?”", "“How do you know? Show me with a model.”",
           "“Is it always, or only sometimes?”"],
    routine="Read the statement. Try 3 examples. Look for one that does not work. Decide. Explain with the stem and a model.",
    route=["Odd + odd with counters in pairs.", "A counterexample: × 1, × 0.5.", "Odd one out: the same value in 3 forms.", "Multiples and factors.",
           "Shapes: sometimes true.", "Find all the possibilities in order."],
    ido_watch=["<b>Says “sometimes” after 1 try:</b> “Try 3 more. Is there one that does not work?”", "<b>Agrees with Tiny:</b> “Try 6 × 0.5.”"],
    talk="Partner A tries 2 examples. Partner B looks for 1 that does not work. Together: decide and say the stem.",
    wedo_watch=["<b>Says a rectangle is never a square:</b> “Is a square a rectangle with equal sides?”", "<b>Finds 3 numbers:</b> “Start with 1 first: 123, 132. Then 2 first.”"],
    stuck="Give counters, a place value chart and fraction bars. Build 2 examples before deciding.",
    indep="Check every student's first ★ problem within 2 minutes. Read each statement aloud. Ask for an example with every answer.",
    skip="Protect: always / sometimes / never with examples, and True or False with a reason. Leave the sum and product puzzle (★★★ 7) and the fraction claim (★★★ 8) for students who finish.",
    exits=["3 odd numbers: always odd.", "0.6 > 0.58: True."],
    show="Show “Multiplying always makes a number bigger.” “Find 1 example that breaks it.” 6 × 0.5 = 3.",
    stems="“It is ___ true because ___.” “For example, ___.” “This example does not work: ___.”",
    support="Counters, place value charts, fraction bars, a hundred square.",
)
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a cut-out net for box 2, a bar of 10 parts for box 3 and fraction strips for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: reason, example and always / sometimes / never.",
                      point="An example shows one case. To say “always” we need a reason that works for every case; to say “not always” 1 example that breaks it is enough.",
                      ell="Use 3 cards: always (every time), sometimes (some times), never (no times). Students hold up a card for simple statements.",
                      student="“It is always true because ___. For example, ___.” Choral, partner, alone.",
                      tier2="Counters in pairs: build 3 + 5 and see the pairs.",
                      watch="Students who decide after 1 example. Response: “Try 2 more. Look for one that breaks it.”")

attach(L, {
    "prereq": [
        N("In this problem we add decimals.", "5 tenths + 25 hundredths: 0.50 + 0.25 = 0.75.", ["Write 0.50.", "Add 0.25: 0.75."], "Frame: “0.5 + 0.25 = 0.75.”",
          "Hundred square: shade 50, then 25.", "Writing 0.30. Response: “0.5 is 50 hundredths.”", tools=[{"k": "decimalgrid", "shaded": 50, "shaded2": 25}]),
        N("In this problem we sort odd and even.", "15 in pairs leaves 1 over, so 15 is odd.", ["Look at the ones digit: 5.", "5 is odd."], "Frame: “15 is odd.”",
          "15 counters in pairs.", "Circling even. Response: “Is there 1 left over?”", tools=[{"k": "counters", "n": 15, "rows": 2}]),
        N("In this problem we find a multiple of 4.", "4 × 6 = 24, so 24 is a multiple of 4. 18 and 30 are not.", ["Count in 4s.", "24 is in the count."],
          "Frame: “24 is a multiple of 4.”", "Multiplication chart: the 4 column.", "Circling 18. Response: “Count in 4s: do you say 18?”",
          tools=[{"k": "multchart", "col": 4}]),
    ],
    "ido": [
        N("In this problem we test a statement.", "Each odd number is pairs and 1 left over. 2 left overs make 1 more pair, so the sum is always even.",
          ["Try 3 + 5 = 8.", "Try 7 + 9 = 16.", "Explain with pairs."], "Frame: “It is always true because the 2 left overs make a pair.”",
          "Counters: build 3 and 5 in pairs.", "Saying sometimes. Response: “Can you find 1 that does not work?”", say="“Try 3 examples. What do you notice?”",
          tools=[{"k": "counters", "n": 8, "rows": 2}]),
        N("In this problem we find a counterexample.", "6 × 1 = 6 (the same) and 6 × 0.5 = 3 (smaller). 1 example is enough to show “not always”.",
          ["Try 6 × 2 = 12.", "Try 6 × 0.5 = 3.", "Circle False."], "Frame: “It is not always true. For example, 6 × 0.5 = 3.”",
          "Number line: 6, then half of 6.", "Circling True. Response: “Try × 1 and × 0.5.”", tools=[{"k": "numberline", "from": 0, "to": 12}]),
        N("In this problem we find the odd one out.", "1/2 = 0.5 = 5/10: all one half. 0.05 is 5 hundredths, so it is different.", ["Change each to a decimal.", "Which is different?", "Circle d)."],
          "Frame: “0.05 is the odd one out because ___.”", "Hundred square: 50 shaded and 5 shaded.", "Circling 5/10. Response: “5/10 is 5 tenths: 0.5.”",
          tools=[{"k": "decimalgrid", "shaded": 50}]),
    ],
    "wedo": [
        N("In this problem we test a statement.", "6 = 2 × 3, so 6, 12, 18 are all 3s too: always.", ["Try 6, 12, 18.", "Each is in the 3s.", "Circle always."],
          "Frame: “It is always true because 6 is 2 lots of 3.”", "Multiplication chart: 3 and 6 columns.", "Saying sometimes. Response: “Find a multiple of 6 that is not in the 3s.”",
          tools=[{"k": "multchart", "col": 3}]),
        N("In this problem we test a shape statement.", "A rectangle has 4 right angles. Only some rectangles have 4 equal sides: sometimes.",
          ["Draw a long rectangle: not a square.", "Draw a square: it is a rectangle.", "Circle sometimes."], "Frame: “It is sometimes true.”",
          "Sort rectangle cards.", "Circling never. Response: “Is a square a rectangle?”", tools=[{"k": "shapes2d", "shapes": ["rectangle", "square"]}]),
        N("In this problem we spot a mistake.", "× 10 makes each digit 10 times bigger: 3 ones → 3 tens. 3.4 × 10 = 34.", ["Place value chart: 3.4.", "Each digit 1 place left.", "34. Circle False."],
          "Frame: “3.4 × 10 = 34.”", "Place value chart with digit cards.", "Circling True. Response: “Is 3.40 bigger than 3.4?”",
          tools=[{"k": "pvchart", "cols": ["T", "O", "t"], "digits": "3.4"}]),
        N("In this problem we find all the ways.", "Work in order: 1 first (123, 132), 2 first (213, 231), 3 first (312, 321). 6 numbers.",
          ["List with 1 first.", "Then 2 first, then 3 first.", "Count: 6."], "Frame: “I work in order, so I find them all.”",
          "Digit cards 1, 2, 3 to move.", "Finding 3 or 4. Response: “Start with 1. What can come next?”"),
    ],
    "youdo": [
        N("In this problem we test a statement.", "Even numbers are pairs; the ones digit shows it: 0, 2, 4, 6 or 8. Always.", ["Try 14, 30, 58.", "Circle always."],
          "Frame: “It is always true.”", "Hundred square: color the evens.", "Circling sometimes. Response: “Find an even number that ends in 5.”",
          tell="“Try 3 examples first.”", tools=[{"k": "hundred", "multiples": 2}]),
        N("In this problem we compare fractions.", "Change to twelfths: 3/4 = 9/12 and 2/3 = 8/12. 9/12 > 8/12: True.", ["3/4 = 9/12.", "2/3 = 8/12.", "Circle True."],
          "Frame: “9 twelfths is more than 8 twelfths.”", "Fraction bars of 4 and 3 parts, the same length.", "Circling False. Response: “Make the parts the same size.”",
          tell="“Use the same denominator.”", tools=[{"k": "fractionlines", "dens": [3, 4, 12]}]),
        N("In this problem we find the odd one out.", "12, 18 and 24 are multiples of 6. 32 is not.", ["Count in 6s.", "32 is not in the count.", "Circle d)."],
          "Frame: “32 is the odd one out because ___.”", "Multiplication chart: the 6 column.", "Circling 12. Response: “What do 3 of them share?”",
          tell="“Find what 3 numbers share.”", tools=[{"k": "multchart", "col": 6}]),
        N("In this problem we test a statement.", "Each even number has a 2 in it. 2 × 2 = 4, so the product is a multiple of 4: 2 × 6 = 12, 4 × 6 = 24.",
          ["Try 2 × 6 = 12.", "Try 4 × 10 = 40.", "Circle always."], "Frame: “It is always true because ___.”", "Arrays of counters.",
          "Circling sometimes. Response: “Find 2 even numbers that do not work.”", tell="“Look for a pattern, then a reason.”"),
        N("In this problem we spot a mistake.", "0.3 = 0.30. 30 hundredths > 25 hundredths, so 0.3 is greater.", ["Write 0.3 as 0.30.", "Compare 30 and 25.", "Circle False."],
          "Frame: “0.30 is more than 0.25.”", "Hundred square: shade 30 and 25.", "Circling True. Response: “Write 0.3 with 2 decimal places.”",
          tell="“Give both numbers the same number of places.”", tools=[{"k": "decimalgrid", "shaded": 30}]),
        N("In this problem we circle all equal to 1/4.", "1/4 = 0.25 = 25/100 = 2/8. 0.4 is 4 tenths: not a quarter.", ["Change each to a decimal.", "Which are 0.25?", "Circle 3."],
          "Frame: “___ is equal to 1/4.”", "Hundred square: 25 shaded.", "Circling 0.4. Response: “0.4 is 40 hundredths.”", tell="“There can be more than 1 answer.”",
          tools=[{"k": "decimalgrid", "shaded": 25}]),
        N("In this problem we use 2 clues.", "Pairs that make 20: 10 and 10 (100), 9 and 11 (99), 8 and 12 (96). 8 and 12.", ["List pairs with sum 20.", "Find each product.", "8 × 12 = 96."],
          "Frame: “8 + 12 = 20 and 8 × 12 = 96.”", "Table on the grid: pair, sum, product.", "Stopping at 1 clue. Response: “Check both clues.”",
          tell="“Make a table on the grid.”", reveals="Works systematically.", tools=[GRID]),
        N("In this problem we test a claim.", "1/2 + 1 on top and bottom makes 2/3. 1/2 is not 2/3, so it is False.", ["Try 1/2 → 2/3.", "Compare: not equal.", "Circle False."],
          "Frame: “It is not true. For example, ___.”", "Fraction bars for 1/2 and 2/3.", "Circling True. Response: “Try 1 example and compare.”",
          tell="“1 example that breaks it is enough.”", reveals="Uses a counterexample.", tools=[{"k": "fractionlines", "dens": [2, 3]}]),
    ],
    "exit": [
        N("In this problem we test a statement.", "Odd + odd = even, then even + odd = odd. Always.", ["Try 1 + 3 + 5 = 9."], "Read the question aloud.", "Read aloud; no prompting.",
          "Circling sometimes. Note it.", reveals="Odd and even reasoning."),
        N("In this problem we compare decimals.", "0.60 > 0.58.", ["Write 0.6 as 0.60."], "Read the question aloud.", "Read aloud.",
          "Circling False (58 > 6). Note it.", reveals="Decimal place value."),
    ],
})
