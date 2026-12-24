"""Grade 5 · Measure and classify angles.
Sources: WRM Y6 Summer Block 1 (Shape) Step 1 teaching slides and its Guide D teaching guide (Curriculum Hub).
An angle is the amount of turn between 2 lines, measured in degrees: acute (less than 90°), right (90°), obtuse
(between 90° and 180°), straight (180°), reflex (more than 180°). Classify first (bigger or smaller than a right
angle?), then measure: center of the protractor on the vertex, 0 on one arm, read the scale that starts at 0; a reflex
angle is 360° minus the smaller angle. CCSS 4.MD.C.5, 4.MD.C.6. CCSS test types practised (MD test Q7, Q8, Q9):
classify an angle from its degrees (89°, 91°, 122°), read a protractor, draw an angle with a protractor. Test formats:
4-option multiple choice, circle all, True / False, "Explain why". Simplified for Grade 5 (SPED / ELL).
Pictures are our own. Year build yb56."""
from defs._yb56 import (big_pic, N, attach, finish_warm, guide, gd, big, fr, choices, TF, wq, Wm, calc, mc, angle, angles_row, protractor,
                        draw_space)

KIND = choices(["acute", "right", "obtuse", "reflex"])
PR = lambda d: {"k": "protractor", "deg": d, "protractor": True}
AN = lambda d: {"k": "angle", "deg": d}

WARM4 = [
    calc("7 × 12 =", "84", "Multiply", "fluency"),
    Wm(wq("Find the volume. The prism is 4 cm long, 3 cm wide and 2 cm tall.", None, "{B} cm³"), "24", "Find the volume: 4 cm × 3 cm × 2 cm.", "Volume", "last week"),
    Wm(wq("Convert 3 km to meters.", None, "{B} m"), "3,000", "Convert 3 km to meters.", "Measurement", "last month"),
    Wm(wq("Round 7,350 to the nearest 1,000.", None, "{B}"), "7,000", "Round 7,350 to the nearest 1,000.", "Rounding", "last term"),
]

