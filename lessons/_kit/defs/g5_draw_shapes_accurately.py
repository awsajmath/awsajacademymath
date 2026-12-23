"""Grade 5 · Draw shapes accurately.
Sources: WRM Y6 Summer Block 1 (Shape) Step 10 teaching slides and its Guide D teaching guide (Curriculum Hub).
Draw 2D shapes from given facts: squared paper for right angles (rectangles, right triangles); a ruler and a
protractor for lengths and angles. Read the shape first (what do I know?), draw one side first with a ruler (0 at the
end), put the protractor's center on the vertex and 0 on the line, mark the angle, repeat at the other end, join,
label and check (the 3rd angle = 180 − the 2 angles). Test formats: 3-option multiple choice, True / False, "Explain
why", multi-step problems with their own working grid. Pictures are our own. Year build yb60."""
from defs._yb60 import (N, attach, finish_warm, guide, gd, big, fr, frs, choices, TF, wq, Wm, calc, mc, tri, space, sqgrid, protractor)
from defs._yb48 import ruler_mm
from defs._yb60 import fig
import math

PR = lambda d: {"k": "protractor", "deg": d, "protractor": True}
RU = lambda n: {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": n}
SQ = None
DRAW = None
DB = '<div class="drawbox"></div>'
GP = '<div class="gridpad" style="--gc:9;--gr:6;--grs:6;--sqx:8mm"></div>'


# picture fixes (G5): the "draw on the squares" problems show the squared paper on the slide and the sheet (the slide
# was empty white), and the "draw a 7 cm line" problem shows the ruler.


def sketch(A, B, base, fs=46):
    if A < 33 or B > 62:                 # the real angles (tri() keeps every base angle between 33° and 62°)
        a, b = math.radians(A), math.radians(B)
        ls = 320 * math.sin(b) / math.sin(a + b)
        return fig([(0, 0), (320, 0), (ls * math.cos(a), -ls * math.sin(a))], angs={0: f"{A}°", 1: f"{B}°"},
                   sides={0: f"{base} cm"}, fs=fs, ar=36, afs=40, afit=True)
    return tri(A, B, labels=(f"{A}°", f"{B}°", ""), sides={0: f"{base} cm"}, fs=fs)


WARM4 = [
    calc("9 × 6 =", "54", "Multiply", "fluency"),
    Wm(wq("A rectangle is 8 cm by 5 cm. Find its perimeter.", None, "{B} cm"), "26", "Find the perimeter of a rectangle 8 cm by 5 cm.", "Perimeter", "last month"),
    Wm(wq("Round 6,482 to the nearest 100.", None, "{B}"), "6,500", "Round 6,482 to the nearest 100.", "Rounding", "last term"),
    Wm(wq("Find 2/5 of 30.", None, "{B}"), "12", "Find 2 fifths of 30.", "Fractions", "last term"),
]

L = dict(
    id="G5_Draw_shapes_accurately", warm_h=30, check_h=46,
    tools=["protractor", "ruler", "grid", "shapes2d"],
    grade="Grade 5",
    title="Draw shapes accurately",
    ican="I can draw shapes accurately with a ruler and a protractor.",
    ccss="4.G.A.1, 4.MD.C.6",
    wrm="WRM Year 6 · Summer Block 1 · Step 10",
    prereq=[
        dict(q=wq("How long is the pencil?", ruler_mm(cm=9, start=0, end=7, ppc=46), "{B} cm"), a="7", slide="The pencil is ___ cm"),
        dict(q=wq("Read the angle.", protractor(50, R=150, fs=16), "{B}°"), a="50", slide="Read the protractor: ___°"),
        dict(q='<p class="big">180 − 30 − 80 =</p>', a="70", slide="180 − 30 − 80 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("accurate", "exactly the right size"), ("vertex", "a corner where 2 lines meet"), ("protractor", "a tool to measure and draw angles")],
        svg=sketch(30, 80, 8),
        rule="Read what you know. Draw the base first with a ruler. Put the protractor's center on the end. Line up 0. Mark the angle. Do the same at the other end. Join. Label. Check.",
        stem="First I draw the ___ cm side. Then I mark ___° at this end and ___° at the other end.",
    ),
    ido=[
        dict(prompt="Draw a rectangle 6 squares long and 4 squares wide.", svg=sqgrid(12, 8), work="", a="A 6 by 4 rectangle on the squares; all corners are right angles.",
             notes="Squared paper gives right angles for free. Count 6 squares along, 4 squares up, then join the corners."),
        dict(wide=True, prompt="Draw this triangle accurately. The base is 8 cm.", svg=sketch(30, 80, 8), work=DB, a="Base 8 cm; 30° at one end, 80° at the other.",
             notes="Ruler: 0 at the start, draw 8 cm. Protractor center on the left end, 0 on the line, mark 30°. Then the right end: mark 80°. Join to meet."),
        dict(wide=True, prompt="Measure the 3rd angle of your triangle. Check it.", svg=None, work=DB + fr("180° − 30° − 80° = {B}°"), a="70",
             notes="The angles in a triangle sum to 180°, so the top angle should be 70°. If you measure about 70°, your drawing is accurate."),
    ],
    wedo=[
        dict(prompt="Draw a right-angled triangle. The 2 short sides are 5 squares and 3 squares.", svg=sqgrid(12, 8), work="", a="A right triangle with sides 5 and 3 squares at the right angle."),
        dict(prompt="You draw this triangle. What do you draw first? Circle.", svg=sketch(50, 60, 6), work=mc(["the 50° angle", "the 6 cm base", "the 3rd side"]),
             a="b) the 6 cm base"),
        dict(wide=True, prompt="Draw a triangle. The base is 6 cm. The angles at the base are 50° and 60°.", svg=None, work=DB + fr("The 3rd angle is {B}°."), a="70"),
        dict(prompt="Khawla says: “I can draw a triangle with angles of 100° and 90°.” Circle True or False.", work=TF,
             a="False. 100 + 90 = 190. The angles in a triangle sum to 180°."),
    ],
    youdo=[
        dict(stars=1, prompt="Draw a square with sides of 5 squares.", svg=sqgrid(12, 8), work="", a="A 5 by 5 square on the squares."),
        dict(stars=1, prompt="Draw a right-angled triangle. The 2 short sides are 4 squares and 6 squares.", svg=sqgrid(12, 8), work="", a="A right triangle with sides 4 and 6 squares."),
        dict(stars=1, wide=True, prompt="Draw a line 7 cm long. Draw an angle of 70° at one end.", svg=ruler_mm(cm=10, ppc=46), work=DB, a="A 7 cm line with a 70° angle at one end."),
        dict(stars=2, wide=True, prompt="Draw a triangle. The base is 7 cm. The angles at the base are 40° and 60°. Measure the 3rd angle.", svg=None,
             work=DB + fr("The 3rd angle is {B}°."), a="80"),
        dict(stars=2, prompt="Which triangle can you draw? Circle.", work=mc(["angles 90° and 95°", "angles 60° and 60°", "angles 120° and 70°"]), a="b) 60° and 60°"),
        dict(stars=2, prompt="Draw a rectangle. Its area is 12 squares. Its perimeter is 14 squares.", svg=sqgrid(12, 8), work="",
             a="A 4 by 3 rectangle: 4 × 3 = 12 squares, 4 + 3 + 4 + 3 = 14."),
        dict(stars=3, wide=True, prompt="Draw an isosceles triangle. The base is 6 cm. Both base angles are 65°. Find the top angle.", svg=None,
             work=DB + fr("Top angle = {B}°"), multistep=False, a="50 (180 − 65 − 65)"),
        dict(stars=3, prompt="Mo draws a triangle with angles 30° and 80° at the base. Mo measures the 3rd angle: 80°. Explain why Mo's drawing is not accurate.",
             work=frs("180 − 30 − 80 = {B}", "The 3rd angle should be {B}°."), multistep=False, a="70; 70"),
    ],
    exit=[
        dict(prompt="Draw a triangle. The base is 5 cm. The angles at the base are 45° and 70°.", svg=None, work=DB + fr("The 3rd angle is {B}°."), a="65"),
        dict(prompt="Which tool do you use to draw a 45° angle? Circle.", work=mc(["a ruler", "a protractor", "squared paper"]), a="b) a protractor"),
    ],
)
L["student_intro"] = "In this lesson we will draw shapes accurately. We use squared paper, a ruler and a protractor."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, squared paper for box 2, a number line from 6,400 to 6,500 for box 3 and 30 counters for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Summer · Block 1 · Step 10 · Draw shapes accurately"
L["guide_url"] = "https://drive.google.com/file/d/17yly07ZLxbyyROU8mfFSoKQuwNMuuw3g/view"
L["guide"] = guide(
    one="Draw a shape accurately from given facts: squared paper for right angles, a ruler and a protractor for lengths and angles, “drawing one side first, then building each angle from the correct end.”",
    dnm="Draw the base first. Protractor center on the vertex, 0 on the line, read the scale that starts at 0. Label and check: the 3rd angle = 180 − the 2 angles.",
    model="Ruler draws the 8 cm base, then the protractor at each end marks 30° and 80°, then join.",
    avoid="Freehand sketching. Reading the wrong protractor scale. Skipping the label and check step.",
    strands=["multiply (fluency)", "perimeter (last month)", "rounding (last term)", "fractions (last term)"],
    checks=["The pencil is 7 cm.", "Read 50° on a protractor.", "180 − 30 − 80 = 70."],
    gate="if students cannot read a protractor from 0 on either scale, practice measuring acute and obtuse angles first.",
    vocab=[("accurate", "exactly the right size"), ("vertex", "a corner where 2 lines meet"), ("protractor", "a tool to measure and draw angles")],
    words=["“What do you know? Which side do you draw first?”", "“Put 0 on the ruler at the end of the line.”", "“Center on the vertex. Which scale starts at 0?”",
           "“Label it. Then check the 3rd angle.”"],
    routine="Read the facts, draw the base with a ruler, protractor at the left end, mark the angle, protractor at the right end, mark the angle, join, label, check.",
    route=["Squared paper: rectangles and right triangles by counting squares.", "Read the shape: list sides and angles.", "Draw one side first with a ruler.",
           "Protractor center on the vertex; 0 on the line; mark the first angle.", "Repeat at the other end.", "Join, label and check by measuring the 3rd angle."],
    ido_watch=["<b>Starts the ruler at 1, not 0:</b> “Where is 0 on your ruler? Put 0 at the end of the line.”",
               "<b>Marks 150° for 30°:</b> “Is the angle acute? Which scale starts at 0 on your line?”"],
    talk="Partner A reads out the facts and the order; partner B draws, then they swap and measure each other's 3rd angle.",
    wedo_watch=["<b>Agrees with Khawla:</b> “Add 100 and 90. Can a triangle have more than 180°?”",
                "<b>Draws the angle at the wrong end:</b> “Which end does the 60° belong to? Label it first.”"],
    stuck="Use the protractor tool on the board first; give a line already drawn with a dot at each end; trace a sketch with the facts labeled.",
    indep="Check every student's first ★ drawing within 2 minutes. Rulers and protractors on desks. Read each question aloud.",
    skip="Protect: squared-paper shapes and one triangle from a base and 2 angles. Leave the area-and-perimeter rectangle and explaining ★★★ until drawing is secure.",
    exits=["A 5 cm base, 45° and 70°; the 3rd angle 65°: draws and checks.", "A protractor: knows the tool for angles."],
    show="“Two triangles from the same facts: one has a 3rd angle of 65°, one of 75°. Which is accurate? How do you know?” (65°: 180 − 45 − 70.)",
    stems="“First I draw the ___ cm side.” “I put the center on the vertex and 0 on the line.” “The 3rd angle should be 180 − ___ − ___ = ___°.”",
    support="Rulers, protractors, squared paper, the protractor tool, a sketch with the order numbered 1, 2, 3.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: accurate, vertex, protractor.",
                      point="An accurate drawing keeps every length and angle; drawing the base first gives each angle a vertex and a line to measure from.",
                      ell="Hold up a ruler (“length”) and a protractor (“angle”). Point to a corner: “vertex”. Students copy and say it.",
                      student="“First I draw the 8 cm side. Then I mark 30° at this end.” Rehearse: choral, partner, on your own.",
                      tier2="Give a base line already drawn; students only place the protractor and mark each angle.",
                      watch="Students who draw freehand. Response: “Accurate means ruler for lines, protractor for angles.”")

attach(L, {
    "prereq": [
        N("In this problem we read a ruler.", "The pencil starts at 0 and ends at 7: 7 cm.", ["Start at 0.", "Read the end: 7."], "Frame: “The pencil is 7 cm long.”", "Point to 0, then the end.",
          "Writing 8 (counting marks). Response: “Count the spaces, not the marks.”", tools=[RU(7)]),
        N("In this problem we read a protractor.", "The arm starts on the inner 0: read that scale to 50.", ["Find 0 on the arm.", "Follow that scale.", "Read 50."], "Frame: “It is 50°.”",
          "Trace from 0 with a finger.", "Reading 130. Response: “Is it acute?”", tools=[PR(50)]),
        N("In this problem we find the 3rd angle.", "180 − 30 = 150; 150 − 80 = 70.", ["180 − 30 = 150.", "150 − 80 = 70."], "Frame: “180 − 30 − 80 = 70.”", "Bar of 180.",
          "Writing 90. Response: “Take away both angles.”", tools=[{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [30, 80, "?"]}]),
    ],
    "ido": [
        N("In this problem we draw on squared paper.", "The grid lines meet at right angles, so counting 6 along and 4 up gives a true rectangle.", ["Mark a corner on a dot.", "Count 6 squares along.", "Count 4 squares up.", "Join the corners."],
          "Frame: “6 squares long, 4 squares wide.”", "Count the squares aloud with a finger.", "Counting lines, not squares. Response: “Count the spaces.”",
          say="“What do you know? Where do you start?”", tools=[{"k": "grid", "cols": 12, "rows": 8}]),
        N("In this problem we draw a triangle from a base and 2 angles.", "The base gives each angle a vertex and a line to measure from; the 2 arms meet at the 3rd corner.", ["Draw 8 cm with a ruler from 0.", "Protractor on the left end: mark 30°.", "Right end: mark 80°.", "Join the arms."],
          "Frame: “First I draw the 8 cm side. Then 30° at this end.”", "Give a base line already drawn.", "Marking 150°. Response: “Is 30° acute? Read from 0.”", tools=[PR(30), RU(8)]),
        N("In this problem we check the drawing.", "The angles sum to 180°, so the top should be 70°; measuring about 70° shows the drawing is accurate.", ["180 − 30 − 80 = 70.", "Measure the top angle.", "Compare."],
          "Frame: “It should be 70°. I measured ___°.”", "Measure with the protractor tool first.", "Writing 80. Response: “Take away both base angles.”", tools=[PR(70)]),
    ],
    "wedo": [
        N("In this problem we draw a right-angled triangle.", "The square corner of the grid makes the right angle; count 5 along and 3 up, then join the ends.", ["Count 5 along.", "Count 3 up from the same corner.", "Join the ends."],
          "Frame: “The right angle is at the corner.”", "Count aloud together.", "Sides not at the same corner. Response: “Both short sides start at the corner.”", tools=[{"k": "grid", "cols": 12, "rows": 8}]),
        N("In this problem we choose what to draw first.", "Both angles sit on the base, so the base comes first.", ["The angles need a line.", "So the base first.", "Circle b."], "Frame: “I draw the 6 cm base first.”",
          "Point to each angle: which line does it touch?", "Circling the angle. Response: “Where do you put the protractor?”", tools=[RU(6)]),
        N("In this problem we draw and check.", "Base 6 cm, 50° and 60° at its ends; the 3rd angle is 180 − 110 = 70°.", ["Draw 6 cm.", "Mark 50° and 60°.", "Join; 180 − 50 − 60 = 70."],
          "Frame: “The 3rd angle is 70°.”", "Base line ready for Tier 2.", "Writing 110. Response: “That is 50 + 60. Take it from 180.”", tools=[PR(50), PR(60)]),
        N("In this problem we check Khawla.", "100 + 90 = 190, more than 180°, so the arms never meet: the triangle is impossible.", ["Add: 190.", "More than 180.", "Circle False."],
          "Frame: “False. 190° is more than 180°.”", "Try it with the angle tool: the arms do not meet.", "Circling True. Response: “Add the angles first.”",
          tools=[{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [100, 90]}]),
    ],
    "youdo": [
        N("In this problem we draw a square.", "Count 5 squares on each side; the grid gives right angles.", ["Count 5 along.", "Count 5 up.", "Join."], "Frame: “All sides are 5 squares.”",
          "Count aloud.", "4 by 5. Response: “Check every side.”", tell="“Count squares, not lines.”", tools=[{"k": "grid", "cols": 12, "rows": 8}]),
        N("In this problem we draw a right-angled triangle.", "4 along and 6 up from one corner, then join.", ["4 along.", "6 up from the same corner.", "Join."], "Frame: “The right angle is at the corner.”",
          "Count aloud.", "Sides from different corners. Response: “Start both at one corner.”", tell="“Both short sides start at one corner.”", tools=[{"k": "grid", "cols": 12, "rows": 8}]),
        N("In this problem we draw a line and an angle.", "A 7 cm line from 0; protractor center on the end, 0 on the line, mark 70°, join.", ["Ruler from 0: 7 cm.", "Center on the end.", "Mark 70°. Join."],
          "Frame: “I put 0 on my line and marked 70°.”", "Base line ready.", "Marking 110°. Response: “70° is acute.”", tell="“Start the ruler at 0.”", tools=[PR(70), RU(7)]),
        N("In this problem we draw a triangle and measure.", "Base 7 cm, 40° and 60°; the 3rd angle is 180 − 100 = 80°.", ["Draw 7 cm.", "Mark 40° and 60°.", "Join; measure: about 80°."],
          "Frame: “The 3rd angle is 80°.”", "Base line ready.", "Writing 100. Response: “Take 100 from 180.”", tell="“Check: 180 − 40 − 60.”", tools=[PR(40), PR(60)]),
        N("In this problem we choose a possible triangle.", "Only 60 + 60 = 120 leaves room under 180°; the others are 185° and 190°.", ["Add each pair.", "Less than 180?", "Circle b."],
          "Frame: “60 + 60 = 120, less than 180°.”", "Add each pair on a number line.", "Circling a. Response: “90 + 95 = ?”", tell="“Add the 2 angles first.”",
          tools=[{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [60, 60, "?"]}]),
        N("In this problem we draw a rectangle with 2 facts.", "Try sides: 4 × 3 = 12 squares and 4 + 3 + 4 + 3 = 14.", ["List pairs that make 12: 1 × 12, 2 × 6, 3 × 4.", "Find the perimeter of each.", "3 × 4 gives 14. Draw it."],
          "Frame: “4 × 3 = 12 and 4 + 3 + 4 + 3 = 14.”", "Give 12 square tiles to arrange.", "Drawing 2 × 6 (perimeter 16). Response: “Check the perimeter too.”",
          tell="“Check both facts.”", tools=[{"k": "grid", "cols": 12, "rows": 8}]),
        N("In this problem we draw an isosceles triangle.", "Both base angles 65°; the top is 180 − 130 = 50°.", ["Draw 6 cm.", "Mark 65° at both ends.", "Join; 180 − 65 − 65 = 50."],
          "Frame: “The top angle is 50°.”", "Base line ready.", "Writing 115. Response: “Use both base angles.”", tell="“Both base angles are 65°.”", reveals="Draws and reasons. Skip if overloaded.", tools=[PR(65)]),
        N("In this problem Mo is wrong.", "The 3rd angle must be 180 − 30 − 80 = 70°; 80° means a line or an angle was drawn wrong.", ["180 − 30 − 80 = 70.", "Mo got 80.", "So Mo's drawing is not accurate."],
          "Frame: “It should be 70°, so Mo's drawing is not accurate.”", "Measure a correct drawing.", "Writing 80. Response: “What must the 3 angles sum to?”",
          tell="“Use 180° to check.”", reveals="Checks a drawing with the angle sum. Skip if overloaded.", tools=[PR(70)]),
    ],
    "exit": [
        N("In this problem we draw a triangle.", "Base 5 cm, 45° and 70°; 3rd angle 65°.", ["Base, angles, join, check."], "Read the question aloud.", "Read aloud; no prompting.", "Writing 115. Note it.",
          reveals="Draws from a base and 2 angles."),
        N("In this problem we choose a tool.", "A protractor draws angles.", ["Angles: protractor."], "Read the question aloud.", "Read aloud.", "Circling a ruler. Note it.",
          reveals="Chooses the right tool."),
    ],
})


# ---- 26 Nov additions: Visual / concrete support card on every problem + warm-up notes (qw6 part 3) ----
from lessons import _gd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _tri(base, A, B):
    C = 180 - A - B
    return _S([f"Lay a straw {base} cm long on the table (use a ruler from 0).", f"Put a paper angle of {A}° at the left end and {B}° at the right end; lay a straw along each arm.",
               f"Slide the straws until they meet: the top angle is {C}°."],
              [f"Draw the base {base} cm first. Mark {A}° and {B}° with the protractor.", f"Join the arms. Check: 180 − {A} − {B} = {C}."],
              "“The base is the line both angles stand on, so it comes first.”",
              [RU(base), PR(A), PR(B), {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [A, B, "?"], "answer": C}])


def _grid(c, r, what):
    return _S([f"Build it on a geoboard: {what}.", "The pegs are in rows and columns, so the corners are right angles."],
              [f"On squared paper, count {c} squares along and {r} squares up from one corner.", "Join with a ruler."],
              "“Count the spaces, not the lines.”", [{"k": "grid", "cols": max(12, c + 2), "rows": max(8, r + 2)}])


SUP = {
    "prereq": [
        _S(["Lay a real pencil on a ruler with its end at 0.", "Read the number at the other end: 7."], ["Draw the ruler. Count the 1 cm spaces from 0 to 7."], "“Start at 0. Count spaces.”", [RU(7)]),
        _S(["Open a paper angle to match. Lay a protractor on it, center on the corner, 0 on one arm.", "Follow the scale that starts at 0: 50."], ["Trace the scale from 0 with a finger up to the arm."],
           "“Read the scale that starts at 0 on your line.”", [PR(50)]),
        _S(["Show 180 with base-10: 1 hundred, 8 tens.", "Take away 3 tens and 8 tens: 7 tens are left."], ["Draw a bar of 180: 30, 80 and ?. ? = 70."], "“Take both parts from the whole.”",
           [{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [30, 80, "?"], "answer": 70}]),
    ],
    "ido": [
        _grid(6, 4, "a band 6 pegs along and 4 up"),
        _tri(8, 30, 80),
        _S(["Tear the 3 corners off your paper triangle.", "Put them on a straight line: 30 + 80 + the top fill 180°.", "The top corner is 70°."],
           ["Draw a bar of 180: 30, 80, ?.", "Measure the top angle: about 70°."], "“The 3 angles make a straight line, so the top must be 70°.”",
           [PR(70), {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [30, 80, "?"], "answer": 70}]),
    ],
    "wedo": [
        _grid(5, 3, "a band 5 pegs along and 3 up from one corner, then across"),
        _S(["Hold the 50° and 60° paper angles. Ask: what do they sit on?", "Both sit on the 6 cm straw: lay it first."], ["Number the sketch: 1 the base, 2 the 50°, 3 the 60°, 4 join."],
           "“Angles need a line to stand on.”", [RU(6), PR(50)]),
        _tri(6, 50, 60),
        _S(["Open the angle tool to 100° at one end and 90° at the other end of a straw.", "The arms go apart: they never meet."], ["Draw a bar of 180. 100 + 90 = 190 does not fit."],
           "“3 angles of a triangle make 180°. 190° is too much.”", [PR(100), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [100, 90], "answer": 190}]),
    ],
    "youdo": [
        _grid(5, 5, "a band 5 pegs on every side"),
        _grid(4, 6, "a band 4 pegs along and 6 up from one corner, then across"),
        _S(["Lay a 7 cm straw from 0 on a ruler.", "Put a 70° paper angle at one end. Lay a second straw on its arm."], ["Draw 7 cm. Protractor center on the end, 0 on the line, dot at 70. Join."],
           "“70° is acute: smaller than a square corner.”", [RU(7), PR(70)]),
        _tri(7, 40, 60),
        _S(["Make each pair with the angle tool on a straw: 90° + 95° and 120° + 70° open apart.", "60° and 60° lean in and meet."], ["Draw a 180 bar under each pair. Only 60 + 60 = 120 fits."],
           "“The 2 angles must be less than 180° together.”", [{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [60, 60, "?"], "answer": 60}]),
        _S(["Take 12 square tiles. Make rectangles: 1 by 12, 2 by 6, 3 by 4.", "Count the edge of each: 26, 16, 14. Keep 3 by 4."], ["Draw each rectangle on squared paper. Write area and perimeter."],
           "“Area counts the squares inside. Perimeter counts around the edge.”", [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "grid", "cols": 12, "rows": 8}]),
        _tri(6, 65, 65),
        _S(["Tear the corners off a correct 30°, 80° triangle: the top is 70°.", "Mo's 80° is too big: 30 + 80 + 80 = 190."], ["Draw a 180 bar: 30, 80, ?. ? = 70, not 80."],
           "“The 3 angles must sum to 180°.”", [PR(70), {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [30, 80, "?"], "answer": 70}]),
    ],
    "exit": [
        _tri(5, 45, 70),
        _S(["Hold a ruler, a protractor and squared paper.", "Which one has degrees on it? The protractor."], ["Draw a protractor and a 45° angle on it."], "“Lengths: ruler. Angles: protractor.”", [PR(45)]),
    ],
}
for _k, _lst in SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_s)
L["exit"][0]["guide"] = _gd(tools=[RU(5), PR(45), PR(70)]) + L["exit"][0]["guide"]
L["exit"][1]["guide"] = _gd(tools=[PR(45)]) + L["exit"][1]["guide"]

