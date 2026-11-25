"""Grade 5 · Vertically opposite angles.
Sources: WRM Y6 Summer Block 1 (Shape) Step 3 teaching slides, worksheet, answers, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). When 2 straight lines cross (intersect), the angles opposite each other are equal. Proof from
the last step: each angle and the angle next to it are on a straight line (180°), so both opposite angles are
180° − the same angle. Always give the reason. Non-example: a bent line. Simplified for Grade 5 (SPED / ELL).
Test formats practised: "circle all that apply", True / False with "Explain", Yes / No non-example, 2-step problems
with their own working grid (multistep=True). Year build yb58."""
from defs._yb58 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, cross, on_line, bend,
                        lettered_row)

ANG = lambda deg, split=None: {"k": "angle", "deg": deg, **({"split": split} if split else {})}
BAR = lambda whole, parts: {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts}
DEG = "{B} °"
YN = choices(["Yes", "No"])


def three_pics():
    return lettered_row([cross(60, ["", None, "", None]), bend(), on_line([90], ["", ""])], h=170)


WARM4 = [
    calc("7 × 12 =", "84", "Multiplication facts", "fluency"),
    Wm(wq("Find the mean of 3, 5 and 10.") + big("{B}"), "6", "Find the mean of 3, 5 and 10.", "The mean", "last week"),
    Wm(wq("A cuboid is 4 cm long, 3 cm wide and 2 cm tall. Find the volume.") + big("{B} cubic cm"), "24 cubic cm",
       "4 cm by 3 cm by 2 cm. Find the volume.", "Volume of a cuboid", "last month"),
    calc("3/4 × 8 =", "6", "Multiply fractions by integers", "last term"),
]

