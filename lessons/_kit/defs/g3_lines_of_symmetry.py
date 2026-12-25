"""Grade 3 · Lines of symmetry.
Sources: WRM Y4 Summer Block 4 (Shape) Step 7 teaching slides, worksheet, answers, true / false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). A line of symmetry is a fold line: the 2 halves match exactly, each half is a
mirror image (reflection) of the other. Lines can be vertical, horizontal or diagonal; a shape can have 0, 1 or more
than 1 line (rectangle 2, square 4, circle many); a regular polygon has as many lines as sides. Check with a fold or a
mirror, and look at the whole shape. CCSS 3.G.A.1, 4.G.A.3 (G4 Geometry test Q9 and Q10 types: circle the shapes that
have a line of symmetry; draw a line of symmetry on each shape). Test formats: 4-option multiple choice, "circle all
that apply", Yes / No, True / False with "Explain". Simplified for Grade 3 (SPED / ELL). Pictures are our own.
Year build yb59. The site lists this title in G3 W28 (also W29)."""
from defs._yb59 import N, attach, finish_warm, guide, gd, big, fr, choices, TF, wq, Wm, calc, mc
from defs._yb56 import sshape, shapes_row, symgrid, lines3, labeled
from defs._yb59_geo import pshape, LSHAPE, LSHAPE_LINE, RED, sgrid
SR = lambda kinds, write=False, s=70: sgrid([sshape(k, s=s) for k in kinds], per=len(kinds), gap=24, write=write)

YN = choices(["Yes", "No"])
# names the 2D shapes tool (player/tools3d.js shape2) knows, for this lesson's pictures: the sheet's "triangle" is isosceles
# (1 line), "scalene" is an irregular triangle; the tool has no heart, so the heart check uses a kite (1 vertical line too)
T2 = {"heart": "kite", "triangle": "isosceles triangle", "scalene": {"name": "triangle", "regular": False}}
S2 = lambda *names: {"k": "shapes2d", "shapes": [T2.get(n, n) for n in names], "show": ["symmetry"]}
GR = {"k": "grid", "cols": 8, "rows": 6}
V = f'<div class="vis">{{}}</div>'

WARM4 = [
    calc("8 × 4 =", "32", "Multiplication facts", "fluency"),
    Wm(big("Translate (2, 3) 3 squares right.") + big("New point: ( {B} , {B} )"), "(5, 3)", "(2, 3) moves 3 right: new point?", "Translation", "last week"),
    Wm(big("Write QR 2 and 5 dh in dirhams.") + big("{B} dh"), "205", "QR 2 and 5 dh = ___ dh", "Money", "last month"),
    calc("503 − 268 =", "235", "Column subtraction", "last term"),
]

