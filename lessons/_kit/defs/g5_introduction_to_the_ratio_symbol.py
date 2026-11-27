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
    Wm(big("⅗ + ⅕ = {B}"), "⅘", "⅗ + ⅕ = ___", "Fractions", "last week"),
    Wm(big("5 km = {B} m"), "5,000", "5 km = ___ m", "Measurement", "last month"),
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
        dict(q=wq("For every 1 yellow, find the number of red.", groups([(2, RED), (1, YEL)], 2, r=24), "{B} red"), a="2",
             slide="For every 1 yellow, find the number of red."),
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
             prompt="A box has red pens and blue pens in the ratio 3 : 5. There are 15 red pens. 1. Find the number of groups of 3. 2. Find the number of blue pens.",
             a="15 ÷ 3 = 5 groups. 5 × 5 = 25 blue pens."),
    ],
    exit=[
        dict(wide=True, prompt="For every 4 red, there are 5 yellow. Write red : yellow. Then write yellow : red.",
             work=RT("red", "yellow") + RT("yellow", "red"), a="4 : 5 and 5 : 4"),
        dict(wide=True, prompt="Circle True or False: 4 : 1 is the same as 1 : 4. Explain.", work=TF + fr("because {B}"),
             a="False. The order shows which amount comes first."),
    ],
)
L["student_intro"] = "In this lesson we will write ratios with the symbol : and read it as “to”."
finish_warm(L, WARM4, "Multiplication chart for box 1; fraction strips in fifths for box 2; a conversion table for box 3; column method on grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 1 · Step 3 · Introduction to the ratio symbol"
L["guide_url"] = "https://drive.google.com/file/d/1y2PTaez1QtfFMiyCs6_kyHuXy3Etgb_k/view"
L["guide"] = guide(
    one="“For every a, there are b” can be written a : b; the colon means “to” and the order names which amount comes first: “For every ___, there are ___, written ___ : ___.”",
    dnm="say “to” for the colon, and write the first amount named first: red : yellow = 3 : 2, yellow : red = 2 : 3.",
    model="Two-color counters, then the sentence, then the ratio; bars and a double number line to scale.",
    avoid="Reading : as a decimal point; formal simplifying (keep it to “multiply both and it stays the same”).",
    strands=["multiplication (fluency)", "fractions (last week)", "measurement (last month)", "addition (last term)"],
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
    exits=["4 : 5 and 5 : 4: writes and orders a ratio.", "4 : 1 is not 1 : 4: reasons about order."],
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


# ---------- qw7 (27 Nov): every problem's tools pre-loaded + a visual / concrete support card; warm-up guides ----------
import json as _json, html as _html, re as _re


def _sup(L, S):
    """S: {part: [(tools, concrete, visual, say), ...]} one per problem. tools None keeps the problem's own pre-loaded
    tools row. Tools row first, support card last (def-only)."""
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (tools, conc, vis, say) in zip(L[sec], lst):
            g0 = p.get("guide", "")
            m = _re.match(r'^<div class="gtools" data-tools="([^"]*)"></div>', str(g0))
            if tools is None:
                tools = _json.loads(_html.unescape(m.group(1)))
            g = str(g0)[m.end():] if m else str(g0)
            g = (f'<div class="gtools" data-tools="{_html.escape(_json.dumps(tools))}"></div>' + g
                 + _gd(support=dict(concrete=conc, visual=vis, say=say, tools=tools)))
            ng = type(g0)(g) if isinstance(g0, str) else g
            if hasattr(g0, "kw"): ng.kw = dict(g0.kw, tools=tools, support=dict(concrete=conc, visual=vis, say=say, tools=tools))
            p["guide"] = ng


_W = lambda intro, steps, point, ell, tier2, watch, tools, sup: _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch,
                                                                     tools=tools, support=dict(zip(("concrete", "visual", "say"), sup), tools=tools))
from lessons import _gd
OB = lambda *grp: {"k": "objects", "items": [{"kind": k, "n": n, "color": c} for n, c, k in [(g + ("cube",))[:3] for g in grp]]}
PW = lambda *parts: {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": list(parts)}
DT = lambda ra, a, rb, b, ans: {"k": "datatable", "corner": "", "cols": [str(i) for i in range(len(a))], "rows": [ra, rb], "data": [a, b], "answers": ans}
_sup(L, {
    "prereq": [
        ([OB((4, "red"), (2, "yellow"))], ["Make 2 rings. Put 2 red and 1 yellow cube in each.", "Look in 1 ring: 2 red for 1 yellow."], ["Draw 1 ring: 2 red dots, 1 yellow dot.", "Write 2."], "“For every 1 yellow, there are 2 red.”"),
        ([{"k": "barmodel", "mode": "compare", "bars": [{"label": "8", "value": 8}, {"label": "4", "value": 4}], "diff": "?"}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 4, "total": 8}],
         ["Make a tower of 4 cubes and a tower of 8.", "Two 4-towers make the 8-tower."], ["Bar of 8 made of 2 bars of 4."], "“8 is 2 times 4: two groups of 4.”"),
        ([{"k": "factorpairs", "n": 6}, {"k": "factorpairs", "n": 9}], ["Share 6 counters into 3 groups: 2 each. Share 9 into 3 groups: 3 each.", "3 shares both with none left."], ["List factors of 6: 1, 2, 3, 6. Of 9: 1, 3, 9.", "Ring the one in both lists."], "“A common factor divides both numbers exactly.”"),
    ],
    "ido": [
        ([OB((3, "red"), (2, "yellow")), PW(3, 2)], ["Put 3 red and 2 yellow cubes in a row.", "Point to red, say 3. Point to yellow, say 2: 3 to 2.", "Swap the cards: yellow first, 2 to 3."], ["Write red above 3 and yellow above 2.", "Write 3 : 2. Then 2 : 3 with the words swapped."], "“The colon means to. The first amount named is written first.”"),
        ([PW(3, 5, 2)], ["Put out 3 carrot cards, 5 apple cards and 2 banana cards in that order.", "Count each group in order."], ["Write carrots, apples, bananas above 3 : 5 : 2."], "“Each part keeps its place in the order we name it.”"),
    ],
    "wedo": [
        ([OB((4, "blue", "ball"), (5, "green", "cube"))], ["Count the circles: 4. Count the triangles: 5.", "Put the circle card first."], ["Write circles above 4, triangles above 5.", "4 : 5."], "“Circles are named first.”"),
        ([DT("red", ["0", "4", "8", "12"], "blue", ["0", "5", "?", "?"], ["10", "15"]), {"k": "ruletable", "rule": "× 5", "inputs": [1, 2, 3], "outputs": ["?", "?", "?"]}],
         ["Make a group of 4 red and 5 blue cubes.", "Make 2 groups, then 3 groups.", "Count blue: 10, then 15."], ["Double number line: red up in 4s, blue up in 5s.", "Fill 10 and 15."], "“Each new group adds 4 red and 5 blue.”"),
        ([OB((2, "red"), (3, "yellow"))], ["Put 2 red and 3 yellow cubes out.", "red : yellow is 2 : 3. yellow : red is 3 : 2.", "Different orders, different comparisons."], ["Write both with the color words above."], "“The order tells which amount comes first.”"),
        ([PW(2, 6)], ["Count the green parts: 2. Count the purple parts: 6.", "Green is named first."], ["Write green above 2, purple above 6.", "Cross out 2 : 8: that is the total."], "“Part to part: 2 : 6.”"),
    ],
    "youdo": [
        ([OB((5, "red"), (3, "blue"))], ["Count red: 5. Count blue: 3.", "Red card first."], ["Write red above 5, blue above 3."], "“Red to blue is 5 to 3.”"),
        ([OB((2, "yellow", "star"), (7, "purple", "ball"))], ["Count the stars: 2. Count the circles: 7."], ["Write stars above 2, circles above 7."], "“Stars are named first: 2 to 7.”"),
        ([OB((1, "orange"), (4, "green"))], ["Count orange: 1. Count green: 4.", "The question names orange first."], ["Write orange above 1, green above 4."], "“Orange to green is 1 to 4.”"),
        ([PW(2, 4, 1)], ["Count the parts of A, B and C in order: 2, 4, 1."], ["Write A, B, C above 2 : 4 : 1."], "“3 bars, 3 numbers, in order.”"),
        ([DT("boats", ["0", "3", "6", "?", "?"], "cars", ["0", "4", "?", "12", "?"], ["9", "12", "8", "16"]), {"k": "ruletable", "rule": "× 4", "inputs": [1, 2, 3, 4], "outputs": ["?", "?", "?", "?"]}],
         ["Make a group of 3 boats and 4 cars (cubes).", "Add groups: 6 and 8, 9 and 12, 12 and 16."], ["Double number line: boats in 3s, cars in 4s.", "Fill the boxes."], "“Each group adds 3 boats and 4 cars.”"),
        ([OB((1, "red"), (2, "blue")), {"k": "ruletable", "rule": "× 2", "inputs": [1, 2, 5, 3], "outputs": ["?", "?", "?", "?"]}],
         ["Make 1 red and 2 blue. Make 2 groups: 2 : 4. Make 5 groups: 5 : 10.", "Check 2 : 1 and 3 : 5: the blue is not double."], ["For each ratio: is the second number double the first?", "Circle the ones that are."], "“Multiplying both parts by the same number keeps the ratio.”"),
        ([OB((4, "red"), (6, "blue")), {"k": "ruletable", "rule": "× 2", "inputs": [4, 5], "outputs": ["?", "?"]}],
         ["Put 4 red and 6 blue cubes out: red : blue is 4 : 6, not 6 : 4.", "Make 2 groups of 4 red and 5 blue: 8 : 10."], ["Write each line with the color words above.", "Check the order, then the scaling."], "“Check the order first. Then check if both parts were multiplied.”"),
        ([{"k": "barmodel", "mode": "group", "total": 15, "each": 3, "groups": "?", "answer": 5}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 5, "total": "?", "answer": 25}],
         ["Make groups of 3 red and 5 blue cubes.", "Keep adding groups until there are 15 red: 5 groups.", "Count the blue: 25."], ["Bar of 15 red cut into 3s: 5 groups.", "5 groups of 5 blue: 25."], "“Find the number of groups first. Each group has 5 blue.”"),
    ],
    "exit": [
        ([OB((4, "red"), (5, "yellow"))], ["Put 4 red and 5 yellow cubes out.", "Read red first, then yellow first."], ["Write the color words above the numbers."], "“The order of the words is the order of the numbers.”"),
        ([OB((4, "red"), (1, "yellow"))], ["Put 4 red and 1 yellow cube out.", "Say red to yellow, then yellow to red."], ["Write 4 : 1 and 1 : 4 with the words above."], "“The order matters.”"),
    ],
})

