"""Kindergarten · Sort into categories, count each group and find the total.
Custom CCSS lesson #2 (K.MD.B.3 classify objects into categories, count the number in each and sort by count;
K.CC.B.5 count to answer "how many?" up to 20). No White Rose step exists.
Sources: the CCSS standards and their Essential Elements from the site data: EE.K.MD.3 (classify objects by attributes,
e.g. big / small) and EE.K.CC.6 (count out up to 3 objects from a larger set, one number name for each object), used
for the Tier 2 access notes. Pictures are our own: a mixed mat of objects, sorting hoops and a count table."""
import svg
from lessons import _gd
from defs._k_w09 import trk
from defs._cc_b1 import obj, W, cstack, w4, jumble, ctable, hoops, row, fr, frs, choices, vis, big, RED, YEL, BLU, GRN

# QA g6 (MD test Q5): one mixed row to sort by coloring (white pictures), then count each kind and the total
CB = W(svg._svg(4 * 100 + 10, 210, "".join(obj(k, 55 + (i % 4) * 100 + (50 if i >= 4 else 0), 55 + (i // 4) * 100, 80, "white")
                                           for i, k in enumerate(["car", "ball", "ball", "car", "ball", "car", "ball"]))))
TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'
A, B_, C = ("apple", None), ("ball", YEL), ("car", RED)


def mix(*groups, cols=5, seed=3, s=46, cell=60):
    """a mixed mat from (item, count) pairs, shuffled the same way every build."""
    import random
    items = [(it if isinstance(it, tuple) else (it, None)) for it, n in groups for _ in range(n)]
    random.Random(seed).shuffle(items)
    return jumble(items, cols_=cols, seed=seed, s=s, cell=cell)


def MT(mat, rows):
    """a mixed mat with a small count table beside it (a picture of each group, a box for each, then the total)."""
    return svg.side_by_side(mat, ctable([(k[0] if isinstance(k, tuple) else k, k[1] if isinstance(k, tuple) else c, None) for k, c, *_ in rows], total=True, h=54, cw=(96, 84), head=("", "Count")), gap=20)


def HT(groups, labels=None, w=200, h=150, s=42, per=3):
    """sorted hoops with a box under each hoop and a total box under them."""
    import re as _re
    hp = hoops(groups, labels=labels, w=w, h=h, s=s, per=per)
    HW = float(_re.search(r'width="([\d.]+)"', hp).group(1)); HH = float(_re.search(r'height="([\d.]+)"', hp).group(1))
    inner = _re.sub(r'^<svg[^>]*>|</svg>$', '', hp)
    body = f'<svg x="0" y="0" width="{HW}" height="{HH}">{inner}</svg>'
    y = HH + 8
    for n in range(len(groups)):
        cx = 6 + w / 2 + n * (w + 24)
        body += f'<rect x="{cx-30}" y="{y}" width="60" height="58" rx="6" fill="white" stroke="#222" stroke-width="2.6"/>'
    y2 = y + 74
    body += (f'<text x="{HW/2-12}" y="{y2+40}" font-family="Andika, sans-serif" font-size="30" font-weight="700" text-anchor="end">Total</text>'
             f'<rect x="{HW/2}" y="{y2}" width="66" height="60" rx="6" fill="white" stroke="#222" stroke-width="2.6"/>')
    return W(svg._svg(round(HW), round(y2 + 64), body))


W4, WARM = w4([
    dict(q=big("3 + 2 = {B}"), a="5", slide="3 + 2 = ___", strand="Add", when="fluency", calc=True),
    dict(q=f'Circle the <b>bigger</b> number.{choices([12, 18])}', a="18", slide="Circle the bigger number: 12 or 18.", strand="Compare", when="last term"),
    dict(q=f'Count backwards.{vis(trk([15, 14, 13, None], cell=56, h=56, fs=30))}', a="12", slide="Count backwards: 15, 14, 13, ___", strand="Counting", when="last month"),
    dict(q=f'Count. How many?{vis(svg.frames(1, 6, cell=20))}{big("{B}")}', a="16", slide="1 full ten frame and 6 more. How many?", strand="Place value", when="last week"),
])

L = dict(
    id="K_Sort_count_find_total", warm_h=30, check_h=46,
    tools=["counters", "tenframe", "hundred", "numberline"],
    grade="Kindergarten",
    title="Sort into categories, count each group and find the total",
    ican="I can sort things into groups, count each group and find the total.",
    ccss="K.MD.B.3, K.CC.B.5",
    wrm="Custom CCSS lesson · #2",
    warm_domains=["Add", "Compare", "Counting", "Place value"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Count. How many?{vis(row("bear", 6, s=34))}{big("{B}")}', a="6", slide="Count the bears. How many?"),
        dict(q=f'Circle the one that is <b>not</b> an apple.{vis(svg.side_by_side(row("apple", 2, s=40), row("car", 1, s=40, col=BLU), row("apple", 1, s=40), gap=6))}',
             a="the car", slide="Circle the one that is not an apple."),
        dict(q=f'Count all.{vis(row("ball", 3, s=34, col=YEL, add=2))}{big("{B}")}', a="5", slide="3 balls and 2 balls. How many in all?"),
    ],
    intro=dict(
        vocab=[("sort", "put the same things together"), ("group", "things that are the same"), ("total", "how many in all")],
        svg=hoops([[A] * 3, [C] * 2], labels=["apples", "cars"], w=210, h=150, s=44),
        rule="Sort the things. Count each group. Add the groups to find the total.",
        stem="There are ___ apples. There are ___ cars. The total is ___.",
    ),
    ido=[
        dict(prompt="Count each group. Find the total.", svg=MT(mix((A, 3), (C, 2), cols=3), [("apple", None, "apples"), ("car", RED, "cars")]),
             a="apples 3, cars 2, total 5",
             notes="DO: Touch each apple and tick it: 1, 2, 3. Then the cars: 1, 2. SAY: “There are 3 apples. There are 2 cars. The total is 5.”"),
        dict(prompt="Count each group. Find the total.", svg=HT([[("ball", RED)] * 4, [("ball", BLU)] * 3], labels=["red", "blue"], w=200, h=150, s=42), a="red 4, blue 3, total 7",
             notes="SAY: “These are sorted by color.” Count each hoop. Count on for the total: 4, then 5, 6, 7."),
    ],
    wedo=[
        dict(prompt="Count each color. Find the total.", svg=MT(mix((("star", YEL), 5), (("star", RED), 3), cols=3, s=44, cell=58), [("star", YEL, "yellow"), ("star", RED, "red")]), a="yellow 5, red 3, total 8",
             notes="Partners: A counts the yellow stars, B counts the red stars. Together: count all for the total."),
        dict(prompt="Count each group. Find the total.", svg=HT([[("cookie", None)] * 6, [("ball", GRN)] * 4], labels=["cookies", "balls"], w=210, h=160, s=40), a="cookies 6, balls 4, total 10",
             notes="ASK: “Which group has more?” (cookies). Count on from 6 for the total: 7, 8, 9, 10."),
        dict(prompt="Count each group. Circle the group with fewer.", svg=hoops([[("car", BLU)] * 4, [("bear", None)] * 6], labels=["cars", "bears"], w=210, h=160, s=40),
             work=choices(["cars", "bears"]), a="cars (4 is fewer than 6)",
             notes="Count each group. ASK: “4 or 6: which is fewer?” Line up the cars and bears to check."),
        dict(prompt="Circle the one in the wrong group.", svg=hoops([[A, A, ("ball", YEL), A], [C, C, C]], labels=["apples", "cars"], w=210, h=150, s=42),
             a="the ball in the apples hoop",
             notes="ASK: “Is every thing in this hoop an apple?” Point to each one and say its name."),
    ],
    youdo=[
        dict(stars=1, prompt="Count each group. Find the total.", svg=MT(mix((A, 3), (("ball", YEL), 2), cols=3), [("apple", None, "apples"), ("ball", YEL, "balls")]), a="apples 3, balls 2, total 5"),
        dict(stars=1, prompt="Count each group. Find the total.", svg=HT([[("frog", None)] * 4, [("bird", None)] * 2], labels=["frogs", "birds"], w=200, h=150, s=42), a="frogs 4, birds 2, total 6"),
        dict(stars=1, wide=True, prompt="Color the cars red. Color the balls blue. Count each group. Find the total.", svg=CB,
             work=fr("{S} cars") + fr("{S} balls") + fr("Total: {S}"), a="cars 3, balls 4, total 7"),
        dict(stars=2, prompt="Count each group. Find the total.", svg=MT(mix(("bear", 3), (("ball", YEL), 4), (C, 2), cols=3, s=44, cell=58), [("bear", None, "bears"), ("ball", YEL, "balls"), ("car", RED, "cars")]), a="bears 3, balls 4, cars 2, total 9"),
        dict(stars=2, prompt="Count each group. Circle the group with more.", svg=hoops([[("balloon", None)] * 5, [("banana", None)] * 7], labels=["balloons", "bananas"], w=220, h=170, s=40, per=4),
             work=choices(["balloons", "bananas"]), a="bananas (7 is more than 5)"),
        dict(stars=2, prompt="Count each group. Find the total.", svg=HT([[("cookie", None)] * 7, [("star", None)] * 5], labels=["cookies", "stars"], w=220, h=170, s=40, per=4), a="cookies 7, stars 5, total 12"),
        dict(stars=3, prompt="Circle the one in the wrong group.", svg=hoops([[("dog", None)] * 3, [("cat", None), ("cat", None), ("dog", None), ("cat", None)]], labels=["dogs", "cats"], w=210, h=150, s=42),
             a="the dog in the cats hoop"),
        dict(stars=3, prompt="Count each group. Find the total.", svg=MT(mix((A, 5), (("pear", None), 4), (("orange", None), 3), cols=3, s=42, cell=56), [("apple", None, "apples"), ("pear", None, "pears"), ("orange", None, "oranges")]),
             a="apples 5, pears 4, oranges 3, total 12"),
    ],
    exit=[
        dict(wide=True, prompt="Count each group. Find the total.", svg=MT(mix((("ball", RED), 4), (("bear", None), 3), cols=4, seed=5), [("ball", RED), ("bear", None)]),
             a="balls 4, bears 3, total 7"),
        dict(wide=True, prompt="Count each group. Find the total.", svg=HT([[("frog", None)] * 5, [("cat", None)] * 3], labels=["frogs", "cats"], w=210, h=150, s=42), a="frogs 5, cats 3, total 8"),
    ],
)
L["student_intro"] = "In this lesson we will sort things into groups, count each group and find the total."

L["guide_src"] = "Awsaj custom guide (Guide D format) · K.MD.B.3, K.CC.B.5"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We sort things into groups that are the same, count each group, and add the groups to find the total: “There are ___ apples. There are ___ cars. The total is ___.”</p>
<div class="dnm"><b>Do not miss:</b> count one group at a time and tick each object as you count it, so nothing is counted twice or missed.</div>
<h4>Key model</h4><p>A mixed mat of objects, sorting hoops and a count table with a total row.</p>
<h4>Avoid</h4><p>Picture graphs and tally marks (later grades). Totals over 20.</p>
<h4>Standards and EE</h4><p>K.MD.B.3, K.CC.B.5. EE.K.MD.3: classify objects by attributes (big / small, heavy / light). EE.K.CC.6: count out up to 3 objects from a larger set, one number name for each object.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add, compare, counting, place value.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count a set of 6.</li><li>See which one is different.</li><li>Count all of two sets: 3 and 2.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot count a set of 6 one by one, practice touch-and-count first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>sort</b> = put the same things together</li><li><b>group</b> = things that are the same</li><li><b>total</b> = how many in all</li></ul>
<h4>Teacher words</h4><ul><li>“Is it the same? Put it with its group.”</li><li>“Count one group. Tick each one.”</li><li>“Add the groups. What is the total?”</li></ul>
<h4>Routine</h4><p>Sort real objects first (hoops on the carpet), then the picture. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Sort a mat of 2 kinds; tick and count each kind; write the total.</li><li>Count sorted hoops (by color).</li></ol>
<h4>Watch for</h4><ul><li><b>Counts an object twice:</b> “Tick it when you count it.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A sorts a handful of real objects into hoops. B counts each hoop and says the total. Swap.</p>
<h4>Watch for</h4><ul><li><b>Writes the last group as the total:</b> “The total is all the groups together.”</li><li><b>Puts a thing in the wrong hoop:</b> “Say its name. Is it the same?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters and a hundred square on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: two-group mats and hoops with a total. Leave the 3-group mats and the wrong-group problem until counting is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Balls 4, bears 3, total 7. Shows: sorts, counts each group, finds the total.</li><li>Frogs 5, cats 3, total 8. Shows: counts sorted groups and adds them.</li></ul>
<h4>Show call</h4><p>Show a table with 3 apples, 2 cars, total 3. “Is the total right? How do you know?” (No: 3 and 2 is 5.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ ___. There are ___ ___. The total is ___.”</p><h4>Support</h4><p>Real objects and hoops; a counter to put on each object. EE access: sort big and small objects; count out 3 from a larger set.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Help: fingers for 3 + 2; find 12 and 18 on a hundred square; count back on a number track; count the full ten frame as 10.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count 6 bears.", steps=["Touch each bear.", "Say one number for each bear.", "Write 6."],
        tools=[{"k": "counters", "n": 6}], point="Count a set of 6.", say="“Touch and count.”", ell="Frame: “There are 6 bears.”", tier2="EE access: count out 3 bears first, then all 6.",
        watch="Counting a bear twice. Response: “Touch each bear once.”", stuck="Gate: practice touch-and-count with real objects first."),
    _gd(intro="In this problem we find the one that is not an apple.", steps=["Say the name of each one.", "Find the car.", "Circle the car."],
        point="See what is different.", say="“Which one is not the same?”", ell="Teach “same” and “not the same” with gestures.", tier2="Use 3 real apples and a toy car.",
        watch="Circling an apple. Response: “Say its name. Apple, apple, car.”"),
    _gd(intro="In this problem we count 3 balls and 2 balls.", steps=["Count 3 balls.", "Count on 2 more: 4, 5.", "Write 5."], tools=[{"k": "counters", "n": 5}],
        point="Count all of two sets.", say="“How many in all?”", ell="Frame: “3 and 2 is 5.”", tier2="Use 5 cubes in two colors.", watch="Writing 2 or 3. Response: “Count all the balls.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: sort, group and total.", point="Sort first, then count each group, then add the groups.",
                       ell="Pre-teach 3 words: sort, group, total. Act them out with real objects and hoops.",
                       student="“There are ___ apples. There are ___ cars. The total is ___.” Rehearse: choral, partner, on your own.",
                       tier2="EE access: sort real objects by one attribute (big / small) before the pictures.")
TALLY = [{"k": "counters", "n": 5}, {"k": "tenframe", "count": 5}]
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we sort apples and cars.", steps=["Tick each apple as you count: 3.", "Tick each car as you count: 2.", "Write 3 and 2 in the table.", "Count all: the total is 5."],
        tools=[{"k": "counters", "n": 5}, {"k": "tenframe", "count": 5}], point="Sort, count each group, find the total.", say="“One group at a time. Tick each one.”",
        student="“There are 3 apples. There are 2 cars. The total is 5.”", ell="Point to each word in the table as you read it.", tier2="Sort real apples and cars on a mat first.",
        watch="Counting the whole mat for each row. Response: “Count only the apples.”"),
    _gd(intro="In this problem the balls are sorted by color.", steps=["Count the red balls: 4.", "Count the blue balls: 3.", "Count on from 4: 5, 6, 7.", "Write the total: 7."],
        tools=[{"k": "counters", "n": 7}, {"k": "tenframe", "count": 7}], point="Sort by color; count on for the total.", say="“Start at 4. Count on 3.”",
        student="“There are 4 red. There are 3 blue. The total is 7.”", ell="Name the colors together: red, blue.", tier2="Use red and blue counters on a ten frame.",
        watch="Writing 3 for the total. Response: “The total is both hoops.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we sort stars by color.", steps=["Count the yellow stars: 5.", "Count the red stars: 3.", "Count on from 5: 6, 7, 8.", "Write the total: 8."],
        tools=[{"k": "counters", "n": 8}, {"k": "tenframe", "count": 8}], point="Sort by color.", say="“Same color, same group.”", student="“There are 5 yellow. There are 3 red. The total is 8.”",
        ell="Partners say the stem together.", tier2="Give yellow and red counters to sort.", watch="Writing the colors the wrong way round. Response: “Read the row: yellow.”"),
    _gd(intro="In this problem we count cookies and balls.", steps=["Count the cookies: 6.", "Count the balls: 4.", "Count on from 6: 7, 8, 9, 10.", "Write the total: 10."],
        tools=[{"k": "tenframe", "count": 10}, {"k": "counters", "n": 10}], point="Count each hoop; find the total.", say="“Start at 6. Count on 4.”", student="“The total is 10.”",
        ell="Frame: “There are 6 cookies.”", tier2="Fill a ten frame: 6 one color, 4 another.", watch="Starting again from 1. Response: “Start at 6. Count on.”"),
    _gd(intro="In this problem we find the group with fewer.", steps=["Count the cars: 4.", "Count the bears: 6.", "4 is fewer than 6.", "Circle cars."],
        tools=[{"k": "counters", "n": 6}], point="Compare the groups.", say="“Which group has fewer?”", student="“There are fewer cars.”", ell="Gesture: small hands for fewer.",
        tier2="Line up cars and bears one to one.", watch="Circling bears (more). Response: “Fewer means not as many.”"),
    _gd(intro="In this problem we check how Tiny sorted.", steps=["Say the name of each thing in the apples hoop.", "Find the ball.", "Circle the ball."],
        point="Check a sort.", say="“Is every one an apple?”", student="“The ball is in the wrong group.”", ell="Frame: “The ___ is in the wrong group.”",
        tier2="Forced choice: point to the ball or an apple.", watch="Circling an apple. Response: “Say its name. Is it an apple?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we sort apples and balls.", steps=["Tick and count the apples: 3.", "Tick and count the balls: 2.", "Count all: 5."], tools=[{"k": "counters", "n": 5}],
        point="★ Sort 2 groups.", tell="“Tick each one when you count it.”", ell="Frame: “There are 3 apples.”", tier2="Put a counter on each apple.", watch="Counting all for apples. Response: “Count only the apples.”"),
    _gd(intro="In this problem we count frogs and birds.", steps=["Count the frogs: 4.", "Count the birds: 2.", "Count on from 4: 5, 6."], tools=[{"k": "counters", "n": 6}],
        point="★ Count each hoop; find the total.", tell="“Start at 4. Count on.”", ell="Frame: “The total is 6.”", tier2="Use 6 cubes.", watch="Writing 2 for the total. Response: “The total is both hoops.”"),
    _gd(intro="In this problem we sort by coloring: cars red, balls blue.", steps=["Color each car red.", "Color each ball blue.", "Count the red: 3 cars. Count the blue: 4 balls.", "Count all: 7."], tools=[{"k": "counters", "n": 7}],
        point="★ Coloring sorts the row: each color is one group, so we can count each group and then the total.", tell="“Color first. Then count each color.”", ell="Name the cars and balls first; point to each.", tier2="Put a red or blue cube on each picture first.", watch="Coloring a ball red. Response: “Is it a car? Cars are red.”"),
    _gd(intro="In this problem we sort 3 kinds.", steps=["Tick and count the bears: 3.", "The balls: 4.", "The cars: 2.", "Count all: 9."], tools=[{"k": "counters", "n": 9}, {"k": "tenframe", "count": 9}],
        point="★★ Sort 3 groups.", tell="“One kind at a time.”", ell="Say each name first.", tier2="Cover the mat; show one kind at a time.", watch="Missing one. Response: “Is every one ticked?”"),
    _gd(intro="In this problem we find the group with more.", steps=["Count the balloons: 5.", "Count the bananas: 7.", "7 is more than 5.", "Circle bananas."], tools=[{"k": "counters", "n": 7}],
        point="★★ Compare groups.", tell="“Count first. Then compare.”", ell="Frame: “There are more bananas.”", tier2="Line them up one to one.", watch="Circling balloons. Response: “Which number is bigger: 5 or 7?”"),
    _gd(intro="In this problem we count cookies and stars.", steps=["Count the cookies: 7.", "Count the stars: 5.", "Count on from 7: 8, 9, 10, 11, 12."], tools=[{"k": "hundred", "end": 20}, {"k": "counters", "n": 12}],
        point="★★ Total to 20.", tell="“Start at 7. Count on 5.”", ell="Frame: “The total is 12.”", tier2="Use 2 ten frames.", watch="Writing 11. Response: “Count on again, one finger each.”"),
    _gd(intro="In this problem we find the one in the wrong group.", steps=["Say the name of each one in each hoop.", "Find the dog in the cats hoop.", "Circle it."],
        point="★★★ Check a sort.", tell="“Is every one the same?”", ell="Frame: “The dog is in the wrong group.”", tier2="Forced choice: dog or cat.",
        watch="Circling a dog in the dogs hoop. Response: “Look at the cats hoop.”", reveals="Checks a sort by attribute. Skip if overloaded."),
    _gd(intro="In this problem we sort apples, pears and oranges.", steps=["Tick and count the apples: 5.", "The pears: 4.", "The oranges: 3.", "Count all: 12."],
        tools=[{"k": "counters", "n": 12}, {"k": "hundred", "end": 20}], point="★★★ Sort 3 groups; total to 20.", tell="“Tick each fruit when you count it.”",
        ell="Teach pear and orange with the picture.", tier2="Give 12 counters, one for each fruit.", watch="Mixing pears and apples. Response: “Look at the shape and color.”", reveals="Sorts 3 groups and counts to 12. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we sort balls and bears.", steps=["Count the balls: 4.", "Count the bears: 3.", "Count all: 7."], tools=[{"k": "counters", "n": 7}],
        point="Sort, count each group, find the total.", reveals="4, 3, total 7.", ell="Read the prompt aloud.", tier2="Allow a counter on each object.", watch="Total 4 or 3. Note it for tomorrow."),
    _gd(intro="In this problem we count frogs and cats.", steps=["Count the frogs: 5.", "Count the cats: 3.", "Count all: 8."], tools=[{"k": "counters", "n": 8}],
        point="Count sorted groups; find the total.", reveals="5, 3, total 8.", ell="Read the prompt aloud.", tier2="Allow fingers.", watch="Recounting from 1. Note it; teach count on tomorrow."),
]): p["guide"] = g

