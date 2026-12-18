"""Grade 5 · Ratio problems.
Sources: WRM Y6 Spring Block 1 (Ratio) Step 8 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). A ratio is a multiplying relationship: "for every 2 red there are 3 blue".
Scale it by multiplying BOTH amounts by the same number (ratio table with the same arrow on both sides), or find the
value of 1 part on a bar model and multiply. Then problems from the total (total ÷ number of parts) and from a
difference (the extra parts only). Pictures are our own: bead groups, ratio tables, ratio bar models.
Test formats practised: multiple choice, "circle all that apply", True / False with "Explain", multi-step problems with
their own working grid (multistep=True). Year build yb65."""
from defs._yb65 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, rtab, rbars, beads)

BAR = lambda groups, each, total="?": {"k": "barmodel", "mode": "equal", "groups": groups, "each": each, "total": total}
RT = lambda rule, ins: {"k": "ruletable", "rule": rule, "inputs": ins}
MC = lambda col: {"k": "multchart", "col": col, "upTo": 12}

WARM4 = [
    calc("8 × 7 =", "56", "Multiplication facts", "fluency"),
    Wm(wq("It is 3 °C. It gets 5 °C colder. Write the new temperature.") + big("{B} °C"), "−2 °C",
       "It is 3 °C. It gets 5 °C colder. What is the temperature now?", "Negative numbers", "last week"),
    Wm(wq("2 angles in a triangle are 70° and 50°. Find the third angle.") + big("{B} °"), "60°",
       "A triangle has angles 70° and 50°. Find the third angle.", "Angles", "last month"),
    dict(calc("3/4 of 20 =", "15", "Fractions of amounts", "last term"), slide="3 quarters of 20 = ___"),
]

