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
    art = "An" if name and name[0] in "aeiou" else "A"
    return frame(f'{art} {nm} has {BOX} vertices.')


def pattern():
    """Amal's pattern: term 1 square, term 2 square + triangle, term 3 square + triangle + square, with a box under each."""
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
        body += f'<rect x="{x + w/2 - 36:.1f}" y="{s+62}" width="72" height="48" rx="5" fill="white" stroke="{INK}" stroke-width="2.4"/>'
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


def sv_rows(items, size=110, gap=26):
    """one row per shape: the shape on the left, a 'sides' box and a 'vertices' box on the right (narrow, for a half-width cell)."""
    from defs._g1_shapes import _body
    rh = max(size, 2 * 66 + 10) + gap
    body = ""
    for n, it in enumerate(items):
        y0 = n * rh + 6
        body += _body(it, 8, y0 + (rh - gap - size) / 2, size, 3.8)
        for r, word in enumerate(["sides", "vertices"]):
            y = y0 + (rh - gap - 142) / 2 + r * 76
            bw = 66 if r == 0 else 80                           # two box widths: not read as a number track
            body += (f'<rect x="{size+22}" y="{y}" width="{bw}" height="66" rx="6" fill="white" stroke="{INK}" stroke-width="2.6"/>'
                     f'<text x="{size+bw+30}" y="{y+44}" {_F} font-size="28">{word}</text>')
    return svg._svg(size + 222, len(items) * rh - gap + 12, body).replace('<svg ', '<svg data-write="1" ', 1)

