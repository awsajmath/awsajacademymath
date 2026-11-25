"""Grade 3 · Complete a symmetric figure.
Sources: WRM Y4 Summer Block 4 (Shape) Step 8 teaching slides, worksheet, answers, true / false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). To complete a symmetric figure, reflect every square or vertex in the mirror
line: count the squares straight to the line, then count the same number on the other side. A reflection is flipped,
not slid across (a copy). Reflect each vertex, join the vertices, then name the shape. Vertical and horizontal mirror
lines; one diagonal line at ★★★ only (Grade 3, SPED / ELL); distances in squares, never in cm. CCSS 3.G.A.1, 4.G.A.3.
Test formats: 4-option multiple choice, "circle all that apply", True / False with "Explain". Pictures are our own.
Year build yb59. The site lists this title in G3 W30."""
from defs._yb59 import N, attach, finish_warm, guide, gd, big, fr, frs, choices, TF, wq, Wm, calc, mc
from defs._yb56 import sshape
from defs._yb59_geo import half, sq_pattern, sgrid

YN = choices(["Yes", "No"])
NAME = lambda *names: choices(list(names))
GR = {"k": "grid", "cols": 10, "rows": 8}
S2 = lambda *names: {"k": "shapes2d", "shapes": list(names), "show": ["symmetry"]}
V = '<div class="vis">{}</div>'

WARM4 = [
    calc("9 × 6 =", "54", "Multiplication facts", "fluency"),
    Wm(wq("How many lines of symmetry does a square have? Circle one.") + mc(["1", "2", "3", "4"]), "d) 4", "How many lines of symmetry on a square?",
       "Lines of symmetry", "last week"),
    Wm(big("Translate (1, 4) 2 squares right and 1 square down.") + big("( {B} , {B} )"), "(3, 3)", "(1, 4) moves 2 right, 1 down: new point?",
       "Translation", "last month"),
    calc("2,456 + 1,378 =", "3,834", "Column addition", "last term"),
]

