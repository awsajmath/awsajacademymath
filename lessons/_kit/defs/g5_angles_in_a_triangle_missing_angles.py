"""Grade 5 · Angles in a triangle - missing angles.
Sources: WRM Y6 Summer Block 1 (Shape) Step 6 teaching slides, worksheet, answers, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). Chain the angle facts: find an angle you can get in one step, write it on the picture with its
reason, and use it to unlock the next angle. Facts: angles on a straight line add to 180°, vertically opposite angles
are equal, angles in a triangle add to 180°, angles around a point add to 360°. "One angle, one fact, one reason, then
the next." Simplified for Grade 5 (SPED / ELL): whole-degree chains of 2 or 3 steps; isosceles and decimal cases left
out. Test formats practised: multiple choice (which fact / which reason), True / False with "Explain", multi-step
problems with their own working grid (multistep=True). Year build yb58."""
from defs._yb58 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, tri, on_line, cross)

BAR = lambda whole, parts: {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts}
ANG = lambda deg: {"k": "angle", "deg": deg}
DEG = "{B} °"
EXT = 120          # length of the base line carried on past the triangle (an angle on a straight line)
FACTS = ["angles on a straight line add to 180°", "vertically opposite angles are equal", "angles in a triangle add to 180°"]

WARM4 = [
    calc("8 × 6 =", "48", "Multiplication facts", "fluency"),
    Wm(wq("Find the mean of 2, 4, 6 and 8.") + big("{B}"), "5", "Find the mean of 2, 4, 6 and 8.", "The mean", "last week"),
    Wm(wq("A cuboid is 5 cm long, 2 cm wide and 3 cm tall. Find the volume.") + big("{B} cubic cm"), "30 cubic cm",
       "5 cm by 2 cm by 3 cm. Find the volume.", "Volume of a cuboid", "last month"),
    calc("4/5 − 1/2 =", "3/10", "Subtract fractions", "last term"),
]

