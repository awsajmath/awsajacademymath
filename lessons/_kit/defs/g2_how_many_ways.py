"""G2 · How many ways?
Sources: WRM Y3 Spring Block 1 (Multiplication and division B) Step 11 teaching slides and its Guide D teaching guide
(Curriculum Hub). Combining two groups (one from each group): list the combinations in a systematic table, then see
that the number of rows is a × b. Pictures are our own plain drawings (defs/_yb12.py): hats, scarves, shirts, shorts,
fruit and drinks in plain colors, and a two-column table."""
import svg
from lessons import BOX, choices, coins_svg, _gd
from defs._yb12 import things, groups2, ctable, polygon, frame, row, col

MUL = frame(f'{BOX} × {BOX} = {BOX}')

L = dict(
    id="G2_How_many_ways", warm_h=30, check_h=48,
    tools=["array", "equalgroups", "multchart", "counters"],
    grade="Grade 2",
    title="How many ways?",
    ican="I can find all the ways to pick 1 from each group.",
    ccss="3.OA.A.3",
    wrm="WRM Year 3 · Spring Block 1 · Step 11",
    warm_domains=["Add and subtract", "Money", "Time", "Shapes"],
    warm=[
        dict(low=dict(q='<p class="big">34 + 25 =</p>', a="59", slide="34 + 25 = ___"),
             high=dict(q='<p class="big">34 + 25 =</p>', a="59", slide="34 + 25 = ___")),
        dict(low=dict(q=f'Count the money.{coins_svg([10, 10, 5, 1], grade="Grade 2")}', a="26 dirhams", slide="Count the money."),
             high=dict(q=f'Count the money.{coins_svg([10, 10, 5, 1], grade="Grade 2")}', a="26 dirhams", slide="Count the money.")),
        dict(low=dict(q=f'Write the time.{svg.clock(7, 30)}', a="7:30", slide="Write the time."),
             high=dict(q=f'Write the time.{svg.clock(7, 30)}', a="7:30", slide="Write the time.")),
        dict(low=dict(q=f'Count the sides.{polygon(5)}', a="5", slide="Count the sides."),
             high=dict(q=f'Count the sides.{polygon(5)}', a="5", slide="Count the sides.")),
    ],
    prereq=[
        dict(q=f'<p class="big">2 + 2 + 2 = {BOX}</p>', a="6", slide="2 + 2 + 2 = ___"),
        dict(q=f'<p class="big">3 × 2 = {BOX}</p>', a="6", slide="3 × 2 = ___"),
        dict(q=f'<p class="big">4, 8, 12, {BOX}</p>', a="16", slide="Count in 4s: 4, 8, 12, ___"),
    ],
    intro=dict(
        vocab=[("combination", "1 from each group, put together"), ("systematic", "in order, so we miss none"),
               ("table", "rows and columns to list the ways")],
        svg=groups2("hat", ["red", "blue", "green"], "scarf", ["red", "blue"], s=64),
        rule="Keep 1 item the same. Change the other item. Then the next one. For every hat there are 2 scarves: 3 × 2 = 6 ways.",
        stem="For every ___, there are ___. There are ___ × ___ = ___ combinations altogether.",
    ),
    ido=[
        dict(wide=True, prompt="3 hats. 2 scarves. Pick 1 hat and 1 scarf. How many ways?",
             svg=svg.stack(groups2("hat", ["red", "blue", "green"], "scarf", ["red", "blue"], s=60),
                     ctable("Hat", "Scarf", [("red", "red"), ("red", "blue"), ("blue", "red"), ("blue", "blue"), ("green", "red"), ("green", "blue")], fs=22, w1=120, w2=120, rh=40), gap=40),
             work=frame(f'2 + 2 + 2 = {BOX} &nbsp; 3 × 2 = {BOX}'),
             a="6 ways. 2 + 2 + 2 = 6. 3 × 2 = 6.",
             notes="SAY: 'Pick 1 hat and 1 scarf. Red hat, red scarf: that is 1 combination.' Fill the table in order: keep the "
                   "red hat, change the scarf. Then blue, then green. Count the rows: 6. SAY: 'For every hat, there are 2 scarves. "
                   "3 hats: 2 + 2 + 2 = 6. 3 × 2 = 6.'"),
        dict(wide=True, prompt="4 hats. 3 scarves. How many ways?",
             svg=groups2("hat", ["red", "blue", "green", "gray"], "scarf", ["red", "blue", "yellow"], s=84, fs=24),
             work=frame(f'For every hat, there are {BOX} scarves.') + MUL,
             a="For every hat, there are 3 scarves. 4 × 3 = 12 ways.",
             notes="SAY: 'For the red hat: 3 scarves. For the blue hat: 3 scarves.' Count in 3s for each hat: 3, 6, 9, 12. "
                   "SAY: 'For every hat, there are 3 scarves. 4 × 3 = 12 combinations.'"),
        dict(prompt="There are 8 flavors of ice cream. Dhiyab picks 1 flavor and 1 sauce. There are 24 ways. How many sauces?",
             work=frame(f'8 × {BOX} = 24'), a="3 sauces (8 × 3 = 24)",
             notes="SAY: 'For every flavor, there are some sauces. 8 × what = 24?' Count in 8s: 8, 16, 24: 3 jumps. "
                   "'There are 3 sauces.'"),
    ],
    wedo=[
        dict(wide=True, prompt="4 fruits. 2 drinks. Pick 1 fruit and 1 drink. How many ways?",
             svg=groups2("fruit", ["apple", "banana", "pear", "orange"], "drink", ["water", "milk"], s=84, fs=24),
             work=frame(f'For every fruit, there are {BOX} drinks.') + MUL,
             a="For every fruit, there are 2 drinks. 4 × 2 = 8 ways.",
             notes="Partners list the ways in order: apple and water, apple and milk, banana and water … Count: 8. "
                   "ASK: 'For every fruit, how many drinks?' (2.) '4 × 2 = 8.'"),
        dict(prompt="3 shirts. 2 shorts. How many outfits?",
             svg=groups2("shirt", ["red", "blue", "green"], "shorts", ["gray", "blue"], s=56),
             work=MUL, a="3 × 2 = 6 outfits",
             notes="ASK: 'For every shirt, how many shorts?' (2.) Partners draw a table: keep the red shirt, change the shorts. "
                   "Count the rows: 6. '3 × 2 = 6.'"),
        dict(prompt="Mo says, “4 shirts and 3 shorts make 4 + 3 = 7 outfits.” Is Mo correct?",
             work=choices(["Yes", "No"]) + MUL, a="No. For every shirt there are 3 shorts. 4 × 3 = 12 outfits.",
             notes="ASK: 'How many outfits with the red shirt?' (3.) 'With each shirt?' (3.) SAY: 'We do not add the groups. "
                   "For every shirt, there are 3 shorts. 4 × 3 = 12.'"),
        dict(prompt="There are 2 kinds of bread. There are 10 ways to make a sandwich with 1 bread and 1 filling. How many fillings?",
             work=frame(f'2 × {BOX} = 10'), a="5 fillings (2 × 5 = 10)",
             notes="ASK: '2 × what = 10?' Count in 2s to 10: 5 jumps. Or: 'For every bread, there are 5 fillings: 5 + 5 = 10.'"),
    ],
    youdo=[
        dict(stars=1, prompt="2 hats. 2 scarves. How many ways?",
             svg=groups2("hat", ["red", "blue"], "scarf", ["green", "yellow"], s=58), work=MUL, a="2 × 2 = 4 ways"),
        dict(stars=1, prompt="3 fruits. 2 drinks. How many ways?",
             svg=groups2("fruit", ["apple", "banana", "pear"], "drink", ["water", "juice"], s=58), work=MUL, a="3 × 2 = 6 ways"),
        dict(stars=1, prompt="2 hats. 3 scarves. Complete the table.",
             svg=ctable("Hat", "Scarf", [("red", "green"), ("red", "yellow"), ("red", "purple"), ("blue", ""), ("blue", ""), ("blue", "")], fs=24, w1=140, w2=140, rh=44),
             work=frame(f'{BOX} ways'), a="blue + green, blue + yellow, blue + purple. 6 ways (2 × 3 = 6)."),
        dict(stars=2, prompt="4 shirts. 2 shorts. How many outfits?",
             svg=groups2("shirt", ["red", "blue", "green", "yellow"], "shorts", ["gray", "blue"], s=52), work=MUL, a="4 × 2 = 8 outfits"),
        dict(stars=2, prompt="5 sandwiches. 3 juices. Pick 1 of each. How many ways?", work=MUL, a="5 × 3 = 15 ways"),
        dict(stars=2, prompt="Khadija has 3 hats. There are 12 ways to pick 1 hat and 1 scarf. How many scarves?",
             work=frame(f'3 × {BOX} = 12'), a="4 scarves"),
        dict(stars=3, prompt="Saad says, “4 shirts and 5 shorts make 9 outfits.” Is Saad correct? Explain.",
             work=choices(["Yes", "No"]) + MUL, a="No. 4 × 5 = 20 outfits. We multiply, we do not add."),
        dict(stars=3, prompt="Eman picks 1 drink (2 kinds), 1 fruit (3 kinds) and 1 snack (2 kinds). How many ways?",
             work=frame(f'{BOX} × {BOX} × {BOX} = {BOX}'), a="2 × 3 × 2 = 12 ways"),
    ],
    exit=[
        dict(wide=True, prompt="Rashid has 3 hats and 2 scarves. How many combinations? Write a multiplication.",
             work=MUL, a="3 × 2 = 6"),
        dict(wide=True, prompt="There are 5 fruits and 3 drinks. Ali says, “5 + 3 = 8 ways.” Is Ali correct? Explain.",
             work=choices(["Yes", "No"]) + MUL, a="No. For every fruit there are 3 drinks: 5 × 3 = 15."),
    ],
)