L = dict(
    id="G3_Lines_of_symmetry", warm_h=30, check_h=46,
    tools=["shapes2d", "grid", "dots"],
    grade="Grade 3",
    title="Lines of symmetry",
    ican="I can find and draw lines of symmetry, including diagonal lines.",
    ccss="3.G.A.1, 4.G.A.3",
    wrm="WRM Year 4 · Summer Block 4 · Step 7",
    prereq=[
        dict(q="Is the dashed line a line of symmetry? Circle Yes or No." + V.format(sshape("heart", s=80, lines="all")) + YN, a="Yes",
             slide="Is the dashed line a line of symmetry?"),
        dict(q="Circle the diagonal line." + V.format(lines3()) + choices(["A", "B", "C"]), a="C", slide="Which line is diagonal: A, B or C?"),
        dict(q="Write the number of sides on a pentagon." + big("{B} sides"), a="5", slide="How many sides does a pentagon have?"),
    ],
    intro=dict(
        vocab=[("line of symmetry", "a fold line: the 2 halves match"), ("reflection", "a mirror image"),
               ("diagonal", "a slanted line, corner to corner")],
        svg=labeled([sshape("rectangle", s=80, lines="all"), pshape(LSHAPE, s=80, lines=[LSHAPE_LINE])], gap=60),
        rule="Fold on the line. If the 2 halves match, it is a line of symmetry. Lines can be vertical, horizontal or diagonal.",
        stem="This shape has ___ lines of symmetry because both halves match when folded.",
    ),
    ido=[
        dict(prompt="Is the dashed line a line of symmetry? Circle Yes or No.", svg=sshape("rectangle", s=110, extra=[((-1.15, -.7), (1.15, .7), RED)]),
             work=YN, a="No", notes="Fold a paper rectangle corner to corner: the corners do not meet. 2 equal parts, but they do not match. No."),
        dict(prompt="Is the dashed line a line of symmetry? Circle Yes or No.", svg=pshape(LSHAPE, s=105, lines=[LSHAPE_LINE]), work=YN, a="Yes",
             notes="Fold on the slanted line: the 2 arms land on top of each other. Yes. A line of symmetry can be diagonal."),
        dict(prompt="Draw all the lines of symmetry on the square. Write how many.", svg=sshape("square", s=105, write=True), work=fr("{B} lines"), a="4",
             notes="Vertical, horizontal, and 2 diagonals: fold each way and the halves match. 4 lines."),
    ],
    wedo=[
        dict(wide=True, prompt="Circle the shapes that have a line of symmetry.", svg=SR(["triangle", "right triangle", "pentagon", "parallelogram", "circle"]),
             work=choices(["A", "B", "C", "D", "E"]), a="A, C and E"),
        dict(wide=True, prompt="Draw a line of symmetry on each shape.", svg=SR(["kite", "trapezoid", "house", "hexagon"], write=True), work="",
             a="A: vertical. B: vertical. C: vertical. D: any of its 6 lines."),
        dict(prompt="A regular triangle has 3 lines. A regular pentagon has 5 lines. How many lines does a regular hexagon have?",
             svg=labeled([sshape("equilateral", s=60, lines="all"), sshape("pentagon", s=60, lines="all"), sshape("hexagon", s=60)], gap=30),
             work=fr("{B} lines"), a="6. A regular polygon has as many lines as sides."),
        dict(prompt="Lulwa says: “A circle has 2 lines of symmetry.” True or False? Explain.", svg=sshape("circle", s=95, lines="all"),
             work=TF + fr("A circle has {B} lines."), a="False. Any line through the center works: many (infinite) lines."),
    ],
    youdo=[
        dict(stars=1, prompt="Draw the line of symmetry.", svg=sshape("triangle", s=105, write=True), work="", a="1 vertical line from the top vertex."),
        dict(stars=1, prompt="Is the dashed line a line of symmetry? Circle Yes or No.", svg=sshape("square", s=100, lines=[2]), work=YN, a="Yes (a diagonal line)"),
        dict(stars=1, prompt="How many lines of symmetry does a rectangle have? Circle one.", svg=sshape("rectangle", s=100), work=mc(["0", "1", "2", "4"]),
             a="c) 2"),
        dict(stars=2, prompt="Draw all the lines of symmetry. Write how many.", svg=sshape("equilateral", s=105, write=True), work=fr("{B} lines"), a="3"),
        dict(stars=2, prompt="Shade squares to make the pattern symmetrical.", svg=symgrid(8, 6, [(1, 1), (2, 1), (3, 1), (3, 2), (3, 3), (2, 4)], ("v", 4), cell=44),
             work="", a="The mirror image on the right: each square has a partner the same number of squares from the line (12 squares shaded)."),
        dict(stars=2, wide=True, prompt="Circle all the shapes with more than 1 line of symmetry.",
             svg=SR(["rectangle", "kite", "square", "arrow", "octagon"]), work=choices(["A", "B", "C", "D", "E"]), a="A, C and E"),
        dict(stars=3, prompt="Ali says: “This shape has no lines of symmetry. No line is vertical or horizontal.” Explain why Ali is wrong.",
             svg=pshape(LSHAPE, s=100, write=True), work=fr("It has 1 {B} line of symmetry."), a="diagonal"),
        dict(stars=3, prompt="A regular octagon has 8 sides. Draw its lines of symmetry. Write how many.", svg=sshape("octagon", s=100, write=True),
             work=fr("{B} lines"), a="8"),
    ],
    exit=[
        dict(wide=True, prompt="Circle the shapes that have a line of symmetry.", svg=SR(["rectangle", "scalene", "kite", "parallelogram"]),
             work=choices(["A", "B", "C", "D"]), a="A and C"),
        dict(wide=True, prompt="Draw a line of symmetry on each shape.", svg=SR(["circle", "trapezoid", "rhombus", "square"], write=True), work="",
             a="A: any line through the center. B: vertical. C: vertical or horizontal. D: any of 4 lines."),
    ],
)
L["student_intro"] = "In this lesson we will find lines of symmetry. We will fold and check that the 2 halves match."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a coordinate grid for box 2, coins for box 3 and base ten blocks for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 4 · Step 7 · Lines of symmetry"
L["guide_url"] = "https://drive.google.com/file/d/1cR2NFL0VZeExJNZDbYxyW5QyZCHLx_Q_/view"
L["guide"] = guide(
    one="A line of symmetry is a fold line where both halves match exactly (a mirror image); it can be vertical, horizontal or diagonal, and a shape can have 0, 1 or more lines: “This shape has ___ lines of symmetry because both halves match when folded.”",
    dnm="look for diagonal lines too, not only vertical and horizontal. 2 equal parts are not enough: the halves must match when folded.",
    model="Paper shapes to fold and a small mirror on the line; shaded squares on a grid with a dashed line.",
    avoid="Completing a symmetric figure (next step); rotational symmetry; calling any line that cuts a shape in half a line of symmetry (a rectangle's diagonal).",
    strands=["multiplication facts (fluency)", "translation (last week)", "money in dirhams (last month)", "column subtraction (last term)"],
    checks=["Says Yes for the line on the heart.", "Names the diagonal line.", "A pentagon has 5 sides."],
    gate="if students think symmetry is only vertical or horizontal, fold a paper square 4 ways first (a diagonal fold still matches).",
    vocab=[("line of symmetry", "a fold line: the 2 halves match"), ("reflection", "a mirror image"), ("diagonal", "a slanted line")],
    words=["“Fold it on the line. Do the halves match?”", "“Is it vertical, horizontal or diagonal?”", "“Is there another line? Keep looking.”",
           "“Look at the whole shape.”"],
    routine="Trace the line with a finger, name it (vertical, horizontal, diagonal), fold or use a mirror, say “match” or “no match”, count the lines.",
    route=["Reflections: a mirror image is flipped, not just copied.", "Fold a square: the halves match, so it is a line of symmetry.",
           "A non-example: the diagonal of a rectangle (no match).", "Diagonal lines are real lines of symmetry (the L shape, the square).",
           "Draw and check single lines on shapes.", "Count lines: rectangle 2, square 4, circle many.", "Regular polygons: as many lines as sides."],
    ido_watch=["<b>Says Yes for the rectangle's diagonal:</b> “Fold it corner to corner. Do the corners meet?”",
               "<b>Says No for the L shape:</b> “Lines can be slanted. Fold on the dashed line.”"],
    talk="Partner A traces a line and names it (vertical, horizontal, diagonal); partner B folds or holds a mirror and says “match” or “no match”.",
    wedo_watch=["<b>Circles the right triangle:</b> “Fold it every way. Do the halves ever match?”",
                "<b>Agrees with Lulwa:</b> “Turn the circle. Does every line through the center work?”"],
    stuck="Give the paper shape to fold, or a small mirror on the line. Ask: “Does the mirror show the whole shape?”",
    indep="Check every student's first ★ problem within 2 minutes. Paper shapes and mirrors on desks. Read each question aloud.",
    skip="Protect: the fold test, vertical, horizontal and diagonal lines, more than one line. Leave the ★★★ octagon until the rest is secure.",
    exits=["A and C (rectangle and kite).", "A line through the center of the circle, a vertical line on the trapezoid, a line on the rhombus and the square."],
    show="“Is the diagonal of a rectangle a line of symmetry?” Fold a paper rectangle corner to corner to prove: no.",
    stems="“This shape has ___ lines of symmetry.” “When I fold, the 2 halves match.” “The line is diagonal.”",
    support="Paper shapes to fold, small mirrors, tracing paper, square grid paper.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: line of symmetry, reflection, diagonal.",
                      point="A line of symmetry is a fold line: the 2 halves land exactly on top of each other, so each half is a reflection of the other.",
                      ell="Fold a paper heart: “line of symmetry”. Hold a mirror on the fold: “reflection”. Trace a slanted line in the air: “diagonal”.",
                      student="“This shape has 2 lines of symmetry because both halves match when folded.” Rehearse: choral, partner, on your own.",
                      tier2="Fold a paper square 4 ways; students sort each fold into match / no match.",
                      watch="Students who only look for vertical lines. Response: “Is there another line? Try across. Try corner to corner.”")

