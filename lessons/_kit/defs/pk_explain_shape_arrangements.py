"""PK4 · Explain shape arrangements (WRM Reception Summer Block 3 Step 4).
Sources: the teaching slides (Mrs Smith's shapes fall on the floor: how are the shapes arranged? Describe the position
of the blue square, the red triangle, the green rectangle; how else could we describe it?; Your turn: drop shapes on
the floor and ask "Can you find a square and describe its position?"), the step page (barrier game, obstacle course:
move around, under, over) and its Guide D teaching guide. All pictures are redrawn."""
import svg
from lessons import _gd
from defs._pk_a import frame, side, stack, pos, INK
from defs._pk_b8 import (set_warm, V, shp, opts, grid2, W4, attach, guide, WARM_GUIDE, domino, tower, _place, _size,
                         C_SQ, C_TRI, C_CIR, C_RECT, RED, BLU, YEL, PUR, ORG, GRN)

S = lambda **k: [{"k": "shapes2d", **k}]
SQB = "#29a8e0"


def arrange(rows, cell=130, write=False):
    """shapes in a loose grid on a mat: rows = lists of svgs (None = empty place), each centered in its cell."""
    nr, nc = len(rows), max(len(r) for r in rows)
    W, H = nc * cell + 20, nr * cell + 20
    body = f'<rect x="3" y="3" width="{W-6}" height="{H-6}" rx="18" fill="#fbf7ee" stroke="#c9b48a" stroke-width="2.4"/>'
    for r, row in enumerate(rows):
        for c, s in enumerate(row):
            if s is None: continue
            w, h = _size(s)
            body += _place(s, 10 + c * cell + (cell - w) / 2, 10 + r * cell + (cell - h) / 2)
    out = svg._svg(W, H, body)
    return out.replace('<svg ', '<svg data-write="1" ', 1) if write else out


# the class arrangement (I Do and We Do)
T_RED, SQ_BLUE, C_YEL = shp("tri", 100, RED), shp("square", 86, SQB), shp("circle", 90, C_CIR)
R_GRN, C_PUR, SQ_ORG = shp("tall", 100, C_RECT), shp("circle", 90, PUR), shp("square", 86, ORG)
MAT = arrange([[T_RED, SQ_BLUE, C_YEL], [R_GRN, C_PUR, SQ_ORG]])


def floor_shapes():
    """shapes dropped on the floor (not in rows)."""
    items = [(shp("square", 70, SQB, rot=20), 30, 40), (shp("tri", 80, RED, rot=-15), 170, 20), (shp("circle", 66, YEL), 300, 60),
             (shp("rect", 80, C_RECT, rot=30), 60, 160), (shp("square", 60, ORG), 220, 150), (shp("tri", 70, PUR, rot=160), 330, 170)]
    body = f'<rect x="3" y="3" width="434" height="274" rx="18" fill="#eef3f7" stroke="#9aa3ad" stroke-width="2.4"/>'
    body += "".join(_place(s, x, y) for s, x, y in items)
    return svg._svg(440, 280, body)


