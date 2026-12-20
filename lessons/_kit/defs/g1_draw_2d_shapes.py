"""G1 · Draw 2D shapes.
Sources: WRM Y2 Autumn Block 3 Step 4 teaching slides, worksheet, TA pre-teach and TA worksheet, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Students draw on big squared and dotty grids (data-write so the sheet
gives them room); a green dot marks a start point in the modeled problems."""
import svg
from lessons import BOX, SBOX, yes_no, _gd, choices
from defs._g1_shapes import pic, paper, turn, frame, GAP, GAPS, SQUARE, TRI, PENT, HEX, SAM4


def sv(name=None):
    return frame(f'{BOX} sides and {BOX} vertices')


def drawn(name=None):
    nm = name if name else GAP
    return frame(f'I drew a {nm}. It has {BOX} sides.')


SQ = dict(cols=10, rows=6, cell=30, minh=30)
WIDE = dict(cols=20, rows=6, cell=30, minh=40)

L = dict(
    id="G1_Draw_2D_shapes", warm_h=30, check_h=46,
    tools=["grid", "dots", "timer"],
    grade="Grade 1",
    title="Draw 2D shapes",
    ican="I can draw 2D shapes with straight sides.",
    ccss="1.G.A.1, 2.G.A.1, K.G.B.5",
    wrm="WRM Year 2 · Autumn Block 3 · Step 4",
    warm_domains=["Number", "Time", "Subtract", "Length"],
    warm=[
        dict(low=dict(q=f'What comes next?<p class="big">98, 99, {SBOX}</p>', a="100", slide="What comes next? 98, 99, ___"),
             high=dict(q=f'Count in 5s.<p class="big">55, 60, 65, {SBOX}</p>', a="70", slide="Count in 5s: 55, 60, 65, ___")),
        dict(low=dict(q=f'1 hour after 5 o’clock is<p class="big">{SBOX} o’clock</p>', a="6 o’clock", slide="1 hour after 5 o’clock is ___ o’clock"),
             high=dict(q=f'Yesterday was <b>Thursday</b>. What day is tomorrow?{choices(["Saturday", "Friday"])}', a="Saturday", slide="Yesterday was Thursday. What day is tomorrow? Saturday or Friday?")),
        dict(low=dict(q=f'<p class="big">10 − 4 = {SBOX}</p>', a="6", slide="10 − 4 = ___"),
             high=dict(q=f'<p class="big">58 − 6 = {SBOX}</p>', a="52", slide="58 − 6 = ___")),
        dict(low=dict(q=f'The red tower has 7 cubes. The blue tower has 9 cubes. Which is <b>taller</b>?{choices(["red", "blue"])}', a="the blue tower", slide="The red tower has 7 cubes. The blue tower has 9 cubes. Which is taller?"),
             high=dict(q=f'Ali is taller than Omar. Omar is taller than Sara. Who is the <b>shortest</b>?{choices(["Ali", "Omar", "Sara"])}', a="Sara", slide="Ali is taller than Omar. Omar is taller than Sara. Who is the shortest?")),
    ],
    prereq=[
        dict(q=f'Is it a square? <div class="vis">{pic(turn(SQUARE, 30), 90, "blue", write=False)}</div>{yes_no()}', a="Yes (a turned square is still a square)", slide="Is it a square?"),
        dict(q=f'How many sides? <div class="vis">{pic(HEX, 90, "pink", write=False)}</div><p class="big">{SBOX}</p>', a="6", slide="How many sides does a hexagon have?"),
        dict(q=f'How many vertices? <div class="vis">{pic(TRI, 90, "yellow", write=False)}</div><p class="big">{SBOX}</p>', a="3", slide="How many vertices does a triangle have?"),
    ],
    intro=dict(
        vocab=[("side", "one straight edge"), ("vertex", "where two sides meet"), ("straight", "no bends")],
        svg=paper(10, 6, 30, "dot", draw=[dict(p=[(2, 1), (8, 1), (8, 5), (2, 5)], fill="yellow")], start=(2, 1), write=False),
        rule="Start on a dot. Draw a straight line to the next dot. Count each side. Join back to the start.",
        stem="I have drawn a ___ because it has ___ sides and ___ vertices.",
    ),
    ido=[
        dict(prompt="Draw a rectangle.", svg=paper(**SQ, start=(2, 2)), work=sv("rectangle"), a="e.g. 6 squares long and 3 squares tall. A rectangle has 4 sides and 4 vertices.",
             notes="SAY: 'Amir is drawing a rectangle. A rectangle has 4 straight sides.' Start on the green dot. Draw along a grid line: 'one'. Turn at a vertex, draw: 'two', 'three', 'four', back to the start. ASK: 'How do you know it is a rectangle?' (4 straight sides, 4 vertices, 2 long sides and 2 short sides.)"),
        dict(prompt="Draw 2 different triangles.", svg=paper(**SQ, kind="dot"), work=sv("triangle"), a="e.g. a small one and a big tall one. A triangle has 3 sides and 3 vertices.",
             notes="Draw a small triangle: 3 dots, join them with straight lines. Then a big, different one. ASK: 'Are they both triangles? How do you know?' (3 straight sides and 3 vertices.) SAY: 'Different size, different shape, still a triangle.'"),
    ],
    wedo=[
        dict(prompt="Draw a hexagon.", svg=paper(**SQ), work=sv("hexagon"), a="e.g. an L shape or a long hexagon. A hexagon has 6 sides and 6 vertices.",
             notes="ASK: 'How many sides does a hexagon have?' (6.) Partners: one draws, one counts each side aloud. Stop at 6, join to the start. Check: count the vertices too: 6."),
        dict(prompt="Nouf drew a triangle. Is it a triangle?", svg=paper(**SQ, draw=[dict(p=[(5, 1), (8, 6), (2, 6)], wobble=True, fill="green")], write=False),
             work=yes_no() + frame(f'The sides are not {GAP}'), a="No. The sides are not straight.",
             notes="ASK: 'Has Nouf drawn a triangle? Why?' Run a ruler along a side: it bends. SAY: 'A triangle has 3 straight sides. Nouf's sides are curved, so it is not a triangle.'"),
        dict(prompt="Khadija's shape has 4 vertices. It is not a square or a rectangle. Draw it.", svg=paper(**SQ, kind="dot"), work=frame(f'It has {BOX} sides.'), a="any 4-sided shape that is not a square or a rectangle (e.g. a kite). It has 4 sides.",
             notes="ASK: 'How many vertices? So how many sides?' (4.) SAY: 'It can not be a square or a rectangle.' Draw a kite together, counting vertices. ASK: 'Is there more than one answer?' (Yes, lots of different 4-sided shapes.)"),
        dict(prompt="Paint hides part of Mo's shape. Can it be a triangle?",
             svg=paper(**SQ, draw=[dict(p=[(1, 6), (1, 3), (3, 1), (5, 3), (5, 6)], fill="blue"), dict(blob=(4, 2, 1.5))], write=False),
             work=yes_no() + frame(f'I can see {BOX} sides.'), a="No. I can see 4 sides, so it has at least 4 sides. It could be a pentagon.",
             notes="ASK: 'How many sides can you see?' Count them: 4. SAY: 'A triangle has only 3 sides. This shape has at least 4, so it is not a triangle.' ASK: 'What could it be?' (A pentagon, or more sides.)"),
    ],
    youdo=[
        dict(stars=1, prompt="Draw a square.", svg=paper(**SQ, start=(3, 2)), work=sv("square"), a="e.g. 3 by 3 squares. A square has 4 sides and 4 vertices."),
        dict(stars=1, prompt="Draw a rectangle. Make the long sides 6 squares and the short sides 2 squares.", svg=paper(**SQ), work=sv("rectangle"), a="a 6 by 2 rectangle. A rectangle has 4 sides and 4 vertices."),
        dict(stars=1, prompt="Draw a tall, thin triangle.", svg=paper(**SQ, kind="dot"), work=sv("triangle"), a="any tall, thin triangle. A triangle has 3 sides and 3 vertices."),
        dict(stars=2, prompt="Draw 2 different squares.", svg=paper(**SQ), work=frame(f'Each square has {BOX} sides.'), a="e.g. a 2 by 2 and a 4 by 4 square. Each has 4 sides."),
        dict(stars=2, prompt="Draw 2 different hexagons.", svg=paper(**SQ, kind="dot"), work=frame(f'Each hexagon has {BOX} sides.'), a="any two different 6-sided shapes. Each has 6 sides and 6 vertices."),
        dict(stars=2, prompt="Saad says it is a triangle. Agree?", svg=pic(SAM4, 150, "purple"),
             work=yes_no() + frame(f'It has {BOX} sides.'), a="No. It has 4 sides, so it is not a triangle."),
        dict(stars=3, wide=True, prompt="Draw a shape with 8 vertices. Name it.", svg=paper(**WIDE), work=frame(f'It is an {GAP}'), a="octagon (any shape with 8 straight sides)"),
        dict(stars=3, wide=True, prompt="Draw a rectangle in the middle. Draw a triangle above it. Draw a square below it.", svg=paper(**WIDE, kind="dot"),
             a="a rectangle in the middle, a triangle above it and a square below it"),
    ],
    exit=[
        dict(wide=True, prompt="Draw a shape with 5 straight sides. Name it.", svg=paper(**SQ), work=frame(f'It is a {GAP}'), a="pentagon (5 sides and 5 vertices)"),
        dict(wide=True, prompt="Can you draw 2 rectangles that are the same?", svg=paper(**SQ, kind="dot"), work=yes_no(), a="Yes (true): draw the same rectangle twice."),
    ],
)