attach(L, {
    "prereq": [
        N("In this problem we check a line.", "Folding the heart on the line makes 2 halves that match.", ["Fold in your head on the line.", "Do the halves match?", "Circle Yes."],
          "Frame: “The halves match, so it is a line of symmetry.”", "Fold a paper heart.", "Circling No. Response: “Fold it. Do the sides meet?”", tools=[S2("heart")]),
        N("In this problem we name a line.", "Diagonal is slanted, not straight up and not straight across.", ["Trace each line in the air.", "Slanted: C.", "Circle C."],
          "Frame: “C is diagonal.”", "Trace with an arm: up, across, slanted.", "Circling B. Response: “B is straight up: vertical.”"),
        N("In this problem we count sides.", "A pentagon has 5 sides.", ["Think of a pentagon.", "Count the sides: 5."], "Frame: “A pentagon has 5 sides.”",
          "Draw a pentagon and count the sides.", "Writing 6. Response: “6 sides is a hexagon.”", tools=[S2("pentagon")]),
    ],
    "ido": [
        N("In this problem we check a diagonal line.", "Fold a rectangle corner to corner: 2 equal parts, but they do not match. Not a line of symmetry.",
          ["Fold on the dashed line.", "Look at the corners.", "They do not meet: No."], "Frame: “The halves do not match, so it is not a line of symmetry.”",
          "Fold a paper rectangle corner to corner.", "Circling Yes. Response: “Equal parts is not enough. Do they match?”",
          say="“Fold it on the line. Do the halves match?”", tools=[S2("rectangle")]),
        N("In this problem the line is diagonal.", "Fold on the slanted line: the 2 arms land on top of each other, so it is a line of symmetry.",
          ["Trace the slanted line.", "Fold on it.", "The arms match: Yes."], "Frame: “The line is diagonal. The halves match.”",
          "Fold a paper L shape with equal arms.", "Circling No because it is slanted. Response: “Lines can be diagonal.”"),
        N("In this problem we find all the lines.", "A square folds 4 ways: vertical, horizontal and 2 diagonals.", ["Fold up and down.", "Fold across.", "Fold corner to corner, both ways.", "Count: 4."],
          "Frame: “A square has 4 lines of symmetry.”", "Fold a paper square 4 times.", "Stopping at 2. Response: “Try corner to corner.”",
          student="“A square has 4 lines of symmetry.”", tools=[S2("square")]),
    ],
    "wedo": [
        N("In this problem we circle all that apply.", "The triangle, the pentagon and the circle each fold into matching halves.",
          ["Look at each shape.", "Try a fold in your head.", "Circle every shape that matches."], "Frame: “A has a line of symmetry.”",
          "Give paper shapes to fold.", "Circling the parallelogram. Response: “Fold it. The corners do not meet.”", tools=[S2("triangle", "pentagon", "circle")]),
        N("In this problem we draw lines.", "Each shape has a line where the halves match: the kite, the trapezoid and the house are vertical.",
          ["Find the middle of the shape.", "Draw a dashed line.", "Check with a fold or mirror."], "Frame: “The line on the kite is vertical.”",
          "Use a ruler and a small mirror.", "A line on the kite that is horizontal. Response: “Fold it across. Do the halves match?”", tools=[S2("kite", "trapezoid", "hexagon")]),
        N("In this problem we find a pattern.", "A regular polygon has as many lines as sides: 3 sides 3 lines, 5 sides 5 lines, so 6 sides 6 lines.",
          ["Count the sides of each shape.", "Count the lines.", "What do you notice?"], "Frame: “A regular polygon with 6 sides has 6 lines.”",
          "Count sides and lines on each picture with a finger.", "Writing 3. Response: “Count the sides of the hexagon.”", tools=[S2("equilateral", "pentagon", "hexagon")]),
        N("In this problem we check Lulwa.", "Any line through the center of a circle is a line of symmetry, so a circle has many lines.",
          ["Turn a paper circle.", "Fold through the center many ways.", "Circle False."], "Frame: “It is false because a circle has many lines.”",
          "Fold a paper circle 3 ways.", "Circling True. Response: “Fold it a new way. Does it still match?”", tools=[S2("circle")]),
    ],
    "youdo": [
        N("In this problem we draw a line.", "The triangle folds from the top vertex straight down.", ["1. Find the top vertex.", "2. Draw straight down.", "3. Check with a fold."],
          "Frame: “The line is vertical.”", "Fold a paper triangle.", "Drawing a slanted line. Response: “Fold on it. Do the halves match?”",
          tell="“Fold in your head to check.”", tools=[S2("triangle")]),
        N("In this problem we check a diagonal line.", "A square folds corner to corner: the halves match. Yes.", ["1. Trace the line.", "2. Fold in your head.", "3. Circle Yes or No."],
          "Frame: “It is a diagonal line of symmetry.”", "Fold a paper square corner to corner.", "Circling No because it is slanted. Response: “Lines can be diagonal.”",
          tell="“Slanted lines can be lines of symmetry.”", tools=[S2("square")]),
        N("In this problem we choose the number.", "A rectangle folds 2 ways: vertical and horizontal. Not corner to corner.",
          ["1. Fold up and down.", "2. Fold across.", "3. Circle 2."], "Frame: “A rectangle has 2 lines.”", "Fold a paper rectangle.",
          "Circling 4. Response: “Fold it corner to corner. Do the halves match?”", tell="“Read all 4 answers first.”", tools=[S2("rectangle")]),
        N("In this problem we find all the lines.", "A regular triangle has 3 lines: from each vertex to the middle of the opposite side.",
          ["1. Draw from one vertex.", "2. Do the other 2 vertices.", "3. Count: 3."], "Frame: “It has 3 lines of symmetry.”", "Fold a paper triangle 3 ways.",
          "Stopping at 1. Response: “Is there another line?”", tell="“Keep looking after the first line.”", tools=[S2("equilateral")]),
        N("In this problem we shade squares.", "Each square needs a partner the same number of squares from the line on the other side.",
          ["1. Pick a shaded square.", "2. Count squares to the line.", "3. Count the same on the other side and shade."],
          "Frame: “It is 1 square from the line, so its partner is 1 square from the line.”", "Use a small mirror on the line.",
          "Copying the pattern (sliding it). Response: “Count from the line.”", tell="“Count from the line each time.”", tools=[GR]),
        N("In this problem we circle all that apply.", "The rectangle has 2 lines, the square 4 and the octagon 8. The kite and the arrow have 1.",
          ["1. Count the lines on each shape.", "2. More than 1? Circle it."], "Frame: “The square has more than 1 line.”", "Fold paper shapes.",
          "Circling the kite. Response: “How many lines does it have?”", tell="“More than 1 means 2 or more.”", tools=[S2("rectangle", "kite", "square", "octagon")]),
        N("In this problem we explain.", "The line of symmetry is diagonal: fold corner to corner and the arms match.",
          ["1. Try a vertical fold: no.", "2. Try a diagonal fold: yes.", "3. Write diagonal."], "Frame: “Ali is wrong because it has a diagonal line.”",
          "Cut out the L shape and fold it.", "Agreeing with Ali. Response: “Did you try a slanted fold?”", tell="“Try every way to fold.”",
          reveals="Knows lines can be diagonal. Skip if overloaded."),
        N("In this problem we use the pattern.", "A regular octagon has 8 sides, so 8 lines of symmetry.", ["1. Draw corner to corner lines.", "2. Draw side to side lines.", "3. Count: 8."],
          "Frame: “8 sides, so 8 lines.”", "Count the sides first.", "Stopping at 4. Response: “Try the middle of each side too.”", tell="“Count the sides first.”",
          reveals="Links regular polygons and lines. Skip if overloaded.", tools=[S2("octagon")]),
    ],
    "exit": [
        N("In this problem we circle all that apply.", "The rectangle and the kite have lines of symmetry.", ["Fold each in your head."], "Read the question aloud.",
          "Read aloud; no prompting.", "Circling the parallelogram. Note it.", reveals="Spots shapes with a line of symmetry."),
        N("In this problem we draw lines.", "One line on each shape.", ["Draw, then check with a fold."], "Read the question aloud.", "Read aloud.",
          "A rectangle diagonal style line on the rhombus. Note it.", reveals="Draws a line of symmetry on each shape."),
    ],
})

