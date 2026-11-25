"""Grade 5 · Introduction to the ratio symbol.
Sources: WRM Y6 Spring Block 1 (Ratio) Step 3 teaching slides, worksheet, TA pre-teach, true or false and its Guide D
teaching guide (Curriculum Hub). “For every a, there are b” is written a : b; the colon is read “to”. The order
matters: red : yellow = 3 : 2 but yellow : red = 2 : 3. Ratios can have 3 parts (3 : 5 : 2). Multiplying both
parts by the same number keeps the ratio (4 : 5 = 8 : 10). Test formats: circle 1 answer (a, b, c, d), circle all
that apply, True / False, "Explain". Pictures are our own: two-color counters, ratio bars, double number lines.
Year build yb63."""
from defs._yb63 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, choices, TF, wq, Wm, calc, mc, tf_rows,
                        finish, groups, crow, rbars, dnl2, RED, BLU, YEL, GRN, ORANGE, PURP)

RT = lambda a, b: fr(a + " to " + b + ": {B} : {B}")
RT3 = lambda a, b, c: fr("{B} : {B} : {B}")
CNT = lambda n, rows=None: {"k": "counters", "n": n, **({"rows": rows} if rows else {})}
BAR = lambda *parts: {"k": "barmodel", "mode": "parts", "parts": list(parts), "total": "?"}

WARM4 = [
    calc("9 × 8 =", "72", "Multiplication", "fluency"),
    Wm(big("For every 1 red, there are 3 blue. 4 red means {B} blue."), "12", "For every 1 red, there are 3 blue. 4 red means ___ blue.", "Ratio", "last week"),
    Wm(big("Area of a triangle: base 8 cm, height 5 cm = {B} square cm"), "20", "Area of a triangle with base 8 cm and height 5 cm = ___ square cm", "Area", "last month"),
    calc("4,826 + 3,597 =", "8,423", "Addition", "last term"),
]

