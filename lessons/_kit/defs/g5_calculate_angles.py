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
    Wm(wq("A rectangle is 8 cm long and 5 cm wide. Find the area.") + big("{B} square cm"), "40 square cm",
       "A rectangle is 8 cm by 5 cm. Find the area.", "Area", "last month"),   # off-grade audit 27 Nov: was the area of a triangle (6.G.A.1)
    calc("3/4 of 28 =", "21", "Fraction of an amount", "last term"),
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
    strands=["multiplication facts (fluency)", "the mean (last week)", "area (last month)", "fraction of an amount (last term)"],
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


# ---- 27 Nov (QA qw7): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0

FACTW = {90: "a right angle (a square corner)", 180: "a straight line (a half turn)", 360: "a full turn around a point"}


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _cs(whole, known, name="a", fact=True):
    """support for a missing angle: the whole is the fact (or the given whole), the parts are the angles; bar model + angle maker."""
    k = sum(known); x = whole - k
    what = FACTW[whole] if fact else f"the whole angle, {whole}°"
    kn = " + ".join(str(v) for v in known)
    c = [f"Fold paper: show {what}." if fact else f"Make {whole}° with the angle maker.",
         f"Cover the known angle{'s' if len(known) > 1 else ''} ({kn}) with paper wedges.", f"The gap left is {name}: {whole} − {k} = {x}°."]
    v = [f"Draw a bar of {whole}. Split it into {', '.join(map(str, known))} and {name}.", f"{whole} − {k} = {x}. Check: {kn} + {x} = {whole}."]
    tools = [BAR(whole, list(known) + ["?"])]
    if whole <= 180: tools.append(ANG(whole, k))
    return _sup(c, v, f"“The whole is {whole}°. The parts fill it. {name} is the part that is left.”", tools)


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s_ in zip(L[sec], lst):
            p["guide"] = p.get("guide", "") + _gd0(support=s_)