L["warm4_guides"] = [
    _W("In this box we multiply 9 × 8.", ["Think 10 × 8 = 80.", "Take away one 8: 72.", "Write 72."],
       "9 groups of 8 is one group less than 10 groups of 8.", "Frame: “9 times 8 is ___.”", "Multiplication chart: column 8, down to row 9.",
       "Writing 63 or 81. Response: “10 eights is 80. Take one 8 away.”", [{"k": "multchart", "col": 8, "hit": [9, 8]}, {"k": "array", "rows": 9, "cols": 8}],
       (["Make 9 rows of 8 counters.", "Count in 8s: 8, 16 ... 72."], ["Draw an array 10 by 8.", "Cross out one row: 80 − 8."], "“9 × 8 is 9 equal groups of 8.”")),
    _W("In this box we add fifths.", ["Both are fifths.", "Add the numerators: 3 + 1 = 4.", "Write 4 fifths."],
       "Fifths are the same size, so we count them: 3 fifths and 1 fifth is 4 fifths.", "Frame: “3 fifths plus 1 fifth is ___ fifths.”", "Fraction strips in fifths.",
       "Writing 4 tenths (adding the denominators). Response: “Are the parts still fifths?”",
       [{"k": "fractionbar", "den": 5, "shaded": 4}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "jumps": [[0, 0.6, "3 fifths"], [0.6, 0.8, "1 fifth"]]}],
       (["Take a strip of 5 equal parts.", "Shade 3 parts, then 1 more.", "Count: 4 fifths."], ["Draw a bar in 5 parts.", "Shade 3, then 1."], "“We count fifths. The size of the part stays the same.”")),
    _W("In this box we change 5 km to meters.", ["1 km = 1,000 m.", "5 km = 5 × 1,000.", "Write 5,000."],
       "A kilometer is 1,000 meters, so 5 kilometers is 5 groups of 1,000 meters.", "Frame: “5 kilometers is ___ meters.”", "Conversion table km to m.",
       "Writing 500 or 50. Response: “1 km is 1,000 m. How many thousands?”",
       [{"k": "convert", "pair": "km-m", "rows": [1, 2, 5]}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 1000, "total": "?", "answer": 5000, "unit": "m"}],
       (["Count 5 strips, each labeled 1,000 m.", "Count in thousands: 5,000 m."], ["Bar of 5 equal parts, each 1,000 m."], "“Each kilometer is 1,000 meters.”")),
    _W("In this box we add 4,826 and 3,597.", ["Ones: 6 + 7 = 13: write 3, regroup 1 ten.", "Tens: 2 + 9 + 1 = 12: write 2, regroup 1 hundred.", "Hundreds: 8 + 5 + 1 = 14: write 4, regroup. Thousands: 4 + 3 + 1 = 8."],
       "We add the same place values; 10 of one place make 1 of the next place.", "Frame: “4,826 plus 3,597 is ___.”", "Column method mat.",
       "Writing 7,313 (no regrouping). Response: “13 ones: 1 ten and 3 ones.”",
       [{"k": "column", "op": "+", "a": "4,826", "b": "3,597"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4826}],
       (["Make both numbers with place value counters.", "Join each column; exchange 10 for 1 in the next column."], ["Draw both numbers in a place value chart.", "Add column by column, exchanging."], "“10 ones make 1 ten; 10 tens make 1 hundred.”")),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Ratio is Grade 6 (6.RP.A.1)."
