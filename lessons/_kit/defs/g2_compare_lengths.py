"""G2 · Compare lengths (WRM Y3 Spring Block 2 Step 7; site block 5 step 7).
Sources: the step's teaching slides (flashback: a fish on a ruler in mm, 1 m and 80 cm = 180 cm, 120 cm and 2 m;
circle the longer length in each pair (1 m or 100 mm, 1 m 3 cm or 130 cm, 185 cm or 2 m, 20 cm or 250 mm); sort
lengths shorter or longer than 1 m; order children's heights; a table of tower heights in cm, m and cm, and mm;
Tiny's tower between 109 cm and 112 cm), the worksheet (compare with <, > or =, the tower table, order 5 lengths,
the jumping competition, the sunflowers) and its Guide D. Simplified for SPED/ELL: change both lengths to the same
unit first, then compare the numbers; order 3 or 4 lengths with letter cards. Qatari names."""
import svg
from lessons import BOX, choices, coins_svg
from defs._cc_b5 import frame, guide, P, finish5, warm_note
from defs._cc_b2 import table
from defs._wk14g2 import on_ruler, BLUE
from defs._b012 import same_unit, lcards, arabic, learn_note3

CV = lambda v, f, t, ans: {"k": "convert", "from": f, "to": t, "value": v, "answer": ans}
CMP = lambda a, b, ans: {"k": "compare", "left": a, "right": b, "answer": ans}
RL = lambda end, n=10: {"k": "ruler", "unit": "cm", "length": n, "start": 0, "end": end, "marks": "mm"}
NLC = lambda lo, hi, step, marks: {"k": "numberline", "from": lo, "to": hi, "step": step, "labels": "all", "marks": marks}
PICK = choices(["&lt;", "&gt;", "="])
big = lambda t: f'<p class="big">{t}</p>'
ORDER3 = frame(f'{BOX}{"&nbsp;" * 3}{BOX}{"&nbsp;" * 3}{BOX}')
ORDER4 = frame(f'{BOX}{"&nbsp;" * 2}{BOX}{"&nbsp;" * 2}{BOX}{"&nbsp;" * 2}{BOX}')