# ---------- Guide D (Y2 Aut B3 Step 4), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 3 · Step 4 · Draw 2-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/1U4rT-GkWJSSHO5qiZruTIvwx2OuNpZm_/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Draw a 2D shape by giving it the right number of straight sides and vertices, then check: “I have drawn a ___ because it has ___ sides and ___ vertices.”</p>
<div class="dnm"><b>Do not miss:</b> start on a dot or corner, draw straight along the grid, count each side as you draw, stop at the right number and join back to the start.</div>
<h4>Key model</h4><p>Squared or dotty paper and a ruler: count each side as you draw it.</p>
<h4>Avoid</h4><p>Accepting a shape by its name only. Always count the sides and check they are straight. Tilted shapes are fine.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Review only: subtract facts (fluency), time (last month), length (last week), order numbers (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a shape: a turned square is still a square.</li><li>Count sides: a hexagon has 6.</li><li>Count vertices: a triangle has 3.</li></ul>
<div class="dnm"><b>Gate:</b> if counting sides and vertices is not secure, stay there. Run the WR instructional assistant pre-teach: hold up a hexagon, “6 vertices and 6 sides”.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>side</b> = one straight edge</li><li><b>vertex</b> = where two sides meet</li><li><b>straight</b> = no bends</li></ul>
<h4>Teacher words</h4><ul><li>“How many straight sides does a ___ have?”</li><li>“Count each side as you draw it.”</li><li>“Use the grid lines to keep it straight.”</li><li>“How do you know this is a ___? Prove it.”</li></ul>
<h4>Routine</h4><p>Name it, count the sides, draw and count, check straight.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Name the shape: how many sides and vertices?</li><li>Find a start dot or corner on the grid.</li><li>Draw one straight side along the grid; count “1”.</li><li>Turn at a vertex; draw the next side; keep counting.</li><li>Stop when the count is right; join back to the start.</li><li>Check: right number of sides, all straight? Then draw a different one.</li></ol>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A draws, partner B counts each side aloud; swap.</p>
<h4>Watch for</h4><ul><li><b>Wobbly sides (Nouf):</b> “Are the sides straight? Use a ruler or the grid.”</li><li><b>Paint hides the shape:</b> “It has at least 4 sides, so it can not be a triangle.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ drawing within 2 minutes. Rulers on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: draw a square, rectangle, triangle and hexagon accurately. Leave the ★★★ octagon and the instructions problem until basic drawing is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Draw a shape with 5 straight sides: a pentagon. Shows: draws and names by counting sides.</li><li>Two identical rectangles: true. Shows: the same shape can be drawn more than once.</li></ul>
<h4>Show call</h4><p>Draw a rectangle with a gap at one vertex, so two sides do not join. “Is this a rectangle? Why not?” (No. The sides do not join. Join back to the start.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“I have drawn a ___ because it has ___ sides and ___ vertices.”</p><h4>Support</h4><p>Rulers, geoboards and elastic bands, shape tiles to trace.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Allow cubes, base 10 blocks and a hundred square.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we check if a turned shape is a square.", point="A turned square is still a square.", say="“Is it a square? How do you know?”", ell="Frame: “It is a square because it has 4 equal sides.”",
        tier2="Turn a real square tile while students watch.", watch="Saying no because it is tilted. Response: “Turn it. Is it still 4 equal sides?”"),
    _gd(intro="In this problem we count the sides of a hexagon.", point="Count the sides of a hexagon: 6.", say="“How many straight sides?”", ell="Point to each side and count together.",
        tier2="Mark a start dot; touch and count each side.", watch="Counting a side twice. Response: “Stop at your start dot.”"),
    _gd(intro="In this problem we count the vertices of a triangle.", point="Count the vertices of a triangle: 3.", say="“How many vertices?”", ell="Gesture: pinch at each vertex and say “vertex”.",
        tier2="Put a sticker on each vertex.", watch="Counting sides as vertices. Response: “A vertex is a point, where two sides meet.”",
        stuck="Gate: if sides and vertices are not secure, run the instructional assistant pre-teach (hexagon: 6 sides, 6 vertices)."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: side, vertex, straight.", point="A shape is defined by its number of straight sides (and vertices), not its size or tilt.",
                       ell="Pre-teach 3 words only: side, vertex, straight. Say each word, students repeat, trace a side on a tile.",
                       student="“I have drawn a ___ because it has ___ sides and ___ vertices.” Rehearse: choral, partner, on your own.",
                       tier2="Model first on a geoboard or dotty paper, then students copy. Keep the teacher's drawing on view.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we draw a rectangle on squared paper.", point="Draw a rectangle along the grid lines: 4 straight sides, 2 long and 2 short.", steps="1. Start on the green dot. 2. Draw along a grid line: “1”. 3. Turn at a vertex: “2, 3, 4”. 4. Join to the start.",
        say="“Count each side as you draw it.”", student="“I have drawn a rectangle because it has 4 sides and 4 vertices.”",
        ell="Echo each count as the teacher draws.", tier2="Trace a rectangle tile on the grid first.",
        watch="Lines that miss the grid and go wobbly. Response: “Use the grid lines to keep it straight.”"),
    _gd(intro="In this problem we draw 2 different triangles.", point="Different size and shape, still a triangle: 3 straight sides.", say="“Are they both triangles? How do you know?”", student="“It is a triangle because it has 3 sides and 3 vertices.”",
        ell="Teach “different”: big and small, tall and short.", tier2="Use a geoboard with elastic bands first.",
        watch="Only drawing the “usual” triangle. Response: “Draw a different one: bigger, tilted, still 3 sides.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we draw a hexagon.", point="A hexagon is any shape with 6 straight sides.", say="“How many sides does a hexagon have? Count as you draw.”", ell="Partner A draws, partner B counts aloud.",
        tier2="Give a hexagon tile to trace, then copy it.", watch="Drawing 5 sides and calling it a hexagon. Response: “Count each side out loud. Stop at 6.”"),
    _gd(intro="In this problem we check Nouf's triangle.", point="Sides must be straight; Nouf's shape is not a triangle.", say="“Are the sides straight? Check with a ruler.”", student="“It is not a triangle because the sides are not straight.”",
        ell="Gesture: flat hand for straight, wavy hand for curved.", tier2="Lay a ruler along each side.",
        watch="Saying yes because it looks like a triangle. Response: “Count the straight sides. Are there any?”"),
    _gd(intro="In this problem we draw Khadija's shape with 4 vertices.", point="4 vertices means 4 sides. A 4-sided shape does not have to be a square or a rectangle.", say="“Is there more than one answer?”", student="“My shape has 4 vertices and 4 sides. It is not a square.”",
        ell="Frame: “It has ___ vertices. It has ___ sides.”", tier2="Put 4 counters on the dots first (not in a box shape), then join them.",
        watch="Starting a line away from a vertex and making an extra side. Response: “Start each line at a vertex.”"),
    _gd(intro="In this problem we find out if Mo's shape can be a triangle.", point="Reason about hidden parts: at least 4 sides, so not a triangle.", say="“How many sides can you see? Can it be a triangle?”", student="“It can not be a triangle because I can see 4 sides.”",
        ell="Teach “at least”: 4 or more.", tier2="Trace each side you can see with a finger and count.",
        watch="“It must be a triangle” from the pointed top. Response: “It has at least 4 sides, so it is NOT a triangle.”"),
]): p["guide"] = g
_draw = "1. Say how many sides. 2. Start on a dot. 3. Draw straight, count each side. 4. Join to the start. 5. Count the vertices."
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we draw a square.", point="Draw a square: 4 equal sides.", steps=_draw, tell="“Count the squares on each side. They must be the same.”",
        ell="Frame on the board: “A square has 4 sides and 4 vertices.”", tier2="Start on the green dot; trace a square tile first.",
        watch="A rectangle instead of a square. Response: “A square has 4 equal sides. Count the squares.”"),
    _gd(intro="In this problem we draw a long rectangle.", point="Draw a rectangle: 2 long sides and 2 short sides.", steps=_draw, tell="“Count 6 squares for a long side and 2 squares for a short side.”",
        ell="Gesture long and short with hands.", tier2="Put a dot at each end of the long side first.",
        watch="Sides that do not meet at the start. Response: “Join back to your start dot.”"),
    _gd(intro="In this problem we draw a tall, thin triangle.", point="Draw a tall, thin triangle on dotty paper: still 3 straight sides.", steps=_draw, tell="“Pick 2 dots close together at the bottom and 1 dot high up. Join them.”",
        ell="Teach “tall” and “thin” with a gesture. Students say “1, 2, 3 sides” as they draw.", tier2="Circle 3 dots first, then join them with a ruler.",
        watch="Curved sides. Response: “Use a ruler. Are all the sides straight?”"),
    _gd(intro="In this problem we draw 2 different squares.", point="★★ Two different squares: different sizes, both with 4 equal sides.", steps="1. Draw a small square. 2. Draw a bigger square. 3. Count the sides of each.", tell="“Different size is fine. Check that the sides are equal.”",
        ell="Teach “different”: not the same size.", tier2="Give sizes: one 2 by 2, one 4 by 4.",
        watch="Drawing the same square twice. Response: “Make one bigger or tilt it.”"),
    _gd(intro="In this problem we draw 2 different hexagons.", point="★★ Two different hexagons: each has 6 straight sides.", steps="1. Draw a hexagon, counting to 6. 2. Draw a different one: bigger, or a new shape. 3. Count the sides of each.", tell="“Count to 6 as you draw. Stop at 6. Make the second one look different.”",
        ell="Word bank: hexagon = 6.", tier2="Put 6 counters on dots, then join them in order.",
        watch="5 or 7 sides. Response: “Count each side out loud as you draw.”", reveals="Draws a shape to a given number of sides."),
    _gd(intro="In this problem we check if Saad is right.", point="★★ It looks like a triangle but has 4 sides.", steps="1. Mark each side. 2. Count. 3. 3 sides? Then it is a triangle.", tell="“Look at the bottom. Is it one side or two?”",
        ell="Frame: “It is not a triangle because it has ___ sides.”", tier2="Forced choice: “3 sides or 4 sides?”",
        watch="Agreeing with Saad by look. Response: “Count the sides. A triangle has 3.”"),
    _gd(intro="In this problem we draw a shape with 8 vertices.", point="★★★ 8 vertices means 8 sides: an octagon.", steps="1. 8 vertices means 8 sides. 2. Draw, counting each side. 3. Join to the start. 4. Name it.", tell="“It can be any shape with 8 straight sides.”",
        ell="Word bank: octagon = 8.", tier2="Put 8 counters on dots first.",
        watch="Losing count of the sides. Response: “Mark each side with a tick as you draw.”", reveals="Skip if overloaded."),
    _gd(intro="In this problem we draw 3 shapes in the right places.", point="★★★ Follow position words: middle, above, below.", steps="1. Read one sentence. 2. Draw that shape. 3. Read the next. 4. Check the place: above, below.", tell="“Read all three before you start. Leave room above and below.”",
        ell="Teach above and below with a gesture.", tier2="Read one instruction at a time and cover the rest.",
        watch="Mixing up above and below. Response: “Above is higher up the page.”", reveals="Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we draw a shape with 5 straight sides.", point="Draw and name a pentagon by counting sides.", ell="Read the prompt aloud.", tier2="Allow a ruler and a shape tile to trace.",
        watch="Naming it by look. Response tomorrow: “Count the sides first, then name it.”", reveals="Draws and names by counting sides."),
    _gd(intro="In this problem we draw 2 rectangles that are the same.", point="The same shape can be drawn twice: true.", ell="Teach “the same”: same size, same shape.", tier2="Allow a geoboard to try it first.",
        watch="Saying no because each drawing must be different. Response: “Draw it, then draw it again.”", reveals="Reasons that a shape can be repeated."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 boxes, 1-2 easier, 3-4 harder (Tim, 24 Nov). Never today's skill.
L["warm4"] = [
    dict(q='<p class="big">10 − 3 =</p>', a="7", slide="10 − 3 = ___", strand="Subtract", when="fluency", calc=True),
    dict(q=f'Write the time.<p class="frame">1 hour after 5 o’clock is {SBOX} o’clock.</p>', a="6 o’clock",
         slide="1 hour after 5 o’clock is ___ o’clock.", strand="Time", when="last month", calc=False),
    dict(q=f'Ali is taller than Omar. Omar is taller than Sara. Circle the <b>shortest</b>.{choices(["Ali", "Omar", "Sara"])}', a="Sara",
         slide="Ali is taller than Omar. Omar is taller than Sara. Who is the shortest?", strand="Length", when="last week", calc=False),
    dict(q=f'Order from smallest to greatest.<div class="vis">{svg.digit_cards([41, 14, 40], w=64, h=52).replace('fill="white"', 'fill="#fff3c4"')}</div><p class="frame">{BOX} {BOX} {BOX}</p>', a="14, 40, 41",
         slide="Order from smallest to greatest: 41, 14, 40", strand="Place value", when="last term", calc=False),
]
L["student_intro"] = "In this lesson we will draw 2D shapes with straight sides."

# 26 Nov (Tim): tools pre-loaded with each problem's shape, a visual / concrete support card on every problem, and
# teacher wording + tools for each warm-up box.
SH = lambda *names, show=("sides", "vertices"), **k: {"k": "shapes2d", "shapes": list(names), "show": list(show), **k}
GR = lambda c=10, r=6: {"k": "grid", "cols": c, "rows": r}
DT = {"k": "dots"}


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)


