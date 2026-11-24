"""G1 · Sort 2D shapes.
Sources: WRM Y2 Autumn Block 3 Step 7 teaching slides, worksheet, TA pre-teach and TA worksheet, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Shapes are redrawn as clean svg with letters; students sort by writing
the letters in labeled sorting hoops (bigger and calmer than drawing lines across the page)."""
import svg
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs._g1_shapes import (pic, pics, hoops, paper, turn, frame, GAP, GAPS,
                             SQUARE, TRI, PENT, HEX, OCT, RECT, THIN, TRI_R, SCALENE, HOUSE, PENT_IRR, L_SHAPE, C_HEX,
                             KITE, PARA, ISO, PENT_FAT)

TRI5 = [(1, 0), (2, 1.8), (1.75, 2.05), (0.25, 2.05), (0, 1.8)]   # looks like a triangle, has 5 sides


def mh(s, mm):
    """keep a picture big on the sheet (min-height beats the sheet's picture cap)."""
    return s.replace('<svg ', f'<svg style="min-height:{mm}mm" ', 1)


def sortpic(items, labels, wide=False, mm=None):
    """lettered shapes and two labeled hoops; students write the letters in the hoops.
    wide: shapes on the left (3 per row), hoops on the right; otherwise shapes above the hoops."""
    n = len(items)
    if wide:
        top = pics(items, size=84, per=3, letters=True, box=None, write=False, gap=30)
        s = svg.side_by_side(top, hoops(labels, write=False), gap=40)
    else:
        top = pics(items, size=min(100, int(576 / n) - 34), per=n, letters=True, box=None, write=False)
        s = svg.stack(top, hoops(labels, write=False), gap=12)
    return mh(s, mm or (42 if wide else 46)).replace('<svg ', '<svg data-write="1" ', 1)


def hp(labels, groups, mm=34, **kw):
    """sorting hoops with shapes in them, kept big."""
    return mh(hoops(labels, groups, w=230, h=170, size=60, **kw), mm)


def order_boxes(n):
    return frame("fewest: " + " ".join([SBOX] * n))