L = dict(
    id="G2_Compare_lengths", warm_h=30, check_h=46,
    tools=["compare", "convert", "ruler", "numberline"],
    grade="Grade 2",
    title="Compare lengths",
    ican="I can compare lengths. I change them to the same unit first.",
    ccss="2.MD.A.4",
    wrm="WRM Year 3 · Spring Block 2 · Step 7",
    student_intro="In this lesson we will compare and order lengths. We change the lengths to the same unit first.",
    warm4=[
        dict(q='<p class="big">6 + 7 =</p>', a="13", slide="6 + 7 = ___", strand="Add", when="fluency", calc=True),
        dict(q=f'Complete.<div class="vis">{svg.dot_array(2, 5)}</div><p class="frame">2 × 5 = {BOX}</p>', a="10",
             slide="2 rows of 5. 2 × 5 = ___", strand="Multiply", when="last month", calc=False),
        dict(q=f'Find the length of the line.<div class="vis">{on_ruler(4.5, n=6)}</div><p class="frame">{BOX} mm</p>', a="45 mm",
             slide="The line is ___ mm long.", strand="Length", when="last week", calc=False),
        dict(q=f'Count the money.<div class="vis">{coins_svg([25, 25, 10], grade="Grade 2")}</div><p class="frame">{BOX} dirhams</p>', a="60 dirhams",
             slide="Count the money: 25 dh, 25 dh, 10 dh. ___ dirhams", strand="Money", when="last term", calc=False),
    ],
    prereq=[
        dict(q=f'Find the length of the line in mm.<div class="vis">{on_ruler(3.5, n=5, ppu=60)}</div><p class="frame">{BOX} mm</p>', a="35 mm",
             slide="The line is ___ mm long."),
        dict(q=f'<p class="big">1 m and 80 cm =</p><p class="big">{BOX} cm</p>', a="180", slide="1 m and 80 cm = ___ cm"),
        dict(q=f'Compare. Circle &lt;, &gt; or =.{big("120 cm ○ 200 cm")}{PICK}', a="&lt;", slide="120 cm ___ 200 cm"),
    ],
    intro=dict(
        vocab=[("compare", "find the longer length: &lt;, &gt; or ="), ("longest", "the most length"), ("shortest", "the least length")],
        svg=same_unit("2 m", "150 cm", "200 cm", "&gt;"),
        rule="Change both lengths to the same unit first. Then compare the numbers. 2 m = 200 cm, and 200 cm &gt; 150 cm.",
        stem="___ is longer than ___ because ___.",
    ),
    ido=[
        dict(prompt="Circle the longer length. 1. Write 250 mm in cm. 2. Circle.", work=frame(f'250 mm = {BOX} cm') + choices(["250 mm", "20 cm"]),
             a="25 cm, so 250 mm is longer"),
        dict(wide=True, prompt="Compare. 1. Write 1 m and 3 cm in cm. 2. Circle &lt;, &gt; or =.",
             work=frame(f'1 m and 3 cm = {BOX} cm') + big("1 m and 3 cm ○ 130 cm") + PICK, a="103 cm, so 1 m and 3 cm &lt; 130 cm"),
        dict(wide=True, prompt="Who built the tallest tower? 1. Write each height in cm. 2. Circle the name.",
             svg=table(["Child", "Height of tower"], [["Ali", "109 cm"], ["Omar", "1 m and 12 cm"], ["Yousef", "390 mm"]], w=(150, 270), rh=58, fs=34),
             work=frame(f'Omar: {BOX} cm{"&nbsp;" * 4}Yousef: {BOX} cm') + choices(["Ali", "Omar", "Yousef"]), a="112 cm, 39 cm, so Omar"),
    ],
    wedo=[
        dict(prompt="Compare. 1. Write 2 m in cm. 2. Circle &lt;, &gt; or =.", work=frame(f'2 m = {BOX} cm') + big("185 cm ○ 2 m") + PICK,
             a="200 cm, so 185 cm &lt; 2 m"),
        dict(prompt="Compare. Circle &lt;, &gt; or =.", work=big("60 mm ○ 6 cm") + PICK, a="= (6 cm = 60 mm)"),
        dict(wide=True, prompt="Circle the lengths shorter than 1 m.", work=choices(["140 cm", "850 mm", "97 cm", "1 m and 11 cm"]),
             a="850 mm and 97 cm"),
        dict(wide=True, prompt="Order the heights from shortest to tallest. Write the letters.",
             svg=lcards(["1 m and 30 cm", "115 cm", "125 cm"]), work=ORDER3, a="B, C, A (115 cm, 125 cm, 1 m and 30 cm)"),
    ],
    youdo=[
        dict(stars=1, prompt="Compare. Circle &lt;, &gt; or =.", work=big("5 cm ○ 45 mm") + PICK, a="&gt; (5 cm = 50 mm)"),
        dict(stars=1, prompt="Circle the longer length.", work=choices(["1 m", "90 cm"]), a="1 m"),
        dict(stars=1, prompt="Compare. Circle &lt;, &gt; or =.", work=big("80 cm ○ 1 m") + PICK, a="&lt; (1 m = 100 cm)"),
        dict(stars=2, prompt="Compare. 1. Write 1 m and 50 cm in cm. 2. Circle &lt;, &gt; or =.",
             work=frame(f'1 m and 50 cm = {BOX} cm') + big("1 m and 50 cm ○ 115 cm") + PICK, a="150 cm, so &gt;"),
        dict(stars=2, wide=True, prompt="Whose tower is the tallest? Circle the name.",
             svg=table(["Child", "Height of tower"], [["Noora", "1 m and 5 cm"], ["Maryam", "135 cm"], ["Fatima", "1 m and 45 cm"], ["Aisha", "1 m and 25 cm"]],
                       w=(150, 270), rh=54, fs=34),
             work=choices(["Noora", "Maryam", "Fatima", "Aisha"]), a="Fatima (145 cm)"),
        dict(stars=2, prompt="Hamad jumped 105 cm. Khalid jumped 870 mm. 1. Write 870 mm in cm. 2. Circle the longer jump.",
             work=frame(f'870 mm = {BOX} cm') + choices(["Hamad", "Khalid"]), a="87 cm, so Hamad"),
        dict(stars=3, wide=True, prompt="Order from shortest to longest. Write the letters.",
             svg=lcards(["2 m", "150 cm", "1 m and 10 cm", "98 cm"], w=196, fs=25), work=ORDER4, a="D, C, B, A (98 cm, 1 m and 10 cm, 150 cm, 2 m)"),
        dict(stars=3, wide=True, prompt="Tiny's tower is taller than 109 cm. It is shorter than 1 m and 12 cm. Write a height for Tiny's tower.",
             work=frame(f'109 cm &lt; {BOX} cm &lt; 112 cm'), a="110 cm or 111 cm"),
    ],
    exit=[
        dict(wide=True, prompt="Compare. Circle &lt;, &gt; or =.", work=big("100 mm ○ 1 m") + PICK, a="&lt; (100 mm = 10 cm)"),
        dict(wide=True, prompt="Order from shortest to longest. Write the letters.", svg=lcards(["160 cm", "950 mm", "1 m and 25 cm"]),
             work=ORDER3, a="B, C, A (950 mm, 1 m and 25 cm, 160 cm)"),
    ],
)

