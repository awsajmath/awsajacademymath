"""Grade 5 · Recipes.
Sources: WRM Y6 Spring Block 1 (Ratio) Step 10 teaching slides, worksheet, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). A recipe is scaled up or down by multiplying or dividing EVERY ingredient by the same number: the
ratio table with the same arrow on both sides records it. When the target is not a multiple (serve 10 from a recipe for
4) we find known amounts (8 and 2) and add; to find the greatest number we can make, we see how many times the recipe
fits into what we have. Foods fit a school in Qatar (rice, hummus, date cookies, pancakes). Pictures are our own: recipe
cards and ratio tables. Test formats practiced: multiple choice, "circle all that apply", True / False with "Explain",
multi-step problems with their own working grid. Year build yb67."""
from defs._yb67 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, rtab, recipe)

RT = lambda rule, ins: {"k": "ruletable", "rule": rule, "inputs": ins}
MC = lambda col: {"k": "multchart", "col": col, "upTo": 12}
EQ = lambda groups, each, total="?": {"k": "barmodel", "mode": "equal", "groups": groups, "each": each, "total": total}

WARM4 = [
    calc("9 × 6 =", "54", "Multiplication facts", "fluency"),
    Wm(wq("Red : blue = 2 : 3. There are 10 red counters.") + fr("{B} blue counters"), "15",
       "Red : blue = 2 : 3. There are 10 red. How many blue?", "Ratio", "last week"),
    Wm(wq("Complete.") + fr("2.5 kg = {B} g"), "2,500", "2.5 kg = ___ g", "Convert units", "last month"),
    calc("1/2 of 30 =", "15", "Fractions of amounts", "last term"),
]

PANCAKE = recipe("Pancakes for 4 people", ["200 g flour", "2 eggs", "300 mL milk"])

