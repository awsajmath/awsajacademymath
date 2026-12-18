"""G3 · Correspondence problems.
Sources: WRM Y4 Spring Block 1 Step 14 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: two (or three) labelled sets of
simple objects (shirts and caps, cups, ice cream scoops, bread), and a combination table: one set down the side, the
other across the top, one cell for each combination."""
import svg
from lessons import BOX, SBOX, _gd, money_svg
from defs._yb07 import (w4, fr, big, choices, vis, warm_guide, guide_url, TF, sets, combo_table, RED, BLUE, GRN, YEL, ORG)

PUR, PNK, BRN, WHT = "#9b6fd0", "#f29cc0", "#a0673a", "#f5f0e6"


def AR(r, c):
    return {"k": "array", "rows": r, "cols": c, "showTotal": True}


def MC(r, c):
    return {"k": "multchart", "col": c, "hit": [r, c]}


SHIRTS3 = ("Shirts", [("shirt", RED, "red"), ("shirt", BLUE, "blue"), ("shirt", GRN, "green")])
CAPS2 = ("Caps", [("cap", YEL, "yellow"), ("cap", ORG, "orange")])

W4, WARM = w4([
    dict(q=big("6 × 7 = {B}"), a="42", slide="6 × 7 = ___", strand="Times tables", when="last month", calc=True),
    dict(q=f'Circle the time.{vis(svg.clock(2, 25, r=58))}{choices(["2:25", "5:10"])}', a="2:25",
         slide="Circle the time: 2:25 or 5:10?", strand="Time", when="last term"),
    dict(q=f'How much money?{vis(money_svg([1], [50, 25]))}<p class="big">QR 1 and {SBOX} dh</p>', a="QR 1 and 75 dh",
         slide="A QR 1 note, a 50 dh coin and a 25 dh coin. How much money?", strand="Money", when="last term"),
    dict(q=big("2 × 3 × 5 = {B}"), a="30", slide="2 × 3 × 5 = ___", strand="Multiply", when="last week", calc=True),
])

