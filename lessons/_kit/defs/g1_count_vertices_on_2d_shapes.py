"""G1 · Count vertices on 2D shapes.
Sources: WRM Y2 Autumn Block 3 Step 3 teaching slides, worksheet, TA pre-teach and TA worksheet, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn as clean svg: big flat shapes with thick outlines,
red rings on the vertices in the model, regular and irregular shapes in different orientations."""
import svg
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs.g1_count_sides_on_2d_shapes import shape as side_shape
from defs._g1_shapes import (pic, pics, turn, star, _F, FILLS, INK, frame, GAP,
                             SQUARE, TRI, PENT, HEX, OCT, RECT, THIN, L_SHAPE, ARROW, TRI_R, CHEVRON, BOW, KIM5,
                             KITE, ARROW7, PENT_FAT, HOUSE_R)
from defs.g1_count_sides_on_2d_shapes import C_HEX


def vsent(name=None):
    nm = name if name else GAP
    return frame(f'A {nm} has {BOX} vertices.')


def pattern():
    """Ann's pattern: term 1 square, term 2 square + triangle, term 3 square + triangle + square, with a box under each."""
    s, gap, tw = 46, 8, 0
    terms = [["s"], ["s", "t"], ["s", "t", "s"]]
    body, x = "", 14
    for n, t in enumerate(terms, 1):
        w = len(t) * (s + gap) - gap
        body += f'<text x="{x + w/2:.1f}" y="26" {_F} font-size="21" font-weight="700" text-anchor="middle">term {n}</text>'
        xx = x
        for k in t:
            if k == "s":
                body += f'<rect x="{xx}" y="44" width="{s}" height="{s}" fill="{FILLS["green"]}" stroke="{INK}" stroke-width="3"/>'
            else:
                body += f'<polygon points="{xx},{44+s} {xx+s},{44+s} {xx+s/2},44" fill="{FILLS["purple"]}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            xx += s + gap
        body += f'<rect x="{x + w/2 - 24:.1f}" y="{s+62}" width="48" height="48" rx="5" fill="white" stroke="{INK}" stroke-width="2.4"/>'
        x += w + 40
    return svg._svg(x - 26, s + 120, body).replace('<svg ', '<svg data-write="1" ', 1)


def sv_count(items, size=96, gap=36):
    """shapes in a row, each with a big 'sides' box and 'vertices' box under it."""
    from defs._g1_shapes import _body
    cw = 200 + gap
    body = ""
    for n, it in enumerate(items):
        x0 = n * cw + gap / 2
        body += _body(it, x0 + (200 - size) / 2, 6, size, 3.8)
        for r, word in enumerate(["sides", "vertices"]):
            y = size + 22 + r * 74
            body += (f'<rect x="{x0}" y="{y}" width="62" height="62" rx="6" fill="white" stroke="{INK}" stroke-width="2.6"/>'
                     f'<text x="{x0+72}" y="{y+42}" {_F} font-size="30">{word}</text>')
    return svg._svg(round(len(items) * cw), size + 22 + 2 * 74, body).replace('<svg ', '<svg data-write="1" ', 1)