L = dict(
    id="G5_Angles_in_a_triangle_missing_angles", warm_h=30, check_h=46,
    tools=["angle", "protractor", "barmodel"],
    grade="Grade 5",
    title="Angles in a triangle - missing angles",
    ican="I can find missing angles in steps and give a reason for each step.",
    ccss="4.MD.C.7",
    wrm="WRM Year 6 · Summer Block 1 · Step 6",
    prereq=[
        dict(q=wq("Find d.", on_line([137], ["137°", "d"], R=160)) + big("d = {B} °"), a="43°", slide="137° and d are on a straight line. Find d."),
        dict(q=wq("Find a.", cross(71, ["71°", None, "a", None], R=130)) + big("a = {B} °"), a="71°", slide="a is vertically opposite 71°. Find a."),
        dict(q=wq("Find x.", tri(50, 70, ["50°", "70°", "x"], base=420)) + big("x = {B} °"), a="60°", slide="A triangle has 50° and 70°. Find x."),
    ],
    intro=dict(
        vocab=[("angle fact", "a rule we know about angles"), ("reason", "the angle fact we used"), ("step", "one part of the working")],
        svg=tri(60, 50, ["60°", "b", "c"], ext=EXT, ext_lab="130°"),
        rule="Find an angle you can get in one step. Write it on the picture. Use it to find the next angle.",
        stem="___ = ___° because ___.",
    ),
    ido=[
        dict(prompt="Find b. Then find c.", svg=tri(60, 50, ["60°", "b", "c"], ext=EXT, ext_lab="130°"), work=fr("b = " + DEG + "&nbsp;&nbsp; c = " + DEG),
             a="b = 180 − 130 = 50° (straight line); c = 180 − 60 − 50 = 70° (triangle)", multistep=True,
             notes="Step 1: b and 130° are on a straight line: b = 50°. Write 50 on the picture. Step 2: now the triangle has 2 known angles: c = 70°."),
        dict(prompt="Find a. Then find b.", svg=tri(90, 40, [None, "b", "a"], right=0, topx="50°", base=380), work=fr("a = " + DEG + "&nbsp;&nbsp; b = " + DEG),
             a="a = 50° (vertically opposite); b = 180 − 90 − 50 = 40° (triangle)", multistep=True,
             notes="Step 1: a faces 50° across the crossing point: a = 50°. Step 2: the triangle has 90° and 50°: b = 40°."),
        dict(prompt="Find b. Then find c.", svg=tri(90, 40, [None, "b", "c"], right=0, ext=EXT, ext_lab="140°", base=360),
             work=fr("b = " + DEG + "&nbsp;&nbsp; c = " + DEG), a="b = 40° (straight line); c = 180 − 90 − 40 = 50° (triangle)", multistep=True,
             notes="Step 1: b = 180 − 140 = 40°. Step 2: 90 + 40 = 130, c = 180 − 130 = 50°. The square counts as 90°."),
    ],
    wedo=[
        dict(prompt="Which fact do you use first to find b? Circle it.", svg=tri(70, 55, ["70°", "b", "c"], ext=EXT, ext_lab="125°"),
             work=mc(FACTS), a="a) angles on a straight line (b = 55°)"),
        dict(prompt="Find b. Then find c.", svg=tri(65, 45, ["65°", "b", "c"], ext=EXT, ext_lab="135°"), work=fr("b = " + DEG + "&nbsp;&nbsp; c = " + DEG),
             a="b = 45°; c = 70°", multistep=True),
        dict(prompt="Find a. Then find b.", svg=tri(60, 50, ["60°", "b", "a"], topx="70°"), work=fr("a = " + DEG + "&nbsp;&nbsp; b = " + DEG),
             a="a = 70° (vertically opposite); b = 180 − 60 − 70 = 50°", multistep=True),
        dict(prompt="Tiny says: “b = 50° because angles in a triangle add to 180°.” Circle True or False. Explain.",
             svg=tri(60, 50, ["60°", "b", "c"], ext=EXT, ext_lab="130°"), work=TF + fr("b = 50° because angles on a straight {B} add to 180°."),
             a="False. b is 50°, but the reason is angles on a straight line."),
    ],
    youdo=[
        dict(stars=1, prompt="Find b.", svg=tri(70, 60, ["70°", "b", None], ext=EXT, ext_lab="120°"), work=fr("b = " + DEG), a="b = 60°"),
        dict(stars=1, prompt="Find a.", svg=tri(55, 50, [None, None, "a"], topx="75°"), work=fr("a = " + DEG), a="a = 75° (vertically opposite)"),
        dict(stars=1, prompt="Find c.", svg=tri(40, 85, ["40°", "85°", "c"]), work=fr("c = " + DEG), a="c = 55°"),
        dict(stars=2, prompt="Find b. Then find c.", svg=tri(50, 70, ["50°", "b", "c"], ext=EXT, ext_lab="110°"), work=fr("b = " + DEG + "&nbsp;&nbsp; c = " + DEG),
             a="b = 70°; c = 60°", multistep=True),
        dict(stars=2, prompt="Find a. Then find b.", svg=tri(90, 25, [None, "b", "a"], right=0, topx="65°", base=400), work=fr("a = " + DEG + "&nbsp;&nbsp; b = " + DEG),
             a="a = 65°; b = 25°", multistep=True),
        dict(stars=2, prompt="a = 75°. Which reason goes with it? Circle it.", svg=tri(55, 50, [None, None, "a"], topx="75°"),
             work=mc(FACTS), a="b) vertically opposite angles are equal"),
        dict(stars=3, prompt="Find b. Then find c.", svg=tri(90, 65, [None, "b", "c"], right=0, ext=EXT, ext_lab="115°", base=220),
             work=fr("b = " + DEG + "&nbsp;&nbsp; c = " + DEG), a="b = 65°; c = 25°", multistep=True),
        dict(stars=3, prompt="Tiny says: “c = 50°.” Circle True or False. Find c.", svg=tri(65, 45, ["65°", "b", "c"], ext=EXT, ext_lab="135°"),
             work=TF + fr("b = " + DEG + "&nbsp;&nbsp; c = " + DEG), a="False. b = 45°, so c = 180 − 65 − 45 = 70°.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Find d. Write the reason.", svg=on_line([137], ["137°", "d"], R=170),
             work=fr("d = " + DEG + " because angles on a straight {B} add to 180°."), a="d = 43°; line"),
        dict(wide=True, prompt="Find a. Then find b.", svg=tri(90, 55, [None, "b", "a"], right=0, topx="35°", base=260),
             work=fr("a = " + DEG + "&nbsp;&nbsp; b = " + DEG), a="a = 35°; b = 55°", multistep=True),
    ],
)
L["student_intro"] = "In this lesson we will find missing angles in steps. We give a reason for each step."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, counters for box 2, cubes for box 3 and fraction bars for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Summer · Block 1 · Step 6 · Angles in a triangle: missing angles"
L["guide_url"] = "https://drive.google.com/file/d/17i5LMuSjiJ0wCZ4wE9nsPot9_YMB_z-R/view"
L["guide"] = guide(
    one="Chain the angle facts: find one angle you can get now, write it on the picture with its reason, and use it to unlock the next: “___ = ___° because ___.”",
    dnm="one angle, one fact, one reason, then the next. Write each found angle on the picture. Never a bare number.",
    model="The annotated picture: fill in one angle at a time, with a fact card beside it (line 180°, vertically opposite equal, triangle 180°, point 360°).",
    avoid="Jumping to the answer with no steps; mixing 180° and 360°; isosceles and decimal cases (left out).",
    strands=["multiplication facts (fluency)", "the mean (last week)", "volume (last month)", "subtract fractions (last term)"],
    checks=["137° on a line: d = 43°.", "Vertically opposite 71°: 71°.", "Triangle with 50° and 70°: 60°."],
    gate="students must recall all 3 facts before chaining them. Name the fact for each picture before any calculation.",
    vocab=[("angle fact", "a rule we know about angles"), ("reason", "the angle fact we used"), ("step", "one part of the working")],
    words=["“Which angle can you work out first? Why?”", "“What is your reason for that step?”", "“Is this angle on a line, at a crossing, or in a triangle?”",
           "“Write it on the picture. What does it unlock next?”"],
    routine="Scan the picture, find a one-step angle, write it with its reason, write it on the picture, repeat, check the triangle adds to 180°.",
    route=["Recall the 3 facts with one picture each.", "Straight line, then triangle: b, then c.", "Vertically opposite, then triangle: a, then b.",
           "Include a right angle in the chain.", "Practice: name the fact first.", "Then: Tiny's wrong reason; check a wrong answer."],
    ido_watch=["<b>Tries the triangle first with only 1 known angle:</b> “Which angle can you get in one step?”",
               "<b>Writes a number with no reason:</b> “Finish: ___ because ___.”"],
    talk="Partner A finds one angle and says the fact; partner B writes it on the picture and finds the next. Swap.",
    wedo_watch=["<b>Circles “angles in a triangle” first:</b> “Do you know 2 angles in the triangle yet?”", "<b>Agrees with Tiny:</b> “Is b inside the triangle sum, or on the line?”"],
    stuck="Give the picture with the first angle already filled in, and a fact card to point to.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Each chain has a grid to work on.",
    skip="Protect: the one-step ★ items and one 2-step chain with reasons. Leave the ★★★ items until it is secure.",
    exits=["d = 43°, line.", "a = 35°, b = 55°."],
    show="Show the crossing-lines triangle. “Talk me through it: angle and reason at each step.”",
    stems="“___ = ___° because angles on a straight line add to 180°.” “___ = ___° because vertically opposite angles are equal.” “___ = ___° because angles in a triangle add to 180°.”",
    support="A fact card (line 180°, vertically opposite equal, triangle 180°, point 360°), colored pencils, an angle maker.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: angle fact, reason, step.",
                      point="Each fact finds one angle; that angle is then known, so it opens the next fact. The chain works because every step is a true fact.",
                      ell="Point to each angle and say its fact with the number: “line, 180”, “facing, equal”, “triangle, 180”.",
                      student="“b = 50° because angles on a straight line add to 180°.” Rehearse: choral, partner, on your own.",
                      tier2="Give the fact card and a colored pencil: color the angle you find, then write it on the picture.",
                      watch="Students who use 180 for angles around a point. Response: “Half turn or full turn?”")