L = dict(
    id="G5_Ratio_problems", warm_h=30, check_h=46,
    tools=["barmodel", "ruletable", "counters", "multchart"],
    grade="Grade 5",
    title="Ratio problems",
    ican="I can solve ratio problems. I find 1 part, then multiply.",
    ccss="6.RP.A.3",
    wrm="WRM Year 6 · Spring Block 1 · Step 8",
    prereq=[
        dict(q=wq("Look at the beads.", beads(1, 2, 3), "For every 2 red beads there are {B} blue beads."), a="3",
             slide="Look at the beads. For every 2 red beads, how many blue beads?"),
        calc("20 ÷ 4 =", "5", "Divide", "check"),
        calc("7 × 5 =", "35", "Multiply", "check"),
    ],
    intro=dict(
        vocab=[("ratio", "compares 2 amounts: for every 2 red there are 3 blue"), ("part", "1 equal box in a bar model"),
               ("scale", "multiply both amounts by the same number")],
        svg=beads(3, 2, 3),
        rule="For every 2 red beads there are 3 blue beads. 3 groups: 2 × 3 = 6 red and 3 × 3 = 9 blue. Multiply both. Never add.",
        stem="For every ___ there are ___. 1 part is ___, so ___ parts are ___.",
    ),
    ido=[
        dict(prompt="For every 2 red beads there are 3 blue beads. There are 8 red beads. Find the blue beads.",
             svg=rtab(["red", "blue"], [[2, 3], [8, "?"]], arrows=[(0, 1, "× 4")]), work=fr("{B} blue beads"), a="12",
             notes="2 to 8 is × 4. Do the same to the blue: 3 × 4 = 12. The arrow is on both sides."),
        dict(prompt="For every 2 cows there are 7 sheep. There are 4 cows. Find the sheep.",
             svg=rbars([("cows", 2, 2), ("sheep", 7, None)]), work=fr("{B} sheep"), a="14",
             notes="4 cows fill 2 parts, so 1 part is 4 ÷ 2 = 2. Sheep have 7 parts: 7 × 2 = 14.", multistep=True),
        dict(prompt="Red : blue = 1 : 3. There are 24 counters in all. Find the red counters.",
             svg=rbars([("red", 1, None), ("blue", 3, None)], total="24 in all"), work=fr("{B} red counters"), a="6",
             notes="Count all the parts: 1 + 3 = 4. 24 ÷ 4 = 6 in 1 part. Red is 1 part: 6.", multistep=True),
    ],
    wedo=[
        dict(prompt="For every 1 apple there are 3 oranges. Complete the table.",
             svg=rtab(["apples", "oranges"], [[1, 3], [6, None]], arrows=[(0, 1, "× 6")]), a="18"),
        dict(prompt="For every 1 apple there are 3 oranges. Talal says: “10 apples means 13 oranges.” Circle True or False. Explain.",
             work=TF + fr("{B} oranges"), a="False. 30 oranges."),
        dict(prompt="Juice : water = 2 : 5. There are 6 cups of juice. Find the cups of water.",
             svg=rbars([("juice", 2, 3), ("water", 5, None)]), work=fr("{B} cups of water"), a="15", multistep=True),
        dict(prompt="Which ratio is the same as 2 : 3? Circle it.", work=mc(["4 : 5", "4 : 6", "3 : 4", "12 : 13"]),
             a="b) 4 : 6"),
    ],
    youdo=[
        dict(stars=1, prompt="For every 1 teacher there are 5 students. There are 4 teachers. Complete the table.",
             svg=rtab(["teachers", "students"], [[1, 5], [4, None]], arrows=[(0, 1, "× 4")]), a="20"),
        dict(stars=1, prompt="For every 2 red beads there is 1 blue bead. Count the beads.", svg=beads(4, 2, 1, per_row=2),
             work=frs("{B} red beads", "{B} blue beads"), a="8 red, 4 blue"),
        dict(stars=1, prompt="Complete the ratio table.", svg=rtab(["pens", "pencils"], [[3, 4], [6, None], [None, 20]],
                                                               arrows=[(0, 1, "× 2"), (0, 2, "× 5")]), a="8; 15"),
        dict(stars=2, prompt="Pens : pencils = 3 : 5. There are 12 pens. Find the pencils.",
             svg=rbars([("pens", 3, None), ("pencils", 5, None)]), work=fr("{B} pencils"), a="20", multistep=True),
        dict(stars=2, prompt="Circle all the ratios that are the same as 1 : 4.", work=choices(["2 : 8", "5 : 20", "3 : 7", "10 : 40"]),
             a="2 : 8, 5 : 20 and 10 : 40"),
        dict(stars=2, prompt="Red : blue = 2 : 3. There are 30 counters in all. Find the blue counters.",
             svg=rbars([("red", 2, None), ("blue", 3, None)], total="30 in all"), work=fr("{B} blue counters"),
             a="18", multistep=True),
        dict(stars=3, prompt="Boys : girls = 3 : 5. There are 8 more girls than boys. Find the girls.",
             svg=rbars([("boys", 3, None), ("girls", 5, None)]), work=fr("{B} girls"), a="20",
             multistep=True),
        dict(stars=3, prompt="Wafa says: “2 : 3 is the same as 5 : 6. I add 3 to both.” Circle True or False. Explain.",
             work=TF + fr("To keep a ratio the same, I {B} both."), a="False. multiply"),
    ],
    exit=[
        dict(wide=True, prompt="For every 1 apple there are 4 oranges. There are 10 apples. Find the oranges.", work=fr("{B} oranges"), a="40"),
        dict(wide=True, prompt="Cows : sheep = 2 : 5. There are 35 animals. Find the cows.", work=fr("{B} cows"),
             a="10", multistep=True),
    ],
)
L["student_intro"] = "In this lesson we will solve ratio problems. We find 1 part, then we multiply."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a vertical number line from −10 to 10 for box 2, a 180° bar for box 3 and a 4-part bar for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 1 · Step 8 · Ratio problems"
L["guide_url"] = "https://drive.google.com/file/d/14AEGiv80x3RPHBFZhoJRbWnkYih5htH7/view"
L["guide"] = guide(
    one="A ratio is a multiplying link, so we scale it by finding 1 part and multiplying: “For every ___ there are ___. 1 part is ___, so ___ parts are ___.”",
    dnm="multiply, never add: 2 : 3 is the same as 4 : 6 (× 2), not 5 : 6 (+ 3). Find the value of 1 part first.",
    model="Bead groups, then a ratio table with the same arrow on both sides, then a bar model: 1 bar per thing, equal parts.",
    avoid="Sharing a total into a ratio with algebra; the a : b notation without the words “for every”.",
    strands=["multiplication facts (fluency)", "negative numbers (last week)", "angles (last month)", "fractions of amounts (last term)"],
    checks=["For every 2 red there are 3 blue.", "20 ÷ 4 = 5.", "7 × 5 = 35."],
    gate="if students still add to make a ratio bigger, stop. Build 2 red and 3 blue with counters, then add a whole group: 4 and 6.",
    vocab=[("ratio", "compares 2 amounts: for every 2 red there are 3 blue"), ("part", "1 equal box in a bar model"),
           ("scale", "multiply both amounts by the same number")],
    words=["“For every ___, how many ___?”", "“What did we do to this side? Do the same to the other side.”", "“How many parts in all?”",
           "“What is 1 part worth? How do you know?”"],
    routine="Say the ratio with “for every”, draw a table or bars, find 1 part (divide), multiply, check with the ratio.",
    route=["Say the ratio: “For every 2 red there are 3 blue.”", "Add whole groups with beads: 2 and 3, 4 and 6, 6 and 9.",
           "Ratio table: the same × on both columns.", "Bar model: 1 bar per thing; label what we know.",
           "Find 1 part (divide), then scale (multiply).", "Only then: problems from the total and from a difference."],
    ido_watch=["<b>Adds the same number:</b> “2 to 8 is × 4. Do × 4 to the blue too.”", "<b>Divides the total by 1 number only:</b> “Count ALL the parts first.”"],
    talk="Partner A says the ratio with “for every”. Partner B says what 1 part is worth and the answer.",
    wedo_watch=["<b>Agrees with Talal (13 oranges):</b> “10 apples is 1 apple × 10. So the oranges are × 10.”", "<b>Circles 4 : 5:</b> “Is 3 to 5 × 2?”"],
    stuck="Give counters: build 1 group, then add groups one at a time and count both colors.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Multi-step problems have a grid to work on.",
    skip="Protect: scale from one amount with a table or bars. Leave the difference problem (★★★) until 1 part is secure.",
    exits=["40 oranges (× 10).", "10 cows (35 ÷ 7 = 5; 2 × 5)."],
    show="Show Talal's “10 apples means 13 oranges.” “Do you agree? Show me with a table.”",
    stems="“For every ___ there are ___.” “1 part is ___.” “___ parts are ___.” “We multiply both by ___.”",
    support="Two-color counters, bar model strips, a multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: ratio, part and scale.",
                      point="Each group has 2 red and 3 blue. 3 groups have 3 times as many of each: 6 red and 9 blue. The ratio stays the same because we multiply both.",
                      ell="Point to 1 group: “For every 2 red there are 3 blue.” Students echo. Count the groups on fingers.",
                      student="“For every 2 red there are 3 blue.” Choral, partner, alone.",
                      tier2="Build the groups with two-color counters. Add 1 whole group at a time.",
                      watch="Students who add 1 bead to each color. Response: “Add a whole group: 2 red AND 3 blue.”")