L["warm4_guides"] = [
    _gd(intro="We multiply 9 by 6.", steps=["10 × 6 = 60.", "Take 1 group of 6: 54."], point="9 sixes is 1 six less than 10 sixes.", ell="Frame: “9 times 6 is ___.”",
        tier2="Read down the 6 column of the chart.", watch="Writing 56. Response: “60 take away 6.”",
        tools=[{"k": "multchart", "col": 6, "hit": [9, 6]}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}],
        support=_S(["Build 10 rows of 6 cubes: 60.", "Take 1 row away: 54."], ["Draw a 9 by 6 array."], "“10 sixes take away 1 six.”", [{"k": "array", "rows": 9, "cols": 6, "showTotal": True}])),
    _gd(intro="We find the perimeter.", steps=["Add the 4 sides: 8 + 5 + 8 + 5.", "26 cm."], point="Perimeter is the distance all the way around, so we add every side.",
        ell="Frame: “The perimeter is ___ cm.”", tier2="Trace the 4 sides with a finger.", watch="Writing 13 (2 sides) or 40 (area). Response: “Go all the way around.”",
        tools=[{"k": "grid", "cols": 10, "rows": 7}],
        support=_S(["Make the rectangle with 8 and 5 cm straws (2 of each).", "Lay the straws end to end: 26 cm."], ["Draw it on squared paper. Write each side. Add."],
                   "“All the way around.”", [{"k": "grid", "cols": 10, "rows": 7}])),
    _gd(intro="We round to the nearest 100.", steps=["6,482 is between 6,400 and 6,500.", "Look at the tens: 8.", "Round up: 6,500."], point="6,482 is past the halfway point 6,450, so it is nearer 6,500.",
        ell="Frame: “6,482 is nearer ___.”", tier2="Use the number line.", watch="Writing 6,400. Response: “Is it past 6,450?”",
        tools=[{"k": "numberline", "from": 6400, "to": 6500, "step": 10, "labels": "all", "marks": [6450, 6482]}],
        support=_S(["Build 6,482 with base-10.", "Is it nearer 64 hundreds or 65 hundreds?"], ["Draw the line 6,400 to 6,500. Mark 6,450 and 6,482."], "“Which hundred is it nearer?”",
                   [{"k": "numberline", "from": 6400, "to": 6500, "step": 10, "labels": "all", "marks": [6450, 6482]}])),
    _gd(intro="We find a fraction of an amount.", steps=["Share 30 into 5 equal parts: 6 each.", "Take 2 parts: 12."], point="The denominator 5 makes 5 equal parts; the numerator 2 takes 2 of them.",
        ell="Frame: “2 fifths of 30 is ___.”", tier2="Share 30 counters into 5 groups.", watch="Writing 6. Response: “How many parts do we take? 2.”",
        tools=[{"k": "barmodel", "mode": "share", "total": 30, "groups": 5, "each": 6}],
        support=_S(["Share 30 counters into 5 equal groups: 6 each.", "Take 2 groups: 12."], ["Draw a bar of 30 in 5 parts. Shade 2: 12."], "“5 equal parts, take 2.”",
                   [{"k": "barmodel", "mode": "share", "total": 30, "groups": 5, "each": 6}, {"k": "counters", "n": 30, "rows": 6}])),
]

