"""G5 · Reflections.
Sources: WRM Y6 Summer Block 2 (Position and direction) Step 5 teaching slides, worksheet, answers, true or false, TA
pre-teach and TA worksheet and its Guide D teaching guide (Curriculum Hub). Reflect points and shapes in the x-axis
and the y-axis on a 4-quadrant grid: each vertex stays the same distance from the mirror line, on the other side. In
the y-axis the x-coordinate changes sign and y stays; in the x-axis the y-coordinate changes sign and x stays. Test
formats practiced: circle 1 answer, circle all that apply, true or false, Explain, a 2-step reflection with its own
working grid (work=True). Pictures are our own: coordinate grids from −6 to 6 with the mirror line in red.
Year build yb62."""
from lessons import lines
from defs._yb43 import N, attach, finish_warm, guide, gd, fr, frs, wq, Wm, calc, mc, choices, big, finish36
from defs._yb40 import tf_rows
from defs._yb62 import qgrid, gurl

M = "−"
BLU_F, YEL_F = "#9ecbe8", "#f2c300"
C = lambda: fr("({B}, {B})")
C3 = lambda: fr("({B}, {B}) &nbsp; ({B}, {B}) &nbsp; ({B}, {B})")
C4 = lambda: frs("({B}, {B}) &nbsp; ({B}, {B})", "({B}, {B}) &nbsp; ({B}, {B})")
Q = lambda **k: qgrid(n=6, cell=40, fs=20, **k)
# picture fixes (G5): grids print large on paper (about 2.5 cm with 1 mm numbers before)
from defs._yb56 import big_pic  # noqa: E402
_Q0 = Q
Q = lambda **k: big_pic(_Q0(**k), 5)

WARM4 = [
    calc("12 × 6 =", "72", "Multiply", "fluency"),
    Wm(wq("Round 5,280 to the nearest 100.", None, "{B}"), "5,300", "Round 5,280 to the nearest 100.", "Rounding", "last month"),
    Wm(wq("Find 3/5 of 25.", None, "{B}"), "15", "Find 3 fifths of 25.", "Fractions", "last week"),
    calc("6,005 − 2,348 =", "3,657", "Subtract", "last term"),
]