def DRAW(name, n, paper=GR(), extra=None):
    """support card for drawing a shape with n straight sides."""
    return S([f"Make the {name} on a geoboard with an elastic band.", f"Touch and count each side: 1 to {n}.", f"Put a counter on each vertex: {n}."],
             ["Draw it on squared or dotty paper, dot to dot.", "Make a tick on each side as you count.", "Check: is it joined back to the start?"],
             f"“A {name} has {n} straight sides and {n} vertices. We count them to check.”", [SH(name), paper] + (extra or []))


TOOLS = {
    "prereq": [[SH({"name": "square", "rotate": 30})], [SH("hexagon")], [SH("triangle")]],
    "ido": [[GR(), SH("rectangle")], [DT, SH("triangle", "right triangle")]],
    "wedo": [[GR(), SH("hexagon", {"name": "hexagon", "regular": False})], [SH("triangle")], [DT, SH("kite", "trapezoid")], [SH("triangle", "pentagon")]],
    "youdo": [[GR(), SH("square")], [GR(), SH("rectangle")], [DT, SH("isosceles triangle")], [GR(), SH("square")], [DT, SH("hexagon", {"name": "hexagon", "regular": False})],
              [SH("triangle")], [GR(20, 6), SH("octagon")], [DT, SH("rectangle", "triangle", "square")]],
    "exit": [[GR(), SH("pentagon")], [DT, SH("rectangle")]],
}
SUP = {
    "prereq": [
        S(["Hold a square tile. Turn it.", "Count the sides: still 4, all the same length."], ["Draw a square. Draw it again, tilted.", "Count the sides of both."],
          "“Turning a shape does not change it. It is still a square.”", [SH({"name": "square", "rotate": 30})]),
        S(["Hold a hexagon pattern block.", "Put a finger on one side. Count each side round to the start: 6."], ["Make a tick on each side of the picture.", "Count the ticks."],
          "“Start at one side, go round, stop at the start.”", [SH("hexagon"), {"k": "patternblocks", "pieces": ["hexagon"]}]),
        S(["Hold a triangle tile.", "Put a counter on each corner: 3."], ["Draw a dot on each vertex of the picture.", "Count the dots."],
          "“A vertex is where 2 sides meet.”", [SH("triangle")]),
    ],
    "ido": [DRAW("rectangle", 4), DRAW("triangle", 3, DT)],
    "wedo": [
        DRAW("hexagon", 6),
        S(["Lay a ruler along each side of Nouf's shape.", "The ruler does not touch all the side: it bends."], ["Trace the sides with a finger: curved.", "Draw a real triangle beside it with a ruler."],
          "“A triangle has 3 straight sides. Curved sides do not count.”", [SH("triangle")]),
        S(["Put 4 counters on dots, not in a box shape.", "Join them with an elastic band on a geoboard.", "Count: 4 sides, 4 vertices."],
          ["Draw 4 dots, then join them.", "Check: are the sides equal? Square corners? If not, it is not a square or a rectangle."],
          "“4 vertices means 4 sides. Many shapes have 4 sides.”", [DT, SH("kite", "trapezoid")]),
        S(["Cover part of a pentagon tile with paper.", "Count the sides you can see: 4.", "Take the paper off: 5 sides."], ["Tick each side you can see in the picture.", "Count the ticks: 4. A triangle has only 3."],
          "“It has at least 4 sides, so it can not be a triangle.”", [SH("triangle", "pentagon")]),
    ],
    "youdo": [
        DRAW("square", 4),
        S(["Lay 6 cubes in a row for a long side, 2 cubes for a short side.", "Make the rectangle with cubes."], ["On squared paper, count 6 squares along, 2 squares down.", "Draw the 4 sides along the grid lines."],
          "“The long sides are the same. The short sides are the same.”", [GR(), SH("rectangle")]),
        DRAW("triangle", 3, DT),
        S(["Make a small square and a big square on a geoboard.", "Count the sides of each: 4."], ["Draw a 2 by 2 square and a 4 by 4 square.", "Count the squares on each side: all the same."],
          "“A square can be big or small. It always has 4 equal sides.”", [GR(), SH("square")]),
        DRAW("hexagon", 6, DT),
        S(["Make Saad's shape on a geoboard.", "Count the sides with a finger: 4."], ["Tick each side in the picture.", "Count the ticks: 4, not 3."],
          "“It looks pointed, but it has 4 sides. A triangle has 3.”", [SH("triangle")]),
        DRAW("octagon", 8, GR(20, 6)),
        S(["Put a rectangle tile in the middle of the table.", "Put a triangle above it, a square below it."], ["Draw the rectangle first, in the middle.", "Then draw above, then below."],
          "“Above is higher. Below is lower.”", [DT, {"k": "position"}]),
    ],
    "exit": [DRAW("pentagon", 5),
             S(["Make a rectangle on a geoboard.", "Make the same one on a second geoboard."], ["Draw a 3 by 2 rectangle.", "Draw a 3 by 2 rectangle again."],
               "“We can draw the same shape again.”", [DT, SH("rectangle")])],
}
for sec in SUP:
    assert len(SUP[sec]) == len(L[sec]) == len(TOOLS[sec]), sec
    for p, t, c in zip(L[sec], TOOLS[sec], SUP[sec]): p["guide"] = _gd(tools=t) + p["guide"] + c