L = dict(
    id="G1_Count_vertices_on_2D_shapes", warm_h=30, check_h=46,
    tools=["dots", "grid", "counters", "timer"],
    grade="Grade 1",
    title="Count vertices on 2D shapes",
    ican="I can count the vertices of a 2D shape.",
    ccss="1.G.A.1",
    wrm="WRM Year 2 · Autumn Block 3 · Step 3",
    warm_domains=["Number", "Add", "Subtract", "Data"],
    warm=[
        dict(low=dict(q=f'What comes next?<p class="big">68, 69, {SBOX}</p>', a="70", slide="What comes next? 68, 69, ___"),
             high=dict(q=f'Count in 2s.<p class="big">14, 16, 18, {SBOX}</p>', a="20", slide="Count in 2s: 14, 16, 18, ___")),
        dict(low=dict(q=f'<p class="big">7 + 8 = {SBOX}</p>', a="15", slide="7 + 8 = ___"),
             high=dict(q=f'<p class="big">47 = {SBOX} + 7</p>', a="40", slide="47 = ___ + 7")),
        dict(low=dict(q=f'<p class="big">9 − 4 = {SBOX}</p>', a="5", slide="9 − 4 = ___"),
             high=dict(q=f'<p class="big">67 − 20 = {SBOX}</p>', a="47", slide="67 − 20 = ___")),
        dict(low=dict(q=f'Pet vote: cat 4, fish 6, bird 3. Which has the <b>fewest</b> votes?{choices(["cat", "fish", "bird"])}', a="bird (3 votes)", slide="Pet vote: cat 4, fish 6, bird 3. Which has the fewest votes?"),
             high=dict(q=f'Color vote. Which color has the <b>most</b>? {SBOX}<p>red, blue, red, green, red, blue, red, green, blue</p>', a="red (4 red, 3 blue, 2 green)", slide="Color vote: red, blue, red, green, red, blue, red, green, blue. Which color has the most?")),
    ],
    prereq=[
        dict(q=f'Count the sides. <div class="vis">{pic(RECT, 110, "green", write=False)}</div><p class="frame">{BOX} sides</p>', a="4", slide="Count the sides of the rectangle."),
        dict(q=f'Circle the name of this shape. <div class="vis">{pic(HEX, 90, "orange", write=False)}</div>{choices(["hexagon", "pentagon"])}', a="hexagon", slide="Circle the name of this shape: hexagon or pentagon."),
        dict(q=f'Is the red line a side? Circle Yes or No. <div class="vis">{side_shape(SQUARE, 90, "blue", hi=1, write=False)}</div>{yes_no()}', a="Yes", slide="Is the red line a side? Circle Yes or No."),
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
        dict(prompt="Mo puts a dot on each vertex. Count the dots.", svg=pic(turn(PENT_FAT, 12), 150, "yellow", mo=True), work=frame(f'It has {BOX} vertices.'),
             a="5 vertices",
             notes="SAY: 'Mo puts a dot on each vertex. Then Mo counts the dots.' Count the dots with the class: 1 to 5. ASK: 'Why does a dot help?' (You do not count a vertex twice. You do not miss one.)"),
    ],
    wedo=[
        dict(prompt="Circle each vertex. Count the vertices.", svg=pic(turn(BOW, 90), 130, "purple"), work=frame(f'It has {BOX} vertices.'), a="6 vertices",
             notes="ASK: 'Where will you start? Circle that vertex first.' Partners circle and count together. Check: the two dents in the ends are vertices too, so 6 in all."),
        dict(prompt="Count the sides and the vertices.", svg=sv_rows([(TRI, "blue"), (SQUARE, "orange")], size=84, gap=18),
             work=frame(f'The numbers are the {GAP}'),
             a="triangle 3 sides 3 vertices · square 4 sides 4 vertices. The numbers are the same.",
             notes="SAY: 'Dana noticed a pattern.' Count sides, then vertices, on each shape. ASK: 'What do you notice?' (The same number.) SAY: 'A shape has the same number of sides and vertices.'"),
        dict(prompt="Dawood says it has 5 vertices. Circle Yes or No.", svg=pic(star(5), 210, "yellow", rings=[0, 2, 4, 6, 8]),
             work=yes_no() + frame(f'It has {BOX} vertices.'), a="No. Dawood missed the inside vertices. It has 10 vertices.",
             notes="ASK: 'Look at Dawood's circles. Has Dawood circled every place where two sides meet?' Point to an inside corner. SAY: 'Two sides meet here too. It is a vertex.' Circle the 5 inside ones: 10 in all."),
        dict(prompt="A shape has 4 vertices. Circle what it could be.",
             svg=pics([(SQUARE, "blue"), (TRI, "green"), (turn(RECT, -15), "yellow"), (PENT, "pink"), ("circle", "orange"), (KITE, "purple")], size=82, per=3, gap=40),
             a="A, C and F (square, rectangle, kite)",
             notes="ASK: 'How many vertices on each one?' Count each shape together. SAY: 'A circle has no vertices: it has no straight sides.' Circle the ones with 4: square, rectangle, kite."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Count the vertices.", svg=svg.side_by_side(pic(turn(PENT, 36), 130, "orange", write=False), pic(turn(TRI, 90), 130, "blue", write=False), gap=50).replace('<svg ', '<svg data-write="1" ', 1),
             work=vsent("pentagon") + vsent("triangle"), a="A pentagon has 5 vertices. A triangle has 3 vertices."),
        dict(stars=1, prompt="Count the vertices. Write the name.", svg=pic(turn(SQUARE, 45), 130, "green"), work=vsent(), a="A square has 4 vertices."),
        dict(stars=1, prompt="Count the vertices. Write the name.", svg=pic(turn(HEX, 30), 130, "pink"), work=vsent(), a="A hexagon has 6 vertices."),
        dict(stars=2, prompt="Mark each vertex. Count the vertices.", svg=pic(star(4), 160, "yellow"), work=frame(f'It has {BOX} vertices.'), a="8 vertices"),
        dict(stars=2, wide=True, prompt="Circle the shapes with 4 vertices.",
             svg=pics([(TRI_R, "pink"), (turn(SQUARE, 20), "yellow"), (ARROW, "purple"), (L_SHAPE, "green"), (THIN, "orange"), (PENT, "blue")], size=130, per=6),
             a="B, C and E"),
        dict(stars=2, wide=True, prompt="Circle the shapes with 6 vertices.",
             svg=pics([(HEX, "orange"), (TRI, "blue"), (CHEVRON, "pink"), (turn(L_SHAPE, 90), "yellow"), (KIM5, "grey"), (OCT, "green")], size=130, per=6),
             a="A, C and D"),
        dict(stars=3, wide=True, prompt="Find a shape with more vertices than a triangle. It has fewer vertices than a hexagon.",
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
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add, count on, place value, subtract.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count sides: a rectangle has 4.</li><li>Name a shape: hexagon.</li><li>Know what a side is: the red line is a side.</li></ul>
<div class="dnm"><b>Gate:</b> if counting sides is not secure, stay there first. Vertex counting uses the same mark-as-you-count habit: run the WR instructional assistant pre-teach on non-standard shapes.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>vertex</b> = where two sides meet</li><li><b>vertices</b> = more than one vertex</li><li><b>side</b> = a straight edge</li></ul>
<h4>Teacher words</h4><ul><li>“A vertex is where two sides meet.”</li><li>“Mark each vertex so you do not miss one or count it twice.”</li><li>“How do you know you have counted all the vertices?”</li><li>“How many sides? How many vertices? What do you notice?”</li></ul>
<h4>Routine</h4><p>See it, touch each vertex, mark it, say the total. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Recap: count sides, marking each one.</li><li>Define: a vertex is where two sides meet.</li><li>Circle every vertex on a standard shape, then count.</li><li>Mark each vertex with a dot (Mo's method).</li><li>Count on rotated and irregular shapes.</li><li>Then reason: sides = vertices; what could a shape be?</li></ol>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A circles, partner B counts aloud and says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>Star counted as 5 (Dawood):</b> “Mark every point where two sides meet.” Circle all 10.</li><li><b>Sides and vertices with different counts:</b> count both on the same shape: they match.</li><li><b>“2 vertices” is possible:</b> try to draw it, the sides will not close. The fewest is 3.</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep shape cards and pencils for marking on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: define vertex, mark, count on standard shapes. Leave the ★★★ pattern and “what could it be” until counting is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>A wonky pentagon has 5 vertices, a wonky hexagon has 6. Shows: counts vertices on named shapes, whatever they look like.</li><li>Arrow shape: 7 vertices. Shows: marking method, no missed vertices.</li></ul>
<h4>Show call</h4><p>Show a cross shape (like a plus sign). “How many vertices? How do you know you counted them all?” (12.) Expect: “I marked every one.”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“A ___ has ___ vertices.” “I marked each vertex, so I counted them all.”</p><h4>Support</h4><p>Shape cards, dot stickers to put on vertices, a pencil to circle each vertex.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    tools=[{"k": "numbertrack", "from": 74, "to": 80, "hide": [78, 79], "marker": 76}, {"k": "bundles", "tens": 4, "ones": 7}],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Read each box aloud. Frames: “After 77 comes ___.” “47 = 40 + 7.”",
    tier2="Read every box aloud. Allow cubes, a hundred square and base 10. Help: make 10 for 7 + 8 (7 + 3 + 5); count on along the track; count the rods in tens for 47.",
    watch="Box 3: writing 4 for 47 = ___ + 7. Response: “4 rods are 4 tens. 4 tens is 40.”")
_SV = lambda *names, show=("vertices",): {"k": "shapes2d", "shapes": list(names), "show": list(show)}
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count the sides of a rectangle.",
        steps=["Put a dot at one corner.", "Mark each side as you count.", "Write 4."],
        tools=[_SV("rectangle", show=("sides",))],
        point="Count sides by marking each one.", say="“Count the sides. Mark each one.”", ell="Point to one side and say “side”; students echo.",
        tier2="Trace each side of a real rectangle tile with a finger.", watch="Counting the same side twice. Response: “Put a mark on each side as you count.”"),
    _gd(intro="In this problem we name a shape.",
        steps=["Count the sides: 6.", "6 sides is a hexagon.", "Circle hexagon."],
        tools=[_SV("hexagon", "pentagon", show=("sides",))],
        point="Name a common 2D shape from its number of sides.", say="“What shape is this? How do you know?”", ell="Forced choice: point to each word as you read it.",
        tier2="Count the sides first: 6 sides means hexagon.", watch="Guessing from the look. Response: “Count the sides to be sure.”"),
    _gd(intro="In this problem we check if the red line is a side.",
        steps=["Run a finger along the red line.", "Is it straight? Is it on the edge?", "Circle Yes."],
        tools=[_SV("square", show=("sides",))],
        point="A side is a straight edge of the shape.", say="“Show me one straight side.”", ell="Gesture: run a finger along the red line and say “side”.",
        tier2="Trace the red side on a real square tile.", watch="Pointing to a corner as a side. Response: “A side is a line. A corner is a point.”",
        stuck="Gate: if side is not secure, run the instructional assistant pre-teach (mark and count sides) before the main lesson."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: vertex, vertices, side.",
                       steps=["Trace 2 sides of a square to the point where they meet.", "Say: “This is a vertex.”", "Touch and count all 4 vertices.", "Say the stem together."],
                       tools=[_SV("square", "triangle", show=("sides", "vertices"))],
                       point="A vertex is where two sides meet. We mark each vertex as we count, so none is missed and none is counted twice.",
                       ell="Pre-teach 3 words only: vertex, vertices, side. Say each word, students repeat, touch a vertex on a tile. Arabic: رأس (ra's) for vertex.",
                       student="“A ___ has ___ vertices.” Rehearse: choral, partner, on your own.",
                       tier2="Give each student a real shape card and a dot sticker for each vertex before any writing.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we circle and count the vertices of 4 shapes.",
        steps=["Find where 2 sides meet.", "Circle it. That is a vertex.", "Circle and count each vertex.", "Say: “An octagon has 8 vertices.”"],
        tools=[_SV("square", "pentagon", "triangle", "octagon")],
        point="Circle each vertex, then count: square 4, pentagon 5, triangle 3, octagon 8.", say="“A vertex is where two sides meet. Circle it. Count.”", student="“An octagon has 8 vertices.”",
        ell="Say “vertex” for one and “vertices” for more than one; students echo.", tier2="Hold a real tile and touch each vertex before circling.",
        watch="Counting sides and calling them vertices. Response: “Touch the point where two sides meet, not the line.”"),
    _gd(intro="In this problem we count Mo's dots on the vertices.",
        steps=["Look at Mo's dots.", "Is there a dot on every vertex?", "Count the dots: 5.", "Write 5."],
        tools=[_SV({"name": "pentagon", "regular": False}), {"k": "counters", "n": 5, "rows": 5}],
        point="Mo puts a dot on each vertex so none is missed or counted twice.", say="“Mark each vertex so you do not miss one or count it twice.”", student="“I marked each vertex, so I counted them all.”",
        ell="Partner echo: “dot, count”.", tier2="Put real dot stickers on the vertices of a card.",
        watch="Starting the count again at the end. Response: “Stop when you reach your first dot.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we circle and count the vertices of a bow shape.",
        steps=["Circle a vertex to start.", "Circle each place where 2 sides meet.", "Check the dents at the ends.", "Count: 6."],
        tools=[_SV({"name": "hexagon", "regular": False}), {"k": "counters", "n": 6, "rows": 6}],
        point="Dents in a shape are vertices too: two sides meet there.", say="“Where will you start? Circle that one first.”", ell="Partner A circles, partner B counts aloud.",
        tier2="Rotate the card so one vertex points up; start there.", watch="Missing the inward vertices at the ends. Response: “Do two sides meet here? Then it is a vertex.”"),
    _gd(intro="In this problem we count the sides and the vertices of 2 shapes.",
        steps=["Count the sides of the triangle.", "Count its vertices.", "Do the same for the square.", "Compare the numbers."],
        tools=[_SV("triangle", "square", show=("sides", "vertices"))],
        point="A shape has the same number of sides and vertices, because each side ends at a vertex and the next side starts there.", say="“How many sides? How many vertices? What do you notice?”", student="“It has the same number of sides and vertices.”",
        ell="Sentence frame on the board: “A triangle has ___ sides and ___ vertices.”", tier2="Count sides with one color of mark and vertices with another.",
        watch="Different numbers for sides and vertices. Response: “Count both again on the same shape. They match.”"),
    _gd(intro="In this problem we check Dawood's count on a star.",
        steps=["Look at Dawood's red rings.", "Find the inside vertices with no ring.", "Count all the vertices: 10.", "Circle No."],
        tools=[{"k": "counters", "n": 10, "rows": 5}, {"k": "numbertrack", "from": 1, "to": 10, "hide": [10]}],
        point="A star has 10 vertices: 5 outside and 5 inside.", say="“Mark every point where two sides meet.”", student="“Dawood is wrong. Dawood missed the inside vertices. It has 10.”",
        ell="Point and say “inside vertex, outside vertex”.", tier2="Put a dot sticker on each vertex, then count the stickers.",
        watch="Counting only the 5 points (Dawood's answer). Response: “Do two sides meet here, inside the star?”", reveals="Whether students check every place two sides meet."),
    _gd(intro="In this problem we find shapes with 4 vertices.",
        steps=["Count the vertices of each shape.", "Is it 4?", "Circle the shapes with 4."],
        tools=[_SV("square", "triangle", "rectangle", "pentagon", "circle", "kite")],
        point="Reason from a number of vertices: 4 vertices could be a square, a rectangle or a kite.", say="“What could the shape be? What could it not be?”", student="“It could be a ___ because it has 4 vertices.”",
        ell="Forced choice per shape: “4 vertices or not 4?”", tier2="Count each shape on a real tile first.",
        watch="Circling the circle. Response: “A circle has no straight sides, so it has no vertices.”"),
]): p["guide"] = g
_steps = ["Find where 2 sides meet.", "Circle it.", "Count each circle.", "Say: “A ___ has ___ vertices.”"]
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we count the vertices of 2 shapes.",
        point="Count the vertices of a pentagon and a triangle.", steps=_steps,
        tools=[_SV({"name": "pentagon", "rotate": 36}, {"name": "triangle", "rotate": 90})],
        tell="“Circle each vertex. Stop when you get back to the start.”",
        ell="Point to the word vertices in the frame and read it together.", tier2="Trace a tile of the same shape first and put a sticker on each vertex.",
        watch="Writing the side count without checking. Response: “Circle the vertices. Do they match the sides?”"),
    _gd(intro="In this problem we count the vertices and write the name.",
        point="A square has 4 vertices. Turned, it is still a square.", steps=_steps[:3] + ["Write the name and the number."],
        tools=[_SV({"name": "square", "rotate": 45})],
        tell="“Write the name and the number.”",
        ell="Word bank: triangle, square, pentagon, hexagon.", tier2="Forced choice: “Is it 3 or 4 vertices?”",
        watch="Writing the name with no count, or the count with no name. Response: “Fill both gaps.”"),
    _gd(intro="In this problem we count the vertices and write the name.",
        point="A hexagon has 6 vertices.", steps=_steps[:3] + ["Write the name and the number."],
        tools=[_SV("hexagon")],
        tell="“6 vertices: which shape is that?”",
        ell="Word bank on the board with a picture for each name.", tier2="Put a counter on each vertex, then count the counters.",
        watch="Losing the start. Response: “Put a dot at the start vertex.”"),
    _gd(intro="In this problem we count the vertices of a star.",
        point="★★ A star has outside and inside vertices: 4 + 4 = 8.", steps=["Circle the 4 points.", "Circle the 4 inside vertices.", "Count all the circles."],
        tools=[{"k": "counters", "n": 8, "rows": 4}, {"k": "numbertrack", "from": 1, "to": 10, "hide": [8]}],
        tell="“Look inside the star. Two sides meet there too.”",
        ell="Gesture: point in, point out.", tier2="Use two colors: one for outside points, one for inside.",
        watch="Writing 4 (only the points). Response: “Do two sides meet here? Circle it.”"),
    _gd(intro="In this problem we find every shape with 4 vertices.",
        point="★★ Count every shape, whatever it looks like.", steps=["Circle the vertices of each shape.", "Count.", "Circle the shape if it has 4."],
        tools=[_SV({"name": "triangle", "regular": False}, {"name": "square", "rotate": 20}, "kite", "hexagon", "rectangle", "pentagon")],
        tell="“Look out for shapes that look like triangles but have 4 vertices.”",
        ell="Students say “It has ___ vertices” for each letter.", tier2="Do one shape at a time; cover the rest with paper.",
        watch="Missing the arrow (C) or the thin rectangle (E). Response: “Count them. Both have 4.”", reveals="Counts every shape instead of picking by look."),
    _gd(intro="In this problem we find every shape with 6 vertices.",
        point="★★ Wonky shapes with 6 vertices count too.", steps=["Circle the vertices of each shape.", "Count.", "Circle the shape if it has 6."],
        tools=[_SV("hexagon", "triangle", {"name": "hexagon", "regular": False}, "pentagon", "octagon")],
        tell="“Check the inside vertices too.”",
        ell="Partner says each count aloud before circling.", tier2="Mark the vertices of each shape first, then circle.",
        watch="Circling only the regular hexagon. Response: “Count C and D. How many vertices?”"),
    _gd(intro="In this problem we find a shape between a triangle and a hexagon.",
        point="★★★ More than 3 but fewer than 6 vertices: 4 or 5.", steps=["A triangle has 3 vertices.", "A hexagon has 6.", "Find numbers between: 4, 5.", "Name a shape with 4 or 5 vertices."],
        tools=[{"k": "numbertrack", "from": 3, "to": 6, "hide": [4, 5]}, _SV("triangle", "square", "pentagon", "hexagon")],
        tell="“Find a number bigger than 3 and smaller than 6.”",
        ell="Teach “more than” and “fewer than” with fingers.", tier2="Give a number track 3 to 6 and shape tiles to try.",
        watch="Choosing 3 or 6 (not between). Response: “Is 6 fewer than 6?”", reveals="Reasons from a number of vertices. Skip if overloaded."),
    _gd(intro="In this problem we count the vertices in a pattern.",
        point="★★★ Add the vertices of each shape in a term: 4, 7, 11, then 14.", steps=["Count the square: 4.", "Count the triangle: 3.", "Add for each term.", "Draw term 4 and count."],
        tools=[{"k": "numberline", "from": 0, "to": 15, "labels": [0, 4, 7, 11], "jumps": [[0, 4, "+4"], [4, 7, "+3"], [7, 11, "+4"], [11, 14, "+3"]], "marks": [{"at": 14, "show": "?"}], "answer": 14},
               _SV("square", "triangle")],
        tell="“A square has 4. A triangle has 3. Add them up.”",
        ell="Frame: “Term ___ has ___ vertices.”", tier2="Use cubes: 4 for a square, 3 for a triangle, then count all.",
        watch="Counting shapes instead of vertices (1, 2, 3). Response: “Count the vertices, not the shapes.”", reveals="Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we count the vertices of 2 shapes on our own.",
        steps=["Circle each vertex.", "Count the circles.", "Write the number for each shape."],
        tools=[_SV({"name": "pentagon", "regular": False}, {"name": "hexagon", "regular": False})],
        point="Count vertices on named shapes: pentagon 5, hexagon 6.", ell="Read the frames aloud before students start.", tier2="Allow dot stickers on the vertices.",
        watch="Writing the same number for both. Note it; do not correct during the exit ticket.", reveals="Counts vertices on named shapes."),
    _gd(intro="In this problem we circle and count the vertices of an arrow.",
        steps=["Circle each vertex.", "Look where the head meets the stick.", "Count: 7."],
        tools=[{"k": "counters", "n": 7, "rows": 7}],
        point="Mark and count the vertices of an arrow: 7.", ell="Remind: “vertex = where two sides meet”.", tier2="Allow students to turn the sheet.",
        watch="Missing the two vertices where the head meets the stick. Response for tomorrow: re-run Mo's dot method.", reveals="Marking method, no missed vertices."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
from defs._k_w09 import trk as _trk
L["warm4"] = [
    dict(q='<p class="big">7 + 8 =</p>', a="15", slide="7 + 8 = ___", strand="Add", when="fluency", calc=True),
    dict(q=f'Count on.<div class="vis">{_trk([76, 77, None, None], cell=66, h=58, fs=26)}</div>', a="78, 79",
         slide="Count on: 76, 77, ___, ___", strand="Count", when="last month", calc=False),   # 27 Nov: was 116, 117 (count to 120 is this grade)
    dict(q=f'Complete.<div class="vis">{svg.base10(4, 7, s=17)}</div><p class="frame">47 = {BOX} + 7</p>', a="40",
         slide="47 = ___ + 7", strand="Place value", when="last term", calc=False),
    dict(q='<p class="big">70 − 30 =</p>', a="40", slide="70 − 30 = ___", strand="Subtract tens", when="last week", calc=True),
]
L["student_intro"] = "In this lesson we will count the vertices of 2D shapes. A vertex is where 2 sides meet."

# ---- 26 Nov: visual / concrete support card on every problem, warm-up guides, tools pre-loaded (def-only) ----
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, sups):
    """notes here are html strings (they already carry their tools): add the support card at the end."""
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = p["guide"] + _gd(support=s)