L = dict(
    id="G5_Introduction_to_the_ratio_symbol", warm_h=30, check_h=46,
    tools=["counters", "barmodel", "ruletable"],
    grade="Grade 5",
    title="Introduction to the ratio symbol",
    ican="I can write a ratio with the symbol : and say it with “to”.",
    ccss="6.RP.A.1",
    wrm="WRM Year 6 · Spring Block 1 · Step 3",
    prereq=[
        dict(q=wq("For every 1 yellow, how many red?", groups([(2, RED), (1, YEL)], 2, r=24), "{B} red"), a="2",
             slide="For every 1 yellow, how many red?"),
        dict(q=big("8 is {B} times as many as 4."), a="2", slide="8 is ___ times as many as 4."),
        dict(q=big("A common factor of 6 and 9 is {B}"), a="3", slide="A common factor of 6 and 9 is ___"),
    ],
    intro=dict(
        vocab=[("ratio", "how two amounts compare, like 3 : 2"), ("colon", "the symbol : ; we say “to”"),
               ("order", "the first amount named is written first")],
        svg=crow([(3, RED), (2, YEL)], r=28),
        rule="Say the sentence. Write the first amount first. Read : as “to”.",
        stem="For every ___, there are ___. The ratio is ___ : ___.",
    ),
    ido=[
        dict(prompt="Write red : yellow. Then write yellow : red.", svg=crow([(3, RED), (2, YEL)], r=28),
             work=RT("red", "yellow") + RT("yellow", "red"), a="3 : 2 and 2 : 3",
             notes="For every 3 red, there are 2 yellow: 3 : 2, read “3 to 2”. Swap the order: yellow : red = 2 : 3."),
        dict(prompt="Write carrots : apples : bananas.", svg=rbars([("carrots", 3, ORANGE), ("apples", 5, RED), ("bananas", 2, YEL)], cell=50),
             work=RT3("carrots", "apples", "bananas"), a="3 : 5 : 2",
             notes="A ratio can have 3 parts. Write each number in the order the foods are named."),
    ],
    wedo=[
        dict(prompt="Write the ratio of circles to triangles.", svg=crow([(4, BLU), (5, GRN, "tri")], r=26),
             work=RT("circles", "triangles"), a="4 : 5", notes="Circles are named first: 4. Then triangles: 5."),
        dict(wide=True, prompt="red : blue = 4 : 5. Complete the double number line.", svg=dnl2(["0", "4", "8", "12"], ["0", "5", None, None], ("red", "blue")),
             a="10, 15", notes="Each step adds 4 red and 5 blue. 8 : 10 and 12 : 15 are the same ratio as 4 : 5."),
        dict(prompt="Circle True or False: 2 : 3 is the same as 3 : 2.", work=TF,
             a="False. The first number is the first amount named; 2 : 3 and 3 : 2 compare different things.",
             notes="Show 2 red and 3 yellow: red : yellow = 2 : 3, yellow : red = 3 : 2."),
        dict(prompt="green : purple = ? Circle 1 answer.", svg=rbars([("green", 2, GRN), ("purple", 6, PURP)], cell=46),
             work=mc(["6 : 2", "2 : 6", "2 : 8"]), a="b) 2 : 6",
             notes="Green has 2 parts, purple has 6. Green is named first."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the ratio of red to blue.", svg=crow([(5, RED), (3, BLU)], r=26), work=RT("red", "blue"), a="5 : 3"),
        dict(stars=1, prompt="Write the ratio of stars to circles.", svg=crow([(2, YEL, "star"), (7, PURP)], r=26), work=RT("stars", "circles"), a="2 : 7"),
        dict(stars=1, prompt="Write the ratio of orange to green.", svg=crow([(4, GRN), (1, ORANGE)], r=40),
             work=RT("orange", "green"), a="1 : 4"),
        dict(stars=2, prompt="Write the ratio of A to B to C.", svg=rbars([("A", 2, RED), ("B", 4, BLU), ("C", 1, YEL)], cell=70, fs=40, lab_w=60),
             work=RT3("A", "B", "C"), a="2 : 4 : 1"),
        dict(stars=2, wide=True, prompt="boats : cars = 3 : 4. Complete the double number line.", svg=dnl2(["0", "3", "6", None, None], ["0", "4", None, "12", None], ("boats", "cars")),
             a="boats 9, 12 · cars 8, 16"),
        dict(stars=2, wide=True, prompt="Which ratios are the same as 1 : 2? Circle all that apply.", work=mc(["2 : 4", "2 : 1", "5 : 10", "3 : 5"]),
             a="a) 2 : 4 and c) 5 : 10"),
        dict(stars=3, wide=True, prompt="Circle True or False.",
             work=tf_rows("3 : 2 is read “3 to 2”.", "In 4 red to 6 blue, red : blue = 6 : 4.", "4 : 5 is the same as 8 : 10."),
             a="True · False (4 : 6) · True"),
        dict(stars=3, wide=True, work=True, multistep=True,
             prompt="A box has red pens and blue pens in the ratio 3 : 5. There are 15 red pens. 1. How many groups of 3? 2. How many blue pens?",
             a="15 ÷ 3 = 5 groups. 5 × 5 = 25 blue pens."),
    ],
    exit=[
        dict(wide=True, prompt="For every 4 red, there are 5 yellow. Write red : yellow. Then write yellow : red.",
             work=RT("red", "yellow") + RT("yellow", "red"), a="4 : 5 and 5 : 4"),
        dict(wide=True, prompt="Circle True or False: 2 : 3 is the same as 3 : 2. Explain.", work=TF + fr("because {B}"),
             a="False. The order shows which amount comes first."),
    ],
)
L["student_intro"] = "In this lesson we will write ratios with the symbol : and read it as “to”."
finish_warm(L, WARM4, "Multiplication chart for box 1; counters for box 2; draw the triangle for box 3; column method on grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 1 · Step 3 · Introduction to the ratio symbol"
L["guide_url"] = "https://drive.google.com/file/d/1y2PTaez1QtfFMiyCs6_kyHuXy3Etgb_k/view"
L["guide"] = guide(
    one="“For every a, there are b” can be written a : b; the colon means “to” and the order names which amount comes first: “For every ___, there are ___, written ___ : ___.”",
    dnm="say “to” for the colon, and write the first amount named first: red : yellow = 3 : 2, yellow : red = 2 : 3.",
    model="Two-color counters, then the sentence, then the ratio; bars and a double number line to scale.",
    avoid="Reading : as a decimal point; formal simplifying (keep it to “multiply both and it stays the same”).",
    strands=["multiplication (fluency)", "ratio language (last week)", "area (last month)", "addition (last term)"],
    checks=["For every 2 red, there is 1 yellow.", "8 is 2 times as many as 4.", "A common factor of 6 and 9 is 3."],
    gate="if students still describe with addition (“4 more blue”), stop: build 3 red for every 4 yellow, then 6 and 8, before the symbol.",
    vocab=[("ratio", "how two amounts compare, like 3 : 2"), ("colon", "the symbol : ; we say “to”"),
           ("order", "the first amount named is written first")],
    words=["“For every ___, there are ___, written ___ : ___.”", "“Which amount is named first? Write it first.”",
           "“Are 2 : 3 and 3 : 2 the same? Why not?”", "“Did we multiply or add?”"],
    routine="Say the sentence, point to each color, write the first amount first, read it with “to”.",
    route=["Counters: say the “for every” sentence.", "Write 3 : 2, read “3 to 2”.", "Swap the order: 2 : 3 compares the other way.",
           "Three parts: 3 : 5 : 2.", "Scale: 4 : 5 = 8 : 10 on a double number line."],
    ido_watch=["<b>Reads 2 : 3 as a decimal:</b> “The colon means to: 2 to 3.”", "<b>Order backwards:</b> “Which did we name first?”"],
    talk="Partner A says the sentence; partner B writes the ratio and reads it with “to”. Swap.",
    wedo_watch=["<b>Adds to scale (4 : 5 to 8 : 9):</b> “4 × 2 = 8, so 5 × 2 = 10.”", "<b>Says 2 : 3 = 3 : 2:</b> “Which color comes first?”"],
    stuck="Give 1 : 2 with two counters, then build up to the problem's numbers.",
    indep="Check every student's first ★ problem within 2 minutes. Counters on the tables.",
    skip="Protect: read, write and order a 2-part ratio. Leave 3-part ratios and scaling until the 2-part symbol is secure.",
    exits=["4 : 5 and 5 : 4: writes and orders a ratio.", "2 : 3 is not 3 : 2: reasons about order."],
    show="Show 3 red and 2 yellow. “Write red to yellow, then yellow to red. Why are they different?”",
    stems="“The ratio of ___ to ___ is ___ : ___.” “The colon means to.” “The order matters, so 2 : 3 is not 3 : 2.”",
    support="Two-color counters, cubes, ratio bars, rule table, mini whiteboards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: ratio, colon, order.",
                      point="The colon is a short way to write “for every ___, there are ___”: 3 : 2 keeps both amounts and their order.",
                      ell="Write 3 : 2 and say “3 to 2”. Students echo, pointing to each color.",
                      student="“The ratio of red to yellow is 3 : 2.” Choral, partner, alone.",
                      tier2="Label cards “red” and “yellow” above the numbers.",
                      watch="Students who say “3 colon 2” or “3.2”. Response: “Say it with to.”")

attach(L, {
    "prereq": [
        N("In this problem we use ratio words.", "Each ring has 2 red and 1 yellow.", ["Look in 1 ring.", "Count red: 2.", "Write 2."],
          "Frame: “For every 2 red, there is 1 yellow.”", "Cover all rings but one.", "Writing 6. Response: “Look in 1 ring.”", tools=[CNT(9, 3)]),
        N("In this problem we compare by multiplying.", "4 × 2 = 8, so 8 is 2 times as many.", ["Count in 4s to 8.", "2 jumps.", "Write 2."],
          "Frame: “8 is 2 times as many as 4.”", "Bar model.", "Writing 4. Response: “Times, not more.”", tools=[BAR(4, 4)]),
        N("In this problem we find a common factor.", "3 divides 6 and 9.", ["Factors of 6: 1, 2, 3, 6.", "Factors of 9: 1, 3, 9.", "Both: 3."],
          "Frame: “3 is a common factor.”", "Multiplication chart.", "Writing 2. Response: “Does 2 divide 9?”",
          stuck="Gate: if students compare with “more”, rebuild the “for every” sentence first.", tools=[{"k": "multchart", "col": 3}]),
    ],
    "ido": [
        N("In this problem we write the ratio symbol.", "The colon stands for “to”: 3 : 2 says for every 3 red, there are 2 yellow. Swapping the order compares the other way.",
          ["Count red: 3. Count yellow: 2.", "Write 3 : 2, say “3 to 2”.", "Swap: yellow : red = 2 : 3."], "Point to each color; chorus “3 to 2”.", "Labels over the counters.",
          "Writing 2 : 3 for red : yellow. Response: “Which color is first?”", say="“For every 3 red, there are 2 yellow, written 3 : 2.”",
          student="“The ratio of red to yellow is 3 : 2.”", tools=[CNT(5)]),
        N("In this problem the ratio has 3 parts.", "Each part keeps its place: carrots first, apples, bananas: 3 : 5 : 2.", ["Count carrots: 3.", "Count apples: 5.", "Count bananas: 2.", "Write 3 : 5 : 2."],
          "Point and say each food.", "Write the word above each number.", "Losing a part. Response: “3 foods, 3 numbers.”", tools=[BAR(3, 5, 2)]),
    ],
    "wedo": [
        N("In this problem we write circles : triangles.", "Circles first: 4. Triangles: 5.", ["Count circles.", "Count triangles.", "Write 4 : 5."],
          "Partner A counts; B writes.", "Label cards.", "Writing 5 : 4. Response: “Circles are named first.”", tools=[CNT(9)]),
        N("In this problem we scale a ratio.", "Each step adds 4 red and 5 blue, so 4 : 5 = 8 : 10 = 12 : 15.", ["Top goes up in 4s.", "Bottom goes up in 5s.", "Write 10, 15."],
          "Frame: “4 × 2 = 8, so 5 × 2 = 10.”", "Rule table × 5.", "Writing 9, 13 (adding 4). Response: “Add 5 on the bottom.”",
          tools=[{"k": "ruletable", "rule": "× 5", "inputs": [1, 2, 3], "outputs": ["?", "?", "?"]}]),
        N("In this problem we check the order.", "2 : 3 and 3 : 2 compare the amounts in a different order, so they are not the same.", ["Build 2 red, 3 yellow.", "red : yellow = 2 : 3.", "yellow : red = 3 : 2: False."],
          "Frame: “The order matters.”", "Counters.", "Circling True. Response: “Which color is first?”", tools=[CNT(5)]),
        N("In this problem we circle 1 answer.", "Green 2 parts, purple 6 parts, green first: 2 : 6.", ["Count green parts.", "Count purple parts.", "Circle b)."],
          "Read each choice aloud.", "Point to each bar.", "Choosing c) 2 : 8 (the total). Response: “Part to part.”", tools=[BAR(2, 6)]),
    ],
    "youdo": [
        N("In this problem we write red : blue.", "5 red, 3 blue: 5 : 3.", ["1. Count red.", "2. Count blue.", "3. Write 5 : 3."], "Frame: “The ratio of red to blue is 5 : 3.”",
          "Label the counters.", "Writing 3 : 5. Response: “Red is first.”", tell="“The first color named goes first.”", tools=[CNT(8)]),
        N("In this problem we write stars : circles.", "2 stars, 7 circles: 2 : 7.", ["1. Count stars.", "2. Count circles.", "3. Write 2 : 7."], "Frame: “2 to 7.”",
          "Point to each one.", "Writing 7 : 2. Response: “Stars are first.”", tell="“Read the question: what is first?”", tools=[CNT(9)]),
        N("In this problem orange is named first.", "1 orange, 4 green, orange first: 1 : 4.", ["1. Orange first: 1.", "2. Then green: 4.", "3. Write 1 : 4."], "Frame: “orange to green is 1 to 4.”",
          "Label cards.", "Writing 4 : 1. Response: “Which color is named first?”", tell="“Read the order in the question.”", tools=[CNT(5)]),
        N("In this problem we write a 3-part ratio.", "★★ A 2, B 4, C 1: 2 : 4 : 1.", ["1. Count A.", "2. Count B.", "3. Count C.", "4. Write in order."], "Frame: “2 to 4 to 1.”",
          "Write the letter above each number.", "Losing C. Response: “3 bars, 3 numbers.”", tell="“Check you have 3 numbers.”", tools=[BAR(2, 4, 1)]),
        N("In this problem we use a double number line.", "★★ Boats go up in 3s, cars in 4s: 9 and 12 boats; 8 and 16 cars.", ["1. Boats: 3, 6, 9, 12.", "2. Cars: 4, 8, 12, 16.", "3. Fill the boxes."],
          "Frame: “3 : 4 = 6 : 8.”", "Rule table.", "Adding 1. Response: “Same jump each time.”", tell="“Top in 3s, bottom in 4s.”",
          tools=[{"k": "ruletable", "rule": "× 4", "inputs": [1, 2, 3, 4], "outputs": ["?", "?", "?", "?"]}]),
        N("In this problem we circle all that apply.", "★★ Multiply both parts of 1 : 2 by the same number: 2 : 4 and 5 : 10.", ["1. Is the second number double the first?", "2. Check each one.", "3. Circle a) and c)."],
          "Read: “circle ALL”.", "Build 1 : 2 with counters, then double.", "Circling 2 : 1. Response: “The order matters.”", tell="“There can be more than 1 answer.”", tools=[CNT(6)]),
        N("In this problem we decide true or false.", "★★★ The colon is read “to” (true); red first means 4 : 6 (false); 4 × 2 = 8 and 5 × 2 = 10 (true).",
          ["1. Read each line.", "2. Check the order or the scaling.", "3. Circle True or False."], "Read each line aloud.", "Counters.", "Calling the middle one true. Response: “Which color is first?”",
          tell="“Check the order every time.”", reveals="Reasons about order and equivalence. Skip if overloaded.", tools=[CNT(10)]),
        N("In this problem we scale a ratio.", "★★★ 15 red pens make 5 groups of 3; each group has 5 blue: 25.", ["1. 15 ÷ 3 = 5 groups.", "2. 5 blue in each group.", "3. 5 × 5 = 25."],
          "Frame: “There are 5 groups, so 25 blue pens.”", "Draw a bar model on the grid.", "Writing 17 (adding 2). Response: “Multiply, do not add.”", tell="“Find the number of groups first.”",
          reveals="Scales a ratio. Skip if overloaded.", tools=[{"k": "barmodel", "mode": "parts", "parts": [3, 3, 3, 3, 3], "total": 15}]),
    ],
    "exit": [
        N("In this problem we write a ratio 2 ways.", "4 : 5 and 5 : 4.", ["Red first.", "Then yellow first."], "Read the problem aloud.", "Allow counters.",
          "Same order twice. Note it for tomorrow.", reveals="4 : 5 / 5 : 4. Writes and orders a ratio."),
        N("In this problem we explain the order.", "False: the first number is the first amount named.", ["Decide.", "Explain."], "Read the problem aloud.", "Allow a sentence frame.",
          "Circling True. Note it for tomorrow.", reveals="False. Reasons about the meaning of order."),
    ],
})
finish(L)