# ---------- 27 Nov gap fix: warm-up box notes, a support card and tools on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wsub, SH, GRID, MON, PV  # noqa: E402

SY = lambda *n: SH(*[T2.get(x, x) for x in n], show=("symmetry",))
MIRROR = "Stand a small mirror on the line. The shape in the mirror must match the half behind it."


def fold(shape, ans, tools, extra=None):
    """support card: test a line of symmetry by folding a paper cut-out."""
    return S([f"Cut out the {shape} in paper.", "Fold it on the line. Do the 2 halves match exactly?", ans],
             ["Trace the shape. Draw the line.", MIRROR], "“A line of symmetry folds the shape into 2 matching halves.”", tools, extra)


done(L, warm=[
    wmul(8, 4),
    W("In this box we move (2, 3) 3 squares right.", ["Put a finger on (2, 3).", "Move right 3 squares: the first number goes up by 3.", "(5, 3)."],
      "Right or left changes the first number. Up or down changes the second.", "Frame: “The new point is (___, ___).”", "Move a counter on a coordinate grid.",
      "Writing (2, 6). Response: “Right changes the across number.”", [{"k": "coordgrid", "xmax": 8, "ymax": 6, "points": [[2, 3, "A"]]}],
      S(["Put a counter on (2, 3) on a big grid.", "Slide it right 3 squares, counting: (5, 3)."], ["Draw an arrow 3 squares right.", "Only the first number changes: 2 + 3 = 5."], "“Right adds to the first number.”",
        [{"k": "coordgrid", "xmax": 8, "ymax": 6, "points": [[2, 3, "A"], [5, 3, "B"]]}])),
    W("In this box we change QR 2 and 5 dh to dirhams.", ["QR 2 is 200 dh.", "Add the 5 dh in the ones.", "205 dh."],
      "Riyals are hundreds of dirhams. 5 dh goes in the ones: 205, not 250.", "Frame: “QR 2 and 5 dh is ___ dh.”", "Show 2 play QR 1 notes and a 5 dh coin.",
      "Writing 25 or 250. Response: “5 dirhams is 5 ones. Where does the 5 go?”", [MON([1, 1], [5]), PV(205, ["H", "T", "O"])],
      S(["Lay 2 QR 1 notes and a 5 dh coin.", "Count: 100, 200, then 5 more: 205."], ["Draw an H T O chart: 2, 0, 5.", "0 tens: write 0."], "“5 dirhams is 5 ones.”", [PV(205, ["H", "T", "O"])])),
    wsub(503, 268),
], sup={
    "prereq": [
        fold("heart", "Yes: the halves match.", [SY("heart")]),
        S(["Hold 3 straws: one up and down, one across, one on a slant.", "The slanted straw is diagonal."], ["Draw a vertical line, a horizontal line and a slanted line.", "Label the slanted one diagonal."], "“Diagonal lines slant from corner to corner.”", [GRID(4, 4)]),
        S(["Make a pentagon with 5 straws.", "Count the straws: 5."], ["Draw a pentagon. Check off each side.", "5 tick marks."], "“A pentagon has 5 sides.”", [SH("pentagon")]),
    ],
    "ido": [
        fold("rectangle", "Fold on the diagonal: the halves do not match. No.", [SY("rectangle")]),
        fold("L shape", "Yes: the halves match.", [GRID(6, 6)]),
        fold("square", "Fold it 4 ways: up and down, across, and on both diagonals. 4 lines.", [SY("square")]),
    ],
    "wedo": [
        S(["Cut out each shape. Try to fold each one into matching halves.", "A, C and E fold into matching halves."], ["Trace each shape.", MIRROR], "“Find a fold that matches.”", [SY("triangle", "right triangle", "pentagon", "parallelogram", "circle")]),
        S(["Cut out each shape. Fold to find a line on each.", "Draw the line on the fold."], ["Trace each shape.", MIRROR], "“Draw the line where the fold is.”", [SY("kite", "trapezoid", "hexagon")]),
        S(["Cut out a regular triangle, pentagon and hexagon. Fold each every way that works.", "Count the folds: 3, 5, 6."], ["Draw each shape. Draw a line from each vertex through the center.", "Lines = sides."], "“A regular shape has as many lines as sides.”", [SY("equilateral", "pentagon", "hexagon")]),
        S(["Cut out a paper circle. Fold it in half many different ways.", "Every fold through the center works."], ["Draw a circle. Draw lines through the center.", "Every one is a line of symmetry."], "“A circle has lines in every direction.”", [SY("circle")]),
    ],
    "youdo": [
        fold("triangle", "Fold from the top vertex down the middle: 1 line.", [SY("triangle")]),
        fold("square", "Fold on the diagonal: the halves match. Yes.", [SY("square")]),
        fold("rectangle", "Up and down and across work. The diagonals do not. 2 lines.", [SY("rectangle")]),
        fold("regular triangle", "Fold from each vertex to the middle of the opposite side: 3 lines.", [SY("equilateral")]),
        S(["Fold squared paper on the line. Shade a square.", "Its partner is the same number of squares from the line, on the other side.", "Do this for every shaded square."],
          ["Count squares from the line for each shaded square.", "Shade the same count on the other side."], "“Same distance from the line, other side.”", [GRID(8, 6)]),
        S(["Cut out each shape. Fold every way that works.", "Count the folds for each: more than 1?"], ["Trace each shape and draw its lines.", MIRROR], "“Count every line.”", [SY("rectangle", "kite", "square", "octagon")]),
        S(["Cut out the shape. Fold it on a diagonal.", "The halves match: the line of symmetry is diagonal."], ["Trace the shape. Draw the diagonal line.", MIRROR], "“A line of symmetry can be diagonal.”", [GRID(6, 6)]),
        fold("regular octagon", "Fold from each vertex across, and from the middle of each side across: 8 lines.", [SY("octagon")]),
    ],
    "exit": [
        S(["Cut out each shape. Try to fold each into matching halves.", "A and C fold into matching halves."], ["Trace each shape.", MIRROR], "“Find a fold that matches.”", [SY("rectangle", "scalene", "kite", "parallelogram")]),
        S(["Cut out each shape. Fold to find a line on each.", "Draw the line on the fold."], ["Trace each shape.", MIRROR], "“Draw the line where the fold is.”", [SY("circle", "trapezoid", "rhombus", "square")]),
    ],
})

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Lines of symmetry are Grade 4 (4.G.A.3)."
