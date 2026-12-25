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
    dict(q=f'Count backward.{vis(trk([15, 14, 13, None], cell=56, h=56, fs=30))}', a="12", slide="Count backward: 15, 14, 13, ___", strand="Counting", when="last month"),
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
             notes="DO: Touch each apple and check it off: 1, 2, 3. Then the cars: 1, 2. SAY: “There are 3 apples. There are 2 cars. The total is 5.”"),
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
        dict(stars=2, wide=True, prompt="Count each group. Circle the group with more.", svg=hoops([[("balloon", None)] * 5, [("banana", None)] * 7], labels=["balloons", "bananas"], w=260, h=200, s=54, per=4),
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

L["guide_src"] = "Our custom guide (Guide D format) · K.MD.B.3, K.CC.B.5"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We sort things into groups that are the same, count each group, and add the groups to find the total: “There are ___ apples. There are ___ cars. The total is ___.”</p>
<div class="dnm"><b>Do not miss:</b> count one group at a time and check off each object as you count it, so nothing is counted twice or missed.</div>
<h4>Key model</h4><p>A mixed mat of objects, sorting hoops and a count table with a total row.</p>
<h4>Avoid</h4><p>Picture graphs and tally marks (later grades). Totals over 20.</p>
<h4>Standards and EE</h4><p>K.MD.B.3, K.CC.B.5. EE.K.MD.3: classify objects by attributes (big / small, heavy / light). EE.K.CC.6: count out up to 3 objects from a larger set, one number name for each object.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add, compare, counting, place value.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count a set of 6.</li><li>See which one is different.</li><li>Count all of two sets: 3 and 2.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot count a set of 6 one by one, practice touch-and-count first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>sort</b> = put the same things together</li><li><b>group</b> = things that are the same</li><li><b>total</b> = how many in all</li></ul>
<h4>Teacher words</h4><ul><li>“Is it the same? Put it with its group.”</li><li>“Count one group. Check off each one.”</li><li>“Add the groups. What is the total?”</li></ul>
<h4>Routine</h4><p>Sort real objects first (hoops on the carpet), then the picture. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Sort a mat of 2 kinds; check and count each kind; write the total.</li><li>Count sorted hoops (by color).</li></ol>
<h4>Watch for</h4><ul><li><b>Counts an object twice:</b> “Check it off when you count it.”</li></ul>""",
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
    _gd(intro="In this problem we sort apples and cars.", steps=["Check off each apple as you count: 3.", "Check off each car as you count: 2.", "Write 3 and 2 in the table.", "Count all: the total is 5."],
        tools=[{"k": "counters", "n": 5}, {"k": "tenframe", "count": 5}], point="Sort, count each group, find the total.", say="“One group at a time. Check off each one.”",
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
        ell="Partners say the stem together.", tier2="Give yellow and red counters to sort.", watch="Writing the colors the wrong way around. Response: “Read the row: yellow.”"),
    _gd(intro="In this problem we count cookies and balls.", steps=["Count the cookies: 6.", "Count the balls: 4.", "Count on from 6: 7, 8, 9, 10.", "Write the total: 10."],
        tools=[{"k": "tenframe", "count": 10}, {"k": "counters", "n": 10}], point="Count each hoop; find the total.", say="“Start at 6. Count on 4.”", student="“The total is 10.”",
        ell="Frame: “There are 6 cookies.”", tier2="Fill a ten frame: 6 one color, 4 another.", watch="Starting again from 1. Response: “Start at 6. Count on.”"),
    _gd(intro="In this problem we find the group with fewer.", steps=["Count the cars: 4.", "Count the bears: 6.", "4 is fewer than 6.", "Circle cars."],
        tools=[{"k": "counters", "n": 6}], point="Compare the groups.", say="“Which group has fewer?”", student="“There are fewer cars.”", ell="Gesture: small hands for fewer.",
        tier2="Line up cars and bears one to one.", watch="Circling bears (more). Response: “Fewer means not as many.”"),
    _gd(intro="In this problem we check how Bilal sorted.", steps=["Say the name of each thing in the apples hoop.", "Find the ball.", "Circle the ball."],
        point="Check a sort.", say="“Is every one an apple?”", student="“The ball is in the wrong group.”", ell="Frame: “The ___ is in the wrong group.”",
        tier2="Forced choice: point to the ball or an apple.", watch="Circling an apple. Response: “Say its name. Is it an apple?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we sort apples and balls.", steps=["Check and count the apples: 3.", "Check and count the balls: 2.", "Count all: 5."], tools=[{"k": "counters", "n": 5}],
        point="★ Sort 2 groups.", tell="“Check off each one when you count it.”", ell="Frame: “There are 3 apples.”", tier2="Put a counter on each apple.", watch="Counting all for apples. Response: “Count only the apples.”"),
    _gd(intro="In this problem we count frogs and birds.", steps=["Count the frogs: 4.", "Count the birds: 2.", "Count on from 4: 5, 6."], tools=[{"k": "counters", "n": 6}],
        point="★ Count each hoop; find the total.", tell="“Start at 4. Count on.”", ell="Frame: “The total is 6.”", tier2="Use 6 cubes.", watch="Writing 2 for the total. Response: “The total is both hoops.”"),
    _gd(intro="In this problem we sort by coloring: cars red, balls blue.", steps=["Color each car red.", "Color each ball blue.", "Count the red: 3 cars. Count the blue: 4 balls.", "Count all: 7."], tools=[{"k": "counters", "n": 7}],
        point="★ Coloring sorts the row: each color is one group, so we can count each group and then the total.", tell="“Color first. Then count each color.”", ell="Name the cars and balls first; point to each.", tier2="Put a red or blue cube on each picture first.", watch="Coloring a ball red. Response: “Is it a car? Cars are red.”"),
    _gd(intro="In this problem we sort 3 kinds.", steps=["Check and count the bears: 3.", "The balls: 4.", "The cars: 2.", "Count all: 9."], tools=[{"k": "counters", "n": 9}, {"k": "tenframe", "count": 9}],
        point="★★ Sort 3 groups.", tell="“One kind at a time.”", ell="Say each name first.", tier2="Cover the mat; show one kind at a time.", watch="Missing one. Response: “Is every one checked?”"),
    _gd(intro="In this problem we find the group with more.", steps=["Count the balloons: 5.", "Count the bananas: 7.", "7 is more than 5.", "Circle bananas."], tools=[{"k": "counters", "n": 7}],
        point="★★ Compare groups.", tell="“Count first. Then compare.”", ell="Frame: “There are more bananas.”", tier2="Line them up one to one.", watch="Circling balloons. Response: “Which number is bigger: 5 or 7?”"),
    _gd(intro="In this problem we count cookies and stars.", steps=["Count the cookies: 7.", "Count the stars: 5.", "Count on from 7: 8, 9, 10, 11, 12."], tools=[{"k": "hundred", "window": [1, 20], "shade": [12]}, {"k": "counters", "n": 12}],
        point="★★ Total to 20.", tell="“Start at 7. Count on 5.”", ell="Frame: “The total is 12.”", tier2="Use 2 ten frames.", watch="Writing 11. Response: “Count on again, one finger each.”"),
    _gd(intro="In this problem we find the one in the wrong group.", steps=["Say the name of each one in each hoop.", "Find the dog in the cats hoop.", "Circle it."],
        point="★★★ Check a sort.", tell="“Is every one the same?”", ell="Frame: “The dog is in the wrong group.”", tier2="Forced choice: dog or cat.",
        watch="Circling a dog in the dogs hoop. Response: “Look at the cats hoop.”", reveals="Checks a sort by attribute. Skip if overloaded."),
    _gd(intro="In this problem we sort apples, pears and oranges.", steps=["Check and count the apples: 5.", "The pears: 4.", "The oranges: 3.", "Count all: 12."],
        tools=[{"k": "counters", "n": 12}, {"k": "hundred", "window": [1, 20], "shade": [12]}], point="★★★ Sort 3 groups; total to 20.", tell="“Check off each fruit when you count it.”",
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
              point="★★ This is the assessment format: coloring sorts the row into 2 groups. Each thing gets one color, so we can count each group "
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

# ---- 26 Nov: Visual / concrete support card on every problem, warm-up teacher wording and tools (QA qw7)
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


def OBJ(*items):
    """picture counters, one group a (kind, n, color) triple."""
    return {"k": "objects", "items": [dict(kind=k, n=n, color=c) if c else dict(kind=k, n=n) for k, n, c in items]}


TFR = lambda a, b: {"k": "tenframe", "count": a + b} if a + b <= 10 else {"k": "tenframe", "frames": 2, "count": 10, "count2": a + b - 10}
DC = lambda a, b: {"k": "dotcards", "n": a + b, "layout": "frame", "parts": [a, b]}
NT = lambda a, b, **k: {"k": "numbertrack", "from": a, "to": b, **k}

# problems with no tool yet: pre-load one (tools row first in the note)
for sec, i, t in [("prereq", 1, [OBJ(("apple", 3, "red"), ("car", 1, "blue"))]), ("wedo", 3, [OBJ(("apple", 3, "red"), ("ball", 1, "yellow"), ("car", 3, "red"))]),
                  ("youdo", 7, [OBJ(("cube", 3, "brown"), ("cube", 3, "orange"), ("cube", 1, "brown"))])]:
    L[sec][i]["guide"] = _gd(tools=t) + str(L[sec][i]["guide"])

add_support(L, {
    "prereq": [
        S(["Put 6 teddies or counters in a row.", "Move each one as you count: 1 to 6."], ["Draw 6 dots.", "Check off each dot as you count."], "“The last number tells how many: 6.”", [OBJ(("teddy", 6, None))]),
        S(["Put 3 apples and 1 toy car on the table.", "Name each one. Pick up the car."], ["Draw the 4 things.", "Ring the one that is not the same."], "“Apple, apple, car, apple. The car is not an apple.”",
          [OBJ(("apple", 3, "red"), ("car", 1, "blue"))]),
        S(["Put 3 yellow cubes and 2 yellow cubes.", "Push them together. Count all: 5."], ["Draw 3 dots and 2 dots.", "Count on from 3: 4, 5."], "“3 and 2 more is 5.”", [OBJ(("ball", 3, "yellow"), ("ball", 2, "yellow")), DC(3, 2)]),
    ],
    "ido": [
        S(["Put apples and cars on a mat, mixed up.", "Move the apples to one hoop, the cars to another.", "Count each hoop: 3 and 2. Count all: 5."], ["Draw 2 rings. Draw 3 dots in one, 2 in the other.", "Count all the dots: 5."],
          "“Sort, count each group, then count them all.”", [OBJ(("apple", 3, "red"), ("car", 2, "red")), DC(3, 2)]),
        S(["Put 4 red and 3 blue counters in 2 hoops.", "Count red: 4. Count on the blue: 5, 6, 7."], ["Draw 4 red dots and 3 blue dots on a ten frame.", "Count all: 7."],
          "“Start at 4. Count on 3 more: 7.”", [OBJ(("ball", 4, "red"), ("ball", 3, "blue")), DC(4, 3)]),
    ],
    "wedo": [
        S(["Put 5 yellow and 3 red counters, mixed.", "Sort them by color. Count each: 5 and 3.", "Count on from 5: 6, 7, 8."], ["Draw a ten frame: 5 yellow on top, 3 red below.", "Count all: 8."],
          "“Same color, same group. 5 and 3 is 8.”", [OBJ(("star", 5, "yellow"), ("star", 3, "red")), DC(5, 3)]),
        S(["Put 6 brown cubes (cookies) and 4 green cubes (balls).", "Count each. Count on from 6: 7, 8, 9, 10."], ["Draw a ten frame: 6 dots, then 4 more.", "The frame is full: 10."],
          "“6 and 4 fill the ten frame: 10.”", [OBJ(("cube", 6, "brown"), ("ball", 4, "green")), DC(6, 4)]),
        S(["Make a line of 4 cars and a line of 6 teddies.", "Match them one to one.", "Cars run out first: fewer."], ["Draw 4 dots above 6 dots.", "Join pairs. Ring the row with fewer."],
          "“4 is fewer than 6. The cars run out first.”", [OBJ(("car", 4, "blue"), ("teddy", 6, None)), {"k": "compare", "a": 4, "b": 6}]),
        S(["Copy the apples hoop with real things.", "Say the name of each one. Take out the one that is not an apple."], ["Draw the hoop.", "Write A on each apple. Ring the one with no A."],
          "“Every thing in this hoop must be an apple. The ball is not.”", [OBJ(("apple", 3, "red"), ("ball", 1, "yellow"), ("car", 3, "red"))]),
    ],
    "youdo": [
        S(["Put 3 apples and 2 balls, mixed.", "Sort them. Count each: 3 and 2.", "Count all: 5."], ["Draw 3 dots and 2 dots.", "Count on from 3: 4, 5."], "“3 apples and 2 balls is 5 things.”",
          [OBJ(("apple", 3, "red"), ("ball", 2, "yellow")), DC(3, 2)]),
        S(["Put a red cube on each car, a blue cube on each ball.", "Count red: 3. Count blue: 4.", "Count all: 7."], ["Color the cars red and the balls blue.", "Count each color, then all: 7."],
          "“Each thing gets 1 color. Count each color, then them all.”", [OBJ(("car", 3, "red"), ("ball", 4, "blue")), DC(3, 4)]),
        S(["Put 4 green cubes (frogs) and 2 blue cubes (birds).", "Count on from 4: 5, 6."], ["Draw 4 dots and 2 dots.", "Count all: 6."], "“Start at 4. Count on 2: 6.”",
          [OBJ(("cube", 4, "green"), ("cube", 2, "blue")), DC(4, 2)]),
        S(["Put a red counter on each car, a blue counter on each boat.", "Count red: 3. Count blue: 4.", "Count all: 7."], ["Color the cars red and the boats blue.", "Count each color, then all: 7."],
          "“Coloring sorts the row. 3 and 4 is 7.”", [OBJ(("car", 3, "red"), ("cube", 4, "blue")), DC(3, 4)]),
        S(["Put 3 teddies, 4 balls and 2 cars, mixed.", "Make 3 groups. Count each: 3, 4, 2.", "Count all: 9."], ["Draw 3 rings with 3, 4 and 2 dots.", "Count all the dots: 9."],
          "“One kind at a time. Then count them all: 9.”", [OBJ(("teddy", 3, None), ("ball", 4, "yellow"), ("car", 2, "red")), TFR(7, 2)]),
        S(["Make a line of 5 cubes (balloons) and a line of 7 cubes (bananas).", "Match them one to one. Bananas have 2 left over."], ["Draw 5 dots above 7 dots.", "Join pairs. Ring the longer row."],
          "“7 is more than 5. The bananas have more.”", [OBJ(("cube", 5, "red"), ("cube", 7, "yellow")), {"k": "compare", "a": 5, "b": 7}]),
        S(["Put 7 brown cubes (cookies) and 5 yellow cubes (stars).", "Fill a ten frame, then start a new one.", "10 and 2 more: 12."], ["Draw 2 ten frames: 7 dots, then 5 more.", "Count: 10, 11, 12."],
          "“Start at 7. Count on 5: 8, 9, 10, 11, 12.”", [OBJ(("cube", 7, "brown"), ("star", 5, "yellow")), TFR(7, 5), NT(7, 12, marker=7)]),
        S(["Copy the 2 hoops with toy dogs and cats (or cards).", "Say the name of each one in the cats hoop.", "Take out the dog."], ["Draw the cats hoop.", "Write C on each cat. Ring the one that is not a cat."],
          "“Every thing in the cats hoop must be a cat.”", [OBJ(("cube", 3, "brown"), ("cube", 3, "orange"), ("cube", 1, "brown"))]),
        S(["Put 5 apples, 4 pears and 3 oranges (or cubes), mixed.", "Make 3 groups. Count each: 5, 4, 3.", "Count all: 12."], ["Draw 2 ten frames: 5, then 4, then 3 dots.", "Count: 10, 11, 12."],
          "“5 and 4 is 9. 3 more: 10, 11, 12.”", [OBJ(("apple", 5, "red"), ("cube", 4, "green"), ("cube", 3, "orange")), TFR(9, 3)]),
    ],
    "exit": [
        S(["Put 4 balls and 3 teddies, mixed.", "Sort. Count each: 4 and 3. Count all: 7."], ["Draw 4 dots and 3 dots.", "Count on from 4: 5, 6, 7."], "“Sort, count each, then count all.”",
          [OBJ(("ball", 4, "red"), ("teddy", 3, None)), DC(4, 3)]),
        S(["Put 5 green cubes (frogs) and 3 orange cubes (cats).", "Count on from 5: 6, 7, 8."], ["Draw a ten frame: 5 on top, 3 below.", "Count all: 8."], "“5 and 3 is 8.”",
          [OBJ(("cube", 5, "green"), ("cube", 3, "orange")), DC(5, 3)]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we add 3 and 2.", steps=["Show 3 fingers.", "Show 2 more fingers.", "Count all: 5. Write 5."],
        point="Adding puts 2 groups together: 3 and 2 is 5.", ell="Frame: “3 plus 2 is 5.”", tier2="Use 3 red and 2 blue cubes.",
        watch="Writing 1. Response: “Plus means put together.”", tools=[{"k": "fingers", "n": 5}, DC(3, 2)],
        support=S(["Put 3 red and 2 blue cubes.", "Push them together. Count: 5."], ["Draw 3 dots and 2 dots.", "Count all: 5."], "“Put them together and count them all.”", [DC(3, 2)])),
    _gd(intro="In this box we compare 12 and 18.", steps=["Find 12 and 18 on a track.", "18 is further on.", "Circle 18."],
        point="Both have 1 ten. 18 has 8 ones, 12 has 2 ones, so 18 is bigger.", ell="Frame: “18 is bigger than 12.”", tier2="Build 12 and 18 with a ten frame and ones.",
        watch="Circling 12. Response: “Which has more ones?”", tools=[{"k": "compare", "a": 12, "b": 18}, NT(10, 20)],
        support=S(["Build 12: 1 full ten frame and 2. Build 18: 1 full ten frame and 8.", "Compare the ones: 8 is more."], ["Draw both towers of cubes.", "Ring the taller: 18."],
                  "“Same tens. More ones makes 18 bigger.”", [{"k": "tenframe", "frames": 2, "count": 10, "count2": 8}, {"k": "compare", "a": 12, "b": 18}])),
    _gd(intro="In this box we count backward from 15.", steps=["Say 15, 14, 13.", "1 less each time.", "Write 12."],
        point="Counting back, each number is 1 less.", ell="Frame: “15, 14, 13, 12.”", tier2="Point back along a number track.",
        watch="Writing 14 or 21. Response: “Back is 1 less.”", tools=[NT(15, 10, hide=[12], marker=13)],
        support=S(["Build a tower of 15 cubes.", "Take 1 off each time: 14, 13, 12."], ["Draw the track 15, 14, 13, ___.", "Jump back 1 box: 12."], "“Back 1 box is 1 less.”", [NT(15, 10, hide=[12], marker=13)])),
    _gd(intro="In this box we count a full ten frame and 6 more.", steps=["A full ten frame is 10.", "Count on 6: 11, 12, 13, 14, 15, 16.", "Write 16."],
        point="10 and 6 more is 16: 1 ten and 6 ones.", ell="Frame: “10 and 6 is 16.”", tier2="Fill 2 ten frames with counters.",
        watch="Counting all from 1 or writing 61. Response: “Start at 10. Count on.”", tools=[{"k": "tenframe", "frames": 2, "count": 10, "count2": 6}],
        support=S(["Fill a ten frame with counters: 10.", "Put 6 on a second frame. Count on: 11 to 16."], ["Draw a full ten frame and 6 dots.", "Count on from 10: 16."], "“1 full ten and 6 ones is 16.”",
                  [{"k": "tenframe", "frames": 2, "count": 10, "count2": 6}, {"k": "bundles", "tens": 1, "ones": 6}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Sort, count each group, find the total: the picture counters with sorting hoops (counts per hoop; the lesson's
# activity) first; the groups as two colours on a ten frame (count on from the first group to the total) second; the
# part-whole model with each group as a part and the total as the whole "?" third. More / fewer: match the groups 1 to
# 1 (planned matchline) and compare.
from lessons import set_best, set_support_tools  # noqa: E402
OB = lambda *g: {"k": "objects", "items": [dict({"kind": k, "n": n}, **({"color": c} if c else {})) for k, n, c in g]}
TF = lambda a, b: dict({"k": "tenframe", "count": a, "count2": b}, **({"frames": 2} if a + b > 10 else {}))
PW = lambda *p: {"k": "partwhole", "whole": "?", "parts": list(p), "answer": sum(p)}
DC = lambda a, b: {"k": "dotcards", "n": a + b, "layout": "frame", "parts": [a, b]}
TOT = lambda g, a, b: [g, TF(a, b), PW(a, b)]
set_best(L, {
    "warm": [
        [DC(3, 2), {"k": "fingers", "n": 5}, PW(3, 2)],
        [{"k": "compare", "a": 12, "b": 18}, {"k": "tenframe", "frames": 2, "count": 10, "count2": 8}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 18}],
        [{"k": "numbertrack", "from": 15, "to": 10, "hide": [12], "marker": 13}, {"k": "cube", "n": 15}, {"k": "numberline", "from": 10, "to": 15, "jumps": [[15, 14, "-1"], [14, 13, "-1"], [13, 12, "-1"]]}],
        [{"k": "tenframe", "frames": 2, "count": 10, "count2": 6}, {"k": "bundles", "tens": 1, "ones": 6}, {"k": "rekenrek", "beads": 20, "show": 16}],
    ],
    "prereq": [
        [{"k": "countmat", "n": 6, "kind": "teddy", "layout": "line"}, OB(("teddy", 6, None)), {"k": "tenframe", "count": 6}],
        [OB(("apple", 3, "red"), ("car", 1, "blue")), {"k": "sorter", "items": ["apple", "apple", "car", "apple"], "groups": ["apples", "not apples"]}],
        [OB(("ball", 3, "yellow"), ("ball", 2, "yellow")), DC(3, 2), PW(3, 2)],
    ],
    "ido": [TOT(OB(("apple", 3, "red"), ("car", 2, "red")), 3, 2), TOT(OB(("ball", 4, "red"), ("ball", 3, "blue")), 4, 3)],
    "wedo": [
        TOT(OB(("star", 5, "yellow"), ("star", 3, "red")), 5, 3),
        TOT(OB(("cube", 6, "brown"), ("ball", 4, "green")), 6, 4),
        [OB(("car", 4, "blue"), ("teddy", 6, None)), {"k": "matchline", "a": 4, "b": 6, "kind_a": "car", "kind_b": "teddy", "spread": "even"}, {"k": "compare", "a": 4, "b": 6}],
        [OB(("apple", 3, "red"), ("ball", 1, "yellow"), ("car", 3, "red")), {"k": "sorter", "items": ["apple", "apple", "ball", "apple"], "groups": ["apples", "not apples"]}],
    ],
    "youdo": [
        TOT(OB(("apple", 3, "red"), ("ball", 2, "yellow")), 3, 2),
        TOT(OB(("car", 3, "red"), ("ball", 4, "blue")), 3, 4),
        TOT(OB(("cube", 4, "green"), ("cube", 2, "blue")), 4, 2),
        TOT(OB(("car", 3, "red"), ("cube", 4, "blue")), 3, 4),
        [OB(("teddy", 3, None), ("ball", 4, "yellow"), ("car", 2, "red")), {"k": "tenframe", "count": 9}, PW(3, 4, 2)],
        [OB(("cube", 5, "red"), ("cube", 7, "yellow")), {"k": "matchline", "a": 5, "b": 7, "kind_a": "balloon", "kind_b": "banana", "spread": "even"}, {"k": "compare", "a": 5, "b": 7}],
        [OB(("cube", 7, "brown"), ("star", 5, "yellow")), TF(7, 5), {"k": "numbertrack", "from": 7, "to": 12, "marker": 7}],
        [OB(("cube", 3, "brown"), ("cube", 3, "orange"), ("cube", 1, "brown")), {"k": "sorter", "items": ["cat", "cat", "dog", "cat"], "groups": ["cats", "dogs"]}],
        [OB(("apple", 5, "red"), ("cube", 4, "green"), ("cube", 3, "orange")), {"k": "tenframe", "frames": 2, "count": 10, "count2": 2}, PW(5, 4, 3)],
    ],
    "exit": [TOT(OB(("ball", 4, "red"), ("teddy", 3, None)), 4, 3), TOT(OB(("cube", 5, "green"), ("cube", 3, "orange")), 5, 3)],
})
set_support_tools(L, {
    "warm": [
        ({"k": "cube", "towers": [3, 2]}, DC(3, 2)),
        ({"k": "tenframe", "frames": 2, "count": 10, "count2": 8}, {"k": "cube", "towers": [12, 18]}),
        ({"k": "cube", "n": 15}, {"k": "numbertrack", "from": 15, "to": 12, "hide": [12]}),
        ({"k": "tenframe", "frames": 2, "count": 10, "count2": 6}, {"k": "bundles", "tens": 1, "ones": 6}),
    ],
    "prereq": [(OB(("teddy", 6, None)), {"k": "dotcards", "n": 6, "layout": "line"}), (OB(("apple", 3, "red"), ("car", 1, "blue")), OB(("apple", 3, "red"), ("car", 1, "blue"))),
               ({"k": "cube", "towers": [3, 2]}, DC(3, 2))],
    "ido": [(OB(("apple", 3, "red"), ("car", 2, "red")), PW(3, 2)), (OB(("ball", 4, "red"), ("ball", 3, "blue")), TF(4, 3))],
    "wedo": [(OB(("star", 5, "yellow"), ("star", 3, "red")), TF(5, 3)), (OB(("cube", 6, "brown"), ("ball", 4, "green")), TF(6, 4)),
             (OB(("car", 4, "blue"), ("teddy", 6, None)), {"k": "matchline", "a": 4, "b": 6, "kind_a": "car", "kind_b": "teddy", "spread": "even"}),
             (OB(("apple", 3, "red"), ("ball", 1, "yellow")), {"k": "sorter", "items": ["apple", "apple", "ball", "apple"], "groups": ["apples", "not apples"]})],
    "youdo": [(OB(("apple", 3, "red"), ("ball", 2, "yellow")), DC(3, 2)), (OB(("car", 3, "red"), ("ball", 4, "blue")), DC(3, 4)), (OB(("cube", 4, "green"), ("cube", 2, "blue")), DC(4, 2)),
              (OB(("car", 3, "red"), ("cube", 4, "blue")), DC(3, 4)), (OB(("teddy", 3, None), ("ball", 4, "yellow"), ("car", 2, "red")), PW(3, 4, 2)),
              ({"k": "cube", "towers": [5, 7]}, {"k": "matchline", "a": 5, "b": 7, "kind_a": "counter", "kind_b": "counter", "spread": "even"}),
              ({"k": "tenframe", "frames": 2, "count": 10, "count2": 2}, TF(7, 5)),
              (OB(("cube", 3, "brown"), ("cube", 3, "orange"), ("cube", 1, "brown")), {"k": "sorter", "items": ["cat", "cat", "dog", "cat"], "groups": ["cats", "dogs"]}),
              (OB(("apple", 5, "red"), ("cube", 4, "green"), ("cube", 3, "orange")), {"k": "tenframe", "frames": 2, "count": 10, "count2": 2})],
    "exit": [(OB(("ball", 4, "red"), ("teddy", 3, None)), DC(4, 3)), (OB(("cube", 5, "green"), ("cube", 3, "orange")), TF(5, 3))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dotcards', 'n': 5, 'layout': 'frame', 'parts': [3, 2]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[12, 18], answer=18, correct_when='Points to or taps 18: 18', tool={'k': 'compare', 'a': 12, 'b': 18}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[11, 12, 13], answer=12, correct_when='Shows the 12 card: 12', tool={'k': 'numbertrack', 'from': 15, 'to': 10, 'hide': [12], 'marker': 13}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[15, 16, 17], answer=16, correct_when='Shows the 16 card: 16', tool={'k': 'tenframe', 'frames': 2, 'count': 10, 'count2': 6}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'countmat', 'n': 6, 'kind': 'teddy', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the one that is not an apple.', correct_when='Points to the car', tool={'k': 'objects', 'items': [{'kind': 'apple', 'n': 3, 'color': 'red'}, {'kind': 'car', 'n': 1, 'color': 'blue'}]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 3, 'color': 'yellow'}, {'kind': 'ball', 'n': 2, 'color': 'yellow'}]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): apples 3, cars 2, total 5', tool={'k': 'objects', 'items': [{'kind': 'apple', 'n': 3, 'color': 'red'}, {'kind': 'car', 'n': 2, 'color': 'red'}]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): red 4, blue 3, total 7', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 4, 'color': 'red'}, {'kind': 'ball', 'n': 3, 'color': 'blue'}]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): yellow 5, red 3, total 8', tool={'k': 'objects', 'items': [{'kind': 'star', 'n': 5, 'color': 'yellow'}, {'kind': 'star', 'n': 3, 'color': 'red'}]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): cookies 6, balls 4, total 10', tool={'k': 'objects', 'items': [{'kind': 'cube', 'n': 6, 'color': 'brown'}, {'kind': 'ball', 'n': 4, 'color': 'green'}]}),
        dict(mode='point', prompt='Point to the group with fewer.', correct_when='Points to cars (4 is fewer than 6)', tool={'k': 'objects', 'items': [{'kind': 'car', 'n': 4, 'color': 'blue'}, {'kind': 'teddy', 'n': 6}]}),
        dict(mode='point', prompt='Point to the one in the wrong group.', correct_when='Points to the ball in the apples hoop', tool={'k': 'objects', 'items': [{'kind': 'apple', 'n': 3, 'color': 'red'}, {'kind': 'ball', 'n': 1, 'color': 'yellow'}, {'kind': 'car', 'n': 3, 'color': 'red'}]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): apples 3, balls 2, total 5', tool={'k': 'objects', 'items': [{'kind': 'apple', 'n': 3, 'color': 'red'}, {'kind': 'ball', 'n': 2, 'color': 'yellow'}]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): cars 3, balls 4, total 7', tool={'k': 'objects', 'items': [{'kind': 'car', 'n': 3, 'color': 'red'}, {'kind': 'ball', 'n': 4, 'color': 'blue'}]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): frogs 4, birds 2, total 6', tool={'k': 'objects', 'items': [{'kind': 'cube', 'n': 4, 'color': 'green'}, {'kind': 'cube', 'n': 2, 'color': 'blue'}]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): Cars 3, boats 4, in all 7', tool={'k': 'objects', 'items': [{'kind': 'car', 'n': 3, 'color': 'red'}, {'kind': 'cube', 'n': 4, 'color': 'blue'}]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): bears 3, balls 4, cars 2, total 9', tool={'k': 'objects', 'items': [{'kind': 'teddy', 'n': 3}, {'kind': 'ball', 'n': 4, 'color': 'yellow'}, {'kind': 'car', 'n': 2, 'color': 'red'}]}),
        dict(mode='point', prompt='Point to the group with more.', correct_when='Points to bananas (7 is more than 5)', tool={'k': 'objects', 'items': [{'kind': 'cube', 'n': 5, 'color': 'red'}, {'kind': 'cube', 'n': 7, 'color': 'yellow'}]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for the total.', choices=[11, 12, 13], answer=12, correct_when='Shows the 12 card: cookies 7, stars 5, total 12', tool={'k': 'objects', 'items': [{'kind': 'cube', 'n': 7, 'color': 'brown'}, {'kind': 'star', 'n': 5, 'color': 'yellow'}]}),
        dict(mode='point', prompt='Point to the one in the wrong group.', correct_when='Points to the dog in the cats hoop', tool={'k': 'objects', 'items': [{'kind': 'cube', 'n': 3, 'color': 'brown'}, {'kind': 'cube', 'n': 3, 'color': 'orange'}, {'kind': 'cube', 'n': 1, 'color': 'brown'}]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for the total.', choices=[11, 12, 13], answer=12, correct_when='Shows the 12 card: apples 5, pears 4, oranges 3, total 12', tool={'k': 'objects', 'items': [{'kind': 'apple', 'n': 5, 'color': 'red'}, {'kind': 'cube', 'n': 4, 'color': 'green'}, {'kind': 'cube', 'n': 3, 'color': 'orange'}]}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): balls 4, bears 3, total 7', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 4, 'color': 'red'}, {'kind': 'teddy', 'n': 3}]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): frogs 5, cats 3, total 8', tool={'k': 'objects', 'items': [{'kind': 'cube', 'n': 5, 'color': 'green'}, {'kind': 'cube', 'n': 3, 'color': 'orange'}]}),
    ],
})
