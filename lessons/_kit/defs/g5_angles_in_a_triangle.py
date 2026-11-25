"""Grade 5 · Angles in a triangle.
Sources: WRM Y6 Summer Block 1 (Shape) Step 4 teaching slides, worksheet, answers, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). The 3 interior angles of any triangle add to 180°: tear the 3 corners off a paper triangle and
they fit on a straight line. Missing angle = 180° − (the 2 known angles); a right-angle square counts as 90°. Always give
the reason. Triangles are drawn to their true angles. Simplified for Grade 5 (SPED / ELL); whole-number angles only.
Test formats practised: multiple choice and "circle all that apply" (which angles make a triangle), True / False with
"Explain", 2-step problems with their own working grid (multistep=True). Year build yb58."""
from defs._yb58 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, tri, on_line)
from defs._yb48 import angles_row

ANG = lambda deg: {"k": "angle", "deg": deg}
BAR = lambda parts: {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": parts}
SH = [{"k": "shapes2d", "shapes": ["triangle", "right triangle"], "show": ["angles"]}]
DEG = "{B} °"

WARM4 = [
    calc("6 × 7 =", "42", "Multiplication facts", "fluency"),
    Wm(wq("Circle the acute angle.", angles_row([120, 90, 35], R=80)), "C", "Which angle is acute: A, B or C?", "Classify angles", "last week"),
    Wm(wq("A rectangle is 7 cm long and 4 cm wide. Find the area.") + big("{B} square cm"), "28 square cm",
       "7 cm by 4 cm. Find the area.", "Area and perimeter", "last month"),
    calc("1/2 + 1/3 =", "5/6", "Add fractions", "last term"),
]

L = dict(
    id="G5_Angles_in_a_triangle", warm_h=30, check_h=46,
    tools=["angle", "protractor", "shapes2d", "barmodel"],
    grade="Grade 5",
    title="Angles in a triangle",
    ican="I can find a missing angle in a triangle because the angles add to 180°.",
    ccss="4.MD.C.7",
    wrm="WRM Year 6 · Summer Block 1 · Step 4",
    prereq=[
        calc("92 + 47 =", "139", "Add", "check"),
        calc("180 − 139 =", "41", "Subtract", "check"),
        dict(q=wq("Find a.", on_line([125], ["125°", "a"], R=160)) + big("a = {B} °"), a="55°", slide="125° and a are on a straight line. Find a."),
    ],
    intro=dict(
        vocab=[("triangle", "a shape with 3 sides and 3 angles"), ("interior angle", "an angle inside a corner of a shape"),
               ("sum", "the total when we add")],
        svg=tri(60, 50, ["60°", "50°", "70°"]),
        rule="The 3 angles inside a triangle add to 180°. Add the 2 angles you know. Subtract from 180°.",
        stem="Angles in a triangle add to 180°, so x = 180° − ___° = ___°.",
    ),
    ido=[
        dict(prompt="Find the sum of the 3 angles.", svg=tri(70, 50, ["70°", "50°", "60°"]), work=fr("70 + 50 + 60 = {B} °"),
             a="180°", notes="Tear the 3 corners off a paper triangle. Put them side by side: they make a straight line, 180°. Every triangle does this."),
        dict(prompt="Find x.", svg=tri(92, 47, ["92°", "47°", "x"]), work=fr("x = " + DEG), a="92 + 47 = 139; x = 180° − 139° = 41°",
             notes="Add the 2 angles you know: 139. Angles in a triangle add to 180°: x = 180 − 139 = 41°.", multistep=True),
        dict(prompt="Find p.", svg=tri(90, 32, [None, "32°", "p"], right=0), work=fr("p = " + DEG), a="90 + 32 = 122; p = 180° − 122° = 58°",
             notes="The square is a right angle: 90°. 90 + 32 = 122. p = 180 − 122 = 58°.", multistep=True),
    ],
    wedo=[
        dict(prompt="Find x.", svg=tri(65, 45, ["65°", "45°", "x"]), work=fr("x = " + DEG), a="x = 180° − 110° = 70°", multistep=True),
        dict(prompt="Find y.", svg=tri(90, 28, [None, "28°", "y"], right=0), work=fr("y = " + DEG), a="y = 180° − 118° = 62°", multistep=True),
        dict(prompt="Tiny says: “A triangle can have 2 obtuse angles.” Circle True or False. Explain.",
             work=TF + fr("2 obtuse angles add to more than {B} °."), a="False. 2 obtuse angles are more than 180° together."),
        dict(prompt="Which 3 angles can be the angles of a triangle? Circle it.",
             work=mc(["60°, 60°, 70°", "90°, 45°, 45°", "100°, 50°, 40°", "30°, 30°, 30°"]), a="b) 90°, 45°, 45° (they add to 180°)"),
    ],
    youdo=[
        dict(stars=1, prompt="Find a.", svg=tri(50, 60, ["50°", "60°", "a"]), work=fr("a = " + DEG), a="a = 180° − 110° = 70°"),
        dict(stars=1, prompt="Find b.", svg=tri(40, 100, ["40°", "100°", "b"], base=300), work=fr("b = " + DEG), a="b = 180° − 140° = 40°"),
        dict(stars=1, prompt="Find c.", svg=tri(90, 45, [None, "45°", "c"], right=0), work=fr("c = " + DEG), a="c = 180° − 135° = 45°"),
        dict(stars=2, prompt="Find d.", svg=tri(35, 75, ["35°", "75°", "d"]), work=fr("d = " + DEG), a="d = 180° − 110° = 70°", multistep=True),
        dict(stars=2, prompt="Circle all the sets that can be the angles of a triangle.",
             work=choices(["50°, 60°, 70°", "90°, 80°, 20°", "100°, 40°, 40°", "60°, 60°, 60°"]),
             a="50°, 60°, 70° · 100°, 40°, 40° · 60°, 60°, 60° (each adds to 180°)"),
        dict(stars=2, prompt="Tiny says: “x = 135° because 180 − 45 = 135.” Circle True or False. Find x.", svg=tri(45, 60, ["45°", "60°", "x"]),
             work=TF + fr("x = " + DEG), a="False. Tiny left out 60°: x = 180 − 105 = 75°.", multistep=True),
        dict(stars=3, prompt="The triangle has a right angle. The other 2 angles are equal. Find a.", svg=tri(90, 45, [None, "a", "a"], right=0),
             work=fr("a = " + DEG), a="180 − 90 = 90; 90 ÷ 2 = 45°", multistep=True),
        dict(stars=3, prompt="y is 2 times x. Find x and y.", svg=tri(60, 40, ["60°", "x", "y"]), work=frs("x = " + DEG, "y = " + DEG),
             a="x + y = 180 − 60 = 120; 3 equal parts: 40. x = 40°, y = 80°", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Find x. Write the reason.", svg=tri(58, 25, ["58°", "25°", "x"], base=380),
             work=fr("x = " + DEG + " because angles in a triangle add to 180°."), a="x = 97°"),
        dict(wide=True, prompt="Find p.", svg=tri(90, 37, [None, "37°", "p"], right=0, base=260), work=fr("p = " + DEG), a="p = 53°"),
    ],
)
L["student_intro"] = "In this lesson we will find missing angles in triangles. The 3 angles add to 180°."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a paper right angle for box 2, a grid for box 3 and fraction bars for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Summer · Block 1 · Step 4 · Angles in a triangle"
L["guide_url"] = "https://drive.google.com/file/d/11AvSOciC7mQZigQeVcL9tX6nWW4Ajof_/view"
L["guide"] = guide(
    one="The 3 angles inside any triangle add to 180°: “Angles in a triangle add to 180°, so the missing angle is 180° − (___ + ___).”",
    dnm="show WHY first: tear the 3 corners and line them up on a straight line (180°). A right-angle square is 90°: include it.",
    model="Tear-and-arrange: the 3 torn corners make a straight line; then a 180° bar split into the known angles and the missing one.",
    avoid="Stating “180°” as a rule with no proof; isosceles and equilateral special cases (next step); decimals.",
    strands=["multiplication facts (fluency)", "classify angles (last week)", "area (last month)", "add fractions (last term)"],
    checks=["92 + 47 = 139.", "180 − 139 = 41.", "125° and a on a line: 55°."],
    gate="if “angles on a straight line add to 180°” is not secure, stay on it: the triangle fact is proved from it.",
    vocab=[("triangle", "a shape with 3 sides and 3 angles"), ("interior angle", "an angle inside a corner of a shape"), ("sum", "the total when we add")],
    words=["“How many angles does a triangle have?”", "“What do the 3 angles add to? How do you know?”", "“Which 2 angles do we know? What is left?”",
           "“Have you included the right angle?”"],
    routine="Find the 2 known angles (a square is 90), add them, subtract from 180, give the reason, check the 3 add to 180.",
    route=["Recap: angles on a straight line add to 180°.", "Tear the 3 corners of a paper triangle: they make a straight line.",
           "Check one: 70 + 50 + 60 = 180.", "Find x: add the 2 known, subtract from 180.", "A right-angle square counts as 90°.",
           "Then reasoning: 2 obtuse angles? Which sets make a triangle?"],
    ido_watch=["<b>Forgets the right angle:</b> “The square is 90°. Add it in.”", "<b>Adds only (answer more than 180):</b> “180 is the whole. Take the parts away.”"],
    talk="Partner A says the 2 known angles and their sum; partner B says 180 − the sum and the reason.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Try 100 + 100. Is there any angle left?”", "<b>Circles a):</b> “Add them: 190. Is that 180?”"],
    stuck="Give a paper triangle to tear. Ask first: “What do the 2 known angles add to?” then “180 − that?”",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. 2-step problems have a grid to work on.",
    skip="Protect: find a missing angle from 2 known angles with the reason. Leave the ★★★ items until it is secure.",
    exits=["x = 97°.", "p = 53°."],
    show="Show a triangle with 92° and 47°. “Find the third angle. What is your reason?”",
    stems="“Angles in a triangle add to 180°.” “The 2 known angles add to ___.” “x = 180° − ___ = ___°.”",
    support="Paper triangles and scissors, an angle maker, a 180° bar model strip.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: triangle, interior angle, sum.",
                      point="The 3 torn corners of any triangle fit together on a straight line, so the 3 angles always add to 180°.",
                      ell="Point to each corner: “1 angle, 2 angles, 3 angles.” Students echo “interior angle” and “sum”.",
                      student="“Angles in a triangle add to 180°.” Rehearse: choral, partner, on your own.",
                      tier2="Each student tears a paper triangle and lines up the 3 corners on a ruler edge.",
                      watch="Students who mix this with angles on a line. Response: “Both are 180, but this is inside a triangle.”")