L = dict(
    id="G5_Recipes", warm_h=30, check_h=46,
    tools=["ruletable", "barmodel", "multchart", "grid"],
    grade="Grade 5",
    title="Recipes",
    ican="I can scale a recipe. I multiply or divide every ingredient by the same number.",
    ccss="6.RP.A.3",
    wrm="WRM Year 6 · Spring Block 1 · Step 10",
    prereq=[
        dict(q=wq("Complete the table.", rtab(["lemons", "apples"], [[4, 1], [12, None]], arrows=[(0, 1, "× 3")])), a="3",
             slide="4 lemons for every 1 apple. 12 lemons: how many apples?"),
        dict(q=wq("3 cakes need 6 eggs.") + fr("1 cake needs {B} eggs."), a="2", slide="3 cakes need 6 eggs. How many eggs for 1 cake?"),
        dict(q=wq("Double 150 g.") + big("{B} g"), a="300 g", slide="Double 150 g."),
    ],
    intro=dict(
        vocab=[("recipe", "a list of what we need to make a food"), ("ingredient", "1 thing in a recipe: flour, eggs, milk"),
               ("scale", "multiply or divide every amount by the same number")],
        svg=PANCAKE,
        rule="To scale a recipe, multiply or divide EVERY ingredient by the same number. Never add.",
        stem="The recipe makes ___. To make ___, I multiply each ingredient by ___.",
    ),
    ido=[
        dict(prompt="Soup for 4 people uses 2 onions and 600 mL water. Find the amounts for 8 people.",
             svg=rtab(["people", "onions", "water (mL)"], [[4, 2, 600], [8, None, None]], arrows=[(0, 1, "× 2")], cw=150, both=False),
             a="4 onions; 1,200 mL water",
             notes="4 people to 8 people is × 2. Every ingredient × 2: 2 × 2 = 4 onions, 600 × 2 = 1,200 mL water."),
        dict(prompt="4 carrots feed 2 people. Find the carrots for 1 person. Then for 6 people.",
             svg=rtab(["people", "carrots"], [[2, 4], [1, None], [6, None]], arrows=[(0, 1, "÷ 2"), (0, 2, "× 3")]),
             a="2 carrots; 12 carrots", notes="2 to 1 is ÷ 2: 4 ÷ 2 = 2 carrots. 2 to 6 is × 3: 4 × 3 = 12 carrots."),
        dict(prompt="Pancakes for 4 people use 200 g flour. Find the flour for 10 people.",
             svg=rtab(["people", "flour (g)"], [[4, 200], [8, None], [2, None], [10, None]], arrows=[(0, 1, "× 2"), (0, 2, "÷ 2")]),
             a="400 g; 100 g; 500 g", multistep=True,
             notes="10 is not 4 × a whole number. 10 = 8 + 2. For 8: × 2 = 400 g. For 2: ÷ 2 = 100 g. 400 + 100 = 500 g."),
    ],
    wedo=[
        dict(prompt="Rice for 2 people uses 150 g rice and 300 mL water. Find the amounts for 6 people.",
             svg=rtab(["people", "rice (g)", "water (mL)"], [[2, 150, 300], [6, None, None]], arrows=[(0, 1, "× 3")], cw=150, both=False),
             a="450 g rice; 900 mL water"),
        dict(prompt="Date cookies for 12 people use 300 g flour. Find the flour for 6 people.",
             svg=rtab(["people", "flour (g)"], [[12, 300], [6, None]], arrows=[(0, 1, "?")]), a="÷ 2; 150 g"),
        dict(prompt="Ali makes the pancakes for 8 people. Ali says: “I need 4 eggs and 300 mL milk.” Circle True or False. Explain.",
             svg=PANCAKE, work=TF + fr("Milk: 300 × 2 = {B} mL"), a="600 · False: every ingredient is doubled, 4 eggs AND 600 mL milk"),
        dict(prompt="A salad for 3 people uses 6 tomatoes. How many tomatoes for 9 people? Circle it.", work=mc(["12", "18", "9", "15"]),
             a="b) 18 (× 3)"),
    ],
    youdo=[
        dict(stars=1, prompt="Hummus for 2 people uses 100 g chickpeas. Find the chickpeas for 4 people.",
             svg=rtab(["people", "chickpeas (g)"], [[2, 100], [4, None]], arrows=[(0, 1, "× 2")], cw=170), a="200 g"),
        dict(stars=1, prompt="Complete the table for 8 people.",
             svg=rtab(["people", "flour (g)", "eggs"], [[4, 200, 2], [8, None, None]], arrows=[(0, 1, "× 2")], cw=150, both=False), a="400 g; 4 eggs"),
        dict(stars=1, prompt="Halve the pancake recipe. Find the amounts for 2 people.", svg=PANCAKE,
             work=frs("{B} g flour", "{B} egg", "{B} mL milk"), a="100 g; 1 egg; 150 mL"),
        dict(stars=2, prompt="Tea for 4 cups uses 8 g tea and 400 mL milk. Find the amounts for 12 cups.",
             svg=rtab(["cups", "tea (g)", "milk (mL)"], [[4, 8, 400], [12, None, None]], arrows=[(0, 1, "?")], cw=150, both=False),
             a="× 3; 24 g tea; 1,200 mL milk"),
        dict(stars=2, prompt="A recipe for 3 people uses 2 eggs and 150 g flour. Circle all the amounts for 6 people.",
             work=choices(["4 eggs", "300 g flour", "5 eggs", "150 g flour"]), a="4 eggs and 300 g flour"),
        dict(stars=2, prompt="Biscuits for 4 people use 120 g butter. Find the butter for 6 people.",
             svg=rtab(["people", "butter (g)"], [[4, 120], [2, None], [6, None]], arrows=[(0, 1, "÷ 2")]), a="60 g; 180 g (120 + 60)",
             multistep=True),
        dict(stars=3, prompt="4 cakes use 50 g sugar. Sara has 200 g sugar. Find the greatest number of cakes she can make.",
             work=fr("{B} cakes"), a="16 (200 ÷ 50 = 4; 4 × 4 = 16)", multistep=True),
        dict(stars=3, prompt="8 waffles use 140 g flour, 4 eggs and 200 mL milk. Mo has 100 g flour, 2 eggs and 70 mL milk. "
                             "Mo says: “I can make 4 waffles.” Circle True or False. Explain.",
             work=TF + fr("4 waffles need {B} mL milk."), a="False. 4 waffles need 100 mL milk. Mo has only 70 mL."),
    ],
    exit=[
        dict(wide=True, prompt="Flapjacks for 10 use 200 g butter and 360 g oats. Find the amounts for 5 flapjacks.",
             work=frs("{B} g butter", "{B} g oats"), a="100 g; 180 g"),
        dict(wide=True, prompt="6 biscuits use 60 g chocolate chips. Amir has 240 g. Find the greatest number of biscuits.",
             work=fr("{B} biscuits"), a="24 (240 ÷ 60 = 4; 6 × 4 = 24)", multistep=True),
    ],
)
L["student_intro"] = "In this lesson we will scale recipes. We multiply or divide every ingredient by the same number."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, counters in 2 colors for box 2, a place value chart for box 3 and a 2-part bar for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 1 · Step 10 · Recipes"
L["guide_url"] = "https://drive.google.com/file/d/14AdC7NW0YmX05m7_-9ipBgrg1GkvpFUO/view"
L["guide"] = guide(
    one="A recipe is scaled up or down by multiplying or dividing every ingredient by the same number: “The recipe makes ___. To make ___, I multiply (divide) each ingredient by ___.”",
    dnm="scale EVERY ingredient by the SAME number, never add a fixed amount. If the target is not a multiple, add known amounts (10 = 8 + 2).",
    model="A ratio table: the people (or amount made) in the first column, one column per ingredient, the same × or ÷ arrow on both sides.",
    avoid="Guessing “× 2 and a bit”; scaling one ingredient only; fractions of an egg (keep whole amounts).",
    strands=["multiplication facts (fluency)", "ratio (last week)", "convert units (last month)", "fractions of amounts (last term)"],
    checks=["4 : 1, so 12 : 3.", "1 cake needs 2 eggs.", "Double 150 g is 300 g."],
    gate="if the ratio table or “find 1 first” is not secure, stay with it: 3 cakes need 6 eggs, so 1 cake needs 2. Then scale.",
    vocab=[("recipe", "a list of what we need to make a food"), ("ingredient", "1 thing in a recipe: flour, eggs, milk"),
           ("scale", "multiply or divide every amount by the same number")],
    words=["“How many does the recipe make? How many do we need?”", "“What do we multiply (or divide) by to get there?”",
           "“10 is not a multiple of 4. Which amounts can we add?”", "“Did you scale every ingredient?”"],
    routine="Read what the recipe makes. Find the scale (target ÷ recipe). Write the arrow. Scale every ingredient. Check each line.",
    route=["Read the recipe: how many does it make?", "Double: × 2 on every line (soup for 8).", "Divide and multiply in a table (carrots for 1, then 6).",
           "Not a multiple: 10 = 8 + 2, add the amounts.", "Greatest number: how many times does the recipe fit?"],
    ido_watch=["<b>Adds 4 (water 604 mL):</b> “4 to 8 is × 2. Do × 2 to the water too.”", "<b>Scales only the onions:</b> “Same number on every ingredient.”"],
    talk="Partner A says the scale (“× 3”). Partner B scales each ingredient aloud. Swap for the next line.",
    wedo_watch=["<b>Agrees with Ali:</b> “Did the milk get × 2 too?”", "<b>Circles 12 (6 + 6):</b> “3 to 9 is × 3. 6 × 3?”"],
    stuck="Find the amount for 1 person first, then multiply. Use a bar model: 1 part = 1 person.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Multi-step problems have a grid to work on.",
    skip="Protect: × 2 and ÷ 2 on every ingredient (★ 1 to 3). Leave the greatest number (★★★ 7) and the waffles (★★★ 8) until scaling is secure.",
    exits=["100 g butter, 180 g oats (÷ 2).", "24 biscuits (240 ÷ 60 = 4; 6 × 4)."],
    show="Show the waffles. “Mo says he can make 4 waffles. True or false? How do you know?” False: 4 waffles need 100 mL milk.",
    stems="“The recipe makes ___.” “I multiply each ingredient by ___.” “For 10, I add the amounts for 8 and 2.” “1 portion needs ___.”",
    support="Ratio table strips, recipe cards, a multiplication chart, a bar model.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: recipe, ingredient and scale.",
                      point="The recipe makes pancakes for 4. For 8 people we need 2 times as much of EVERY ingredient, so the pancakes taste the same: 400 g flour, 4 eggs, 600 mL milk.",
                      ell="Point to each line: “ingredient”. Say “× 2” and point to each line again. Students echo “× 2”.",
                      student="“The recipe makes 4. To make 8, I multiply each ingredient by 2.” Choral, partner, alone.",
                      tier2="Scale 1 ingredient first with cubes (2 eggs, then 2 groups of 2), then the next line.",
                      watch="Students who add 4 to each amount. Response: “4 people to 8 people is × 2. Do × 2 on every line.”")