# ---------- Guide D (Y3 Spr B2 Step 7), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 2 · Step 7 · Compare lengths"
L["guide_url"] = "https://drive.google.com/file/d/127suRzjtuK-Gn6gcQlphuUx9weLMYWhM/view"
L["guide"] = guide(
    one="To compare lengths we change them to the same unit first (1 m = 100 cm, 1 cm = 10 mm), then compare the numbers with &lt;, &gt; or = and order them.",
    dnm="a bigger number is not always a longer length. 390 mm is 39 cm, so it is shorter than 109 cm. 100 mm is 10 cm, so it is less than 1 m.",
    model="A “same unit first” card: write both lengths in cm (or mm), then compare. A meter stick and a ruler side by side.",
    avoid="Comparing the numbers and ignoring the units (390 &gt; 109). Reading 1 m and 90 mm as 190 cm. Ordering 5 mixed lengths at once.",
    strands=["add", "multiply", "length", "money"],
    checks=["Measure a line in mm (35 mm).", "1 m and 80 cm = 180 cm.", "Compare 120 cm and 200 cm."],
    gate="if 1 m = 100 cm or 1 cm = 10 mm is not secure, go back to the unit facts with a meter stick and a ruler first.",
    vocab=[("compare", "find the longer length: &lt;, &gt; or ="), ("longest", "the most length"), ("shortest", "the least length")],
    words=["“Same unit first. Then compare.”", "“Which is longer? How do you know?”", "“The open side faces the longer length.”"],
    routine="Read both lengths. Change to the same unit. Compare the numbers. Say the stem. Rehearse: choral, partner, alone.",
    route=["250 mm = 25 cm, so 250 mm is longer than 20 cm.", "1 m and 3 cm = 103 cm, so it is less than 130 cm.",
           "Tower table: 112 cm, 109 cm, 39 cm. Omar is the tallest."],
    ido_watch=["<b>“390 mm is the tallest”:</b> “Same unit first: 390 mm = 39 cm. Now compare.”",
               "<b>1 m and 3 cm = 130 cm:</b> “1 m is 100 cm. 100 and 3 is 103.”"],
    talk="A reads two lengths. B changes them to the same unit. Both say “___ is longer than ___ because ___.” Swap.",
    wedo_watch=["<b>&lt; and &gt; the wrong way:</b> “The open side faces the longer length.”",
                "<b>Tallest and shortest swapped:</b> line up 3 students. Point and say “tallest”, “shortest”."],
    stuck="Forced choice: “Is 2 m the same as 200 cm or 20 cm?” Hold a meter stick next to a ruler.",
    indep="Check every student's first ★ problem within 2 minutes. Keep 1 m = 100 cm and 1 cm = 10 mm on the board.",
    skip="Protect: same unit first, then compare a pair with &lt;, &gt; or =. Leave the ★★★ ordering of 4 lengths and Tiny's tower until pairs are secure.",
    exits=["100 mm &lt; 1 m. Shows: change, then compare; a bigger number is not always longer.",
           "950 mm, 1 m and 25 cm, 160 cm. Shows: order mixed units after changing them."],
    show="Show 390 mm and 109 cm. “Which is longer? Write both in cm and prove it.” (39 cm &lt; 109 cm.)",
    stems="“Same unit first.” “___ is longer than ___ because ___.” “___ is the shortest. ___ is the longest.”",
    support="A meter stick, rulers with mm marks, the unit facts card and length cards to order.",
)
L["warm_guide"] = warm_note(["add", "multiply", "length", "money"], "Give counters for box 2, a ruler for box 3 and coins for box 4.")
L["learn_guide"] = learn_note3(
    ["compare", "longest", "shortest"], "Same unit first, then compare the numbers. 2 m = 200 cm, so 2 m is longer than 150 cm.",
    say="“Same unit first. Which is longer?”", student="“___ is longer than ___ because ___.”",
    tier2="Hold a meter stick next to 150 cm on a tape. Students point to the longer one.",
    watch="Comparing 2 and 150. Response: “Look at the units. 2 m is 200 cm.”", ar=("compare", "longest", "shortest"))