L = dict(
    id="G3_Complete_a_symmetric_figure", warm_h=30, check_h=46,
    tools=["grid", "shapes2d", "dots"],
    grade="Grade 3",
    title="Complete a symmetric figure",
    ican="I can complete a symmetric figure by reflecting it in a mirror line.",
    ccss="3.G.A.1, 4.G.A.3",
    wrm="WRM Year 4 · Summer Block 4 · Step 8",
    prereq=[
        dict(q="Is the dashed line a line of symmetry? Circle Yes or No." + V.format(sshape("rectangle", s=80, lines=[0])) + YN, a="Yes",
             slide="Is the dashed line a line of symmetry?"),
        dict(q=wq("Count the squares from the dot to the dashed line.", half(6, 2, [(1, 1)], ("v", 4), cell=44, write=False)) + big("{B} squares"), a="3",
             slide="How many squares from the dot to the line?"),
        dict(q="Circle the shape with 4 equal sides and 4 right angles." + choices(["rectangle", "square", "triangle"]), a="square",
             slide="4 equal sides and 4 right angles: which shape?"),
    ],
    intro=dict(
        vocab=[("mirror line", "the line of symmetry we reflect in"), ("reflect", "flip over the mirror line"), ("vertex", "a corner point of a shape")],
        svg=half(8, 6, [(4, 1), (2, 1), (2, 4), (4, 4)], ("v", 4), cell=40, done=True, write=False),
        rule="Count the squares from each vertex to the mirror line. Count the same number on the other side. Join the new vertices.",
        stem="The vertex is ___ squares from the mirror line, so the reflected vertex is ___ squares from the mirror line.",
    ),
    ido=[
        dict(prompt="Shade squares to make the pattern symmetrical.", svg=sq_pattern(8, 5, [(3, 1), (1, 2), (2, 3)], ("v", 4)), work="",
             a="(4, 1), (6, 2), (5, 3) counted from the left, top row 0: the same distance on the right of the line.",
             notes="The square next to the line has its partner next to the line. 3 squares away: 3 squares away on the other side. Flip, do not slide."),
        dict(prompt="Complete the shape. Name it.", svg=half(8, 6, [(4, 1), (2, 1), (2, 4), (4, 4)], ("v", 4)), work=fr("It is a {B}."), a="rectangle",
             notes="Each vertex is 2 squares left of the line, so its reflection is 2 squares right. Join them: 4 wide, 3 tall, a rectangle."),
        dict(prompt="Complete the shape. Name it.", svg=half(6, 6, [(2, 3), (3, 1), (4, 3)], ("h", 3)), work=fr("It is a {B}."), a="rhombus",
             notes="The top vertex is 2 squares above the line, so its reflection is 2 squares below. The other 2 vertices are on the line: they stay. A rhombus."),
    ],
    wedo=[
        dict(prompt="Shade squares to make the pattern symmetrical.", svg=sq_pattern(6, 6, [(1, 0), (2, 1), (4, 1), (3, 2)], ("h", 3)), work="",
             a="The mirror image below the line: rows 5, 4, 4 and 3 (4 more squares)."),
        dict(prompt="Complete the shape. Name it.", svg=half(8, 6, [(4, 1), (3, 1), (2, 4), (4, 4)], ("v", 4)), work=fr("It is a {B}."), a="trapezoid"),
        dict(prompt="Tiny says: “I reflected the pattern.” True or False? Explain.", svg=sq_pattern(8, 4, [(1, 1), (2, 1), (1, 2), (5, 1), (6, 1), (5, 2)], ("v", 4), write=False),
             work=TF + big("Tiny's pattern is ...") + choices(["flipped", "slid"]),
             a="False. Tiny slid the pattern: the square next to the line is not next to the line on the other side. slid"),
        dict(prompt="1. Complete the shape. 2. Write the distances.", svg=half(10, 6, [(5, 1), (3, 1), (2, 3), (3, 5), (5, 5)], ("v", 5), labels=["", "", "A", "", ""]),
             work=frs("A is {B} squares from the mirror line.", "Its reflection is {B} squares from the line."), a="3; 3 (the shape is a hexagon)"),
    ],
    youdo=[
        dict(stars=1, prompt="Shade squares to make the pattern symmetrical.", svg=sq_pattern(6, 4, [(2, 0), (1, 1), (0, 3)], ("v", 3)), work="",
             a="The mirror image on the right: 3 more squares."),
        dict(stars=1, prompt="Complete the shape. Name it.", svg=half(6, 4, [(3, 1), (1, 1), (1, 3), (3, 3)], ("v", 3)), work=fr("It is a {B}."), a="rectangle"),
        dict(stars=1, prompt="Complete the shape. Name it.", svg=half(8, 6, [(4, 1), (2, 5), (4, 5)], ("v", 4)), work=fr("It is a {B}."), a="triangle"),
        dict(stars=2, prompt="Shade squares to make the pattern symmetrical.", svg=sq_pattern(7, 6, [(0, 2), (1, 1), (2, 0), (3, 2), (5, 1)], ("h", 3)), work="",
             a="The mirror image below the line: 5 more squares."),
        dict(stars=2, prompt="Complete the shape. Circle its name.", svg=half(7, 6, [(1, 3), (2, 1), (5, 1), (6, 3)], ("h", 3)),
             work=mc(["pentagon", "hexagon", "octagon", "rhombus"]), a="b) hexagon"),
        dict(stars=2, wide=True, prompt="Circle all the patterns that are reflected correctly.",
             svg=sgrid([sq_pattern(6, 3, [(1, 0), (2, 1), (4, 0), (3, 1)], ("v", 3), cell=36, write=False),
                        sq_pattern(6, 3, [(1, 0), (2, 1), (4, 0), (5, 1)], ("v", 3), cell=36, write=False),
                        sq_pattern(6, 3, [(0, 2), (1, 1), (5, 2), (4, 1)], ("v", 3), cell=36, write=False)], per=3, gap=40),
             work=choices(["A", "B", "C"]), a="A and C (B is slid, not reflected)"),
        dict(stars=3, prompt="The mirror line is diagonal. Shade squares to make the pattern symmetrical.",
             svg=sq_pattern(6, 6, [(2, 0), (3, 1), (5, 1), (4, 3)], ("d",)), work="",
             a="Swap across the diagonal: (0, 2), (1, 3), (1, 5), (3, 4). Count squares across to the line, then the same down."),
        dict(stars=3, prompt="Ali says: “A vertex is 2 squares from the mirror line. Its reflection is 4 squares from the line.” True or False? Explain.",
             svg=None, work=TF + fr("The reflection is {B} squares from the line."), a="False. 2: the same distance on the other side."),
    ],
    exit=[
        dict(wide=True, prompt="Shade squares to make the pattern symmetrical.", svg=sq_pattern(8, 4, [(3, 0), (2, 1), (1, 2), (3, 3)], ("v", 4)), work="",
             a="The mirror image on the right: 4 more squares."),
        dict(wide=True, prompt="Complete the shape. Name it.", svg=half(8, 6, [(4, 1), (2, 1), (2, 5), (4, 5)], ("v", 4)), work=fr("It is a {B}."), a="square"),
    ],
)
L["student_intro"] = "In this lesson we will complete symmetric figures. We reflect each square and each vertex in the mirror line."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a paper square for box 2, a coordinate grid for box 3 and place value counters for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 4 · Step 8 · Complete a symmetric figure"
L["guide_url"] = "https://drive.google.com/file/d/1qBqP86Dw8zuGpRZMv7Dzu4SkM09WdGeu/view"
L["guide"] = guide(
    one="To complete a symmetric figure, reflect every square and vertex the same distance on the other side of the mirror line: “The vertex is ___ squares from the mirror line, so the reflected vertex is ___ squares from the mirror line.”",
    dnm="count straight to the line, then the same number on the other side. A reflection flips; it is never a copy slid across.",
    model="A square grid with a dashed red mirror line; reflect point by point, then join; check with a small mirror or tracing paper.",
    avoid="Measuring in cm; rotation or translation; diagonal mirror lines before vertical and horizontal ones are secure.",
    strands=["multiplication facts (fluency)", "lines of symmetry (last week)", "translation (last month)", "column addition (last term)"],
    checks=["Yes for the vertical line on a rectangle.", "Counts 3 squares from the dot to the line.", "Names a square."],
    gate="if students cannot count squares to the line, they cannot reflect. Put a mirror on the line of a printed half heart first.",
    vocab=[("mirror line", "the line we reflect in"), ("reflect", "flip over the line"), ("vertex", "a corner point")],
    words=["“How many squares from the mirror line?”", "“Count the same on the other side.”", "“Flip it, do not slide it.”",
           "“Reflect each vertex, then join them.”"],
    routine="Put a finger on a square or vertex, count to the line, count the same on the other side, mark it, check with a mirror.",
    route=["Recap: a line of symmetry (mirror check).", "Reflect single squares across a vertical line: count the distance.",
           "Then across a horizontal line.", "Right and wrong: a reflection versus a slid copy.", "Shapes: reflect each vertex, join, name the shape.",
           "Vertices on the line stay where they are.", "Only then a diagonal mirror line (★★★)."],
    ido_watch=["<b>Copies the pattern next to the line (slides it):</b> “Is the square next to the line still next to the line?”",
               "<b>Counts the line itself as a square:</b> “Count the squares, not the lines.”"],
    talk="Partner A points to a square and says “It is ___ squares from the line”; partner B points to where its partner goes and says the same number.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Count each square to the line. Are the partners the same distance?”",
                "<b>Moves the vertices on the line:</b> “A vertex on the mirror line stays.”"],
    stuck="Give a small mirror or tracing paper: trace the half, flip it over the line, and press to see the partner squares.",
    indep="Check every student's first ★ problem within 2 minutes. Mirrors and tracing paper on desks. Read each question aloud.",
    skip="Protect: reflect squares and vertices in vertical and horizontal lines; name the shape. Leave the diagonal ★★★ until the rest is secure.",
    exits=["4 more squares on the right, the same distances from the line.", "A square (4 by 4)."],
    show="Show Tiny's slid pattern beside a correct one. “Which one is a reflection? How do you know?” (The square next to the line stays next to the line.)",
    stems="“The vertex is ___ squares from the mirror line, so the reflected vertex is ___ squares from the mirror line.” “The shape is a ___.”",
    support="Square grid paper, small mirrors, tracing paper, colored counters for the squares, red pens for the mirror line.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: mirror line, reflect, vertex.",
                      point="A reflection is the same distance from the mirror line on both sides, so the 2 halves match when we fold.",
                      ell="Hold a mirror on the dashed line: “mirror line”. Flip a paper shape over the line: “reflect”. Point to a corner: “vertex”.",
                      student="“The vertex is 2 squares from the mirror line, so the reflected vertex is 2 squares from the mirror line.” Rehearse: choral, partner, on your own.",
                      tier2="Give a grid with the line marked and counters; place a counter 2 squares left, then its partner 2 squares right.",
                      watch="Students who slide the half across. Response: “Flip it. The part next to the line stays next to the line.”")