L = dict(
    id="G5_Vertically_opposite_angles", warm_h=30, check_h=46,
    tools=["angle", "protractor", "barmodel"],
    grade="Grade 5",
    title="Vertically opposite angles",
    ican="I can find vertically opposite angles and give the reason.",
    ccss="4.MD.C.7",
    wrm="WRM Year 6 · Summer Block 1 · Step 3",
    prereq=[
        calc("180 − 132 =", "48", "Subtract", "check"),
        dict(q=wq("Find a.", on_line([70], ["70°", "a"], R=160)) + big("a = {B} °"), a="110°", slide="70° and a are on a straight line. Find a."),
        dict(q=wq("Do the 2 lines cross?", cross(50, [None, None, None, None], R=120)) + choices(["Yes", "No"]), a="Yes", slide="Do the 2 lines cross?"),
    ],
    intro=dict(
        vocab=[("intersect", "cross at one point"), ("vertically opposite", "the 2 angles that face each other across the point"),
               ("equal", "the same size")],
        svg=cross(50, ["50°", "130°", "50°", "130°"]),
        rule="When 2 straight lines cross, the angles opposite each other are equal.",
        stem="Angle ___ and angle ___ are vertically opposite, so they are equal.",
    ),
    ido=[
        dict(prompt="Find b.", svg=cross(62, ["62°", "a", "b", "c"]), work=fr("b = " + DEG),
             a="b = 62° because vertically opposite angles are equal",
             notes="b faces 62° across the point. The lines are straight and cross, so b = 62°."),
        dict(prompt="Find a and c.", svg=cross(62, ["62°", "a", "b", "c"]), work=fr("a = " + DEG + "&nbsp;&nbsp; c = " + DEG), multistep=True,
             a="a = 180° − 62° = 118° (straight line); c = 118° (vertically opposite a)",
             notes="62° and a are on a straight line: a = 118°. c faces a, so c = 118°. Both a and b are 180 − 62: that is why opposite angles are equal."),
        dict(prompt="Are the 2 marked angles vertically opposite? Circle Yes or No.", svg=bend(), work=YN,
             a="No. One line is bent, so it is not 2 straight lines.", notes="Lay a ruler on each line. The bottom-left line does not carry on straight, so the rule does not work."),
    ],
    wedo=[
        dict(prompt="Find b.", svg=cross(35, ["35°", None, "b", None]), work=fr("b = " + DEG), a="b = 35°"),
        dict(prompt="Find d.", svg=cross(70, [None, "110°", None, "d"]), work=fr("d = " + DEG), a="d = 110°"),
        dict(prompt="Circle all the pairs that are vertically opposite.", svg=cross(55, ["a", "b", "c", "d"]),
             work=choices(["a and b", "a and c", "b and d", "c and d"]), a="a and c; b and d"),
        dict(prompt="Find x, y and z.", svg=cross(125, ["125°", "x", "y", "z"]), work=fr("x = " + DEG + "&nbsp;&nbsp; y = " + DEG + "&nbsp;&nbsp; z = " + DEG),
             a="x = 55°, y = 125°, z = 55°", multistep=True),
    ],
    youdo=[
        dict(stars=1, prompt="Find a.", svg=cross(48, ["48°", None, "a", None]), work=fr("a = " + DEG), a="a = 48°"),
        dict(stars=1, prompt="Find a.", svg=cross(75, [None, "105°", None, "a"]), work=fr("a = " + DEG), a="a = 105°"),
        dict(stars=1, prompt="Find a.", svg=cross(30, ["30°", "a", None, None]), work=fr("a = " + DEG), a="a = 150° (straight line)"),
        dict(stars=2, prompt="Find a, b and c.", svg=cross(64, ["64°", "a", "b", "c"]), work=fr("a = " + DEG + "&nbsp;&nbsp; b = " + DEG + "&nbsp;&nbsp; c = " + DEG),
             a="a = 116°, b = 64°, c = 116°", multistep=True),
        dict(stars=2, prompt="Tiny says: “a and b are equal.” Circle True or False. Explain.", svg=cross(70, ["a", "b", None, None]),
             work=TF + fr("a and b are on a straight line, so they add to {B} °."), a="False. a and b are next to each other on a line: a + b = 180°."),
        dict(stars=2, prompt="Circle all the pictures with vertically opposite angles.", svg=three_pics(), work=choices(["A", "B", "C"]),
             a="A only. B has a bent line; in C the lines do not cross."),
        dict(stars=3, prompt="The 2 angles marked a add to 140°. Find a. Find b.", svg=cross(70, ["a", "b", "a", None]),
             work=fr("a = " + DEG + "&nbsp;&nbsp; b = " + DEG), a="a = 140 ÷ 2 = 70°; b = 180 − 70 = 110°", multistep=True),
        dict(stars=3, prompt="b is 2 times a. Find a and b.", svg=cross(60, ["a", "b", None, None]), work=fr("a = " + DEG + "&nbsp;&nbsp; b = " + DEG),
             a="a + b = 180, 3 equal parts: 60. a = 60°, b = 120°", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Find x and y.", svg=cross(132, ["132°", "x", "y", None], R=150), work=fr("x = " + DEG + "&nbsp;&nbsp; y = " + DEG),
             a="x = 48° (straight line); y = 132° (vertically opposite)"),
        dict(wide=True, prompt="Are the marked angles vertically opposite? Circle Yes or No.", svg=bend(), work=YN,
             a="No: one line is bent."),
    ],
)
L["student_intro"] = "In this lesson we will find vertically opposite angles. When 2 straight lines cross, opposite angles are equal."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, counters for box 2, cubes for box 3 and a fraction bar for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Summer · Block 1 · Step 3 · Vertically opposite angles"
L["guide_url"] = "https://drive.google.com/file/d/1IytN_zwxXOrmW2aTPUldIneqtsFN64bG/view"
L["guide"] = guide(
    one="When 2 straight lines cross, the angles opposite each other are equal: “Angle ___ and angle ___ are vertically opposite, so they are equal.”",
    dnm="prove it from 180°: each opposite angle is 180° − the same angle. Always give the reason. Both lines must be straight.",
    model="2 crossed straws (or rulers); the 2 opposite pairs shaded in 2 colors; a straight line marked 180°.",
    avoid="Stating the rule with no proof; calling next-door angles equal; angles in triangles (next step).",
    strands=["multiplication facts (fluency)", "the mean (last week)", "volume of a cuboid (last month)", "multiply fractions (last term)"],
    checks=["180 − 132 = 48.", "70° and a on a line: 110°.", "The lines cross: yes."],
    gate="if “angles on a straight line add to 180°” is not secure, stay on it: the whole proof rests on it.",
    vocab=[("intersect", "cross at one point"), ("vertically opposite", "the 2 angles that face each other across the point"), ("equal", "the same size")],
    words=["“Where do the 2 straight lines intersect?”", "“Which angle faces this one?”", "“These 2 are on a straight line. What do they add to?”",
           "“What is the angle, and what is your reason?”"],
    routine="Find the crossing point, find the facing angle (equal), find the next-door angle (180 − ), give the reason.",
    route=["Recap: angles on a straight line add to 180°.", "Cross 2 straws: 4 angles, 2 pairs.", "Shade each opposite pair; name them.",
           "Prove: both are 180° − the same angle.", "Find unknown angles with a reason.", "Non-example: a bent line."],
    ido_watch=["<b>Says next-door angles are equal:</b> “Do they face each other? Next-door angles add to 180°.”",
               "<b>No reason:</b> “Finish: … because vertically opposite angles are equal.”"],
    talk="Partner A points to an angle; partner B points to the angle that faces it and says the stem. Swap.",
    wedo_watch=["<b>Circles a and b:</b> “Do a and b face each other across the point?”", "<b>Writes x = 125°:</b> “Is x facing 125° or next to it?”"],
    stuck="Give 2 straws to cross and turn: as one angle grows, the facing one grows the same.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. 2-step problems have a grid to work on.",
    skip="Protect: find the facing angle and the next-door angle with a reason. Leave the ★★★ items until it is secure.",
    exits=["x = 48°, y = 132°.", "No: one line is bent."],
    show="Show 2 crossed lines with 62° marked. “Which angle is equal to it? Which 2 are 118°? Prove it.”",
    stems="“Angle ___ and angle ___ are vertically opposite, so they are equal.” “These 2 are on a straight line, so they add to 180°.”",
    support="2 straws or rulers, colored pencils for the pairs, an angle maker.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: intersect, vertically opposite, equal.",
                      point="Each angle and its next-door angle make 180°, so 2 facing angles are both 180° − the same angle: they are equal.",
                      ell="Cross 2 arms: “intersect”. Point to 2 facing angles: “vertically opposite”. Note: here “vertically” means across the point, not up and down.",
                      student="“Angle a and angle c are vertically opposite, so they are equal.” Rehearse: choral, partner, on your own.",
                      tier2="Cross 2 straws. Color the facing pair the same color.",
                      watch="Students who think “vertically” means up and down. Response: “It means across the crossing point.”")