L = dict(
    id="PK_Explain_shape_arrangements", warm_h=30, check_h=46,
    tools=["shapes2d", "counters", "cube"],
    grade="PK4",
    title="Explain shape arrangements",
    ican="I can say where a shape is.",
    ccss="K.G.B.6",
    wrm="WRM Reception · Summer Block 3 · Step 4",
    prereq=[
        dict(q=f'Circle the rectangle.{V(opts(shp("circle", 84), shp("rect", 90), shp("tri", 90)))}', a="the rectangle (in the middle)", slide="Circle the rectangle."),
        dict(q=f'Circle the ball <b>on</b> the box.{V(side(frame(pos("ball", "front", "box", W=170, H=140), pad=8), frame(pos("ball", "on", "box", W=170, H=140), pad=8), gap=24))}',
             a="the second picture (the ball is on the box)", slide="Circle the ball on the box."),
    ],
    intro=dict(
        vocab=[("next to", "at the side, touching or close"), ("above", "higher up"), ("between", "in the middle of 2 things")],
        svg=side(shp("circle", 80, C_CIR), shp("square", 76, SQB), shp("tri", 84, RED), gap=14),
        rule="We say where a shape is. We use another shape to help.",
        stem="The ___ is next to the ___.",
    ),
    ido=[
        dict(prompt="Find the blue square. Where is it?", svg=MAT,
             a="“The blue square is next to the red triangle.” (also next to the yellow circle, above the purple circle)",
             notes="SAY: 'Find the blue square.' A child points. SAY: 'I need another shape to help me.' Point to the red triangle: "
                   "'The blue square is next to the red triangle.' All say it. ASK: 'Is there another shape next to it?' (the yellow circle)"),
        dict(prompt="Where is the blue square now? Use 2 shapes.", svg=MAT,
             a="“The blue square is between the red triangle and the yellow circle.”",
             notes="Point to the triangle, then the circle. SAY: 'The blue square is in the middle. It is between the red triangle and the yellow circle.' "
                   "Children put one hand on each side: 'between'. All say the sentence."),
    ],
    wedo=[
        dict(prompt="Find the purple circle. Where is it?", svg=MAT,
             a="“The purple circle is below the blue square.” or “between the green rectangle and the orange square”",
             notes="A child points to the purple circle. ASK: 'Which shape is above it?' (the blue square) Frame: 'The purple circle is below the ___.' "
                   "Take 2 answers. Praise each one that names another shape."),
        dict(prompt="How else could we say where the orange square is?", svg=MAT,
             a="next to the purple circle; below the yellow circle",
             notes="ASK: 'Where is the orange square?' Take one answer. ASK: 'How else could we say it?' "
                   "Partners find a second way. All say both: 'It is next to the purple circle. It is below the yellow circle.'"),
        dict(prompt="The shapes fell on the floor. Can you find a square? Where is it?", svg=floor_shapes(),
             a="for example: “The orange square is next to the purple triangle.” or “The blue square is next to the red triangle.”",
             notes="Drop real shapes on the carpet. ASK: 'Can you find a square? Where is it?' Children answer with a shape to help: "
                   "'next to the ___', 'between the ___ and the ___'. Do not accept 'over there': ASK: 'Next to what?'"),
        dict(prompt="Build what I say. Put the circle above the square.", svg=side(shp("square", 100, SQB), shp("circle", 90, C_CIR), shp("tri", 96, RED), gap=40),
             a="the circle goes above the square (higher up)",
             notes="Partners have the same 3 shapes. SAY: 'Put the circle above the square.' Then: 'Put the triangle next to the square.' "
                   "Partners compare: 'Is it the same?' Then one child gives the instructions behind a barrier."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the shape next to the circle.", svg=arrange([[shp("circle", 96, C_CIR), shp("square", 90, ORG)], [None, shp("tri", 96, C_TRI)]], cell=130, write=True),
             a="the orange square"),
        dict(stars=1, prompt="Circle the shape above the square.", svg=arrange([[shp("tri", 92, RED)], [shp("square", 84, SQB)], [shp("circle", 86, C_CIR)]], cell=118, write=True),
             a="the red triangle (at the top)"),
        dict(stars=2, prompt="Circle the shape between the 2 circles.", svg=arrange([[shp("circle", 90, PUR), shp("square", 86, ORG), shp("circle", 90, PUR)], [shp("tri", 92, C_TRI), None, shp("rect", 72, C_RECT)]], cell=130, write=True),
             a="the orange square"),
        dict(stars=3, prompt="Draw a triangle above the square.", svg=arrange([[None, None], [None, shp("square", 90, SQB)], [shp("circle", 86, C_CIR), None]], cell=120, write=True),
             a="a triangle drawn in the space higher up than the square"),
    ],
    exit=[
        dict(wide=True, prompt="Find the square. Explain where it is.", svg=arrange([[shp("tri", 96, RED), shp("circle", 90, C_CIR)], [shp("square", 90, SQB), shp("rect", 84, C_RECT)]], cell=160, write=True), work="",
             a="for example: “The square is below the triangle.” and “The square is next to the green rectangle.”"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["student_intro"] = "In this lesson we will say where a shape is. We will use the words next to, above and between."

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 3 · Step 4 · Explain shape arrangements"
L["guide_url"] = "https://drive.google.com/file/d/14FlUete-DC2SajzbXq15RzzgYlbk60ZA/view"
L["guide"] = guide(
    one_line="Children say where a shape is by naming another shape: “The ___ is next to the ___.” A partner can then copy it.",
    dnm="always name a second shape. “Over there” is not an answer: ask “Next to what?”",
    model="A fixed arrangement of colored shapes on a mat, and a spoken sentence with a position word.",
    avoid="Correcting the shape name instead of the position word. “Over there”, “here”. In front of and behind before above, below, next to and between are secure.",
    warm="2 boxes, 3 minutes. Read each box aloud; children point first, then circle. Review: doubles (last term), taller (last term).",
    check=["Point to the rectangle.", "Find the ball on the box."],
    gate="if a child has no position words, act out on, under and next to with a real box and ball first.",
    words=["<b>next to</b> = at the side", "<b>above</b> = higher up", "<b>between</b> = in the middle of 2 things"],
    tw=["“Where is the ___?”", "“Next to what?”", "“How else could we say it?”"],
    resources="Colored shape tiles (a set per pair), a floor mat with the class arrangement, a barrier (a big book standing up), a basket of shapes to drop.",
    ido_route=["Find the blue square; name a shape next to it.", "Use 2 shapes: between.", "Children say every sentence."],
    ido_watch=["<b>Names the shape but not the place:</b> “Yes, the blue square. Where is it? Next to what?”"],
    wedo="The purple circle (below), another way for the orange square, shapes dropped on the floor, then building from instructions and the barrier game.",
    wedo_watch=["<b>Uses only “next to”:</b> model and bank above, below and between; point to the word cards."],
    youdo="Read each prompt aloud. Children put a finger on the named shape first, then look next to, above or between.",
    skip="Protect: find a shape and say “next to the ___”. Leave between (★★) and the drawing (★★★) until next to and above are secure.",
    exit_items=["“Find the square. Describe its position.” (“It is next to / below the ___.”)", "“Tell me another way to say where it is.” (a second true sentence)"],
    show_call="Barrier game: one child describes their 3 shapes; the partner builds them. Lift the barrier and compare.",
    stems="“The ___ is next to the ___.” “The ___ is above / below the ___.” “The ___ is between the ___ and the ___.”",
    support="Word cards with a picture for each position word. A real mat of shapes to touch.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: next to, above, between.",
                       point="We say where a shape is by naming another shape.",
                       ell="Pre-teach with actions: next to (stand beside a friend), above (hand over your head), between (stand in the middle of 2 friends).",
                       student="“The ___ is next to the ___.” Rehearse: choral, partner, on your own.",
                       tier2="Move real tiles on a mat while saying each word.")
attach(L,
    prereq=[
        _gd(intro="We find the rectangle.", steps=["Look at each shape.", "Find 2 long sides and 2 short sides.", "Circle the rectangle."], tools=S(shapes=["circle", "rectangle", "triangle"]),
            point="A rectangle has 4 sides: 2 long and 2 short.", say="“Point to the rectangle. How do you know?”", ell="Frame: “This is a rectangle.”", tier2="Match a real tile.",
            watch="Circling the triangle. Response: “Count its sides: 3. A rectangle has 4, with long sides.”"),
        _gd(intro="We find the ball on the box.", steps=["Look at both pictures.", "Find the ball on top of the box.", "Circle it."], tools=S(shapes=["square", "circle"]),
            point="On means on top of something: the ball sits on the box.", say="“Where is the ball? How do you know?”", ell="Act it out with a real ball and box.", tier2="Put a real ball on a box.",
            watch="Circling in front. Response: “On means on top. Is the ball on the top of the box?”",
            stuck="Gate: no position words yet? Act out on, under and next to with a box and a ball first."),
    ],
    ido=[
        _gd(intro="We find the blue square and say where it is.",
            steps=["Find the blue square.", "Find a shape next to it: the red triangle.", "Say: “The blue square is next to the red triangle.”"],
            tools=S(shapes=["triangle", "square", "circle", "rectangle", "circle", "square"]),
            point="A position word needs another shape: “next to” tells us where it is from that shape.", say="“Next to what? Why do we need the other shape?”", student="“The blue square is next to the red triangle.”",
            ell="Point to both shapes, then say the frame.", tier2="Put a finger on each shape.",
            watch="Saying “there”. Response: “There does not tell me. Next to which shape?”"),
        _gd(intro="We use 2 shapes to say where the blue square is.",
            steps=["Find the shape on one side.", "Find the shape on the other side.", "Say: “It is between the ___ and the ___.”"],
            tools=S(shapes=["triangle", "square", "circle"]),
            point="Between uses 2 shapes: one on each side of the blue square.", say="“What is on each side? So where is the blue square?”", student="“The blue square is between the red triangle and the yellow circle.”",
            ell="Hands on each side: between.", tier2="Stand between 2 children, then point on the mat.",
            watch="Naming only one shape. Response: “Between needs 2. What is on the other side?”"),
    ],
    wedo=[
        _gd(intro="We find the purple circle and say where it is.", steps=["Find the purple circle.", "Find the shape above it.", "Say: “It is below the blue square.”"],
            tools=S(shapes=["square", "circle"]),
            point="Below means lower down than another shape: the circle is lower than the square.", say="“Which shape is above it? So where is the circle?”", student="“The purple circle is below the blue square.”",
            ell="Hand above, hand below.", tier2="Hold a tile above another.",
            watch="Mixing up above and below. Response: “Above is higher up. Below is lower down. Which is lower?”"),
        _gd(intro="We find 2 ways to say where the orange square is.", steps=["Say one way.", "Find another shape near it.", "Say a second way."],
            tools=S(shapes=["circle", "square"]),
            point="One arrangement can be said many ways, because we can use a different shape to help.", say="“How else could we say it? Which other shape is near it?”", student="“It is next to the purple circle.”",
            ell="Frame: “It is also ___ the ___.”", tier2="Give 2 word cards to choose from.",
            watch="Repeating the same sentence. Response: “Use a different shape to help. What else is it next to?”"),
        _gd(intro="We find a square on the floor and say where it is.", steps=["Find a square.", "Find a shape near it.", "Say where it is."],
            tools=S(shapes=["square", "triangle", "circle", "rectangle"]),
            point="Describe a messy arrangement: pick a shape near it to help say where it is.", say="“Can you find a square? Where is it?”", student="“The square is next to the rectangle.”",
            ell="Frame: “The ___ is next to the ___.”", tier2="Only 3 shapes on the floor.",
            watch="Saying “over there”. Response: “Over there does not tell me. Next to what?”"),
        _gd(intro="We build what I say.", steps=["Listen to the sentence.", "Put the circle above the square.", "Check with your partner."],
            tools=S(shapes=["square", "circle", "triangle"]),
            point="Position words tell someone exactly where to put a shape: above means higher up.", say="“Put the circle above the square. Is it higher up? How do you know?”", student="“I put the circle above the square.”",
            ell="Say it, do it, say it again.", tier2="One instruction at a time.",
            watch="Putting it next to. Response: “Next to is at the side. Above is higher up.”"),
    ],
    youdo=[
        _gd(intro="In this problem we find the shape next to the circle.", steps=["Find the circle.", "Look at its side.", "Circle the shape next to it."],
            tools=S(shapes=["circle", "square", "triangle"]),
            point="Next to means at the side of the circle.", ell="Frame: “The square is next to the circle.”", tier2="Put a finger on the circle first.",
            tell="“Find the circle first.”", watch="Circling the triangle. Response: “Find the circle first. Which shape is at its side?”"),
        _gd(intro="In this problem we find the shape above the square.", steps=["Find the square.", "Look up.", "Circle the shape above it."],
            tools=S(shapes=["triangle", "square", "circle"]),
            point="Above means higher up than the square.", ell="Frame: “The triangle is above the square.”", tier2="Hand above your head: above.",
            tell="“Above is higher up.”", watch="Circling the circle (below). Response: “Is it higher or lower than the square?”"),
        _gd(intro="In this problem we find the shape between the 2 circles.", steps=["Find the 2 circles.", "Look in the middle.", "Circle the shape between them."],
            tools=S(shapes=["triangle", "circle", "square", "circle"]),
            point="★★ Between means in the middle of 2 shapes: a circle on each side.", ell="Frame: “The square is between the 2 circles.”", tier2="Put one finger on each circle.",
            tell="“Find both circles first.”", watch="Circling a circle. Response: “Which shape has a circle on each side? That is between.”"),
        _gd(intro="In this problem we draw a triangle above the square.", steps=["Find the square.", "Look at the space above it.", "Draw a triangle there."],
            tools=S(shapes=["square", "triangle"]),
            point="★★★ Draw the triangle higher up than the square: above.", ell="Frame: “I drew the triangle above the square.”", tier2="Put a real triangle there first.",
            tell="“Above means higher up.”", watch="Drawing next to the square. Response: “Next to is at the side. Is it higher up?”",
            reveals="Uses a position word to place a shape."),
    ],
    exit=[
        _gd(intro="Find the square. Where is it?",
            steps=["Point to the square.", "Find a shape near it.", "Say: “The square is ___ the ___.”", "Say another way."],
            tools=S(shapes=["triangle", "circle", "square", "rectangle"]),
            point="Describe a position 2 ways, each time with a shape to help.", reveals="Says “below the triangle” or “next to the rectangle”; gives a second true sentence.",
            ell="Frame: “The square is ___ the ___.”", tier2="Allow pointing to word cards.",
            watch="Says “there”. Note it; do not correct during the exit ticket."),
    ])
set_warm(L, "explain")
