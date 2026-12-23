"""Grade 5 · Angles in quadrilaterals.
Sources: WRM Y6 Summer Block 1 (Shape) Step 7 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). The interior angles of any quadrilateral add up to 360°: a line from one vertex to the opposite
vertex splits it into 2 triangles, and 2 × 180° = 360° (or: the 4 corners fit around a point). A missing angle is
360° minus the angles we know; opposite angles of a parallelogram are equal; same letter, same size. Every shape is
drawn to its true angles. CCSS 4.MD.C.7 (angle measure is additive), 5.G.B.3. Test formats: 4-option multiple
choice, circle all that apply, True / False with "Explain", 2-step items with a working grid (multistep=True).
Simplified for Grade 5 (SPED / ELL). Pictures are our own. Year build yb59. The site lists this title in G5 W27."""
from defs._yb59_ang import (N, attach, finish_warm, guide, gd, big, fr, frs, choices, TF, wq, Wm, calc, mc, poly, around)

AN = lambda d: {"k": "angle", "deg": d}
BAR = lambda parts, ans: {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": parts + ["?"], "answer": ans}
Q = lambda ang, lens, labels, s=155, **k: poly(ang, lens, labels=labels, s=s, **k)

WARM4 = [
    calc("12 × 8 =", "96", "Multiplication facts", "fluency"),
    Wm(wq("2 lines cross. One angle is 40°. Find the vertically opposite angle.", None, "{B}°"), "40", "Find the angle vertically opposite 40°.",
       "Angles", "last week"),
    Wm(wq("Find the volume. The cuboid is 5 cm by 3 cm by 2 cm.", None, "{B} cm³"), "30", "Find the volume: 5 cm × 3 cm × 2 cm.", "Volume", "last month"),
    Wm(wq("Find 3/4 of 20.", None, "{B}"), "15", "Find 3 quarters of 20.", "Fractions of an amount", "last term"),
]

L = dict(
    id="G5_Angles_in_quadrilaterals", warm_h=30, check_h=46,
    tools=["angle", "protractor", "barmodel", "shapes2d"],
    grade="Grade 5",
    title="Angles in quadrilaterals",
    ican="I can find a missing angle in a quadrilateral.",
    ccss="4.MD.C.7, 5.G.B.3",
    wrm="WRM Year 6 · Summer Block 1 · Step 7",
    prereq=[
        dict(q=wq("The angles in a triangle sum to", None, "{B}°"), a="180", slide="Angles in a triangle sum to ___°"),
        dict(q=wq("Find angle x.", poly([70, 50, 60], [2], labels=[70, 50, "x"], s=120)) + big("x = {B}°"), a="60",
             slide="A triangle: 70°, 50° and x. Find x."),
        dict(q='<p class="big">360 − 285 =</p>', a="75", slide="360 − 285 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("quadrilateral", "a polygon with 4 sides"), ("interior angle", "an angle inside a shape, at a vertex"),
               ("sum", "the total when we add")],
        svg=Q([75, 105, 85, 95], [2.2, 1.5], [75, 105, 85, 95], diags=0),
        rule="The interior angles of a quadrilateral sum to 360°. 1 line splits it into 2 triangles: 2 × 180° = 360°.",
        stem="The angles in a quadrilateral sum to 360°. 360° − ___° = ___°.",
    ),
    ido=[
        dict(prompt="Find the sum of the angles in the square.", svg=Q([90, 90, 90, 90], [1.6, 1.6], None, ticks=[(0, 1, 2, 3)]),
             work=fr("4 × 90° = {B}°"), a="360",
             notes="4 right angles. 4 × 90 = 360. A full turn: the 4 corners fit around a point."),
        dict(prompt="Split the quadrilateral into 2 triangles. Find the sum of its angles.", svg=Q([70, 120, 80, 90], [2.2, 1.5], None, diags=0, arcs="all"),
             work=fr("2 × 180° = {B}°"), a="360",
             notes="The red line splits it into 2 triangles. Each triangle is 180°. 2 × 180 = 360. This works for every quadrilateral."),
        dict(prompt="Find angle x.", svg=Q([90, 90, 75, 105], [2.2, 1.6], [90, 90, "x", 105]),
             work=fr("x = {B}°"), a="75 (90 + 90 + 105 = 285; 360 − 285 = 75)",
             notes="Add the angles we know: 285. The 4 angles sum to 360, so x = 360 − 285 = 75."),
    ],
    wedo=[
        dict(prompt="Find angle y.", svg=Q([87, 113, 91, 69], [2.1, 1.7], [87, 113, 91, "y"]),
             work=fr("y = {B}°"), a="69 (87 + 113 + 91 = 291; 360 − 291 = 69)"),
        dict(prompt="This is a parallelogram. Find angle x.", svg=Q([80, 100, 80, 100], [2.2, 1.4], [80, 100, "x", 100], par=[(0, 2), (1, 3)]),
             work=fr("x = {B}°"), a="80 (opposite angles are equal; 360 − 280 = 80)"),
        dict(prompt="Tamim says: “This quadrilateral has exactly 3 right angles.” Circle True or False. Explain.",
             svg=Q([90, 90, 90, 90], [2.2, 1.4], [90, 90, 90, "?"]), work=TF + fr("360° − 270° = {B}°"),
             a="False. 3 right angles are 270°. 360 − 270 = 90, so the 4th angle is a right angle too."),
        dict(prompt="Circle the set that can be the angles of a quadrilateral.", svg=None,
             work=mc(["90°, 90°, 90°, 80°", "100°, 80°, 100°, 80°", "120°, 60°, 90°, 100°", "70°, 70°, 70°, 70°"]), a="b) (sum 360°)"),
    ],
    youdo=[
        dict(stars=1, prompt="Find angle a.", svg=Q([90, 63, 117, 90], [2.3, 1.6], [90, 63, "a", 90]), work=fr("a = {B}°"), a="117"),
        dict(stars=1, prompt="Find angle x.", svg=Q([70, 110, 80, 100], [2.4, 1.4], [70, 110, 80, "x"]), work=fr("x = {B}°"), a="100"),
        dict(stars=1, prompt="Find angle b.", svg=Q([57, 57, 123, 123], [2.8, 1.6], [57, "b", 123, 123], par=[(0, 2)]), work=fr("b = {B}°"), a="57"),
        dict(stars=2, prompt="This is a parallelogram. Find angle c.", svg=Q([45, 135, 45, 135], [2.2, 1.9], [45, 135, "c", 135], par=[(0, 2), (1, 3)]),
             work=fr("c = {B}°"), a="45"),
        dict(stars=2, prompt="Circle all the sets that can be the angles of a quadrilateral.", svg=None,
             work=choices(["90°, 90°, 90°, 90°", "100°, 100°, 80°, 80°", "120°, 120°, 60°, 90°", "150°, 30°, 150°, 30°"]),
             a="90°, 90°, 90°, 90° and 100°, 100°, 80°, 80° and 150°, 30°, 150°, 30° (each sum is 360°)"),
        dict(stars=2, prompt="A quadrilateral has angles 85°, 95°, 120° and x. Find x.", svg=None, work=True, multistep=True,
             a="85 + 95 + 120 = 300; 360 − 300 = 60"),
        dict(stars=3, prompt="This is a kite. The 2 angles marked x are equal. Find x.",
             svg=Q([104, 94, 68, 94], [1.0, 1.8], [104, "x", 68, "x"], ticks=[(0, 3), (1, 2)], rot=-142), work=True, multistep=True,
             a="104 + 68 = 172; 360 − 172 = 188; 188 ÷ 2 = 94"),
        dict(stars=3, prompt="Wafa says: “My shape has 4 equal sides, so every angle is 90°.” Circle True or False. Explain.",
             svg=Q([61, 119, 61, 119], [1.6, 1.6], [61, 119, 61, 119], ticks=[(0, 1, 2, 3)]),
             work=TF + fr("A {B} has 4 equal sides. Its angles are not all 90°."), a="False; rhombus"),
    ],
    exit=[
        dict(prompt="Find angle a.", svg=Q([156, 64, 97, 43], [1.2, 2.2], [156, 64, "a", 43], s=190), work=fr("a = {B}°"), a="97"),
        dict(prompt="Find angle x.", svg=Q([90, 90, 50, 130], [1.6, 2.2], [90, 90, "x", 130]), work=fr("x = {B}°"), a="50"),
    ],
)
L["student_intro"] = "In this lesson we will find missing angles in quadrilaterals. The 4 angles sum to 360°."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, 2 crossing straws for box 2, cubes for box 3 and counters for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Summer · Block 1 · Step 7 · Angles in a quadrilateral"
L["guide_url"] = "https://drive.google.com/file/d/1HHlTSx7Q6AIPW8JItk75Bj_HHozvuQLk/view"
L["guide"] = guide(
    one="Any quadrilateral splits into 2 triangles, so its interior angles sum to 2 × 180° = 360°: “The angles in a quadrilateral sum to 360°. 360° − ___° = ___°.”",
    dnm="use 360°, not 180°; add ALL the known angles first. Opposite angles of a parallelogram are equal. Same letter, same size.",
    model="A quadrilateral split into 2 triangles by 1 line from a vertex; then a bar model: the whole bar is 360°, the parts are the angles.",
    avoid="Measuring with a protractor (calculate). Using 180°. Thinking 4 equal sides means 4 right angles (a rhombus has 4 equal sides).",
    strands=["multiplication facts (fluency)", "angles (last week)", "volume (last month)", "fractions of an amount (last term)"],
    checks=["Angles in a triangle sum to 180°.", "Missing angle in a triangle: 180 − 120 = 60.", "360 − 285 = 75."],
    gate="if the triangle sum (180°) is not secure, fold the corners of a paper triangle onto a straight line first.",
    vocab=[("quadrilateral", "a polygon with 4 sides"), ("interior angle", "an angle inside a shape"), ("sum", "the total")],
    words=["“A quadrilateral is 2 triangles: 2 × 180° = 360°.”", "“Add the angles you know. Then take the total from 360°.”",
           "“Opposite angles of a parallelogram are equal.”", "“Check: do the 4 angles add to 360°?”"],
    routine="Point to each interior angle, say the 4 angles sum to 360°, add the known angles, subtract from 360, check the 4 add to 360.",
    route=["A square: 4 × 90° = 360°.", "Any quadrilateral: 1 line makes 2 triangles, 2 × 180° = 360°.", "One angle missing: add the 3 known, subtract from 360.",
           "Parallelogram: opposite angles are equal.", "Equal angles (kite, same letter): share what is left.", "Reason: 3 right angles force a 4th; 4 equal sides do not force 90°."],
    ido_watch=["<b>Subtracts from 180°:</b> “How many triangles make this shape? 2 × 180 = ?”",
               "<b>Subtracts only one angle from 360:</b> “Add ALL the angles you know first.”"],
    talk="Partner A adds the known angles aloud; partner B says “360 − ___ = ___” and checks the 4 angles sum to 360.",
    wedo_watch=["<b>Agrees with Tamim:</b> “3 right angles are 270°. What is left for the 4th?”",
                "<b>Picks a set because it has 4 angles:</b> “Add them. Is the sum 360?”"],
    stuck="Draw the line that makes 2 triangles. Use a bar model: 360 on top, the known angles and ? below.",
    indep="Check every student's first ★ problem within 2 minutes. Read each question aloud. Bar model cards on the tables.",
    skip="Protect: one missing angle (360 − sum). Leave the kite and the rhombus reasoning (★★★) until the 360 method is secure.",
    exits=["97°: 64 + 156 + 43 = 263; 360 − 263 = 97.", "50°: 90 + 90 + 130 = 310; 360 − 310 = 50."],
    show="Show a quadrilateral with 3 angles known. “What is the missing angle? Which fact did you use?” (The angles sum to 360°.)",
    stems="“The angles in a quadrilateral sum to 360°.” “___ + ___ + ___ = ___. 360 − ___ = ___.” “It is false because ___.”",
    support="Paper quadrilaterals to tear (the 4 corners fit around a point), a ruler to draw the split line, bar model cards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: quadrilateral, interior angle, sum.",
                      point="A line from one vertex to the opposite vertex makes 2 triangles; each is 180°, so every quadrilateral is 360°.",
                      ell="Trace the 4 sides: “quad = 4”. Point inside each corner: “interior angle”. Add aloud: “sum = total”.",
                      student="“The angles in a quadrilateral sum to 360° because it is 2 triangles.” Rehearse: choral, partner, on your own.",
                      tier2="Tear the 4 corners off a paper quadrilateral and put them around a dot: they make a full turn.",
                      watch="Students who say 180° for any shape. Response: “Count the triangles: 2 × 180.”")

attach(L, {
    "prereq": [
        N("In this problem we recall the triangle sum.", "The 3 angles of a triangle make a straight line: 180°.", ["Think of the torn corners.", "They make a straight line.", "Write 180."],
          "Frame: “The angles in a triangle sum to 180°.”", "Tear the corners of a paper triangle.", "Writing 360. Response: “That is 4 corners. A triangle has 3.”", tools=[AN(180)]),
        N("In this problem we find an angle in a triangle.", "70 + 50 = 120; 180 − 120 = 60°.", ["Add 70 + 50.", "180 − 120.", "Write 60."],
          "Frame: “180° − 120° = 60°.”", "Bar model: 180 on top.", "Writing 240. Response: “A triangle is 180, not 360.”", tools=[{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [70, 50, "?"], "answer": 60}, AN(60)]),
        N("In this problem we subtract from 360.", "360 − 285 = 75: count on from 285 to 360.", ["285 + 15 = 300.", "300 + 60 = 360.", "15 + 60 = 75."],
          "Frame: “360 − 285 = 75.”", "Count on with a number line.", "Writing 125. Response: “Count on to 300 first.”",
          tools=[{"k": "numberline", "from": 280, "to": 360, "step": 5, "jumps": [[285, 300, ""], [300, 360, ""]]}]),
    ],
    "ido": [
        N("In this problem we add the angles of a square.", "4 right angles: 4 × 90° = 360°.", ["Point to the 4 square marks.", "Add 90 four times.", "Write 360."],
          "Frame: “4 × 90° = 360°.”", "Fit 4 square corners around a dot.", "Writing 180. Response: “Count the right angles: 4.”", say="“The corners fit around a point: 360°.”",
          tools=[AN(90)]),
        N("In this problem we split a quadrilateral.", "1 line from a vertex makes 2 triangles; 2 × 180° = 360° for any quadrilateral.",
          ["Draw the line from 1 vertex.", "Count the triangles: 2.", "2 × 180 = 360."], "Frame: “2 triangles, so 2 × 180° = 360°.”", "Cut a paper quadrilateral on the line.",
          "Drawing both lines (4 triangles). Response: “One line only, from one vertex.”", say="“Every quadrilateral is 2 triangles.”", tools=[{"k": "barmodel", "mode": "equal", "groups": 2, "each": 180, "total": "?", "answer": 360, "unit": "°"}]),
        N("In this problem we find a missing angle.", "90 + 90 + 105 = 285; 360 − 285 = 75°.", ["Add the 3 known angles: 285.", "360 − 285.", "Write 75."],
          "Frame: “The angles I know sum to 285°. 360° − 285° = 75°.”", "Bar model: 360 on top; 90, 90, 105, ? below.", "Writing 255 (360 − 105). Response: “Add ALL the known angles.”",
          say="“Add first, then subtract.”", tools=[BAR([90, 90, 105], 75)]),
    ],
    "wedo": [
        N("In this problem we find a missing angle.", "87 + 113 + 91 = 291; 360 − 291 = 69°.", ["Add the 3 angles: 291.", "360 − 291.", "Write 69."],
          "Frame: “The angles I know sum to 291°.”", "Add 2 angles, then the third.", "Writing 89 (180 − 91). Response: “A quadrilateral is 360.”", tools=[BAR([87, 113, 91], 69)]),
        N("In this problem we use a parallelogram.", "Opposite angles are equal, so x = 80°. Check: 80 + 100 + 80 + 100 = 360.", ["Find the angle opposite x: 80°.", "Opposite angles are equal.", "Write 80."],
          "Frame: “Opposite angles of a parallelogram are equal.”", "Trace the pairs of opposite angles.", "Writing 100. Response: “Which angle is opposite x?”", tools=[AN(80)]),
        N("In this problem we check Tamim.", "3 right angles are 270°. 360 − 270 = 90, so the 4th angle is 90° too: 4 right angles, not 3.",
          ["Add 3 right angles: 270.", "360 − 270 = 90.", "Circle False."], "Frame: “It is false because the 4th angle is 90° too.”", "Draw it on grid paper.",
          "Circling True. Response: “What is left for the 4th angle?”", tools=[AN(90)]),
        N("In this problem we choose a set.", "The 4 angles must sum to 360°: only b) does (100 + 80 + 100 + 80).", ["Add each set.", "Find 360.", "Circle b."],
          "Frame: “___ + ___ + ___ + ___ = 360, so it works.”", "Add the sets in pairs.", "Circling a) (it looks right). Response: “Add it: 350.”", tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [100, 80, 100, 80], "answer": 360}]),
    ],
    "youdo": [
        N("In this problem we find a missing angle.", "90 + 63 + 90 = 243; 360 − 243 = 117°.", ["1. Add the 3 angles.", "2. 360 − 243.", "3. Write 117."],
          "Frame: “360° − 243° = 117°.”", "Bar model card.", "Writing 27 (90 − 63). Response: “Use 360.”", tell="“The square marks are 90°.”", tools=[BAR([90, 63, 90], 117)]),
        N("In this problem we find a missing angle.", "70 + 110 + 80 = 260; 360 − 260 = 100°.", ["1. Add the 3 angles.", "2. 360 − 260.", "3. Write 100."],
          "Frame: “The angles I know sum to 260°.”", "Add 2 angles, then the third.", "Writing 80 (180 − 100). Response: “Subtract from 360, not 180.”", tell="“Add first, then subtract.”",
          tools=[BAR([70, 110, 80], 100)]),
        N("In this problem we find a missing angle.", "57 + 123 + 123 = 303; 360 − 303 = 57°. The 2 bottom angles match.", ["1. Add the 3 angles.", "2. 360 − 303.", "3. Write 57."],
          "Frame: “b is 57°.”", "Add 123 + 123 first.", "Writing 123. Response: “Add the 3 known angles.”", tell="“Check: the 4 angles sum to 360.”",
          tools=[BAR([57, 123, 123], 57)]),
        N("In this problem we use a parallelogram.", "c is opposite 45°, so c = 45°. Check: 45 + 135 + 45 + 135 = 360.", ["1. Find the angle opposite c.", "2. Opposite angles are equal.", "3. Write 45."],
          "Frame: “c is opposite 45°, so c = 45°.”", "Trace opposite angles.", "Writing 135. Response: “Which angle is opposite c?”", tell="“Opposite angles are equal.”", tools=[AN(45)]),
        N("In this problem we circle all that apply.", "A set works when its sum is 360°: 4 × 90, 100 + 100 + 80 + 80 and 150 + 30 + 150 + 30. 120 + 120 + 60 + 90 = 390.",
          ["1. Add each set.", "2. Is it 360?", "3. Circle every set that makes 360."], "Frame: “It sums to 360, so yes.”", "Add in pairs.", "Circling only one. Response: “Circle all.”",
          tell="“Circle all. Add each set.”", tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [120, 120, 60, 90], "answer": 390}]),
        N("In this problem there is no picture.", "85 + 95 + 120 = 300; 360 − 300 = 60°.", ["1. Add the 3 angles on the grid.", "2. 360 − 300.", "3. Write 60."],
          "Frame: “The angles I know sum to 300°.”", "Sketch a quadrilateral and label it.", "Writing 300 (the sum). Response: “Now take it from 360.”",
          tell="“Write the sum first, then subtract.”", tools=[BAR([85, 95, 120], 60)]),
        N("In this problem 2 angles are equal.", "104 + 68 = 172; 360 − 172 = 188; the 2 equal angles share 188: 94° each.", ["1. Add 104 + 68.", "2. 360 − 172 = 188.", "3. 188 ÷ 2 = 94."],
          "Frame: “The 2 x angles share 188°, so x = 94°.”", "Fold the kite on its line of symmetry.", "Writing 188. Response: “There are 2 angles marked x.”",
          tell="“Same letter means same size.”", reveals="Shares the rest between equal angles. Skip if overloaded.", tools=[BAR([104, 68], 188)]),
        N("In this problem we check Wafa.", "A rhombus has 4 equal sides but angles 61° and 119°: equal sides do not make right angles.",
          ["1. Look at the angles: 61°, 119°.", "2. Not 90°.", "3. Circle False. Write rhombus."], "Frame: “It is false because a rhombus has 4 equal sides but no right angles.”",
          "Push a square of straws into a rhombus.", "Circling True. Response: “Are the angles 90°?”", tell="“Look at the angles, not the sides.”",
          reveals="Separates equal sides from equal angles. Skip if overloaded.", tools=[{"k": "shapes2d", "shapes": ["rhombus", "square"], "show": ["angles"]}, AN(61)]),
    ],
    "exit": [
        N("In this problem we find a missing angle.", "64 + 156 + 43 = 263; 360 − 263 = 97°.", ["Add, then subtract from 360."], "Read the question aloud.",
          "Read aloud; no prompting.", "Using 180. Note it.", reveals="Uses the 360° sum."),
        N("In this problem we find a missing angle.", "90 + 90 + 130 = 310; 360 − 310 = 50°.", ["Add, then subtract from 360."], "Read the question aloud.",
          "Read aloud.", "Forgetting a right angle. Note it.", reveals="Uses right-angle marks."),
    ],
})