L = dict(
    id="G1_Sort_2D_shapes", warm_h=30, check_h=46,
    tools=["counters", "grid", "timer"],
    grade="Grade 1",
    title="Sort 2D shapes",
    ican="I can sort 2D shapes into groups and say the rule.",
    ccss="1.G.A.1, K.G.B.4",
    wrm="WRM Year 2 · Autumn Block 3 · Step 7",
    warm_domains=["Number", "Add", "Money", "Length"],
    warm=[
        dict(low=dict(q=f'Which is greater?{choices(["41", "14"])}', a="41", slide="Which is greater: 41 or 14?"),
             high=dict(q=f'Count back in 10s.<p class="big">95, 85, 75, {SBOX}</p>', a="65", slide="Count back in 10s: 95, 85, 75, ___")),
        dict(low=dict(q=f'<p class="big">4 + 4 = {SBOX}</p>', a="8", slide="4 + 4 = ___"),
             high=dict(q=f'<p class="big">36 + 30 = {SBOX}</p>', a="66", slide="36 + 30 = ___")),
        dict(low=dict(q=f'Which coin is worth more?{choices(["5 dh", "1 dh"])}', a="5 dh", slide="Which coin is worth more: 5 dh or 1 dh?"),
             high=dict(q=f'Which is more money?{choices(["two 10 dh coins", "one 25 dh coin"])}', a="one 25 dh coin (25 dirhams)", slide="Which is more money: two 10 dh coins or one 25 dh coin?")),
        dict(low=dict(q=f'Which is <b>longer</b>?{choices(["a crayon", "a jump rope"])}', a="a jump rope", slide="Which is longer: a crayon or a jump rope?"),
             high=dict(q=f'Order the lengths, longest first: 6 cubes, 10 cubes, 8 cubes<p class="big">{SBOX}, {SBOX}, {SBOX}</p>', a="10, 8, 6 cubes", slide="Order the lengths, longest first: 6 cubes, 10 cubes, 8 cubes")),
    ],
    prereq=[
        dict(q=f'What is this shape called? <div class="vis">{pic(PENT, 90, "purple", write=False)}</div>{choices(["pentagon", "hexagon"])}', a="pentagon", slide="What is this shape called? pentagon or hexagon?"),
        dict(q=f'How many sides? <div class="vis">{pic(KITE, 90, "yellow", write=False)}</div><p class="big">{SBOX}</p>', a="4", slide="How many sides does this shape have?"),
        dict(q=f'How many vertices? <div class="vis">{pic(PENT_IRR, 90, "blue", write=False)}</div><p class="big">{SBOX}</p>', a="5", slide="How many vertices does this shape have?"),
    ],
    intro=dict(
        vocab=[("sort", "put shapes into groups"), ("group", "shapes that are the same in one way"), ("rule", "what is the same in a group")],
        svg=hp(["3 sides", "4 sides"], [[(TRI, "pink"), (TRI_R, "yellow")], [(SQUARE, "green"), (RECT, "blue")]], write=False),
        rule="Pick a rule. Count the sides of each shape. Put it in the group that fits.",
        stem="These shapes are grouped together because ___.",
    ),
    ido=[
        dict(prompt="Sort: triangles and squares.", svg=sortpic([(TRI, "pink"), (turn(SQUARE, 20), "blue"), (ISO, "yellow"), (SQUARE, "green")], ["triangles", "squares"]),
             a="triangles: A, C · squares: B, D",
             notes="SAY: 'Our rule: triangles in one group, squares in the other.' Point to A. ASK: 'How many sides? 3. Which group?' Write A in the triangles hoop. Do B (a turned square is still a square), C and D. Students say: 'I put A in this group because it has 3 sides.'"),
        dict(prompt="How have the shapes been sorted?",
             svg=hp([None, None], [[(TRI, "orange"), (TRI_R, "blue"), (SCALENE, "green")], [(SQUARE, "pink"), (RECT, "yellow"), (KITE, "purple")]]),
             work=frame(f'{BOX} sides and {BOX} sides'), a="Group 1: 3 sides (triangles). Group 2: 4 sides.",
             notes="ASK: 'What is the same about every shape in this group?' Count the sides of each: 3, 3, 3. Then 4, 4, 4. SAY: 'These shapes are grouped together because they have 3 sides.' Write the labels in the blank boxes. ASK: 'Did color help? No: the colors are mixed.'"),
    ],
    wedo=[
        dict(prompt="Tiny sorted these. Circle 2 mistakes.",
             svg=hp(["squares", "pentagons"], [[(SQUARE, "blue"), (THIN, "blue"), (turn(SQUARE, 25), "blue")], [(PENT, "green"), (HEX, "green"), (PENT_IRR, "green")]], write=True),
             a="The rectangle is not a square. The hexagon is not a pentagon.",
             notes="ASK: 'What mistakes has Tiny made?' Count the sides of every shape before you decide. The thin shape has 4 sides but they are not equal: a rectangle. One green shape has 6 sides: a hexagon. Circle both."),
        dict(prompt="Sort: triangle or not a triangle.", svg=sortpic([(TRI, "yellow"), (TRI5, "blue"), (SCALENE, "pink"), (SQUARE, "green"), (TRI_R, "orange")], ["triangle", "not a triangle"]),
             a="triangle: A, C, E · not a triangle: B, D",
             notes="ASK: 'Which shape was hardest to sort? Why?' B looks a bit like a triangle, but count: it has 5 sides. SAY: 'Count, do not guess.'"),
        dict(prompt="Annie orders them. Fewest sides first.", svg=pics([(HEX, "pink"), (TRI, "blue"), (PENT, "green"), (SQUARE, "yellow")], size=90, per=4, letters=True),
             work=order_boxes(4), a="B (3), D (4), C (5), A (6)",
             notes="SAY: 'Annie finds the shape with the fewest sides first.' Count each: A 6, B 3, C 5, D 4. Order: B, D, C, A. ASK: 'What if we order by vertices?' (The same order.)"),
        dict(prompt="Sort: straight sides or curved sides.", svg=sortpic([("circle", "blue"), (SQUARE, "pink"), ("semi", "yellow"), (TRI, "green"), ("oval", "orange")], ["straight", "curved"]),
             a="straight: B, D · curved: A, C, E",
             notes="SAY: 'Run your finger round the edge. Straight sides only, or a curve?' The half circle has a straight side AND a curve, so it goes in curved. ASK: 'Is a circle a polygon?' (No: no straight sides.)"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Sort: triangles and pentagons.",
             svg=sortpic([(TRI, "blue"), (HOUSE, "green"), (PENT, "orange"), (SCALENE, "pink"), (PENT_IRR, "yellow"), (ISO, "purple")], ["triangles", "pentagons"], wide=True),
             a="triangles: A, D, F · pentagons: B, C, E"),
        dict(stars=1, wide=True, prompt="Sort: 4 sides or not 4 sides.",
             svg=sortpic([(RECT, "yellow"), (TRI, "pink"), (KITE, "blue"), (HEX, "green"), (PARA, "purple"), ("circle", "orange")], ["4 sides", "not 4 sides"], wide=True),
             a="4 sides: A, C, E · not 4 sides: B, D, F"),
        dict(stars=1, prompt="How have the shapes been sorted?",
             svg=hp([None, None], [[(SQUARE, "blue"), (turn(SQUARE, 30), "blue"), (SQUARE, "blue")], [("circle", "orange"), ("circle", "orange")]]),
             work=frame(f'{GAP} and {GAP}'), a="squares and circles"),
        dict(stars=2, prompt="Kay sorted these. Is Kay right?",
             svg=hp(["3 sides", "5 sides"], [[(TRI, "pink"), (KITE, "pink"), (TRI_R, "pink")], [(PENT, "green"), (HOUSE, "green")]], write=False),
             work=yes_no() + frame(f'One shape has {BOX} sides.'), a="No. The kite has 4 sides, so it is not in the 3 sides group."),
        dict(stars=2, wide=True, prompt="Order by number of sides. Fewest first.",
             svg=pics([(PENT, "purple"), (PARA, "blue"), (OCT, "green"), (TRI, "pink"), ("circle", "yellow")], size=100, per=5, letters=True),
             work=order_boxes(5), a="E (0), D (3), B (4), A (5), C (8)"),
        dict(stars=2, prompt="Draw 2 different shapes with 4 sides.", svg=paper(10, 7, 30, minh=34), work=frame(f'They have {BOX} vertices.'), a="e.g. a square and a rectangle (each has 4 vertices)"),
        dict(stars=3, prompt="Draw 3 different pentagons in the hoop.", svg=hoops(["pentagons"], None, w=380, h=250), a="any 3 different shapes with 5 straight sides"),
        dict(stars=3, wide=True, prompt="Make your own rule. Write the labels. Sort.",
             svg=sortpic([(TRI, "green"), (SQUARE, "orange"), (TRI_R, "blue"), (RECT, "pink"), (SCALENE, "yellow"), (KITE, "purple")], [None, None], wide=True),
             a="e.g. 3 sides: A, C, E · 4 sides: B, D, F"),
    ],
    exit=[
        dict(wide=True, prompt="Kay sorted these. Is Kay right?",
             svg=hp(["triangles", "hexagons"], [[(TRI, "pink"), (TRI_R, "pink"), (SCALENE, "pink")], [(HEX, "green"), (L_SHAPE, "green"), (C_HEX, "green")]]),
             work=yes_no(), a="Yes. The triangles have 3 sides. The hexagons have 6 sides."),
        dict(wide=True, prompt="True or false? Two of these shapes have 5 sides.", svg=pics([(HEX, "blue"), (PENT, "orange"), (HOUSE, "green")], size=90, per=3, letters=True),
             work=choices(["True", "False"]), a="True. A has 6 sides, B and C have 5."),
    ],
)

