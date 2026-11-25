"""Grade 5 · Use ratio language.
Sources: WRM Y6 Spring Block 1 (Ratio) Step 2 teaching slides, worksheet, TA pre-teach, true or false and its Guide D
teaching guide (Curriculum Hub). Ratio compares two amounts by multiplying, not by "how many more": “For every ___,
there are ___.” Say it both ways; ring the objects into equal "for every" groups; simplify by dividing both amounts by
a common factor; a double number line shows the ratio staying the same. No ratio symbol (:) yet (next step).
Test formats: circle 1 answer (a, b, c, d), True / False, "Explain". Pictures are our own: counters and shapes in
rows, red rings round each group, double number lines. Year build yb63."""
from defs._yb63 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, choices, TF, wq, Wm, calc, mc, tf_rows,
                        finish, groups, crow, mixed, dnl2, RED, BLU, YEL, GRN, ORANGE, PURP)

FE = lambda a, b: fr("For every {B} " + a + ", there are {B} " + b + ".")
EQG = lambda g, e, item="counters": {"k": "equalgroups", "groups": g, "each": e, "total": g * e, "item": item}
CNT = lambda n, rows=None: {"k": "counters", "n": n, **({"rows": rows} if rows else {})}

WARM4 = [
    calc("72 ÷ 8 =", "9", "Division", "fluency"),
    Wm(big("A triangle's angles add up to {B}°."), "180", "A triangle's angles add up to ___ degrees.", "Angles", "last month"),
    Wm(f'Circle a common factor of 12 and 18.{choices([4, 6, 9])}', "6", "Circle a common factor of 12 and 18: 4, 6 or 9.", "Factors", "last term"),
    calc("3.6 × 4 =", "14.4", "Decimals", "last term"),
]