attach(L, {
    "prereq": [
        N("In this problem we add 2 angles.", "92 + 47: 92 + 40 = 132, + 7 = 139.", ["92 + 40 = 132.", "132 + 7 = 139."],
          "Frame: “92 + 47 = 139.”", "Use a number line.", "Writing 129. Response: “Check the ones: 2 + 7.”"),
        N("In this problem we subtract from 180.", "139 + 1 = 140, 140 + 40 = 180: 41.", ["139 + 1 = 140.", "140 + 40 = 180.", "1 + 40 = 41."],
          "Frame: “180 − 139 = 41.”", "Count on from 139.", "Writing 51. Response: “Add back to check.”"),
        N("In this problem the angles are on a straight line.", "They add to 180°: a = 55°.", ["Fact: 180°.", "a = 180 − 125 = 55°."],
          "Frame: “They add to 180°.”", "Ruler on the line.", "Writing 235 (used 360). Response: “Straight line: 180.”", tools=[ANG(180)]),
    ],
    "ido": [
        N("In this problem we add the 3 angles.", "70 + 50 + 60 = 180: the torn corners make a straight line.", ["Add 70 + 50 = 120.", "Add 60: 180."],
          "Frame: “The 3 angles add to 180°.”", "Tear a paper triangle; line up the corners.", "Thinking only this triangle works. Response: “Try your own triangle.”",
          say="“What do the 3 angles add to? How do you know?”", tools=SH),
        N("In this problem we find a missing angle.", "Add the known angles: 92 + 47 = 139. x = 180 − 139 = 41°.", ["Add the 2 known angles.", "Subtract from 180.", "Give the reason."],
          "Frame: “x = 41° because angles in a triangle add to 180°.”", "180° bar: 92, 47 and x.", "Writing 139. Response: “That is the 2 known angles. What is left?”",
          tools=[BAR([92, 47, "?"])]),
        N("In this problem one angle is a right angle.", "The square is 90°: 90 + 32 = 122. p = 180 − 122 = 58°.", ["The square is 90°.", "90 + 32 = 122.", "p = 58°."],
          "Frame: “The square is 90°, so I add it in.”", "Write 90 in the square first.", "Writing 148 (forgot 90). Response: “The square counts.”",
          tools=[BAR([90, 32, "?"])]),
    ],
    "wedo": [
        N("In this problem we find x.", "65 + 45 = 110; x = 180 − 110 = 70°.", ["Add the 2 known.", "Subtract from 180."],
          "Frame: “x = ___ because angles in a triangle add to 180°.”", "180° bar.", "Writing 110. Response: “That is the sum. What is left?”",
          tools=[BAR([65, 45, "?"])]),
        N("In this problem we find y.", "90 + 28 = 118; y = 180 − 118 = 62°.", ["The square is 90°.", "90 + 28 = 118.", "y = 62°."],
          "Frame: “The square is 90°.”", "Write 90 in the square.", "Writing 152. Response: “Include the right angle.”", tools=[BAR([90, 28, "?"])]),
        N("In this problem we test Tiny's idea.", "An obtuse angle is more than 90°. 2 of them are more than 180°, so no angle is left.",
          ["Try 100° and 100°: 200°.", "200 is more than 180.", "Circle False."], "Frame: “2 obtuse angles add to more than 180°.”",
          "Draw 2 obtuse angles with an angle maker; try to close the triangle.", "Circling True. Response: “Try numbers: 100 + 100.”", tools=[ANG(100)]),
        N("In this problem we choose the triangle angles.", "Only b) adds to 180°: 90 + 45 + 45.", ["Add each set.", "Find 180.", "Circle b)."],
          "Frame: “___ works because it adds to 180°.”", "Add each set on the grid.", "Circling a). Response: “Add them: 190.”"),
    ],
    "youdo": [
        N("In this problem we find a.", "50 + 60 = 110; a = 70°.", ["Add the 2 known.", "Subtract from 180."], "Frame: “a = 70° because ___.”",
          "180° bar.", "Writing 110. Response: “What is left?”", tell="“Add, then subtract from 180.”", tools=[BAR([50, 60, "?"])]),
        N("In this problem one angle is obtuse.", "40 + 100 = 140; b = 40°.", ["Add the 2 known.", "Subtract from 180."], "Frame: “b = 40° because ___.”",
          "180° bar.", "Writing 140. Response: “That is the sum.”", tell="“The big angle counts too.”", tools=[BAR([40, 100, "?"])]),
        N("In this problem one angle is a right angle.", "90 + 45 = 135; c = 45°.", ["The square is 90°.", "c = 180 − 135 = 45°."],
          "Frame: “The square is 90°.”", "Write 90 in the square.", "Writing 135. Response: “Include the 90.”", tell="“Look for the square.”",
          tools=[BAR([90, 45, "?"])]),
        N("In this problem we find d.", "35 + 75 = 110; d = 70°.", ["Add the 2 known.", "Subtract from 180."], "Frame: “d = ___ because ___.”",
          "180° bar.", "Writing 80. Response: “Check: do the 3 add to 180?”", tell="“Check by adding all 3.”", tools=[BAR([35, 75, "?"])]),
        N("In this problem we circle all the sets.", "Sets that add to 180° work: 50, 60, 70; 100, 40, 40; 60, 60, 60. 90 + 80 + 20 = 190 does not.",
          ["Add each set.", "Circle every set that makes 180."], "Frame: “It works because it adds to 180°.”", "Add each set on the grid.",
          "Circling only one. Response: “Circle all. There may be more than 1.”", tell="“Check every set.”"),
        N("In this problem we check Tiny.", "Tiny took away only 45. Take both: 45 + 60 = 105; x = 75°.", ["Add both known angles.", "x = 180 − 105 = 75.", "Circle False."],
          "Frame: “Tiny left out ___.”", "Tick each angle as you use it.", "Agreeing with Tiny. Response: “How many angles did Tiny use?”",
          tell="“Use both known angles.”"),
        N("In this problem 2 angles are equal.", "180 − 90 = 90 is left for 2 equal angles: 90 ÷ 2 = 45°.", ["180 − 90 = 90.", "Share 90 into 2 equal parts.", "a = 45°."],
          "Frame: “2 equal angles share ___.”", "Fold a paper square on its diagonal.", "a = 90. Response: “There are 2 a angles.”",
          tell="“Same letter: same size.”", reveals="Shares the rest equally. Skip if overloaded.", tools=[BAR([90, "a", "a"])]),
        N("In this problem y is 2 times x.", "180 − 60 = 120 for x and y: 3 equal parts of 40. x = 40°, y = 80°.", ["180 − 60 = 120.", "x is 1 part, y is 2 parts: 120 ÷ 3 = 40.", "x = 40°, y = 80°."],
          "Frame: “3 equal parts, so 1 part is ___°.”", "Draw a bar: 1 part and 2 parts.", "x = 60. Response: “How many parts in all?”",
          tell="“Count the parts first.”", reveals="Ratio inside a triangle. Skip if overloaded.", tools=[BAR([60, "x", "y"])]),
    ],
    "exit": [
        N("In this problem we find x with a reason.", "58 + 25 = 83; x = 97°.", ["Add the 2 known.", "Subtract from 180.", "Write the reason."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 83. Note it.", reveals="Uses 180 − (part + part) and gives the reason."),
        N("In this problem one angle is a right angle.", "90 + 37 = 127; p = 53°.", ["Include the 90.", "Subtract from 180."],
          "Read the question aloud.", "Read aloud.", "Writing 143 (forgot 90). Note it.", reveals="Includes the right angle."),
    ],
})