# the renderer shows a warm-up box note from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# protractor ruler grid angle barmodel (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 6, "hit": [9, 6]}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "areamodel", "a": 6, "b": 9, "split": [[6], [5, 4]]}],
        [{"k": "grid", "cols": 10, "rows": 7}, {"k": "array", "rows": 7, "cols": 10, "showTotal": True}, {"k": "perimeter", "sides": [10, 7, 10, 7], "show": "both", "units": True}],
        [{"k": "numberline", "from": 6400, "to": 6500, "step": 10, "labels": "all", "marks": [6450, 6482]}, {"k": "zoomline", "n": "6,482", "round": "100"}, {"k": "pvchart", "digits": "6,482", "cols": ["Th", "H", "T", "O"]}],
        [{"k": "barmodel", "mode": "share", "total": 30, "groups": 5, "each": 6}, {"k": "counters", "n": 30, "rows": 6}, {"k": "barbuilder", "target": {"mode": "share", "total": 30, "groups": 5, "each": 6, "k": "barmodel"}}],
    ],
    "prereq": [
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 7}, {"k": "convert", "pair": "m-cm", "rows": [1, 2, 3, 4]}],
        [{"k": "protractor", "deg": 50, "protractor": True}, {"k": "angle", "deg": 50, "protractor": True}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [30, 80, "?"]}, {"k": "barbuilder", "story": "180 − 30 − 80 =", "target": {"mode": "partwhole", "whole": 180, "parts": [30, 80, "?"], "k": "barmodel"}}, {"k": "column", "op": "-", "a": "180", "b": "30", "mode": "steps"}],
    ],
    "ido": [
        [{"k": "grid", "cols": 12, "rows": 8}, {"k": "array", "rows": 8, "cols": 12, "showTotal": True}, {"k": "perimeter", "sides": [12, 8, 12, 8], "show": "both", "units": True}],
        [{"k": "protractor", "deg": 30, "protractor": True}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 8}, {"k": "angle", "deg": 30, "protractor": True}],
        [{"k": "protractor", "deg": 70, "protractor": True}, {"k": "angle", "deg": 70, "protractor": True}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [30, 80, "?"], "answer": 70}],
    ],
    "wedo": [
        [{"k": "grid", "cols": 12, "rows": 8}, {"k": "array", "rows": 8, "cols": 12, "showTotal": True}, {"k": "perimeter", "sides": [12, 8, 12, 8], "show": "both", "units": True}],
        [{"k": "protractor", "deg": 50, "protractor": True}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 6}, {"k": "angle", "deg": 50, "protractor": True}],
        [{"k": "protractor", "deg": 50, "protractor": True}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 6}, {"k": "angle", "deg": 50, "protractor": True}],
        [{"k": "protractor", "deg": 100, "protractor": True}, {"k": "angle", "deg": 100, "protractor": True}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [100, 90]}],
    ],
    "youdo": [
        [{"k": "grid", "cols": 12, "rows": 8}, {"k": "array", "rows": 8, "cols": 12, "showTotal": True}, {"k": "perimeter", "sides": [12, 8, 12, 8], "show": "both", "units": True}],
        [{"k": "grid", "cols": 12, "rows": 8}, {"k": "array", "rows": 8, "cols": 12, "showTotal": True}, {"k": "perimeter", "sides": [12, 8, 12, 8], "show": "both", "units": True}],
        [{"k": "protractor", "deg": 70, "protractor": True}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 7}, {"k": "angle", "deg": 70, "protractor": True}],
        [{"k": "protractor", "deg": 40, "protractor": True}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 7}, {"k": "angle", "deg": 40, "protractor": True}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [60, 60, "?"]}, {"k": "barbuilder", "story": "Which triangle can you draw? Circle.", "target": {"mode": "partwhole", "whole": 180, "parts": [60, 60, "?"], "k": "barmodel"}}],
        [{"k": "grid", "cols": 12, "rows": 8}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "perimeter", "sides": [12, 8, 12, 8], "show": "both", "units": True}],
        [{"k": "protractor", "deg": 65, "protractor": True}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 6}, {"k": "angle", "deg": 65, "protractor": True}],
        [{"k": "protractor", "deg": 70, "protractor": True}, {"k": "angle", "deg": 70, "protractor": True}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [30, 80, "?"], "answer": 70}],
    ],
    "exit": [
        [{"k": "protractor", "deg": 45, "protractor": True}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 5}, {"k": "angle", "deg": 45, "protractor": True}],
        [{"k": "protractor", "deg": 45, "protractor": True}, {"k": "angle", "deg": 45, "protractor": True}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 54, "rows": 6}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}),
        ({"k": "areatiles", "cols": 10, "rows": 7}, {"k": "grid", "cols": 10, "rows": 7}),
        ({"k": "pvchart", "digits": "6,482", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 6400, "to": 6500, "step": 10, "labels": "all", "marks": [6450, 6482]}),
        ({"k": "sharemat", "total": 30, "groups": 5, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 30, "groups": 5, "each": 6}),
    ],
    "prereq": [
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 7}, {"k": "convert", "pair": "m-cm", "rows": [1, 2, 3, 4]}),
        ({"k": "protractor", "deg": 50, "protractor": True}, {"k": "angle", "deg": 50, "protractor": True}),
        ({"k": "base10", "a": 180, "b": 30, "op": "-"}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [30, 80, "?"], "answer": 70}),
    ],
    "ido": [
        ({"k": "grid", "cols": 12, "rows": 8}, {"k": "array", "rows": 8, "cols": 12, "showTotal": True}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 8}, {"k": "protractor", "deg": 30, "protractor": True}),
        ({"k": "protractor", "deg": 70, "protractor": True}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [30, 80, "?"], "answer": 70}),
    ],
    "wedo": [
        ({"k": "grid", "cols": 12, "rows": 8}, {"k": "array", "rows": 8, "cols": 12, "showTotal": True}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 6}, {"k": "protractor", "deg": 50, "protractor": True}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 6}, {"k": "protractor", "deg": 50, "protractor": True}),
        ({"k": "protractor", "deg": 100, "protractor": True}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [100, 90], "answer": 190}),
    ],
    "youdo": [
        ({"k": "grid", "cols": 12, "rows": 8}, {"k": "array", "rows": 8, "cols": 12, "showTotal": True}),
        ({"k": "grid", "cols": 12, "rows": 8}, {"k": "array", "rows": 8, "cols": 12, "showTotal": True}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 7}, {"k": "protractor", "deg": 70, "protractor": True}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 7}, {"k": "protractor", "deg": 40, "protractor": True}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [60, 60, "?"], "answer": 60}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [60, 60, "?"]}),
        ({"k": "areatiles", "cols": 4, "rows": 3}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 6}, {"k": "protractor", "deg": 65, "protractor": True}),
        ({"k": "pvchart", "digits": "180", "cols": ["H", "T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [30, 80, "?"], "answer": 70}),
    ],
    "exit": [
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 5}, {"k": "protractor", "deg": 45, "protractor": True}),
        ({"k": "protractor", "deg": 45, "protractor": True}, {"k": "angle", "deg": 45, "protractor": True}),
    ],
})