# QA (g6): keep the coloring sort (MD test Q5) on a sheet: the last ★ that moves is the one the Extra cap drops
L["youdo"][1], L["youdo"][2] = L["youdo"][2], L["youdo"][1]

# ---------- CCSS test gap (K MD test Q5): sort ONE mixed row by coloring, then count each kind and the total (branch tgaps) ----------
from defs._tgaps import vehicles_row
_p = dict(stars=2, prompt="Color the cars red. Color the boats blue. Count each group.",
          svg=vehicles_row("cbbcbcb"), work=frs("Cars {B} Boats {B}", "In all {B}"),
          a="Cars 3, boats 4, in all 7",
          guide=_gd(intro="In this problem the cars and boats are mixed up in one row. We sort them by coloring.",
              point="★★ This is the test format: coloring sorts the row into 2 groups. Each thing gets one color, so we can count each group "
                    "and no thing is counted twice. The 2 groups together are all the things: 3 and 4 make 7.",
              steps=["Point to each picture: “car” or “boat”?", "Color every car red.", "Color every boat blue.",
                     "Count the red ones: 3. Write 3.", "Count the blue ones: 4. Write 4.", "Count them all: 7. Write 7."],
              tools=[{"k": "counters", "n": 7}, {"k": "tenframe", "count": 7}],
              tell="“Color first. Then count one color at a time.”",
              ell="Point and name each picture first: “car”, “boat”. Frame: “There are ___ cars.”",
              tier2="Put a red counter on each car and a blue counter on each boat. Then color.",
              watch="Counting a car again with the boats. Response: “Touch only the red ones. Say one number for each.”"))
L["youdo"].insert(3, _p)   # the first ★★ always stays on the main sheet

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False

# R7 (page cap: K pictures stay full size, so the I Do model is on the slides only)
L["ido"][0]["sheet"] = False