_add_support(L, {
    "prereq": [
        _sup(["Build 98 with tens and ones.", "Count on with counters: 2 to 100, 80 to 180.", "2 + 80 = 82."], ["Open number line from 98 to 180: jumps of 2 and 80."],
             "“Count on from 98 to 180. The jumps make the difference.”", [{"k": "numberline", "open": True, "from": 98, "to": 180, "jumps": [[98, 100, "+2"], [100, 180, "+80"]]}]),
        _sup(["Build 275 with base 10.", "Count on: 25 to 300, then 60 to 360.", "25 + 60 = 85."], ["Open number line from 275 to 360: jumps of 25 and 60."],
             "“Count on from 275 to 360.”", [{"k": "numberline", "open": True, "from": 275, "to": 360, "jumps": [[275, 300, "+25"], [300, 360, "+60"]]}]),
        _sup(["Put 2 paper right angles side by side on a ruler.", "They fill the straight line: 90 + 90 = 180."], ["Draw a straight line with 2 square corners on it.", "Write 90 + 90 = 180."],
             "“A straight line is 2 right angles: 180°.”", [ANG(180, 90)]),
    ],
    "ido": [_cs(90, [23]), _cs(180, [98]), _cs(360, [162, 113])],
    "wedo": [
        _sup(["Stand up. Point forwards and turn all the way around.", "That is a full turn: 360°.", "4 paper right angles fit around the point."],
             ["Draw 4 square corners around a point.", "4 × 90 = 360."], "“All the way around one point is 360°.”", [ANG(180, 90), BAR(360, [90, 90, 90, 90])]),
        _cs(180, [35, 70]), _cs(360, [90, 125]), _cs(155, [75], fact=False),
    ],
    "youdo": [
        _cs(90, [62]), _cs(180, [47]),
        _sup(["Lay a ruler along the line: both angles sit on it.", "Straight line: 180°.", "a = 180 − 60 = 120°."], ["Bar of 180: 60 and a.", "Circle 180°."],
             "“Name the fact: a straight line is 180°.”", [BAR(180, ["?", 60]), ANG(180, 120)]),
        _cs(360, [130, 120]), _cs(180, [28, 72]), _cs(70, [30], fact=False),
        _sup(["Copy the picture. Put a counter on each angle's corner.", "There are 2 corners, not 1.", "180° is only for angles next to each other at one point."],
             ["Draw the 2 angles at one point: they share a line and add to 180.", "Draw them at 2 points: they do not."],
             "“Angles on a straight line meet at one point.”", [ANG(180, 64)]),
        _sup(["Cut a strip into 4 equal parts: b is 1 part, a is 3 parts.", "The strip is 180°: 180 ÷ 4 = 45.", "b = 45°, a = 3 × 45 = 135°."],
             ["Bar of 180 in 4 equal parts. Label 1 part b and 3 parts a.", "1 part = 45°."], "“a is 3 times b: 4 equal parts in all.”",
             [BAR(180, ["b", "a", "a", "a"]), ANG(180, 45), {"k": "barmodel", "mode": "share", "total": 180, "groups": 4, "each": "?", "answer": 45}]),
    ],
    "exit": [_cs(180, [58]), _cs(360, [150, 115])],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 9 × 8.", steps=["Find 10 × 8 = 80.", "Take away 1 eight: 72.", "Write 72."],
         point="9 × 8 is 1 group of 8 less than 10 × 8.", ell="Frame: “9 times 8 is 72.”",
         tier2="Multiplication chart: read down the 9s column to 8.", watch="Writing 81 or 64. Response: “10 eights take away 1 eight.”",
         tools=[{"k": "multchart", "col": 9, "row": 8}, {"k": "array", "rows": 9, "cols": 8, "showTotal": True}],
         support=_sup(["Make 10 rows of 8 counters: 80.", "Take away 1 row: 72."], ["Draw a 9 by 8 array.", "80 − 8 = 72."],
                      "“9 eights is 1 eight less than 10 eights.”", [{"k": "array", "rows": 9, "cols": 8, "showTotal": True}])),
    _gd0(intro="In this box we find the mean of 4, 6 and 8.", steps=["Add: 4 + 6 + 8 = 18.", "Share by 3 numbers: 18 ÷ 3 = 6.", "Write 6."],
         point="The mean shares the total equally. 18 shared into 3 is 6 each.", ell="Frame: “The mean is 6.”",
         tier2="Cube towers of 4, 6 and 8: move cubes to make them level.", watch="Writing 18 (did not share). Response: “Share the total into 3.”",
         tools=[{"k": "barmodel", "mode": "share", "total": 18, "groups": 3, "each": "?", "answer": 6}],
         support=_sup(["Make towers of 4, 6 and 8 cubes.", "Move 2 cubes from the 8 tower to the 4 tower.", "All towers are 6."], ["Draw 3 bars: 4, 6, 8.", "Level them: 6, 6, 6."],
                      "“The mean makes them all the same.”", [{"k": "barchart", "cats": ["A", "B", "C"], "vals": [4, 6, 8]}])),
    _gd0(intro="In this box we find the area of a rectangle: 8 cm by 5 cm.", steps=["Area = length × width.", "8 × 5 = 40.", "Write 40 square cm."],
         point="The area of a rectangle is length × width: 8 rows of 5 squares.", ell="Frame: “The area is ___ square cm.”",
         tier2="Grid paper: draw the 8 by 5 rectangle and count the squares in rows.", watch="Writing 26 (added the sides: perimeter). Response: “Area counts the squares inside.”",
         tools=[{"k": "grid", "cols": 8, "rows": 5}, {"k": "array", "rows": 5, "cols": 8, "showTotal": True}],
         support=_sup(["Cover an 8 by 5 rectangle with 1 cm squares.", "Count 1 row: 8. 5 rows: 40."], ["Draw the rectangle on squared paper.", "Count in 8s: 8, 16, 24, 32, 40."],
                      "“5 rows of 8 squares is 40 square cm.”", [{"k": "array", "rows": 5, "cols": 8, "showTotal": True}])),
    _gd0(intro="In this box we find 3/4 of 28.", steps=["Find 1/4: 28 ÷ 4 = 7.", "3 quarters: 3 × 7 = 21.", "Write 21."],
         point="Quarters are 4 equal parts. 1 part is 7, so 3 parts are 21.", ell="Frame: “1 quarter is 7. 3 quarters are 21.”",
         tier2="Bar of 28 in 4 equal parts.", watch="Writing 7 (stopped at 1 quarter). Response: “We need 3 quarters.”",
         tools=[{"k": "barmodel", "mode": "share", "total": 28, "groups": 4, "each": "?", "answer": 7}],
         support=_sup(["Share 28 counters into 4 equal groups: 7 each.", "Take 3 groups: 21."], ["Bar of 28 in 4 parts. Shade 3.", "3 × 7 = 21."],
                      "“Divide by the denominator. Multiply by the numerator.”", [{"k": "barmodel", "mode": "share", "total": 28, "groups": 4, "each": "?", "answer": 7}, {"k": "fractionbar", "den": 4, "shaded": 3}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# angle protractor barmodel numberline (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 9, "row": 8}, {"k": "array", "rows": 9, "cols": 8, "showTotal": True}, {"k": "areamodel", "a": 8, "b": 9, "split": [[8], [5, 4]]}],
        [{"k": "barmodel", "mode": "share", "total": 18, "groups": 3, "each": "?", "answer": 6}, {"k": "barchart", "cats": ["A", "B", "C"], "vals": [4, 6, 8]}, {"k": "barbuilder", "story": "Find the mean of 4, 6 and 8.", "target": {"mode": "share", "total": 18, "groups": 3, "each": "?", "answer": 6, "k": "barmodel"}}],
        [{"k": "grid", "cols": 8, "rows": 5}, {"k": "array", "rows": 5, "cols": 8, "showTotal": True}, {"k": "perimeter", "sides": [8, 5, 8, 5], "show": "both", "units": True}],
        [{"k": "barmodel", "mode": "share", "total": 28, "groups": 4, "each": "?", "answer": 7}, {"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "barbuilder", "target": {"mode": "share", "total": 28, "groups": 4, "each": "?", "answer": 7, "k": "barmodel"}}],
    ],
    "prereq": [
        [{"k": "numberline", "open": True, "from": 98, "to": 180, "jumps": [[98, 100, "+2"], [100, 180, "+80"]]}, {"k": "pvchart", "digits": "180", "cols": ["H", "T", "O"]}],
        [{"k": "numberline", "open": True, "from": 275, "to": 360, "jumps": [[275, 300, "+25"], [300, 360, "+60"]]}, {"k": "pvchart", "digits": "360", "cols": ["H", "T", "O"]}],
        [{"k": "angle", "deg": 180}, {"k": "protractor", "deg": 180}],
    ],
    "ido": [
        [{"k": "angle", "deg": 90, "split": 23}, {"k": "protractor", "deg": 90}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [23, "?"]}],
        [{"k": "angle", "deg": 180, "split": 98}, {"k": "protractor", "deg": 180}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [98, "?"]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [162, 113, "?"]}, {"k": "barbuilder", "story": "Find a.", "target": {"mode": "partwhole", "whole": 360, "parts": [162, 113, "?"], "k": "barmodel"}}],
    ],
    "wedo": [
        [{"k": "angle", "deg": 180, "split": 90}, {"k": "protractor", "deg": 180}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [90, 90, 90, 90]}],
        [{"k": "angle", "deg": 180, "split": 105}, {"k": "protractor", "deg": 180}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [35, "?", 70]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [90, 125, "?"]}, {"k": "barbuilder", "story": "Find a.", "target": {"mode": "partwhole", "whole": 360, "parts": [90, 125, "?"], "k": "barmodel"}}],
        [{"k": "angle", "deg": 155, "split": 75}, {"k": "protractor", "deg": 155}, {"k": "barmodel", "mode": "partwhole", "whole": 155, "parts": [75, "?"]}],
    ],
    "youdo": [
        [{"k": "angle", "deg": 90, "split": 62}, {"k": "protractor", "deg": 90}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [62, "?"]}],
        [{"k": "angle", "deg": 180, "split": 47}, {"k": "protractor", "deg": 180}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [47, "?"]}],
        [{"k": "angle", "deg": 180, "split": 120}, {"k": "protractor", "deg": 180}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": ["?", 60]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [130, 120, "?"]}, {"k": "barbuilder", "story": "Find a.", "target": {"mode": "partwhole", "whole": 360, "parts": [130, 120, "?"], "k": "barmodel"}}],
        [{"k": "angle", "deg": 180, "split": 100}, {"k": "protractor", "deg": 180}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [28, 72, "?"]}],
        [{"k": "angle", "deg": 70, "split": 30}, {"k": "protractor", "deg": 70}, {"k": "barmodel", "mode": "partwhole", "whole": 70, "parts": [30, "?"]}],
        [{"k": "angle", "deg": 180, "split": 64}, {"k": "protractor", "deg": 180}],
        [{"k": "angle", "deg": 180, "split": 45}, {"k": "protractor", "deg": 180}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": ["b", "a", "a", "a"]}],
    ],
    "exit": [
        [{"k": "angle", "deg": 180, "split": 58}, {"k": "protractor", "deg": 180}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [58, "?"]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [150, 115, "?"]}, {"k": "barbuilder", "story": "Find a.", "target": {"mode": "partwhole", "whole": 360, "parts": [150, 115, "?"], "k": "barmodel"}}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 72, "rows": 8}, {"k": "array", "rows": 9, "cols": 8, "showTotal": True}),
        ({"k": "cubes", "towers": [4, 6, 8]}, {"k": "barmodel", "mode": "share", "total": 18, "groups": 3, "each": "?", "answer": 6}),
        ({"k": "counters", "n": 40, "rows": 8}, {"k": "array", "rows": 5, "cols": 8, "showTotal": True}),
        ({"k": "sharemat", "total": 28, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 28, "groups": 4, "each": "?", "answer": 7}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": "180", "cols": ["H", "T", "O"]}, {"k": "numberline", "open": True, "from": 98, "to": 180, "jumps": [[98, 100, "+2"], [100, 180, "+80"]]}),
        ({"k": "base10", "a": 360, "b": 275, "op": "-"}, {"k": "numberline", "open": True, "from": 275, "to": 360, "jumps": [[275, 300, "+25"], [300, 360, "+60"]]}),
        ({"k": "protractor", "deg": 180}, {"k": "angle", "deg": 180, "split": 90}),
    ],
    "ido": [
        ({"k": "protractor", "deg": 90}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [23, "?"]}),
        ({"k": "protractor", "deg": 180}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [98, "?"]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [162, 113, "?"]}, {"k": "barbuilder", "story": "Find a.", "target": {"mode": "partwhole", "whole": 360, "parts": [162, 113, "?"], "k": "barmodel"}}),
    ],
    "wedo": [
        ({"k": "protractor", "deg": 180}, {"k": "angle", "deg": 180, "split": 90}),
        ({"k": "protractor", "deg": 180}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [35, 70, "?"]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [90, 125, "?"]}, {"k": "barbuilder", "story": "Find a.", "target": {"mode": "partwhole", "whole": 360, "parts": [90, 125, "?"], "k": "barmodel"}}),
        ({"k": "protractor", "deg": 155}, {"k": "barmodel", "mode": "partwhole", "whole": 155, "parts": [75, "?"]}),
    ],
    "youdo": [
        ({"k": "protractor", "deg": 90}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [62, "?"]}),
        ({"k": "protractor", "deg": 180}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [47, "?"]}),
        ({"k": "protractor", "deg": 180}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": ["?", 60]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [130, 120, "?"]}, {"k": "barbuilder", "story": "Find a.", "target": {"mode": "partwhole", "whole": 360, "parts": [130, 120, "?"], "k": "barmodel"}}),
        ({"k": "protractor", "deg": 180}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [28, 72, "?"]}),
        ({"k": "protractor", "deg": 70}, {"k": "barmodel", "mode": "partwhole", "whole": 70, "parts": [30, "?"]}),
        ({"k": "protractor", "deg": 180}, {"k": "angle", "deg": 180, "split": 64}),
        ({"k": "protractor", "deg": 180}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": ["b", "a", "a", "a"]}),
    ],
    "exit": [
        ({"k": "protractor", "deg": 180}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [58, "?"]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [150, 115, "?"]}, {"k": "barbuilder", "story": "Find a.", "target": {"mode": "partwhole", "whole": 360, "parts": [150, 115, "?"], "k": "barmodel"}}),
    ],
})