L = dict(
    id="G3_Correspondence_problems", warm_h=30, check_h=46,
    tools=["array", "multchart", "equalgroups"],
    grade="Grade 3",
    title="Correspondence problems",
    ican="I can find all the combinations and multiply to count them.",
    ccss="3.OA.A.3, 3.OA.D.8",
    wrm="WRM Year 4 · Spring Block 1 · Step 14",
    warm_domains=["Times tables", "Time", "Money", "Multiply"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=big("3 × 2 = {B}"), a="6", slide="3 × 2 = ___", calc=True),
        dict(q=big("5 × 4 = {B}"), a="20", slide="5 × 4 = ___", calc=True),
        dict(q=f'Circle 3 groups of 2.{choices(["3 + 2", "3 × 2"])}', a="3 × 2", slide="Circle 3 groups of 2: 3 + 2 or 3 × 2?"),
    ],
    intro=dict(
        vocab=[("combination", "one from each set, together"), ("multiply", "equal groups: 3 × 2"), ("table", "rows and columns to sort the combinations")],
        svg=svg.side_by_side(sets([SHIRTS3, CAPS2], s=48), combo_table(["red", "blue", "green"], ["yellow", "orange"], fill=True, cw=120, rh=40, lw=80, fs=17), gap=30),
        rule="For each shirt there are 2 caps. 3 shirts and 2 caps: 3 × 2 = 6 combinations.",
        stem="For each ___, there are ___ choices of ___. There are ___ × ___ = ___ combinations.",
    ),
    ido=[
        dict(wide=True, prompt="Find all the combinations of 1 shirt and 1 cap.", svg=svg.side_by_side(sets([SHIRTS3, CAPS2], s=50), combo_table(["red", "blue", "green"], ["yellow", "orange"], fill=True, cw=124, rh=42, lw=84, fs=17), gap=30),
             work=fr(f'3 × 2 = {BOX} combinations'), a="6",
             notes="DO: Hold the red shirt. SAY: “For the red shirt, there are 2 caps: yellow, orange.” Same for blue, then green. Count the table: 6. SAY: “For each shirt, there are 2 choices of cap. 3 × 2 = 6.”"),
        dict(prompt="Add 1 more cap. How many combinations now?", svg=sets([SHIRTS3, ("Caps", [("cap", YEL, ""), ("cap", ORG, ""), ("cap", PUR, "")])], s=42),
             work=fr(f'3 × 3 = {BOX}'), a="9",
             notes="ASK: “Each shirt now has 3 caps. How many for the red shirt?” (3.) “3 shirts, 3 caps each: 3 × 3 = 9.” Check: 6 + 3 more = 9."),
        dict(prompt="4 ice cream flavors. 2 sauces. How many choices?", svg=combo_table(["vanilla", "mango", "lemon", "date"], ["honey", "berry"], cw=110, rh=40, lw=92, fs=16),
             work=fr(f'4 × 2 = {BOX}'), a="8",
             notes="THINK ALOUD: “I put the flavors down the side and the sauces across the top. Each cell is one choice. 4 rows, 2 columns: 4 × 2 = 8.”"),
    ],
    wedo=[
        dict(prompt="2 cups. 4 juices. How many drinks?", svg=sets([("Cups", [("cup", WHT, "small"), ("cup", BLUE, "big")]),
                                                                  ("Juices", [("circle", ORG, "orange"), ("circle", RED, "apple"), ("circle", YEL, "mango"), ("circle", GRN, "kiwi")])], s=42),
             work=fr(f'2 × 4 = {BOX}'), a="8",
             notes="ASK: “For each cup, how many juices?” (4.) Partners say the stem. “2 × 4 = 8.”"),
        dict(prompt="Complete the table. How many pizzas?", svg=combo_table(["thin", "thick"], ["cheese", "olive", "corn"], fill={(0, 0), (0, 1), (0, 2)}, cw=136, rh=44, lw=86, fs=17),
             work=fr(f'2 × 3 = {BOX}'), a="thick + cheese, thick + olive, thick + corn · 6",
             notes="ASK: “The thin row is done. What goes in the thick row?” Students write the 3 combinations, then count: 2 × 3 = 6."),
        dict(prompt="Mo says 3 rides and 5 games make 8 choices. Circle True or False.", work=TF + fr(f'3 × 5 = {BOX}'), a="False · 15",
             notes="ASK: “Add or multiply?” SAY: “For each ride, there are 5 games. 3 groups of 5: 3 × 5 = 15. Adding counts the things, not the pairs.”"),
        dict(prompt="5 shirts. 2 shorts. How many outfits?", work=fr(f'{BOX} × {BOX} = {BOX}'), a="5 × 2 = 10",
             notes="Cold call: “For each shirt, how many shorts?” (2.) “5 × 2 = 10.”"),
    ],
    youdo=[
        dict(stars=1, prompt="2 shirts. 2 caps. How many combinations?", svg=sets([("Shirts", [("shirt", RED, ""), ("shirt", GRN, "")]), ("Caps", [("cap", YEL, ""), ("cap", BLUE, "")])], s=46),
             work=fr(f'2 × 2 = {BOX}'), a="4"),
        dict(stars=1, prompt="Count the combinations.", svg=combo_table(["water", "milk"], ["apple", "date", "banana", "grape", "orange"], fill=True, cw=94, rh=40, lw=78, fs=14),
             work=fr(f'2 × 5 = {BOX}'), a="10"),
        dict(stars=1, prompt="4 shirts. 3 caps. How many combinations?", work=fr(f'4 × 3 = {BOX} combinations'), a="12"),
        dict(stars=2, prompt="6 sandwiches. 2 drinks. How many meals?", work=fr(f'{BOX} × {BOX} = {BOX}'), a="6 × 2 = 12"),
        dict(stars=2, prompt="There are 12 combinations. There are 4 shirts. How many caps?", work=fr(f'4 × {BOX} = 12'), a="3"),
        dict(stars=2, prompt="3 cones. 6 flavors. How many ice creams?", work=choices(["3 + 6", "3 × 6"]) + fr(f'= {BOX}'), a="3 × 6 = 18"),
        dict(stars=3, wide=True, prompt="2 breads. 3 fillings. 2 drinks. How many meals?", svg=sets([("Bread", [("bread", "#e8c38a", "white"), ("bread", BRN, "brown")]),
                                                                                         ("Filling", [("circle", YEL, "cheese"), ("circle", WHT, "egg"), ("circle", ORG, "chicken")]),
                                                                                         ("Drink", [("cup", WHT, "milk"), ("cup", ORG, "juice")])], s=40, sep=26),
             work=fr(f'2 × 3 × 2 = {BOX}'), a="12"),
        dict(stars=3, prompt="Are “cheese + white bread” and “white bread + cheese” the same combination?", work=choices(["same", "different"]), a="same"),
    ],
    exit=[
        dict(prompt="A menu has 4 breads and 5 fillings. How many sandwiches?", work=fr(f'{BOX} × {BOX} = {BOX}'), a="4 × 5 = 20"),
        dict(prompt="Aisha: 3 bands, 5 clips. Khadija: 2 bands, 6 clips. Who has more combinations?",
             work=choices(["Aisha: 3 × 5", "Khadija: 2 × 6"]), a="Aisha (3 × 5 = 15; 2 × 6 = 12)"),
    ],
)
# Extra Practice (Tim, 16 Dec): new problems that always go on the Extra Practice sheet
L["youdo"] += [
    dict(stars=1, extra=True, prompt="2 cups. 3 juices. How many drinks?", svg=sets([("Cups", [("cup", WHT, ""), ("cup", BLUE, "")]), ("Juices", [("circle", ORG, "orange"), ("circle", RED, "apple"), ("circle", YEL, "mango")])], s=46),
         work=fr(f'2 × 3 = {BOX}'), a="6"),
    dict(stars=1, extra=True, prompt="Count the combinations.", svg=combo_table(["tea", "milk", "juice"], ["cake", "date", "nut", "bun"], fill=True, cw=100, rh=40, lw=78, fs=14),
         work=fr(f'3 × 4 = {BOX}'), a="12"),
    dict(stars=2, extra=True, prompt="5 shirts. 3 caps. How many combinations?", work=fr(f'{BOX} × {BOX} = {BOX}'), a="5 × 3 = 15"),
    dict(stars=2, extra=True, prompt="There are 10 combinations. There are 5 sandwiches. How many drinks?", work=fr(f'5 × {BOX} = 10'), a="2"),
    dict(stars=3, extra=True, wide=True, prompt="A cafe has 3 breads, 2 fillings and 3 drinks. How many meals?",
         svg=sets([("Bread", [("bread", "#e8c38a", "white"), ("bread", BRN, "brown"), ("bread", YEL, "corn")]),
                   ("Filling", [("circle", WHT, "egg"), ("circle", ORG, "chicken")]),
                   ("Drink", [("cup", WHT, "milk"), ("cup", ORG, "juice"), ("cup", GRN, "mint")])], s=40, sep=26),
         work=fr(f'3 × 2 × 3 = {BOX}'), a="18"),
]
L["student_intro"] = "In this lesson we will find all the combinations and multiply to count them."

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 1 · Step 14 · Correspondence problems"
L["guide_url"] = guide_url("G3", 5, 14)
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To count combinations from two (or three) sets, list them in order, then multiply the sizes of the sets: “For each ___, there are ___ choices of ___. There are ___ × ___ = ___ combinations.”</p>
<div class="dnm"><b>Do not miss:</b> for each item in set A there are the same choices in set B, so we multiply (not add). List in order so none is missed. Cheese + white is the same as white + cheese.</div>
<h4>Key model</h4><p>Two labeled sets, a list in order, then a table (one set down, one across): rows × columns.</p>
<h4>Avoid</h4><p>Random listing. Jumping to × before a list shows why.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: times tables, time, money, multiply.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>3 × 2.</li><li>5 × 4.</li><li>3 groups of 2 is 3 × 2.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot multiply two small numbers, keep listing in order and counting; then show the multiplication matches the count.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>combination</b> = one from each set, together</li><li><b>multiply</b> = equal groups: 3 × 2</li><li><b>table</b> = rows and columns to sort the combinations</li></ul>
<h4>Teacher words</h4><ul><li>“For each shirt, how many choices of cap?”</li><li>“Let’s list them in order so we don’t miss any.”</li><li>“Add or multiply? How do you know?”</li></ul>
<h4>Routine</h4><p>List it, count it, say “for each ...”, write a × b, check they match.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>3 shirts, 2 caps: list in order, count 6, 3 × 2 = 6.</li><li>Add a cap: 3 × 3 = 9.</li><li>Ice cream in a table: 4 × 2 = 8.</li></ol>
<h4>Watch for</h4><ul><li><b>Adds the sets</b> (3 + 2 = 5): “List them. For EACH shirt, how many caps?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A points to one item in the first set. B traces to each item in the second set and counts. Then both say the stem.</p>
<h4>Watch for</h4><ul><li><b>Misses combinations when listing:</b> “Keep one the same. Change the other. Then swap.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep cubes in two colors for pairing.</p>
<h4>Skip if overloaded</h4><p>Protect: list in order, multiply two set sizes. Leave three sets (★★★) until two sets are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 5 minutes)</h4><ul><li>4 × 5 = 20. Shows: multiplies set sizes with the stem.</li><li>Aisha 15, Khadija 12: Aisha. Shows: multiplies, then compares.</li></ul>
<h4>Show call</h4><p>Show Mo: “8 choices from 3 rides and 5 games.” “Is Mo correct? Add or multiply? Why?” (No: 3 × 5 = 15.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“For each ___, there are ___ choices of ___.” “There are ___ × ___ = ___ combinations.” “I multiply because each choice goes with every other.”</p><h4>Support</h4><p>Cubes in two colors, a blank table and a multiplication chart.</p>""",
}
L["warm_guide"] = warm_guide("Read every box aloud. Help: 5 × 7 and 1 more 7; the minute hand on 5 is 25 minutes; count the note, then the coins; 2 × 3 first, then × 5.")
_K = lambda **k: k  # note fields; the guide html is built at the end with the support card
for p, g in zip(L["prereq"], [
    _K(intro="In this problem we find 3 × 2.", steps=["3 groups of 2.", "Count in 2s: 2, 4, 6.", "Write 6."], tools=[AR(3, 2)],
        point="Multiply small numbers.", say="“3 groups of 2?”", ell="Frame: “3 groups of 2 is ___.”", tier2="Make 3 groups of 2 cubes.",
        watch="Writing 5 (adds). Response: “Times means groups.”", stuck="Gate: list and count first; then show 3 × 2 matches."),
    _K(intro="In this problem we find 5 × 4.", steps=["5 groups of 4.", "Count in 4s or 5s.", "Write 20."], tools=[MC(5, 4)],
        point="Recall a fact.", say="“5 × 4. Count in 5s 4 times.”", ell="Frame: “5 × 4 = ___.”", tier2="Use the multiplication chart: read down column 4.", watch="Writing 9. Response: “Groups, not add.”"),
    _K(intro="In this problem we find 3 groups of 2.", steps=["Groups means multiply.", "Circle 3 × 2."], tools=[{"k": "equalgroups", "groups": 3, "each": 2, "total": "?", "answer": 6}],
        point="Equal groups is multiplication.", say="“Add or multiply?”", ell="Read both choices aloud.", tier2="Build 3 groups of 2.", watch="Circling 3 + 2. Response: “3 + 2 is 5. 3 groups of 2 is 6.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: combination, multiply and table.",
                       point="Each shirt goes with every cap, so each shirt makes the same number of combinations. That is equal groups, so we multiply: 3 groups of 2 is 3 × 2.",
                       ell="Hold up 1 shirt and 1 cap together: “one combination”. Chorus the stem: “For each shirt, there are 2 choices of cap.”",
                       student="“For each ___, there are ___ choices of ___. There are ___ × ___ = ___ combinations.” Rehearse: choral, partner, on your own.",
                       tier2="Use cubes in two colors. Pair them in order on a table mat before writing any × fact.")
for p, g in zip(L["ido"], [
    _K(intro="In this problem we find all the shirt and cap combinations.", steps=["Red shirt: yellow cap, orange cap.", "Blue shirt: yellow, orange.", "Green shirt: yellow, orange.", "Count: 6. 3 × 2 = 6."],
        tools=[AR(3, 2)], point="List in order, then multiply.", say="“For each shirt, how many caps?”", student="“For each shirt, there are 2 choices of cap. There are 3 × 2 = 6 combinations.”",
        ell="Point to one shirt, trace to each cap.", tier2="Use 3 cubes and 2 cubes; pair them.", watch="Writing 5 (adds). Response: “Count the table. 6.”"),
    _K(intro="In this problem there are 3 caps now.", steps=["Each shirt has 3 caps.", "3 shirts: 3 × 3.", "Write 9."], tools=[AR(3, 3)],
        point="More choices: more combinations.", say="“How many caps for each shirt now?”", student="“There are 3 × 3 = 9 combinations.”", ell="Frame: “For each shirt, there are 3 caps.”",
        tier2="Add a column to the table.", watch="Writing 7 (6 + 1). Response: “Each shirt gets the new cap: 3 more.”"),
    _K(intro="In this problem we use a table for ice creams.", steps=["Flavors down the side: 4 rows.", "Sauces across the top: 2 columns.", "4 × 2 = 8."], tools=[AR(4, 2)],
        point="A table shows rows × columns.", say="“How many rows? How many columns?”", student="“There are 4 × 2 = 8 choices.”", ell="Point: rows go across, columns go down.",
        tier2="Write one choice in each cell, then count.", watch="Writing 6 (4 + 2). Response: “Count the cells: 8.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _K(intro="In this problem we pair cups and juices.", steps=["For each cup: 4 juices.", "2 cups: 2 × 4.", "Write 8."], tools=[AR(2, 4)],
        point="Two sets: multiply.", say="“For each cup, how many juices?”", student="“For each cup, there are 4 choices of juice.”", ell="Partners say the stem.", tier2="Draw lines from each cup to each juice.",
        watch="Writing 6. Response: “Count the lines from each cup.”"),
    _K(intro="In this problem we complete the pizza table.", steps=["Thin row is done.", "Write the thick row: cheese, olive, corn.", "2 × 3 = 6."], tools=[AR(2, 3)],
        point="Complete a table, then multiply.", say="“What goes in the thick row?”", student="“There are 2 × 3 = 6 pizzas.”", ell="Read the row and column heads aloud.",
        tier2="Copy the thin row, change thin to thick.", watch="Leaving cells empty. Response: “Every cell is one pizza.”"),
    _K(intro="In this problem Mo adds 3 + 5.", steps=["For each ride: 5 games.", "3 × 5 = 15.", "Circle False."], tools=[AR(3, 5)],
        point="Multiply, not add.", say="“Add or multiply? How do you know?”", student="“I multiply because each ride goes with every game.”", ell="Frame: “Mo is wrong. It is 15.”",
        tier2="Draw 3 rides and 5 games; join each pair.", watch="Circling True. Response: “List the first ride: 5 choices already.”"),
    _K(intro="In this problem we find outfits.", steps=["For each shirt: 2 shorts.", "5 shirts: 5 × 2.", "Write 10."], tools=[AR(5, 2)],
        point="Write the multiplication.", say="“How many shirts? How many shorts?”", student="“There are 5 × 2 = 10 outfits.”", ell="Read the problem aloud.", tier2="Draw a quick table.",
        watch="Writing 7. Response: “For each shirt, how many shorts?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _K(intro="In this problem we pair 2 shirts and 2 caps.", steps=["Red shirt: 2 caps.", "Green shirt: 2 caps.", "2 × 2 = 4."], tools=[AR(2, 2)],
        point="★ Small sets.", tell="“For each shirt, count the caps.”", ell="Frame: “For each shirt, there are 2 caps.”", tier2="Draw lines to pair them.", watch="Writing 2. Response: “Each shirt has 2 caps.”"),
    _K(intro="In this problem we count a full table.", steps=["2 rows, 5 columns.", "2 × 5 = 10."], tools=[AR(2, 5)],
        point="★ Rows × columns.", tell="“Count the cells. Check with ×.”", ell="Point to rows and columns.", tier2="Count the cells one by one first.", watch="Writing 7. Response: “Count the cells.”"),
    _K(intro="In this problem there are 4 shirts and 3 caps.", steps=["For each shirt: 3 caps.", "4 × 3 = 12."], tools=[AR(4, 3)],
        point="★ Multiply set sizes.", tell="“For each shirt, how many caps?”", ell="Frame: “4 × 3 = ___.”", tier2="Draw a 4 by 3 table.", watch="Writing 7. Response: “Add or multiply?”"),
    _K(intro="In this problem we find meals.", steps=["6 sandwiches.", "For each: 2 drinks.", "6 × 2 = 12."], tools=[AR(6, 2)],
        point="★★ Write the fact.", tell="“Which numbers go in the boxes?”", ell="Read aloud. Underline the numbers.", tier2="Draw 6 rows of 2.", watch="Writing 8. Response: “For each sandwich: 2 drinks.”"),
    _K(intro="In this problem we know the total: 12.", steps=["4 shirts × ___ caps = 12.", "4 × 3 = 12.", "Write 3."], tools=[MC(4, 3)],
        point="★★ Missing factor.", tell="“Count in 4s to 12.”", ell="Frame: “4 × ___ = 12.”", tier2="Use the chart: column 4.", watch="Writing 8 (12 − 4). Response: “4 times what is 12?”"),
    _K(intro="In this problem we choose add or multiply.", steps=["For each cone: 6 flavors.", "Circle 3 × 6.", "Write 18."], tools=[AR(3, 6)],
        point="★★ Choose the operation.", tell="“Each cone goes with every flavor.”", ell="Read both choices.", tier2="Draw 3 cones, 6 lines each.", watch="Circling 3 + 6. Response: “List the first cone: 6 already.”"),
    _K(intro="In this problem there are 3 sets.", steps=["Bread × filling: 2 × 3 = 6.", "Each of those with 2 drinks.", "6 × 2 = 12."], tools=[AR(6, 2)],
        point="★★★ Three sets.", tell="“Multiply all three.”", ell="Frame: “2 × 3 × 2 = ___.”", tier2="Find the sandwiches first (6), then add drinks.",
        watch="Writing 7 (adds). Response: “For each sandwich, 2 drinks.”", reveals="Extends to three sets. Skip if overloaded."),
    _K(intro="In this problem the order changes.", steps=["Same bread, same filling.", "Only the order is different.", "Circle same."], tools=[AR(2, 3)],
        point="★★★ Order does not make a new combination.", tell="“Is it the same sandwich?”", ell="Frame: “It is the same combination.”", tier2="Hold the 2 cards; swap them.",
        watch="Circling different. Response: “Is it a new sandwich?”", reveals="Avoids double counting. Skip if overloaded."),
    _K(intro="In this problem we pair 2 cups and 3 juices.", steps=["Each cup: 3 juices.", "2 cups: 2 × 3.", "Write 6."], tools=[AR(2, 3)],
        point="★ Small sets.", tell="“For each cup, count the juices.”", ell="Frame: “For each cup, there are 3 juices.”", tier2="Draw lines to pair them.", watch="Writing 5 (adds). Response: “Each cup has 3 juices.”"),
    _K(intro="In this problem we count a full table.", steps=["3 rows, 4 columns.", "3 × 4 = 12."], tools=[AR(3, 4)],
        point="★ Rows × columns.", tell="“Count the cells. Check with ×.”", ell="Point to rows and columns.", tier2="Count the cells one by one first.", watch="Writing 7 (3 + 4). Response: “Count the cells.”"),
    _K(intro="In this problem there are 5 shirts and 3 caps.", steps=["For each shirt: 3 caps.", "5 × 3 = 15."], tools=[AR(5, 3)],
        point="★★ Write the fact.", tell="“Which numbers go in the boxes?”", ell="Read aloud. Underline the numbers.", tier2="Draw 5 rows of 3.", watch="Writing 8. Response: “For each shirt: 3 caps.”"),
    _K(intro="In this problem we know the total: 10.", steps=["5 sandwiches × ___ drinks = 10.", "5 × 2 = 10.", "Write 2."], tools=[MC(5, 2)],
        point="★★ Missing factor.", tell="“Count in 5s to 10.”", ell="Frame: “5 × ___ = 10.”", tier2="Use the chart: column 5.", watch="Writing 5 (10 − 5). Response: “5 times what is 10?”"),
    _K(intro="In this problem there are 3 sets.", steps=["Bread × filling: 3 × 2 = 6.", "Each of those with 3 drinks.", "6 × 3 = 18."], tools=[AR(6, 3)],
        point="★★★ Three sets.", tell="“Multiply all three.”", ell="Frame: “3 × 2 × 3 = ___.”", tier2="Find the sandwiches first (6), then add drinks.",
        watch="Writing 8 (adds). Response: “For each sandwich, 3 drinks.”", reveals="Extends to three sets. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _K(intro="In this problem a menu has 4 breads and 5 fillings.", steps=["For each bread: 5 fillings.", "4 × 5 = 20."], tools=[AR(4, 5), MC(4, 5)],
        point="Multiplies set sizes.", reveals="4 × 5 = 20.", ell="Read the prompt aloud.", tier2="Allow a table.", watch="9 (adds). Note it for tomorrow."),
    _K(intro="In this problem we compare Aisha and Khadija.", steps=["Aisha: 3 × 5 = 15.", "Khadija: 2 × 6 = 12.", "15 is more: Aisha."], tools=[AR(3, 5), AR(2, 6)],
        point="Multiplies, then compares.", reveals="15 · 12 · Aisha.", ell="Read the prompt aloud.", tier2="Allow the multiplication chart.", watch="Adding (8 and 8). Note it for tomorrow."),
]): p["guide"] = g

# Visual / concrete support card for every problem (26 Nov), in the order of the lists above.
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
EX = "Exit ticket: support only after the student tries alone."
PAIR = "Use cubes in 2 colors: 1 color for each set."
TBL = lambda r, c: {"k": "datatable", "rows": r, "cols": c, "data": [["" for _ in c] for _ in r]}
_SUP = {
    "prereq": [
        S(["Make 3 groups of 2 cubes.", "Count in 2s: 2, 4, 6."], ["Draw 3 circles with 2 dots each."], "“3 × 2 is 3 groups of 2.”", "Count on fingers in 2s.", [AR(3, 2)]),
        S(["Make 5 groups of 4 cubes.", "Count in 4s: 4, 8, 12, 16, 20."], ["Draw 5 rows of 4 dots.", "Count each row."], "“5 × 4 is 5 groups of 4.”", "Count in 5s 4 times: 5, 10, 15, 20.", [AR(5, 4), MC(5, 4)]),
        S(["Make 3 groups of 2 cubes.", "Say: “3 groups of 2 is 3 × 2.”"], ["Draw 3 circles with 2 dots each.", "Write 3 × 2 under it."], "“Groups of means multiply.”", "Show 3 + 2 with cubes too: 5, not 6.", [{"k": "equalgroups", "groups": 3, "each": 2}]),
    ],
    "ido": [
        S(["Put out 3 shirt cards and 2 cap cards.", "Hold the red shirt. Put each cap next to it: 2.", "Do blue, then green.", "Count the pairs: 6."],
          ["Draw the table: shirts down, caps across.", "Write 1 combination in each cell.", "Count the cells: 6."], "“For each shirt, there are 2 caps. 3 groups of 2.”", PAIR,
          [AR(3, 2), TBL(["red", "blue", "green"], ["yellow", "orange"])]),
        S(["Add a purple cap card.", "Put it with each shirt: 3 more pairs.", "Count: 9."], ["Add a column to the table.", "Count the cells: 9."],
          "“Each shirt now has 3 caps: 3 groups of 3.”", "6 + 3 more = 9 checks the answer.", [AR(3, 3)]),
        S(["Make 4 flavor cards and 2 sauce cards.", "Pair each flavor with each sauce.", "Count: 8."], ["Write a choice in each cell of the table.", "Count the cells: 8."],
          "“4 rows, 2 columns: 4 × 2.”", "Color each row a different color.", [AR(4, 2), TBL(["vanilla", "mango", "lemon", "date"], ["honey", "berry"])]),
    ],
    "wedo": [
        S(["Put out 2 cups and 4 juice cards.", "For each cup, line up 4 juices.", "Count: 8."], ["Draw lines from each cup to each juice.", "Count the lines: 8."],
          "“For each cup, 4 juices: 2 groups of 4.”", PAIR, [AR(2, 4)]),
        S(["Write thin and thick on 2 cards.", "Put each topping card next to thick.", "Count all pizzas: 6."], ["Fill the thick row: thick + cheese, thick + olive, thick + corn."],
          "“Every cell is one pizza. 2 rows of 3.”", "Copy the thin row, change thin to thick.", [AR(2, 3), TBL(["thin", "thick"], ["cheese", "olive", "corn"])]),
        S(["Put out 3 ride cards and 5 game cards.", "Pair the first ride with each game: already 5.", "Pair all: 15."], ["Draw 3 rows of 5 dots.", "Count: 15, not 8."],
          "“Adding counts the things. Multiplying counts the pairs.”", "List the first ride's pairs only.", [AR(3, 5)]),
        S(["Use 5 red cubes (shirts) and 2 blue cubes (shorts).", "Pair each red with each blue.", "Count: 10."], ["Draw a table: 5 rows, 2 columns.", "Count the cells."],
          "“For each shirt, 2 shorts: 5 groups of 2.”", PAIR, [AR(5, 2)]),
    ],
    "youdo": [
        S(["Use 2 shirt cards and 2 cap cards.", "Pair each shirt with each cap.", "Count: 4."], ["Draw lines from each shirt to each cap.", "Count the lines."], "“2 groups of 2.”", PAIR, [AR(2, 2)]),
        S(["Put a counter on each cell of the table.", "Count: 10."], ["Count the cells row by row: 5, 10."], "“2 rows of 5 cells: 2 × 5.”", "Point to each cell as you count.", [AR(2, 5)]),
        S(["Use 4 red cubes and 3 blue cubes.", "Pair each red with each blue.", "Count: 12."], ["Draw a table: 4 rows, 3 columns.", "Count the cells."], "“For each shirt, 3 caps: 4 groups of 3.”", PAIR, [AR(4, 3)]),
        S(["Use 6 sandwich cards and 2 drink cards.", "Pair each sandwich with each drink.", "Count: 12."], ["Draw 6 rows of 2 dots."], "“For each sandwich, 2 drinks: 6 × 2.”", "Count in 2s 6 times.", [AR(6, 2)]),
        S(["Put out 4 shirt cards.", "Give each shirt caps, 1 at a time, until there are 12 pairs.", "Each shirt has 3 caps."], ["Draw a table with 4 rows.", "Add columns until there are 12 cells."],
          "“4 groups of what make 12?”", "Count in 4s: 4, 8, 12. That is 3 jumps.", [MC(4, 3), AR(4, 3)]),
        S(["Use 3 cone cards and 6 flavor cards.", "Pair each cone with each flavor.", "Count: 18."], ["Draw 3 rows of 6 dots.", "Count: 18."], "“Each cone goes with every flavor: 3 × 6.”", "List the first cone: 6 already.", [AR(3, 6)]),
        S(["Make the 6 sandwiches (2 breads × 3 fillings).", "Put each sandwich with milk, then with juice.", "Count: 12."], ["Draw a table: 6 sandwiches down, 2 drinks across.", "Count the cells."],
          "“First the sandwiches: 2 × 3 = 6. For each sandwich, 2 drinks: 6 × 2.”", "Do 2 sets first, then add the third.", [AR(2, 3), AR(6, 2)]),
        S(["Hold a cheese card and a white bread card.", "Swap them in your hands.", "It is the same sandwich."], ["Draw the 2 cards both ways.", "Ring them: same."],
          "“Changing the order does not make a new combination.”", "Act it out with a real cup and spoon.", [AR(2, 3)]),
        S(["Use 2 cup cards and 3 juice cards.", "Pair each cup with each juice.", "Count: 6."], ["Draw lines from each cup to each juice.", "Count the lines."], "“2 groups of 3.”", PAIR, [AR(2, 3)]),
        S(["Put a counter on each cell of the table.", "Count: 12."], ["Count the cells row by row: 4, 8, 12."], "“3 rows of 4 cells: 3 × 4.”", "Point to each cell as you count.", [AR(3, 4)]),
        S(["Use 5 red cubes and 3 blue cubes.", "Pair each red with each blue.", "Count: 15."], ["Draw a table: 5 rows, 3 columns.", "Count the cells."], "“For each shirt, 3 caps: 5 groups of 3.”", PAIR, [AR(5, 3)]),
        S(["Put out 5 sandwich cards.", "Give each sandwich drinks, 1 at a time, until there are 10 pairs.", "Each sandwich has 2 drinks."], ["Draw a table with 5 rows.", "Add columns until there are 10 cells."],
          "“5 groups of what make 10?”", "Count in 5s: 5, 10. That is 2 jumps.", [MC(5, 2), AR(5, 2)]),
        S(["Make the 6 sandwiches (3 breads × 2 fillings).", "Put each sandwich with each of the 3 drinks.", "Count: 18."], ["Draw a table: 6 sandwiches down, 3 drinks across.", "Count the cells."],
          "“First the sandwiches: 3 × 2 = 6. For each sandwich, 3 drinks: 6 × 3.”", "Do 2 sets first, then add the third.", [AR(3, 2), AR(6, 3)]),
    ],
    "exit": [
        S(["Use 4 red cubes and 5 blue cubes.", "Pair each red with each blue.", "Count: 20."], ["Draw a table: 4 rows, 5 columns."], "“For each bread, 5 fillings.”", EX, [AR(4, 5)]),
        S(["Pair 3 headbands with 5 clips: 15.", "Pair 2 headbands with 6 clips: 12."], ["Draw 3 rows of 5 and 2 rows of 6.", "Compare 15 and 12."], "“Multiply each, then compare.”", EX, [AR(3, 5), AR(2, 6)]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = _gd(**dict(_p["guide"], support=_s))

# Warm-up teacher wording, tools and support for each of the 4 boxes (26 Nov).
L["warm4_guides"] = [
    _gd(intro="In this box we multiply.", steps=["Read 6 × 7.", "Think 5 × 7 = 35.", "Add 1 more 7: 42."], point="6 × 7 is 5 sevens and 1 more seven.",
        ell="Frame: “6 × 7 = ___.”", tier2="Give a multiplication chart.", watch="Writing 13 (6 + 7). Response: “6 groups of 7.”",
        tools=[MC(6, 7), {"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}],
        support=S(["Make 6 rows of 7 counters.", "Count 5 rows: 35.", "Add 1 more row: 42."], ["Draw 6 rows of 7 dots.", "Ring 5 rows, then 1 row."],
                  "“5 × 7 = 35. 1 more 7 is 42.”", "Count in 7s on the chart.", [AR(6, 7)])),
    _gd(intro="In this box we read the time.", steps=["The short hand is just past 2.", "The long hand is on 5: count in 5s to 25.", "Circle 2:25."],
        point="The hour hand shows the hour; the minute hand on 5 is 25 minutes past.", ell="Frame: “It is ___ : ___.”", tier2="Give a clock to move the hands.",
        watch="Circling 5:10 (reads the hands the wrong way). Response: “The short hand is the hour.”", tools=[{"k": "clock", "time": "2:25"}],
        support=S(["Set a clock to 2:25.", "Count the minutes in 5s: 5, 10, 15, 20, 25."], ["Draw a clock.", "Write 5, 10, 15 ... by each number."],
                  "“Short hand: hour. Long hand: minutes.”", "Color the hour hand red.", [{"k": "clock", "time": "2:25"}])),
    _gd(intro="In this box we find the total of money.", steps=["The note is QR 1.", "Add the coins: 50 dh + 25 dh = 75 dh.", "Write QR 1 and 75 dh."],
        point="QR 1 is 100 dh. Count the riyals, then the dirhams.", ell="Frame: “It is QR 1 and ___ dh.”", tier2="Give play notes and coins.",
        watch="Writing 76. Response: “The note is QR 1. Count the coins in dh.”", tools=[{"k": "coins", "bills": [1], "coins": [50, 25]}],
        support=S(["Put out a QR 1 note, a 50 dh coin and a 25 dh coin.", "Count the coins: 50, 75."], ["Draw the note and the coins.", "Write 50 + 25 under the coins."],
                  "“Count the riyals, then the dirhams.”", "Count the coins first.", [{"k": "coins", "bills": [1], "coins": [50, 25]}])),
    _gd(intro="In this box we multiply 3 numbers.", steps=["2 × 3 = 6.", "6 × 5 = 30.", "Write 30."], point="Multiply 2 numbers first, then the next.",
        ell="Frame: “2 × 3 = 6. 6 × 5 = ___.”", tier2="Give a multiplication chart.", watch="Writing 10 (adds). Response: “Times, not add.”",
        tools=[AR(2, 3), MC(6, 5)],
        support=S(["Make 2 rows of 3 cubes: 6.", "Make 5 of these: 30."], ["Draw 5 boxes with 6 dots each.", "Count in 6s or 5s."],
                  "“2 × 3 = 6, then 6 × 5.”", "Try 2 × 5 = 10 first, then 10 × 3.", [AR(6, 5)])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [6]}, {"k": "multchart", "col": 7, "hit": [6, 7]}],
        [{"k": "clock", "time": "2:25"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 25, "show": "?", "answer": 25}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [5]}],
        [{"k": "coins", "bills": [1], "coins": [50, 25]}, {"k": "numberline", "from": 0, "to": 180, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 150, "+50"], [150, 175, "+25"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "dh"}, "pairs": [["QR 1 and 75 dh", "?"]], "answers": [175]}],
        [{"k": "array", "rows": 2, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 3, "ask": [2]}, {"k": "multchart", "col": 5, "hit": [6, 5]}],
    ],
    "prereq": [
        [{"k": "array", "rows": 3, "cols": 2, "showTotal": True}, {"k": "multchart", "col": 2, "hit": [3, 2]}, {"k": "equalgroups", "groups": 3, "each": 2, "total": "?", "answer": 6}],
        [{"k": "array", "rows": 5, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 4, "hit": [5, 4]}, {"k": "equalgroups", "groups": 5, "each": 4, "total": "?", "answer": 20}],
        [{"k": "array", "rows": 3, "cols": 2, "showTotal": True}, {"k": "multchart", "col": 2, "hit": [3, 2]}, {"k": "equalgroups", "groups": 3, "each": 2, "total": "?", "answer": 6}],
    ],
    "ido": [
        [{"k": "array", "rows": 3, "cols": 2, "showTotal": True}, {"k": "datatable", "rows": ["red", "blue", "green"], "cols": ["yellow", "orange"], "data": [["", ""], ["", ""], ["", ""]]}, {"k": "multchart", "col": 2, "hit": [3, 2]}],
        [{"k": "array", "rows": 3, "cols": 3, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [3, 3]}, {"k": "equalgroups", "groups": 3, "each": 3, "total": "?", "answer": 9}],
        [{"k": "array", "rows": 4, "cols": 2, "showTotal": True}, {"k": "datatable", "rows": ["vanilla", "mango", "lemon", "date"], "cols": ["honey", "berry"], "data": [["", ""], ["", ""], ["", ""], ["", ""]]}, {"k": "multchart", "col": 2, "hit": [4, 2]}],
    ],
    "wedo": [
        [{"k": "array", "rows": 2, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 4, "hit": [2, 4]}, {"k": "equalgroups", "groups": 2, "each": 4, "total": "?", "answer": 8}],
        [{"k": "array", "rows": 2, "cols": 3, "showTotal": True}, {"k": "datatable", "rows": ["thin", "thick"], "cols": ["cheese", "olive", "corn"], "data": [["", "", ""], ["", "", ""]]}, {"k": "multchart", "col": 3, "hit": [2, 3]}],
        [{"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "multchart", "col": 5, "hit": [3, 5]}, {"k": "equalgroups", "groups": 3, "each": 5, "total": "?", "answer": 15}],
        [{"k": "array", "rows": 5, "cols": 2, "showTotal": True}, {"k": "multchart", "col": 2, "hit": [5, 2]}, {"k": "equalgroups", "groups": 5, "each": 2, "total": "?", "answer": 10}],
    ],
    "youdo": [
        [{"k": "array", "rows": 2, "cols": 2, "showTotal": True}, {"k": "multchart", "col": 2, "hit": [2, 2]}, {"k": "equalgroups", "groups": 2, "each": 2, "total": "?", "answer": 4}],
        [{"k": "array", "rows": 2, "cols": 5, "showTotal": True}, {"k": "multchart", "col": 5, "hit": [2, 5]}, {"k": "equalgroups", "groups": 2, "each": 5, "total": "?", "answer": 10}],
        [{"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [4, 3]}, {"k": "equalgroups", "groups": 4, "each": 3, "total": "?", "answer": 12}],
        [{"k": "array", "rows": 6, "cols": 2, "showTotal": True}, {"k": "multchart", "col": 2, "hit": [6, 2]}, {"k": "equalgroups", "groups": 6, "each": 2, "total": "?", "answer": 12}],
        [{"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [4, 3]}, {"k": "equalgroups", "groups": 4, "each": 3, "total": "?", "answer": 12}],
        [{"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "multchart", "col": 6, "hit": [3, 6]}, {"k": "equalgroups", "groups": 3, "each": 6, "total": "?", "answer": 18}],
        [{"k": "array", "rows": 6, "cols": 2, "showTotal": True}, {"k": "multchart", "col": 2, "hit": [6, 2]}, {"k": "equalgroups", "groups": 6, "each": 2, "total": "?", "answer": 12}],
        [{"k": "array", "rows": 2, "cols": 3, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [2, 3]}, {"k": "equalgroups", "groups": 2, "each": 3, "total": "?", "answer": 6}],
        [{"k": "array", "rows": 2, "cols": 3, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [2, 3]}, {"k": "equalgroups", "groups": 2, "each": 3, "total": "?", "answer": 6}],
        [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 4, "hit": [3, 4]}, {"k": "equalgroups", "groups": 3, "each": 4, "total": "?", "answer": 12}],
        [{"k": "array", "rows": 5, "cols": 3, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [5, 3]}, {"k": "equalgroups", "groups": 5, "each": 3, "total": "?", "answer": 15}],
        [{"k": "multchart", "col": 5, "hit": [5, 2]}, {"k": "array", "rows": 5, "cols": 2, "showTotal": True}, {"k": "equalgroups", "groups": 5, "each": 2, "total": "?", "answer": 10}],
        [{"k": "array", "rows": 6, "cols": 3, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [6, 3]}, {"k": "equalgroups", "groups": 6, "each": 3, "total": "?", "answer": 18}],
    ],
    "exit": [
        [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "multchart", "col": 5, "hit": [4, 5]}, {"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20}],
        [{"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "multchart", "col": 5, "hit": [3, 5]}, {"k": "equalgroups", "groups": 3, "each": 5, "total": "?", "answer": 15}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}, {"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}),
        ({"k": "clock", "time": "2:25"}, {"k": "clock", "time": "2:25"}),
        ({"k": "coins", "bills": [1], "coins": [50, 25]}, {"k": "numberline", "from": 0, "to": 180, "step": 10, "labels": "ends", "jumps": [[0, 100, "+100"], [100, 150, "+50"], [150, 175, "+25"]], "label": "dh"}),
        ({"k": "array", "rows": 2, "cols": 3, "showTotal": True}, {"k": "array", "rows": 2, "cols": 3, "showTotal": True}),
    ],
    "prereq": [
        ({"k": "equalgroups", "groups": 3, "each": 2, "total": "?", "answer": 6}, {"k": "equalgroups", "groups": 3, "each": 2, "total": "?", "answer": 6}),
        ({"k": "equalgroups", "groups": 5, "each": 4, "total": "?", "answer": 20}, {"k": "array", "rows": 5, "cols": 4, "showTotal": True}),
        ({"k": "equalgroups", "groups": 3, "each": 2, "total": "?", "answer": 6}, {"k": "equalgroups", "groups": 3, "each": 2, "total": "?", "answer": 6}),
    ],
    "ido": [
        ({"k": "array", "rows": 3, "cols": 2, "showTotal": True}, {"k": "datatable", "rows": ["red", "blue", "green"], "cols": ["yellow", "orange"], "data": [["", ""], ["", ""], ["", ""]]}),
        ({"k": "array", "rows": 3, "cols": 3, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [3, 3]}),
        ({"k": "array", "rows": 4, "cols": 2, "showTotal": True}, {"k": "datatable", "rows": ["vanilla", "mango", "lemon", "date"], "cols": ["honey", "berry"], "data": [["", ""], ["", ""], ["", ""], ["", ""]]}),
    ],
    "wedo": [
        ({"k": "equalgroups", "groups": 2, "each": 4, "total": "?", "answer": 8}, {"k": "array", "rows": 2, "cols": 4, "showTotal": True}),
        ({"k": "array", "rows": 2, "cols": 3, "showTotal": True}, {"k": "datatable", "rows": ["thin", "thick"], "cols": ["cheese", "olive", "corn"], "data": [["", "", ""], ["", "", ""]]}),
        ({"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}),
        ({"k": "array", "rows": 5, "cols": 2, "showTotal": True}, {"k": "multchart", "col": 2, "hit": [5, 2]}),
    ],
    "youdo": [
        ({"k": "array", "rows": 2, "cols": 2, "showTotal": True}, {"k": "multchart", "col": 2, "hit": [2, 2]}),
        ({"k": "array", "rows": 2, "cols": 5, "showTotal": True}, {"k": "multchart", "col": 5, "hit": [2, 5]}),
        ({"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [4, 3]}),
        ({"k": "array", "rows": 6, "cols": 2, "showTotal": True}, {"k": "array", "rows": 6, "cols": 2, "showTotal": True}),
        ({"k": "multchart", "col": 3, "hit": [4, 3]}, {"k": "array", "rows": 4, "cols": 3, "showTotal": True}),
        ({"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "array", "rows": 3, "cols": 6, "showTotal": True}),
        ({"k": "array", "rows": 2, "cols": 3, "showTotal": True}, {"k": "multchart", "col": 2, "hit": [6, 2]}),
        ({"k": "array", "rows": 2, "cols": 3, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [2, 3]}),

        ({"k": "array", "rows": 2, "cols": 3, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [2, 3]}),
        ({"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 4, "hit": [3, 4]}),
        ({"k": "array", "rows": 5, "cols": 3, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [5, 3]}),
        ({"k": "multchart", "col": 2, "hit": [5, 2]}, {"k": "array", "rows": 5, "cols": 2, "showTotal": True}),
        ({"k": "array", "rows": 3, "cols": 2, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [6, 3]}),
    ],
    "exit": [
        ({"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "multchart", "col": 5, "hit": [4, 5]}),
        ({"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "multchart", "col": 5, "hit": [3, 5]}),
    ],
})

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