L = dict(
    id="G5_Reflections", warm_h=30, check_h=46,
    tools=["grid", "coordgrid", "numberline"],
    grade="Grade 5",
    title="Reflections",
    ican="I can reflect points and shapes in the x-axis and the y-axis.",
    ccss="5.G.A.1",
    wrm="WRM Year 6 · Summer Block 2 · Step 5",
    prereq=[
        dict(q="Which is further left? Circle." + choices([f"{M}3", "2"]), a="−3", slide="Which is further left on the number line: −3 or 2?"),
        dict(q='<p class="big">0 − 4 =</p>', a="−4", slide="0 − 4 = ___", calc=True),
        dict(q=wq("Write the coordinates of B.", big_pic(qgrid(n=3, cell=44, fs=22, pts=[(-2, 1, "B")]), 4.5)) + fr("({B}, {B})"), a="(−2, 1)",
             slide="Write the coordinates of B: 2 left, 1 up."),
    ],
    intro=dict(
        vocab=[("reflect", "flip over a mirror line"), ("x-axis", "the line across: y = 0"), ("vertex", "a corner of a shape (vertices = corners)")],
        svg=Q(mirror="y", shapes=[([(1, 1), (4, 1), (1, 4)], BLU_F), ([(-1, 1), (-4, 1), (-1, 4)], YEL_F)]),
        rule="Each vertex stays the same distance from the mirror line, on the other side. In the y-axis: (4, 1) → (−4, 1). The x changes sign. The y stays the same.",
        stem="The point is ___ squares from the mirror line. Its reflection is ___ squares on the other side, at (___, ___).",
    ),
    ido=[
        dict(prompt="Reflect A in the y-axis. Mark it B. Write the coordinates of B.", svg=Q(mirror="y", pts=[(3, 2, "A")]), work=C(), a="(−3, 2)",
             notes="A is 3 squares right of the mirror. B is 3 squares left, same height: (−3, 2)."),
        dict(prompt="Reflect the triangle in the y-axis. Write the new vertices.", svg=Q(mirror="y", shapes=[([(1, 1), (4, 1), (3, 4)], BLU_F)]), work=C3(),
             a="(−1, 1) (−4, 1) (−3, 4)", notes="Reflect 1 vertex at a time. Count the squares to the mirror. Join the new vertices."),
        dict(prompt="Reflect the rectangle in the x-axis. Draw it.", svg=Q(mirror="x", shapes=[([(-4, 1), (-1, 1), (-1, 3), (-4, 3)], BLU_F)]),
             a="(−4, −1) (−1, −1) (−1, −3) (−4, −3)", notes="The mirror is the x-axis. Each vertex goes down the same distance. The y changes sign."),
    ],
    wedo=[
        dict(prompt="Reflect C in the x-axis. Write the new coordinates.", svg=Q(mirror="x", pts=[(-2, 4, "C")]), work=C(), a="(−2, −4)"),
        dict(prompt="Reflect the shape in the x-axis. Draw it.", svg=Q(mirror="x", shapes=[([(-3, 2), (1, 2), (0, 4), (-2, 4)], BLU_F)]),
             a="(−3, −2) (1, −2) (0, −4) (−2, −4)"),
        dict(prompt=f"Rania says: “(4, {M}1) reflected in the y-axis is ({M}4, 1).” Is Rania right? Circle Yes or No. Explain.", work=choices(["Yes", "No"]) + lines(1),
             a="No. In the y-axis only x changes: (−4, −1)."),
        dict(wide=True, work=True, prompt="A square has vertices (2, 1), (5, 1), (5, 4) and (2, 4). Reflect it in the y-axis. Write the new vertices.",
             a="(−2, 1), (−5, 1), (−5, 4), (−2, 4)"),
    ],
    youdo=[
        dict(stars=1, prompt="Reflect D in the y-axis. Write the new coordinates.", svg=Q(mirror="y", pts=[(4, 3, "D")]), work=C(), a="(−4, 3)"),
        dict(stars=1, prompt="Reflect E in the x-axis. Write the new coordinates.", svg=Q(mirror="x", pts=[(2, 5, "E")]), work=C(), a="(2, −5)"),
        dict(stars=1, prompt="Reflect the triangle in the y-axis. Draw it.", svg=Q(mirror="y", shapes=[([(1, 2), (4, 2), (1, 5)], BLU_F)]), a="(−1, 2) (−4, 2) (−1, 5)"),
        dict(stars=2, prompt=f"({M}3, 5) is reflected in the x-axis. Circle where it is now.", work=mc(["(3, 5)", f"({M}3, {M}5)", f"(3, {M}5)"]), a="b) (−3, −5)"),
        dict(stars=2, prompt="Reflect the shape in the x-axis. Draw it.", svg=Q(mirror="x", shapes=[([(1, 1), (2, 1), (2, 3), (4, 3), (4, 4), (1, 4)], BLU_F)]),
             a="(1, −1) (2, −1) (2, −3) (4, −3) (4, −4) (1, −4)"),
        dict(stars=2, prompt="(2, 3) is reflected in the x-axis or the y-axis. Circle all the points it can move to.",
             work=choices([f"({M}2, 3)", f"(2, {M}3)", f"({M}2, {M}3)", "(3, 2)"]), a="(−2, 3) and (2, −3)"),
        dict(stars=3, wide=True, prompt="Circle True or False for each one.",
             work=tf_rows(f"(5, 2) in the y-axis → ({M}5, 2)", f"({M}1, {M}4) in the x-axis → ({M}1, 4)", f"({M}6, 1) in the y-axis → ({M}6, {M}1)"),
             a="True. True. False (it is (6, 1))."),
        dict(stars=3, wide=True, work=True,
             prompt="A rectangle has vertices (1, 2), (4, 2), (4, 5) and (1, 5). Reflect it in the y-axis. Then reflect the new shape in the x-axis. Write the last vertices.",
             a="y-axis: (−1, 2) (−4, 2) (−4, 5) (−1, 5); then x-axis: (−1, −2) (−4, −2) (−4, −5) (−1, −5)"),
    ],
    exit=[
        dict(prompt="Reflect the triangle in the x-axis. Write the new vertices.", svg=big_pic(qgrid(n=4, cell=44, fs=22, mirror="x", shapes=[([(1, 1), (3, 1), (1, 4)], BLU_F)]), 5), work=C3(),
             a="(1, −1) (3, −1) (1, −4)"),
        dict(prompt=f"({M}3, 2) is reflected in the y-axis. Write the new coordinates. Explain.", work=C() + lines(1), a="(3, 2). Only x changes sign."),
    ],
)
L["student_intro"] = "In this lesson we will reflect points and shapes in the x-axis and the y-axis."
finish_warm(L, WARM4, "A multiplication chart for box 1; a number line from 5,200 to 5,300 for box 2; 25 counters for box 3; the column method for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Summer · Block 2 · Step 5 · Reflections"
L["guide_url"] = gurl("G5", 13, 5)
L["guide"] = guide(
    one="A reflection flips a shape over a mirror line: each vertex stays the same distance from the line, on the other side, so in the y-axis the x-coordinate changes sign and in the x-axis the y-coordinate changes sign.",
    dnm="reflect 1 vertex at a time and COUNT the squares to the mirror line. Then join the vertices. The shape does not slide (that is a translation).",
    model="A 4-quadrant grid from −6 to 6 with the mirror line drawn in red; a small mirror or tracing paper to check.",
    avoid="Diagonal mirror lines. Sliding the shape across instead of flipping it. Changing both coordinates.",
    strands=["multiply (fluency)", "rounding (last month)", "fractions (last week)", "subtract (last term)"],
    checks=["−3 is left of 2.", "0 − 4 = −4.", "B is at (−2, 1)."],
    gate="if reading coordinates in all 4 quadrants is not secure, practice “across, then up or down” first. Run the instructional assistant pre-teach: reflect 1 point in the y-axis.",
    vocab=[("reflect", "flip over a mirror line"), ("x-axis", "the line across: y = 0"), ("vertex", "a corner of a shape (vertices = corners)")],
    words=["“Which line is the mirror?”", "“How many squares to the mirror? Now the same on the other side.”", "“Which coordinate changes? Which stays?”",
           "“Check: fold the paper on the mirror line.”"],
    routine="Find the mirror, pick 1 vertex, count to the mirror, count the same past it, mark it, repeat, join, write the coordinates.",
    route=["Reflect 1 point in the y-axis: (3, 2) → (−3, 2).", "Reflect a triangle vertex by vertex.", "Reflect in the x-axis: the y changes sign.",
           "Find the pattern: one coordinate changes sign.", "Reflect from coordinates with no grid."],
    ido_watch=["<b>Slides the shape across (translation)</b>: “Is it flipped? The vertex nearest the mirror stays nearest.”",
               "<b>Changes both coordinates</b>: “Which line is the mirror? Only that direction changes.”"],
    talk="Partner A says a point and a mirror (“(2, 5), x-axis”). Partner B says the reflection and why (“(2, −5): 5 up becomes 5 down”). Swap.",
    wedo_watch=["<b>Agrees with Rania</b>: “Mirror is the y-axis. Does the y change?”", "<b>Loses a vertex</b>: “Count the vertices: 4 in, 4 out.”"],
    stuck="Fold tracing paper on the mirror line. Or count squares to the mirror with a finger, then the same on the other side.",
    indep="Check every student's first ★ problem within 2 minutes. A small mirror or tracing paper on every table. Read each question aloud. The ★★★ problem has grid paper.",
    skip="Protect: count to the mirror, the same on the other side, one coordinate changes sign. Leave the true or false and the double reflection until single reflections are secure.",
    exits=["Triangle in the x-axis: (1, −1) (3, −1) (1, −4).", "(−3, 2) in the y-axis: (3, 2), with a reason."],
    show="Show a shape reflected and the same shape translated. “Which is the reflection? How do you know?” (It is flipped; the near vertex stays near.)",
    stems="“The point is ___ squares from the mirror line.” “In the y-axis, x changes sign.” “In the x-axis, y changes sign.”",
    support="4-quadrant grids, tracing paper, a small mirror, colored pencils.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: reflect, x-axis, vertex.",
                      point="A reflection keeps each vertex the same distance from the mirror, on the other side. In the y-axis the point moves across, so only x changes sign.",
                      ell="Hold hands up like a mirror: “reflect.” Trace the x-axis across and the y-axis up. Point to corners: “vertex, vertices.”",
                      student="“(4, 1) is 4 squares from the mirror. Its reflection is 4 squares on the other side, at (−4, 1).”",
                      tier2="Fold tracing paper on the mirror line first; then count squares.")

G = {"k": "grid", "cols": 12, "rows": 12}


def _rl(vals, name):
    vals = sorted(set(vals))
    return {"k": "numberline", "from": -6, "to": 6, "step": 1, "labels": "all", "marks": vals, "label": name + ": " + ", ".join(str(v).replace("-", "−") for v in vals)}


def RT(kind, xs, ys):
    """the reflection on number lines: in the y-axis the x values flip across 0 (same distance, other side); in the x-axis the y values do."""
    if kind == "y": return [_rl(xs + [-x for x in xs], "x flips across 0"), G]
    if kind == "x": return [_rl(ys + [-y for y in ys], "y flips across 0"), G]
    if kind in ("both", "tf"): return [_rl(xs + [-x for x in xs], "x flips"), _rl(ys + [-y for y in ys], "y flips")]
    return [_rl(xs, "x across"), _rl(ys, "y up or down")]
NLT = {"k": "numberline", "from": -6, "to": 6, "step": 1, "labels": "all"}
attach(L, {
    "prereq": [
        N("In this problem we compare on a number line.", "−3 is left of 0, 2 is right of 0: −3 is further left.", ["Find both on the line.", "Circle −3."], "Frame: “−3 is further left.”",
          "Number line.", "Circling 2. Response: “Where is 0?”", tools=[NLT], stuck="Gate: if negatives are not secure, go back to negative numbers."),
        N("In this problem we subtract past 0.", "0 back 4 is −4.", ["Start at 0.", "Back 4: −4."], "Frame: “0 − 4 = −4.”", "Number line.", "Writing 4. Response: “Left of 0.”", tools=[NLT]),
        N("In this problem we read coordinates.", "Across first: 2 left is −2. Then up 1: (−2, 1).", ["Start at 0.", "Across: −2.", "Up: 1."], "Frame: “Across −2, up 1.”",
          "Trace with a finger.", "Writing (1, −2). Response: “Across first.”", tools=RT('pt', [-2], [1])),
    ],
    "ido": [
        N("In this problem we reflect a point in the y-axis.", "A is 3 squares right of the mirror, so B is 3 squares left at the same height: (−3, 2).",
          ["Count A to the mirror: 3.", "Count 3 past the mirror.", "Mark B.", "Write (−3, 2)."], "Frame: “A is 3 squares from the mirror. B is 3 squares on the other side.”",
          "Fold tracing paper on the y-axis.", "Marking (3, −2). Response: “The mirror is up and down. Move across.”",
          say="“How many squares to the mirror? Now the same on the other side.”", tools=RT('y', [3], [2])),
        N("In this problem we reflect a triangle in the y-axis.", "Each vertex flips across: (1, 1) → (−1, 1), (4, 1) → (−4, 1), (3, 4) → (−3, 4).",
          ["Reflect 1 vertex.", "Reflect the next 2.", "Join them.", "Write the vertices."], "Frame: “(4, 1) reflects to (−4, 1).”",
          "Tracing paper.", "Sliding the triangle. Response: “The vertex at 1 stays next to the mirror.”", say="“Which coordinate changes? Which stays?”", tools=RT('y', [1, 4, 3], [1, 1, 4])),
        N("In this problem we reflect in the x-axis.", "The mirror is across now, so each vertex moves down the same distance: the y changes sign.",
          ["Count each vertex up to the mirror.", "Count the same down.", "Mark it.", "Join the vertices."], "Frame: “In the x-axis, y changes sign.”",
          "Fold on the x-axis.", "Changing x. Response: “The mirror goes across. Move up or down.”", tools=RT('x', [-4, -1], [1, 3])),
    ],
    "wedo": [
        N("In this problem we reflect C in the x-axis.", "C is 4 up, so its reflection is 4 down: (−2, −4).", ["Count C to the mirror: 4.", "Count 4 down.", "Write (−2, −4)."],
          "Partner talk: “C is 4 squares from the mirror.”", "Tracing paper.", "Writing (2, 4). Response: “Which line is the mirror?”", tools=RT('x', [-2], [4])),
        N("In this problem we reflect a shape in the x-axis.", "4 vertices, each to the same distance below: the y changes sign.", ["Reflect each vertex.", "Join them.", "Read 1 vertex: (1, −2)."],
          "Frame: “(1, 2) reflects to (1, −2).”", "Tracing paper.", "Missing a vertex. Response: “4 in, 4 out.”", tools=RT('x', [-3, 1, 0, -2], [2, 2, 4, 4])),
        N("In this problem we check what Rania says.", "In the y-axis only x changes sign: (4, −1) → (−4, −1). Rania changed both.", ["Which mirror? The y-axis.", "Only x changes.", "(−4, −1): Rania is not right."],
          "Frame: “Rania is not right because ___.”", "Plot it on a grid.", "Agreeing. Response: “Does a y-axis reflection move up or down?”", tools=RT('y', [4], [-1])),
        N("In this problem we reflect from coordinates only.", "In the y-axis each x changes sign: (−2, 1), (−5, 1), (−5, 4), (−2, 4).", ["Write each vertex.", "Change the sign of x.", "Keep y."],
          "Frame: “x changes sign; y stays.”", "Sketch it on the grid.", "Changing y. Response: “Which mirror?”", tools=RT('y', [2, 5], [1, 4])),
    ],
    "youdo": [
        N("In this problem we reflect D in the y-axis.", "★ (4, 3) → (−4, 3).", ["1. Count to the mirror: 4.", "2. Count 4 past.", "3. Write (−4, 3)."], "Frame: “D is 4 squares from the mirror.”",
          "Tracing paper.", "Writing (4, −3). Response: “The mirror is up and down.”", tell="“Count the squares to the mirror.”", tools=RT('y', [4], [3])),
        N("In this problem we reflect E in the x-axis.", "★ (2, 5) → (2, −5).", ["1. Count to the mirror: 5.", "2. Count 5 down.", "3. Write (2, −5)."], "Frame: “E is 5 squares from the mirror.”",
          "Tracing paper.", "Writing (−2, 5). Response: “The mirror goes across.”", tell="“Which line is the mirror?”", tools=RT('x', [2], [5])),
        N("In this problem we draw a reflection.", "★ (−1, 2), (−4, 2), (−1, 5).", ["1. Reflect each vertex.", "2. Join them."], "Frame: “I reflect 1 vertex at a time.”",
          "Tracing paper.", "Sliding the shape. Response: “Count to the mirror for each vertex.”", tell="“1 vertex at a time.”", tools=RT('y', [1, 4], [2, 2, 5])),
        N("In this problem we choose the reflection.", "★★ In the x-axis y changes sign: (−3, −5). An assessment format: circle 1 answer.", ["1. Mirror: x-axis.", "2. y changes sign.", "3. Circle b."],
          "Read the 3 choices aloud.", "Plot it.", "Circling c. Response: “Only 1 coordinate changes.”", tell="“Which coordinate changes?”", tools=RT('x', [-3], [5])),
        N("In this problem we draw a reflection.", "★★ Each vertex flips down: the y changes sign.", ["1. Reflect each of the 6 vertices.", "2. Join them in order."],
          "Frame: “(4, 3) reflects to (4, −3).”", "Tracing paper.", "Missing a vertex. Response: “Count the vertices: 6.”", tell="“Count the vertices first.”", tools=RT('x', [1, 2, 4], [1, 3, 4])),
        N("In this problem we circle all the reflections.", "★★ (−2, 3) in the y-axis and (2, −3) in the x-axis.", ["1. Reflect in the y-axis.", "2. Reflect in the x-axis.", "3. Circle both."],
          "Read: “all” means more than 1.", "Plot (2, 3).", "Circling (−2, −3). Response: “That changes both.”", tell="“There can be more than 1 answer.”", tools=RT('both', [2], [3])),
        N("In this problem we check 3 reflections.", "★★★ True, true, false: (−6, 1) in the y-axis is (6, 1).", ["1. Find the mirror.", "2. Which coordinate changes?", "3. Circle True or False."],
          "Teach True = right, False = not right.", "Plot each on a grid.", "Calling the last true. Response: “y-axis: does y change?”", tell="“Check which coordinate changes.”",
          reveals="Reflects from coordinates. Skip if overloaded.", tools=RT('tf', [5, -6], [-4])),
        N("In this problem we reflect twice.", "★★★ y-axis: x changes sign; then x-axis: y changes sign. Last: (−1, −2), (−4, −2), (−4, −5), (−1, −5).",
          ["Step 1: reflect in the y-axis.", "Step 2: reflect that in the x-axis.", "Write the last 4 vertices."], "Frame: “First ___. Then ___.”",
          "Sketch both on the grid.", "Reflecting the first shape twice in the y-axis. Response: “Step 2 uses the x-axis.”",
          tell="“2 steps: 1 mirror at a time.”", reveals="Solves a 2-step problem. Skip if overloaded.", tools=RT('both', [1, 4], [2, 5])),
    ],
    "exit": [
        N("In this problem we reflect in the x-axis.", "(1, −1) (3, −1) (1, −4).", ["1 vertex at a time."], "Read the question aloud.", "Read aloud.", "Changing x. Note it.",
          reveals="Reflects a shape in the x-axis."),
        N("In this problem we reflect a point in the y-axis.", "(3, 2).", ["x changes sign."], "Read the question aloud.", "Read aloud.", "Writing (3, −2). Note it.",
          reveals="Reflects in the y-axis with a reason."),
    ],
})
finish36(L)

# ---- 26 Nov additions: Visual / concrete support card on every problem + warm-up notes (qw6 part 3) ----
from lessons import _gd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _f(p):
    return f"({p[0]}, {p[1]})".replace("-", "−")


def _refl(pts, axis):
    new = [(-x, y) if axis == "y" else (x, -y) for x, y in pts]
    m = "y-axis (up and down)" if axis == "y" else "x-axis (across)"
    ch = "x" if axis == "y" else "y"
    return _S([f"Put a pencil (the mirror) on the {m} of a printed grid. Put counters on {', '.join(_f(p) for p in pts)}.",
               "For each counter, count the squares to the mirror, then put a new counter the same number of squares on the other side.",
               f"New points: {', '.join(_f(p) for p in new)}. Check with a small mirror or by folding tracing paper."],
              [f"Draw an arrow from each point to the mirror and on the same distance.", f"Write each pair: only the {ch} changes sign."],
              "“Same distance from the mirror, on the other side.”",
              RT(axis, [x for x, y in pts], [y for x, y in pts]))


SUP = {
    "prereq": [
        _S(["Walk a floor number line: −3 is 3 steps left of 0; 2 is 2 steps right.", "−3 is further left."], ["Mark −3 and 2 on a number line."], "“Negative numbers are left of 0.”",
           [_rl([-3, 2], "compare")]),
        _S(["Stand on 0. Walk back 4: −4."], ["Draw the jump from 0 back 4."], "“Left of 0 is negative.”", [dict(NLT, marks=[-4], jumps=[[0, -4, "− 4"]])]),
        _S(["On a floor grid walk from 0: 2 left, 1 up."], ["Draw the 2 arrows: across, then up."], "“Across first.”", RT("pt", [-2], [1])),
    ],
    "ido": [_refl([(3, 2)], "y"), _refl([(1, 1), (4, 1), (3, 4)], "y"), _refl([(-4, 1), (-1, 1), (-1, 3), (-4, 3)], "x")],
    "wedo": [_refl([(-2, 4)], "x"), _refl([(-3, 2), (1, 2), (0, 4), (-2, 4)], "x"),
             _S(["Put a counter on (4, −1). Mirror on the y-axis: count 4 squares to it, 4 past it.", "The counter lands on (−4, −1): the height did not change."],
                ["Draw the arrow across the y-axis. The y stays −1."], "“In the y-axis only x changes.”", RT("y", [4], [-1])),
             _refl([(2, 1), (5, 1), (5, 4), (2, 4)], "y")],
    "youdo": [_refl([(4, 3)], "y"), _refl([(2, 5)], "x"), _refl([(1, 2), (4, 2), (1, 5)], "y"), _refl([(-3, 5)], "x"),
              _refl([(1, 1), (2, 1), (2, 3), (4, 3), (4, 4), (1, 4)], "x"),
              _S(["Put a counter on (2, 3). Mirror it in the y-axis: (−2, 3). Mirror it in the x-axis: (2, −3).", "(−2, −3) needs 2 mirrors; (3, 2) is a swap, not a reflection."],
                 ["Draw both arrows from (2, 3)."], "“One mirror changes one sign.”", RT("both", [2], [3])),
              _S(["Use counters and a pencil mirror for each row.", "(5, 2) → (−5, 2) yes; (−1, −4) → (−1, 4) yes; (−6, 1) → (6, 1), not (−6, −1)."], ["Draw each pair of points."],
                 "“Which line is the mirror? That direction changes.”", RT("tf", [5, -6], [-4])),
              _S(["Put counters on the 4 vertices. Mirror in the y-axis: x changes sign.", "Then mirror those counters in the x-axis: y changes sign.", "Last: (−1, −2), (−4, −2), (−4, −5), (−1, −5)."],
                 ["Sketch the 3 rectangles on grid paper."], "“1 mirror at a time.”", RT("both", [1, 4], [2, 5]))],
    "exit": [_refl([(1, 1), (3, 1), (1, 4)], "x"), _refl([(-3, 2)], "y")],
}
for _k, _lst in SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_s)
L["exit"][0]["guide"] = _gd(tools=RT("x", [1, 3], [1, 4])) + L["exit"][0]["guide"]
L["exit"][1]["guide"] = _gd(tools=RT("y", [-3], [2])) + L["exit"][1]["guide"]

