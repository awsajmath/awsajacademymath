"""Grade 1 · Compare lengths and heights.
Sources: WRM Y2 Spring Block 3 (Length and height) Step 3 teaching slides, worksheet, answers and its Guide D teaching
guide (Curriculum Hub). To compare 2 lengths or heights, measure both in the SAME unit from 0, then compare the numbers
with <, > or =: “The ___ is longer / shorter / taller than the ___.” Compare tens first (41 cm > 19 cm). Different
units: 3 m is longer than 3 cm. No adding or subtracting lengths yet. Also practiced (CCSS test formats, 1.MD.A.1):
order 3 lengths A, B, C and "circle all". Pictures are our own: objects on centimeter rulers, strips, things standing on
one base line. Test formats: multiple choice, circle all, true or false, "Explain why". Year build yb46 (24 Nov)."""
from defs._yb46 import (N, attach, finish_warm, guide, gd, wq, Wm, calc, fr, frs, big, choices, pick, TF, mc, labeled,
                        ruler_cm, rulers, strips, heights, RED, BLU, GRN, YEL)

SYM = lambda a, b: big(f"{a} {{B}} {b}")
WORD = lambda a, b, w=("longer", "shorter"): f'<p class="frame">{a} is {pick(*w)} than {b}.</p>'
RU = lambda c, s=0, o="pencil": {"k": "ruler", "unit": "cm", "length": 15, "start": s, "end": s + c, "object": o}
CMP = lambda a, b: {"k": "compare", "a": a, "b": b, "towers": False}

WARM4 = [
    calc("6 + 7 =", "13", "Add within 20", "fluency"),
    Wm(wq("How long is the pencil?", ruler_cm("pencil", 6, n=8), "{B} cm"), "6 cm", "How long is the pencil?", "Length", "last week"),
    Wm(wq("Write &lt;, &gt; or =.", None, "41 {B} 19"), ">", "41 ___ 19", "Compare numbers", "last month"),
    dict(q='<p class="big">9 − 4 =</p>', a="5", slide="9 − 4 = ___", strand="Subtract within 10", when="last term", calc=True),   # 27 Nov: was 65 − 23 (2-digit, not a review item)
]