# ---------- Guide D (Y2 Aut B3 Step 7), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 3 · Step 7 · Sort 2-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/1p4_4RNQroZoy1gv8brlkTyfpID51ukXR/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>2D shapes can be sorted into groups by a rule, most usefully the number of sides or vertices (or straight versus curved), and the rule is said with: “These shapes are grouped together because ___.”</p>
<div class="dnm"><b>Do not miss:</b> pick a rule first, then every shape either fits it or does not. Count sides and vertices to prove the group: never “it looks like…”.</div>
<h4>Key model</h4><p>Real flat shape tiles in labeled sorting hoops; the rule stays visible.</p>
<h4>Avoid</h4><p>Accepting color or size as the math goal. Naming a shape by look.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Review only: add facts, count tens, an add story, order lengths.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a shape: pentagon.</li><li>Count sides: 4.</li><li>Count vertices: 5.</li></ul>
<div class="dnm"><b>Gate:</b> if a student can not name common 2D shapes or say what a vertex is, they can not state or check a rule. Run the WR TA pre-teach first with real tiles.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>sort</b> = put shapes into groups</li><li><b>group</b> = shapes that are the same in one way</li><li><b>rule</b> (property) = what is the same in a group</li></ul>
<h4>Teacher words</h4><ul><li>“How could we sort these shapes into groups?”</li><li>“What is the same about every shape in this group?”</li><li>“How many sides? Which group does it belong in?”</li><li>“How have these shapes been sorted?”</li></ul>
<h4>Routine</h4><p>See it, touch (count the sides), place it, say the rule.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Name the shapes and count sides and vertices.</li><li>Sort into given labeled groups first (triangles, squares).</li><li>Read a finished sort: “What is the rule?”</li><li>Choose your own rule and sort.</li><li>Order shapes from fewest to most sides.</li><li>Draw shapes that fit a rule.</li></ol>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A places a shape, partner B says the rule; swap.</p>
<h4>Watch for</h4><ul><li><b>Mis-grouped irregular shapes (Tiny):</b> “Count the sides of every shape before you group it.”</li><li><b>Judging by look:</b> the 5-sided shape that looks like a triangle.</li><li><b>Curved shapes:</b> a half circle has a curve, so it goes in curved.</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ sort within 2 minutes. Shape tiles and hoops on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: sort by number of sides into two labeled hoops and say the rule. Leave ordering, drawing and “make your own rule” until sorting by one rule is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Kay's triangles and hexagons: correct. Shows: reads a sort by counting sides, not by look.</li><li>Two of these shapes have 5 sides: true (6, 5, 5). Shows: counts sides to justify a claim.</li></ul>
<h4>Show call</h4><p>Two new hoops with blank labels: a square, a kite and a long rectangle in one; two different octagons in the other. “How have these shapes been sorted? Which rule is more useful: color or number of sides? Why?” (4 sides and 8 sides.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“These shapes are grouped together because ___.” “I put the ___ in this group because ___.”</p><h4>Support</h4><p>Flat shape tiles, two hoops or circles of string, a feely bag.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Allow cubes, base 10 blocks and a hundred square.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we name a shape.", point="Name a pentagon.", say="“Name this shape. How do you know?”", ell="Forced choice: point to each word as you read it.",
        tier2="Count the sides first: 5 sides means pentagon.", watch="Guessing hexagon. Response: “Count the sides. 5 or 6?”",
        stuck="Gate: if naming is not secure, run the TA pre-teach with real pentagon and triangle tiles."),
    _gd(intro="In this problem we count the sides of a shape.", point="Count the sides of a kite: 4.", say="“How many straight sides?”", ell="Point and count aloud together.",
        tier2="Touch each side once; mark a start dot.", watch="Counting a side twice. Response: “Stop at your start dot.”"),
    _gd(intro="In this problem we count the vertices of a shape.", point="Count the vertices: 5.", say="“Point to each vertex.”", ell="Gesture: pinch each vertex and say “vertex”.",
        tier2="Mark each vertex as you count.", watch="Counting sides instead. Response: “Vertices are points where two sides meet.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: sort, group, rule.", point="Pick a rule (property), then every shape either fits it or does not.",
                       ell="Pre-teach 3 words only: sort, group, rule. Put a tile in a hoop, then say the rule.",
                       student="“These shapes are grouped together because ___.” Rehearse: choral, partner, on your own.",
                       tier2="Real tiles and two labeled hoops; keep the rule card on view.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we sort triangles and squares.", point="Sort into given groups: count the sides, then place the shape.", steps="1. Read the labels. 2. Count the sides of A. 3. Write A in its hoop. 4. Do B, C, D.",
        say="“How many sides? Which group does it belong in?”", student="“I put A in this group because it has 3 sides.”",
        ell="Echo the stem for each shape.", tier2="Move real tiles into real hoops first.",
        watch="Leaving the turned square out. Response: “Count: 4 equal sides. It is still a square.”"),
    _gd(intro="In this problem we find the sorting rule.", point="Read a finished sort: find what is the same in each group.", say="“What is the same about every shape in this group?”", student="“These shapes are grouped together because they have 3 sides.”",
        ell="Frame: “They all have ___ sides.”", tier2="Count the sides of each shape and write the number next to it.",
        watch="Saying “color” when colors are mixed. Response: “Look again: count the sides.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find Tiny's 2 mistakes.", point="Check a sort by counting every shape.", say="“What mistakes has Tiny made?”", student="“The rectangle is not a square because its sides are not equal.”",
        ell="Teach “mistake” = in the wrong group.", tier2="Count each shape's sides and write the number beside it.",
        watch="Missing the thin rectangle. Response: “4 sides, but are they all the same length?”", reveals="Counts every shape, not just the look."),
    _gd(intro="In this problem we sort: triangle or not a triangle.", point="Triangle or not: count the sides, do not guess.", say="“Which shape was hardest to sort? Why?”", student="“B is not a triangle because it has 5 sides.”",
        ell="Forced choice: “3 sides or not 3 sides?”", tier2="Give a tile of B to trace and count.",
        watch="Putting B with the triangles. Response: “It looks a bit like a triangle. Count: 5 sides.”"),
    _gd(intro="In this problem we order shapes by the number of sides.", point="Order shapes from fewest to most sides; vertices give the same order.", steps="1. Count the sides of each shape. 2. Write the number under it. 3. Find the fewest. 4. Keep going to the most.",
        say="“Find the shape with the fewest sides first.”", ell="Teach fewest and most with cubes.", tier2="Write each count under the shape before ordering.",
        watch="Ordering by size. Response: “Not the biggest: the fewest sides.”"),
    _gd(intro="In this problem we sort: straight sides or curved sides.", point="Sort by straight or curved sides.", say="“Run your finger round the edge. Straight sides only, or a curve?”", student="“The circle goes in curved because it has a curved side.”",
        ell="Gesture: flat hand straight, round hand curved.", tier2="Trace each edge on a tile with a finger.",
        watch="Putting the half circle in straight. Response: “Does it have any curve? Then it goes in curved.”"),
]): p["guide"] = g
_sort = "1. Read the labels. 2. Count the sides of each shape. 3. Write its letter in the right hoop. 4. Check every letter is used once."
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we sort triangles and pentagons.", point="Sort triangles and pentagons by counting sides.", steps=_sort, tell="“A triangle has 3 sides. A pentagon has 5. Count each one.”",
        ell="Students say “3 sides, triangle” or “5 sides, pentagon” for each letter.", tier2="Write the side count under each shape first.",
        watch="Putting the house shape (B) with the triangles because of the pointed top. Response: “Count its sides: 5.”"),
    _gd(intro="In this problem we sort: 4 sides or not 4 sides.", point="Sort by 4 sides or not 4 sides.", steps=_sort, tell="“Shapes in the 4 sides hoop can look different. Count!”",
        ell="Forced choice: “4 sides or not 4 sides?”", tier2="Do one shape at a time; cover the others.",
        watch="Putting the circle in the 4 sides hoop. Response: “A circle has no straight sides.”"),
    _gd(intro="In this problem we find the sorting rule.", point="Read a finished sort: squares and circles.", steps="1. Look at hoop 1. 2. What is the same? 3. Look at hoop 2. 4. Write both rules.", tell="“Look at the shape, not the color.”",
        ell="Word bank: squares, circles, triangles.", tier2="Forced choice: “squares or triangles?”",
        watch="Writing a color. Response: “Is there a rule about the shape?”"),
    _gd(intro="In this problem we check if Kay is right.", point="★★ Check Kay's sort: one shape is in the wrong group.", steps="1. Count the sides of every shape. 2. Check it matches the label. 3. Find the one that does not.", tell="“Check every shape, even the ones that look right.”",
        ell="Frame: “The ___ has ___ sides.”", tier2="Write the count next to each shape.",
        watch="Saying yes without counting. Response: “Count the kite's sides.”"),
    _gd(intro="In this problem we order shapes by the number of sides.", point="★★ Order by sides: a circle has 0 straight sides.", steps="1. Count the sides of each shape. 2. Write the number under it. 3. Order from fewest to most.", tell="“The circle has no straight sides. That is 0.”",
        ell="Teach fewest and most.", tier2="Write each count, then order the numbers.",
        watch="Leaving the circle out. Response: “How many straight sides? 0 is the fewest.”"),
    _gd(intro="In this problem we draw 2 different shapes with 4 sides.", point="★★ Different shapes can both have 4 sides.", steps="1. Draw one shape with 4 straight sides. 2. Draw a different one. 3. Count the vertices.", tell="“Make them really different: long, tall, or tilted.”",
        ell="Frame: “They both have 4 sides.”", tier2="Trace a square and a rectangle tile first.",
        watch="Drawing the same shape twice. Response: “Make one different.”"),
    _gd(intro="In this problem we draw 3 different pentagons.", point="★★★ Draw 3 different pentagons for one group.", steps="1. 5 straight sides each. 2. Count as you draw. 3. Make each one different.", tell="“Every shape in the hoop must have 5 sides.”",
        ell="Word bank: pentagon = 5.", tier2="Put 5 dots first, then join them.",
        watch="A shape with 4 or 6 sides. Response: “Count the sides out loud.”", reveals="Skip if overloaded."),
    _gd(intro="In this problem we make our own sorting rule.", point="★★★ Choose a rule, label the hoops and sort.", steps="1. Look at all the shapes. 2. Pick a rule (sides). 3. Write the labels. 4. Sort the letters.", tell="“Pick a rule about the shape, not the color.”",
        ell="Frame: “These shapes are grouped together because ___.”", tier2="Offer two rule cards to choose from: 3 sides, 4 sides.",
        watch="Sorting by color. Response: “Color is one way. Now sort by number of sides.”", reveals="Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we check if Kay is right.", point="Check a sort: triangles have 3 sides, hexagons have 6.", ell="Read the labels aloud.", tier2="Allow counting marks on the shapes.",
        watch="Saying no because the hexagons look different. Response tomorrow: count each one.", reveals="Reads a sort by counting sides, not by look."),
    _gd(intro="In this problem we check: true or false?", point="Count the sides to check a claim: 6, 5, 5, so true.", ell="Teach true and false: right and wrong.", tier2="Write the count under each shape.",
        watch="Saying false because B and C look different. Response: “Count them both.”", reveals="Counts sides to justify a claim."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 boxes, 1-2 easier, 3-4 harder (Tim, 24 Nov). Never today's skill.
L["warm4"] = [
    dict(q='<p class="big">4 + 6 =</p>', a="10", slide="4 + 6 = ___", strand="Add", when="fluency", calc=True),
    dict(q=f'Count the tens.<div class="vis">{svg.base10(7, 0)}</div><p class="frame">7 tens = {BOX}</p>', a="70",
         slide="Count the tens. 7 tens = ___", strand="Place value", when="last month", calc=False),
    dict(q='<p class="big">25 + 10 =</p>', a="35", slide="25 + 10 = ___", strand="Add", when="last week", calc=True),
    dict(q=f'The towers are 6, 10 and 8 cubes tall. Circle the tallest.{choices(["6", "10", "8"])}', a="10 cubes",
         slide="The towers are 6, 10 and 8 cubes tall. Which is the tallest?", strand="Length", when="last term", calc=False),
]
L["student_intro"] = "In this lesson we will sort 2D shapes into groups and say the rule."