L = dict(
    id="G1_Count_vertices_on_2D_shapes", warm_h=30, check_h=46,
    tools=["dots", "grid", "counters", "timer"],
    grade="Grade 1",
    title="Count vertices on 2D shapes",
    ican="I can count the vertices of a 2D shape.",
    ccss="1.G.A.1",
    wrm="WRM Year 2 · Autumn Block 3 · Step 3",
    warm_domains=["Number", "Money", "Subtract", "Data"],
    warm=[
        dict(low=dict(q=f'What comes next?<p class="big">68, 69, {SBOX}</p>', a="70", slide="What comes next? 68, 69, ___"),
             high=dict(q=f'Count in 2s.<p class="big">14, 16, 18, {SBOX}</p>', a="20", slide="Count in 2s: 14, 16, 18, ___")),
        dict(low=dict(q=f'Which coin is worth more?{choices(["a nickel", "a quarter"])}', a="a quarter", slide="Which coin is worth more: a nickel or a quarter?"),
             high=dict(q=f'1 dime and 3 pennies =<p class="big">{SBOX} cents</p>', a="13", slide="1 dime and 3 pennies = ___ cents")),
        dict(low=dict(q=f'<p class="big">9 − 4 = {SBOX}</p>', a="5", slide="9 − 4 = ___"),
             high=dict(q=f'<p class="big">67 − 20 = {SBOX}</p>', a="47", slide="67 − 20 = ___")),
        dict(low=dict(q=f'Pet vote: cat 4, fish 6, bird 3. Which has the <b>fewest</b> votes?{choices(["cat", "fish", "bird"])}', a="bird (3 votes)", slide="Pet vote: cat 4, fish 6, bird 3. Which has the fewest votes?"),
             high=dict(q=f'Colour vote. Which colour has the <b>most</b>? {SBOX}<p>red, blue, red, green, red, blue, red, green, blue</p>', a="red (4 red, 3 blue, 2 green)", slide="Colour vote: red, blue, red, green, red, blue, red, green, blue. Which colour has the most?")),
    ],
    prereq=[
        dict(q=f'Count the sides. <div class="vis">{pic(RECT, 110, "green", write=False)}</div> {SBOX}', a="4", slide="Count the sides of the rectangle."),
        dict(q=f'What is this shape called? <div class="vis">{pic(HEX, 90, "orange", write=False)}</div>{choices(["hexagon", "pentagon"])}', a="hexagon", slide="What is this shape called? hexagon or pentagon?"),
        dict(q=f'Is the red line a side? <div class="vis">{side_shape(SQUARE, 90, "blue", hi=1, write=False)}</div>{yes_no()}', a="Yes", slide="Is the red line a side?"),
    ],
    intro=dict(
        vocab=[("vertex", "where two sides meet"), ("vertices", "more than one vertex"), ("side", "a straight edge")],
        svg=pic(SQUARE, 130, "green", rings="num", write=False),
        rule="Find where two sides meet. Circle each vertex as you count. Stop at the start.",
        stem="A ___ has ___ vertices.",
    ),
    ido=[
        dict(prompt="Circle each vertex. Count.", svg=pics([(SQUARE, "blue"), (PENT, "blue"), (TRI, "blue"), (OCT, "blue")], size=100, per=4, letters=False, box="under", gap=30),
             work=vsent("octagon"), a="square 4 · pentagon 5 · triangle 3 · octagon 8. An octagon has 8 vertices.",
             notes="DO: Point to the top left corner of the square. SAY: 'Two sides meet here. This is a vertex.' Circle it. Circle and count all 4. Write 4. Do the pentagon (5) and the triangle (3) the same way. ASK: 'How did you count the vertices?' Then the octagon: circle and count 8. Students say: 'An octagon has 8 vertices.'"),
        dict(prompt="Mo puts a dot on each vertex.", svg=pic(turn(PENT_FAT, 12), 200, "yellow", mo=True), work=frame(f'This shape has {BOX} vertices.'),
             a="5 vertices",
             notes="SAY: 'Mo puts a dot on each vertex. Then Mo counts the dots.' Count the dots with the class: 1 to 5. ASK: 'Why does a dot help?' (You do not count a vertex twice. You do not miss one.)"),
    ],
    wedo=[
        dict(prompt="Circle each vertex. How many?", svg=pic(BOW, 130, "purple"), work=frame(f'This shape has {BOX} vertices.'), a="6 vertices",
             notes="ASK: 'Where will you start? Circle that vertex first.' Partners circle and count together. Check: the two dents in the ends are vertices too, so 6 in all."),
        dict(prompt="Count the sides and the vertices.", svg=sv_count([(TRI, "blue"), (SQUARE, "orange")]),
             work=frame(f'The numbers are the {GAP}'),
             a="triangle 3 sides 3 vertices · square 4 sides 4 vertices. The numbers are the same.",
             notes="SAY: 'Dora noticed a pattern.' Count sides, then vertices, on each shape. ASK: 'What do you notice?' (The same number.) SAY: 'A shape has the same number of sides and vertices.'"),
        dict(prompt="Tiny says 5 vertices. Agree?", svg=pic(star(5), 210, "yellow", rings=[0, 2, 4, 6, 8]),
             work=yes_no() + frame(f'It has {BOX} vertices.'), a="No. Tiny missed the inside vertices. It has 10 vertices.",
             notes="ASK: 'Look at Tiny's circles. Has Tiny circled every place where two sides meet?' Point to an inside corner. SAY: 'Two sides meet here too. It is a vertex.' Circle the 5 inside ones: 10 in all."),
        dict(prompt="4 vertices: tick what it could be.",
             svg=pics([(SQUARE, "blue"), (TRI, "green"), (turn(RECT, -15), "yellow"), (PENT, "pink"), ("circle", "orange"), (KITE, "purple")], size=82, per=3, box="side", gap=40),
             a="A, C and F (square, rectangle, kite)",
             notes="ASK: 'How many vertices on each one?' Count each shape together. SAY: 'A circle has no vertices: it has no straight sides.' Tick the ones with 4: square, rectangle, kite."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the vertices.", svg=svg.side_by_side(pic(turn(PENT, 36), 130, "orange", write=False), pic(turn(TRI, 90), 130, "blue", write=False), gap=50).replace('<svg ', '<svg data-write="1" ', 1),
             work=vsent("pentagon") + vsent("triangle"), a="A pentagon has 5 vertices. A triangle has 3 vertices."),
        dict(stars=1, prompt="Count the vertices. Name it.", svg=pic(turn(SQUARE, 45), 130, "green"), work=vsent(), a="A square has 4 vertices."),
        dict(stars=1, prompt="Count the vertices. Name it.", svg=pic(turn(HEX, 30), 130, "pink"), work=vsent(), a="A hexagon has 6 vertices."),
        dict(stars=2, prompt="Mark each vertex. How many?", svg=pic(star(4), 200, "yellow"), work=frame(f'The star has {BOX} vertices.'), a="8 vertices"),
        dict(stars=2, wide=True, prompt="Tick the shapes with 4 vertices.",
             svg=pics([(TRI_R, "pink"), (turn(SQUARE, 20), "yellow"), (ARROW, "purple"), (L_SHAPE, "green"), (THIN, "orange"), (PENT, "blue")], size=130, per=6, box="side"),
             a="B, C and E"),
        dict(stars=2, wide=True, prompt="Tick the shapes with 6 vertices.",
             svg=pics([(HEX, "orange"), (TRI, "blue"), (CHEVRON, "pink"), (turn(L_SHAPE, 90), "yellow"), (KIM5, "grey"), (OCT, "green")], size=130, per=6, box="side"),
             a="A, C and D"),
        dict(stars=3, prompt="More vertices than a triangle, fewer than a hexagon?",
             svg=svg.side_by_side(pic(TRI, 80, "blue", write=False), pic(HEX, 80, "pink", write=False), gap=60),
             work=frame(f'It has {BOX} vertices.') + frame(f'It could be a {GAP}'), a="4 or 5. It could be a square, a rectangle or a kite (4 vertices), or a pentagon (5 vertices)."),
        dict(stars=3, prompt="Count the vertices in each term.", svg=pattern(),
             work=frame(f'Term 4 will have {BOX} vertices.'), a="4, 7, 11. Term 4 (square, triangle, square, triangle) has 14 vertices."),
    ],
    exit=[
        dict(wide=True, prompt="Count the vertices.", svg=svg.side_by_side(pic(HOUSE_R, 120, "green", write=False), pic(C_HEX, 120, "purple", write=False), gap=40).replace('<svg ', '<svg data-write="1" ', 1),
             work=vsent("pentagon") + vsent("hexagon"), a="A pentagon has 5 vertices. A hexagon has 6 vertices."),
        dict(wide=True, prompt="Circle each vertex. Count.", svg=pic(ARROW7, 130, "orange"), work=frame(f'This shape has {BOX} vertices.'), a="7 vertices"),
    ],
)