def VX(n, name, tool, what="the shape"):
    """support card: count n vertices with straws and counters."""
    return S([f"Make {what} with straws on the table.", "Put a counter where 2 straws meet.", f"Count the counters: {n}."],
             ["Draw the shape.", "Put a dot on each vertex and number it.", f"Stop at the first dot: {n}."],
             f"“A vertex is where 2 sides meet. {n} vertices{', so it is a ' + name if name else ''}.”", [tool, {"k": "counters", "n": n, "rows": n}])


IRR = lambda nm: _SV({"name": nm, "regular": False})
add_support(L, {
    "prereq": [
        S(["Make a rectangle with 4 straws.", "Put a counter on each straw.", "Count: 4."], ["Draw the rectangle.", "Number the sides."], "“A rectangle has 4 straight sides.”",
          [{"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}]),
        S(["Make a hexagon with 6 straws.", "Count the straws: 6."], ["Draw it. Number the sides 1 to 6."], "“6 sides: a hexagon.”", [{"k": "shapes2d", "shapes": ["hexagon", "pentagon"], "show": ["sides"]}]),
        S(["Hold a square tile.", "Trace the red edge with a finger: straight.", "It is a side."], ["Color each side of a square a new color."], "“A side is a straight edge. Yes.”",
          [{"k": "shapes2d", "shape": "square", "show": ["sides"]}]),
    ],
    "ido": [
        S(["Make a square, pentagon, triangle and octagon with straws.", "Put a counter where each 2 straws meet.", "The octagon needs 8."], ["Draw each shape.", "Dot and number each vertex."],
          "“Square 4, pentagon 5, triangle 3, octagon 8.”", [_SV("square", "pentagon", "triangle", "octagon"), {"k": "counters", "n": 8, "rows": 8}]),
        VX(5, "pentagon", IRR("pentagon"), "Mo's shape"),
    ],
    "wedo": [
        VX(6, None, IRR("hexagon"), "the bow shape"),
        S(["Make a triangle and a square with straws.", "Put a red counter on each side, a yellow one on each vertex.", "Compare: 3 and 3, 4 and 4."], ["Draw both.", "Write sides and vertices under each."],
          "“Each side ends at a vertex, so the numbers are the same.”", [_SV("triangle", "square", show=("sides", "vertices"))]),
        S(["Make the star with 10 straws.", "Put a counter on each outside point: 5.", "Put a counter on each inside corner: 5 more."], ["Draw the star.", "Dot the points, then the inside corners. Count all."],
          "“2 sides meet inside too. 5 and 5 make 10.”", [{"k": "counters", "n": 10, "rows": 5}, {"k": "partwhole", "whole": 10, "parts": [5, 5]}]),
        S(["Give each shape a counter on every vertex.", "Put shapes with 4 counters in a hoop.", "The circle gets no counters."], ["Write the number of vertices in each shape.", "Circle each 4."],
          "“Square, rectangle and kite have 4 vertices. A circle has none.”", [_SV("square", "triangle", "rectangle", "pentagon", "circle", "kite")]),
    ],
    "youdo": [
        S(["Make a pentagon with 5 straws and a triangle with 3.", "Put a counter on each vertex."], ["Draw both. Dot each vertex."], "“5 vertices and 3 vertices.”",
          [_SV({"name": "pentagon", "rotate": 36}, {"name": "triangle", "rotate": 90})]),
        VX(4, "square", _SV({"name": "square", "rotate": 45})),
        VX(6, "hexagon", _SV("hexagon")),
        S(["Make the 4-point star with 8 straws.", "Put a counter on each point and each inside corner.", "Count: 8."], ["Draw the star.", "Dot the 4 points, then the 4 inside corners."],
          "“4 points and 4 inside vertices: 8.”", [{"k": "counters", "n": 8, "rows": 4}]),
        S(["Give each shape a counter on every vertex.", "Put shapes with 4 counters in a hoop."], ["Write the number of vertices in each shape.", "Circle each 4."], "“B, C and E have 4 vertices.”",
          [_SV("triangle", "square", "kite", "rectangle", "pentagon")]),
        S(["Give each shape a counter on every vertex.", "Put shapes with 6 counters in a hoop."], ["Write the number in each shape.", "Circle each 6."], "“A, C and D have 6 vertices.”",
          [_SV("hexagon", "triangle", {"name": "hexagon", "regular": False}, "pentagon", "octagon")]),
        S(["Make a triangle (3) and a hexagon (6) with straws.", "Make shapes with 4 and 5 straws.", "4 and 5 are between 3 and 6."], ["Draw a number line 3 to 6.", "Circle 4 and 5."],
          "“More than 3, fewer than 6: 4 or 5 vertices.”", [_SV("triangle", "square", "pentagon", "hexagon"), {"k": "numberline", "from": 0, "to": 8, "marks": [3, 6]}]),
        S(["Build each term with paper squares and triangles.", "Put a counter on every vertex.", "Add a triangle for term 4 and count."], ["Write 4, 7, 11 under the terms.", "Add 3 for the new triangle: 14."],
          "“A square adds 4, a triangle adds 3. 11 + 3 = 14.”", [{"k": "numberline", "from": 0, "to": 16, "jumps": [[0, 4, "+4"], [4, 7, "+3"], [7, 11, "+4"], [11, 14, "+3"]]}]),
    ],
    "exit": [
        S(["Make the house with 5 straws and the C shape with 6.", "Put a counter on each vertex."], ["Draw both. Dot and number each vertex."], "“5 vertices: pentagon. 6 vertices: hexagon.”",
          [IRR("pentagon"), IRR("hexagon")]),
        S(["Make the arrow with 7 straws.", "Put a counter where each 2 straws meet.", "Check where the head meets the stick."], ["Draw the arrow.", "Dot each vertex and number it."],
          "“7 vertices.”", [{"k": "counters", "n": 7, "rows": 7}]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we add 7 and 8.", steps=["Start at 8.", "Make 10: 8 + 2.", "Add the 5 left: 15."],
        point="8 needs 2 to make 10, so we split 7 into 2 and 5: 10 + 5 = 15.", ell="Frame: “7 + 8 = 15.”", tier2="Give 2 ten frames.",
        watch="Writing 14. Response: “Make 10 first.”", tools=[{"k": "tenframe", "count": 8, "count2": 7}],
        support=S(["Put 8 counters in a ten frame.", "Add 7: 2 fill it, 5 go in the next."], ["Draw 2 ten frames: 8 and 7 dots."], "“8 and 2 make 10. 10 and 5 make 15.”",
                  [{"k": "tenframe", "count": 8, "count2": 7}])),
    _gd(intro="In this box we count on from 77.", steps=["Read 76, 77.", "1 more: 78.", "1 more: 79."],
        point="Counting on adds 1 each time; the tens stay 7 and the ones go 6, 7, 8, 9.", ell="Choral: “78, 79”.", tier2="Use a hundred square.",
        watch="Writing 87 for 78. Response: “Say it: seventy-eight. 7 tens, 8 ones. Write 78.”", tools=[{"k": "numbertrack", "from": 74, "to": 80, "hide": [78, 79], "marker": 76}],
        support=S(["Put a counter on 76 on a hundred square.", "Move 1 square: 77, 78, 79."], ["Draw a number track 76 to 79."], "“1 more than 77 is 78.”",
                  [{"k": "hundred", "end": 100, "window": [71, 80], "hide": [78, 79]}])),
    _gd(intro="In this box we split 47.", steps=["Count the rods: 4 tens.", "4 tens is 40.", "Write 40."],
        point="47 is 4 tens and 7 ones, so 47 = 40 + 7.", ell="Frame: “47 = 40 + 7.”", tier2="Give rods and cubes.",
        watch="Writing 4. Response: “4 tens is 40.”", tools=[{"k": "bundles", "tens": 4, "ones": 7}],
        support=S(["Build 47 with 4 rods and 7 cubes.", "Put the rods in one part, the cubes in the other."], ["Draw a part-whole model: 47, 40 and 7."], "“4 tens is 40. 40 and 7 make 47.”",
                  [{"k": "partwhole", "whole": 47, "parts": [40, 7]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 47}])),
    _gd(intro="In this box we take tens: 70 − 30.", steps=["Show 7 tens.", "Take away 3 tens.", "4 tens is 40."],
        point="7 tens take away 3 tens is 4 tens, like 7 − 3 = 4, so 70 − 30 = 40.", ell="Frame: “7 tens take away 3 tens is 4 tens.”", tier2="Give 7 ten rods.",
        watch="Writing 4 or 100. Response: “How many tens are left? 4 tens is 40.”", tools=[{"k": "bundles", "tens": 7, "ones": 0}],
        support=S(["Put out 7 ten rods.", "Take 3 away.", "Count in tens: 40."], ["Draw 7 sticks.", "Cross out 3."], "“7 tens, take away 3 tens: 4 tens, 40.”",
                  [{"k": "bundles", "tens": 7, "ones": 0}, {"k": "numberline", "from": 0, "to": 80, "step": 10, "jumps": [[70, 40, "−30"]]}])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 8, "count2": 7}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[7, 10, "+3"], [10, 15, "+5"]]}, {"k": "partwhole", "whole": "?", "parts": [7, 8], "answer": 15}],
        [{"k": "numbertrack", "from": 74, "to": 80, "hide": [78, 79], "marker": 76}, {"k": "hundred", "end": 100, "window": [71, 80], "hide": [78, 79]}, {"k": "numberline", "from": 74, "to": 80, "marks": [76, 78, 79]}],
        [{"k": "bundles", "tens": 4, "ones": 7}, {"k": "partwhole", "whole": 47, "parts": [40, 7]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 47}],
        [{"k": "bundles", "tens": 7, "ones": 0}, {"k": "numberline", "from": 0, "to": 80, "step": 10, "jumps": [[70, 40, "−30"]]}, {"k": "base10", "a": 70, "b": 30, "op": "-", "cols": ["T", "O"], "answer": 40}],
    ],
    "prereq": [
        [{"k": "shapes2d", "shapes": ["rectangle"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}, {"k": "shapehunt", "mode": "2d", "shapes": ["rectangle"]}],
        [{"k": "shapes2d", "shapes": ["hexagon", "pentagon"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]], [[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["hexagon"]}],
        [{"k": "shapes2d", "shapes": ["square"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["square"]}],
    ],
    "ido": [
        [{"k": "shapes2d", "shapes": ["square", "pentagon", "triangle", "octagon"], "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]], [[0, 4], [4, 4], [2, 0]]], "show": ["vertices"]}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        [{"k": "shapes2d", "shapes": [{"name": "pentagon", "regular": False}], "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]]], "show": ["vertices"]}, {"k": "counters", "n": 5, "rows": 5}],
    ],
    "wedo": [
        [{"k": "shapes2d", "shapes": [{"name": "hexagon", "regular": False}], "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["vertices"]}, {"k": "patternblocks", "pieces": ["hexagon"]}],
        [{"k": "shapes2d", "shapes": ["triangle", "square"], "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]], [[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle", "square"]}],
        [{"k": "partwhole", "whole": 10, "parts": [5, 5]}, {"k": "counters", "n": 10, "rows": 5}, {"k": "numbertrack", "from": 1, "to": 10, "hide": [10]}],
        [{"k": "shapes2d", "shapes": ["square", "triangle", "rectangle", "pentagon", "circle", "kite"], "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 4], [4, 4], [2, 0]], [[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["vertices"]}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
    ],
    "youdo": [
        [{"k": "shapes2d", "shapes": [{"name": "pentagon", "rotate": 36}, {"name": "triangle", "rotate": 90}], "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]], [[0, 4], [4, 4], [2, 0]]], "show": ["vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
        [{"k": "shapes2d", "shapes": [{"name": "square", "rotate": 45}], "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["vertices"]}, {"k": "patternblocks", "pieces": ["square"]}],
        [{"k": "shapes2d", "shapes": ["hexagon"], "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["vertices"]}, {"k": "patternblocks", "pieces": ["hexagon"]}],
        [{"k": "geoboard", "size": 7, "shapes": [[[3, 0], [4, 2], [6, 3], [4, 4], [3, 6], [2, 4], [0, 3], [2, 2]]], "show": ["vertices"]}, {"k": "counters", "n": 8, "rows": 4}, {"k": "numbertrack", "from": 1, "to": 10, "hide": [8]}],
        [{"k": "shapes2d", "shapes": [{"name": "triangle", "regular": False}, {"name": "square", "rotate": 20}, "kite", "hexagon", "rectangle", "pentagon"], "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]], [[0, 0], [3, 0], [3, 3], [0, 3]], [[2, 0], [3, 1], [2, 4], [1, 1]]], "show": ["vertices"]}, {"k": "patternblocks", "pieces": ["triangle", "square", "hexagon"]}],
        [{"k": "shapes2d", "shapes": ["hexagon", "triangle", {"name": "hexagon", "regular": False}, "pentagon", "octagon"], "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]], [[0, 4], [4, 4], [2, 0]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["vertices"]}, {"k": "patternblocks", "pieces": ["hexagon", "triangle", "hexagon"]}],
        [{"k": "shapes2d", "shapes": ["triangle", "square", "pentagon", "hexagon"], "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]], [[0, 0], [3, 0], [3, 3], [0, 3]], [[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]]], "show": ["vertices"]}, {"k": "patternblocks", "pieces": ["triangle", "square", "hexagon"]}],
        [{"k": "shapes2d", "shapes": ["square", "triangle"], "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 4], [4, 4], [2, 0]]], "show": ["vertices"]}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
    ],
    "exit": [
        [{"k": "shapes2d", "shapes": [{"name": "pentagon", "regular": False}, {"name": "hexagon", "regular": False}], "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["vertices"]}, {"k": "patternblocks", "pieces": ["hexagon"]}],
        [{"k": "counters", "n": 7, "rows": 7}, {"k": "tenframe", "count": 7}, {"k": "dotcards", "n": 7, "layout": "scatter"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 8, "count2": 7}, {"k": "tenframe", "count": 7, "count2": 8, "frames": 2}),
        ({"k": "hundred", "end": 100, "window": [71, 80], "hide": [78, 79]}, {"k": "numbertrack", "from": 74, "to": 80, "hide": [78, 79], "marker": 76}),
        ({"k": "base10", "a": 47, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 47, "parts": [40, 7]}),
        ({"k": "bundles", "tens": 7, "ones": 0}, {"k": "numberline", "from": 0, "to": 80, "step": 10, "jumps": [[70, 40, "−30"]]}),
    ],
    "prereq": [
        ({"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}, {"k": "shapes2d", "shapes": ["rectangle"], "show": ["sides"]}),
        ({"k": "shapes2d", "shapes": ["hexagon", "pentagon"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]], [[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]]], "show": ["sides"]}),
        ({"k": "shapes2d", "shape": "square", "show": ["sides"]}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides"]}),
    ],
    "ido": [
        ({"k": "counters", "n": 8, "rows": 8}, {"k": "shapes2d", "shapes": ["square", "pentagon", "triangle", "octagon"], "show": ["vertices"]}),
        ({"k": "shapes2d", "shapes": [{"name": "pentagon", "regular": False}], "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]]], "show": ["vertices"]}),
    ],
    "wedo": [
        ({"k": "shapes2d", "shapes": [{"name": "hexagon", "regular": False}], "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["vertices"]}),
        ({"k": "shapes2d", "shapes": ["triangle", "square"], "show": ["sides", "vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]], [[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}),
        ({"k": "counters", "n": 10, "rows": 5}, {"k": "partwhole", "whole": 10, "parts": [5, 5]}),
        ({"k": "shapes2d", "shapes": ["square", "triangle", "rectangle", "pentagon", "circle", "kite"], "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 4], [4, 4], [2, 0]], [[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["vertices"]}),
    ],
    "youdo": [
        ({"k": "shapes2d", "shapes": [{"name": "pentagon", "rotate": 36}, {"name": "triangle", "rotate": 90}], "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]], [[0, 4], [4, 4], [2, 0]]], "show": ["vertices"]}),
        ({"k": "shapes2d", "shapes": [{"name": "square", "rotate": 45}], "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["vertices"]}),
        ({"k": "shapes2d", "shapes": ["hexagon"], "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["vertices"]}),
        ({"k": "counters", "n": 8, "rows": 4}, {"k": "geoboard", "size": 7, "shapes": [[[3, 0], [4, 2], [6, 3], [4, 4], [3, 6], [2, 4], [0, 3], [2, 2]]], "show": ["vertices"]}),
        ({"k": "shapes2d", "shapes": ["triangle", "square", "kite", "rectangle", "pentagon"], "show": ["vertices"]}, {"k": "shapes2d", "shapes": [{"name": "triangle", "regular": False}, {"name": "square", "rotate": 20}, "kite", "hexagon", "rectangle", "pentagon"], "show": ["vertices"]}),
        ({"k": "shapes2d", "shapes": ["hexagon", "triangle", {"name": "hexagon", "regular": False}, "pentagon", "octagon"], "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]], [[0, 4], [4, 4], [2, 0]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["vertices"]}),
        ({"k": "shapes2d", "shapes": ["triangle", "square", "pentagon", "hexagon"], "show": ["vertices"]}, {"k": "numberline", "from": 0, "to": 8, "marks": [3, 6]}),
        ({"k": "shapes2d", "shapes": ["square", "triangle"], "show": ["vertices"]}, {"k": "numberline", "from": 0, "to": 16, "jumps": [[0, 4, "+4"], [4, 7, "+3"], [7, 11, "+4"], [11, 14, "+3"]]}),
    ],
    "exit": [
        ({"k": "shapes2d", "shapes": [{"name": "pentagon", "regular": False}], "show": ["vertices"]}, {"k": "shapes2d", "shapes": [{"name": "hexagon", "regular": False}], "show": ["vertices"]}),
        ({"k": "counters", "n": 7, "rows": 7}, {"k": "dotcards", "n": 7, "layout": "scatter"}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 + 8 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 8, 'count2': 7}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [77, 78, 79], 'answer': 78, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [78, 79, 80], 'answer': 79, 'card': 'number'}], correct_when='Says 78 and 79 (or holds up the cards): 78, 79', tool={'k': 'numbertrack', 'from': 74, 'to': 80, 'hide': [78, 79], 'marker': 76}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[39, 40, 41], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'bundles', 'tens': 4, 'ones': 7}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 70 − 30 with your number cards.', choices=[39, 40, 41], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'bundles', 'tens': 7, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'shapes2d', 'shapes': ['rectangle'], 'show': ['sides']}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['hexagon', 'pentagon'], answer='hexagon', correct_when='Points to or taps hexagon: hexagon', tool={'k': 'shapes2d', 'shapes': ['hexagon', 'pentagon'], 'show': ['sides']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is the red line a side?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes', tool={'k': 'shapes2d', 'shapes': ['square'], 'show': ['sides']}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): square 4 · pentagon 5 · triangle 3 · octagon 8. An octagon has 8 vertices.', tool={'k': 'shapes2d', 'shapes': ['square', 'pentagon', 'triangle', 'octagon'], 'show': ['vertices']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 vertices', tool={'k': 'shapes2d', 'shapes': [{'name': 'pentagon', 'regular': False}], 'show': ['vertices']}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 vertices', tool={'k': 'shapes2d', 'shapes': [{'name': 'hexagon', 'regular': False}], 'show': ['vertices']}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'triangle ___ sides ... vertices.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': 'triangle 3 sides ___ vertices.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': 'square ___ sides ... vertices.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': 'square 4 sides ___ vertices.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says 3, 3, 4 and 4 (or holds up the cards): triangle 3 sides 3 vertices · square 4 sides 4 vertices. The ...', tool={'k': 'shapes2d', 'shapes': ['triangle', 'square'], 'show': ['sides', 'vertices']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Dawood right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Dawood missed the inside vertices. It has 10 vertices.', tool={'k': 'partwhole', 'whole': 10, 'parts': [5, 5]}),
        dict(mode='tap', card='word', prompt='Point to what it could be.', choices=['A', 'B', 'C', 'D', 'E', 'F'], answers=['A', 'C', 'F'], correct_when='Points to A, C and F (square, rectangle, kite)', tool={'k': 'shapes2d', 'shapes': ['square', 'triangle', 'rectangle', 'pentagon', 'circle', 'kite'], 'show': ['vertices']}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'A pentagon has ___ vertices.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': 'A triangle has ___ vertices.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 5 and 3 (or holds up the cards): A pentagon has 5 vertices. A triangle has 3 vertices.', tool={'k': 'shapes2d', 'shapes': [{'name': 'pentagon', 'rotate': 36}, {'name': 'triangle', 'rotate': 90}], 'show': ['vertices']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): A square has 4 vertices.', tool={'k': 'shapes2d', 'shapes': [{'name': 'square', 'rotate': 45}], 'show': ['vertices']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): A hexagon has 6 vertices.', tool={'k': 'shapes2d', 'shapes': ['hexagon'], 'show': ['vertices']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8 vertices', tool={'k': 'geoboard', 'size': 7, 'shapes': [[[3, 0], [4, 2], [6, 3], [4, 4], [3, 6], [2, 4], [0, 3], [2, 2]]], 'show': ['vertices']}),
        dict(mode='tap', card='word', prompt='Point to the shapes with 4 vertices.', choices=['A', 'B', 'C', 'D', 'E', 'F'], answers=['B', 'C', 'E'], correct_when='Points to B, C and E', tool={'k': 'shapes2d', 'shapes': [{'name': 'triangle', 'regular': False}, {'name': 'square', 'rotate': 20}, 'kite', 'hexagon', 'rectangle', 'pentagon'], 'show': ['vertices']}),
        dict(mode='tap', card='word', prompt='Point to the shapes with 6 vertices.', choices=['A', 'B', 'C', 'D', 'E', 'F'], answers=['A', 'C', 'D'], correct_when='Points to A, C and D', tool={'k': 'shapes2d', 'shapes': ['hexagon', 'triangle', {'name': 'hexagon', 'regular': False}, 'pentagon', 'octagon'], 'show': ['vertices']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 4 or 5. It could be a square, a rectangle or a kite (4 vertices), or a ...', tool={'k': 'shapes2d', 'shapes': ['triangle', 'square', 'pentagon', 'hexagon'], 'show': ['vertices']}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 4, 7, 11. Term 4 (square, triangle, square, triangle) has 14 vertices.', tool={'k': 'shapes2d', 'shapes': ['square', 'triangle'], 'show': ['vertices']}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'A pentagon has ___ vertices.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': 'A hexagon has ___ vertices.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says 5 and 6 (or holds up the cards): A pentagon has 5 vertices. A hexagon has 6 vertices.', tool={'k': 'shapes2d', 'shapes': [{'name': 'pentagon', 'regular': False}, {'name': 'hexagon', 'regular': False}], 'show': ['vertices']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7 vertices', tool={'k': 'counters', 'n': 7, 'rows': 7}),
    ],
})
