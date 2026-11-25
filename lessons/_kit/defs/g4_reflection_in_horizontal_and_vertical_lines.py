"""Grade 4 · Reflection in horizontal and vertical lines.
Sources: WRM Y5 Summer Block 2 (Position and direction) Step 6 teaching slides and its Guide D teaching guide
(Curriculum Hub). A reflection flips a shape over a line: each vertex and its image are the same number of squares from
the line, on opposite sides; reflect one vertex at a time, mark it, then join; in a vertical line the y-coordinate stays
the same, in a horizontal line the x-coordinate stays the same. We say "line of reflection" (the README avoids "mirror
line" after G2). CCSS 4.G.A.1, 5.G.A.1. Test formats: 4-option multiple choice, True / False, "Explain why", circle
the correct picture. Simplified for Grade 4 (SPED / ELL). Pictures are our own. Year build yb56."""
from defs._yb56 import (N, attach, finish_warm, guide, gd, big, fr, choices, TF, wq, Wm, calc, mc, mgrid, reflect, pbox,
                        hstack, labeled, sshape, grid_plus)

CG = lambda pts=(), xm=10, ym=10: {"k": "coordgrid", "xmax": xm, "ymax": ym, "points": [list(p) for p in pts]}

T1 = [(1, 2), (3, 2), (3, 5)]
R1 = [(2, 5), (5, 5), (5, 7), (2, 7)]

WARM4 = [
    calc("8 × 9 =", "72", "Multiply", "fluency"),
    Wm(wq("Translate (5, 2) 3 squares up. Write the new point.", None, "({B}, {B})"), "(5, 5)", "(5, 2) moves 3 up: new point?", "Translation", "last week"),
    Wm(wq("A right angle measures", None, "{B}°"), "90", "A right angle is ___°", "Angles", "last month"),
    Wm(wq("Round 6,482 to the nearest 1,000.", None, "{B}"), "6,000", "Round 6,482 to the nearest 1,000.", "Place value", "last term"),
]