attach(L, {
    "prereq": [
        N("In this problem we check a line.", "Folding the rectangle on the vertical line makes halves that match.", ["Fold in your head.", "Do the halves match?", "Circle Yes."],
          "Frame: “The halves match, so it is a line of symmetry.”", "Fold a paper rectangle.", "Circling No. Response: “Fold it. Do the sides meet?”", tools=[S2("rectangle")]),
        N("In this problem we count to the line.", "From the dot to the line is 3 squares.", ["Put a finger on the dot.", "Count each square to the line: 3."],
          "Frame: “The dot is 3 squares from the line.”", "Touch and count each square.", "Writing 4. Response: “Stop at the line.”", tools=[GR]),
        N("In this problem we name a shape.", "4 equal sides and 4 right angles make a square.", ["Read the clues.", "Circle square."], "Frame: “It is a square.”",
          "Show a square and a rectangle card.", "Circling rectangle. Response: “Are all 4 sides equal?”", tools=[S2("square", "rectangle")]),
    ],
    "ido": [
        N("In this problem we reflect squares.", "Each square's partner is the same number of squares from the line on the other side.",
          ["Pick a square.", "Count squares to the line.", "Count the same on the other side.", "Shade it."],
          "Frame: “It is 1 square from the line, so its partner is 1 square from the line.”", "Put a mirror on the line.",
          "Sliding the pattern across. Response: “Is the square next to the line still next to the line?”", say="“Flip it, do not slide it.”", tools=[GR]),
        N("In this problem we reflect vertices.", "Each vertex is 2 squares left of the line, so its reflection is 2 squares right; join them for a rectangle.",
          ["Count each vertex to the line.", "Mark the same on the other side.", "Join the vertices.", "Name it."],
          "Frame: “The vertex is 2 squares from the mirror line.”", "Mark each new vertex with a dot first.", "Joining to the wrong dot. Response: “Join in order, around the shape.”",
          student="“It is a rectangle.”", tools=[GR]),
        N("In this problem the line is horizontal.", "The top vertex is 2 squares above, so its reflection is 2 below. Vertices on the line stay: a rhombus.",
          ["Count the top vertex to the line: 2.", "Mark 2 below.", "Join.", "Name it."], "Frame: “The vertex on the line stays.”",
          "Use tracing paper: trace and flip down.", "Moving the vertices on the line. Response: “They are 0 squares away: they stay.”", tools=[S2("rhombus")]),
    ],
    "wedo": [
        N("In this problem the line is horizontal.", "Count down to the line, then the same down below it.", ["Pick a square.", "Count rows to the line.", "Count the same below.", "Shade."],
          "Frame: “It is 3 rows above, so its partner is 3 rows below.”", "Put a mirror on the line.", "Shading above the line. Response: “The partner is on the other side.”",
          tools=[GR]),
        N("In this problem we reflect a trapezoid.", "Reflect each vertex: 1 and 2 squares from the line become 1 and 2 squares on the other side.",
          ["Count each vertex to the line.", "Mark the same on the other side.", "Join.", "Name it."], "Frame: “The shape is a trapezoid.”",
          "Mark dots before joining.", "Drawing the top too long. Response: “The top vertex is 1 square from the line.”", tools=[S2("trapezoid")]),
        N("In this problem we check Tiny.", "Tiny slid the pattern: the square next to the line ended up 1 square away from the line. Not a reflection.",
          ["Count each blue square to the line.", "Count its partner to the line.", "Are they the same?", "Circle False."],
          "Frame: “It is false because Tiny slid the pattern.”", "Put a mirror on the line and compare.", "Circling True. Response: “Count to the line on both sides.”",
          tools=[GR]),
        N("In this problem we use the stem.", "A is 3 squares from the mirror line, so its reflection is 3 squares on the other side: a hexagon.",
          ["Count A to the line: 3.", "Mark 3 on the other side.", "Do the other vertices.", "Join."],
          "Frame: “A is 3 squares from the mirror line, so the reflected vertex is 3 squares from the mirror line.”", "Count with a finger, square by square.",
          "Writing 6 (the whole width). Response: “Stop at the line.”", tools=[GR]),
    ],
    "youdo": [
        N("In this problem we reflect squares.", "Each square's partner is the same distance on the other side.", ["1. Count to the line.", "2. Count the same on the other side.", "3. Shade."],
          "Frame: “It is 1 square from the line, so its partner is 1 square from the line.”", "Use a mirror.", "Sliding. Response: “Next to the line stays next to the line.”",
          tell="“Count from the line each time.”", tools=[GR]),
        N("In this problem we reflect a rectangle.", "Each vertex is 2 squares left, so 2 squares right.", ["1. Count each vertex to the line.", "2. Mark the same on the other side.", "3. Join and name."],
          "Frame: “The vertex is 2 squares from the mirror line.”", "Mark dots first.", "Circling square. Response: “Are all the sides equal?”", tell="“Dots first, then join.”",
          tools=[S2("rectangle")]),
        N("In this problem we reflect a triangle.", "The top vertex is on the line: it stays. The bottom vertex is 2 left, so 2 right.",
          ["1. Find the vertex on the line.", "2. Reflect the other vertex.", "3. Join and name."], "Frame: “The shape is a triangle.”", "Use tracing paper.",
          "Moving the top vertex. Response: “It is on the line: it stays.”", tell="“A vertex on the line stays.”", tools=[S2("triangle")]),
        N("In this problem the line is horizontal.", "Count up to the line, then the same down.", ["1. Count rows to the line.", "2. Count the same below.", "3. Shade."],
          "Frame: “It is 2 rows above, so its partner is 2 rows below.”", "Use a mirror.", "Shading the same rows. Response: “Count from the line.”",
          tell="“Rows above the line match rows below.”", tools=[GR]),
        N("In this problem we choose the name.", "Reflect the 2 top vertices down: 6 vertices, a hexagon.", ["1. Reflect each vertex.", "2. Join.", "3. Count the vertices: 6."],
          "Frame: “It has 6 vertices, so it is a hexagon.”", "Count the vertices with a finger.", "Circling pentagon. Response: “Count the vertices again.”",
          tell="“Count the vertices to name it.”", tools=[S2("hexagon")]),
        N("In this problem we circle all that apply.", "A and C are reflected: each partner is the same distance from the line. B is slid.",
          ["1. Check each square and its partner.", "2. Same distance? Circle it."], "Frame: “A is reflected correctly.”", "Put a mirror on each line.",
          "Circling B. Response: “Is the square next to the line still next to the line?”", tell="“There may be more than one.”", tools=[GR]),
        N("In this problem the line is diagonal.", "Count across to the line, then the same down on the other side.",
          ["1. Pick a square.", "2. Count across to the line.", "3. Count the same down past the line.", "4. Shade."],
          "Frame: “It is 2 squares from the line, so its partner is 2 squares from the line.”", "Turn the page so the line looks vertical.", "Reflecting across, not over the line. Response: “Turn the page.”",
          tell="“Turn the page to help.”", reveals="Reflects in a diagonal line. Skip if overloaded.", tools=[GR]),
        N("In this problem we check Ali.", "A reflection is the same distance from the line: 2 squares, not 4.", ["1. Draw a line and a dot 2 squares away.", "2. Count 2 on the other side.", "3. Circle False."],
          "Frame: “It is false because the reflection is 2 squares from the line.”", "Draw it on grid paper.", "Agreeing with 4. Response: “4 is the distance from the vertex to its partner.”",
          tell="“Draw it to check.”", reveals="Knows the distance rule. Skip if overloaded.", tools=[GR]),
    ],
    "exit": [
        N("In this problem we reflect squares.", "4 more squares, each the same distance from the line.", ["Count to the line."], "Read the question aloud.",
          "Read aloud; no prompting.", "Sliding the pattern. Note it.", reveals="Reflects squares in a vertical line."),
        N("In this problem we complete a shape.", "Each vertex 2 left becomes 2 right: a 4 by 4 square.", ["Reflect, join, name."], "Read the question aloud.", "Read aloud.",
          "Naming it a rectangle. Note it.", reveals="Reflects vertices and names the shape."),
    ],
})