L = dict(
    id="G5_Measure_and_classify_angles", warm_h=30, check_h=46,
    tools=["protractor", "angle", "grid"],
    grade="Grade 5",
    title="Measure and classify angles",
    ican="I can classify angles and measure them with a protractor.",
    ccss="4.MD.C.5, 4.MD.C.6",
    wrm="WRM Year 6 · Summer Block 1 · Step 1",
    prereq=[
        dict(q=wq("Write the degrees in a right angle.", None, "{B}°"), a="90", slide="A right angle is ___°"),
        dict(q=wq("Write the degrees in a straight line.", None, "{B}°"), a="180", slide="A straight line is ___°"),
        dict(q='<p class="big">180 − 146 =</p>', a="34", slide="180 − 146 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("acute angle", "less than 90°"), ("obtuse angle", "between 90° and 180°"), ("reflex angle", "more than 180°")],
        svg=angles_row([40, 90, 140, 220], R=90, fs=34),
        rule="Compare with a right angle first. Put the center of the protractor on the vertex. Line up 0 with one arm. Read the scale that starts at 0.",
        stem="It is an ___ angle. It is ___°. I read the scale that starts at 0.",
    ),
    ido=[
        dict(prompt="Circle the type of angle.", svg=angle(40, R=150), work=KIND, a="acute",
             notes="Hold a right angle corner against it: the angle is smaller, so it is acute."),
        dict(prompt="Measure the angle.", svg=big_pic(protractor(35), 4), work=fr("{B}°"), a="35",
             notes="The bottom arm is on 0 of the inner (blue) scale. Follow that scale round to the other arm: 35°. It is acute, so not 145°."),
        dict(prompt="The small angle is 140°. Find the reflex angle.", svg=angle(220, R=140), work=fr("360° − 140° = {B}°"), a="220",
             notes="A full turn is 360°. The reflex angle is the rest of the turn: 360 − 140 = 220°."),
    ],
    wedo=[
        dict(prompt="Measure the angle.", svg=big_pic(protractor(125), 4), work=fr("{B}°"), a="125"),
        dict(prompt="Circle all the obtuse angles.", svg=big_pic(angles_row([100, 45, 160, 90], R=80, fs=34), 4), work=choices(["A", "B", "C", "D"]), a="A and C"),
        dict(prompt="Faisal says: “This angle is 140°.” Circle True or False.", svg=big_pic(protractor(40), 4), work=TF,
             a="False. Faisal read the wrong scale. The angle is acute: 40°."),
        dict(prompt="An angle measures 91°. Circle its type.", svg=None, work=KIND, a="obtuse (more than 90°)"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the type of angle.", svg=angle(130, R=140), work=KIND, a="obtuse"),
        dict(stars=1, prompt="Measure the angle.", svg=big_pic(protractor(60), 4), work=fr("{B}°"), a="60"),
        dict(stars=1, prompt="An angle measures 89°. Circle its type.", svg=None, work=KIND, a="acute (less than 90°)"),
        dict(stars=2, prompt="Measure the angle.", svg=big_pic(protractor(150), 4), work=fr("{B}°"), a="150"),
        dict(stars=2, prompt="Circle all the acute angles.", svg=big_pic(angles_row([30, 120, 75, 200], R=80, fs=34), 4), work=choices(["A", "B", "C", "D"]), a="A and C"),
        dict(stars=2, prompt="Use a protractor. Draw a 65° angle.", svg=draw_space(), work="", a="A 65° angle: an acute angle, a little more than 60°."),
        dict(stars=3, prompt="The small angle is 70°. Find the reflex angle.", svg=angle(70, R=130), work=True, multistep=True, a="360 − 70 = 290°"),
        dict(stars=3, prompt="Mo measures an acute angle. Mo says: “It is 140°.” Explain why Mo is wrong.", svg=None,
             work=fr("An acute angle is less than {B}°.") + fr("Mo read the wrong {B}."), a="90; scale (the angle is 40°)"),
    ],
    exit=[
        dict(wide=True, prompt="An angle measures 122°. Circle its type.", svg=None, work=KIND, a="obtuse"),
        dict(wide=True, prompt="Measure the angle.", svg=big_pic(protractor(40, R=170), 4), work=fr("{B}°"), a="40"),
    ],
)
L["student_intro"] = "In this lesson we will name angles by their size. We will measure angles with a protractor."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, cubes for box 2, a conversion table for box 3 and a number line 7,000 to 8,000 for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Summer · Block 1 · Step 1 · Measure and classify angles"
L["guide_url"] = "https://drive.google.com/file/d/1_ZpnxO-TxWEQmWNVHpV9i-lqQp2SqBxd/view"
L["guide"] = guide(
    one="An angle is the amount of turn between 2 lines, measured in degrees; classify it by size first, then measure with a protractor: “It is an ___ angle. It is ___°. I read the scale that starts at 0.”",
    dnm="Classify before measuring, so 40° is not read as 140°. Center on the vertex, 0 on one arm, read the scale that starts at 0. Longer arms do not make a bigger angle.",
    model="One turning arm from 0° through acute, 90°, obtuse, 180° to reflex; a protractor with the center on the vertex and the base along one arm.",
    avoid="Finding missing angles from angle facts (next step). Reading the outer scale by habit. The center off the vertex.",
    strands=["multiply (fluency)", "volume (last week)", "measurement (last month)", "rounding (last term)"],
    checks=["Right angle = 90°.", "Straight line = 180°.", "180 − 146 = 34."],
    gate="if students cannot say right = 90°, straight = 180° and a full turn = 360°, fix this with a paper right angle first.",
    vocab=[("acute angle", "less than 90°"), ("obtuse angle", "between 90° and 180°"), ("reflex angle", "more than 180°")],
    words=["“Is it bigger or smaller than a right angle?”", "“Put the center on the vertex. Line up 0 with one arm.”", "“Which scale starts at 0 on this arm?”",
           "“Is your answer sensible for an acute angle?”"],
    routine="Point to the vertex and arms, compare with a right angle, name the type, place the protractor, read from 0, check it fits the type.",
    route=["An angle is an amount of turn.", "Name the types by size: acute, right, obtuse, straight, reflex.", "Classify against a right angle first.",
           "Place the protractor: center on the vertex, base on one arm.", "Follow the scale that starts at 0 on that arm.", "Reflex: measure the small angle, then 360 minus it."],
    ido_watch=["<b>Reads 145° for an acute angle:</b> “Acute is less than 90. Which scale starts at 0 on your arm?”",
               "<b>Thinks a longer arm is a bigger angle:</b> “The turn is the same. Arms can be any length.”"],
    talk="Partner A points to the vertex and says “acute / obtuse”; partner B measures and says “It is ___°, that fits”.",
    wedo_watch=["<b>Agrees with Faisal (140°):</b> “Is the angle bigger or smaller than a right angle?”",
                "<b>Circles the right angle as obtuse:</b> “90° exactly is a right angle: look for the square mark.”"],
    stuck="Give a paper right angle to hold against the angle; use the angle tool to turn an arm and watch the number.",
    indep="Check every student's first ★ problem within 2 minutes. Protractors on desks. Read each question aloud.",
    skip="Protect: classify by size, measure acute and obtuse angles. Leave the reflex and explaining ★★★ problems until measuring is secure.",
    exits=["122° is obtuse: classifies by degrees.", "40°, not 140°: reads the scale that starts at 0."],
    show="“A protractor shows 40 and 140 on the same arm. The angle is acute. Which is right? Why?” (40°: acute is less than 90°.)",
    stems="“It is an ___ angle because it is ___ than 90°.” “It is ___°. I read the scale that starts at 0.” “The reflex angle is 360 − ___ = ___°.”",
    support="Protractors, a paper right angle, the angle tool, angle cards to sort.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: acute angle, obtuse angle, reflex angle.",
                      point="All angles are amounts of turn on one scale: comparing with a right angle (90°) and a straight line (180°) tells us the type before we measure.",
                      ell="Make each angle with 2 arms: small turn “acute”, wide turn “obtuse”, past straight “reflex”. Students copy and say it.",
                      student="“40° is acute because it is less than 90°.” Rehearse: choral, partner, on your own.",
                      tier2="Turn the angle tool arm slowly from 0° to 270°; students call out the type as it changes.",
                      watch="Students who call 90° to 180° acute. Response: “Acute is less than 90. More than 90 up to 180 is obtuse.”")

attach(L, {
    "prereq": [
        N("In this problem we recall a right angle.", "A right angle is a quarter turn: 90°.", ["A quarter turn.", "Write 90."], "Frame: “A right angle is 90°.”", "Show the square corner of paper.",
          "Writing 100. Response: “A quarter of 360 is 90.”", tools=[AN(90)]),
        N("In this problem we recall a straight line.", "A straight line is a half turn: 180°.", ["Half a turn.", "Write 180."], "Frame: “A straight line is 180°.”", "Put 2 right angles together.",
          "Writing 90. Response: “2 right angles make a straight line.”", tools=[AN(180)]),
        N("In this problem we subtract from 180.", "180 − 146 = 34: count on from 146 to 180.", ["146 + 4 = 150.", "150 + 30 = 180.", "4 + 30 = 34."], "Frame: “180 − 146 = 34.”",
          "Count on with a number line.", "Writing 44. Response: “Count on to 150 first.”", tools=[{"k": "numberline", "from": 140, "to": 180, "step": 2}]),
    ],
    "ido": [
        N("In this problem we classify an angle.", "The turn is smaller than a right angle, so it is acute.", ["Hold a right angle against it.", "It is smaller.", "Circle acute."],
          "Frame: “It is acute because it is less than 90°.”", "Use a paper right angle.", "Circling obtuse. Response: “Is it bigger or smaller than the corner?”",
          say="“Is it bigger or smaller than a right angle?”", tools=[AN(40)]),
        N("In this problem we read a protractor.", "The bottom arm is on 0 of the inner scale, so we read that scale: 35°; it is acute, so 145° cannot be right.", ["Find the 0 on the bottom arm.", "Follow that scale to the other arm.", "Read 35."],
          "Frame: “I read the scale that starts at 0. It is 35°.”", "Trace the inner scale with a finger from 0.", "Reading 145. Response: “Is the angle acute? Then less than 90.”",
          tools=[PR(35)]),
        N("In this problem we find a reflex angle.", "A full turn is 360°; the reflex angle is the rest of the turn after 140°.", ["A full turn: 360°.", "360 − 140 = 220.", "Write 220."],
          "Frame: “The reflex angle is 360 − 140 = 220°.”", "Use the angle tool past 180°.", "Writing 40 (180 − 140). Response: “A full turn is 360.”", student="“220° is reflex: more than 180°.”",
          tools=[AN(220)]),
    ],
    "wedo": [
        N("In this problem we measure an obtuse angle.", "The angle is wider than a right angle, so the answer is more than 90: 125°.", ["It is obtuse.", "Read from 0 on the bottom arm.", "Read 125."],
          "Frame: “It is obtuse. It is 125°.”", "Trace the inner scale from 0.", "Reading 55. Response: “Obtuse is more than 90.”", tools=[PR(125)]),
        N("In this problem we circle all the obtuse angles.", "Obtuse is between 90° and 180°: A (100°) and C (160°); D is exactly 90°.", ["Compare each with a right angle.", "Wider but not past straight.", "Circle A and C."],
          "Frame: “A and C are obtuse.”", "Hold a paper right angle on each.", "Circling D. Response: “The square mark means exactly 90°.”", tools=[AN(100), AN(160)]),
        N("In this problem we check Faisal.", "The angle is acute, so it cannot be 140°: Faisal read the other scale.", ["Acute or obtuse? Acute.", "So less than 90.", "Circle False."],
          "Frame: “It is acute, so it is 40°.”", "Classify first, then read.", "Circling True. Response: “Is 140 less than 90?”", tools=[PR(40)]),
        N("In this problem we classify from degrees.", "91° is just more than 90°, so it is obtuse.", ["Compare 91 with 90.", "More than 90.", "Circle obtuse."], "Frame: “91° is obtuse because it is more than 90°.”",
          "Use the angle tool set to 91.", "Circling right. Response: “Right is exactly 90.”", tools=[AN(91)]),
    ],
    "youdo": [
        N("In this problem we classify an angle.", "The turn is wider than a right angle but not past straight: obtuse.", ["Hold a right angle against it.", "It is wider.", "Circle obtuse."],
          "Frame: “It is obtuse because it is more than 90°.”", "Use a paper right angle.", "Circling reflex. Response: “Is it past a straight line?”", tell="“Compare with a right angle first.”", tools=[AN(130)]),
        N("In this problem we measure an acute angle.", "Read from 0 on the bottom arm: 60°.", ["Find 0 on the bottom arm.", "Follow that scale.", "Read 60."], "Frame: “It is 60°.”",
          "Trace from 0 with a finger.", "Reading 120. Response: “Acute is less than 90.”", tell="“Start at 0.”", tools=[PR(60)]),
        N("In this problem we classify from degrees.", "89° is just less than 90°: acute.", ["Compare 89 with 90.", "Less than 90.", "Circle acute."], "Frame: “89° is acute.”",
          "Use the angle tool set to 89.", "Circling right. Response: “Right is exactly 90.”", tell="“Look out: 89 is close to 90.”", tools=[AN(89)]),
        N("In this problem we measure an obtuse angle.", "Obtuse, so more than 90: 150°.", ["It is obtuse.", "Read from 0.", "Read 150."], "Frame: “It is 150°.”", "Trace from 0.",
          "Reading 30. Response: “Obtuse is more than 90.”", tell="“Check the type first.”", tools=[PR(150)]),
        N("In this problem we circle all the acute angles.", "A (30°) and C (75°) are less than a right angle.", ["Compare each with a right angle.", "Smaller: acute.", "Circle A and C."],
          "Frame: “A and C are acute.”", "Hold a paper right angle on each.", "Circling D (reflex looks small inside). Response: “Look at the marked turn.”", tell="“Look at the arc.”", tools=[AN(30), AN(75)]),
        N("In this problem we draw an angle.", "Draw a line, put the center on one end, mark 65 on the scale that starts at 0, join.", ["Draw a line with a ruler.", "Center on the end, 0 on the line.", "Mark 65°, then join."],
          "Frame: “I put 0 on my line and marked 65°.”", "Use the protractor tool first.", "Marking 115. Response: “65° is acute: less than 90.”", tell="“Start at 0 on your line.”", tools=[PR(65)]),
        N("In this problem we find a reflex angle.", "360 − 70 = 290°.", ["A full turn: 360°.", "360 − 70 = 290.", "Write 290°."], "Frame: “The reflex angle is 360 − 70 = 290°.”",
          "Use the angle tool.", "Writing 110 (180 − 70). Response: “A full turn is 360.”", tell="“Use 360, not 180.”", reveals="Finds a reflex angle. Skip if overloaded.", tools=[AN(290)]),
        N("In this problem Mo is wrong.", "An acute angle is less than 90°, so 140° is impossible; Mo read the wrong scale: 40°.", ["Acute: less than 90.", "140 is more than 90.", "Write 90 and scale."],
          "Frame: “An acute angle is less than 90°, so it cannot be 140°.”", "Show both scales on a protractor.", "Writing 180. Response: “What is the most an acute angle can be?”",
          tell="“Use the word acute.”", reveals="Explains the scale choice. Skip if overloaded.", tools=[PR(40)]),
    ],
    "exit": [
        N("In this problem we classify.", "122° is between 90° and 180°: obtuse.", ["Compare with 90 and 180."], "Read the question aloud.", "Read aloud; no prompting.", "Circling acute. Note it.",
          reveals="Classifies by size."),
        N("In this problem we measure.", "Acute: 40°, not 140°.", ["Read from 0."], "Read the question aloud.", "Read aloud.", "Writing 140. Note it.",
          reveals="Chooses the correct scale."),
    ],
})


# ---- 26 Nov additions: Visual / concrete support card on every problem + warm-up notes (qw6 part 3) ----
from lessons import _gd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _kind(d):
    k = "acute" if d < 90 else "right" if d == 90 else "obtuse" if d < 180 else "straight" if d == 180 else "reflex"
    why = {"acute": "less than a right angle", "right": "a square corner", "obtuse": "more than a right angle, less than a straight line",
           "reflex": "more than a straight line"}.get(k, "a straight line")
    return _S([f"Make the angle with 2 straws or 2 strips joined at the vertex.", "Hold a paper right angle (a folded corner) in the vertex.", f"The turn is {why}: {k}."],
              ["Draw the angle. Draw a square corner on top of it in another color.", f"Write the type: {k}."], f"“Compare with a right angle first.”", [AN(d)])


def _meas(d):
    k = "acute" if d < 90 else "obtuse"
    return _S(["Make the angle with the angle maker. Is it smaller or bigger than a right angle?", f"It is {k}, so the answer is {'less' if d < 90 else 'more'} than 90.",
               f"Lay a protractor: center on the vertex, 0 on one arm. Follow that scale to {d}."],
              [f"Trace the scale that starts at 0 with a finger to the other arm: {d}°.", f"Cross out the other number ({180 - d}): it does not fit {k}."],
              "“Center on the vertex. Start at 0. Check the type.”", [PR(d), AN(d)])


def _refl(small):
    return _S(["Make the small angle with 2 straws.", "Turn one straw all the way around: a full turn is 360°.", f"The rest of the turn is 360 − {small} = {360 - small}°."],
              [f"Draw a circle around the vertex. Shade the small angle {small}°.", f"Draw a bar of 360: {small} and ?. ? = {360 - small}."], "“The 2 angles make a full turn.”",
              [AN(360 - small), {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [small, "?"], "answer": 360 - small}])


SUP = {
    "prereq": [
        _S(["Fold a paper circle in half, then in half again: a square corner.", "It is a quarter of the turn: 360 ÷ 4 = 90."], ["Draw a square corner with the square mark."], "“A quarter turn is 90°.”", [AN(90)]),
        _S(["Put 2 square corners side by side: a straight line.", "90 + 90 = 180."], ["Draw a straight line. Draw 2 square marks on it."], "“2 right angles make a straight line.”", [AN(180)]),
        _S(["Count on from 146 with base-10: + 4 = 150, + 30 = 180.", "4 + 30 = 34."], ["Draw a number line 146 to 180 with 2 jumps."], "“Subtract by counting on.”",
           [{"k": "numberline", "from": 140, "to": 180, "step": 2, "jumps": [[146, 150, "+ 4"], [150, 180, "+ 30"]]}]),
    ],
    "ido": [_kind(40), _meas(35), _refl(140)],
    "wedo": [_meas(125),
             _S(["Hold a paper right angle on each angle.", "Wider than the corner but not straight: A (100°) and C (160°).", "D fits the corner exactly: right."],
                ["Draw a square corner over each angle. Circle the ones that are wider."], "“Obtuse: more than 90°, less than 180°.”", [AN(100), AN(160), AN(90)]),
             _meas(40), _kind(91)],
    "youdo": [_kind(130), _meas(60), _kind(89), _meas(150),
              _S(["Hold a paper right angle on each angle.", "Smaller than the corner: A (30°) and C (75°). D is reflex."], ["Draw a square corner over each. Circle the smaller ones."],
                 "“Acute: less than 90°.”", [AN(30), AN(75), AN(200)]),
              _S(["Lay a straw on a line. Put the protractor center on one end, 0 on the straw.", "Put a dot at 65 on that scale. Lay a second straw from the end through the dot."],
                 ["Draw the line, the dot at 65, then join."], "“65° is acute: a bit more than 60°.”", [PR(65)]),
              _refl(70),
              _S(["Make a 40° angle. Put a protractor on it: one scale says 40, the other 140.", "The angle is acute, so 140 cannot be right."], ["Draw the angle and a square corner: it is smaller than 90°."],
                 "“Acute is less than 90°, so read 40.”", [PR(40), AN(40)])],
    "exit": [_kind(122), _meas(40)],
}
for _k, _lst in SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_s)
L["exit"][0]["guide"] = _gd(tools=[AN(122)]) + L["exit"][0]["guide"]
L["exit"][1]["guide"] = _gd(tools=[PR(40)]) + L["exit"][1]["guide"]

L["warm4_guides"] = [
    _gd(intro="We multiply 7 by 12.", steps=["7 × 10 = 70.", "7 × 2 = 14.", "70 + 14 = 84."], point="12 is 10 and 2, so 7 twelves is 7 tens and 7 twos.", ell="Frame: “7 times 12 is ___.”",
        tier2="Read down the 12 column of the chart.", watch="Writing 74. Response: “7 × 2 is 14, not 4.”",
        tools=[{"k": "multchart", "col": 12, "hit": [7, 12]}, {"k": "array", "rows": 7, "cols": 12, "split": 10, "showTotal": True}],
        support=_S(["Build 7 rows of 12 cubes. Split at 10.", "Count 70 and 14: 84."], ["Draw an area model 7 by 10 and 7 by 2."], "“12 is 10 and 2.”",
                   [{"k": "array", "rows": 7, "cols": 12, "split": 10, "showTotal": True}])),
    _gd(intro="We find the volume of a prism.", steps=["1 layer: 4 × 3 = 12 cubes.", "2 layers: 12 × 2 = 24.", "Write 24 cm³."], point="Volume counts the cubes: cubes in one layer times the layers.",
        ell="Frame: “The volume is ___ cubic centimeters.”", tier2="Build it with cubes.", watch="Adding 4 + 3 + 2. Response: “Count the cubes in 1 layer.”",
        tools=[{"k": "volume", "l": 4, "w": 3, "h": 2, "layers": True}],
        support=_S(["Build a 4 by 3 layer of cubes: 12.", "Add a second layer: 24."], ["Draw the prism with its layer lines."], "“Layer, then layers.”", [{"k": "volume", "l": 4, "w": 3, "h": 2, "layers": True}])),
    _gd(intro="We change kilometers to meters.", steps=["1 km = 1,000 m.", "3 × 1,000 = 3,000.", "Write 3,000."], point="Each kilometer is 1,000 meters.", ell="Frame: “3 kilometers is ___ meters.”",
        tier2="Use the conversion table.", watch="Writing 300. Response: “1 km is 1,000 m.”", tools=[{"k": "convert", "pair": "km-m", "rows": [1, 2, 3]}],
        support=_S(["Count 3 bags of 1,000 cubes (or 3 thousand counters on a chart)."], ["Draw 3 bars of 1,000 m."], "“1 kilometer is 1,000 meters.”", [{"k": "convert", "pair": "km-m", "rows": [1, 2, 3]}])),
    _gd(intro="We round to the nearest 1,000.", steps=["7,350 is between 7,000 and 8,000.", "Look at the hundreds: 3.", "Round down: 7,000."], point="7,350 is before the halfway point 7,500, so it is nearer 7,000.",
        ell="Frame: “7,350 is nearer ___.”", tier2="Use the number line.", watch="Writing 8,000. Response: “Is it past 7,500?”",
        tools=[{"k": "numberline", "from": 7000, "to": 8000, "step": 100, "labels": "all", "marks": [7350, 7500]}],
        support=_S(["Build 7,350 with base-10. Is it nearer 7 or 8 thousands?"], ["Draw the line 7,000 to 8,000. Mark 7,500 and 7,350."], "“Which thousand is it nearer?”",
                   [{"k": "numberline", "from": 7000, "to": 8000, "step": 100, "labels": "all", "marks": [7350, 7500]}])),
]

# the renderer shows a warm-up box note from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# protractor angle shapes2d (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 12, "hit": [7, 12]}, {"k": "array", "rows": 7, "cols": 12, "split": 10, "showTotal": True}, {"k": "areamodel", "a": 7, "b": 12, "split": "place"}],
        [{"k": "volume", "l": 4, "w": 3, "h": 2, "layers": True}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 4, "hit": [3, 4]}],
        [{"k": "convert", "pair": "km-m", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 3000, "step": 1000, "label": "m"}, "pairs": [[1, 1000], [2, 2000], [3, 3000]]}, {"k": "ratiotable", "rows": ["km", "m"], "pairs": [[1, 1000], [2, 2000], [3, 3000]], "moves": True}],
        [{"k": "numberline", "from": 7000, "to": 8000, "step": 100, "labels": "all", "marks": [7350, 7500]}, {"k": "zoomline", "n": "7,350", "round": "1000"}, {"k": "pvchart", "digits": "7,350", "cols": ["Th", "H", "T", "O"]}],
    ],
    "prereq": [
        [{"k": "protractor", "deg": 90}, {"k": "angle", "deg": 90}],
        [{"k": "protractor", "deg": 180}, {"k": "angle", "deg": 180}],
        [{"k": "numberline", "from": 140, "to": 180, "step": 2}, {"k": "pvchart", "digits": "180", "cols": ["H", "T", "O"]}],
    ],
    "ido": [
        [{"k": "protractor", "deg": 40}, {"k": "angle", "deg": 40}],
        [{"k": "protractor", "deg": 35, "protractor": True}, {"k": "angle", "deg": 35}],
        [{"k": "protractor", "deg": 220}, {"k": "angle", "deg": 220}, {"k": "barbuilder", "story": "The small angle is 140°. Find the reflex angle.", "target": {"mode": "partwhole", "whole": 360, "parts": [140, "?"], "answer": 220, "k": "barmodel"}}],
    ],
    "wedo": [
        [{"k": "protractor", "deg": 125, "protractor": True}, {"k": "angle", "deg": 125}],
        [{"k": "protractor", "deg": 100}, {"k": "angle", "deg": 100}],
        [{"k": "protractor", "deg": 40, "protractor": True}, {"k": "angle", "deg": 40}],
        [{"k": "protractor", "deg": 91}, {"k": "angle", "deg": 91}],
    ],
    "youdo": [
        [{"k": "protractor", "deg": 130}, {"k": "angle", "deg": 130}],
        [{"k": "protractor", "deg": 60, "protractor": True}, {"k": "angle", "deg": 60}],
        [{"k": "protractor", "deg": 89}, {"k": "angle", "deg": 89}],
        [{"k": "protractor", "deg": 150, "protractor": True}, {"k": "angle", "deg": 150}],
        [{"k": "protractor", "deg": 30}, {"k": "angle", "deg": 30}],
        [{"k": "protractor", "deg": 65, "protractor": True}, {"k": "angle", "deg": 65, "protractor": True}],
        [{"k": "protractor", "deg": 290}, {"k": "angle", "deg": 290}, {"k": "barbuilder", "story": "The small angle is 70°. Find the reflex angle.", "target": {"mode": "partwhole", "whole": 360, "parts": [70, "?"], "answer": 290, "k": "barmodel"}}],
        [{"k": "protractor", "deg": 40, "protractor": True}, {"k": "angle", "deg": 40}],
    ],
    "exit": [
        [{"k": "protractor", "deg": 122}, {"k": "angle", "deg": 122}],
        [{"k": "protractor", "deg": 40, "protractor": True}, {"k": "angle", "deg": 40}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 84, "rows": 12}, {"k": "areamodel", "a": 7, "b": 12, "split": "place"}),
        ({"k": "volume", "l": 4, "w": 3, "h": 2, "layers": True}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}),
        ({"k": "convert", "pair": "km-m", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 3000, "step": 1000, "label": "m"}, "pairs": [[1, 1000], [2, 2000], [3, 3000]]}),
        ({"k": "pvchart", "digits": "7,350", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 7000, "to": 8000, "step": 100, "labels": "all", "marks": [7350, 7500]}),
    ],
    "prereq": [
        ({"k": "protractor", "deg": 90}, {"k": "angle", "deg": 90}),
        ({"k": "protractor", "deg": 180}, {"k": "angle", "deg": 180}),
        ({"k": "base10", "a": 180, "b": 146, "op": "-"}, {"k": "numberline", "from": 140, "to": 180, "step": 2, "jumps": [[146, 150, "+ 4"], [150, 180, "+ 30"]]}),
    ],
    "ido": [
        ({"k": "protractor", "deg": 40}, {"k": "angle", "deg": 40}),
        ({"k": "protractor", "deg": 35, "protractor": True}, {"k": "angle", "deg": 35}),
        ({"k": "protractor", "deg": 220}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [140, "?"], "answer": 220}),
    ],
    "wedo": [
        ({"k": "protractor", "deg": 125, "protractor": True}, {"k": "angle", "deg": 125}),
        ({"k": "protractor", "deg": 100}, {"k": "angle", "deg": 100}),
        ({"k": "protractor", "deg": 40, "protractor": True}, {"k": "angle", "deg": 40}),
        ({"k": "protractor", "deg": 91}, {"k": "angle", "deg": 91}),
    ],
    "youdo": [
        ({"k": "protractor", "deg": 130}, {"k": "angle", "deg": 130}),
        ({"k": "protractor", "deg": 60, "protractor": True}, {"k": "angle", "deg": 60}),
        ({"k": "protractor", "deg": 89}, {"k": "angle", "deg": 89}),
        ({"k": "protractor", "deg": 150, "protractor": True}, {"k": "angle", "deg": 150}),
        ({"k": "protractor", "deg": 30}, {"k": "angle", "deg": 30}),
        ({"k": "protractor", "deg": 65, "protractor": True}, {"k": "angle", "deg": 65, "protractor": True}),
        ({"k": "protractor", "deg": 290}, {"k": "barmodel", "mode": "partwhole", "whole": 360, "parts": [70, "?"], "answer": 290}),
        ({"k": "protractor", "deg": 40, "protractor": True}, {"k": "angle", "deg": 40}),
    ],
    "exit": [
        ({"k": "protractor", "deg": 122}, {"k": "angle", "deg": 122}),
        ({"k": "protractor", "deg": 40, "protractor": True}, {"k": "angle", "deg": 40}),
    ],
})