L = dict(
    id="G4_Reflection_in_horizontal_and_vertical_lines", warm_h=30, check_h=46,
    tools=["coordgrid", "grid", "shapes2d"],
    grade="Grade 4",
    title="Reflection in horizontal and vertical lines",
    ican="I can reflect a shape in a horizontal or vertical line.",
    ccss="4.G.A.1, 5.G.A.1",
    wrm="WRM Year 5 · Summer Block 2 · Step 6",
    prereq=[
        dict(q=wq("Write the coordinates of A.", grid_plus(6, 6, cell=34, pts=[(3, 2, "A")]), None) + f'<div class="vis">{pbox("A", bh=60, fs=30)}</div>',
             a="(3, 2)", slide="What are the coordinates of A?"),
        dict(q=wq("Count the squares from A to the dashed line.", grid_plus(8, 6, cell=30, pts=[(2, 4, "A")], vline=5), "{B} squares"), a="3",
             slide="How many squares from A to the line?"),
        dict(q="Is the dashed line a line of symmetry? Circle Yes or No." + f'<div class="vis">{sshape("rectangle", s=80, lines=[0])}</div>' + choices(["Yes", "No"]),
             a="Yes", slide="Is the dashed line a line of symmetry?"),
    ],
    intro=dict(
        vocab=[("reflect", "flip a shape over a line"), ("line of reflection", "the line we flip over"), ("vertex", "a corner of a shape")],
        svg=mgrid(10, 8, cell=34, shape=T1, image=reflect(T1, ("x", 5)), mirror=("x", 5)),
        rule="Count the squares from each vertex to the line. Mark the image the same number of squares on the other side. Join the marks.",
        stem="Vertex ___ is ___ squares from the line, so its image is ___ squares on the other side.",
    ),
    ido=[
        dict(prompt="Reflect point A in the dashed line. Write the coordinates of the image.",
             svg=mgrid(10, 7, cell=34, pts=[(2, 6, "A")], mirror=("x", 5), write=True), work=f'<div class="vis">{pbox("A′", bh=64, fs=32)}</div>', a="(8, 6)",
             notes="A is 3 squares left of the line x = 5. Count 3 squares right of the line: (8, 6). The y-coordinate stays 6."),
        dict(prompt="Reflect the triangle in the vertical line.", svg=mgrid(10, 7, cell=34, shape=T1, mirror=("x", 5), write=True), work="",
             a="Image vertices (9, 2), (7, 2), (7, 5).", notes="One vertex at a time: (1, 2) is 4 squares left, so its image is 4 squares right: (9, 2). Then (7, 2) and (7, 5). Join."),
        dict(prompt="Reflect the rectangle in the horizontal line.", svg=mgrid(10, 8, cell=32, shape=R1, mirror=("y", 4), write=True), work="",
             a="Image vertices (2, 3), (5, 3), (5, 1), (2, 1).", notes="Now count up and down. (2, 5) is 1 square above the line, so its image is 1 square below: (2, 3)."),
    ],
    wedo=[
        dict(wide=True, prompt="Circle the correct reflection in the dashed line.",
             svg=labeled([mgrid(10, 6, cell=24, shape=T1, image=reflect(T1, ("x", 5)), mirror=("x", 5)),
                          mgrid(10, 6, cell=24, shape=T1, image=[(x + 5, y) for x, y in T1], mirror=("x", 5))], gap=30, fs=34),
             work=choices(["A", "B"]), a="A. B is a slide (translation), not a flip."),
        dict(prompt="Reflect the shape in the vertical line.", svg=mgrid(10, 6, cell=34, shape=[(1, 1), (3, 1), (3, 2), (2, 2), (2, 4), (1, 4)], mirror=("x", 5), write=True),
             work="", a="Image vertices (9, 1), (7, 1), (7, 2), (8, 2), (8, 4), (9, 4)."),
        dict(prompt="Reflect the triangle in the horizontal line.", svg=mgrid(10, 8, cell=32, shape=[(2, 5), (6, 5), (2, 7)], mirror=("y", 4), write=True),
             work="", a="Image vertices (2, 3), (6, 3), (2, 1)."),
        dict(prompt="Tiny says: “When I reflect in a vertical line, the y-coordinate stays the same.” Circle True or False.", svg=None, work=TF,
             a="True. The point moves across, not up or down: (2, 6) becomes (8, 6)."),
    ],
    youdo=[
        dict(stars=1, prompt="Reflect point B in the dashed line. Write the coordinates of the image.",
             svg=mgrid(8, 6, cell=32, pts=[(1, 3, "B")], mirror=("x", 4), write=True), work=f'<div class="vis">{pbox("B′", bh=60, fs=30)}</div>', a="(7, 3)"),
        dict(stars=1, prompt="Reflect the rectangle in the vertical line.", svg=mgrid(10, 8, cell=32, shape=[(1, 3), (3, 3), (3, 7), (1, 7)], mirror=("x", 5), write=True),
             work="", a="Image vertices (9, 3), (7, 3), (7, 7), (9, 7)."),
        dict(stars=1, prompt="Reflect the square in the horizontal line.", svg=mgrid(10, 8, cell=32, shape=[(4, 5), (6, 5), (6, 7), (4, 7)], mirror=("y", 4), write=True),
             work="", a="Image vertices (4, 3), (6, 3), (6, 1), (4, 1)."),
        dict(stars=2, prompt="A (2, 3) is reflected in the vertical line x = 5. Where is the image? Circle one.", svg=None,
             work=mc(["(8, 3)", "(2, 7)", "(7, 3)", "(3, 2)"]), a="a) (8, 3)"),
        dict(stars=2, prompt="Reflect the triangle in the horizontal line.", svg=mgrid(10, 8, cell=32, shape=[(3, 5), (7, 5), (5, 7)], mirror=("y", 4), write=True),
             work="", a="Image vertices (3, 3), (7, 3), (5, 1)."),
        dict(stars=2, prompt="The triangle touches the line. Reflect it in the vertical line.", svg=mgrid(10, 7, cell=32, shape=[(3, 2), (5, 2), (5, 6)], mirror=("x", 5), write=True),
             work="", a="Image vertices (7, 2), (5, 2), (5, 6). Vertices on the line stay where they are."),
        dict(stars=3, prompt="Find the line of reflection. Write it.",
             svg=mgrid(10, 6, cell=32, shape=[(1, 2), (3, 2), (1, 5)], image=[(9, 2), (7, 2), (9, 5)]), work=fr("x = {B}"), a="x = 5 (each vertex and its image are the same distance from x = 5)"),
        dict(stars=3, wide=True, prompt="Mo reflected the triangle in the dashed line. Explain why Mo is wrong.",
             svg=mgrid(10, 6, cell=30, shape=[(1, 2), (3, 2), (1, 5)], image=[(6, 2), (8, 2), (6, 5)], mirror=("x", 5)),
             work=fr("Vertex (1, 5) is {B} squares from the line.") + fr("Its image must be at ({B}, 5)."), a="4; 9. Mo slid the shape: it is not flipped."),
    ],
    exit=[
        dict(wide=True, prompt="A vertex is 3 squares left of a vertical line. Where is its image? Circle one.", svg=None,
             work=choices(["3 squares right of the line", "3 squares left of the line", "6 squares right of the line"]), a="3 squares right of the line"),
        dict(wide=True, prompt="A point is reflected in a vertical line. Which coordinate stays the same? Circle one.", svg=None,
             work=choices(["the x-coordinate", "the y-coordinate"]), a="the y-coordinate"),
    ],
)
L["student_intro"] = "In this lesson we will reflect shapes in a line. Each vertex flips to the other side."
finish_warm(L, WARM4, "Give a coordinate grid for box 2, an angle card for box 3 and a place value chart for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 2 · Step 6 · Reflection in horizontal and vertical lines"
L["guide_url"] = "https://drive.google.com/file/d/1IwU-gSEpv_aSWPDrx-i0HYwu7A4apv11/view"
L["guide"] = guide(
    one="A reflection flips a shape over a line so every vertex and its image are the same distance from the line, on opposite sides: “Vertex ___ is ___ squares from the line, so its image is ___ squares on the other side.”",
    dnm="Reflect one vertex at a time, then join. Same distance from the line, not from the edge of the grid. Flip, do not slide.",
    model="A coordinate grid with a dashed line of reflection: count squares from each vertex to the line, mark the image with a cross, join the crosses.",
    avoid="Diagonal lines of reflection. Reflecting the whole shape by eye. “Mirror line” (say line of reflection).",
    strands=["multiply (fluency)", "translation (last week)", "angles (last month)", "place value (last term)"],
    checks=["Reads (3, 2) on a grid.", "Counts 3 squares to a line.", "A line of symmetry on a rectangle."],
    gate="if students cannot count squares from a point to a line, count together with a finger on the grid before reflecting.",
    vocab=[("reflect", "flip a shape over a line"), ("line of reflection", "the line we flip over"), ("vertex", "a corner of a shape")],
    words=["“Is the line horizontal or vertical?”", "“How many squares is this vertex from the line? Mark its image the same distance on the other side.”",
           "“Did it flip, or just slide across?”", "“Which coordinate changed? Which stayed the same?”"],
    routine="Name the line, pick a vertex, count to the line, count the same on the other side, mark it, repeat, join, check.",
    route=["Name the line: horizontal or vertical?", "Pick 1 vertex; count squares to the line.", "Mark its image the same number of squares on the other side.",
           "Repeat for every vertex.", "Join the marks; check it flipped and did not slide.", "Read the coordinates: which one stayed the same?"],
    ido_watch=["<b>Counts from the edge of the grid:</b> “Count from the line, not from the edge.”",
               "<b>Draws a slide (translation):</b> “The vertex nearest the line stays nearest the line.”"],
    talk="Partner A says “Vertex ___ is ___ squares from the line”; partner B marks the image and says “so its image is ___ squares on the other side”.",
    wedo_watch=["<b>Circles B (the slide):</b> “Look at the vertex nearest the line. Is its image nearest the line too?”",
                "<b>Reflects a horizontal-line problem sideways:</b> “The line is flat: count up and down.”"],
    stuck="Reflect 1 vertex only, then the next. Give a small mirror or tracing paper to flip over the line.",
    indep="Check every student's first ★ problem within 2 minutes. Colored pencil for the image. Read each question aloud.",
    skip="Protect: vertex by vertex, same distance, both kinds of line. Leave the ★★★ line-finding and explaining problems until reflecting is secure.",
    exits=["3 squares left becomes 3 squares right: same distance, other side.", "In a vertical line the y-coordinate stays the same."],
    show="Show Mo's slide next to a true reflection: “Which one flipped? How do you know?”",
    stems="“Vertex ___ is ___ squares from the line, so its image is ___ squares on the other side.” “In a vertical line the y-coordinate stays the same.”",
    support="Square grid paper, tracing paper, small mirrors, colored pencils for the image.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: reflect, line of reflection, vertex.",
                      point="A reflection flips the shape, so each vertex lands the same distance from the line on the other side: near the line stays near, far stays far.",
                      ell="Flip a hand over a ruler: “reflect”. Point to the dashed line: “line of reflection”. Point to a corner: “vertex”. Students echo.",
                      student="“Vertex A is 3 squares from the line, so its image is 3 squares on the other side.” Rehearse: choral, partner, on your own.",
                      tier2="Trace the triangle, flip the tracing paper over the line and mark the vertices through the paper.",
                      watch="Students who slide the shape across. Response: “Which vertex is nearest the line? Is its image nearest too?”")

attach(L, {
    "prereq": [
        N("In this problem we read coordinates.", "Across first, then up: 3 across, 2 up is (3, 2).", ["Go across: 3.", "Go up: 2.", "Write (3, 2)."], "Frame: “Across 3, up 2: (3, 2).”",
          "Trace across, then up, with a finger.", "Writing (2, 3). Response: “Across first.”", tools=[CG([(3, 2, "A")], 6, 6)]),
        N("In this problem we count to a line.", "A is at x = 2, the line is x = 5: 3 squares.", ["Put a finger on A.", "Count the squares to the line.", "Write 3."], "Frame: “A is 3 squares from the line.”",
          "Touch and count each square.", "Writing 5 (the line's number). Response: “Count the squares between.”", tools=[CG([(2, 4, "A")], 8, 6)]),
        N("In this problem we recall a line of symmetry.", "Folding on the line makes matching halves: the halves are reflections of each other.", ["Fold in your head.", "The halves match.", "Circle Yes."],
          "Frame: “The halves match.”", "Fold a paper rectangle.", "Circling No. Response: “Fold it: do the sides meet?”", tools=[{"k": "shapes2d", "shapes": ["rectangle"], "show": ["symmetry"]}]),
    ],
    "ido": [
        N("In this problem we reflect 1 point.", "A is 3 squares left of the line, so its image is 3 squares right: (8, 6); only the x-coordinate changes.", ["Count from A to the line: 3.", "Count 3 on the other side.", "Write (8, 6)."],
          "Frame: “A is 3 squares from the line, so its image is 3 squares on the other side.”", "Touch-count the squares both ways.", "Writing (5, 6) or counting from the edge. Response: “Count from the line.”",
          say="“How many squares is this vertex from the line?”", tools=[CG([(2, 6, "A")], 10, 8)]),
        N("In this problem we reflect a triangle.", "Reflect each vertex the same way, then join: the image is flipped, the long side now on the right.", ["(1, 2) is 4 left: image (9, 2).", "(3, 2) and (3, 5) are 2 left: images (7, 2), (7, 5).", "Join the marks."],
          "Frame: “Vertex ___ is ___ squares from the line.”", "Mark 1 vertex at a time with a cross.", "Sliding the triangle. Response: “The vertex nearest the line stays nearest.”",
          tools=[CG([(1, 2, "A"), (3, 2, "B"), (3, 5, "C")], 10, 7)]),
        N("In this problem the line is horizontal.", "Same idea, but count up and down: (2, 5) is 1 above y = 4, so its image is 1 below: (2, 3).", ["Count each vertex up or down to the line.", "Count the same on the other side.", "Join the marks."],
          "Frame: “The line is horizontal, so I count up and down.”", "Turn the paper so the line looks vertical, then turn back.", "Counting sideways. Response: “Is the line flat or upright?”",
          student="“In a horizontal line the x-coordinate stays the same.”", tools=[CG([(2, 5), (5, 5), (5, 7), (2, 7)], 10, 8)]),
    ],
    "wedo": [
        N("In this problem we spot the real reflection.", "In A each vertex is the same distance on the other side; B is the same shape slid across, not flipped.", ["Look at the vertex nearest the line.", "Is its image nearest the line?", "Circle A."],
          "Frame: “A is flipped. B is a slide.”", "Trace the shape and flip it over the line.", "Circling B. Response: “Did it flip or slide?”"),
        N("In this problem we reflect an L shape.", "6 vertices, each the same distance on the other side of x = 5.", ["Start with (1, 1): 4 left, image (9, 1).", "Do each vertex.", "Join in order."],
          "Frame: “Vertex ___ is ___ squares from the line.”", "Number the vertices 1 to 6 first.", "Missing a vertex. Response: “Count the vertices: 6 marks.”", tools=[CG([], 10, 6)]),
        N("In this problem we reflect in a horizontal line.", "Count up and down to y = 4: (2, 5) is 1 above, image (2, 3); (2, 7) is 3 above, image (2, 1).", ["Count each vertex to the line.", "Count the same below.", "Join."],
          "Frame: “It is ___ above, so its image is ___ below.”", "Use tracing paper.", "Counting from the bottom of the grid. Response: “Count from the line.”", tools=[CG([(2, 5), (6, 5), (2, 7)], 10, 8)]),
        N("In this problem we check a rule.", "Reflecting in a vertical line moves a point across only, so the y-coordinate stays the same.", ["Look at A (2, 6) and A′ (8, 6).", "The y is 6 both times.", "Circle True."],
          "Frame: “In a vertical line the y-coordinate stays the same.”", "Point to A and A′ on the grid.", "Circling False. Response: “Did the point move up or across?”"),
    ],
    "youdo": [
        N("In this problem we reflect 1 point.", "B is 3 squares left of x = 4, so its image is 3 squares right: (7, 3).", ["Count B to the line: 3.", "Count 3 more.", "Write (7, 3)."], "Frame: “B′ is (7, 3).”",
          "Touch-count the squares.", "Writing (4, 3). Response: “Go past the line.”", tell="“Count from the line.”", tools=[CG([(1, 3, "B")], 8, 6)]),
        N("In this problem we reflect a rectangle.", "Each vertex the same distance on the other side of x = 5.", ["Reflect each vertex.", "Mark with a cross.", "Join."], "Frame: “Vertex ___ is ___ squares from the line.”",
          "Do 1 vertex, check, then the rest.", "Sliding the rectangle. Response: “Near the line stays near.”", tell="“One vertex at a time.”", tools=[CG([], 10, 8)]),
        N("In this problem the line is horizontal.", "Count up and down to y = 4; (4, 5) is 1 above, image (4, 3).", ["Count each vertex to the line.", "Count the same below.", "Join."], "Frame: “It is ___ above, so ___ below.”",
          "Use tracing paper.", "Counting sideways. Response: “The line is flat: count up and down.”", tell="“Is the line flat or upright?”", tools=[CG([], 10, 8)]),
        N("In this problem we choose the image.", "(2, 3) is 3 left of x = 5, so its image is 3 right: (8, 3); the y stays 3.", ["Count: 2 to 5 is 3.", "5 + 3 = 8.", "Circle a."], "Frame: “The image is (8, 3).”",
          "Sketch a small grid.", "Circling (7, 3). Response: “Count 3 past the line.”", tell="“The y-coordinate stays the same.”", tools=[CG([(2, 3, "A")], 10, 6)]),
        N("In this problem we reflect a triangle down.", "Count up and down to y = 4: (5, 7) is 3 above, image (5, 1).", ["Reflect each vertex.", "Mark.", "Join."], "Frame: “It is ___ above, so ___ below.”",
          "Number the vertices.", "Image upside down in the wrong place. Response: “Check each distance.”", tell="“The top vertex lands at the bottom.”", tools=[CG([], 10, 8)]),
        N("In this problem the shape touches the line.", "A vertex on the line is 0 squares away, so it stays: only (3, 2) moves, to (7, 2).", ["Vertices on the line stay.", "(3, 2) is 2 left: image (7, 2).", "Join."],
          "Frame: “It is on the line, so it stays.”", "Point to the vertices on the line.", "Moving every vertex. Response: “How far is it from the line? 0.”", tell="“Look out for vertices on the line.”", tools=[CG([], 10, 7)]),
        N("In this problem we find the line.", "Each vertex and its image are the same distance from x = 5: (1, 2) and (9, 2) are both 4 away.", ["Find the middle of (1, 2) and (9, 2).", "1 + 4 = 5, 9 − 4 = 5.", "Write x = 5."],
          "Frame: “The line is halfway between each vertex and its image.”", "Fold the grid so the shapes meet.", "Writing x = 4. Response: “Check another vertex.”",
          tell="“Find halfway.”", reveals="Finds the line from a shape and its image. Skip if overloaded.", tools=[CG([], 10, 6)]),
        N("In this problem Mo is wrong.", "(1, 5) is 4 squares from x = 5, so its image is at (9, 5); Mo slid the shape.", ["Count (1, 5) to the line: 4.", "Count 4 more: (9, 5).", "Write the numbers."],
          "Frame: “Its image must be 4 squares on the other side.”", "Trace the shape and flip it.", "Writing 6. Response: “Count from the line.”",
          tell="“Check 1 vertex.”", reveals="Explains slide versus flip. Skip if overloaded.", tools=[CG([], 10, 6)]),
    ],
    "exit": [
        N("In this problem we find an image.", "Same distance, other side: 3 squares right.", ["Same distance."], "Read the question aloud.", "Read aloud; no prompting.", "Circling 6 squares. Note it.",
          reveals="Same distance, opposite side."),
        N("In this problem we state the rule.", "A vertical line: the point moves across, so y stays the same.", ["Across or up?"], "Read the question aloud.", "Read aloud.", "Circling x. Note it.",
          reveals="States which coordinate stays."),
    ],
})
