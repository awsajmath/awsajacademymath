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
        dict(prompt="Faisal says: “When I reflect in a vertical line, the y-coordinate stays the same.” Circle True or False.", svg=None, work=TF,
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


# ---------- QA qw5 b06 (27 Nov): tools pre-loaded with each problem's numbers, Visual / concrete support cards,
# warm-up teacher notes (Tim's requests 1, 2, 3, 9). Steps written "1. .. 2. .." become a numbered list.
import re as _re
from lessons import _gd as _g26


def _steps_ol(h):
    def fix(m):
        t = m.group(1)
        if not t.startswith("1. "): return m.group(0)
        parts, pos, i = [], 3, 1
        while True:
            j = t.find(f" {i + 1}. ", pos)
            if j < 0: parts.append(t[pos:].strip()); break
            parts.append(t[pos:j].strip()); pos = j + len(f" {i + 1}. "); i += 1
        if len(parts) < 2: return m.group(0)
        return "<h4>How to do it</h4><ol>" + "".join(f"<li>{x}</li>" for x in parts) + "</ol>"
    return _re.sub(r"<h4>How to do it</h4><p>(.*?)</p>", fix, h, flags=_re.S)


def _sup(p, tools, concrete, visual, say, ideas=None):
    """Set this problem's tools (pre-loaded with its numbers; replaces a generic Tools row) and add its Visual /
    concrete support card."""
    g = _re.sub(r'<div class="gtools" data-tools="[^"]*"></div>', "", _steps_ol(p.get("guide", "")))
    ol = lambda v: [_re.sub(r"^\d+\.\s+", "", x) for x in v] if isinstance(v, list) else v    # the card numbers its lists
    p["guide"] = g + _g26(tools=tools, support=dict(concrete=ol(concrete), visual=ol(visual), say=say, ideas=ideas, tools=tools))


def _warm(L, guides):
    """Teacher notes for the 4 warm-up boxes (the sheet view reads each box's own guide)."""
    L["warm4_guides"] = guides
    guides = [_re.sub(r"<li>\d+\.\s+", "<li>", g) for g in guides]          # the lists number themselves
    L["warm4_guides"] = guides
    for w, g in zip(L["warm4"], guides): w["guide"] = g


def RF(p, shape, line, xm=10, ym=8):
    """support for reflecting the points of shape in line ('x', 5) or ('y', 4); tools: the shape, then its image to plot."""
    ax, v = line
    img = reflect(shape, line)
    L_ = "ABCDEF"
    t = [CG([(x, y, L_[i]) for i, (x, y) in enumerate(shape)], xm, ym) | {"label": "The shape"},
         CG([(x, y, L_[i] + "′") for i, (x, y) in enumerate(img)], xm, ym) | {"plot": True, "label": "Plot the image"}]
    x0, y0 = shape[0]
    d = abs((x0 if ax == "x" else y0) - v)
    side = ("left", "right") if ax == "x" else ("above", "below")
    _sup(p, t,
         ["1. Copy the shape on grid paper. Fold the paper on the dashed line.", "2. Push a pin through each vertex. Unfold: the holes are the image.",
          "3. Or: a small mirror on the line shows where the image is."],
         [f"1. {'Point' if len(shape) == 1 else 'Vertex'} ({x0}, {y0}) is {d} squares from the line.", f"2. Count {d} squares on the other side. Mark a cross."]
         + ([] if len(shape) == 1 else ["3. Do every vertex. Join the crosses."]),
         f"“A flip keeps each vertex the same distance from the line. Near the line stays near. The {'y' if ax == 'x' else 'x'}-coordinate stays the same.”")


_sup(L["prereq"][0], [CG([(3, 2, "A")], 6, 6)], ["1. Put a counter on the origin.", "2. Slide it 3 across, then 2 up: it lands on A."],
     ["1. Trace down from A to the x-axis: 3.", "2. Trace across to the y-axis: 2."], "“Across first, then up: (3, 2).”")
_sup(L["prereq"][1], [CG([(2, 4, "A")], 8, 6)], ["1. Put a finger on A.", "2. Step square by square to the line. Count: 3."],
     ["1. Draw small jumps from A to the line.", "2. Count the jumps."], "“We count the squares between the point and the line.”")
_sup(L["prereq"][2], [{"k": "shapes2d", "shapes": ["rectangle"], "show": ["symmetry"]}],
     ["1. Cut out a paper rectangle.", "2. Fold it on the line. The halves match: Yes."], ["1. Draw the rectangle and the line.", "2. Each side of the line is the same size."],
     "“A line of symmetry folds a shape into 2 matching halves: each half is a reflection.”")
RF(L["ido"][0], [(2, 6)], ("x", 5), 10, 7)
RF(L["ido"][1], T1, ("x", 5), 10, 7)
RF(L["ido"][2], R1, ("y", 4), 10, 8)
_sup(L["wedo"][0], [CG([(1, 2, "A"), (3, 2, "B"), (3, 5, "C"), (9, 2, "A′"), (7, 2, "B′"), (7, 5, "C′")], 10, 6)],
     ["1. Trace the blue triangle on tracing paper.", "2. Flip the paper over the dashed line. Which picture matches? A."],
     ["1. Find the vertex nearest the line.", "2. In a reflection its image is nearest the line too."], "“A reflection flips. A slide just moves across.”")
RF(L["wedo"][1], [(1, 1), (3, 1), (3, 2), (2, 2), (2, 4), (1, 4)], ("x", 5), 10, 6)
RF(L["wedo"][2], [(2, 5), (6, 5), (2, 7)], ("y", 4), 10, 8)
_sup(L["wedo"][3], [CG([(2, 6, "A"), (8, 6, "A′")], 10, 8)],
     ["1. Put a counter at (2, 6). Reflect it in x = 5: it moves to (8, 6).", "2. It moved across only: y is still 6."],
     ["1. Write A (2, 6) and A′ (8, 6).", "2. Ring the y-coordinates: both 6."], "“A vertical line flips a point across, so it does not go up or down.”")
RF(L["youdo"][0], [(1, 3)], ("x", 4), 8, 6)
RF(L["youdo"][1], [(1, 3), (3, 3), (3, 7), (1, 7)], ("x", 5), 10, 8)
RF(L["youdo"][2], [(4, 5), (6, 5), (6, 7), (4, 7)], ("y", 4), 10, 8)
RF(L["youdo"][3], [(2, 3)], ("x", 5), 10, 6)
RF(L["youdo"][4], [(3, 5), (7, 5), (5, 7)], ("y", 4), 10, 8)
RF(L["youdo"][5], [(3, 2), (5, 2), (5, 6)], ("x", 5), 10, 7)
_sup(L["youdo"][6], [CG([(1, 2, "A"), (3, 2, "B"), (1, 5, "C"), (9, 2, "A′"), (7, 2, "B′"), (9, 5, "C′")], 10, 6)],
     ["1. Fold the grid so the 2 triangles land on each other.", "2. The fold is the line: x = 5."],
     ["1. A (1, 2) and A′ (9, 2): halfway is 5.", "2. Check B (3, 2) and B′ (7, 2): halfway is 5."], "“The line of reflection is halfway between each vertex and its image.”")
_sup(L["youdo"][7], [CG([(1, 2, "A"), (3, 2, "B"), (1, 5, "C")], 10, 6), CG([(9, 2, "A′"), (7, 2, "B′"), (9, 5, "C′")], 10, 6) | {"plot": True}],
     ["1. Trace the blue triangle and flip it over x = 5.", "2. Compare with Mo's triangle: Mo's is not flipped."],
     ["1. (1, 5) is 4 squares from the line.", "2. Its image is 4 squares on the other side: (9, 5), not (6, 5)."], "“Mo slid the shape. A reflection flips it.”")
_sup(L["exit"][0], [CG([(2, 3, "V"), (8, 3, "V′")], 10, 6)], ["1. Put a ruler upright as the line.", "2. Put a counter 3 squares left. Its image is 3 squares right."],
     ["1. Draw the line and the vertex.", "2. Count 3 on the other side."], "“Same distance, other side.”")
_sup(L["exit"][1], [CG([(2, 6, "A"), (8, 6, "A′")], 10, 8)], ["1. Reflect a counter in an upright line.", "2. Did it go up? No: y stays the same."],
     ["1. Write a point and its image.", "2. Compare the numbers."], "“A vertical line flips across: x changes, y stays.”")

_warm(L, [
    gd(intro="In this box we multiply 8 × 9.", point="8 × 9 is 8 × 10 take away 8: 80 − 8 = 72.", steps=["8 × 10 = 80.", "Take away 8: 72."],
       ell="Frame: “8 times 9 is ___.”", tier2="Multiplication chart: column 8, down to row 9.", watch="Writing 63 or 81. Response: “8 tens, then take away 8.”",
       tools=[{"k": "multchart", "col": 8, "row": 9}],
       support=dict(concrete=["Make 8 rows of 10 counters.", "Take 1 counter off each row: 72."], visual=["Draw an 8 by 10 array. Cross out the last column."],
                    say="“8 nines is 8 less than 8 tens.”", tools=[{"k": "array", "rows": 8, "cols": 9, "showTotal": True}])),
    gd(intro="In this box we translate a point 3 squares up.", point="Moving up changes only the y-coordinate: 2 + 3 = 5. The point is (5, 5).",
       steps=["Find (5, 2).", "Count 3 squares up.", "Write (5, 5)."], ell="Frame: “The new point is (___, ___).”", tier2="Move a counter on a grid.",
       watch="Writing (8, 2). Response: “Up changes the second number.”", tools=[{"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[5, 2, "P"], [5, 5, "P′"]]}],
       support=dict(concrete=["Put a counter at (5, 2).", "Slide it 3 squares up.", "Read where it lands: (5, 5)."], visual=["Draw an arrow 3 squares up from (5, 2)."],
                    say="“A slide up does not change how far across.”", tools=[{"k": "coordgrid", "xmax": 10, "ymax": 10, "points": [[5, 2, "P"]]}])),
    gd(intro="In this box we say how big a right angle is.", point="A right angle is a quarter turn: 90°.", steps=["Think of a square corner.", "Write 90."],
       ell="Frame: “A right angle measures ___ degrees.”", tier2="Hold up a paper square corner.", watch="Writing 180. Response: “180° is a straight line.”",
       tools=[{"k": "angle", "deg": 90}], support=dict(concrete=["Fold a paper twice to make a square corner.", "That is 90°."],
                                                      visual=["Draw a right angle with the small square mark."], say="“A quarter turn is 90 degrees.”", tools=[{"k": "protractor", "deg": 90, "protractor": True}])),
    gd(intro="In this box we round 6,482 to the nearest 1,000.", point="6,482 is between 6,000 and 7,000. It is before 6,500, halfway, so it rounds to 6,000.",
       steps=["Find 6,000 and 7,000.", "Halfway is 6,500.", "6,482 is before it: 6,000."], ell="Frame: “6,482 is closer to ___.”", tier2="Number line 6,000 to 7,000.",
       watch="Writing 7,000. Response: “Is 6,482 past 6,500?”", tools=[{"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": [6000, 6500, 7000], "marks": [6482]}],
       support=dict(concrete=["Put a counter at 6,482 on the number line.", "Which end is closer?"], visual=["Draw the number line with 6,500 in the middle. Mark 6,482."],
                    say="“Before halfway rounds down.”", tools=[{"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": [6000, 6500, 7000], "marks": [6482]}])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 4 CCSS: Reflections are transformations, Grade 8 (8.G.A.1), here with coordinates (5.G.A.1)."