attach(L, {
    "prereq": [
        N("In this problem we read a ratio from beads.", "In the loop there are 2 red and 3 blue: for every 2 red there are 3 blue.",
          ["Count the red beads.", "Count the blue beads.", "Say “For every 2 red there are 3 blue.”"],
          "Frame: “For every 2 red there are 3 blue.”", "Real beads or counters in a loop.", "Writing 5 (all the beads). Response: “Count the blue only.”",
          tools=[{"k": "counters", "n": 5}]),
        N("In this problem we divide.", "20 ÷ 4: how many 4s make 20? 5.", ["Count in 4s to 20.", "5 jumps."], "Frame: “20 ÷ 4 = 5.”",
          "Multiplication chart: down the 4 column to 20.", "Writing 16 (subtracted). Response: “How many groups of 4?”", tools=[MC(4)]),
        N("In this problem we multiply.", "7 groups of 5: 35.", ["Count in 5s 7 times.", "35."], "Frame: “7 × 5 = 35.”",
          "Count in 5s on fingers.", "Writing 12 (added). Response: “× means groups of.”", tools=[MC(5)]),
    ],
    "ido": [
        N("In this problem we use a ratio table.", "2 red to 8 red is × 4. The ratio stays the same only if blue is × 4 too: 3 × 4 = 12.",
          ["Find the arrow: 2 to 8 is × 4.", "Do × 4 to blue: 3 × 4.", "12 blue beads."], "Frame: “2 × 4 = 8, so 3 × 4 = 12.”",
          "Build 4 groups of 2 red and 3 blue with counters.", "Writing 9 (added 6). Response: “Did we add or multiply on the red side?”",
          say="“What did we do to the red? Do the same to the blue.”", tools=[RT("× 4", [2, 3])]),
        N("In this problem we use a bar model.", "4 cows fill 2 equal parts, so 1 part is 2. Sheep are 7 parts: 7 × 2 = 14.",
          ["Draw 2 parts for cows, 7 for sheep.", "4 ÷ 2 = 2 in 1 part.", "7 × 2 = 14 sheep."], "Frame: “1 part is 2, so 7 parts are 14.”",
          "Write the number in every part.", "Writing 9 (4 + 5). Response: “Find 1 part first.”", tools=[BAR(7, 2)]),
        N("In this problem we know the total.", "Red and blue together are 1 + 3 = 4 parts. 24 ÷ 4 = 6 in each part. Red is 1 part: 6.",
          ["Count all the parts: 4.", "24 ÷ 4 = 6.", "Red is 1 part: 6."], "Frame: “There are ___ parts in all. 1 part is ___.”",
          "Count the parts with a finger.", "Writing 8 (24 ÷ 3). Response: “Count ALL the parts, red and blue.”", tools=[BAR(4, 6, 24)]),
    ],
    "wedo": [
        N("In this problem we complete a table.", "1 apple to 6 apples is × 6, so 3 oranges × 6 = 18.", ["Read the arrow: × 6.", "3 × 6 = 18."],
          "Frame: “1 × 6 = 6, so 3 × 6 = ___.”", "Multiplication chart: the 3 column.", "Writing 8 (3 + 5). Response: “The arrow says × 6.”",
          tools=[RT("× 6", [1, 3])]),
        N("In this problem we test Talal's idea.", "10 apples is 1 apple × 10, so the oranges are 3 × 10 = 30. Talal added 3 instead.",
          ["1 to 10 is × 10.", "3 × 10 = 30.", "Circle False."], "Frame: “Talal added. We multiply.”", "Draw 10 groups of 1 apple and 3 oranges, or a table.",
          "Circling True. Response: “For every 1 apple, 3 oranges. 2 apples: 6 oranges. Keep going.”", tools=[RT("× 10", [1, 3])]),
        N("In this problem we use a bar model.", "6 cups fill 2 parts: 1 part is 3. Water is 5 parts: 15.", ["6 ÷ 2 = 3.", "5 × 3 = 15."],
          "Frame: “1 part is 3, so 5 parts are 15.”", "Write 3 in each juice part first.", "Writing 9 (6 + 3). Response: “Find 1 part. Then multiply.”",
          tools=[BAR(5, 3)]),
        N("In this problem we choose the same ratio.", "4 : 6 is 2 : 3 with both × 2. 4 : 5 adds 2 and 2 to 3 is not × 2.",
          ["Test each: is it × the same number?", "4 : 6 is × 2 and × 2.", "Circle b)."], "Frame: “It is the same because both are × ___.”",
          "Build 2 : 3 and 4 : 6 with counters.", "Circling a) or d) (added). Response: “Adding changes the ratio.”"),
    ],
    "youdo": [
        N("In this problem we complete a table.", "1 teacher to 4 teachers is × 4, so 5 students × 4 = 20.", ["Read the arrow.", "5 × 4 = 20."],
          "Frame: “1 × 4 = 4, so 5 × 4 = ___.”", "Count in 5s 4 times.", "Writing 8. Response: “Do × 4, not + 3.”",
          tell="“Do the same to both sides.”", tools=[RT("× 4", [1, 5])]),
        N("In this problem we count beads in groups.", "Each group has 2 red and 1 blue. 4 groups: 8 red and 4 blue.",
          ["Count the groups: 4.", "Red: 2 × 4 = 8.", "Blue: 1 × 4 = 4."], "Frame: “4 groups of 2 is 8.”", "Touch each group and count.",
          "Writing 12 for red (all the beads). Response: “Count only the red.”", tell="“Count the groups first.”"),
        N("In this problem we complete a table with 2 rows.", "3 to 6 is × 2, so 4 × 2 = 8. 4 to 20 is × 5, so 3 × 5 = 15.",
          ["Row 2: × 2.", "Row 3: × 5 (4 × 5 = 20).", "3 × 5 = 15."], "Frame: “___ × 5 = 20, so 3 × 5 = ___.”", "Multiplication chart.",
          "Writing 17 (20 − 3). Response: “Find the × first.”", tell="“Each arrow tells you the ×.”", tools=[RT("× 5", [3, 4])]),
        N("In this problem we use a bar model.", "12 pens fill 3 parts: 1 part is 4. Pencils are 5 parts: 20.", ["Write 12 across 3 parts: 4 in each.", "5 × 4 = 20."],
          "Frame: “1 part is ___, so 5 parts are ___.”", "Write the part value in each box.", "Writing 14 (12 + 2). Response: “Find 1 part first.”",
          tell="“Divide, then multiply.”", tools=[BAR(5, 4)]),
        N("In this problem we circle all the same ratios.", "2 : 8, 5 : 20 and 10 : 40 are 1 : 4 × 2, × 5, × 10. 3 : 7 is not.",
          ["Test each ratio.", "Is the second number 4 times the first?", "Circle all that work."], "Frame: “___ is 4 times ___.”",
          "Multiplication chart: the 4 column.", "Circling only 1. Response: “There may be more than 1.”", tell="“Check every ratio.”"),
        N("In this problem we know the total.", "2 + 3 = 5 parts. 30 ÷ 5 = 6 in each part. Blue is 3 parts: 18.",
          ["Count all the parts: 5.", "30 ÷ 5 = 6.", "Blue: 3 × 6 = 18."], "Frame: “There are 5 parts. 1 part is 6.”",
          "Write 6 in every part.", "Writing 10 (30 ÷ 3). Response: “Count red parts too.”", tell="“Count ALL the parts first.”", tools=[BAR(5, 6, 30)]),
        N("In this problem we know the difference.", "Girls have 2 more parts than boys. Those 2 parts are 8, so 1 part is 4. Girls: 5 × 4 = 20.",
          ["Find the extra parts: 5 − 3 = 2.", "8 ÷ 2 = 4.", "Girls: 5 × 4 = 20."], "Frame: “The extra parts are 8.”",
          "Color the 2 extra girl parts.", "Writing 13 (5 + 8). Response: “8 is only the extra parts.”", tell="“8 more is the extra parts only.”",
          reveals="Uses the difference as parts. Skip if overloaded."),
        N("In this problem we explain Wafa's mistake.", "A ratio stays the same only when we multiply both: 2 : 3 = 4 : 6. Adding 3 changes it.",
          ["Try × 2: 4 : 6.", "5 : 6 is not × the same.", "Circle False and write “multiply”."], "Frame: “We multiply both by the same number.”",
          "Build 2 : 3 and 5 : 6 with counters and compare.", "Circling True. Response: “Is 2 to 5 a ×?”", tell="“Multiply, never add.”",
          reveals="Knows a ratio is multiplying."),
    ],
    "exit": [
        N("In this problem we scale a ratio.", "10 apples is × 10: 4 × 10 = 40 oranges.", ["1 to 10 is × 10.", "4 × 10 = 40."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 14 (added). Note it.", reveals="Scales from one amount."),
        N("In this problem we know the total.", "7 parts in all: 35 ÷ 7 = 5. Cows are 2 parts: 10.", ["Count the parts: 7.", "35 ÷ 7 = 5.", "2 × 5 = 10."],
          "Read the question aloud.", "Read aloud.", "Writing 17 (35 ÷ 2). Note it.", reveals="Uses total ÷ all the parts."),
    ],
})


# ---------- 26 Nov additions (qw6): support card on every problem, warm-up guides with tools ----------
from lessons import _gd


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)


def _cards(kind, cards):
    assert len(cards) == len(L[kind]), (kind, len(cards), len(L[kind]))
    for p, c in zip(L[kind], cards):
        p["guide"] = p.get("guide", "") + c


def _tools(kind, i, tools):
    """give a problem with no Tools row its pre-loaded tools (qw6)."""
    import json as _j, html as _h
    p = L[kind][i]
    if 'class="gtools"' not in p.get("guide", "").split("<h4>")[0]:
        p["guide"] = f'<div class="gtools" data-tools="{_h.escape(_j.dumps(tools))}"></div>' + p.get("guide", "")


RTAB = lambda rule, ins: {"k": "ruletable", "rule": rule, "inputs": ins, "outputs": ["?"] * len(ins)}
_tools("wedo", 3, [RTAB("× 2", [2, 3]), {"k": "barmodel", "mode": "compare", "bars": [{"label": "2 : 3", "value": 2}, {"label": "4 : 6", "value": 4}]}])
_tools("youdo", 1, [{"k": "counters", "n": 12, "rows": 3}])
_tools("youdo", 4, [RTAB("× 2", [1, 4]), RTAB("× 5", [1, 4]), RTAB("× 10", [1, 4])])
_tools("youdo", 6, [{"k": "barmodel", "mode": "compare", "bars": [{"label": "boys", "value": 12}, {"label": "girls", "value": 20}], "diff": 8}])
_tools("youdo", 7, [RTAB("× 2", [2, 3]), RTAB("+ 3", [2, 3])])
_tools("exit", 0, [RTAB("× 10", [1, 4])])
_tools("exit", 1, [{"k": "barmodel", "mode": "equal", "groups": 7, "each": "?", "total": 35, "answer": 5}])


def SB(a, b, given, gval, ask, ans, total=None, diff=None, names=("A", "B")):
    """support card: ratio a : b with a bar model."""
    if total:
        one = total // (a + b)
        conc = [f"Take {total} counters.", f"Make {a + b} equal piles ({a} for {names[0]}, {b} for {names[1]}): {one} in each.",
                f"{ask}: count {b if ask == names[1] else a} piles: {ans}."]
        vis = [f"Bar model: {names[0]} {a} boxes, {names[1]} {b} boxes, {total} in all.", f"{total} ÷ {a + b} = {one} in each box."]
    elif diff:
        one = diff // (b - a)
        conc = [f"Build {names[0]} with {a} cube towers and {names[1]} with {b} towers.", f"The {b - a} extra towers hold the {diff} more: {one} in each.",
                f"{ask}: {b} towers of {one} = {ans}."]
        vis = [f"Bar model: {names[1]} is {b - a} boxes longer. Those boxes are {diff}."]
    else:
        k = a if given == names[0] else b
        one = gval // k
        other = b if given == names[0] else a
        conc = [f"Make {k} equal towers with {gval} cubes for {given}: {one} in each.", f"Make {other} towers of {one} for {ask}.", f"Count: {ans}."]
        vis = [f"Bar model: {names[0]} {a} boxes, {names[1]} {b} boxes.", f"Write {one} in every box."]
    return _sup(conc, vis, "“Find 1 part first, then multiply. The parts are all the same size.”",
                [{"k": "barmodel", "mode": "equal", "groups": a + b if total else (b if ask == names[1] else a), "each": "?" if total else (gval // (a if given == names[0] else b) if gval else "?"), "total": total or "?", "answer": total // (a + b) if total else ans},
                 {"k": "counters", "n": (total or gval), "rows": max(a, b)}])


def ST(a, b, k, extra=None):
    """support: scale a : b by k."""
    conc = [f"Make 1 group: {a} red and {b} blue cubes.", f"Make {k} groups the same.", f"Count: {a * k} red and {b * k} blue."]
    if extra: conc.append(extra)
    return _sup(conc, [f"Ratio table: {a} : {b}, then × {k} on both: {a * k} : {b * k}."], "“Do the same to both amounts. Multiply, never add.”",
                [RTAB(f"× {k}", [a, b]), {"k": "counters", "n": (a + b) * k, "rows": a + b}])


_cards("prereq", [
    _sup(["Make the loop: 2 red counters and 3 blue counters.", "Say: for every 2 red there are 3 blue."], ["Draw 2 red and 3 blue dots in one ring."], "“A ratio compares the 2 colors.”",
         [{"k": "counters", "n": 5}]),
    _sup(["Take 20 counters.", "Make groups of 4: 5 groups."], ["Bar of 20 in 4s: 5 parts."], "“How many 4s make 20?”", [{"k": "equalgroups", "groups": 5, "each": 4, "total": 20}]),
    _sup(["Make 7 groups of 5 cubes.", "Count in 5s: 35."], ["Array 7 by 5."], "“7 groups of 5.”", [{"k": "array", "rows": 7, "cols": 5, "showTotal": True}]),
])
_cards("ido", [ST(2, 3, 4, "8 red is 4 groups, so 4 groups of 3 blue: 12."),
               SB(2, 7, "cows", 4, "sheep", 14, names=("cows", "sheep")),
               SB(1, 3, None, None, "red", 6, total=24, names=("red", "blue"))])
_cards("wedo", [ST(1, 3, 6), ST(1, 3, 10, "Talal added 10 + 3 = 13. Groups show 10 groups of 3 = 30."),
                SB(2, 5, "juice", 6, "water", 15, names=("juice", "water")),
                ST(2, 3, 2, "4 : 6 is 2 groups of 2 : 3. 4 : 5 is not.")])
_cards("youdo", [ST(1, 5, 4),
                 _sup(["Make 4 groups of 2 red and 1 blue cubes.", "Count the red: 8. Count the blue: 4."], ["Ring each group of 3 beads."], "“Every group has 2 red and 1 blue.”",
                      [{"k": "counters", "n": 12, "rows": 3}]),
                 ST(3, 4, 2, "Second row: 4 × 5 = 20, so 3 × 5 = 15."),
                 SB(3, 5, "pens", 12, "pencils", 20, names=("pens", "pencils")),
                 ST(1, 4, 5, "2 : 8, 5 : 20 and 10 : 40 are 1 : 4 times 2, 5 and 10. 3 : 7 is not."),
                 SB(2, 3, None, None, "blue", 18, total=30, names=("red", "blue")),
                 SB(3, 5, None, None, "girls", 20, diff=8, names=("boys", "girls")),
                 ST(2, 3, 2, "Adding 3 to both: 5 : 6 does not make equal groups of 2 : 3.")])
_cards("exit", [ST(1, 4, 10), SB(2, 5, None, None, "cows", 10, total=35, names=("cows", "sheep"))])

L["warm4_guides"] = [
    _gd(intro="In this box we use a times fact.", steps=["8 × 7: 8 × 5 = 40.", "8 × 2 = 16.", "40 + 16 = 56."], point="7 eights is 5 eights and 2 eights.",
        ell="Frame: “8 times 7 is ___.”", tier2="Multiplication chart: row 8, column 7.", watch="Writing 54 or 58.", tools=[{"k": "multchart", "row": 8, "col": 7}],
        support=dict(concrete=["Make 8 rows of 7 counters.", "Split after 5 columns: 40 and 16."], visual=["Array 8 by 7 split at 5."], say="“5 eights and 2 eights.”",
                     tools=[{"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}])),
    _gd(intro="In this box we find a temperature below zero.", steps=["Start at 3 on the thermometer.", "Go down 3 to 0.", "Go down 2 more: −2 °C."], point="Colder means down the scale; past 0 we count below zero.",
        ell="Frame: “The new temperature is ___ °C.”", tier2="Vertical number line from −5 to 5.", watch="Writing 2 °C (forgetting the minus).",
        tools=[{"k": "numberline", "from": -5, "to": 5, "step": 1, "marks": [3, -2], "jumps": [[3, -2, "− 5"]]}],
        support=dict(concrete=["Put a counter on 3 on a floor number line.", "Step back 5: 2, 1, 0, −1, −2."], visual=["Thermometer from −5 to 5 with an arrow down 5."],
                     say="“Below zero we use a minus sign.”", tools=[{"k": "thermometer", "value": 3}, {"k": "numberline", "from": -5, "to": 5, "step": 1, "marks": [3, -2]}])),
    _gd(intro="In this box we find the third angle of a triangle.", steps=["70 + 50 = 120.", "180 − 120 = 60."], point="The 3 angles of a triangle always make 180°.",
        ell="Frame: “The third angle is ___°.”", tier2="Bar of 180 split into 70, 50 and ?.", watch="Writing 120.",
        tools=[{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [70, 50, "?"], "answer": 60}],
        support=dict(concrete=["Tear the 3 corners off a paper triangle: they make a straight line, 180°.", "70 + 50 + ? fills 180: 60."],
                     visual=["Bar of 180: 70, 50, ?."], say="“3 angles make 180°.”", tools=[{"k": "angle", "deg": 60}])),
    _gd(intro="In this box we find a fraction of an amount.", steps=["20 ÷ 4 = 5: 1 quarter.", "3 quarters: 15."], point="Find 1 quarter first, then take 3 of them.",
        ell="Frame: “1 quarter is ___, so 3 quarters is ___.”", tier2="20 counters in 4 groups.", watch="Writing 5.",
        tools=[{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}],
        support=dict(concrete=["Share 20 counters into 4 groups: 5.", "Take 3 groups: 15."], visual=["Bar of 20 in 4 parts; shade 3."], say="“4 equal groups. Take 3.”",
                     tools=[{"k": "equalgroups", "groups": 4, "each": 5, "total": 20}, {"k": "fractionbar", "den": 4, "shaded": 3}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Ratio problems are Grade 6 (6.RP.A.3)."