# ---- 26 Nov additions: Visual / concrete support card on every problem + warm-up notes (qw6 part 3) ----
from lessons import _gd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _miss(known, ans, x="x"):
    tot = sum(known); ks = " + ".join(str(k) for k in known)
    return _S([f"Draw the quadrilateral on paper. Tear off the 4 corners.", "Fit the corners around a dot: they make a full turn, 360°.",
               f"The known corners {ks} make {tot}°. The gap left is {x}."],
              [f"Draw a bar for 360°. Split it into {ks} and ?.", f"{tot} + ? = 360, so ? = {ans}°."],
              "“The 4 angles fill a full turn, so they sum to 360°.”", [BAR(list(known), ans), AN(ans)])


SUP = {
    "prereq": [
        _S(["Cut out a paper triangle. Tear off the 3 corners.", "Put the corners side by side on a ruler edge.", "They make a straight line: 180°."],
           ["Draw a triangle. Color the 3 angles.", "Draw the 3 colored angles in a row on a straight line."], "“3 corners make a straight line, a half turn.”", [AN(180)]),
        _S(["Tear the 3 corners off a paper triangle with 70° and 50° marked.", "Put them on a straight line: 70 + 50 = 120.", "The third corner fills the rest: 60°."],
           ["Draw a bar for 180°. Split it into 70, 50 and ?.", "180 − 120 = 60."], "“The 3 angles make a straight line, 180°.”",
           [{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [70, 50, "?"], "answer": 60}]),
        _S(["Count on with base-10: 285 + 5 = 290, + 10 = 300.", "Add 6 tens: 360.", "Count what you added: 5 + 10 + 60 = 75."],
           ["Draw a number line from 285 to 360.", "Jump to 300 (15), then to 360 (60). 15 + 60 = 75."], "“Subtract by counting on to 360.”",
           [{"k": "numberline", "from": 280, "to": 360, "step": 5, "jumps": [[285, 300, "+ 15"], [300, 360, "+ 60"]]}]),
    ],
    "ido": [
        _S(["Take 4 square paper corners (right angles).", "Fit them round a dot: no gap.", "4 × 90° = 360°, a full turn."],
           ["Draw a square. Mark the 4 right angles.", "Draw a bar of 4 equal parts of 90: 360."], "“4 right angles make a full turn.”",
           [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 90, "total": "?", "answer": 360}, AN(90)]),
        _S(["Cut out a paper quadrilateral. Cut on 1 line from a vertex to the opposite vertex.", "Now there are 2 triangles.", "Each triangle is 180°: 180 + 180 = 360."],
           ["Draw the quadrilateral and the red line.", "Shade one triangle. Write 180° in each triangle."], "“Every quadrilateral splits into 2 triangles.”",
           [{"k": "barmodel", "mode": "equal", "groups": 2, "each": 180, "total": "?", "answer": 360}]),
        _miss([90, 90, 105], 75),
    ],
    "wedo": [
        _miss([87, 113, 91], 69, "y"),
        _S(["Cut out a paper parallelogram. Cut it on the line from corner to corner.", "Turn one triangle around: it fits on the other.", "So opposite angles match: x = 80°."],
           ["Draw the parallelogram. Color 80° and x the same color.", "Check: 80 + 100 + 80 + 100 = 360."], "“Opposite angles of a parallelogram are equal.”",
           [AN(80), {"k": "shapes2d", "shape": "parallelogram", "show": ["angles"]}]),
        _S(["Make 3 right angles with paper corners. Fit them round a dot.", "The gap left is a quarter turn: 90°.", "So the 4th angle is a right angle too."],
           ["Draw a bar for 360. Split into 90, 90, 90 and ?.", "360 − 270 = 90."], "“3 right angles leave room for 1 more right angle.”",
           [BAR([90, 90, 90], 90), AN(90)]),
        _S(["Write each set on a card.", "Add each set with base-10: only 100 + 80 + 100 + 80 makes 360.", "The others make 350, 370 and 280."],
           ["Draw a bar of 360 under each set's bar.", "Circle the set that fits exactly."], "“The 4 angles must sum to 360°.”",
           [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [100, 80, 100, 80], "answer": 360}]),
    ],
    "youdo": [
        _miss([90, 63, 90], 117, "a"),
        _miss([70, 110, 80], 100),
        _miss([57, 123, 123], 57, "b"),
        _S(["Cut out a paper parallelogram. Cut it corner to corner.", "Turn one triangle: 45° fits on c.", "c = 45°."],
           ["Color the 2 opposite angles the same color.", "Check: 45 + 135 + 45 + 135 = 360."], "“Opposite angles of a parallelogram are equal.”",
           [AN(45), {"k": "shapes2d", "shape": "parallelogram", "show": ["angles"]}]),
        _S(["Write each set on a card.", "Add each set in pairs: 90 + 90 + 90 + 90, 100 + 100 + 80 + 80, 150 + 30 + 150 + 30 make 360.", "120 + 120 + 60 + 90 = 390: too much."],
           ["Draw a 360 bar. Draw each set's bar under it.", "Circle every set that fits exactly."], "“A set works only if its sum is 360°.”",
           [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [120, 120, 60, 90], "answer": 390}]),
        _miss([85, 95, 120], 60),
        _S(["Fold a paper kite on its line of symmetry: the 2 x angles match.", "Tear off 104° and 68°: together 172°. The rest of the full turn is 188°.", "Share 188° into 2 equal angles: 94° each."],
           ["Draw a bar for 360. Parts: 104, 68, x, x.", "360 − 172 = 188. 188 ÷ 2 = 94."], "“Same letter, same size: the 2 x angles share what is left.”",
           [BAR([104, 68], 188), {"k": "barmodel", "mode": "share", "total": 188, "groups": 2, "each": "?", "answer": 94}]),
        _S(["Make a square from 4 equal straws.", "Push it over: it is a rhombus. The sides stay equal.", "The angles change to 61° and 119°: not 90°."],
           ["Draw a square and a rhombus with the same side.", "Mark the angles: 90° and 61°, 119°."], "“Equal sides do not mean right angles.”",
           [{"k": "shapes2d", "shapes": ["rhombus", "square"], "show": ["angles"]}, AN(61)]),
    ],
    "exit": [
        _miss([64, 156, 43], 97, "a"),
        _miss([90, 90, 130], 50),
    ],
}
for _k, _lst in SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_s)
L["exit"][0]["guide"] = _gd(tools=[BAR([64, 156, 43], 97)]) + L["exit"][0]["guide"]
L["exit"][1]["guide"] = _gd(tools=[BAR([90, 90, 130], 50)]) + L["exit"][1]["guide"]