L = dict(
    id="G1_Compare_lengths_and_heights", warm_h=30, check_h=46,
    tools=["ruler", "compare", "numberline"],
    grade="Grade 1",
    title="Compare lengths and heights",
    ican="I can measure 2 things. I can compare their lengths and heights with <, > and =.",
    ccss="1.MD.A.1, 2.MD.A.4",
    wrm="WRM Year 2 · Spring Block 3 · Step 3",
    prereq=[
        dict(q=wq("How long is the crayon?", ruler_cm("crayon", 5, n=7), "{B} cm"), a="5 cm", slide="Where does the crayon start? Where does it end?"),
        dict(q=wq("Write &lt;, &gt; or =.", None, "9 {B} 6"), a=">", slide="9 ___ 6"),
        dict(q=wq("Circle the taller one.", heights([("bottle", 30, None), ("plant", 45, None)], H=150, w=70)) + choices(["A", "B"]), a="B",
             slide="Which is taller?"),
    ],
    intro=dict(
        vocab=[("longer", "has more length"), ("shorter", "has less length or height"), ("taller", "has more height")],
        svg=rulers([("ribbon", 7), ("pencil", 10)]),
        rule="Measure both in the same unit. Start at 0. Then compare the numbers.",
        stem="The ___ is longer / shorter / taller than the ___.",
    ),
    ido=[
        dict(wide=True, prompt="Measure both. Write &lt;, &gt; or =.", svg=rulers([("ribbon", 7), ("pencil", 10)]),
             work=SYM("7 cm", "10 cm"), a="<",
             notes="Both start at 0. The ribbon ends at 7, the pencil at 10. 7 is less than 10, so the ribbon is shorter: 7 cm < 10 cm."),
        dict(wide=True, prompt="Circle the word.", svg=heights([("plant", 41, "41 cm"), ("bottle", 19, "19 cm")], H=170, w=80),
             work=WORD("The plant", "the bottle", ("taller", "shorter")), a="taller",
             notes="Compare the tens first: 4 tens is more than 1 ten. 41 > 19, so the plant is taller."),
        dict(prompt="Write &lt;, &gt; or =.", svg=None, work=SYM("3 m", "3 cm"), a=">",
             notes="Same number, different units. A meter is much longer than a centimeter, so 3 m > 3 cm."),
    ],
    wedo=[
        dict(wide=True, prompt="Measure both. Write &lt;, &gt; or =.", svg=rulers([("crayon", 8), ("straw", 5)]), work=SYM("8 cm", "5 cm"), a=">"),
        dict(prompt="Circle the word.", svg=strips([("A", 12, RED), ("B", 9, BLU)], u=26), work=WORD("A", "B"), a="longer"),
        dict(prompt="Order the lengths. Start with the shortest.", svg=strips([("A", 9, RED), ("B", 4, BLU), ("C", 12, GRN)], u=26),
             work=fr("{B} {B} {B}"), a="B, A, C"),
        dict(prompt="Eman says: “The tree is 2 m. The pencil is 15 cm. The pencil is longer because 15 > 2.” Circle True or False.",
             svg=None, work=TF, a="False. 2 m is longer than 15 cm."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the word.", svg=strips([("A", 6, YEL), ("B", 11, GRN)], u=26), work=WORD("A", "B"), a="shorter"),
        dict(stars=1, prompt="Write &lt;, &gt; or =.", svg=None, work=SYM("14 cm", "17 cm"), a="<"),
        dict(stars=1, prompt="Measure both. Write &lt;, &gt; or =.", svg=rulers([("pencil", 9), ("ribbon", 6)]), work=SYM("9 cm", "6 cm"), a=">"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", svg=heights([("door", 60, "60 cm"), ("tower", 60, "60 cm")], H=150, w=70),
             work=SYM("60 cm", "60 cm"), a="="),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", svg=None, work=SYM("52 m", "25 m"), a=">"),
        dict(stars=2, prompt="Circle all the lengths longer than 10 cm.", svg=None, work=choices(["8 cm", "12 cm", "10 cm", "21 cm"]), a="12 cm and 21 cm"),
        dict(stars=3, wide=True, prompt="Order the heights. Start with the tallest.", svg=heights([("tree", 50, "50 m"), ("building", 70, "70 m"), ("door", 20, "20 m")], H=170, w=80),
             work=fr("{B} {B} {B}"), a="B, A, C"),
        dict(stars=3, wide=True, prompt="Jaber says: “8 m is shorter than 10 cm because 8 < 10.” Explain why Jaber is wrong.", svg=None,
             work=frs("A meter is {B} than a centimeter.", "So 8 m is {B} than 10 cm."), a="longer; longer"),
    ],
    exit=[
        dict(wide=True, prompt="Measure both. Write &lt;, &gt; or =.", svg=rulers([("straw", 11), ("crayon", 7)]), work=SYM("11 cm", "7 cm"), a=">"),
        dict(wide=True, prompt="Order the lengths. Start with the shortest.", svg=strips([("A", 10, RED), ("B", 13, BLU), ("C", 6, GRN)], u=26),
             work=fr("{B} {B} {B}"), a="C, A, B"),
    ],
)
L["student_intro"] = "In this lesson we will measure 2 things and compare them. We use longer, shorter and taller."
finish_warm(L, WARM4, "Give cubes for box 1, a ruler for box 2, a hundred square for box 3 and a ten frame for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 3 · Step 3 · Compare lengths and heights"
L["guide_url"] = "https://drive.google.com/file/d/1Zj66oiG6psJ7RluYTCG3XlbHLtGUVMRs/view"
L["guide"] = guide(
    one="To compare 2 lengths or heights, measure both in the same unit from 0, then compare the numbers: “The ___ is longer / shorter / taller than the ___.”",
    dnm="measure both before you decide, and check the units: 3 m is longer than 3 cm. Compare the tens first: 41 > 19.",
    model="Rulers (cm) and a meter stick with each object lined up at 0; things standing on one base line.",
    avoid="Comparing by look only; adding or subtracting lengths (later).",
    strands=["add within 20 (fluency)", "length (last week)", "compare numbers (last month)", "subtract 2-digit numbers (last term)"],
    checks=["Measure from 0.", "9 > 6.", "Taller."],
    gate="if a student cannot line up an object with 0 and read the number, re-teach measuring before comparing.",
    vocab=[("longer", "has more length"), ("shorter", "has less length or height"), ("taller", "has more height")],
    words=["“Which do you think is longer? Let's measure both.”", "“Where does the object start on the ruler?”",
           "“Are the units the same?”"],
    routine="Estimate. Measure A from 0. Measure B from 0. Check the units. Compare the numbers. Say the sentence.",
    route=["Estimate: which is longer?", "Measure A: line up with 0, read the number.", "Measure B the same way.",
           "Compare the numbers with < > =.", "Say: “The ___ is longer than the ___.”", "Check the units: m and cm. Order 3 lengths."],
    ido_watch=["<b>Says 19 cm is taller (9 > 1):</b> “Compare the tens first.”",
               "<b>Says 3 m = 3 cm:</b> “Is a meter the same as a centimeter?”"],
    talk="Partner A measures. Partner B checks it starts at 0. Both say “The ___ is longer than the ___.” Swap.",
    wedo_watch=["<b>Agrees with Eman:</b> “Look at the units. A meter is longer than a ruler.”", "<b>Orders tallest first:</b> “Start with the shortest.”"],
    stuck="Lay real strips side by side from one line. Then measure each and say the numbers.",
    indep="Check every student's first ★ problem within 2 minutes. Rulers and strips at a station. Read each question aloud.",
    skip="Protect: same unit, then compare the numbers. Leave ordering 3 and Explain why until < > = is secure.",
    exits=["11 cm > 7 cm: measures and compares.", "C, A, B: orders 3 lengths."],
    show="Show 8 m and 10 cm. “Jaber says 8 m is shorter. Who is right? Why?”",
    stems="“The ___ is longer / shorter / taller than the ___.” “___ cm is less than ___ cm.” “A meter is longer than a centimeter.”",
    support="Centimeter rulers, a meter stick, paper strips, cubes, real classroom objects.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: longer, shorter, taller.",
                      point="When both are measured in the same unit from 0, the bigger number is the longer (or taller) one.",
                      ell="Hold 2 pencils: “longer”, “shorter”. Stand 2 students: “taller”. Students echo with gestures.",
                      student="“The pencil is longer than the ribbon.” Rehearse: choral, partner, on your own.",
                      tier2="Students line up 2 real objects at 0 on a ruler and point to where each ends.",
                      watch="Students who start the object at 1. Response: “Start at 0.”")

attach(L, {
    "prereq": [
        N("In this problem we measure from 0.", "The crayon starts at 0 and ends at 5.", ["Start at 0.", "Find the end: 5.", "Write 5 cm."],
          "Frame: “The crayon is 5 cm.”", "Use a real ruler.", "Writing 6 (counts the marks). Response: “Read the number at the end.”", tools=[RU(5, 0, "crayon")]),
        N("In this problem we compare numbers.", "9 is greater than 6.", ["Compare 9 and 6.", "Write >."], "Frame: “9 is greater than 6.”",
          "Use cube towers.", "Writing <. Response: “The open side faces the greater number.”", tools=[CMP(9, 6)]),
        N("In this problem we find taller.", "B goes higher from the same line.", ["Look at the tops.", "Circle B."], "Frame: “B is taller.”",
          "Stand 2 objects on a table.", "Circling A. Response: “Which goes higher?”"),
    ],
    "ido": [
        N("In this problem we measure 2 things.", "7 < 10, so the ribbon is shorter.", ["Measure A: 7.", "Measure B: 10.", "Compare: 7 < 10."],
          "Frame: “The ribbon is shorter than the pencil.”", "Measure real objects.", "Comparing by look. Response: “Measure both first.”",
          say="“Where does the object start on the ruler?”", tools=[RU(7, 0, "ribbon"), RU(10)]),
        N("In this problem we compare heights.", "Tens first: 4 tens > 1 ten, so 41 > 19.", ["Read 41 and 19.", "Compare the tens.", "Circle taller."],
          "Frame: “The plant is taller than the bottle.”", "Use base ten for 41 and 19.", "Says 19 is bigger (9 > 1). Response: “Compare the tens first.”",
          tools=[CMP(41, 19)]),
        N("In this problem the units are different.", "1 meter is much longer than 1 centimeter, so 3 m > 3 cm.", ["Same number.", "Check the units.", "Write >."],
          "Frame: “3 m is longer than 3 cm.”", "Show a meter stick and a 1 cm cube.", "Writing =. Response: “Are the units the same?”",
          say="“Are the units the same?”", tools=[CMP(300, 3)]),
    ],
    "wedo": [
        N("In this problem we measure 2 things.", "8 > 5.", ["Measure A: 8.", "Measure B: 5.", "Write >."], "Partner checks 0.",
          "Measure real objects.", "Writing <. Response: “The open side faces the greater.”", tools=[RU(8, 0, "crayon"), RU(5, 0, "stick")]),
        N("In this problem we compare strips.", "12 cm > 9 cm, so A is longer.", ["Read A: 12.", "Read B: 9.", "Circle longer."],
          "Frame: “A is longer than B.”", "Use paper strips.", "Circling shorter. Response: “Which number is greater?”", tools=[CMP(12, 9)]),
        N("In this problem we order 3 lengths.", "4 < 9 < 12: B, A, C.", ["Find the shortest: B.", "Then A.", "Then C."],
          "Frame: “B is the shortest.”", "Order 3 real strips.", "Starting with the longest. Response: “Start with the shortest.”", tools=[CMP(4, 9)]),
        N("In this problem we check Eman.", "2 m is much longer than 15 cm: check the units.", ["Look at the units.", "m is longer.", "Circle False."],
          "Frame: “False. The tree is longer.”", "Meter stick and a pencil.", "Agreeing with Eman. Response: “Check the units first.”", tools=[CMP(200, 15)]),
    ],
    "youdo": [
        N("In this problem we compare strips.", "6 < 11, so A is shorter.", ["Read A and B.", "Circle shorter."], "Frame: “A is shorter than B.”",
          "Use paper strips.", "Circling longer. Response: “Which number is less?”", tell="“Compare the numbers.”", tools=[CMP(6, 11)]),
        N("In this problem the units are the same.", "14 < 17.", ["Compare tens: same.", "Compare ones: 4 < 7.", "Write <."],
          "Frame: “14 cm is shorter than 17 cm.”", "Use a number line.", "Writing >. Response: “Which is greater?”", tell="“Same unit: compare the numbers.”", tools=[CMP(14, 17)]),
        N("In this problem we measure 2 things.", "9 > 6.", ["Measure A.", "Measure B.", "Write >."], "Frame: “The pencil is longer.”",
          "Measure real objects.", "Starting at 1. Response: “Start at 0.”", tell="“Start at 0.”", tools=[RU(9), RU(6, 0, "ribbon")]),
        N("In this problem the heights are equal.", "60 cm and 60 cm are the same: =.", ["Read both.", "Same: write =."], "Frame: “They are the same height.”",
          "Stand 2 equal towers.", "Writing >. Response: “Are the numbers the same?”", tell="“Same number and unit: =.”", tools=[CMP(60, 60)]),
        N("In this problem we compare tens first.", "5 tens > 2 tens, so 52 > 25.", ["Compare tens: 5 and 2.", "Write >."], "Frame: “52 m is longer than 25 m.”",
          "Use base ten.", "Writing <. Response: “Look at the tens.”", tell="“Tens first.”", tools=[CMP(52, 25)]),
        N("In this problem we circle all.", "12 and 21 are more than 10. 10 is not longer than 10.", ["Check each number.", "Circle 12 cm and 21 cm."],
          "Frame: “12 cm is longer than 10 cm.”", "Use a number line.", "Circling 10 cm. Response: “Is 10 longer than 10?”",
          tell="“There can be more than 1 answer.”", tools=[CMP(12, 10)]),
        N("In this problem we order 3 heights.", "70 > 50 > 20: B, A, C.", ["Tallest: B.", "Then A.", "Then C."], "Frame: “The building is the tallest.”",
          "Write each height on a card.", "Starting with the shortest. Response: “Start with the tallest.”",
          tell="“Read the start word: tallest.”", reveals="Orders by height. Skip if overloaded.", tools=[CMP(70, 50)]),
        N("In this problem Jaber is wrong.", "A meter is much longer than a centimeter, so 8 m is longer than 10 cm.", ["Check the units.", "Write longer.", "Write longer."],
          "Frame: “A meter is longer than a centimeter.”", "Meter stick and a 1 cm cube.", "Agreeing with Jaber. Response: “Check the units.”",
          tell="“Look at the units.”", reveals="Explains units. Skip if overloaded.", tools=[CMP(800, 10)]),
    ],
    "exit": [
        N("In this problem we measure 2 things.", "11 > 7.", ["Measure both.", "Write >."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing <. Note it.", reveals="Measures and compares."),
        N("In this problem we order 3 lengths.", "C (6), A (10), B (13).", ["Shortest first."], "Read the question aloud.",
          "Read aloud.", "Longest first. Note it.", reveals="Orders 3 lengths."),
    ],
})


# ---- 27 Nov (content gaps): Visual / concrete support and tools on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, BUN, PV, COL, HUND, RULER, UM  # noqa: E402
_R = lambda c, o="pencil": RULER(0, c, 15, obj=o)
_C = lambda a, b: {"k": "compare", "a": a, "b": b, "towers": False}

add_support(L, {
    "prereq": [
        S(["Lay a crayon on a ruler.", "Line its end up with 0.", "Read the number at the other end: 5."], ["Draw a ruler line 0 to 7.", "Draw the crayon from 0 to 5."],
          "“Start at 0. Read where it ends.”", [_R(5, "crayon")]),
        S(["Make towers of 9 cubes and 6 cubes.", "Stand them side by side.", "The 9 tower is taller: 9 > 6."], ["Draw 2 cube towers.", "The taller one is the greater number."],
          "“9 is greater than 6.”", [_C(9, 6), NL(0, 10, marks=[6, 9])]),
        S(["Stand a bottle and a plant on one table.", "Look at the tops.", "The plant's top is higher."], ["Draw a base line.", "Draw both from the line up. Which top is higher?"],
          "“Stand them on the same line. The higher top is taller.”", [UM([("bottle", 3, "blue"), ("plant", 5, "green")], mode="height")]),
    ],
    "ido": [
        S(["Lay a ribbon and a pencil on rulers, both from 0.", "Ribbon ends at 7. Pencil ends at 10.", "7 is less: 7 cm < 10 cm."], ["Draw 2 bars from one start line.", "The shorter bar is 7 cm."],
          "“Both from 0. Then compare the numbers.”", [_R(7, "ribbon"), _R(10), _C(7, 10)]),
        S(["Build 41 and 19 with rods and cubes.", "41 has 4 tens. 19 has 1 ten.", "41 is more: the plant is taller."], ["Draw 2 towers on one base line.", "Label them 41 cm and 19 cm."],
          "“Compare the tens first.”", [BUN(41), BUN(19), _C(41, 19)]),
        S(["Show 3 cm on a ruler: as wide as a finger.", "Show 3 m: 3 meter sticks on the floor.", "3 m is much longer."], ["Draw 3 tiny bars for 3 cm.", "Draw 3 long bars for 3 m."],
          "“Same number, different unit. A meter is much longer.”", [{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}, _C(300, 3)]),
    ],
    "wedo": [
        S(["Lay a crayon and a straw on rulers, both from 0.", "8 and 5: 8 is more.", "8 cm > 5 cm."], ["Draw 2 bars from one start line.", "The longer bar is 8 cm."],
          "“The crayon is longer than the straw.”", [_R(8, "crayon"), _R(5, "stick"), _C(8, 5)]),
        S(["Make cube trains of 12 and 9.", "Line up the ends.", "A sticks out: A is longer."], ["Draw 2 strips from one start line.", "Which one goes further?"],
          "“Line up the ends. Then look.”", [UM([("A", 12, "red"), ("B", 9, "blue")]), _C(12, 9)]),
        S(["Make cube trains of 9, 4 and 12.", "Line up the ends.", "Put them in order: 4, 9, 12."], ["Draw the 3 strips from one start line.", "Number them: shortest 1st."],
          "“Shortest first: B, A, C.”", [UM([("A", 9, "red"), ("B", 4, "blue"), ("C", 12, "green")]), NL(0, 15, marks=[4, 9, 12])]),
        S(["Hold up a pencil: about 15 cm.", "Show 2 meter sticks end to end: 2 m.", "2 m is much longer."], ["Draw a short bar for 15 cm.", "Draw a very long bar for 2 m."],
          "“Check the units. 2 m is 200 cm.”", [{"k": "convert", "pair": "m-cm", "rows": [1, 2]}, _C(200, 15)]),
    ],
    "youdo": [
        S(["Make cube trains of 6 and 11.", "Line up the ends.", "A stops first: A is shorter."], ["Draw 2 strips from one start line.", "Which one stops first?"],
          "“Line up the ends. Then look.”", [UM([("A", 6, "yellow"), ("B", 11, "green")]), _C(6, 11)]),
        S(["Build 14 and 17 with rods and cubes.", "Same tens. Compare the ones: 4 < 7."], ["Find 14 and 17 on a number line.", "14 comes first: it is less."],
          "“Same tens? Compare the ones.”", [_C(14, 17), NL(10, 20, marks=[14, 17])]),
        S(["Lay a pencil and a ribbon on rulers, both from 0.", "9 and 6: 9 is more.", "9 cm > 6 cm."], ["Draw 2 bars from one start line.", "The longer bar is 9 cm."],
          "“Both from 0. Then compare.”", [_R(9), _R(6, "ribbon"), _C(9, 6)]),
        S(["Make 2 towers of 6 rods each.", "Stand them side by side: the same."], ["Draw 2 towers on one base line.", "Both 60 cm: the tops match."],
          "“Same length: use =.”", [BUN(60), _C(60, 60)]),
        S(["Build 52 and 25 with rods and cubes.", "52 has 5 tens. 25 has 2 tens.", "52 is more."], ["Draw sticks and dots for both.", "More sticks: greater."],
          "“Compare the tens first. 52 m > 25 m.”", [BUN(52), BUN(25), _C(52, 25)]),
        S(["Make cube trains of 8, 12, 10 and 21.", "Lay a 10 train next to each.", "Which go past 10? 12 and 21."], ["Draw a number line 0 to 25.", "Mark 10. Circle the numbers past 10."],
          "“Longer than 10 means more than 10.”", [NL(0, 25, marks=[8, 10, 12, 21]), _C(12, 10)]),
        S(["Build towers of 5, 7 and 2 cubes (1 cube is 10 m).", "Stand them on one line.", "Tallest first: 7, 5, 2."], ["Draw the 3 on one base line.", "Number them: tallest 1st."],
          "“Tallest first: B, A, C.”", [UM([("tree", 5, "green"), ("building", 7, "blue"), ("door", 2, "brown")], mode="height"), NL(0, 80, step=10, marks=[20, 50, 70])]),
        S(["Show 10 cm on a ruler: a short strip.", "Show 8 meter sticks on the floor: 8 m.", "8 m is much longer."], ["Draw a short bar for 10 cm.", "Draw a very long bar for 8 m."],
          "“Check the units. 1 m is 100 cm.”", [{"k": "convert", "pair": "m-cm", "rows": [1, 8]}, _C(800, 10)]),
    ],
    "exit": [
        S(["Lay a straw and a crayon on rulers, both from 0.", "11 and 7: 11 is more.", "11 cm > 7 cm."], ["Draw 2 bars from one start line.", "The longer bar is 11 cm."],
          "“Both from 0. Then compare.”", [_R(11, "stick"), _R(7, "crayon"), _C(11, 7)]),
        S(["Make cube trains of 10, 13 and 6.", "Line up the ends.", "Shortest first: 6, 10, 13."], ["Draw the 3 strips from one start line.", "Number them: shortest 1st."],
          "“Shortest first: C, A, B.”", [UM([("A", 10, "red"), ("B", 13, "blue"), ("C", 6, "green")]), NL(0, 15, marks=[6, 10, 13])]),
    ],
})

warm_guides(L, [
    W("In this box we add 6 and 7.", ["Show 7 on a ten frame.", "Move 3 from the 6 to fill it.", "10 and 3 is 13."], "Make 10 first: 6 is 3 and 3.",
      "Frame: “6 + 7 = ___.”", "Use two ten frames.", "Writing 12 or 14. Response: “Fill the frame. How many are left?”", [TF(7, 6)],
      S(["Put 7 and 6 counters on two ten frames.", "Move 3 to fill the first frame.", "10 and 3 is 13."], ["Draw a number line 0 to 20.", "Jump 3 to 10, then 3 more."],
        "“Make 10. 10 and 3 is 13.”", [TF(7, 6), NL(0, 20, [7, 10, "+3"], [10, 13, "+3"])])),
    W("In this box we measure a pencil.", ["Check the pencil starts at 0.", "Look at where it ends.", "Read 6. Write 6 cm."], "Start at 0. Read the end.",
      "Frame: “The pencil is ___ cm long.”", "Use a real ruler and pencil.", "Writing 7 (counting marks, not spaces). Response: “Count the spaces from 0.”", [RULER(0, 6, 8)],
      S(["Lay a pencil on a ruler at 0.", "Read the number at the tip: 6."], ["Draw a ruler 0 to 8.", "Draw the pencil from 0 to 6."], "“Start at 0. It ends at 6.”", [RULER(0, 6, 8)])),
    W("In this box we compare 41 and 19.", ["Look at the tens first.", "41 has 4 tens. 19 has 1 ten.", "Write >."], "Compare the tens first.",
      "Frame: “41 is greater than 19.”", "Build both with rods and cubes.", "Writing < (9 is big). Response: “Which has more tens?”", [_C(41, 19), BUN(41), BUN(19)],
      S(["Build 41 and 19 with rods and cubes.", "41 has 3 more rods."], ["Find 41 and 19 on a hundred square.", "41 comes later: it is greater."], "“More tens means greater.”",
        [BUN(41), BUN(19), HUND([19, 41])])),
    W("In this box we take 4 away from 9.", ["Show 9 on a ten frame.", "Take 4 away.", "Count what is left: 5."], "Take away: the answer is less than 9.",
      "Frame: “9 − 4 = ___.”", "Use 9 real counters on a ten frame.", "Writing 13 (adding). Response: “Take away. The answer is less than 9.”",
      [{"k": "tenframe", "count": 9}, NL(0, 10, [9, 5, "−4"])],
      S(["Put 9 counters on a ten frame.", "Take 4 off.", "Count: 5 left."], ["Draw 9 dots.", "Cross out 4. 5 left."],
        "“9 take away 4 is 5.”", [{"k": "tenframe", "count": 9}, NL(0, 10, [9, 5, "−4"])])),
])


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 7, "frames": 2, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[7, 10, "+3"], [10, 13, "+3"]]}, {"k": "partwhole", "whole": "?", "parts": [6, 7], "answer": 13}],
        [{"k": "ruler", "unit": "cm", "start": 0, "end": 6, "length": 8}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "pencil", "len": 6, "color": "blue"}], "unit": "cubes", "units": True}],
        [{"k": "compare", "a": 41, "b": 19, "towers": False}, {"k": "bundles", "tens": 4, "ones": 1}, {"k": "hundred", "shade": [19, 41]}],
        [{"k": "tenframe", "count": 9}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[9, 5, "−4"]]}, {"k": "partwhole", "whole": 9, "parts": [4, "?"], "answer": 5}],
    ],
    "prereq": [
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "crayon", "len": 5, "color": "blue"}], "unit": "cubes", "units": True}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 5, "object": "crayon"}],
        [{"k": "cube", "towers": [9, 6]}, {"k": "compare", "a": 9, "b": 6, "towers": False}, {"k": "numberline", "from": 0, "to": 10, "marks": [6, 9]}],
        [{"k": "unitmeasure", "mode": "height", "unit": "cubes", "items": [{"name": "bottle", "len": 3, "color": "blue"}, {"name": "plant", "len": 5, "color": "green"}]}, {"k": "numrods", "rods": [3, 5]}, {"k": "cube", "towers": [3, 5]}],
    ],
    "ido": [
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "ribbon", "len": 7, "color": "blue"}], "unit": "cubes", "units": True}, {"k": "cube", "towers": [7, 10]}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 7, "object": "ribbon"}],
        [{"k": "compare", "a": 41, "b": 19, "towers": False}, {"k": "numberline", "from": 10, "to": 50, "marks": [41, 19]}, {"k": "bundles", "tens": 4, "ones": 1}],
        [{"k": "compare", "a": 300, "b": 3, "towers": False}, {"k": "numberline", "from": 0, "to": 310, "marks": [300, 3]}, {"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}],
    ],
    "wedo": [
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "crayon", "len": 8, "color": "blue"}], "unit": "cubes", "units": True}, {"k": "cube", "towers": [8, 5]}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 8, "object": "crayon"}],
        [{"k": "unitmeasure", "mode": "length", "unit": "cubes", "items": [{"name": "A", "len": 12, "color": "red"}, {"name": "B", "len": 9, "color": "blue"}]}, {"k": "cube", "towers": [12, 9]}, {"k": "compare", "a": 12, "b": 9, "towers": False}],
        [{"k": "unitmeasure", "mode": "length", "unit": "cubes", "items": [{"name": "A", "len": 9, "color": "red"}, {"name": "B", "len": 4, "color": "blue"}, {"name": "C", "len": 12, "color": "green"}]}, {"k": "cube", "towers": [9, 4, 12]}, {"k": "compare", "a": 4, "b": 9, "towers": False}],
        [{"k": "compare", "a": 200, "b": 15, "towers": False}, {"k": "numberline", "from": 10, "to": 210, "marks": [200, 15]}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}],
    ],
    "youdo": [
        [{"k": "unitmeasure", "mode": "length", "unit": "cubes", "items": [{"name": "A", "len": 6, "color": "yellow"}, {"name": "B", "len": 11, "color": "green"}]}, {"k": "cube", "towers": [6, 11]}, {"k": "compare", "a": 6, "b": 11, "towers": False}],
        [{"k": "cube", "towers": [14, 17]}, {"k": "compare", "a": 14, "b": 17, "towers": False}, {"k": "numberline", "from": 10, "to": 20, "marks": [14, 17]}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "pencil", "len": 9, "color": "blue"}], "unit": "cubes", "units": True}, {"k": "cube", "towers": [9, 6]}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 9, "object": "pencil"}],
        [{"k": "compare", "a": 60, "b": 60, "towers": False}, {"k": "numberline", "from": 60, "to": 70, "marks": [60, 60]}, {"k": "bundles", "tens": 6, "ones": 0}],
        [{"k": "compare", "a": 52, "b": 25, "towers": False}, {"k": "numberline", "from": 20, "to": 60, "marks": [52, 25]}, {"k": "bundles", "tens": 5, "ones": 2}],
        [{"k": "cube", "towers": [12, 10]}, {"k": "compare", "a": 12, "b": 10, "towers": False}, {"k": "numberline", "from": 0, "to": 25, "marks": [8, 10, 12, 21]}],
        [{"k": "unitmeasure", "mode": "height", "unit": "cubes", "items": [{"name": "tree", "len": 5, "color": "green"}, {"name": "building", "len": 7, "color": "blue"}, {"name": "door", "len": 2, "color": "brown"}]}, {"k": "numrods", "rods": [5, 7, 2]}, {"k": "cube", "towers": [5, 7, 2]}],
        [{"k": "compare", "a": 800, "b": 10, "towers": False}, {"k": "numberline", "from": 10, "to": 810, "marks": [800, 10]}, {"k": "convert", "pair": "m-cm", "rows": [1, 8]}],
    ],
    "exit": [
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "stick", "len": 11, "color": "blue"}], "unit": "cubes", "units": True}, {"k": "cube", "towers": [11, 7]}, {"k": "ruler", "unit": "cm", "start": 0, "end": 11, "length": 15, "object": "stick"}],
        [{"k": "unitmeasure", "mode": "length", "unit": "cubes", "items": [{"name": "A", "len": 10, "color": "red"}, {"name": "B", "len": 13, "color": "blue"}, {"name": "C", "len": 6, "color": "green"}]}, {"k": "cube", "towers": [10, 13, 6]}, {"k": "numberline", "from": 0, "to": 15, "marks": [6, 10, 13]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 7, "frames": 2, "count2": 6}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[7, 10, "+3"], [10, 13, "+3"]]}),
        ({"k": "ruler", "unit": "cm", "start": 0, "end": 6, "length": 8}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "pencil", "len": 6, "color": "blue"}], "unit": "cubes", "units": True}),
        ({"k": "base10", "a": 41, "b": 19, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "shade": [19, 41]}),
        ({"k": "tenframe", "count": 9}, {"k": "dotcards", "n": 9, "layout": "frame"}),
    ],
    "prereq": [
        ({"k": "ruler", "unit": "cm", "start": 0, "end": 5, "length": 15, "object": "crayon"}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 5, "object": "crayon"}),
        ({"k": "cube", "towers": [9, 6]}, {"k": "compare", "a": 9, "b": 6, "towers": False}),
        ({"k": "unitmeasure", "mode": "height", "unit": "cubes", "items": [{"name": "bottle", "len": 3, "color": "blue"}, {"name": "plant", "len": 5, "color": "green"}]}, {"k": "numrods", "rods": [3, 5]}),
    ],
    "ido": [
        ({"k": "ruler", "unit": "cm", "start": 0, "end": 7, "length": 15, "object": "ribbon"}, {"k": "ruler", "unit": "cm", "start": 0, "end": 10, "length": 15, "object": "pencil"}),
        ({"k": "base10", "a": 41, "b": 19, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 1}),
        ({"k": "bundles", "tens": 30, "ones": 0}, {"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}),
    ],
    "wedo": [
        ({"k": "ruler", "unit": "cm", "start": 0, "end": 8, "length": 15, "object": "crayon"}, {"k": "ruler", "unit": "cm", "start": 0, "end": 5, "length": 15, "object": "stick"}),
        ({"k": "unitmeasure", "mode": "length", "unit": "cubes", "items": [{"name": "A", "len": 12, "color": "red"}, {"name": "B", "len": 9, "color": "blue"}]}, {"k": "compare", "a": 12, "b": 9, "towers": False}),
        ({"k": "unitmeasure", "mode": "length", "unit": "cubes", "items": [{"name": "A", "len": 9, "color": "red"}, {"name": "B", "len": 4, "color": "blue"}, {"name": "C", "len": 12, "color": "green"}]}, {"k": "numberline", "from": 0, "to": 15, "marks": [4, 9, 12]}),
        ({"k": "bundles", "tens": 20, "ones": 0}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}),
    ],
    "youdo": [
        ({"k": "unitmeasure", "mode": "length", "unit": "cubes", "items": [{"name": "A", "len": 6, "color": "yellow"}, {"name": "B", "len": 11, "color": "green"}]}, {"k": "compare", "a": 6, "b": 11, "towers": False}),
        ({"k": "cube", "towers": [14, 17]}, {"k": "numberline", "from": 10, "to": 20, "marks": [14, 17]}),
        ({"k": "ruler", "unit": "cm", "start": 0, "end": 9, "length": 15, "object": "pencil"}, {"k": "ruler", "unit": "cm", "start": 0, "end": 6, "length": 15, "object": "ribbon"}),
        ({"k": "bundles", "tens": 6, "ones": 0}, {"k": "compare", "a": 60, "b": 60, "towers": False}),
        ({"k": "base10", "a": 52, "b": 25, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 2}),
        ({"k": "numberline", "from": 0, "to": 25, "marks": [8, 10, 12, 21]}, {"k": "numberline", "from": 0, "to": 20, "marks": [12, 10]}),
        ({"k": "cube", "towers": [5, 7, 2]}, {"k": "unitmeasure", "mode": "height", "unit": "cubes", "items": [{"name": "tree", "len": 5, "color": "green"}, {"name": "building", "len": 7, "color": "blue"}, {"name": "door", "len": 2, "color": "brown"}]}),
        ({"k": "bundles", "tens": 80, "ones": 0}, {"k": "convert", "pair": "m-cm", "rows": [1, 8]}),
    ],
    "exit": [
        ({"k": "ruler", "unit": "cm", "start": 0, "end": 11, "length": 15, "object": "stick"}, {"k": "ruler", "unit": "cm", "start": 0, "end": 7, "length": 15, "object": "crayon"}),
        ({"k": "unitmeasure", "mode": "length", "unit": "cubes", "items": [{"name": "A", "len": 10, "color": "red"}, {"name": "B", "len": 13, "color": "blue"}, {"name": "C", "len": 6, "color": "green"}]}, {"k": "numberline", "from": 0, "to": 15, "marks": [6, 10, 13]}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 + 7 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 7, 'frames': 2, 'count2': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 cm', tool={'k': 'ruler', 'unit': 'cm', 'start': 0, 'end': 6, 'length': 8}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows >: >', tool={'k': 'compare', 'a': 41, 'b': 19, 'towers': False}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 9 − 4 on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 9}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 cm', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'crayon', 'len': 5, 'color': 'blue'}], 'unit': 'cubes', 'units': True}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows >: >', tool={'k': 'cube', 'towers': [9, 6]}),
        dict(mode='point', prompt='Point to the taller one.', at=2, correct_when='Points to B', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'items': [{'name': 'bottle', 'len': 3, 'color': 'blue'}, {'name': 'plant', 'len': 5, 'color': 'green'}]}),
    ],
    "ido": [
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows <: <', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'ribbon', 'len': 7, 'color': 'blue'}], 'unit': 'cubes', 'units': True}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['taller', 'shorter'], answer='taller', correct_when='Shows taller: taller', tool={'k': 'compare', 'a': 41, 'b': 19, 'towers': False}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows >: >', tool={'k': 'compare', 'a': 300, 'b': 3, 'towers': False}),
    ],
    "wedo": [
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows >: >', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'crayon', 'len': 8, 'color': 'blue'}], 'unit': 'cubes', 'units': True}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['longer', 'shorter'], answer='longer', correct_when='Shows longer: longer', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'items': [{'name': 'A', 'len': 12, 'color': 'red'}, {'name': 'B', 'len': 9, 'color': 'blue'}]}),
        dict(mode='tap', card='word', prompt='Point to them in order.', steps=[{'prompt': 'Point to the first one.', 'choices': ['A', 'B', 'C'], 'answer': 'B', 'card': 'word'}, {'prompt': 'Point to the second one.', 'choices': ['A', 'B', 'C'], 'answer': 'A', 'card': 'word'}, {'prompt': 'Point to the third one.', 'choices': ['A', 'B', 'C'], 'answer': 'C', 'card': 'word'}], correct_when='Points to them in order: B, A, C', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'items': [{'name': 'A', 'len': 9, 'color': 'red'}, {'name': 'B', 'len': 4, 'color': 'blue'}, {'name': 'C', 'len': 12, 'color': 'green'}]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 2 m is longer than 15 cm.', tool={'k': 'compare', 'a': 200, 'b': 15, 'towers': False}),
    ],
    "youdo": [
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['longer', 'shorter'], answer='shorter', correct_when='Shows shorter: shorter', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'items': [{'name': 'A', 'len': 6, 'color': 'yellow'}, {'name': 'B', 'len': 11, 'color': 'green'}]}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows <: <', tool={'k': 'cube', 'towers': [14, 17]}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows >: >', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'pencil', 'len': 9, 'color': 'blue'}], 'unit': 'cubes', 'units': True}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='=', correct_when='Shows =: =', tool={'k': 'compare', 'a': 60, 'b': 60, 'towers': False}),
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows >: >', tool={'k': 'compare', 'a': 52, 'b': 25, 'towers': False}),
        dict(mode='point', prompt='Point to all the lengths longer than 10 cm.', correct_when='Points to 12 cm and 21 cm', tool={'k': 'cube', 'towers': [12, 10]}),
        dict(mode='tap', card='word', prompt='Point to them in order.', steps=[{'prompt': 'Point to the first one.', 'choices': ['A', 'B', 'C'], 'answer': 'B', 'card': 'word'}, {'prompt': 'Point to the second one.', 'choices': ['A', 'B', 'C'], 'answer': 'A', 'card': 'word'}, {'prompt': 'Point to the third one.', 'choices': ['A', 'B', 'C'], 'answer': 'C', 'card': 'word'}], correct_when='Points to them in order: B, A, C', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'items': [{'name': 'tree', 'len': 5, 'color': 'green'}, {'name': 'building', 'len': 7, 'color': 'blue'}, {'name': 'door', 'len': 2, 'color': 'brown'}]}),
        dict(mode='say', prompt='Tell me the answer and how you know.', frame='A meter is ___ than a centimeter., So 8 m is ___ than 10 cm.', correct_when='Says it (or points while the adult says it): longer; longer', tool={'k': 'compare', 'a': 800, 'b': 10, 'towers': False}),
    ],
    "exit": [
        dict(mode='hold_up', card='word', prompt='Show the sign card: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows >: >', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'stick', 'len': 11, 'color': 'blue'}], 'unit': 'cubes', 'units': True}),
        dict(mode='tap', card='word', prompt='Point to them in order.', steps=[{'prompt': 'Point to the first one.', 'choices': ['A', 'B', 'C'], 'answer': 'C', 'card': 'word'}, {'prompt': 'Point to the second one.', 'choices': ['A', 'B', 'C'], 'answer': 'A', 'card': 'word'}, {'prompt': 'Point to the third one.', 'choices': ['A', 'B', 'C'], 'answer': 'B', 'card': 'word'}], correct_when='Points to them in order: C, A, B', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'items': [{'name': 'A', 'len': 10, 'color': 'red'}, {'name': 'B', 'len': 13, 'color': 'blue'}, {'name': 'C', 'len': 6, 'color': 'green'}]}),
    ],
})