attach(L, {
    "prereq": [
        N("In this problem the angles are on a straight line.", "137 + d = 180: d = 43°.", ["Fact: 180°.", "d = 180 − 137 = 43°."], "Frame: “d = 43° because ___.”",
          "Ruler on the line.", "Writing 223 (used 360). Response: “Straight line: 180.”", tools=[ANG(180)]),
        N("In this problem the angles face each other.", "Vertically opposite angles are equal: a = 71°.", ["Find the angle facing 71°.", "a = 71°."],
          "Frame: “a = 71° because they are vertically opposite.”", "Cross 2 straws.", "Writing 109. Response: “Facing or next to?”"),
        N("In this problem we use the triangle fact.", "50 + 70 = 120; x = 60°.", ["Add the 2 known.", "Subtract from 180."], "Frame: “x = 60° because ___.”",
          "180° bar.", "Writing 120. Response: “What is left?”", tools=[BAR(180, [50, 70, "?"])]),
    ],
    "ido": [
        N("In this problem we find 2 angles in steps.", "b is on a straight line with 130°: 50°. Then the triangle has 60° and 50°: c = 70°.",
          ["Find a one-step angle: b.", "b = 180 − 130 = 50°. Write it on the picture.", "c = 180 − 60 − 50 = 70°."],
          "Frame: “b = 50° because angles on a straight line add to 180°.”", "Color b first; give the fact card.",
          "Finding c first with one angle. Response: “You need 2 angles in the triangle.”", say="“Which angle can you work out first? Why?”",
          tools=[BAR(180, [130, "?"]), BAR(180, [60, 50, "?"])]),
        N("In this problem the lines cross at the top.", "a faces 50° across the crossing: 50°. The triangle has 90° and 50°: b = 40°.",
          ["a faces 50°: a = 50°.", "Write 50 in the triangle.", "b = 180 − 90 − 50 = 40°."], "Frame: “a = 50° because vertically opposite angles are equal.”",
          "Trace the 2 straight lines through the top point.", "b = 130 (forgot 90). Response: “The square is 90°.”", tools=[BAR(180, [90, 50, "?"])]),
        N("In this problem the chain uses a right angle.", "b = 180 − 140 = 40°. Then 90 + 40 = 130, so c = 50°.",
          ["b: straight line.", "Write 40 on the picture.", "c: triangle, include 90."], "Frame: “c = 50° because angles in a triangle add to 180°.”",
          "Write 90 in the square first.", "c = 140. Response: “Did you include the 90?”", tools=[BAR(180, [90, 40, "?"])]),
    ],
    "wedo": [
        N("In this problem we choose the first fact.", "Only 1 triangle angle is known, but b is on a straight line with 125°: start there.",
          ["Look for an angle with 1 step.", "b is on a line with 125°.", "Circle a)."], "Frame: “I start with ___ because ___.”",
          "Point to each fact card; test it on the picture.", "Circling c). Response: “Do you know 2 angles in the triangle?”"),
        N("In this problem we chain 2 facts.", "b = 180 − 135 = 45°; c = 180 − 65 − 45 = 70°.", ["b: straight line.", "c: triangle."],
          "Frame: “b = ___ because ___. c = ___ because ___.”", "Color each found angle.", "c = 115. Response: “Use both 65 and 45.”",
          tools=[BAR(180, [65, 45, "?"])]),
        N("In this problem we carry an angle across.", "a faces 70°: 70°. b = 180 − 60 − 70 = 50°.", ["a: vertically opposite.", "b: triangle."],
          "Frame: “a = 70° because ___.”", "Trace the 2 lines through the top point.", "a = 110. Response: “Facing or next to?”"),
        N("In this problem we check Tiny's reason.", "b is 50°, but it comes from the straight line, not the triangle (only 60° is known inside).",
          ["Find how b is found: the line.", "The number is right; the reason is wrong.", "Circle False."], "Frame: “The reason is angles on a straight ___.”",
          "Point to b and the 130° on the line.", "Circling True. Response: “Did Tiny use the triangle or the line?”"),
    ],
    "youdo": [
        N("In this problem b is on a straight line.", "b = 180 − 120 = 60°.", ["Fact: straight line.", "b = 60°."], "Frame: “b = 60° because ___.”",
          "Ruler on the line.", "Writing 50 (used the triangle). Response: “Which angles are on the line?”", tell="“Look for the straight line first.”"),
        N("In this problem a is across the crossing.", "a faces 75°: 75°.", ["Trace the 2 lines.", "a = 75°."], "Frame: “a = 75° because ___.”",
          "Cross 2 straws.", "Writing 105. Response: “Facing angles are equal.”", tell="“The lines cross at the top.”"),
        N("In this problem we use the triangle.", "40 + 85 = 125; c = 55°.", ["Add the 2 known.", "Subtract from 180."], "Frame: “c = 55° because ___.”",
          "180° bar.", "Writing 125. Response: “What is left?”", tell="“2 known angles: use the triangle.”", tools=[BAR(180, [40, 85, "?"])]),
        N("In this problem we chain 2 facts.", "b = 180 − 110 = 70°; c = 180 − 50 − 70 = 60°.", ["b: straight line.", "Write 70 on the picture.", "c: triangle."],
          "Frame: “___ = ___° because ___.”", "Color b, then c.", "c = 130. Response: “Use both 50 and 70.”",
          tell="“One angle, one fact, one reason.”", tools=[BAR(180, [50, 70, "?"])]),
        N("In this problem we chain 2 facts.", "a faces 65°: 65°. b = 180 − 90 − 65 = 25°.", ["a: vertically opposite.", "b: triangle, include 90."],
          "Frame: “___ = ___° because ___.”", "Write 90 in the square.", "b = 115. Response: “Include the 90.”",
          tell="“Look for the square.”", tools=[BAR(180, [90, 65, "?"])]),
        N("In this problem we choose the reason.", "a faces 75° across the crossing point, so the reason is vertically opposite angles.",
          ["Look where a is.", "It faces 75°.", "Circle b)."], "Frame: “The reason is ___.”", "Trace across the point.",
          "Circling c). Response: “Is a found from the triangle?”", tell="“Ask: line, facing, or triangle?”"),
        N("In this problem the chain has 3 facts.", "b = 180 − 115 = 65°; c = 180 − 90 − 65 = 25°.", ["b: straight line.", "c: triangle with 90 and 65."],
          "Frame: “___ = ___° because ___.”", "Fact card; color each step.", "c = 115. Response: “Include 90 and 65.”",
          tell="“Write each angle on the picture.”", reveals="Chains 3 facts. Skip if overloaded.", tools=[BAR(180, [90, 65, "?"])]),
        N("In this problem we check Tiny's answer.", "b = 45°, so c = 180 − 65 − 45 = 70°, not 50°.", ["Find b.", "Find c.", "Compare with Tiny: False."],
          "Frame: “Tiny is wrong because c = ___.”", "Do the chain on the grid first.", "Agreeing with Tiny. Response: “Work it out, then decide.”",
          tell="“Find it yourself first.”", reveals="Checks a chain. Skip if overloaded."),
    ],
    "exit": [
        N("In this problem we find d with a reason.", "d = 43° because angles on a straight line add to 180°.", ["Name the fact.", "Subtract."],
          "Read the question aloud.", "Read aloud; no prompting.", "No reason. Note it.", reveals="One-step fact and reason."),
        N("In this problem we carry an angle into a triangle.", "a = 35°; b = 55°.", ["Vertically opposite.", "Triangle with 90."],
          "Read the question aloud.", "Read aloud.", "b = 145. Note it.", reveals="Carries an angle and uses the triangle sum."),
    ],
})