attach(L, {
    "prereq": [
        N("In this problem we complete a ratio table.", "4 to 12 is × 3, so 1 × 3 = 3 apples.", ["Read the arrow: × 3.", "1 × 3 = 3."],
          "Frame: “4 × 3 = 12, so 1 × 3 = ___.”", "Counters: 4 lemons and 1 apple, 3 times.", "Writing 9 (12 − 3). Response: “The arrow says × 3.”",
          tools=[RT("× 3", [4, 1])]),
        N("In this problem we find 1.", "3 cakes need 6 eggs, so 1 cake needs 6 ÷ 3 = 2.", ["6 ÷ 3 = 2."], "Frame: “1 cake needs ___ eggs.”",
          "Share 6 counters into 3 groups.", "Writing 3. Response: “Share 6 eggs into 3 cakes.”", tools=[EQ(3, "?", 6)]),
        N("In this problem we double.", "Double is × 2: 150 × 2 = 300 g.", ["150 + 150 = 300."], "Frame: “Double 150 is ___.”",
          "Base ten: 1 hundred 5 tens, twice.", "Writing 152. Response: “Double means × 2.”"),
    ],
    "ido": [
        N("In this problem we double a recipe.", "4 people to 8 people is × 2. Every ingredient × 2, so each person still gets the same amount.",
          ["Find the scale: × 2.", "Onions: 2 × 2 = 4.", "Water: 600 × 2 = 1,200 mL."], "Frame: “I multiply each ingredient by 2.”",
          "Point to each line as you scale it.", "Writing 604 mL (added 4). Response: “Same × on every ingredient.”",
          say="“How many does it make? How many do we need?”", tools=[RT("× 2", [2, 600])]),
        N("In this problem we divide, then multiply.", "2 people to 1 person is ÷ 2: 2 carrots. 2 to 6 is × 3: 12 carrots.",
          ["2 to 1 is ÷ 2: 4 ÷ 2 = 2.", "2 to 6 is × 3: 4 × 3 = 12."], "Frame: “1 person needs ___, so 6 people need ___.”",
          "Draw 2 plates with 4 carrots, then share.", "Writing 7 (4 + 3). Response: “2 to 6 is × 3.”", tools=[RT("× 2", [1, 6])]),
        N("In this problem the target is not a multiple.", "10 = 8 + 2. 8 people: × 2 = 400 g. 2 people: ÷ 2 = 100 g. 10 people: 500 g.",
          ["10 = 8 + 2.", "400 g and 100 g.", "400 + 100 = 500 g."], "Frame: “For 10, I add the amounts for 8 and 2.”",
          "Bar model: 10 people as 8 and 2.", "Writing 206 (200 + 6). Response: “Which amounts can we add to make 10?”",
          tools=[EQ(10, 50, "?")]),
    ],
    "wedo": [
        N("In this problem we multiply by 3.", "2 to 6 is × 3: 150 × 3 = 450 g rice, 300 × 3 = 900 mL water.", ["Scale: × 3.", "450 g and 900 mL."],
          "Frame: “I multiply each ingredient by 3.”", "Count in 150s 3 times.", "Writing 154 g (added 4). Response: “2 to 6 is × 3.”",
          tools=[RT("× 3", [150, 300])]),
        N("In this problem we divide.", "12 people to 6 people is ÷ 2: 300 ÷ 2 = 150 g.", ["Write ÷ 2 in the box.", "300 ÷ 2 = 150."],
          "Frame: “12 ÷ 2 = 6, so 300 ÷ 2 = ___.”", "Half of 300: 150.", "Writing 294 (300 − 6). Response: “12 to 6: ÷ 2.”"),
        N("In this problem we check Ali's amounts.", "8 people is × 2. Eggs: 4, and milk must be × 2 too: 600 mL. Ali scaled 1 ingredient only.",
          ["Scale: × 2.", "Milk: 300 × 2 = 600.", "Circle False."], "Frame: “Every ingredient is × 2.”",
          "Tick each line as you scale it.", "Circling True. Response: “Did the milk change?”"),
        N("In this problem we choose the amount.", "3 to 9 is × 3: 6 × 3 = 18 tomatoes.", ["3 × 3 = 9.", "6 × 3 = 18.", "Circle b)."],
          "Frame: “3 to 9 is × 3.”", "Multiplication chart: the 6 column.", "Circling a) 12 (added 6). Response: “Is 3 to 9 + 6 or × 3?”"),
    ],
    "youdo": [
        N("In this problem we double.", "2 to 4 people is × 2: 100 × 2 = 200 g.", ["1. Read the arrow: × 2.", "2. 100 × 2 = 200.", "3. Write g."],
          "Frame: “I multiply by 2.”", "Count in 100s.", "Writing 102. Response: “× 2, not + 2.”", tell="“Use the arrow on both sides.”",
          tools=[RT("× 2", [100])]),
        N("In this problem we complete a table.", "4 to 8 is × 2: flour 400 g, eggs 4.", ["1. × 2.", "2. 200 × 2 = 400.", "3. 2 × 2 = 4."],
          "Frame: “Every ingredient × 2.”", "Tick each column.", "Scaling only the flour. Response: “Scale the eggs too.”",
          tell="“Fill every box in the row.”", tools=[RT("× 2", [200, 2])]),
        N("In this problem we halve a recipe.", "4 to 2 people is ÷ 2: 100 g flour, 1 egg, 150 mL milk.", ["1. ÷ 2.", "2. Halve each line.", "3. Write each amount."],
          "Frame: “I divide each ingredient by 2.”", "Half of 300: 150.", "Writing 198 g (200 − 2). Response: “Halve means ÷ 2.”",
          tell="“Halve every line.”", tools=[RT("÷ 2", [200, 2, 300])]),
        N("In this problem we find the scale first.", "4 cups to 12 cups is × 3: 24 g tea and 1,200 mL milk.", ["1. 4 × 3 = 12, so write × 3.", "2. 8 × 3 = 24.", "3. 400 × 3 = 1,200."],
          "Frame: “4 to 12 is × ___.”", "Count in 4s to 12: 3 jumps.", "Writing 16 g (8 + 8). Response: “4 to 12 is × 3.”",
          tell="“Find the arrow first.”", tools=[RT("× 3", [8, 400])]),
        N("In this problem we circle all the right amounts.", "3 to 6 is × 2: 4 eggs and 300 g flour.", ["1. Scale: × 2.", "2. 2 × 2 = 4 eggs.", "3. 150 × 2 = 300 g."],
          "Frame: “3 to 6 is × 2.”", "Check each choice with × 2.", "Circling only 1. Response: “There are 2 to circle.”",
          tell="“Check every choice.”"),
        N("In this problem the target is not a multiple.", "4 people: 120 g. 2 people: ÷ 2 = 60 g. 6 = 4 + 2: 120 + 60 = 180 g.",
          ["1. 2 people: 120 ÷ 2 = 60.", "2. 6 = 4 + 2.", "3. 120 + 60 = 180 g."], "Frame: “For 6, I add the amounts for 4 and 2.”",
          "Bar: 6 people as 4 and 2.", "Writing 122 g (120 + 2). Response: “Which amounts make 6 people?”",
          tell="“Find 2 people first. Then add.”", tools=[EQ(6, 30, "?")]),
        N("In this problem we find the greatest number.", "200 g is 4 lots of 50 g. Each lot makes 4 cakes: 4 × 4 = 16 cakes.",
          ["1. 200 ÷ 50 = 4.", "2. The recipe fits 4 times.", "3. 4 × 4 = 16 cakes."], "Frame: “The recipe fits ___ times.”",
          "Bar: 200 g in 4 parts of 50 g.", "Writing 4 (stops at 200 ÷ 50). Response: “Each lot makes 4 cakes.”",
          tell="“How many times does the recipe fit?”", tools=[EQ(4, 50, 200)], reveals="Uses a unit to find the greatest number."),
        N("In this problem we check Mo's claim.", "4 waffles is ÷ 2: 70 g flour, 2 eggs, 100 mL milk. Mo has only 70 mL milk.",
          ["1. 8 to 4 is ÷ 2.", "2. Milk: 200 ÷ 2 = 100 mL.", "3. Mo has 70 mL: not enough."], "Frame: “4 waffles need 100 mL milk.”",
          "Halve each line and compare.", "Circling True (checked eggs only). Response: “Check every ingredient.”",
          tell="“Check every ingredient.”", reveals="Checks every ingredient."),
    ],
    "exit": [
        N("In this problem we halve a recipe.", "10 to 5 is ÷ 2: 100 g butter and 180 g oats.", ["200 ÷ 2 = 100.", "360 ÷ 2 = 180."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 195 g (200 − 5). Note it.", reveals="Scales every ingredient."),
        N("In this problem we find the greatest number.", "240 ÷ 60 = 4 lots. 6 × 4 = 24 biscuits.", ["240 ÷ 60 = 4.", "6 × 4 = 24."],
          "Read the question aloud.", "Read aloud.", "Writing 4. Note it.", reveals="Uses a unit to find the greatest number."),
    ],
})
