"""Grade 5 · Calculate angles.
Sources: WRM Y6 Summer Block 1 (Shape) Step 2 teaching slides, worksheet, answers, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). Missing angles are calculated from facts, not measured: angles in a right angle add to 90°,
angles on a straight line add to 180°, angles around a point add to 360°. Model: the whole is the fact, the parts are
the angles; add the known parts, subtract from the whole. Simplified for Grade 5 (SPED / ELL); the ratio item is ★★★
and the pie chart is left out. Test formats practised: an angle split into 2 parts with the whole given (CCSS 4.MD.C.7
test item), circle the fact (multiple choice), True / False with "Explain" (Tiny's non-adjacent angles), 2-step
problems with their own working grid (multistep=True). Year build yb58."""
from defs._yb58 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, on_line, at_point,
                        parts_at, fig, ray)

ANG = lambda deg, split=None: {"k": "angle", "deg": deg, **({"split": split} if split else {})}
BAR = lambda whole, parts: {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts}
FACT = choices(["90°", "180°", "360°"])
DEG = "{B} °"


def tiny_line():
    """two angles on one straight line but at DIFFERENT points (not adjacent): 64° at the left, b at the right."""
    A, B = (-110, 0), (110, 0)
    segs = [((-260, 0), (260, 0)), (A, (A[0] + 170 * -0.438, 170 * 0.899)), (B, (B[0] + 170 * 0.643, 170 * 0.766))]
    marks = [(A, (-260, 0), (A[0] - 74.5, 152.8), "64°", "arc", 42), (B, (260, 0), (B[0] + 109, 130), "b", "arc", 42)]
    return fig(segs, marks, dots=[A, B])


WARM4 = [
    calc("9 × 8 =", "72", "Multiplication facts", "fluency"),
    Wm(wq("Find the mean of 4, 6 and 8.") + big("{B}"), "6", "Find the mean of 4, 6 and 8.", "The mean", "last week"),
    Wm(wq("A triangle has a base of 8 cm and a height of 5 cm. Find the area.") + big("{B} square cm"), "20 square cm",
       "Base 8 cm, height 5 cm. Find the area of the triangle.", "Area of a triangle", "last month"),
    calc("2/3 of 24 =", "16", "Fraction of an amount", "last term"),
]