L["warm4_guides"] = [
    _gd(intro="We multiply 12 by 6.", steps=["10 × 6 = 60.", "2 × 6 = 12.", "60 + 12 = 72."], point="12 is 10 and 2, so 12 sixes is 10 sixes and 2 sixes.", ell="Frame: “12 times 6 is ___.”",
        tier2="Read down the 6 column of the chart.", watch="Writing 62. Response: “60 and 12.”", tools=[{"k": "multchart", "col": 6, "hit": [12, 6]}],
        support=_S(["Build 6 rows of 12 cubes, split at 10: 60 and 12."], ["Draw an area model 10 and 2 by 6."], "“12 is 10 and 2.”", [{"k": "array", "rows": 6, "cols": 12, "split": 10, "showTotal": True}])),
    _gd(intro="We round to the nearest 100.", steps=["5,280 is between 5,200 and 5,300.", "Look at the tens: 8.", "Round up: 5,300."], point="5,280 is past the halfway point 5,250, so it is nearer 5,300.",
        ell="Frame: “5,280 is nearer ___.”", tier2="Use the number line.", watch="Writing 5,200. Response: “Is it past 5,250?”",
        tools=[{"k": "numberline", "from": 5200, "to": 5300, "step": 10, "labels": "all", "marks": [5250, 5280]}],
        support=_S(["Build 5,280 with base-10. Is it nearer 52 or 53 hundreds?"], ["Draw the line 5,200 to 5,300. Mark 5,250 and 5,280."], "“Which hundred is it nearer?”",
                   [{"k": "numberline", "from": 5200, "to": 5300, "step": 10, "labels": "all", "marks": [5250, 5280]}])),
    _gd(intro="We find a fraction of an amount.", steps=["Share 25 into 5 equal parts: 5 each.", "Take 3 parts: 15."], point="The denominator 5 makes 5 equal parts; the numerator 3 takes 3 of them.",
        ell="Frame: “3 fifths of 25 is ___.”", tier2="Share 25 counters into 5 groups.", watch="Writing 5. Response: “Take 3 parts.”",
        tools=[{"k": "barmodel", "mode": "share", "total": 25, "groups": 5, "each": 5}],
        support=_S(["Share 25 counters into 5 equal groups: 5 each. Take 3 groups: 15."], ["Draw a bar of 25 in 5 parts. Shade 3."], "“5 equal parts, take 3.”",
                   [{"k": "barmodel", "mode": "share", "total": 25, "groups": 5, "each": 5}, {"k": "counters", "n": 25, "rows": 5}])),
    _gd(intro="We subtract 4-digit numbers.", steps=["Ones 5 − 8: exchange through the zeros: 15 − 8 = 7.", "Tens 9 − 4 = 5. Hundreds 9 − 3 = 6.", "Thousands 5 − 2 = 3: 3,657."],
        point="6,005 has no tens or hundreds, so we exchange 1 thousand into 10 hundreds, then 1 hundred into 10 tens, then 1 ten into 10 ones.",
        ell="Frame: “6,005 take away 2,348 is ___.”", tier2="Use the column method in steps.", watch="Writing 4,343 (smaller from larger). Response: “Top minus bottom. Exchange.”",
        tools=[{"k": "column", "op": "-", "a": "6005", "b": "2348"}],
        support=_S(["Build 6,005 with base-10.", "Exchange 1 thousand for 10 hundreds, 1 hundred for 10 tens, 1 ten for 10 ones. Take away 2,348."], ["Draw a bar: 6,005 = 2,348 + ?."],
                   "“Exchange when the top is too small.”", [{"k": "column", "op": "-", "a": "6005", "b": "2348"}, {"k": "barmodel", "mode": "partwhole", "whole": 6005, "parts": [2348, "?"], "answer": 3657}])),
]

# the renderer shows a warm-up box note from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Reflections in the x- and y-axis are Grade 6-8 (6.NS.C.6b, 8.G.A.3)."