L["warm4_guides"] = [
    _gd(intro="In this box we take 3 from 10.", steps=["Start at 10.", "Count back 3: 9, 8, 7.", "Write 7."], point="10 take away 3 is 7, because 7 and 3 make 10.",
        ell="Frame: “10 − 3 = 7.”", tier2="Show 10 fingers; fold down 3.", watch="Writing 8. Response: “Say the numbers you jump to.”", tools=[{"k": "tenframe", "count": 10}],
        support=dict(concrete=["Fill a ten frame with 10 counters.", "Take away 3.", "Count what is left: 7."], visual=["Draw 10 dots. Cross out 3.", "Count the rest."],
                     say="“7 and 3 make 10, so 10 take away 3 is 7.”", tools=[{"k": "tenframe", "count": 10}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[10, 7, "−3"]]}])),
    _gd(intro="In this box we find the time 1 hour later.", steps=["Show 5 o'clock.", "Move the short hand to the next number.", "6 o'clock."], point="1 hour later the short hand moves to the next number; the long hand goes all the way round.",
        ell="Frame: “1 hour after 5 o'clock is 6 o'clock.”", tier2="Use a geared clock.", watch="Writing 4 o'clock. Response: “After means later.”", tools=[{"k": "clock", "time": "5:00", "to": "6:00"}],
        support=dict(concrete=["Set a geared clock to 5 o'clock.", "Turn the long hand all the way round once.", "Read the short hand: 6."], visual=["Draw a time line: 5 o'clock, then 6 o'clock.", "Draw 1 jump: 1 hour."],
                     say="“The long hand goes round once in 1 hour.”", tools=[{"k": "clock", "time": "5:00", "to": "6:00"}])),
    _gd(intro="In this box we find the shortest child.", steps=["Ali is taller than Omar.", "Omar is taller than Sara.", "Sara is the shortest."], point="Put them in order: Ali, Omar, Sara. The last one is the shortest.",
        ell="Frame: “___ is the shortest.”", tier2="Act it out with 3 cube towers.", watch="Circling Ali (the first name). Response: “Who is taller than nobody?”",
        tools=[{"k": "unitmeasure", "mode": "height", "items": [{"name": "Ali", "len": 9}, {"name": "Omar", "len": 7}, {"name": "Sara", "len": 5}], "unit": "cubes"}],
        support=dict(concrete=["Build 3 cube towers: Ali 9, Omar 7, Sara 5.", "Line them up from the floor.", "Point to the shortest."], visual=["Draw 3 bars, tall to short.", "Label Ali, Omar, Sara."],
                     say="“Omar is shorter than Ali. Sara is shorter than Omar. So Sara is the shortest.”",
                     tools=[{"k": "unitmeasure", "mode": "height", "items": [{"name": "Ali", "len": 9}, {"name": "Omar", "len": 7}, {"name": "Sara", "len": 5}], "unit": "cubes"}])),
    _gd(intro="In this box we order 3 numbers.", steps=["Look at the tens.", "14 has 1 ten: smallest.", "40 and 41: 4 tens. 40 has 0 ones."], point="Compare the tens first, then the ones.",
        ell="Frame: “___ is smallest.”", tier2="Build each number with rods and cubes.", watch="Putting 40 before 14 (reading digits). Response: “How many tens?”",
        tools=[{"k": "numberline", "from": 10, "to": 45, "step": 5, "marks": [14, 40, 41]}],
        support=dict(concrete=["Build 41, 14 and 40 with ten rods and cubes.", "Count the rods: 4, 1, 4.", "14 has the fewest tens. 40 has fewer ones than 41."],
                     visual=["Mark 14, 40, 41 on a number line.", "Read them from left to right."], say="“Fewer tens means smaller.”",
                     tools=[{"k": "bundles", "tens": 4, "ones": 1}, {"k": "numberline", "from": 10, "to": 45, "step": 5, "marks": [14, 40, 41]}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 10}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[10, 7, "−3"]]}, {"k": "partwhole", "whole": 10, "parts": [3, "?"], "answer": 7}],
        [{"k": "clock", "time": "5:00", "to": "6:00"}, {"k": "timeline", "start": "5:00", "end": "6:00", "ticks": 30}],
        [{"k": "unitmeasure", "mode": "height", "items": [{"name": "Ali", "len": 9}, {"name": "Omar", "len": 7}, {"name": "Sara", "len": 5}], "unit": "cubes"}, {"k": "numrods", "rods": [9, 7, 5]}, {"k": "cube", "towers": [9, 7, 5]}],
        [{"k": "numberline", "from": 10, "to": 45, "step": 5, "marks": [14, 40, 41]}, {"k": "bundles", "tens": 4, "ones": 1}, {"k": "base10", "a": 41, "op": "show", "cols": ["T", "O"]}],
    ],
    "prereq": [
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": [{"name": "square", "rotate": 30}], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["square"]}],
        [{"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["hexagon"]}],
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["triangle"], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
    ],
    "ido": [
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["rectangle"], "show": ["sides", "vertices"]}, {"k": "grid", "cols": 10, "rows": 6}],
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]], [[0, 0], [0, 3], [3, 3]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["triangle", "right triangle"], "show": ["sides", "vertices"]}, {"k": "dots"}],
    ],
    "wedo": [
        [{"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["hexagon", {"name": "hexagon", "regular": False}], "show": ["sides", "vertices"]}, {"k": "grid", "cols": 10, "rows": 6}],
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["triangle"], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
        [{"k": "geoboard", "size": 5, "shapes": [[[2, 0], [3, 1], [2, 4], [1, 1]], [[1, 0], [3, 0], [4, 2], [0, 2]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["kite", "trapezoid"], "show": ["sides", "vertices"]}, {"k": "dots"}],
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]], [[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["triangle", "pentagon"], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
    ],
    "youdo": [
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides", "vertices"]}, {"k": "grid", "cols": 10, "rows": 6}],
        [{"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 2], [0, 2]]], "show": ["sides"]}, {"k": "grid", "cols": 6, "rows": 2}, {"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}],
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["isosceles triangle"], "show": ["sides", "vertices"]}, {"k": "dots"}],
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides", "vertices"]}, {"k": "grid", "cols": 10, "rows": 6}],
        [{"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["hexagon", {"name": "hexagon", "regular": False}], "show": ["sides", "vertices"]}, {"k": "dots"}],
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["triangle"], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
        [{"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 1], [4, 3], [3, 4], [1, 4], [0, 3], [0, 1]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["octagon"], "show": ["sides", "vertices"]}, {"k": "grid", "cols": 20, "rows": 6}],
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]], [[0, 4], [4, 4], [2, 0]], [[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["rectangle", "triangle", "square"], "show": ["sides", "vertices"]}, {"k": "dots"}],
    ],
    "exit": [
        [{"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["pentagon"], "show": ["sides", "vertices"]}, {"k": "grid", "cols": 10, "rows": 6}],
        [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["rectangle"], "show": ["sides", "vertices"]}, {"k": "dots"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 10}, {"k": "dotcards", "n": 10, "layout": "frame"}),
        ({"k": "clock", "time": "5:00", "to": "6:00"}, {"k": "clock", "time": "5:00", "digital": True}),
        ({"k": "cube", "towers": [9, 7, 5]}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "Ali", "len": 9}, {"name": "Omar", "len": 7}, {"name": "Sara", "len": 5}], "unit": "cubes"}),
        ({"k": "base10", "a": 41, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 10, "to": 45, "step": 5, "marks": [14, 40, 41]}),
    ],
    "prereq": [
        ({"k": "shapes2d", "shapes": [{"name": "square", "rotate": 30}], "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}),
        ({"k": "patternblocks", "pieces": ["hexagon"]}, {"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides", "vertices"]}),
        ({"k": "shapes2d", "shapes": ["triangle"], "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]]], "show": ["sides", "vertices"]}),
    ],
    "ido": [
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["rectangle"], "show": ["sides", "vertices"]}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]], [[0, 0], [0, 3], [3, 3]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["triangle"], "show": ["sides", "vertices"]}),
    ],
    "wedo": [
        ({"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides", "vertices"]}),
        ({"k": "shapes2d", "shapes": ["triangle"], "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]]], "show": ["sides", "vertices"]}),
        ({"k": "geoboard", "size": 5, "shapes": [[[2, 0], [3, 1], [2, 4], [1, 1]], [[1, 0], [3, 0], [4, 2], [0, 2]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["kite", "trapezoid"], "show": ["sides", "vertices"]}),
        ({"k": "shapes2d", "shapes": ["triangle", "pentagon"], "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]], [[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]]], "show": ["sides", "vertices"]}),
    ],
    "youdo": [
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides", "vertices"]}),
        ({"k": "geoboard", "size": 7, "shapes": [[[0, 0], [6, 0], [6, 2], [0, 2]]], "show": ["sides"]}, {"k": "grid", "cols": 6, "rows": 2}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["triangle"], "show": ["sides", "vertices"]}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "grid", "cols": 10, "rows": 6}),
        ({"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides", "vertices"]}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["triangle"], "show": ["sides", "vertices"]}),
        ({"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 1], [4, 3], [3, 4], [1, 4], [0, 3], [0, 1]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["octagon"], "show": ["sides", "vertices"]}),
        ({"k": "dots"}, {"k": "position"}),
    ],
    "exit": [
        ({"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]]], "show": ["sides", "vertices"]}, {"k": "shapes2d", "shapes": ["pentagon"], "show": ["sides", "vertices"]}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "vertices"]}, {"k": "dots"}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 10 − 3 on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='tap', card='word', prompt='Point to the right time.', choices=["5 o'clock", "6 o'clock", "7 o'clock"], answer="6 o'clock", correct_when="Points to or taps 6 o'clock: 6 o’clock", tool={'k': 'clock', 'time': '5:00', 'to': '6:00'}),
        dict(mode='tap', card='word', prompt='Point to the shortest.', choices=['ali', 'omar', 'sara'], answer='sara', correct_when='Points to or taps sara: Sara', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'Ali', 'len': 9}, {'name': 'Omar', 'len': 7}, {'name': 'Sara', 'len': 5}], 'unit': 'cubes'}),
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 14, 40, 41', tool={'k': 'numberline', 'from': 10, 'to': 45, 'step': 5, 'marks': [14, 40, 41]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it a square?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes (a turned square is still a square)', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 0], [3, 0], [3, 3], [0, 3]]], 'show': ['sides', 'vertices']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many sides on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], 'show': ['sides', 'vertices']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many vertices on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 4], [4, 4], [2, 0]]], 'show': ['sides', 'vertices']}),
    ],
    "ido": [
        dict(mode='build', prompt='Use bands on the geoboard to show a rectangle.', correct_when='Builds it: e.g. 6 squares long and 3 squares tall. A rectangle has 4 sides and 4 vertices.', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 0], [4, 0], [4, 2], [0, 2]]], 'show': ['sides', 'vertices']}),
        dict(mode='build', prompt='Use bands on the geoboard to show 2 different triangles.', correct_when='Builds it: e.g. a small one and a big tall one. A triangle has 3 sides and 3 vertices.', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 4], [4, 4], [2, 0]], [[0, 0], [0, 3], [3, 3]]], 'show': ['sides', 'vertices']}),
    ],
    "wedo": [
        dict(mode='build', prompt='Use bands on the geoboard to show a hexagon.', correct_when='Builds it: e.g. an L shape or a long hexagon. A hexagon has 6 sides and 6 vertices.', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], 'show': ['sides', 'vertices']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it a triangle?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. The sides are not straight.', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 4], [4, 4], [2, 0]]], 'show': ['sides', 'vertices']}),
        dict(mode='build', prompt='Use bands on the geoboard to show it.', correct_when='Builds it: any 4-sided shape that is not a square or a rectangle (e.g. a kite). It has 4 sides.', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[2, 0], [3, 1], [2, 4], [1, 1]], [[1, 0], [3, 0], [4, 2], [0, 2]]], 'show': ['sides', 'vertices']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: can it be a triangle?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. I can see 4 sides, so it has at least 4 sides. It could be a pentagon.', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 4], [4, 4], [2, 0]], [[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]]], 'show': ['sides', 'vertices']}),
    ],
    "youdo": [
        dict(mode='build', prompt='Use bands on the geoboard to show a square.', correct_when='Builds it: e.g. 3 by 3 squares. A square has 4 sides and 4 vertices.', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 0], [3, 0], [3, 3], [0, 3]]], 'show': ['sides', 'vertices']}),
        dict(mode='build', prompt='Use bands on the geoboard to show it.', correct_when='Builds it: a 6 by 2 rectangle. A rectangle has 4 sides and 4 vertices.', tool={'k': 'geoboard', 'size': 7, 'shapes': [[[0, 0], [6, 0], [6, 2], [0, 2]]], 'show': ['sides']}),
        dict(mode='build', prompt='Use bands on the geoboard to show a tall, thin triangle.', correct_when='Builds it: any tall, thin triangle. A triangle has 3 sides and 3 vertices.', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 4], [4, 4], [2, 0]]], 'show': ['sides', 'vertices']}),
        dict(mode='build', prompt='Use bands on the geoboard to show 2 different squares.', correct_when='Builds it: e.g. a 2 by 2 and a 4 by 4 square. Each has 4 sides.', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 0], [3, 0], [3, 3], [0, 3]]], 'show': ['sides', 'vertices']}),
        dict(mode='build', prompt='Use bands on the geoboard to show 2 different hexagons.', correct_when='Builds it: any two different 6-sided shapes. Each has 6 sides and 6 vertices.', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], 'show': ['sides', 'vertices']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Saad right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. It has 4 sides, so it is not a triangle.', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 4], [4, 4], [2, 0]]], 'show': ['sides', 'vertices']}),
        dict(mode='build', prompt='Use bands on the geoboard to show a shape with 8 vertices.', correct_when='Builds it: octagon (any shape with 8 straight sides)', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[1, 0], [3, 0], [4, 1], [4, 3], [3, 4], [1, 4], [0, 3], [0, 1]]], 'show': ['sides', 'vertices']}),
        dict(mode='build', prompt='Put a counter below it.', correct_when='Builds it: a rectangle in the middle, a triangle above it and a square below it', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 0], [4, 0], [4, 2], [0, 2]], [[0, 4], [4, 4], [2, 0]], [[0, 0], [3, 0], [3, 3], [0, 3]]], 'show': ['sides', 'vertices']}),
    ],
    "exit": [
        dict(mode='build', prompt='Use bands on the geoboard to show a shape with 5 straight sides.', correct_when='Builds it: pentagon (5 sides and 5 vertices)', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]]], 'show': ['sides', 'vertices']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: can you draw 2 rectangles that are the same?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes (true): draw the same rectangle twice.', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[0, 0], [4, 0], [4, 2], [0, 2]]], 'show': ['sides', 'vertices']}),
    ],
})