attach(L, {
    "prereq": [
        N("In this problem we subtract from 180.", "132 + 8 = 140, 140 + 40 = 180: 48.", ["132 + 8 = 140.", "140 + 40 = 180.", "8 + 40 = 48."],
          "Frame: “180 − 132 = 48.”", "Number line from 132 to 180.", "Writing 58. Response: “Add back to check.”"),
        N("In this problem the angles are on a straight line.", "They add to 180°: a = 110°.", ["Fact: 180°.", "a = 180 − 70 = 110°."],
          "Frame: “They add to 180°.”", "Ruler on the line.", "Writing 20 (used 90). Response: “Straight line: 180.”", tools=[ANG(180, 70)]),
        N("In this problem we check the lines cross.", "The 2 straight lines meet at one point and carry on: they intersect.", ["Find the point.", "Circle Yes."],
          "Pre-teach “cross”. Gesture with 2 fingers.", "Use 2 straws.", "Circling No. Response: “Put a finger where they meet.”"),
    ],
    "ido": [
        N("In this problem we find the facing angle.", "b faces 62° across the crossing point, so b = 62°.", ["Find the crossing point.", "Find the angle facing 62°: b.", "b = 62°."],
          "Frame: “b and 62° are vertically opposite, so they are equal.”", "Color 62° and b the same color.",
          "Choosing a. Response: “a is next to 62°, on a line.”", say="“Which angle faces this one?”", tools=[ANG(62)]),
        N("In this problem we use 180° too.", "62° and a are on a straight line: a = 118°. c faces a: c = 118°. a and b are both 180 − 62, so facing angles are equal.",
          ["a = 180 − 62 = 118°.", "c faces a: 118°.", "Give a reason for each."], "Frame: “a = 118° because angles on a line add to 180°.”",
          "Shade the 2 pairs in 2 colors.", "c = 62°. Response: “Does c face 62° or a?”", student="“The 2 colors show 2 equal pairs.”",
          tools=[ANG(180, 62), BAR(180, [62, "?"])]),
        N("In this problem we test a non-example.", "One line is bent, so the 2 angles are not made by 2 straight lines.", ["Lay a ruler on each line.", "One bends.", "Circle No."],
          "Frame: “It is not 2 straight lines, so ___.”", "Lay real rulers on the picture.", "Circling Yes. Response: “Is each line straight?”"),
    ],
    "wedo": [
        N("In this problem we find the facing angle.", "b faces 35°: b = 35°.", ["Find the angle facing 35°.", "b = 35°."],
          "Frame: “b = 35° because they are vertically opposite.”", "Trace across the point with a finger.", "Writing 145. Response: “Facing or next to?”"),
        N("In this problem we find the facing angle.", "d faces 110°: d = 110°.", ["Find the angle facing 110°.", "d = 110°."],
          "Frame: “d = 110° because they are vertically opposite.”", "Color the pair.", "Writing 70. Response: “Facing angles are equal.”"),
        N("In this problem we circle all the pairs.", "a faces c and b faces d: 2 pairs.", ["Trace across the point from a.", "Trace from b.", "Circle 2 pairs."],
          "Frame: “___ and ___ face each other.”", "Color each pair.", "Circling a and b. Response: “They are next to each other.”"),
        N("In this problem we find 3 angles.", "x is next to 125°: 55°. y faces 125°: 125°. z faces x: 55°.", ["x = 180 − 125 = 55°.", "y = 125°.", "z = x = 55°."],
          "Frame: “x = ___ because ___.”", "Shade 2 pairs.", "x = 125°. Response: “x is next to 125°.”", tools=[BAR(180, [125, "?"])]),
    ],
    "youdo": [
        N("In this problem we find the facing angle.", "a faces 48°: 48°.", ["Find the facing angle.", "a = 48°."], "Frame: “a = 48° because ___.”",
          "Color the pair.", "Writing 132. Response: “Facing or next to?”", tell="“Look across the point.”"),
        N("In this problem we find the facing angle.", "a faces 105°: 105°.", ["Find the facing angle.", "a = 105°."], "Frame: “a = 105° because ___.”",
          "Color the pair.", "Writing 75. Response: “Facing angles are equal.”", tell="“Look across the point.”"),
        N("In this problem a is next to 30°.", "30° and a are on a straight line: a = 150°.", ["a is next to 30°.", "a = 180 − 30 = 150°."],
          "Frame: “a = 150° because angles on a line add to 180°.”", "Ruler on the line.", "Writing 30. Response: “Is a facing 30°?”",
          tell="“Next to: use 180°. Facing: equal.”", tools=[BAR(180, [30, "?"])]),
        N("In this problem we find all 3 angles.", "a = 180 − 64 = 116°, b = 64°, c = a = 116°.", ["a: on a line with 64°.", "b: faces 64°.", "c: faces a."],
          "Frame: “___ = ___° because ___.”", "Shade 2 pairs.", "Mixing a and b. Response: “Which one faces 64°?”",
          tell="“Give a reason for each angle.”"),
        N("In this problem we test Tiny's idea.", "a and b are next to each other on a straight line, so they add to 180°, not equal.",
          ["Do a and b face each other? No.", "They are on a line: 180°.", "Circle False."], "Frame: “a and b are on a straight line, so they add to 180°.”",
          "Color a and b; they are next to each other.", "Circling True. Response: “Do they face each other?”", tell="“Facing or next to?”"),
        N("In this problem we circle all that work.", "Only A has 2 straight lines that cross. B has a bent line. C's lines meet but do not cross.",
          ["Check each line is straight.", "Check the lines cross.", "Circle A."], "Frame: “___ works because ___.”",
          "Lay a ruler on each line.", "Circling B. Response: “Is each line straight?”", tell="“There may be more than 1. Check each.”"),
        N("In this problem the 2 a angles add to 140°.", "Vertically opposite angles are equal, so each a is 140 ÷ 2 = 70°. b = 180 − 70 = 110°.",
          ["a + a = 140, a = 70°.", "b is next to a: 110°."], "Frame: “The 2 angles are equal, so I halve 140.”",
          "Bar: 140 in 2 equal parts.", "a = 140. Response: “140 is both angles together.”", tell="“Equal angles: share the total.”",
          reveals="Uses equal angles to split a total. Skip if overloaded.", tools=[BAR(140, ["a", "a"])]),
        N("In this problem b is 2 times a.", "a and b are on a line: 180°, in 3 equal parts (1 for a, 2 for b): 60. a = 60°, b = 120°.",
          ["Draw a bar: a 1 part, b 2 parts.", "180 ÷ 3 = 60.", "a = 60°, b = 120°."], "Frame: “There are 3 equal parts, so one part is ___°.”",
          "Use 3 equal paper strips.", "a = 90. Response: “How many parts in all?”", tell="“Count the parts first.”",
          reveals="Ratio on a straight line. Skip if overloaded.", tools=[BAR(180, ["a", "b", "b"])]),
    ],
    "exit": [
        N("In this problem we find 2 angles.", "x is next to 132°: 48°. y faces 132°: 132°.", ["Next to: 180 − 132.", "Facing: equal."],
          "Read the question aloud.", "Read aloud; no prompting.", "x = 132°. Note it.", reveals="Uses both facts."),
        N("In this problem we test a non-example.", "One line is bent: No.", ["Check each line is straight."],
          "Read the question aloud.", "Read aloud.", "Circling Yes. Note it.", reveals="Knows the lines must be straight and cross."),
    ],
})