L["warm4_guides"] = [
    _gd(intro="We multiply 12 by 8.", steps=["Split 12 into 10 and 2.", "10 × 8 = 80. 2 × 8 = 16.", "80 + 16 = 96."], point="12 groups of 8 is 10 groups of 8 and 2 more groups of 8.",
        ell="Frame: “12 times 8 is ___.”", tier2="Read the chart down the 8 column.", watch="Writing 86. Response: “10 × 8 and 2 × 8. Add both.”",
        tools=[{"k": "multchart", "col": 8, "hit": [12, 8]}, {"k": "array", "rows": 8, "cols": 12, "split": 10, "showTotal": True}],
        support=_S(["Build 8 rows of 12 cubes.", "Split each row into 10 and 2.", "Count 80 and 16: 96."], ["Draw an area model 12 by 8. Split 12 into 10 and 2.", "80 + 16 = 96."],
                   "“12 is 10 and 2, so 12 eights is 10 eights and 2 eights.”", [{"k": "array", "rows": 8, "cols": 12, "split": 10, "showTotal": True}])),
    _gd(intro="We find a vertically opposite angle.", steps=["Find the angle across the cross.", "Vertically opposite angles are equal.", "Write 40."],
        point="Each angle and its neighbor make a straight line, 180°, so the 2 opposite angles are both 180 − 140 = 40.",
        ell="Frame: “Vertically opposite angles are equal.”", tier2="Cross 2 straws and point to the opposite angle.", watch="Writing 140. Response: “That one is next to 40. Which one is across?”",
        tools=[AN(40)], support=_S(["Cross 2 straws. Make one angle 40°.", "Turn the straws: the angle across the cross is the same size."],
                                   ["Draw 2 crossing lines. Color 40° and the angle across it the same color."], "“Across the cross, the angles match.”", [AN(40), AN(140)])),
    _gd(intro="We find the volume of a cuboid.", steps=["1 layer: 5 × 3 = 15 cubes.", "2 layers: 15 × 2 = 30.", "Write 30 cm³."], point="Volume counts the cubes inside: one layer, then the number of layers.",
        ell="Frame: “The volume is ___ cubic centimeters.”", tier2="Build it with cubes.", watch="Adding 5 + 3 + 2 = 10. Response: “Count the cubes in 1 layer.”",
        tools=[{"k": "volume", "l": 5, "w": 3, "h": 2, "layers": True}],
        support=_S(["Build a layer of 5 by 3 cubes: 15.", "Put a second layer on top: 30 cubes."], ["Draw the cuboid. Draw the layer lines.", "15 + 15 = 30."],
                   "“1 layer is 15 cubes. 2 layers are 30 cubes.”", [{"k": "volume", "l": 5, "w": 3, "h": 2, "layers": True}])),
    _gd(intro="We find a fraction of an amount.", steps=["Share 20 into 4 equal parts: 5 each.", "Take 3 parts: 3 × 5.", "Write 15."], point="The denominator 4 shares 20 into 4 equal parts; the numerator 3 takes 3 of them.",
        ell="Frame: “3 fourths of 20 is ___.”", tier2="Share 20 counters into 4 groups.", watch="Writing 5 (only 1 part). Response: “How many parts do we take? 3.”",
        tools=[{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": 5}, {"k": "counters", "n": 20, "rows": 5}],
        support=_S(["Share 20 counters into 4 equal groups: 5 in each.", "Take 3 groups: 15."], ["Draw a bar for 20 split into 4 equal parts.", "Shade 3 parts: 5 + 5 + 5 = 15."],
                   "“4 equal parts, take 3 of them.”", [{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": 5}, {"k": "counters", "n": 20, "rows": 5}])),
]

# the renderer shows a warm-up box note from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: The angle sum of a quadrilateral (360°) is Grade 7-8 (7.G.B.5, 8.G.A.5)."