# ---------- Guide D (Y3 Spr B1 Step 11), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 1 · Step 11 · How many ways?"
L["guide_url"] = "https://drive.google.com/file/d/1zFWMqfYad65Ox5iR1_PXm7P4oq8veoJS/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The number of ways to pick 1 from each of two groups is the size of one group × the size of the other: “For every ___, there are ___. There are ___ × ___ = ___ combinations altogether.”</p>
<div class="dnm"><b>Do not miss:</b> combine 2 groups → multiply the two group sizes, never add them. List the ways in a systematic table first.</div>
<h4>Key model</h4><p>A systematic table: keep item 1 the same, run through every item 2, then the next item 1.</p>
<h4>Avoid</h4><p>Listing at random. Jumping to × before the table shows why it works. Formal probability.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add, money, time, shapes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Repeated addition: 2 + 2 + 2 = 6.</li><li>× facts: 3 × 2 = 6.</li><li>Count in 4s: 4, 8, 12, 16.</li></ul>
<div class="dnm"><b>Gate:</b> if ×2, ×3 and ×4 facts are shaky, the shortcut turns into guessing. Practice the facts first, then teach the table.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>combination</b> = 1 from each group, put together</li><li><b>systematic</b> = in order, so we miss none</li><li><b>table</b> = rows and columns to list the ways</li></ul>
<h4>Teacher words</h4><ul><li>“Pick 1 from each group. That is 1 combination.”</li><li>“In what order can we list them so we miss none?”</li><li>“For every hat, how many scarves? So how many altogether?”</li></ul>
<h4>Routine</h4><p>Read it, build the table, say “For every …”, write a × b, check all are found.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>3 hats, 2 scarves: table, 2 + 2 + 2 = 6, 3 × 2 = 6.</li><li>4 hats, 3 scarves: 4 × 3 = 12.</li><li>Missing factor: 8 × ? = 24, so 3 sauces.</li></ol>
<h4>Watch for</h4><ul><li><b>Adds the groups (3 + 2 = 5):</b> “Show it in the table. Count the rows.”</li><li><b>Misses or repeats a way:</b> “Keep the first the same. Change only the second.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A keeps the first item, partner B says each second item; swap for the next first item.</p>
<h4>Watch for</h4><ul><li><b>Mo (4 + 3 = 7):</b> “How many outfits with the red shirt? With each shirt?”</li><li><b>Stuck on 2 × ? = 10:</b> “Count in 2s to 10.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Do we add or multiply?” Then prove it with the table.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Real objects or picture cards and a blank table on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: build a table, count the ways, link to a × b. Leave the ★★★ problems until two-group combinations are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3 hats, 2 scarves: 3 × 2 = 6. Shows: sets up a × b from a story.</li><li>5 fruits, 3 drinks: 5 × 3 = 15, not 8. Shows: does not add the groups.</li></ul>
<h4>Show call</h4><p>Show a half-finished outfit table. “How many rows should there be? How do you know without listing them all?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“For every ___, there are ___.” “There are ___ × ___ = ___ combinations altogether.” “I kept the ___ the same and changed the ___.”</p><h4>Support</h4><p>Two sets of objects (cubes and counters) and a table grid.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have play dirham coins, a clock and shape cards ready.")
L["learn_guide"] = _gd(intro="In this part we learn how to find all the ways to pick 1 from each group.",
    point="For every hat there is a whole group of scarves, so the ways come in equal groups: 3 groups of 2 = 3 × 2.",
    ell="Pre-teach 3 words: combination, systematic, table. Hold 1 hat and 1 scarf: “This is 1 combination.”",
    student="“For every hat, there are 2 scarves. There are 3 × 2 = 6 combinations altogether.” Rehearse: choral, partner, alone.",
    tier2="Use real objects (cubes for hats, counters for scarves). Fill the table one row at a time.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we add equal groups.",
        steps=["Add the first two: 2 + 2 = 4.", "Add 2 more: 6.", "Write 6."],
        tools=[{"k": "equalgroups", "groups": 3, "each": 2}],
        point="Repeated addition of equal groups.", say="“3 groups of 2. Count in 2s.”",
        ell="Count in 2s aloud: 2, 4, 6.", tier2="Use 3 cups with 2 counters each.",
        watch="Writing 222. Response: “Add the 2s: 2, 4, 6.”",
        stuck="Gate: if equal groups are not secure, build 3 groups of 2 with objects, then write 3 × 2."),
    _gd(intro="In this problem we multiply.",
        steps=["3 × 2 is 3 groups of 2.", "Count in 2s 3 times: 2, 4, 6.", "Write 6."],
        tools=[{"k": "array", "rows": 3, "cols": 2, "showTotal": True}, {"k": "multchart", "col": 2, "hit": [3, 2]}],
        point="× is equal groups: 3 × 2 = 2 + 2 + 2.", say="“3 groups of 2.”",
        ell="Frame: “3 groups of 2 is ___.”", tier2="Build a 3 by 2 array of counters.",
        watch="Writing 5 (adding). Response: “× means groups of. 3 groups of 2.”"),
    _gd(intro="In this problem we count in 4s.",
        steps=["Read 4, 8, 12.", "Add 4 more.", "Write 16."],
        tools=[{"k": "numberline", "from": 0, "to": 20, "step": 4, "labels": [0, 4, 8, 12]}, {"k": "hundred", "multiples": 4}],
        point="Counting in 4s for the ×4 facts.", say="“4, 8, 12 … what comes next?”",
        ell="Choral count with a clap on each 4.", tier2="Jump on a number line in 4s.",
        watch="Writing 13. Response: “We count in 4s, not 1s.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we find all the ways to pick 1 hat and 1 scarf.",
        steps=["Keep the red hat. List each scarf: 2 ways.", "Do the same for the blue hat, then the green hat.", "Count the rows: 6.", "Write 2 + 2 + 2 = 6 and 3 × 2 = 6."],
        tools=[{"k": "array", "rows": 3, "cols": 2, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 2, "item": "ways"}],
        point="Each hat goes with every scarf, so there are 3 equal groups of 2 ways: 3 × 2.",
        say="“Keep the hat the same. Change the scarf.”",
        student="“For every hat, there are 2 scarves. 3 × 2 = 6.”",
        ell="Hold a real hat and scarf for each row; say the pair.", tier2="Cover the table except one row at a time.",
        watch="Answering 5 (3 + 2). Response: “Count the rows in the table. 6.”"),
    _gd(intro="In this problem we find the ways for 4 hats and 3 scarves.",
        steps=["For every hat, there are 3 scarves.", "Count in 3s for each hat: 3, 6, 9, 12.", "Write 4 × 3 = 12."],
        tools=[{"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [4, 3]}],
        point="The table would have 4 groups of 3 rows: 4 × 3 = 12.",
        say="“For every hat, how many scarves?”", student="“For every hat, there are 3 scarves. 4 × 3 = 12.”",
        ell="Frame: “For every ___, there are ___.”", tier2="Draw 4 hats; draw 3 lines from each hat.",
        watch="Answering 7 (4 + 3). Response: “How many ways with the red hat? With each hat?”"),
    _gd(intro="In this problem we find how many sauces.",
        steps=["8 flavors × ? sauces = 24 ways.", "Count in 8s: 8, 16, 24.", "3 jumps: 3 sauces."],
        tools=[{"k": "multchart", "col": 8, "hit": [3, 8]}, {"k": "array", "rows": 8, "cols": 3, "showTotal": True}],
        point="A missing factor: the number of ways is the product, one group is missing.",
        say="“8 times what is 24?”", student="“8 × 3 = 24. There are 3 sauces.”",
        ell="Frame: “8 × ___ = 24.”", tier2="Count in 8s on fingers.",
        watch="Answering 16 (24 − 8). Response: “8 × what = 24? Count in 8s.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find the ways to pick 1 fruit and 1 drink.",
        steps=["Keep the apple. List each drink: 2 ways.", "Do the same for each fruit.", "For every fruit, there are 2 drinks.", "Write 4 × 2 = 8."],
        tools=[{"k": "array", "rows": 4, "cols": 2, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 2, "item": "ways"}],
        point="List systematically, then multiply: 4 × 2 = 8.",
        say="“Keep the fruit the same. Change the drink.”", student="“For every fruit, there are 2 drinks. 4 × 2 = 8.”",
        ell="Partners say each pair: “apple and water”.", tier2="Use picture cards to make each pair.",
        watch="Missing a way (e.g. banana and milk). Response: “Did you change only the drink each time?”"),
    _gd(intro="In this problem we find the outfits.",
        steps=["Keep the red shirt. Change the shorts: 2 outfits.", "Each shirt has 2 outfits.", "Write 3 × 2 = 6."],
        tools=[{"k": "array", "rows": 3, "cols": 2, "showTotal": True}],
        point="Same structure, new story: 3 × 2 = 6.",
        say="“For every shirt, how many shorts?”", student="“3 × 2 = 6 outfits.”",
        ell="Teach “outfit = 1 shirt and 1 shorts”.", tier2="Draw a table with 3 rows of 2.",
        watch="Writing 5. Response: “We multiply. For every shirt there are 2 shorts.”"),
    _gd(intro="In this problem we check Mo. Mo adds 4 + 3.",
        steps=["The red shirt goes with 3 shorts: 3 outfits.", "Every shirt has 3 outfits.", "4 × 3 = 12. Circle No."],
        tools=[{"k": "array", "rows": 4, "cols": 3, "showTotal": True}],
        point="Combining two groups is multiplying, not adding.",
        say="“Is it 4 + 3, or 4 groups of 3?”", student="“Mo is not correct. 4 × 3 = 12.”",
        ell="Frame: “Mo is not correct because ___.”", tier2="Build the first row of the table to see 3 outfits for 1 shirt.",
        watch="Agreeing with Mo. Response: “Show it in the table. Count the rows.”"),
    _gd(intro="In this problem we find how many fillings.",
        steps=["2 breads × ? fillings = 10.", "Count in 2s: 2, 4, 6, 8, 10.", "5 jumps: 5 fillings."],
        tools=[{"k": "multchart", "col": 2, "hit": [5, 2]}, {"k": "array", "rows": 2, "cols": 5, "showTotal": True}],
        point="A missing factor from the total number of ways.",
        say="“2 times what is 10?”", student="“2 × 5 = 10. There are 5 fillings.”",
        ell="Frame: “2 × ___ = 10.”", tier2="Count in 2s on fingers.",
        watch="Writing 8 (10 − 2). Response: “2 × what = 10?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find the ways for 2 hats and 2 scarves.",
        steps=["For every hat, there are 2 scarves.", "Write 2 × 2 = 4."],
        tools=[{"k": "array", "rows": 2, "cols": 2, "showTotal": True}],
        point="2 groups of 2 ways.",
        tell="“Keep the hat the same. Change the scarf.”", ell="Frame: “For every hat, there are ___ scarves.”",
        tier2="Draw lines from each hat to each scarf.", watch="Writing 2 + 2 = 4 only. Response: “Good. Now write it as ×: 2 × 2.”"),
    _gd(intro="In this problem we find the ways for 3 fruits and 2 drinks.",
        steps=["For every fruit, there are 2 drinks.", "Write 3 × 2 = 6."],
        tools=[{"k": "array", "rows": 3, "cols": 2, "showTotal": True}],
        point="3 groups of 2 ways.",
        tell="“Do not add the groups.”", ell="Frame: “For every fruit, there are ___ drinks.”",
        tier2="Use picture cards to make the pairs.", watch="Writing 3 + 2 = 5. Response: “How many ways with the apple?”"),
    _gd(intro="In this problem we finish the table.",
        steps=["Keep the blue hat.", "Write each scarf: green, yellow, purple.", "Count the rows: 6."],
        tools=[{"k": "array", "rows": 2, "cols": 3, "showTotal": True}],
        point="A systematic table lists every way once.",
        tell="“Copy the scarves in the same order.”", ell="Read each row aloud: “blue and green”.",
        tier2="Point to the red rows to copy the order.", watch="Writing red again. Response: “The hat is blue now.”"),
    _gd(intro="In this problem we find the outfits for 4 shirts and 2 shorts.",
        steps=["For every shirt, there are 2 shorts.", "Write 4 × 2 = 8."],
        tools=[{"k": "array", "rows": 4, "cols": 2, "showTotal": True}],
        point="★★ 4 groups of 2.",
        tell="“For every shirt, how many shorts?”", ell="Frame: “For every shirt, there are ___ shorts.”",
        tier2="Count in 2s 4 times.", watch="Writing 6. Response: “4 + 2 is adding. Multiply: 4 × 2.”"),
    _gd(intro="In this problem we find the ways with no picture.",
        steps=["For every sandwich, there are 3 juices.", "Write 5 × 3 = 15."],
        tools=[{"k": "array", "rows": 5, "cols": 3, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [5, 3]}],
        point="★★ Use × without listing every way.",
        tell="“You can draw a quick table.”", ell="Frame: “For every sandwich, there are ___ juices.”",
        tier2="Count in 3s 5 times on fingers.", watch="Writing 8. Response: “Do we add or multiply?”"),
    _gd(intro="In this problem we find how many scarves.",
        steps=["3 hats × ? scarves = 12.", "Count in 3s: 3, 6, 9, 12.", "4 jumps: 4 scarves."],
        tools=[{"k": "multchart", "col": 3, "hit": [4, 3]}],
        point="★★ A missing factor.",
        tell="“3 times what is 12?”", ell="Frame: “3 × ___ = 12.”",
        tier2="Use 12 counters in 3 rows.", watch="Writing 9 (12 − 3). Response: “3 × what = 12?”"),
    _gd(intro="In this problem we check Saad. Saad adds 4 + 5.",
        steps=["For every shirt, there are 5 shorts.", "4 × 5 = 20.", "Circle No. Explain: we multiply."],
        tools=[{"k": "array", "rows": 4, "cols": 5, "showTotal": True}],
        point="★★★ Explain why adding is wrong.",
        tell="“How many outfits with one shirt?”", ell="Frame: “Saad is not correct because ___.”",
        tier2="Draw the first row of the table.", watch="Agreeing with Saad. Response: “1 shirt already makes 5 outfits.”",
        reveals="Understands combining is multiplying."),
    _gd(intro="In this problem we find the ways to pick from 3 groups.",
        steps=["Drinks and fruits: 2 × 3 = 6.", "For each of those, 2 snacks: 6 × 2 = 12.", "Write 2 × 3 × 2 = 12."],
        tools=[{"k": "array", "rows": 6, "cols": 2, "showTotal": True}],
        point="★★★ Three groups: multiply all the group sizes.",
        tell="“Do 2 groups first, then the third.”", ell="Frame: “There are ___ × ___ × ___ = ___ ways.”",
        tier2="Make the 6 drink-fruit pairs first, then add a snack to each.", watch="Writing 7 (adding). Response: “Multiply 2 groups first.”",
        reveals="Extends the idea to 3 groups. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we write a multiplication for Rashid's hats and scarves.",
        steps=["For every hat, there are 2 scarves.", "Write 3 × 2 = 6."],
        tools=[{"k": "array", "rows": 3, "cols": 2, "showTotal": True}],
        point="Set up a × b from a story.", ell="Read the story aloud.",
        tier2="Allow a quick table.", watch="Writing 3 + 2 = 5. Response: “Count the ways with one hat.”",
        reveals="Sets up a × b from a story."),
    _gd(intro="In this problem we check Ali. Ali adds 5 + 3.",
        steps=["For every fruit, there are 3 drinks.", "5 × 3 = 15.", "Circle No."],
        tools=[{"k": "array", "rows": 5, "cols": 3, "showTotal": True}],
        point="Combine = multiply.", ell="Frame: “Ali is not correct because ___.”",
        tier2="Allow a quick table.", watch="Circling Yes. Response: “How many ways with the apple?”",
        reveals="Students who add need the table again tomorrow."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q='<p class="big">34 + 25 =</p>', a="59", slide="34 + 25 = ___", strand="Add and subtract", when="fluency", calc=True),
    dict(q=f'Count the sides.<div class="vis">{polygon(5, r=56)}</div><p class="frame">{BOX} sides</p>', a="5 sides (a pentagon)",
         slide="Count the sides of the shape. ___ sides", strand="Geometry", when="last term", calc=False),
    dict(q=f'Count the money.<div class="vis">{coins_svg([10, 10, 5, 1], grade="Grade 2")}</div><p class="frame">{BOX} dirhams</p>', a="26 dirhams",
         slide="Count the money: 10 dh, 10 dh, 5 dh, 1 dh. ___ dirhams", strand="Money", when="last month", calc=False),
    dict(q=f'Write the time.<div class="vis">{svg.clock(7, 30, r=70)}</div><p class="frame">{BOX} : {BOX}</p>', a="7:30 (half past 7)",
         slide="Write the time.", strand="Time", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will pick 1 from each group. We will find all the ways and multiply."

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False

# R7 (page cap: I Do 2 is taught on the slides only too)
L["ido"][1]["sheet"] = False


# ---- 27 Nov (player QA gaps): Visual / concrete support card on every problem; wording and tools for each warm-up box
from defs._g2gap import S, close_gaps, ARR, EQG, MULT, COL, BUN, SHAPE, CLK, NLJ  # noqa: E402


def _w(a, b, an, bn, say=None):
    return S([f"Use {a} {an} cards in a column and {b} {bn} cards in a row.", f"Match each {an[:-1] if an.endswith('s') else an} with every {bn[:-1] if bn.endswith('s') else bn}: put a counter for each pair."],
             [f"Draw a table: {a} rows, {b} columns.", "Put a dot in each box. Count the rows: " + " + ".join([str(b)] * a) + "."],
             say or f"“For every {an[:-1] if an.endswith('s') else an}, there are {b} {bn}. {a} × {b} = {a * b}.”", [ARR(a, b), EQG(a, b)])


def _miss(a, total, an, bn):
    b = total // a
    return S([f"Put out {total} counters. Make {a} equal rows.", f"Count one row: {b}."], [f"Draw {a} rows. Share the {total} dots out."],
             f"“{a} × what = {total}? Count up in {a}s.”", [MULT(a, b), ARR(a, b)])


close_gaps(L, {
    "prereq": [
        S(["Put 2 cubes on each of 3 plates.", "Count all: 6."], ["Draw 3 circles with 2 dots each."], "“3 groups of 2 is 6.”", [EQG(3, 2)]),
        S(["Make 3 rows of 2 counters."], ["Draw a 3 by 2 array. Count in 2s."], "“3 twos is 6.”", [ARR(3, 2)]),
        S(["Make towers of 4 cubes: 3 towers, then 1 more.", "Count in 4s: 16."], ["Draw a line. Jump 4 each time."], "“4 more than 12 is 16.”", [NLJ(0, 20, 4, [[12, 16, "+4"]]), MULT(4)]),
    ],
    "ido": [
        _w(3, 2, "hats", "scarves"), _w(4, 3, "hats", "scarves"),
        _miss(8, 24, "flavors", "sauces"),
    ],
    "wedo": [
        _w(4, 2, "fruits", "drinks"), _w(3, 2, "shirts", "shorts"),
        _w(4, 3, "shirts", "shorts", "“We add the pairs, not the clothes: 4 × 3 = 12.”"),
        _miss(2, 10, "breads", "fillings"),
    ],
    "youdo": [
        _w(2, 2, "hats", "scarves"), _w(3, 2, "fruits", "drinks"), _w(2, 3, "hats", "scarves"), _w(4, 2, "shirts", "shorts"),
        _w(5, 3, "sandwiches", "juices"), _miss(3, 12, "hats", "scarves"),
        _w(4, 5, "shirts", "shorts", "“Every shirt goes with 5 shorts: 4 × 5 = 20.”"),
        S(["Make all the drink and fruit pairs first: 2 × 3 = 6.", "Each pair goes with 2 snacks: 6 × 2 = 12."], ["Draw a table of drinks and fruits. Split each box in 2 for the snacks."], "“Multiply one step at a time.”", [ARR(2, 3), ARR(6, 2)]),
    ],
    "exit": [
        _w(3, 2, "hats", "scarves"),
        _w(5, 3, "fruits", "drinks", "“Every fruit goes with 3 drinks: 5 × 3 = 15.”"),
    ],
}, [
    dict(intro="In this box we add 34 + 25.", steps=["Ones: 4 + 5 = 9.", "Tens: 3 + 2 = 5.", "Write 59."], point="Ones with ones, tens with tens.",
         ell="Frame: “34 + 25 = ___.”", tier2="Build both with base 10.", watch="Writing 5 + 9 = 14. Response: “5 tens is 50.”", tools=[COL("+", 34, 25)],
         support=S(["Build 34 and 25. Push the rods together, then the cubes."], ["Draw sticks and dots. Count each."], "“5 tens and 9 ones is 59.”", [BUN(59)])),
    dict(intro="In this box we count the sides.", steps=["Put a dot on one side.", "Count each side once: 5."], point="5 sides: a pentagon.",
         ell="Frame: “It has ___ sides.”", tier2="Touch each side.", watch="Counting a side twice. Response: “Start at the dot.”", tools=[SHAPE("pentagon")],
         support=S(["Make it with 5 straws."], ["Number each side."], "“5 sides: a pentagon.”", [SHAPE("pentagon")])),
    dict(intro="In this box we count the money.", steps=["10, 20.", "25.", "26."], point="Count the biggest coins first.",
         ell="Frame: “There are ___ dirhams.”", tier2="Use play coins.", watch="Writing 4. Response: “What is each coin worth?”", tools=[{"k": "coins", "coins": [10, 10, 5, 1]}],
         support=S(["Use play coins. Count on: 10, 20, 25, 26."], ["Write the total under each coin."], "“Count the value.”", [{"k": "coins", "coins": [10, 10, 5, 1]}])),
    dict(intro="In this box we read half past.", steps=["The long hand is on 6: half past.", "The short hand is past 7.", "Write 7:30."], point="Long hand on 6: 30 minutes.",
         ell="Frame: “It is half past ___.”", tier2="Move the hands on a clock.", watch="Writing 8:30. Response: “The short hand has not reached 8.”", tools=[CLK("7:30")],
         support=S(["Set a clock to 7:00. Move the long hand to 6."], ["Draw the clock. Shade the half."], "“Half way around: 30 minutes.”", [CLK("7:30")])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Multiplication problems (how many ways) are Grade 3 (3.OA.A.3)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 34 + 25 with your number cards.', choices=[58, 59, 60], answer=59, correct_when='Shows 59 (the number cards): 59'),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 sides (fingers or the 5 card): 5 sides (a pentagon)', tool={'k': 'shapes2d', 'shape': 'pentagon', 'show': ['sides']}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['16 dirhams', '26 dirhams', '36 dirhams'], answer='26 dirhams', correct_when='Points to or taps 26 dirhams: 26 dirhams', tool={'k': 'coins', 'coins': [10, 10, 5, 1]}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['6:30', '7:30', '8:30'], answer='7:30', correct_when='Points to or taps 7:30: 7:30 (half past 7)', tool={'k': 'clock', 'time': '7:30'}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 2 + 2 + 2 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'equalgroups', 'groups': 3, 'each': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 3 × 2 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'array', 'rows': 3, 'cols': 2, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 4, 'labels': [0, 4, 8, 12]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 3 × 2 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 ways (fingers or the 6 card): 6 ways. 2 + 2 + 2 = 6. 3 × 2 = 6.', tool={'k': 'array', 'rows': 3, 'cols': 2, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show how many ways with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 ways after the steps: For every hat, there are 3 scarves. 4 × 3 = 12 ways.', tool={'k': 'array', 'rows': 4, 'cols': 3, 'showTotal': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the missing number on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 sauces (8 × 3 = 24)', tool={'k': 'multchart', 'col': 8, 'hit': [3, 8]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many ways on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 ways after the steps: For every fruit, there are 2 drinks. 4 × 2 = 8 ways.', tool={'k': 'array', 'rows': 4, 'cols': 2, 'showTotal': True}),
        dict(mode='hold_up', card='fingers', prompt='Show how many outfits on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 outfits (fingers or the 6 card): 3 × 2 = 6 outfits', tool={'k': 'array', 'rows': 3, 'cols': 2, 'showTotal': True}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Mo correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. For every shirt there are 3 shorts. 4 × 3 = 12 outfits.', tool={'k': 'array', 'rows': 4, 'cols': 3, 'showTotal': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the missing number on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 fillings (2 × 5 = 10)', tool={'k': 'multchart', 'col': 2, 'hit': [5, 2]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many ways on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 ways (fingers or the 4 card): 2 × 2 = 4 ways', tool={'k': 'array', 'rows': 2, 'cols': 2, 'showTotal': True}),
        dict(mode='hold_up', card='fingers', prompt='Show how many ways on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 ways (fingers or the 6 card): 3 × 2 = 6 ways', tool={'k': 'array', 'rows': 3, 'cols': 2, 'showTotal': True}),
        dict(mode='say', prompt='Tell me your answer.', frame='blue + green, blue + yellow, blue + ___.', correct_when='Says it (or points while the adult says it): blue + green, blue + yellow, blue + purple. 6 ways (2 × 3 = 6).', tool={'k': 'array', 'rows': 2, 'cols': 3, 'showTotal': True}),
        dict(mode='hold_up', card='fingers', prompt='Show how many outfits on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 outfits (fingers or the 8 card): 4 × 2 = 8 outfits', tool={'k': 'array', 'rows': 4, 'cols': 2, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show how many ways with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 ways (the number cards): 5 × 3 = 15 ways', tool={'k': 'array', 'rows': 5, 'cols': 3, 'showTotal': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the missing number on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 scarves', tool={'k': 'multchart', 'col': 3, 'hit': [4, 3]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Saad correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 4 × 5 = 20 outfits. We multiply, we do not add.', tool={'k': 'array', 'rows': 4, 'cols': 5, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show how many ways with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 ways (the number cards): 2 × 3 × 2 = 12 ways', tool={'k': 'array', 'rows': 6, 'cols': 2, 'showTotal': True}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 3 × 2 = 6', tool={'k': 'array', 'rows': 3, 'cols': 2, 'showTotal': True}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Ali correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. For every fruit there are 3 drinks: 5 × 3 = 15.', tool={'k': 'array', 'rows': 5, 'cols': 3, 'showTotal': True}),
    ],
})

# g2-sheet-pictures (5 Dec): the hats, scarves and table print large on paper (defs/_pic_size.py).
from defs._pic_size import focus_on_paper as _focus  # noqa: E402
_focus(L, 75, 120, which=[('ido', 0)])

# ---------- rewrite-wordprob (Tim, 6 Dec, mockup rewrite-2): Read, Circle, Draw, Write, Solve with the schema name
# (Equal groups), skip counting for the fact, one action per line, ending with a Why prompt answered by pointing ----------
import defs._wordprob as WP  # noqa: E402


def _eg(g, e, what, per):
    run = ", ".join(str(e * i) for i in range(1, g + 1))
    return dict(steps=["Read it two times.", f"Circle {g} and {e}.", f"Draw {g} groups of {e}.", f"Write {g} × {e} = ?",
                       f"Skip count in {e}s: {run}.", f"Solve: {g} × {e} = {g * e} {what}.", f"Why? Point to one {per}'s group."])


WP.rcdws(L, {}, {
    ("ido", 0): _eg(3, 2, "ways", "hat"), ("ido", 1): _eg(4, 3, "ways", "hat"),
    ("wedo", 0): _eg(4, 2, "ways", "fruit"), ("wedo", 1): _eg(3, 2, "outfits", "shirt"),
    ("youdo", 0): _eg(2, 2, "ways", "hat"), ("youdo", 1): _eg(3, 2, "ways", "fruit"),
    ("youdo", 3): _eg(4, 2, "outfits", "shirt"), ("youdo", 4): _eg(5, 3, "ways", "sandwich"),
    ("exit", 0): _eg(3, 2, "ways", "hat"),
})