# ---------- Guide D (Y2 Aut B3 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 3 · Step 3 · Count vertices on 2-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/1AKFyYkrt0kxC2hFvVxfEzwLa7hajau1e/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A vertex is the point where two sides meet. Count the vertices by marking each one so none is missed or counted twice: “A ___ has ___ vertices.”</p>
<div class="dnm"><b>Do not miss:</b> circle or dot each vertex as you count. Look for hidden vertices on stars and arrows. A shape has the same number of sides and vertices.</div>
<h4>Key model</h4><p>A shape card: circle each vertex (red rings), or put a dot on each one like Mo, then count the marks.</p>
<h4>Avoid</h4><p>Saying only “corner”. Use vertex (one) and vertices (more than one). Do not name a shape and guess the number: count.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: number, money, subtract, data.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count sides: a rectangle has 4.</li><li>Name a shape: hexagon.</li><li>Know what a side is: the red line is a side.</li></ul>
<div class="dnm"><b>Gate:</b> if counting sides is not secure, stay there first. Vertex counting uses the same mark-as-you-count habit: run the WR TA pre-teach on non-standard shapes.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>vertex</b> = where two sides meet</li><li><b>vertices</b> = more than one vertex</li><li><b>side</b> = a straight edge</li></ul>
<h4>Teacher words</h4><ul><li>“A vertex is where two sides meet.”</li><li>“Mark each vertex so you do not miss one or count it twice.”</li><li>“How do you know you have counted all the vertices?”</li><li>“How many sides? How many vertices? What do you notice?”</li></ul>
<h4>Routine</h4><p>See it, touch each vertex, mark it, say the total. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Recap: count sides, marking each one.</li><li>Define: a vertex is where two sides meet.</li><li>Circle every vertex on a standard shape, then count.</li><li>Mark each vertex with a dot (Mo's method).</li><li>Count on rotated and irregular shapes.</li><li>Then reason: sides = vertices; what could a shape be?</li></ol>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A circles, partner B counts aloud and says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>Star counted as 5 (Tiny):</b> “Mark every point where two sides meet.” Circle all 10.</li><li><b>Sides and vertices with different counts:</b> count both on the same shape: they match.</li><li><b>“2 vertices” is possible:</b> try to draw it, the sides will not close. The fewest is 3.</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep shape cards and pencils for marking on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: define vertex, mark, count on standard shapes. Leave the ★★★ pattern and “what could it be” until counting is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>A wonky pentagon has 5 vertices, a wonky hexagon has 6. Shows: counts vertices on named shapes, whatever they look like.</li><li>Arrow shape: 7 vertices. Shows: marking method, no missed vertices.</li></ul>
<h4>Show call</h4><p>Show a cross shape (like a plus sign). “How many vertices? How do you know you counted them all?” (12.) Expect: “I marked every one.”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“A ___ has ___ vertices.” “I marked each vertex, so I counted them all.”</p><h4>Support</h4><p>Shape cards, dot stickers to put on vertices, a pencil to circle each vertex.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Let students point before they write.")
for p, g in zip(L["prereq"], [
    _gd(point="Count sides by marking each one.", say="“Count the sides. Mark each one.”", ell="Point to one side and say “side”; students echo.",
        tier2="Trace each side of a real rectangle tile with a finger.", watch="Counting the same side twice. Response: “Put a mark on each side as you count.”"),
    _gd(point="Name a common 2D shape.", say="“What shape is this? How do you know?”", ell="Forced choice: point to each word as you read it.",
        tier2="Count the sides first: 6 sides means hexagon.", watch="Guessing from the look. Response: “Count the sides to be sure.”"),
    _gd(point="A side is a straight edge of the shape.", say="“Show me one straight side.”", ell="Gesture: run a finger along the red line and say “side”.",
        tier2="Trace the red side on a real square tile.", watch="Pointing to a corner as a side. Response: “A side is a line. A corner is a point.”",
        stuck="Gate: if side is not secure, run the TA pre-teach (mark and count sides) before the main lesson."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="A vertex is where two sides meet. Count the vertices by marking each one.",
                       ell="Pre-teach 3 words only: vertex, vertices, side. Say each word, students repeat, touch a vertex on a tile.",
                       student="“A ___ has ___ vertices.” Rehearse: choral, partner, on your own.",
                       tier2="Give each student a real shape card and a dot sticker for each vertex before any writing.")
for p, g in zip(L["ido"], [
    _gd(point="Circle each vertex, then count: square 4, pentagon 5, triangle 3, octagon 8.", say="“A vertex is where two sides meet. Circle it. Count.”", student="“An octagon has 8 vertices.”",
        ell="Say “vertex” for one and “vertices” for more than one; students echo.", tier2="Hold a real tile and touch each vertex before circling.",
        watch="Counting sides and calling them vertices. Response: “Touch the point where two sides meet, not the line.”"),
    _gd(point="Mo puts a dot on each vertex so none is missed or counted twice.", say="“Mark each vertex so you do not miss one or count it twice.”", student="“I marked each vertex, so I counted them all.”",
        ell="Partner echo: “dot, count”.", tier2="Put real dot stickers on the vertices of a card.",
        watch="Starting the count again at the end. Response: “Stop when you reach your first dot.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Dents in a shape are vertices too.", say="“Where will you start? Circle that one first.”", ell="Partner A circles, partner B counts aloud.",
        tier2="Rotate the card so one vertex points up; start there.", watch="Missing the inward vertices at the ends. Response: “Do two sides meet here? Then it is a vertex.”"),
    _gd(point="A shape has the same number of sides and vertices.", say="“How many sides? How many vertices? What do you notice?”", student="“It has the same number of sides and vertices.”",
        ell="Sentence frame on the board: “A triangle has ___ sides and ___ vertices.”", tier2="Count sides with one colour of mark and vertices with another.",
        watch="Different numbers for sides and vertices. Response: “Count both again on the same shape. They match.”"),
    _gd(point="A star has 10 vertices: 5 outside and 5 inside.", say="“Mark every point where two sides meet.”", student="“Tiny is wrong. Tiny missed the inside vertices. It has 10.”",
        ell="Point and say “inside vertex, outside vertex”.", tier2="Put a dot sticker on each vertex, then count the stickers.",
        watch="Counting only the 5 points (Tiny's answer). Response: “Do two sides meet here, inside the star?”", reveals="Whether students check every place two sides meet."),
    _gd(point="Reason from a number of vertices: 4 vertices could be a square, a rectangle or a kite.", say="“What could Alex's shape be? What could it not be?”", student="“It could be a ___ because it has 4 vertices.”",
        ell="Forced choice per shape: “4 vertices or not 4?”", tier2="Count each shape on a real tile first.",
        watch="Ticking the circle. Response: “A circle has no straight sides, so it has no vertices.”"),
]): p["guide"] = g
_steps = "1. Find where two sides meet. 2. Circle it. 3. Count each circle. 4. Say “A ___ has ___ vertices.”"
for p, g in zip(L["youdo"], [
    _gd(point="Count the vertices of a pentagon and a triangle.", steps=_steps, tell="“Circle each vertex. Stop when you get back to the start.”",
        ell="Point to the word vertices in the frame and read it together.", tier2="Trace a tile of the same shape first and put a sticker on each vertex.",
        watch="Writing the side count without checking. Response: “Circle the vertices. Do they match the sides?”"),
    _gd(point="A square has 4 vertices.", steps=_steps + " 5. Write the name.", tell="“Write the number and the name.”",
        ell="Word bank: triangle, square, pentagon, hexagon.", tier2="Forced choice: “Is it 3 or 4 vertices?”",
        watch="Writing the name with no count, or the count with no name. Response: “Fill both gaps.”"),
    _gd(point="A hexagon has 6 vertices.", steps=_steps + " 5. Write the name.", tell="“6 vertices: which shape is that?”",
        ell="Word bank on the board with a picture for each name.", tier2="Put a counter on each vertex, then count the counters.",
        watch="Losing the start. Response: “Put a dot at the start vertex.”"),
    _gd(point="★★ A star has inside and outside vertices: 8.", steps="1. Circle the 4 points. 2. Circle the 4 inside vertices. 3. Count all the circles.", tell="“Look inside the star. Two sides meet there too.”",
        ell="Gesture: point in, point out.", tier2="Use two colours: one for outside points, one for inside.",
        watch="Writing 4 (only the points). Response: “Do two sides meet here? Circle it.”"),
    _gd(point="★★ Count every shape, whatever it looks like.", steps="1. Circle the vertices of each shape. 2. Count. 3. Tick if it is 4.", tell="“Look out for shapes that look like triangles but have 4 vertices.”",
        ell="Students say “It has ___ vertices” for each letter.", tier2="Do one shape at a time; cover the rest with paper.",
        watch="Missing the arrow (C) or the thin rectangle (E). Response: “Count them. Both have 4.”", reveals="Counts every shape instead of picking by look."),
    _gd(point="★★ Wonky shapes with 6 vertices count too.", steps="1. Circle the vertices of each shape. 2. Count. 3. Tick if it is 6.", tell="“Check the inside vertices too.”",
        ell="Partner says each count aloud before ticking.", tier2="Mark the vertices of each shape first, then tick.",
        watch="Ticking only the regular hexagon. Response: “Count C and D. How many vertices?”"),
    _gd(point="★★★ More than 3 but fewer than 6 vertices: 4 or 5.", steps="1. A triangle has 3 vertices. 2. A hexagon has 6. 3. Find numbers between: 4, 5. 4. Name or draw a shape.", tell="“Find a number bigger than 3 and smaller than 6.”",
        ell="Teach “more than” and “fewer than” with fingers.", tier2="Give a number track 3 to 6 and shape tiles to try.",
        watch="Choosing 3 or 6 (not between). Response: “Is 6 fewer than 6?”", reveals="Reasons from a number of vertices. Skip if overloaded."),
    _gd(point="★★★ Add the vertices of each shape in a term: 4, 7, 11, then 14.", steps="1. Count the square: 4. 2. Count the triangle: 3. 3. Add for each term. 4. Draw term 4 and count.", tell="“A square has 4. A triangle has 3. Add them up.”",
        ell="Frame: “Term ___ has ___ vertices.”", tier2="Use cubes: 4 for a square, 3 for a triangle, then count all.",
        watch="Counting shapes instead of vertices (1, 2, 3). Response: “Count the vertices, not the shapes.”", reveals="Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Count vertices on named shapes: pentagon 5, hexagon 6.", ell="Read the frames aloud before students start.", tier2="Allow dot stickers on the vertices.",
        watch="Writing the same number for both. Response: “Circle and count each one.”", reveals="Counts vertices on named shapes."),
    _gd(point="Mark and count the vertices of an arrow: 7.", ell="Remind: “vertex = where two sides meet”.", tier2="Allow students to turn the sheet.",
        watch="Missing the two vertices where the head meets the stick. Response for tomorrow: re-run Mo's dot method.", reveals="Marking method, no missed vertices."),
]): p["guide"] = g