L = dict(
    id="G5_Calculate_angles", warm_h=30, check_h=46,
    tools=["angle", "protractor", "barmodel"],
    grade="Grade 5",
    title="Calculate angles",
    ican="I can calculate missing angles using 90°, 180° and 360°.",
    ccss="4.MD.C.7",
    wrm="WRM Year 6 · Summer Block 1 · Step 2",
    prereq=[
        calc("180 − 98 =", "82", "Subtract", "check"),
        calc("360 − 275 =", "85", "Subtract", "check"),
        dict(q=wq("Angles on a straight line add to:") + mc(["90°", "180°", "360°"]), a="b) 180°",
             slide="Angles on a straight line add to 90°, 180° or 360°?"),
    ],
    intro=dict(
        vocab=[("right angle", "a square corner: 90°"), ("angles on a straight line", "they add to 180°"),
               ("angles around a point", "they add to 360°")],
        svg=on_line([65], ["65°", "a"]),
        rule="Name the fact: 90°, 180° or 360°. Add the angles you know. Subtract from the fact.",
        stem="These angles are on a ___, so they add to ___°. a = ___° − ___° = ___°.",
    ),
    ido=[
        dict(prompt="Find a.", svg=parts_at([0, 23, 90], ["23°", "a"], whole_right=True), work=fr("a = " + DEG),
             a="a = 90° − 23° = 67°", notes="The square shows a right angle: 90°. The 2 parts make 90°. a = 90 − 23 = 67°."),
        dict(prompt="Find a.", svg=on_line([98], ["98°", "a"]), work=fr("a = " + DEG),
             a="a = 180° − 98° = 82°", notes="The angles are on a straight line, so they add to 180°. a = 180 − 98 = 82°."),
        dict(prompt="Find a.", svg=at_point([0, 162, 275], ["162°", "113°", "a"]), work=fr("a = " + DEG),
             a="162 + 113 = 275; a = 360° − 275° = 85°", multistep=True,
             notes="The angles go all the way around a point: 360°. Add the parts you know: 275. a = 360 − 275 = 85°."),
    ],
    wedo=[
        dict(prompt="The angles go around a point. Circle the fact.", svg=at_point([30, 150, 260], ["", "", ""]), work=FACT, a="360°"),
        dict(prompt="Find a.", svg=on_line([35, 110], ["35°", "a", "70°"]), work=fr("a = " + DEG), a="a = 180° − 35° − 70° = 75°", multistep=True),
        dict(prompt="Find a.", svg=at_point([0, 90, 215], [None, "125°", "a"], right=(0,)), work=fr("a = " + DEG),
             a="90 + 125 = 215; a = 360° − 215° = 145°", multistep=True),
        dict(prompt="The whole angle is 155°. Find a.", svg=parts_at([0, 75, 155], ["75°", "a"], whole="155°"), work=fr("a = " + DEG),
             a="a = 155° − 75° = 80°"),
    ],
    youdo=[
        dict(stars=1, prompt="Find a.", svg=parts_at([0, 62, 90], ["62°", "a"], whole_right=True), work=fr("a = " + DEG), a="a = 90° − 62° = 28°"),
        dict(stars=1, prompt="Find a.", svg=on_line([47], ["47°", "a"]), work=fr("a = " + DEG), a="a = 180° − 47° = 133°"),
        dict(stars=1, prompt="Circle the fact you use.", svg=on_line([120], ["a", "60°"]), work=FACT, a="180° (a = 120°)"),
        dict(stars=2, prompt="Find a.", svg=at_point([0, 130, 250], ["130°", "120°", "a"]), work=fr("a = " + DEG),
             a="130 + 120 = 250; a = 360° − 250° = 110°", multistep=True),
        dict(stars=2, prompt="Find a.", svg=on_line([28, 100], ["28°", "72°", "a"]), work=fr("a = " + DEG), a="a = 180° − 28° − 72° = 80°",
             multistep=True),
        dict(stars=2, prompt="The whole angle is 70°. Find a.", svg=parts_at([0, 30, 70], ["30°", "a"], whole="70°", R=230), work=fr("a = " + DEG),
             a="a = 70° − 30° = 40°"),
        dict(stars=3, prompt="Tiny says: “b = 116° because angles on a straight line add to 180°.” Circle True or False. Explain.",
             svg=tiny_line(), work=TF + fr("The 2 angles are not at the same {B}."), multistep=False,
             a="False. The angles are not at the same point (not next to each other), so we cannot use 180°."),
        dict(stars=3, prompt="a and b are on a straight line. a is 3 times b. Find a and b.", svg=on_line([45], ["b", "a"]),
             work=fr("b = " + DEG + "&nbsp;&nbsp; a = " + DEG), a="4 equal parts: 180 ÷ 4 = 45. b = 45°, a = 135°", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Find a.", svg=on_line([58], ["58°", "a"], R=170), work=fr("a = " + DEG), a="a = 180° − 58° = 122°"),
        dict(wide=True, prompt="Find a.", svg=at_point([0, 150, 265], ["150°", "115°", "a"], R=150), work=fr("a = " + DEG),
             a="150 + 115 = 265; a = 360° − 265° = 95°"),
    ],
)
L["student_intro"] = "In this lesson we will calculate missing angles. We use 90°, 180° and 360°."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, counters for box 2, a grid for box 3 and a bar model for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Summer · Block 1 · Step 2 · Calculate angles"
L["guide_url"] = "https://drive.google.com/file/d/1IA4BrF1lYix-6NP-nDCBfau2AU0e1690/view"
L["guide"] = guide(
    one="Missing angles are calculated from a fact, not measured: “These angles are ___, so they add to ___°. The missing angle is ___° − the known parts.”",
    dnm="name the fact first (90°, 180° or 360°) and check the angles really share the point (and the line). Then add the known parts and subtract.",
    model="A whole-and-parts bar: the whole is the fact (90, 180 or 360), the parts are the angles, the gap is the missing angle.",
    avoid="Measuring with a protractor (these are calculated); vertically opposite angles (next step); the pie chart.",
    strands=["multiplication facts (fluency)", "the mean (last week)", "area of a triangle (last month)", "fraction of an amount (last term)"],
    checks=["180 − 98 = 82.", "360 − 275 = 85.", "Angles on a straight line: 180°."],
    gate="if the 3 facts (90, 180, 360) are not automatic, build them first: 2 right angles make a straight line, 4 make a full turn.",
    vocab=[("right angle", "a square corner: 90°"), ("angles on a straight line", "they add to 180°"), ("angles around a point", "they add to 360°")],
    words=["“Which fact: 90, 180 or 360?”", "“Do the angles meet at one point?”", "“The whole is the fact. The parts are the angles. Find the gap.”"],
    routine="Name the fact, add the known angles, subtract from the fact, check by adding back.",
    route=["Recap: 2 right angles make 180°, 4 make 360°.", "Right angle: a + 23 = 90.", "Straight line: a + 98 = 180.",
           "Around a point: add the known parts, then subtract from 360.", "A whole angle given: whole − part.",
           "Then: Tiny's angles that are not at one point; a ratio on a line."],
    ido_watch=["<b>Uses the wrong fact:</b> “Is it a square corner, a straight line or a full turn?”",
               "<b>Forgets the right-angle square:</b> “The square means 90°. Add it in.”"],
    talk="Partner A names the fact and points to it; partner B says the subtraction. Swap each problem.",
    wedo_watch=["<b>Subtracts only one angle:</b> “Add the angles you know first.”", "<b>Uses 180 for the 155° whole:</b> “What is the whole here?”"],
    stuck="Give the fact (“This is a straight line, so 180”), then let them subtract. Draw a bar model under the picture.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. 2-step problems have a grid to work on.",
    skip="Protect: name the fact, then subtract. Leave Tiny's item and the ratio item until it is secure.",
    exits=["a = 122°.", "a = 95°."],
    show="Show Tiny's 2 angles on a line at different points. “Do you agree b = 116°? Why not?”",
    stems="“These angles are on a ___, so they add to ___°.” “a = ___° − ___° = ___°.” “I check: ___ + ___ = ___.”",
    support="Paper right angles to fold, an angle maker, a bar model strip, a fact card: 90° · 180° · 360°.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 facts: right angle 90°, straight line 180°, around a point 360°.",
                      point="2 right angles fill a straight line, so it is 180°; 4 right angles fill a full turn, so it is 360°. The parts of each add to the whole.",
                      ell="Gesture: arms in an L for 90°, arms straight for 180°, turn around for 360°. Students echo each fact.",
                      student="“Angles on a straight line add to 180°.” Rehearse: choral, partner, on your own.",
                      tier2="Fold paper: 2 right angles on a line, 4 around a point. Write 90, 180, 360 on them.",
                      watch="Students who mix 180 and 360. Response: “Half turn or full turn?”")

attach(L, {
    "prereq": [
        N("In this problem we subtract from 180.", "180 − 98: count on 2 to 100, then 80 to 180: 82.", ["98 + 2 = 100.", "100 + 80 = 180.", "2 + 80 = 82."],
          "Frame: “180 − 98 = 82.”", "Use a number line from 98 to 180.", "Writing 92. Response: “Check: 98 + 92 = 190.”"),
        N("In this problem we subtract from 360.", "360 − 275: 275 + 25 = 300, 300 + 60 = 360: 85.", ["275 + 25 = 300.", "300 + 60 = 360.", "25 + 60 = 85."],
          "Frame: “360 − 275 = 85.”", "Use a number line from 275 to 360.", "Writing 95. Response: “Add back to check.”"),
        N("In this problem we recall a fact.", "A straight line is a half turn: 2 right angles, so 180°.", ["A straight line is 2 right angles.", "90 + 90 = 180.", "Circle b)."],
          "Frame: “A straight line is 180°.”", "Put 2 paper right angles on a ruler.", "Circling 360°. Response: “That is a full turn.”",
          tools=[ANG(180)]),
    ],
    "ido": [
        N("In this problem the angles make a right angle.", "The square shows 90°, so the parts add to 90: a = 90 − 23 = 67°.",
          ["The square means 90°.", "a + 23 = 90.", "a = 67°."], "Frame: “These angles make a right angle, so they add to 90°.”",
          "Use the angle maker split at 23°.", "Writing 157 (used 180). Response: “Look for the square: 90°.”",
          say="“Which fact: 90, 180 or 360?”", tools=[ANG(90, 23), BAR(90, [23, "?"])]),
        N("In this problem the angles are on a straight line.", "They share the point and the line, so they add to 180°: a = 82°.",
          ["Name the fact: 180°.", "a + 98 = 180.", "a = 82°."], "Frame: “These angles are on a straight line, so they add to 180°.”",
          "Lay a ruler on the line; arms straight for 180.", "Writing 262 (used 360). Response: “Is it a full turn?”", tools=[ANG(180, 98), BAR(180, [98, "?"])]),
        N("In this problem the angles go around a point.", "A full turn is 360°. Add the known parts: 275. a = 360 − 275 = 85°.",
          ["Name the fact: 360°.", "Add: 162 + 113 = 275.", "a = 360 − 275 = 85°."], "Frame: “The angles go around a point, so they add to 360°.”",
          "Bar model: 360 split into 162, 113 and a.", "Subtracting only 162. Response: “Add the parts you know first.”",
          student="“I check: 162 + 113 + 85 = 360.”", tools=[BAR(360, [162, 113, "?"])]),
    ],
    "wedo": [
        N("In this problem we choose the fact.", "The rays go all the way around one point: a full turn, 360°.", ["Trace around the point.", "Full turn: 360°."],
          "Frame: “The angles go around a point, so 360°.”", "Turn your body all the way around.", "Circling 180°. Response: “Is there a straight line?”"),
        N("In this problem 3 angles are on a straight line.", "All 3 add to 180°: a = 180 − 35 − 70 = 75°.", ["Fact: 180°.", "35 + 70 = 105.", "a = 180 − 105 = 75°."],
          "Frame: “35 + 70 + a = 180.”", "Bar model with 3 parts.", "Subtracting only 70. Response: “Take away both known angles.”",
          tools=[BAR(180, [35, "?", 70])]),
        N("In this problem one angle is a right angle.", "The square is 90°. 90 + 125 = 215. a = 360 − 215 = 145°.",
          ["The square is 90°.", "Add: 90 + 125 = 215.", "a = 360 − 215 = 145°."], "Frame: “The square is 90°, so I add it in.”",
          "Write 90 inside the square first.", "Writing 235 (forgot 90). Response: “The square counts as 90°.”", tools=[BAR(360, [90, 125, "?"])]),
        N("In this problem the whole angle is given.", "The 2 parts make the whole angle, 155°: a = 155 − 75 = 80°.", ["The whole is 155°.", "a = 155 − 75 = 80°."],
          "Frame: “The parts add to the whole, 155°.”", "Angle maker at 155° split at 75°.", "Using 180. Response: “What is the whole here?”",
          tools=[ANG(155, 75)]),
    ],
    "youdo": [
        N("In this problem the angles make a right angle.", "The square shows 90°: a = 90 − 62 = 28°.", ["The square means 90°.", "a = 90 − 62 = 28°."],
          "Frame: “They add to 90°.”", "Angle maker split at 62°.", "Writing 118. Response: “Square corner: 90.”",
          tell="“Look for the square. It means 90°.”", tools=[ANG(90, 62)]),
        N("In this problem the angles are on a straight line.", "a + 47 = 180, so a = 133°.", ["Fact: 180°.", "a = 180 − 47 = 133°."],
          "Frame: “They add to 180°.”", "Ruler on the line.", "Writing 43 (used 90). Response: “Is it a square corner?”",
          tell="“A straight line: 180°.”", tools=[ANG(180, 47)]),
        N("In this problem we name the fact.", "The 2 angles share a straight line, so 180°; a = 120°.", ["Look: a straight line.", "Circle 180°."],
          "Frame: “It is a straight line, so 180°.”", "Lay a ruler on the line.", "Circling 90°. Response: “Is there a square?”",
          tell="“Name the fact before you work.”"),
        N("In this problem the angles go around a point.", "130 + 120 = 250; a = 360 − 250 = 110°.", ["Fact: 360°.", "Add the known angles.", "Subtract from 360."],
          "Frame: “They add to 360°.”", "Bar model with 3 parts.", "Subtracting from 180. Response: “Full turn: 360.”",
          tell="“Add first. Then subtract from 360.”", tools=[BAR(360, [130, 120, "?"])]),
        N("In this problem 3 angles are on a straight line.", "28 + 72 = 100; a = 180 − 100 = 80°.", ["Fact: 180°.", "Add: 28 + 72 = 100.", "a = 80°."],
          "Frame: “28 + 72 + a = 180.”", "Bar model with 3 parts.", "Writing 152. Response: “Take away both angles.”",
          tell="“There are 2 angles to take away.”", tools=[BAR(180, [28, 72, "?"])]),
        N("In this problem the whole angle is 70°.", "The parts add to 70: a = 70 − 30 = 40°.", ["The whole is 70°.", "a = 70 − 30 = 40°."],
          "Frame: “The parts add to 70°.”", "Angle maker at 70° split at 30°.", "Writing 150 (used 180). Response: “Read the whole.”",
          tell="“The whole is written for you.”", tools=[ANG(70, 30)]),
        N("In this problem we test Tiny's idea.", "180° works only for angles next to each other at one point. These are at 2 points, so b cannot be found this way.",
          ["Find the 2 angles.", "Do they meet at one point? No.", "Circle False and explain."], "Frame: “The angles are not at the same point, so ___.”",
          "Put a finger on each angle's corner: 2 corners.", "Agreeing with Tiny. Response: “Point to where each angle starts.”",
          tell="“Check: one point or two?”", reveals="Checks the fact's condition. Skip if overloaded."),
        N("In this problem a is 3 times b.", "a and b make 180° in 4 equal parts (3 for a, 1 for b): 180 ÷ 4 = 45, so b = 45°, a = 135°.",
          ["Draw a bar: b is 1 part, a is 3 parts.", "180 ÷ 4 = 45.", "b = 45°, a = 135°."], "Frame: “There are 4 equal parts, so one part is ___°.”",
          "Use 4 equal paper strips on a ruler.", "Writing a = 60 (180 ÷ 3). Response: “How many parts in all?”",
          tell="“Count all the parts first.”", reveals="Splits a whole by a ratio. Skip if overloaded.", tools=[BAR(180, ["b", "a", "a", "a"])]),
    ],
    "exit": [
        N("In this problem the angles are on a straight line.", "a = 180 − 58 = 122°.", ["Name the fact.", "Subtract."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 32 (used 90). Note it.", reveals="Chooses 180° and subtracts."),
        N("In this problem the angles go around a point.", "150 + 115 = 265; a = 95°.", ["Add the known angles.", "Subtract from 360."],
          "Read the question aloud.", "Read aloud.", "Writing 85 or 205. Note it.", reveals="Uses 360° with 2 known parts."),
    ],
})