A = arabic
finish5(L, {
    "prereq": [
        P("In this problem we measure a line in mm.", "Whole cm in 10s, then the extra marks.", ["Count the whole cm: 3, so 30 mm.", "Count the extra marks: 5.", "Write 35."],
          "“How many whole cm? How many extra small marks?”", "“The line is ___ mm long.”",
          "Point to each mark. " + A("millimeter", "length"), "Use a real ruler on the line.",
          "Writing 3 or 35 cm. Response: “Each cm is 10 mm. 30 and 5 more.”", [RL(3.5, 5)],
          stuck="Gate: count 10 small marks in 1 cm on a ruler."),
        P("In this problem we write 1 m and 80 cm in cm.", "1 m = 100 cm, then add 80.", ["1 m = 100 cm.", "100 and 80 is 180.", "Write 180."],
          "“Change 1 m to cm first.”", "“1 m and 80 cm = ___ cm.”",
          "Point to 1 m, then 80 cm. " + A("meter", "centimeter"), "Show a meter stick and 80 cm more.",
          "Writing 81. Response: “1 m is 100 cm. 100 and 80.”", [CV(1, "m", "cm", 100), {"k": "partwhole", "whole": "?", "parts": [100, 80]}]),
        P("In this problem we compare 120 cm and 200 cm.", "Same unit: compare the numbers.", ["Both are in cm.", "120 is less than 200.", "Circle &lt;."],
          "“Both are cm. Which number is greater?”", "“120 cm is less than 200 cm.”",
          "Gesture “less than” with hands. " + A("compare", "less than"), "Use a compare mat.",
          "Circling &gt;. Response: “The open side faces the longer length.”", [CMP("120 cm", "200 cm", "<")]),
    ],
    "ido": [
        P("In this problem we find the longer length: 250 mm or 20 cm.", "Same unit first: 250 mm = 25 cm.", ["250 mm = 25 cm.", "25 cm is more than 20 cm.", "Circle 250 mm."],
          "“Same unit first. Then compare.”", "“250 mm is longer than 20 cm because ___.”",
          "Show both on a ruler. " + A("longer", "millimeter"), "Draw 20 cm and 25 cm lines with a ruler.",
          "Circling 20 cm (20 cm sounds long). Response: “250 mm is 25 cm. Which is longer now?”", [CV(250, "mm", "cm", 25), CMP("250 mm", "20 cm", ">")]),
        P("In this problem we compare 1 m and 3 cm with 130 cm.", "1 m and 3 cm = 103 cm.", ["1 m = 100 cm.", "100 and 3 is 103 cm.", "103 is less than 130.", "Circle &lt;."],
          "“Change 1 m and 3 cm to cm. Then compare.”", "“1 m and 3 cm is less than 130 cm.”",
          "Point to each length. " + A("compare", "less than"), "Lay a meter stick and a ruler end to end.",
          "Writing 130 cm (1 m 3 cm read as 130). Response: “1 m is 100 cm. 100 and 3 is 103.”", [CV(1, "m", "cm", 100), CMP("103 cm", "130 cm", "<")]),
        P("In this problem we find the tallest tower.", "Write every height in cm, then compare.", ["Omar: 1 m and 12 cm = 112 cm.", "Yousef: 390 mm = 39 cm.", "112 is the greatest. Circle Omar."],
          "“Same unit first. Which number is the greatest?”", "“___ built the tallest tower.”",
          "Gesture “tall” with your hand. " + A("tallest", "tower", "table"), "Mark 109 cm, 112 cm and 39 cm on a wall tape.",
          "Circling Yousef (390 is the biggest number). Response: “390 mm is 39 cm. Same unit first.”", [CV(390, "mm", "cm", 39), CMP("112 cm", "109 cm", ">")]),
    ],
    "wedo": [
        P("In this problem we compare 185 cm and 2 m.", "2 m = 200 cm.", ["2 m = 200 cm.", "185 is less than 200.", "Circle &lt;."],
          "“Change 2 m to cm. Then compare.”", "“185 cm is less than 2 m.”",
          "Partners say the 2 lengths in cm. " + A("compare", "meter"), "Lay 2 meter sticks next to 185 cm on a tape.",
          "Circling &gt; (185 is more than 2). Response: “2 m is 200 cm. Compare 185 and 200.”", [CV(2, "m", "cm", 200), CMP("185 cm", "2 m", "<")]),
        P("In this problem we compare 60 mm and 6 cm.", "6 cm = 60 mm: equal.", ["6 cm = 60 mm.", "60 mm and 60 mm are the same.", "Circle =."],
          "“Change 6 cm to mm. Are they the same?”", "“60 mm is equal to 6 cm.”",
          "Partners show both on a ruler. " + A("equal", "millimeter"), "Find 6 cm on a ruler. Count the mm.",
          "Circling &gt; (60 is more than 6). Response: “6 cm is 60 mm. They are equal.”", [CV(6, "cm", "mm", 60), CMP("60 mm", "6 cm", "=")]),
        P("In this problem we find the lengths shorter than 1 m.", "1 m = 100 cm = 1,000 mm.", ["Write each one in cm: 140, 85, 97, 111.", "Less than 100 cm: 85 and 97.", "Circle 850 mm and 97 cm."],
          "“Is it less than 100 cm?”", "“___ is shorter than 1 m.”",
          "Sort the cards on the table together. " + A("shorter", "meter"), "Hold each length against a meter stick.",
          "Circling 140 cm, not 850 mm. Response: “850 mm is 85 cm. Less than 100 cm.”", [CV(850, "mm", "cm", 85), CMP("97 cm", "1 m", "<")]),
        P("In this problem we order 3 heights.", "Same unit first: 130 cm, 115 cm, 125 cm.", ["A: 1 m and 30 cm = 130 cm.", "Order 115, 125, 130.", "Write B, C, A."],
          "“Change A to cm. Then order the numbers.”", "“___ is the shortest. ___ is the tallest.”",
          "Line up 3 students and say the words. " + A("order", "shortest", "tallest"), "Mark the 3 heights on a wall tape.",
          "Writing A first (1 is the smallest number). Response: “1 m and 30 cm is 130 cm.”", [CV(1, "m", "cm", 100), NLC(100, 140, 5, [115, 125, 130])]),
    ],
    "youdo": [
        P("In this problem we compare 5 cm and 45 mm.", "★ 5 cm = 50 mm.", ["5 cm = 50 mm.", "50 is more than 45. Circle &gt;."],
          "“Change 5 cm to mm. Then compare.”", "“5 cm is greater than 45 mm.”",
          "Show both on a ruler. " + A("greater than", "millimeter"), "Find 5 cm and 45 mm on a ruler.",
          "Circling &lt; (5 is less than 45). Response: “5 cm is 50 mm.”", [CV(5, "cm", "mm", 50), CMP("50 mm", "45 mm", ">")],
          tell="“Same unit first: 5 cm is 50 mm.”"),
        P("In this problem we find the longer length: 1 m or 90 cm.", "★ 1 m = 100 cm.", ["1 m = 100 cm.", "100 is more than 90. Circle 1 m."],
          "“How many cm in 1 m?”", "“1 m is longer than 90 cm.”",
          "Show a meter stick. " + A("longer", "meter"), "Hold 90 cm on a tape next to a meter stick.",
          "Circling 90 cm. Response: “1 m is 100 cm. Which is longer?”", [CMP("1 m", "90 cm", ">")],
          tell="“1 m is 100 cm.”"),
        P("In this problem we compare 80 cm and 1 m.", "★ 1 m = 100 cm.", ["1 m = 100 cm.", "80 is less than 100. Circle &lt;."],
          "“Change 1 m to cm. Then compare.”", "“80 cm is less than 1 m.”",
          "Gesture “less than”. " + A("less than", "centimeter"), "Hold 80 cm next to a meter stick.",
          "Circling &gt; (80 is more than 1). Response: “1 m is 100 cm.”", [CMP("80 cm", "1 m", "<")],
          tell="“1 m is 100 cm. Compare 80 and 100.”"),
        P("In this problem we compare 1 m and 50 cm with 115 cm.", "★★ 1 m and 50 cm = 150 cm.", ["1 m = 100 cm.", "100 and 50 is 150.", "150 is more than 115. Circle &gt;."],
          "“Change 1 m and 50 cm to cm.”", "“1 m and 50 cm is greater than 115 cm.”",
          "Point to each length. " + A("greater than", "centimeter"), "Mark both on a wall tape.",
          "Writing 1,050 or 15. Response: “1 m is 100 cm. 100 and 50 is 150.”", [CV(1, "m", "cm", 100), CMP("150 cm", "115 cm", ">")],
          tell="“1 m is 100 cm. Add 50.”"),
        P("In this problem we find the tallest tower in a table.", "★★ Write each height in cm.", ["Noora 105, Maryam 135.", "Fatima 145, Aisha 125.", "145 is the greatest. Circle Fatima."],
          "“Same unit first. Which number is the greatest?”", "“___ built the tallest tower.”",
          "Read each row aloud together. " + A("tallest", "table"), "Cover the names. Write each height in cm.",
          "Circling Maryam (135 has no m). Response: “Fatima: 1 m and 45 cm is 145 cm.”", [CV(1, "m", "cm", 100), CMP("145 cm", "135 cm", ">")],
          tell="“Write each height in cm.”"),
        P("In this problem we compare 2 jumps.", "★★ 870 mm = 87 cm.", ["870 mm = 87 cm.", "105 is more than 87.", "Circle Hamad."],
          "“Change 870 mm to cm. Which jump is longer?”", "“___'s jump is longer.”",
          "Pre-teach “jump” with a gesture. " + A("longer", "millimeter"), "Mark 105 cm and 87 cm on the floor.",
          "Circling Khalid (870 is the bigger number). Response: “870 mm is 87 cm.”", [CV(870, "mm", "cm", 87), CMP("105 cm", "87 cm", ">")],
          tell="“870 mm is 87 cm. Compare.”"),
        P("In this problem we order 4 lengths.", "★★★ Write each length in cm first.", ["A 200, B 150, C 110, D 98.", "Order: 98, 110, 150, 200.", "Write D, C, B, A."],
          "“Change each one to cm. Then order.”", "“___ is the shortest. ___ is the longest.”",
          "Point to each card and say it in cm. " + A("order", "shortest", "longest"), "Show each length on a tape.",
          "Writing D last (98 is the biggest number). Response: “2 m is 200 cm. It is the longest.”", [CV(2, "m", "cm", 200), NLC(90, 200, 10, [98, 110, 150, 200])],
          tell="“Change each one to cm first.”", reveals="Orders lengths in m and cm. Skip if overloaded."),
        P("In this problem we find a height between 2 lengths.", "★★★ 1 m and 12 cm = 112 cm.", ["1 m and 12 cm = 112 cm.", "Find a number between 109 and 112.", "Write 110 or 111."],
          "“Taller than 109 cm. Shorter than 112 cm.”", "“Tiny's tower could be ___ cm.”",
          "Gesture “between” with 2 hands. " + A("between", "taller"), "Show 109 to 112 on a number line.",
          "Writing 112 or 109. Response: “It must be between them, not on them.”", [NLC(108, 113, 1, [109, 112])],
          tell="“Find a number between 109 and 112.”", reveals="Reasons about lengths between two values."),
    ],
    "exit": [
        P("In this problem we compare 100 mm and 1 m.", "100 mm = 10 cm. 1 m = 100 cm.", ["100 mm = 10 cm.", "1 m = 100 cm.", "10 is less than 100. Circle &lt;."],
          "“Same unit first. Then compare.”", "“100 mm is less than 1 m.”",
          "Read the prompt aloud once. " + A("compare", "less than"), "Allow a ruler and a meter stick.",
          "Circling &gt; (100 is more than 1). Response: “100 mm is 10 cm.”", [CV(100, "mm", "cm", 10), CMP("100 mm", "1 m", "<")],
          reveals="Changes, then compares. A bigger number is not always longer."),
        P("In this problem we order 3 lengths.", "Change all to cm: 160, 95, 125.", ["B: 950 mm = 95 cm.", "C: 1 m and 25 cm = 125 cm.", "Order 95, 125, 160: B, C, A."],
          "“Change each one to cm. Then order.”", "“___ is the shortest. ___ is the longest.”",
          "Read the prompt aloud once. " + A("order", "shortest", "longest"), "Allow the unit facts card.",
          "Writing B last (950 is the biggest number). Response: “950 mm is 95 cm.”", [CV(950, "mm", "cm", 95), NLC(90, 170, 10, [95, 125, 160])],
          reveals="Orders mixed units after changing them."),
    ],
})