L = dict(
    id="G5_Use_ratio_language", warm_h=30, check_h=46,
    tools=["counters", "equalgroups", "barmodel"],
    grade="Grade 5",
    title="Use ratio language",
    ican="I can describe a ratio with “for every ___, there are ___”.",
    ccss="6.RP.A.1",
    wrm="WRM Year 6 · Spring Block 1 · Step 2",
    prereq=[
        dict(q=big("12 is {B} times as many as 4."), a="3", slide="12 is ___ times as many as 4."),
        dict(q=wq("Count the groups.", groups([(3, BLU)], 4, r=20, per=2)), a="4", slide="How many groups of 3?"),
        dict(q=big("A common factor of 10 and 15 is {B}"), a="5", slide="A common factor of 10 and 15 is ___"),
    ],
    intro=dict(
        vocab=[("ratio", "how two amounts compare by multiplying"), ("for every", "each time we have this many"),
               ("common factor", "a number that divides both amounts")],
        svg=groups([(1, BLU), (2, ORANGE)], 3, r=22),
        rule="Count both amounts. Ring equal groups. Say “for every ___, there are ___”.",
        stem="For every ___ ___, there are ___ ___.",
    ),
    ido=[
        dict(prompt="4 apples and 2 pears. Describe them 2 ways.", svg=crow([(4, RED), (2, GRN)], r=26),
             work=FE("apples", "pears") + FE("pears", "apples"), a="For every 4 apples, there are 2 pears. For every 2 pears, there are 4 apples.",
             notes="Say the first amount first. Swap the order and the sentence changes too."),
        dict(prompt="Ring the groups. For every blue, how many orange?", svg=groups([(1, BLU), (2, ORANGE)], 4, r=26, per=2),
             work=FE("blue", "orange"), a="For every 1 blue, there are 2 orange.",
             notes="4 blue and 8 orange. Each ring has 1 blue and 2 orange, so for every 1 blue there are 2 orange."),
        dict(prompt="12 squares and 6 circles. Divide both by 6.", svg=crow([(12, PURP, "square"), (6, YEL)], r=20, per=12),
             work=FE("squares", "circles"), a="For every 2 squares, there is 1 circle.",
             notes="12 and 6 have a common factor of 6. 12 ÷ 6 = 2 and 6 ÷ 6 = 1: for every 2 squares, there is 1 circle."),
    ],
    wedo=[
        dict(prompt="Complete the sentence.", svg=groups([(2, RED), (3, BLU)], 3, r=20), work=FE("red", "blue"),
             a="For every 2 red, there are 3 blue.", notes="Each ring has 2 red and 3 blue."),
        dict(wide=True, prompt="Complete the double number line.", svg=dnl2(["0", "1", "2", "3"], ["0", "4", None, None], ("horses", "birds")),
             a="8, 12", notes="For every 1 horse there are 4 birds: 2 horses, 8 birds; 3 horses, 12 birds."),
        dict(prompt="Kamal says: “There is 1 more blue than red, so for every 1 red there is 1 more blue.” Use ratio words.",
             svg=crow([(3, RED), (6, BLU)], r=22), work=FE("red", "blue"), a="For every 1 red, there are 2 blue.",
             notes="Ratio is not “how many more”. 3 red, 6 blue: ring 1 red with 2 blue, 3 times."),
        dict(prompt="Which sentence matches? Circle 1 answer.", svg=crow([(2, GRN, "tri"), (8, ORANGE)], r=20),
             work=mc(["For every 1 triangle, there are 4 circles.", "For every 1 triangle, there are 6 circles.", "For every 4 triangles, there is 1 circle."]),
             a="a) For every 1 triangle, there are 4 circles.", notes="2 triangles and 8 circles. Divide both by 2: 1 and 4."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the sentence.", svg=groups([(1, RED), (3, YEL)], 3, r=26), work=FE("red", "yellow"), a="For every 1 red, there are 3 yellow."),
        dict(stars=1, prompt="Complete both sentences.", svg=crow([(5, BLU), (2, GRN)], r=24), work=FE("blue", "green") + FE("green", "blue"),
             a="For every 5 blue, there are 2 green. For every 2 green, there are 5 blue."),
        dict(stars=1, prompt="Ring groups of 1 star and 2 circles. Complete the sentence.", svg=mixed([(YEL, "star"), RED, RED] * 3, r=28, per=6),
             work=FE("star", "circles"), a="For every 1 star, there are 2 circles."),
        dict(stars=2, prompt="10 purple bears and 5 green bears. Complete the sentence.", svg=crow([(10, PURP), (5, GRN)], r=18, per=10),
             work=FE("purple", "green"), a="For every 2 purple, there is 1 green."),
        dict(stars=2, wide=True, prompt="Complete the double number line.", svg=dnl2(["0", "1", "2", "3", "4"], ["0", "3", None, None, None], ("red", "green")),
             a="6, 9, 12"),
        dict(stars=2, prompt="Tiny says: “For every 1 green, there are 2 purple.” There are 12 purple and 6 green. Circle True or False.", work=TF,
             a="True. 12 ÷ 6 = 2 and 6 ÷ 6 = 1."),
        dict(stars=3, wide=True, work=True, multistep=True,
             prompt="For every 1 red cube, there are 3 green cubes. There are 12 green cubes. How many red cubes are there?",
             a="12 ÷ 3 = 4 groups, so 4 red cubes."),
        dict(stars=3, wide=True, work=True, multistep=True,
             prompt="A class has 18 boys and 12 girls. 1. Divide both by a common factor. 2. Write the simplest “for every” sentence.",
             a="Divide by 6: for every 3 boys, there are 2 girls."),
    ],
    exit=[
        dict(wide=True, prompt="6 red and 3 yellow. Write the simplest sentence.", svg=crow([(6, RED), (3, YEL)], r=24), work=FE("red", "yellow"),
             a="For every 2 red, there is 1 yellow."),
        dict(wide=True, prompt="For every red cube, there are 3 green cubes. There are 12 green cubes. How many red cubes?",
             work=fr("There are {B} red cubes."), a="4"),
    ],
)
L["student_intro"] = "In this lesson we will compare two amounts with ratio words: “for every ___, there are ___”."
finish_warm(L, WARM4, "Multiplication chart for box 1; a triangle picture for box 2; factor lists for box 3; column method on grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 1 · Step 2 · Use ratio language"
L["guide_url"] = "https://drive.google.com/file/d/1TyAfZjcG0JRGzs5jabkIa0Jg83vI4O_I/view"
L["guide"] = guide(
    one="Ratio describes how two amounts compare by multiplying, spoken as: “For every ___ [A], there are ___ [B].”",
    dnm="group the objects, do not count the difference. “1 more blue” is not a ratio; “for every 1 red, there are 2 blue” is.",
    model="Objects ringed into equal “for every” groups; a double number line; divide both by a common factor to simplify.",
    avoid="The ratio symbol (:): stay in words this lesson. Additive comparison (“how many more”).",
    strands=["division (fluency)", "decimals (last week)", "angles (last month)", "factors (last term)"],
    checks=["12 is 3 times as many as 4.", "4 groups of 3.", "A common factor of 10 and 15 is 5."],
    gate="if students compare by “one more / one less”, stop: show a ringed set and insist on “For every ___, there are ___”.",
    vocab=[("ratio", "how two amounts compare by multiplying"), ("for every", "each time we have this many"),
           ("common factor", "a number that divides both amounts")],
    words=["“How can you describe the number of A and the number of B?”", "“For every ___, how many ___ are there?”",
           "“How can you ring the counters to make the ratio simpler?”", "“What common factor can you divide both by?”"],
    routine="Count both amounts, ring equal groups, say “for every”, simplify by a common factor, say it the other way.",
    route=["4 apples, 2 pears: say the sentence.", "Say it the other way round.", "Ring 1 blue + 2 orange groups.",
           "Divide both by a common factor (12 and 6 by 6).", "Double number line: the ratio stays the same."],
    ido_watch=["<b>“1 more blue”:</b> “For every red, how MANY blue? Ring them.”", "<b>Swaps the order:</b> “Read the first word first.”"],
    talk="Partner A rings the groups; partner B says the “for every” sentence. Swap and say it the other way.",
    wedo_watch=["<b>Leaves 12 and 6:</b> “Divide both by 6.”", "<b>Rings that do not match:</b> “Every ring has the same: check none are left.”"],
    stuck="Give real counters; build 1 blue + 2 orange, then copy the group again and again.",
    indep="Check every student's first ★ problem within 2 minutes. Counters on the tables.",
    skip="Protect: the “for every” sentence both ways. Leave the double number line and ★★★ until the sentence is secure.",
    exits=["6 red, 3 yellow: for every 2 red, there is 1 yellow: states and simplifies.", "12 green, so 4 red: scales a ratio."],
    show="Show 10 purple and 5 green bears. “Tiny says: for every green, there are 2 purple. Agree? Ring to prove it.” (Correct.)",
    stems="“For every ___, there are ___.” “I divided both by ___ to keep the ratio the same.”",
    support="Two-color counters, cubes, rings or hoops, multiplication chart, mini whiteboards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: ratio, for every, common factor.",
                      point="A ratio keeps two amounts linked by multiplying: every ring has the same mix, so 4 blue and 8 orange is the same as 1 blue and 2 orange.",
                      ell="Ring 1 blue + 2 orange with a finger: “for every 1 blue, 2 orange”. Students echo.",
                      student="“For every 1 blue, there are 2 orange.” Choral, partner, alone.",
                      tier2="Real counters in cups: 1 blue and 2 orange in each cup.",
                      watch="Students who say “1 more”. Response: “How many times? Ring the groups.”")

attach(L, {
    "prereq": [
        N("In this problem we compare by multiplying.", "4 × 3 = 12, so 12 is 3 times as many as 4.", ["Count in 4s to 12.", "3 jumps.", "Write 3."],
          "Frame: “12 is 3 times as many as 4.”", "Bar model: 3 bars of 4.", "Writing 8. Response: “Times, not more.”", tools=[{"k": "barmodel", "mode": "compare", "bars": [{"label": "A", "value": 12}, {"label": "B", "value": 4}], "diff": "?"}]),
        N("In this problem we count groups.", "Each ring has 3; there are 4 rings.", ["Touch each ring.", "Count: 4.", "Write 4."],
          "Frame: “4 groups of 3.”", "Counters in cups.", "Writing 12. Response: “How many rings?”", tools=[EQG(4, 3)]),
        N("In this problem we find a common factor.", "5 divides 10 and 15 exactly.", ["Factors of 10: 1, 2, 5, 10.", "Factors of 15: 1, 3, 5, 15.", "Both: 5."],
          "Frame: “5 is a common factor.”", "Multiplication chart.", "Writing 2. Response: “Does 2 divide 15?”",
          stuck="Gate: if students compare by “more”, practice “times as many” first.", tools=[{"k": "multchart", "col": 5}]),
    ],
    "ido": [
        N("In this problem we say a ratio 2 ways.", "The ratio links the two amounts; the word order tells which amount comes first.",
          ["Count apples: 4.", "Count pears: 2.", "Say: for every 4 apples, there are 2 pears.", "Swap: for every 2 pears, there are 4 apples."],
          "Point to the apples, then the pears; students echo.", "Real fruit or counters.", "Swapping numbers but not words. Response: “Which word is first?”",
          say="“How can you describe the apples and the pears?”", student="“For every 4 apples, there are 2 pears.”", tools=[CNT(6)]),
        N("In this problem we ring groups.", "Every ring has 1 blue and 2 orange, so the whole set keeps that ratio.",
          ["Ring 1 blue and 2 orange.", "Do it again until none are left.", "Say: for every 1 blue, there are 2 orange."], "Trace a ring in the air; chorus.", "Counters in cups.",
          "“There are 4 more orange.” Response: “How MANY orange for each blue?”", tools=[EQG(4, 3)]),
        N("In this problem we simplify.", "12 and 6 share the factor 6, so ring 6 groups of 2 squares and 1 circle: for every 2 squares, there is 1 circle.",
          ["Find a common factor: 6.", "12 ÷ 6 = 2.", "6 ÷ 6 = 1.", "Say the sentence."], "Frame: “I divided both by 6.”", "Make 6 groups with real shapes.",
          "Dividing only one number. Response: “Divide BOTH.”", tools=[EQG(6, 3)]),
    ],
    "wedo": [
        N("In this problem we read the rings.", "Each ring: 2 red, 3 blue.", ["Look in 1 ring.", "Count red: 2.", "Count blue: 3."],
          "Partner A points; B says the sentence.", "Cover all rings but one.", "Writing 6 and 9. Response: “Look in 1 ring.”", tools=[EQG(3, 5)]),
        N("In this problem we use a double number line.", "1 horse : 4 birds; each step adds 1 horse and 4 birds: 8, 12.", ["Top: 1, 2, 3 horses.", "Bottom: count in 4s.", "Write 8 and 12."],
          "Frame: “For every 1 horse, there are 4 birds.”", "Ring 1 horse + 4 birds 3 times.", "Writing 5, 6 (adding 1). Response: “Add 4 each step.”",
          tools=[{"k": "ruletable", "rule": "× 4", "inputs": [1, 2, 3], "outputs": ["?", "?", "?"]}]),
        N("In this problem we fix an additive idea.", "Kamal compares by “more”. Ratio rings 1 red with 2 blue, 3 times.", ["Count: 3 red, 6 blue.", "Ring 1 red + 2 blue.", "For every 1 red, there are 2 blue."],
          "Frame: “Ratio is how many times, not how many more.”", "Real counters.", "“1 more blue”. Response: “For each red, how many blue?”", tools=[EQG(3, 3)]),
        N("In this problem we circle 1 answer.", "2 triangles, 8 circles; divide both by 2: 1 and 4.", ["Count both.", "Divide by 2.", "Circle a)."],
          "Read each choice aloud.", "Ring 1 triangle with 4 circles.", "Choosing b) (8 − 2). Response: “Times, not more.”", tools=[EQG(2, 5)]),
    ],
    "youdo": [
        N("In this problem we read the rings.", "Each ring: 1 red, 3 yellow.", ["1. Look in 1 ring.", "2. Count each color.", "3. Write the sentence."],
          "Frame: “For every 1 red, there are 3 yellow.”", "Cover the other rings.", "Writing 3 and 9. Response: “Look in 1 ring.”", tell="“Look inside one ring.”", tools=[EQG(3, 4)]),
        N("In this problem we say it both ways.", "5 blue, 2 green; the order of words changes the order of numbers.", ["1. Count blue: 5.", "2. Count green: 2.", "3. Write both ways."],
          "Frame: “For every 2 green, there are 5 blue.”", "Point first, then write.", "Same numbers both times. Response: “Which word comes first?”", tell="“Swap the words and the numbers.”", tools=[CNT(7)]),
        N("In this problem we ring groups.", "Ring 1 star with 2 circles, 3 times.", ["1. Ring 1 star and 2 circles.", "2. Repeat.", "3. Write the sentence."],
          "Frame: “For every 1 star, there are 2 circles.”", "Real objects.", "Writing 3 and 6. Response: “Look in 1 ring.”", tell="“Every ring must match.”", tools=[EQG(3, 3)]),
        N("In this problem we simplify.", "★★ 10 and 5: divide both by 5: 2 and 1.", ["1. Common factor: 5.", "2. 10 ÷ 5 = 2.", "3. 5 ÷ 5 = 1."],
          "Frame: “For every 2 purple, there is 1 green.”", "Ring 2 purple + 1 green.", "Writing 10 and 5. Response: “Make it simpler.”", tell="“Divide both by the same number.”", tools=[EQG(5, 3)]),
        N("In this problem we use a double number line.", "★★ Count in 3s: 6, 9, 12.", ["1. 1 red : 3 green.", "2. Add 3 each step.", "3. Write 6, 9, 12."],
          "Frame: “For every 1 red, there are 3 green.”", "Rule table × 3.", "Writing 4, 5, 6. Response: “Add 3 each time.”", tell="“Same jump each time.”",
          tools=[{"k": "ruletable", "rule": "× 3", "inputs": [1, 2, 3, 4], "outputs": ["?", "?", "?", "?"]}]),
        N("In this problem we check Tiny.", "★★ 12 and 6 divide by 6: 2 purple, 1 green. Tiny is right.", ["1. Divide both by 6.", "2. 2 purple, 1 green.", "3. Circle True."],
          "Frame: “Tiny is right because ___.”", "Ring the groups.", "Circling False. Response: “Divide both by 6.”", tell="“Check by ringing groups.”", tools=[EQG(6, 3)]),
        N("In this problem we scale a ratio.", "★★★ Each group has 3 green; 12 green make 4 groups, so 4 red.", ["1. 12 ÷ 3 = 4 groups.", "2. 1 red in each group.", "3. 4 red."],
          "Frame: “There are 4 groups, so 4 red.”", "Draw the groups on the grid.", "Writing 36 or 9. Response: “How many groups of 3?”", tell="“Draw the groups.”",
          reveals="Scales a ratio. Skip if overloaded.", tools=[EQG(4, 4)]),
        N("In this problem we simplify with a common factor.", "★★★ 18 and 12 share 6: 3 boys, 2 girls.", ["1. Common factors: 2, 3, 6.", "2. Use 6.", "3. 18 ÷ 6 = 3, 12 ÷ 6 = 2.", "4. Write the sentence."],
          "Frame: “For every 3 boys, there are 2 girls.”", "Multiplication chart.", "Dividing by 2 only (9 and 6). Response: “Can you divide again?”", tell="“Use the greatest common factor.”",
          reveals="Simplifies fully. Skip if overloaded.", tools=[{"k": "multchart", "col": 6}]),
    ],
    "exit": [
        N("In this problem we state and simplify.", "6 and 3 divide by 3: 2 red, 1 yellow.", ["Divide both by 3.", "Write the sentence."], "Read the problem aloud.", "Allow counters.",
          "Writing 6 and 3. Note it for tomorrow.", reveals="For every 2 red, 1 yellow. States and simplifies."),
        N("In this problem we scale.", "12 ÷ 3 = 4 groups, so 4 red.", ["Groups of 3 green.", "1 red each."], "Read the problem aloud.", "Allow counters.",
          "Writing 36. Note it for tomorrow.", reveals="4. Scales a ratio."),
    ],
})
finish(L)
